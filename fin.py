import serpentTools as srp
import numpy as np
import matplotlib.pyplot as plt

def mat_diff(P_matrix, lambda_matrix, n):
    sum_mat = lambda_matrix.copy()
    current_power = np.eye(P_matrix.shape[0])
    for m in range(1,n):
        current_power = np.dot(current_power, P_matrix.copy())
        sum_mat += lambda_matrix.copy() @ current_power
        
    return sum_mat/3


#Select case
group_number = 30
thickness = 1
if(group_number == 2):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/2_dir/2g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/2_dir/2g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_2g/cmm_res.m"
    #res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/2g_central/2g_res.m"
    #det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/2g_central/2g_det0.m"
elif(group_number==4):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/4g_dir/4g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/4g_dir/4g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_4g/cmm_res.m"
elif(group_number == 30):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/30g_dir_fine_grad/30g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/30g_dir_fine_grad/30g_det0.m"
    #res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/30g_dir_high/30g_res.m"
    #det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/30g_dir_high/30g_det0.m"
    #cmm_path = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_30g_watt_TSL/cmm_res.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_30g_watt/cmm_res.m"
    #cmm_path = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_30g/cmm_res.m"
    thickness = 0.2
elif(group_number == 70):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/70g_fast/70g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/70g_fast/70g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_70g/cmm_res.m"
    #res_path = "/home/gburgio/projects/diffusion_paper/finite/70g_fast/70g_res.m"
    #det_path = "/home/gburgio/projects/diffusion_paper/finite/70g_fast/70g_det0.m"
    #cmm_path = "/home/gburgio/projects/diffusion_paper/finite/cmm_70g/cmm_res.m"
elif(group_number == 168):
    #res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/fine_20MeV/fine_res.m"
    #det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/fine_20MeV/fine_det0.m"
    res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/fine/fine_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/fine/fine_det0.m"
    cmm_path  = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_watt_TSL/cmm_res.m"
    #cmm_path  = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_168/cmm_res.m"
    #res_path = "/home/gburgio/projects/diffusion_paper/finite/fine/fine_res.m"
    #det_path = "/home/gburgio/projects/diffusion_paper/finite/fine/fine_det0.m"
    #cmm_path = "/home/gburgio/projects/diffusion_paper/finite/cmm_168/cmm_res.m"



# Obtain diffusion coefficients from output files
univ_names = ['det_cu1', 'det_cu2']
inf_d = [np.zeros(group_number) for _ in range(len(univ_names))]
my_d = [np.zeros((group_number,group_number)) for _ in range(len(univ_names))]
cmm_universe = (srp.read(cmm_path).getUniv('0',0,0))
fine_flux = [np.zeros(group_number) for _ in range(len(univ_names))]
[cmm_d, groups] = [cmm_universe.gc['cmmDiffcoef'], cmm_universe.groups]

#cmm_d[69] = 1E-1  #Ad-hoc fix

for (i,name) in enumerate(univ_names):
    universe = srp.read(res_path).getUniv(univ_names[i],0,0)
    (inf_tot, inf_d[i]) = (universe.infExp['infTot'], universe.infExp['infDiffcoef'])
    inf_sp1 = np.transpose(universe.infExp['infSp1'].reshape(group_number,group_number))
    lambda_matrix = np.diag(1/inf_tot)
    P_matrix = inf_sp1 @ lambda_matrix
    my_d[i] = mat_diff(P_matrix, lambda_matrix, 400)
    fine_flux[i] = universe.infExp['infFlx']/thickness


# Obtain current and finite difference flux gradient from det file, compute results
#fine_flux = [np.flip(srp.read(det_path).detectors["flux1"].tallies), np.flip(srp.read(det_path).detectors["flux2"].tallies) ]
curr  = -np.flip(np.array(srp.read(det_path).detectors["curr"].tallies))
curr_relerr = 2*np.flip(np.array(srp.read(det_path).detectors["curr"].errors))
curr_abserr = np.multiply(curr, curr_relerr)
flux_gradient = (fine_flux[0] - fine_flux[1])/(thickness)           #1 cm average dx [D]=1/cm 
average_my_d = (my_d[1] + my_d[0])/2
average_inf_d = (inf_d[1] + inf_d[0])/2
Fick_current_mg = (average_my_d) @ flux_gradient
Fick_current_os = np.diag(average_inf_d) @ flux_gradient
Fick_current_cmm = np.diag(cmm_d) @ flux_gradient

print(" ")
print("relative err mg current = ", np.linalg.norm(curr - Fick_current_mg)/np.linalg.norm(curr))
print("relative err os current = ", np.linalg.norm(curr - Fick_current_os)/np.linalg.norm(curr))
print("relative err cmm current  = ", np.linalg.norm(curr - Fick_current_cmm)/np.linalg.norm(curr))



plt.figure(figsize=(16, 12))
plt.xscale('log')
plt.yscale('log')
plt.step(np.flip(groups), np.r_[np.flip(curr), np.flip(curr)[-1]], where='post', label='Reference Current', linewidth=1)
#plt.errorbar(np.flip(groups[:-1]), np.flip(curr), yerr=np.flip(curr_abserr), fmt='none', ecolor='black', elinewidth=1, capsize=3, alpha=0.8, label='Absolute Error ref current')
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_os), np.flip(Fick_current_os)[-1]], where='post', label='os current', linewidth=1)
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_mg), np.flip(Fick_current_mg)[-1]], where='post', label='Multigroup Current', linewidth=1)
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_cmm), np.flip(Fick_current_cmm)[-1]], where='post', label='cmm Current', linewidth=1)
plt.rc('legend',fontsize=20)
plt.tick_params(axis='both', labelsize=20)
plt.xlabel('Energy (MeV)', fontsize = 20)
plt.ylabel('Current', fontsize = 20)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("traditional.png")
#plt.show()
















