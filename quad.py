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
group_number = 70
thickness = 0.6
if(group_number == 70):
    res_path = "/home/gburgio/projects/diffusion_paper/70g/70g_quad/70g_res.m"
    det_path = "/home/gburgio/projects/diffusion_paper/70g/70g_quad/70g_det0.m"
    cmm_path = "/home/gburgio/projects/diffusion_paper/70g/cmm_70g_watt/cmm_res.m"
    plot_path = "/home/gburgio/projects/diffusion_paper/70g/70g_quad/nome.png"



# Obtain diffusion coefficients from output files
univ_names = ['det_cu1', 'det_cu2', 'det_cu3']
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
curr1  = -np.flip(np.array(srp.read(det_path).detectors["curr1"].tallies))
curr2  = -np.flip(np.array(srp.read(det_path).detectors["curr2"].tallies))

flux_gradient_1 = (flux_data[1]-flux_data[0])/(thickness**2)
flux_gradient_2 = (flux_data[2]-flux_data[1])/(thickness**2)
Fick_current_mg_1 = -(my_d) @ flux_gradient_1
Fick_current_mg_2 = -(my_d) @ flux_gradient_2
Fick_current_cmm_1 = -np.diag(cmm_d) @ flux_gradient_1
Fick_current_cmm_2 = -np.diag(cmm_d) @ flux_gradient_2

net_reference_current = curr2 - curr1
net_current_mg = Fick_current_mg_2 - Fick_current_mg_1
net_current_cmm = Fick_current_cmm_2 - Fick_current_cmm_1


print(np.linalg.norm(curr2))
print(np.linalg.norm(curr1))


mg_string = str("rel err mg = " +  str(round(np.linalg.norm((net_reference_current - net_current_mg), ord =1)/np.linalg.norm(net_reference_current,ord =1), 4)) )
#os_string = str("rel err os = " +  str(round(np.linalg.norm((curr - Fick_current_os),ord =1)/np.linalg.norm(curr,ord =1), 4)) )
cmm_string = str("rel err cmm = " +  str(round(np.linalg.norm((net_reference_current - net_current_cmm), ord =1)/np.linalg.norm(net_reference_current,ord =1), 4)) )
#diff_parameter = np.multiply(flux_gradient, (1/inf_tot))/(flux)




plt.figure(figsize=(16, 12))
plt.xscale('log')
plt.yscale('log')
ax = plt.gca()
ax.set_ylim(1, 500000)
plt.step(np.flip(groups), np.r_[np.flip(net_reference_current), np.flip(net_reference_current)[-1]], where='post', label='Reference Current', linewidth=2)
#plt.step(np.flip(groups), np.r_[np.flip(Fick_current_os), np.flip(Fick_current_os)[-1]], where='post', label=os_string, linewidth=1)
plt.step(np.flip(groups), np.r_[np.flip(net_current_mg), np.flip(net_current_mg)[-1]], where='post', label=mg_string, linewidth=1)
plt.step(np.flip(groups), np.r_[np.flip(net_current_cmm), np.flip(net_current_cmm)[-1]], where='post', label=cmm_string, linewidth=1)
plt.rc('legend',fontsize=20)
plt.tick_params(axis='both', labelsize=20)
plt.xlabel('Energy (MeV)', fontsize = 20)
plt.ylabel('Current', fontsize = 20)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig(plot_path)
#plt.show()

