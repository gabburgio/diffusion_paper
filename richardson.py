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
group_number = 175
[fine, coarse] = [ 0.5, 1]
if(group_number == 30):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/30g/30g_watt_multi/30g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/30g/30g_watt_multi/30g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/30g/cmm_30g_watt/cmm_res.m"
    plot_path = "/home/gburgio/Diffusion/diffusion_paper/30g/30g_watt_multi/nome.png"
if(group_number == 69):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_symmetric/69g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_symmetric/69g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/69g/cmm_69g_watt/cmm_res.m"
    plot_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_symmetric/nome.png"
if(group_number == 172):
    res_path = "/home/gburgio/Diffusion/172g/172g_watt/172g_res.m"
    det_path = "/home/gburgio/Diffusion/172g/172g_watt/172g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/172g/cmm_172g_watt/cmm_res.m"
    plot_path = "/home/gburgio/Diffusion/172g/172g_watt/nome.png"
if(group_number == 175):
    res_path = "/home/gburgio/projects/diffusion_paper/175g/175g/175g_res.m"
    det_path = "/home/gburgio/projects/diffusion_paper/175g/175g/175g_det0.m"
    cmm_path = "/home/gburgio/projects/diffusion_paper/175g/cmm_175g_watt/cmm_res.m"
    plot_path = "/home/gburgio/projects/diffusion_paper/175g/175g/nome_coarse.png"




# Obtain diffusion coefficients from output files
univ_names = ['det_cu5', 'det_cu6', 'det_cu3', 'det_cu4']     #Coarse, fine
inf_d = [np.zeros(group_number) for _ in range(len(univ_names))]
my_d = [np.zeros((group_number,group_number)) for _ in range(len(univ_names))]
cmm_universe = (srp.read(cmm_path).getUniv('0',0,0))
flux_data = [np.zeros(group_number) for _ in range(len(univ_names))]
fine_flux_unc = [np.zeros(group_number) for _ in range(len(univ_names))]
[cmm_d, groups] = [cmm_universe.gc['cmmDiffcoef'], cmm_universe.groups]
(inf_tot, inf_d) = (cmm_universe.infExp['infTot'], cmm_universe.infExp['infDiffcoef'])
inf_sp1 = np.transpose(cmm_universe.infExp['infSp1'].reshape(group_number,group_number))
lambda_matrix = np.diag(1/inf_tot)
P_matrix = inf_sp1 @ lambda_matrix
my_d = mat_diff(P_matrix, lambda_matrix, 400)
for (i,name) in enumerate(univ_names):
    universe = srp.read(res_path).getUniv(univ_names[i],0,0)
    flux_data[i] = universe.infExp['infFlx']
    fine_flux_unc[i] = universe.infUnc['infFlx']



#Obtain flux gradient and current
curr  = -np.flip(np.array(srp.read(det_path).detectors["curr"].tallies))
[fine_flux_gradient, fine_flux] = [(flux_data[2] - flux_data[3])/(fine**2), (flux_data[2] + flux_data[3])/(fine**2)]            
[coarse_flux_gradient, coarse_flux]  = [(flux_data[0] - flux_data[1])/(coarse**2), (flux_data[0] + flux_data[1])/(coarse**2)]            
flux_gradient = (fine_flux_gradient - coarse_flux_gradient*((fine/coarse)**2))/(1-((fine/coarse)**2))
#flux_gradient = ( coarse_flux_gradient - fine_flux_gradient*((fine/coarse)**2))/(1-((fine/coarse)**2))



Fick_current_mg = (my_d) @ flux_gradient
Fick_current_os = np.diag(inf_d) @ flux_gradient
Fick_current_cmm = np.diag(cmm_d) @ flux_gradient
mg_string = str("rel err mg = " +  str(round(np.linalg.norm((curr - Fick_current_mg), ord =1)/np.linalg.norm(curr,ord =1), 4)) )
os_string = str("rel err os = " +  str(round(np.linalg.norm((curr - Fick_current_os),ord =1)/np.linalg.norm(curr,ord =1), 4)) )
cmm_string = str("rel err cmm = " +  str(round(np.linalg.norm((curr - Fick_current_cmm), ord =1)/np.linalg.norm(curr,ord =1), 4)) )
#diff_parameter = np.multiply(flux_gradient, (1/inf_tot))/(flux)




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

