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
thickness = 0.1
univ_names = ['det_cu3', 'det_cu4']
if(group_number == 30):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/30g/30g_watt_superfine2/30g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/30g/30g_watt_superfine2/30g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/30g/cmm_30g_watt/cmm_res.m"
    plot_path = "/home/gburgio/Diffusion/diffusion_paper/30g/30g_watt_superfine2/nome.png"
elif(group_number == 70):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/70g/70g_20MeV/70g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/70g/70g_20MeV/70g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/70g/cmm_70g_20MeV/cmm_res.m"
    plot_path = "/home/gburgio/Diffusion/diffusion_paper/70g/70g_20MeV/nome.png"
elif(group_number == 69):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_symmetric/69g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_symmetric/69g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/69g/cmm_69g_watt/cmm_res.m"
    plot_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_symmetric/nome.png"
elif(group_number == 168):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/168g/fine_10cm_wtsl_high/fine_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/168g/fine_10cm_wtsl_high/fine_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/168g/cmm_wtsl_168/cmm_res.m"
    plot_path = "/home/gburgio/Diffusion/diffusion_paper/168g/fine_10cm_wtsl_high/nome.png"



# Obtain diffusion coefficients from output files
inf_d = [np.zeros(group_number) for _ in range(len(univ_names))]
my_d = [np.zeros((group_number,group_number)) for _ in range(len(univ_names))]
cmm_universe = (srp.read(cmm_path).getUniv('0',0,0))
fine_flux = [np.zeros(group_number) for _ in range(len(univ_names))]
fine_flux_unc = [np.zeros(group_number) for _ in range(len(univ_names))]
[cmm_d, groups] = [cmm_universe.gc['cmmDiffcoef'], cmm_universe.groups]
(inf_tot, inf_d) = (cmm_universe.infExp['infTot'], cmm_universe.infExp['infDiffcoef'])
inf_sp1 = np.transpose(cmm_universe.infExp['infSp1'].reshape(group_number,group_number))
lambda_matrix = np.diag(1/inf_tot)
P_matrix = inf_sp1 @ lambda_matrix
my_d = mat_diff(P_matrix, lambda_matrix, 400)
for (i,name) in enumerate(univ_names):
    universe = srp.read(res_path).getUniv(univ_names[i],0,0)
    fine_flux[i] = universe.infExp['infFlx']/thickness
    fine_flux_unc[i] = universe.infUnc['infFlx']



# Obtain current and finite difference flux gradient from det file, compute results (res.m data is FT)
curr  = -np.flip(np.array(srp.read(det_path).detectors["curr"].tallies))
curr_relerr = 2*np.flip(np.array(srp.read(det_path).detectors["curr"].errors))
curr_abserr = np.multiply(curr, curr_relerr)
flux_gradient = (fine_flux[0] - fine_flux[1])/(thickness)           
Fick_current_mg = (my_d) @ flux_gradient
Fick_current_os = np.diag(inf_d) @ flux_gradient
Fick_current_cmm = np.diag(cmm_d) @ flux_gradient
mg_string = str("rel err mg = " +  str(round(np.linalg.norm((curr - Fick_current_mg), ord =1)/np.linalg.norm(curr,ord =1), 4)) )
os_string = str("rel err os = " +  str(round(np.linalg.norm((curr - Fick_current_os),ord =1)/np.linalg.norm(curr,ord =1), 4)) )
cmm_string = str("rel err cmm = " +  str(round(np.linalg.norm((curr - Fick_current_cmm), ord =1)/np.linalg.norm(curr,ord =1), 4)) )

rel_err_grad = np.sqrt((fine_flux[0] * fine_flux_unc[0])**2 + (fine_flux[1] * fine_flux_unc[1])**2) / np.abs(fine_flux[0] - fine_flux[1])
diff_parameter = np.multiply(flux_gradient, (1/inf_tot))/((fine_flux[0] + fine_flux[1])/(thickness))
print(diff_parameter)
#print(rel_err_grad)



plt.figure(figsize=(16, 12))
plt.xscale('log')
plt.yscale('log')
ax = plt.gca()
ax.set_ylim(1, 500000)
plt.step(np.flip(groups), np.r_[np.flip(curr), np.flip(curr)[-1]], where='post', label='Reference Current', linewidth=2)
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_os), np.flip(Fick_current_os)[-1]], where='post', label=os_string, linewidth=1)
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_mg), np.flip(Fick_current_mg)[-1]], where='post', label=mg_string, linewidth=1)
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_cmm), np.flip(Fick_current_cmm)[-1]], where='post', label=cmm_string, linewidth=1)
plt.rc('legend',fontsize=20)
plt.tick_params(axis='both', labelsize=20)
plt.xlabel('Energy (MeV)', fontsize = 20)
plt.ylabel('Current', fontsize = 20)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig(plot_path)
#plt.show()



