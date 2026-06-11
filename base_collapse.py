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
fine_group_number = 69
coarse_group_number = 2
if(fine_group_number == 168 and coarse_group_number==2):
    fine_res_path = "/home/gburgio/Diffusion/diffusion_paper/fine/fine_10cm_wtsl_high/fine_res.m"
    fine_det_path = "/home/gburgio/Diffusion/diffusion_paper/fine/fine_10cm_wtsl_high/fine_det0.m"
    fine_cmm_path = "/home/gburgio/Diffusion/diffusion_paper/fine/cmm_wtsl_168/cmm_res.m"
    thermal_cutoff = 131
if(fine_group_number == 69 and coarse_group_number==2):
    fine_cmm_path = "/home/gburgio/Diffusion/diffusion_paper/69g/cmm_69g_watt/cmm_res.m"
    thermal_cutoff = 46



# Obtain All Fine Data
universe = srp.read(fine_cmm_path).getUniv('0',0,0)
inf_tot = universe.infExp['infTot']
inf_sp1 = np.transpose(universe.infExp['infSp1'].reshape(fine_group_number,fine_group_number))
lambda_matrix = np.diag(1/inf_tot)
P_matrix = inf_sp1 @ lambda_matrix
fine_my_d = mat_diff(P_matrix, lambda_matrix, 200)
fine_flux = universe.infExp['infFlx']
fine_cmm_d =  (srp.read(fine_cmm_path).getUniv('0',0,0)).gc['cmmDiffcoef']
fine_inf_d =  (srp.read(fine_cmm_path).getUniv('0',0,0)).infExp['infDiffcoef']



#Obtain All Coarse Data (everything is FT now)
coarse_my_d = np.zeros((2,2))
coarse_my_d[0,0] = np.sum(np.dot(fine_my_d[:thermal_cutoff, :thermal_cutoff]  , fine_flux[:thermal_cutoff])) / np.sum(fine_flux[:thermal_cutoff])  #FF
coarse_my_d[0,1] = np.sum(np.dot(fine_my_d[thermal_cutoff:, :thermal_cutoff]  , fine_flux[:thermal_cutoff])) / np.sum(fine_flux[:thermal_cutoff])  #FT
coarse_my_d[1,0] = np.sum(np.dot(fine_my_d[:thermal_cutoff, thermal_cutoff:]  , fine_flux[thermal_cutoff:])) / np.sum(fine_flux[thermal_cutoff:])  #TF
coarse_my_d[1,1] = np.sum(np.dot(fine_my_d[thermal_cutoff:, thermal_cutoff:]  , fine_flux[thermal_cutoff:])) / np.sum(fine_flux[thermal_cutoff:])  #TT

collapsed_cmm_d = np.zeros(2)
collapsed_cmm_d[0] = np.dot(fine_cmm_d[:thermal_cutoff], fine_flux[:thermal_cutoff]) / np.sum(fine_flux[:thermal_cutoff])    #F
collapsed_cmm_d[1] = np.dot(fine_cmm_d[thermal_cutoff:], fine_flux[thermal_cutoff:]) / np.sum(fine_flux[thermal_cutoff:])    #T

collapsed_inf_d = np.zeros(2)
collapsed_inf_d[0] = np.dot(fine_inf_d[:thermal_cutoff], fine_flux[:thermal_cutoff]) / np.sum(fine_flux[:thermal_cutoff])    #F
collapsed_inf_d[1] = np.dot(fine_inf_d[thermal_cutoff:], fine_flux[thermal_cutoff:]) / np.sum(fine_flux[thermal_cutoff:])    #T



print(coarse_my_d)
print(collapsed_cmm_d)
print(collapsed_inf_d)



