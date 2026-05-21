import serpentTools as srp
import numpy as np
import matplotlib.pyplot as plt



res_path = "/home/gburgio/Diffusion/diffusion_paper/finite/fine/fine_res.m"
det_path = "/home/gburgio/Diffusion/diffusion_paper/finite/fine/fine_det0.m"
cmm_path = "/home/gburgio/Diffusion/diffusion_paper/finite/cmm_168/cmm_res.m"
#res_path = "/home/gburgio/projects/diffusion_paper/finite/fine/fine_res.m"
#det_path = "/home/gburgio/projects/diffusion_paper/finite/fine/fine_det0.m"
#cmm_path = "/home/gburgio/projects/diffusion_paper/finite/cmm_168/cmm_res.m"
group_number = 168




univ_names = ['det_cu1', 'det_cu2']
fine_flux = [np.zeros(group_number) for _ in range(len(univ_names))]
for (i,name) in enumerate(univ_names):
    universe = srp.read(res_path).getUniv(univ_names[i],0,0)
    fine_flux[i] = universe.infExp['infMicroFlx']
    groups = universe.groups
norm_avg_fine_flux = (fine_flux[0] + fine_flux[1])/(2*np.sum(fine_flux[0] + fine_flux[1]))
norm_flux_grad = (fine_flux[0] - fine_flux[1])/(2*np.sum(fine_flux[0] - fine_flux[1]))
det = srp.read(det_path)
curr  = -np.flip(np.array(det.detectors["curr"].tallies))
norm_curr = curr/np.sum(curr)





plt.figure(figsize=(16, 12))
plt.xscale('log')
plt.yscale('log')
plt.step(np.flip(groups), np.r_[np.flip(norm_curr), np.flip(norm_curr)[-1]], where='post', label='Reference Current', linewidth=1)            
plt.step(np.flip(groups), np.r_[np.flip(norm_avg_fine_flux), np.flip(norm_avg_fine_flux)[-1]], where='post', label='fine flux', linewidth=1)  
plt.step(np.flip(groups), np.r_[np.flip(norm_flux_grad), np.flip(norm_flux_grad)[-1]], where='post', label='fine gradient', linewidth=1)  
#plt.step(np.flip(groups), np.r_[np.flip(norm_curr), np.flip(norm_curr)[-1]], where='post', label='Reference Current', linewidth=1)            
#plt.step(np.flip(groups), np.r_[np.flip(norm_avg_fine_flux), np.flip(norm_avg_fine_flux)[-1]], where='post', label='fine flux', linewidth=1)  
plt.rc('legend',fontsize=20)
plt.tick_params(axis='both', labelsize=20)
plt.xlabel('Energy (MeV)', fontsize = 20)
plt.ylabel('Current', fontsize = 20)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.3)
plt.tight_layout()
plt.savefig("nome")
#plt.show()
