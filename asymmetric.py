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
det_names = ['flux1', 'flux2', 'flux3', 'flux4', 'flux5', 'flux6', 'flux7', 'flux8', 'flux9', 'flux10']
det_sizes = [2.5, 0.5, 1.5, 0.5, 1, 0.5, 0.5, 0.5, 0.1, 0.1]
cutoffs = [0, 0, 0, 0, 15, 69]
if(group_number == 69):
    res_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_dets/69g_res.m"
    det_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_dets/69g_det0.m"
    cmm_path = "/home/gburgio/Diffusion/diffusion_paper/69g/cmm_69g_watt/cmm_res.m"
    plot_path = "/home/gburgio/Diffusion/diffusion_paper/69g/69g_dets/nome.png"


#Obtain the various diffusion coefficients for the infinite medium
inf_d = [np.zeros(group_number) for _ in range(len(det_names))]
my_d = [np.zeros((group_number,group_number)) for _ in range(len(det_names))]
cmm_universe = (srp.read(cmm_path).getUniv('0',0,0))
[cmm_d, groups] = [cmm_universe.gc['cmmDiffcoef'], cmm_universe.groups]
(inf_tot, inf_d) = (cmm_universe.infExp['infTot'], cmm_universe.infExp['infDiffcoef'])
inf_sp1 = np.transpose(cmm_universe.infExp['infSp1'].reshape(group_number,group_number))
lambda_matrix = np.diag(1/inf_tot)
P_matrix = inf_sp1 @ lambda_matrix
my_d = mat_diff(P_matrix, lambda_matrix, 400)


#Obtain flux gradients and current
flux_data = [np.zeros(group_number) for _ in range(len(det_names))]
fine_flux_unc = [np.zeros(group_number) for _ in range(len(det_names))]
for (i,name) in enumerate(det_names):
    flux_data[i] = np.flip(srp.read(det_path).detectors[det_names[i]].tallies)
curr  = -np.flip(np.array(srp.read(det_path).detectors["curr"].tallies))
number_of_gradients = int(len(det_names)/2)
gradients = [np.zeros(group_number) for _ in range(number_of_gradients)]    #gradients go coarse to fine, flux data (from res.m) is FT
for i in range(number_of_gradients):
    gradients[i] = 2*(flux_data[2*i+1]/det_sizes[2*i+1] - flux_data[2*i]/det_sizes[2*i])/(det_sizes[2*i+1] + det_sizes[2*i])        
flux_gradient = np.zeros(group_number)
for i in range(number_of_gradients):
    flux_gradient[cutoffs[i]:cutoffs[i+1]] = gradients[i][cutoffs[i]:cutoffs[i+1]]


#flux_gradient[cutoffs[0]:cutoffs[1]] = (gradients[1][cutoffs[0]:cutoffs[1]] - gradients[1][cutoffs[0]:cutoffs[1]])/(1 - )


Fick_current_mg = - (my_d) @ flux_gradient
Fick_current_os = - np.diag(inf_d) @ flux_gradient
Fick_current_cmm = - np.diag(cmm_d) @ flux_gradient
mg_string = str("rel err mg = " +  str(round(np.linalg.norm((curr - Fick_current_mg), ord =1)/np.linalg.norm(curr,ord =1), 4)) )
os_string = str("rel err os = " +  str(round(np.linalg.norm((curr - Fick_current_os),ord =1)/np.linalg.norm(curr,ord =1), 4)) )
cmm_string = str("rel err cmm = " +  str(round(np.linalg.norm((curr - Fick_current_cmm), ord =1)/np.linalg.norm(curr,ord =1), 4)) )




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

