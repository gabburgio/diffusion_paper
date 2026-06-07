import serpentTools as srp
import numpy as np
import matplotlib.pyplot as plt


det_path = "/home/gburgio/projects/diffusion_paper/175g/plot_dir/plot_det0.m"
detector = srp.read(det_path).detectors['discrete']

#print(detector.indexes)


#max_flux = max(np.max(detector.tallies[g]) for g in range(len(detector.grids["E"])))


for g in range(len(detector.grids["E"])):

    axes = plt.gca()
    axes.set_ylim(1, np.max(detector.tallies[g]))
    axes.set_xlim(-5.5, 5)
    #axes.set_ylim(1, max_flux)


    ax = detector.plot(
        fixed={'energy': g},
        xlabel='x [cm]',
        xdim='xmesh',
        ylabel='Flux',
        title=f'Energy group {g}',
        ax = axes
    )

    plt.savefig(f'175g/plot_dir/group_{g:03d}.png', dpi = 200)
    plt.close()






