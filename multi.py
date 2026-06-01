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
group_number = 69
[superfine, fine, thick] = [0.01, 0.1, 0.5]
[epithermal_cutoff, thermal_cutoff] = [15, 69]
#univ_names = ['det_cu5', 'det_cu6', 'det_cu1', 'det_cu2', 'det_cu3', 'det_cu4']
univ_names = ['det_cu5', 'det_cu6', 'det_cu3', 'det_cu4', 'det_cu3', 'det_cu4']    #for 2 det
if(group_number == 30):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/30g/30g_watt_multi/30g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/30g/30g_watt_multi/30g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/30g/cmm_30g_watt/cmm_res.m"
    plot_path = "/home/gburgio/Diffusion/diffusion_paper/30g/30g_watt_multi/nome.png"
if(group_number == 69):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_watt_highgrad/69g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_watt_highgrad/69g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/69g/cmm_69g_watt/cmm_res.m"
    plot_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_watt_highgrad/nome.png"
if(group_number == 172):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/172g/172g_watt_highgrad/172g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/172g/172g_watt_highgrad/172g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/172g/cmm_172g_watt/cmm_res.m"
    plot_path = "/home/gburgio/Diffusion/diffusion_paper/172g/172g_watt_highgrad/nome.png"



# Obtain diffusion coefficients from output files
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
[superfine_flux_gradient, superfine_flux] = [(flux_data[2] - flux_data[3])/(superfine**2), (flux_data[2] + flux_data[3])/(superfine**2)]            
[fine_flux_gradient, fine_flux] = [(flux_data[4] - flux_data[5])/(fine**2), (flux_data[4] + flux_data[5])/(fine**2)]            
[thick_flux_gradient, thick_flux]  = [(flux_data[0] - flux_data[1])/(thick**2), (flux_data[0] + flux_data[1])/(thick**2)]            
[flux_gradient, flux] = [np.zeros(group_number), np.zeros(group_number)]
[flux_gradient[:epithermal_cutoff], flux[:epithermal_cutoff]] = [thick_flux_gradient[:epithermal_cutoff], thick_flux[:epithermal_cutoff]]
[flux_gradient[epithermal_cutoff:thermal_cutoff], flux[epithermal_cutoff:thermal_cutoff]] = [fine_flux_gradient[epithermal_cutoff:thermal_cutoff], fine_flux[epithermal_cutoff:thermal_cutoff]]
[flux_gradient[thermal_cutoff:], flux[thermal_cutoff:]] = [superfine_flux_gradient[thermal_cutoff:], superfine_flux[thermal_cutoff:]]
#flux_gradient[:epithermal_cutoff] = curr[:epithermal_cutoff]/cmm_d[:epithermal_cutoff]    #for debugging


print(fine_flux_gradient)
print(thick_flux_gradient)


Fick_current_mg = (my_d) @ flux_gradient
Fick_current_os = np.diag(inf_d) @ flux_gradient
Fick_current_cmm = np.diag(cmm_d) @ flux_gradient
rel_err_grad = np.sqrt((fine_flux[0] * fine_flux_unc[0])**2 + (fine_flux[1] * fine_flux_unc[1])**2) / np.abs(fine_flux[0] - fine_flux[1])
mg_string = str("rel err mg = " +  str(round(np.linalg.norm((curr - Fick_current_mg), ord =1)/np.linalg.norm(curr,ord =1), 4)) )
os_string = str("rel err os = " +  str(round(np.linalg.norm((curr - Fick_current_os),ord =1)/np.linalg.norm(curr,ord =1), 4)) )
cmm_string = str("rel err cmm = " +  str(round(np.linalg.norm((curr - Fick_current_cmm), ord =1)/np.linalg.norm(curr,ord =1), 4)) )
group_sizes = -np.diff(groups)
[curr_distr, mg_curr_distr, os_curr_distr, cmm_curr_distr] = [curr/group_sizes, Fick_current_mg/group_sizes, Fick_current_os/group_sizes, Fick_current_cmm/group_sizes]
diff_parameter = np.multiply(flux_gradient, (1/inf_tot))/(flux)
#print(diff_parameter)


plt.figure(figsize=(16, 12))
plt.xscale('log')
plt.yscale('log')
ax = plt.gca()
ax.set_ylim(1, 500000)
plt.step(np.flip(groups), np.r_[np.flip(curr), np.flip(curr)[-1]], where='post', label='Reference Current', linewidth=2)
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_os), np.flip(Fick_current_os)[-1]], where='post', label=os_string, linewidth=1)
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_mg), np.flip(Fick_current_mg)[-1]], where='post', label=mg_string, linewidth=1)
plt.step(np.flip(groups), np.r_[np.flip(Fick_current_cmm), np.flip(Fick_current_cmm)[-1]], where='post', label=cmm_string, linewidth=1)
#plt.step(np.flip(groups), np.r_[np.flip(curr_distr), np.flip(curr_distr)[-1]], where='post', label='Reference Current', linewidth=2)
#plt.step(np.flip(groups), np.r_[np.flip(os_curr_distr), np.flip(os_curr_distr)[-1]], where='post', label=os_string, linewidth=1)
#plt.step(np.flip(groups), np.r_[np.flip(mg_curr_distr), np.flip(mg_curr_distr)[-1]], where='post', label=mg_string, linewidth=1)
#plt.step(np.flip(groups), np.r_[np.flip(cmm_curr_distr), np.flip(cmm_curr_distr)[-1]], where='post', label=cmm_string, linewidth=1)
plt.rc('legend',fontsize=20)
plt.tick_params(axis='both', labelsize=20)
plt.xlabel('Energy (MeV)', fontsize = 20)
plt.ylabel('Current', fontsize = 20)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig(plot_path)
#plt.show()

