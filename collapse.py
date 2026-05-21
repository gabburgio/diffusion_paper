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


#Select case
fine_group_number = 168
coarse_group_number = 2

if(fine_group_number == 168 and coarse_group_number==2):
    fine_res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/fine/fine_res.m"
    fine_det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/fine/fine_det0.m"
    fine_cmm_path  = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_watt_TSL/cmm_res.m"
    #fine_res_path = "/home/gburgio/projects/diffusion_paper/finite/fine/fine_res.m"
    #fine_det_path = "/home/gburgio/projects/diffusion_paper/finite/fine/fine_det0.m"
    #fine_cmm_path  ="/home/gburgio/projects/diffusion_paper/finite/cmm_168/cmm_res.m"
    thermal_cutoff = 131

if(fine_group_number == 30 and coarse_group_number==2):
    fine_res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/30g_dir_fine_grad/30g_res.m"
    fine_det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/30g_dir_watt_TSL/30g_det0.m"
    fine_cmm_path  = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_30g_watt_TSL/cmm_res.m"
    thermal_cutoff = 27



# Obtain All Fine Data
univ_names = ['det_cu1', 'det_cu2']
fine_my_d = [np.zeros((fine_group_number,fine_group_number)) for _ in range(len(univ_names))]
fine_flux = [np.zeros(fine_group_number) for _ in range(len(univ_names))]
for (i,name) in enumerate(univ_names):
    universe = srp.read(fine_res_path).getUniv(univ_names[i],0,0)
    inf_tot = universe.infExp['infTot']
    inf_sp1 = np.transpose(universe.infExp['infSp1'].reshape(fine_group_number,fine_group_number))

    #Sp1 error estimation
    #inf_sp1_err = np.transpose(universe.infUnc['infSp1'].reshape(fine_group_number,fine_group_number))
    #abs_err_sp1 = np.multiply(inf_sp1, inf_sp1_err)
    #weighted_err_sp1 = np.average(abs_err_sp1/np.average(inf_sp1))
    #unweighted_err_sp1 = np.average(inf_sp1_err)
    #print(weighted_err_sp1)
    #print(unweighted_err_sp1)

    lambda_matrix = np.diag(1/inf_tot)
    P_matrix = inf_sp1 @ lambda_matrix
    fine_my_d[i] = mat_diff(P_matrix, lambda_matrix, 200)
    fine_flux[i] = universe.infExp['infFlx']

avg_fine_my_d = (fine_my_d[0] + fine_my_d[1])/2
avg_fine_flux = (fine_flux[0] + fine_flux[1])/2
fine_gradient = (fine_flux[0] - fine_flux[1])/2
fine_current = np.flip(srp.read(fine_det_path).detectors["curr"].tallies)   #current is the only det data, hence the only TF which needs flipping
fine_cmm_d =  (srp.read(fine_cmm_path).getUniv('0',0,0)).gc['cmmDiffcoef']

#Obtain All Coarse Data (everything is FT now)
coarse_my_d = np.zeros((2,2))
coarse_my_d[0,0] = np.sum(np.dot(avg_fine_my_d[:thermal_cutoff, :thermal_cutoff]  , avg_fine_flux[:thermal_cutoff])) / np.sum(avg_fine_flux[:thermal_cutoff])  #FF
coarse_my_d[0,1] = np.sum(np.dot(avg_fine_my_d[thermal_cutoff:, :thermal_cutoff]  , avg_fine_flux[:thermal_cutoff])) / np.sum(avg_fine_flux[:thermal_cutoff])  #FT
coarse_my_d[1,0] = np.sum(np.dot(avg_fine_my_d[:thermal_cutoff, thermal_cutoff:]  , avg_fine_flux[thermal_cutoff:])) / np.sum(avg_fine_flux[thermal_cutoff:])  #TF
coarse_my_d[1,1] = np.sum(np.dot(avg_fine_my_d[thermal_cutoff:, thermal_cutoff:]  , avg_fine_flux[thermal_cutoff:])) / np.sum(avg_fine_flux[thermal_cutoff:])  #TT

collapsed_cmm_d = np.zeros(2)
collapsed_cmm_d[0] = np.dot(fine_cmm_d[:thermal_cutoff], avg_fine_flux[:thermal_cutoff]) / np.sum(avg_fine_flux[:thermal_cutoff])    #F
collapsed_cmm_d[1] = np.dot(fine_cmm_d[thermal_cutoff:], avg_fine_flux[thermal_cutoff:]) / np.sum(avg_fine_flux[thermal_cutoff:])    #T

collapsed_current =  np.zeros(2)
collapsed_current[0] = -np.sum(fine_current[:thermal_cutoff])
collapsed_current[1] = -np.sum(fine_current[thermal_cutoff:])

collapsed_flux_gradient =  np.zeros(2)
collapsed_flux_gradient[0] = -np.sum(fine_gradient[:thermal_cutoff])
collapsed_flux_gradient[1] = -np.sum(fine_gradient[thermal_cutoff:])

#Compute currents
Fick_current_mg = - (coarse_my_d) @ collapsed_flux_gradient
Fick_current_cmm_collapsed = -np.diag(collapsed_cmm_d) @ collapsed_flux_gradient
print(collapsed_current)
print(Fick_current_mg)
print(Fick_current_cmm_collapsed)

#print(coarse_my_d)
#print(collapsed_cmm_d)
#print(Fick_current_cmm_collapsed)














#print(Fick_current_cmm)
#coarse_cmm_d  = np.flip((srp.read(coarse_cmm_path).getUniv('0',0,0)).gc['cmmDiffcoef'])
#Fick_current_cmm = -np.diag(coarse_cmm_d) @ collapsed_flux_gradient
#gradient_collapsed_cmm_d = np.zeros(2)
#gradient_collapsed_cmm_d[0] = np.dot(fine_cmm_d[thermal_cutoff:], fine_gradient[thermal_cutoff:]) / np.sum(fine_gradient[thermal_cutoff:])
#gradient_collapsed_cmm_d[1] = np.dot(fine_cmm_d[:thermal_cutoff], fine_gradient[:thermal_cutoff]) / np.sum(fine_gradient[:thermal_cutoff])
#Fick_current_gradient_collapsed_cmm = -np.diag(gradient_collapsed_cmm_d) @ collapsed_flux_gradient
