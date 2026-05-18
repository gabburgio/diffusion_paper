import serpentTools as srp
import numpy as np
import matplotlib.pyplot as plt

def mat_diff(P_matrix, lambda_matrix, n):
    sum_mat = lambda_matrix.copy()
    current_power = np.eye(P_matrix.shape[0])
    for m in range(1,n):
        current_power = np.dot(current_power, P_matrix.copy())
        #sum_mat += np.dot(lambda_matrix.copy(), current_power)
        sum_mat += lambda_matrix.copy() @ current_power
        
    return sum_mat/3


#Select case
group_number = 70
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
    res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/30g_dir_high/30g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/30g_dir_high/30g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_30g/cmm_res.m"
elif(group_number == 70):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/70g_fast/70g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/70g_fast/70g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_70g/cmm_res.m"


# Obtain diffusion coefficients from output files
univ_names = ['det_cu1', 'det_cu2']
inf_d = [np.zeros(group_number) for _ in range(len(univ_names))]
my_d = [np.zeros((group_number,group_number)) for _ in range(len(univ_names))]
cmm_universe = (srp.read(cmm_path).getUniv('0',0,0))
[cmm_d, groups] = [cmm_universe.gc['cmmDiffcoef'], cmm_universe.groups]
for (i,name) in enumerate(univ_names):
    universe = srp.read(res_path).getUniv(univ_names[i],0,0)
    (inf_tot, inf_d[i]) = (universe.infExp['infTot'], universe.infExp['infDiffcoef'])
    inf_sp1 = np.transpose(universe.infExp['infSp1'].reshape(group_number,group_number))
    lambda_matrix = np.diag(1/inf_tot)
    #P_matrix = np.dot(inf_sp1, lambda_matrix)
    P_matrix = inf_sp1 @ lambda_matrix
    my_d[i] = mat_diff(P_matrix, lambda_matrix, 200)


# Obtain current and finite difference flux gradient from det file, compute results
det = srp.read(det_path)
normalization_volume = 10000            #tallies are unnormalized, but they would be divided by the same number
normalization_surface = 10000
flux1 = np.flip(np.array(det.detectors["flux1"].tallies)) #must be flipped from (TF) to (FT) because Xs are (FT)
flux2 = np.flip(np.array(det.detectors["flux2"].tallies))
curr  = -np.flip(np.array(det.detectors["curr"].tallies))
flux_gradient = (flux2 - flux1)/1           #1 cm average dx [D]=1/cm 
average_my_d = (my_d[1] + my_d[0])/2
average_inf_d = (inf_d[1] + inf_d[0])/2
Fick_current_mg = - (average_my_d) @ flux_gradient
Fick_current_os = -np.diag(average_inf_d) @ flux_gradient
Fick_current_cmm = -np.diag(cmm_d) @ flux_gradient

#print(" ")
#print("ref current = ", curr)
#print("mg current = ", Fick_current_mg, " relative err = ", np.linalg.norm(curr - Fick_current_mg)/np.linalg.norm(curr))
#print("os current  = ", Fick_current_os, " relative err = ", np.linalg.norm(curr - Fick_current_os)/np.linalg.norm(curr))
#print("cmm current = ",Fick_current_cmm, " relative err = ", np.linalg.norm(curr - Fick_current_cmm)/np.linalg.norm(curr))


plt.figure(figsize=(16, 12))
plt.xscale('log')
plt.yscale('log')
plt.step(np.flip(groups), np.r_[np.flip(curr), np.flip(curr)[-1]], where='post', label='Reference Current', linewidth=2)
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_os), np.flip(Fick_current_os)[-1]], where='post', label='os current', linewidth=2)
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_mg), np.flip(Fick_current_mg)[-1]], where='post', label='Multigroup Current', linewidth=2)
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_cmm), np.flip(Fick_current_cmm)[-1]], where='post', label='cmm Current', linewidth=2)
plt.rc('legend',fontsize=20)
plt.tick_params(axis='both', labelsize=20)
plt.xlabel('Energy (MeV)', fontsize = 20)
plt.ylabel('Current', fontsize = 20)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("nome")

















