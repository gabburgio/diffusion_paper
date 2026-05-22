import serpentTools as srp
import numpy as np
import matplotlib.pyplot as plt



def mat_diff(P_matrix, lambda_matrix, n):
    sum_mat = lambda_matrix.copy()
    current_power = np.eye(P_matrix.shape[0])
    for m in range(1,n):
        current_power = np.dot(current_power, P_matrix)
        sum_mat += lambda_matrix.copy() @ current_power
        
    return sum_mat/3


#res_path = "/home/gburgio/Desktop/Physor/downloads/hydrogen/tsl_172/hydrogen_res.m"
#res_path = "/home/gburgio/Desktop/Physor/downloads/hydrogen/finest_20/hydrogen_res.m"
#res_path = "/home/gburgio/Diffusion/diffusion_paper/hydrogen/watt/hydrogen_res.m"
res_path = "/home/gburgio/projects/diffusion_paper/hydrogen/watt/hydrogen_res.m"


universe = srp.read(res_path).getUniv('0',0,0)
groups = universe.groups
(inf_tot, cmm_d, inf_d) = (universe.infExp['infTot'], universe.gc['cmmDiffcoef'], universe.infExp['infDiffcoef'])
group_number = len(inf_tot)
inf_sp1 = np.transpose(universe.infExp['infSp1'].reshape(group_number,group_number))

lambda_matrix = np.diag(1/inf_tot)
P_matrix = np.dot(inf_sp1, lambda_matrix)
my_d = mat_diff(P_matrix, lambda_matrix, 400)



flux = universe.infExp['infMicroFlx']
thermal_cutoff = 131

dtt = np.sum(np.dot(my_d[thermal_cutoff:, thermal_cutoff:]  , flux[thermal_cutoff:])) / np.sum(flux[thermal_cutoff:])
dft = np.sum(np.dot(my_d[thermal_cutoff:, :thermal_cutoff-1]  , flux[:thermal_cutoff-1])) / np.sum(flux[:thermal_cutoff-1])
dtf = np.sum(np.dot(my_d[:thermal_cutoff-1, thermal_cutoff:]  , flux[thermal_cutoff:])) / np.sum(flux[thermal_cutoff:])
dff = np.sum(np.dot(my_d[:thermal_cutoff-1, :thermal_cutoff-1]  , flux[:thermal_cutoff-1])) / np.sum(flux[:thermal_cutoff-1])
print(dtt, dtf, dft, dff)

cmmtt = np.dot(cmm_d[thermal_cutoff:]  , flux[thermal_cutoff:]) / np.sum(flux[thermal_cutoff:])
cmmff = np.dot(cmm_d[:thermal_cutoff-1]  , flux[:thermal_cutoff-1]) / np.sum(flux[:thermal_cutoff-1])

print(cmmtt, cmmff)

inftt = np.dot(inf_d[thermal_cutoff:]  , flux[thermal_cutoff:]) / np.sum(flux[thermal_cutoff:])
infff = np.dot(inf_d[:thermal_cutoff-1]  , flux[:thermal_cutoff-1]) / np.sum(flux[:thermal_cutoff-1])

#print(inftt, infff)
#
#thermal_flux = np.sum(flux[thermal_cutoff:])
#fast_flux = np.sum(flux[:thermal_cutoff-1])
#total_flux = fast_flux + thermal_flux
#flux_ratios = [fast_flux/total_flux, thermal_flux/total_flux]
#
#print(flux_ratios)




#slicing_index = group_number
#plt.figure(figsize=(16, 10))
#plt.xscale('log')
#plt.plot(np.flip(groups[-slicing_index:]), np.flip(inf_d[-slicing_index:]), label='Outscatter D(E)', linewidth=2)
#plt.plot(np.flip(groups[-slicing_index:]), np.flip(my_d[-slicing_index:]), label='Multigroup D(E)', linewidth=2)
#plt.plot(np.flip(groups[-slicing_index:]), np.flip(cmm_d[-slicing_index:]), label='CMM D(E)', linewidth=2)
#plt.rc('legend',fontsize=35)
#plt.tick_params(axis='both', labelsize=30)
#plt.xlabel('Energy (MeV)', fontsize = 35)
#plt.ylabel('Diffusion Coefficient', fontsize = 35)
#plt.legend()
#plt.grid(True, linestyle='--', alpha=0.6)
#plt.tight_layout()
#plt.show()