import serpentTools as srp
import numpy as np
import matplotlib.pyplot as plt

def my_coeff(P_matrix, lambda_t, n):
    sum_array = lambda_t.copy()
    current_power = np.eye(P_matrix.shape[0])
    for m in range(1,n):
        current_power = np.dot(current_power, P_matrix)
        sum_array += np.dot(np.transpose(current_power), lambda_t.copy())
        
    return sum_array/3




#res_path = "/home/gburgio/Desktop/Physor/downloads/hydrogen/finest_20/hydrogen_res.m"
#res_path = "/home/gburgio/Desktop/Physor/downloads/hydrogen/tsl_172/hydrogen_res.m"
res_path = "/home/gburgio/Diffusion/hydrogen/watt/hydrogen_res.m"
#res_path = "/home/gburgio/Desktop/Physor/downloads/hydrogen/tsl_69/hydrogen_res.m"
#res_path = "/home/gburgio/Desktop/Physor/downloads/hydrogen/collapse/hydrogen_res.m"
#res_path = "/home/gburgio/Desktop/Physor/downloads/hydrogen/double_69/hydrogen_res.m"
#res_path = "/home/gburgio/Desktop/Physor/downloads/sodium/na_res.m"


r = srp.read(res_path)
universe = r.getUniv('0',0,0)
groups = universe.groups
(inf_tot, cmm_d, inf_d) = (universe.infExp['infTot'], universe.gc['cmmDiffcoef'], universe.infExp['infDiffcoef'])
group_number = len(inf_tot)
inf_sp1 = np.transpose(universe.infExp['infSp1'].reshape(group_number,group_number))


lambda_tot = 1/inf_tot
T_matrix = np.diag(inf_tot)
inv_T_matrix = np.linalg.inv(T_matrix)
Q_matrix = np.dot(inf_sp1, inv_T_matrix)
my_d = my_coeff(Q_matrix, lambda_tot, 400)


cmm_tcr = lambda_tot/(3*cmm_d)
inf_tcr = lambda_tot/(3*inf_d)
my_tcr = lambda_tot/(3*my_d)


slicing_index = group_number
plt.figure(figsize=(16, 10))
plt.xscale('log')
#plt.plot(np.flip(groups[-slicing_index:]), np.flip(inf_d[-slicing_index:]), label='Outscatter D(E)', linewidth=2)
#plt.plot(np.flip(groups[-slicing_index:]), np.flip(my_d[-slicing_index:]), label='Multigroup D(E)', linewidth=2)
#plt.plot(np.flip(groups[-slicing_index:]), np.flip(cmm_d[-slicing_index:]), label='CMM D(E)', linewidth=2)
plt.plot(np.flip(groups[-slicing_index:]), np.flip(inf_tcr[-slicing_index:]), label='Outscatter tcr', linewidth=2)
plt.plot(np.flip(groups[-slicing_index:]), np.flip(my_tcr[-slicing_index:]), label='Multigroup D(E)', linewidth=2)
plt.plot(np.flip(groups[-slicing_index:]), np.flip(cmm_tcr[-slicing_index:]), label='CMM tcr', linewidth=2)
plt.rc('legend',fontsize=35)
plt.tick_params(axis='both', labelsize=30)
plt.xlabel('Energy (MeV)', fontsize = 35)
plt.ylabel('Diffusion Coefficient', fontsize = 35)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("nome")


#print(cmm_d) 
#print(my_d)
#print(inf_d)

#thermal_cutoff = 135
#my_transX = 1/(3*my_d)
#flux = universe.infExp['infMicroFlx']
#collapsed_trans_1 = np.sum(np.dot(my_transX[thermal_cutoff:], flux[thermal_cutoff:]))/np.sum(flux[thermal_cutoff:])
#collapsed_d1 = 1/(3*collapsed_trans_1)
#collapsed_d1 = np.sum(np.dot(my_d[thermal_cutoff:], flux[thermal_cutoff:]))/np.sum(flux[thermal_cutoff:])
#print(collapsed_d1)
