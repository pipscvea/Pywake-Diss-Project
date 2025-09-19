
import xarray as xr
import pandas as pd
import matplotlib.pyplot as plt

from py_wake import NOJ
from py_wake.site import UniformWeibullSite
from turbinemodels import *
xr.set_options(display_expand_data=False)
from key_funcs import csv_wind_extract, csv_farm_model
from farms import tritonknoll

def Directional(farm):
    D = 107
    shiftx = 6
    shifty = 5
    ## Extracting from CSV file
    filename, maxy, windTurbines, winddatafilename = farm[0], farm[1], farm[2], farm[3]
    speeds, directions, freq =  csv_wind_extract(winddatafilename)
    xsim, ysim = csv_farm_model(filename, maxy)
    xD = [(xsim[i]/D) - shiftx for i in range(len(xsim))]
    yD = [(ysim[i]/D) - shifty for i in range(len(ysim))]
    
  # Establishing site profile  
    shapes = []
    scales = []
    for count in range(len(directions)):
#         shapes.append(fitweibull(freq4weib(count, speeds, freq))[0])
#         scales.append(fitweibull(freq4weib(count, speeds, freq))[1])
        scales.append(8.2)
        shapes.append(2.1)
        
#     f = [((sum(sub))/8760) for sub in freq]
    f = [1/16 for i in freq]
    totalwith = 0
    totalwithout = 0


    site = UniformWeibullSite(p_wd = f,                         # sector frequencies
                              a = scales,  # Weibull scale parameter
                              k = shapes,     # Weibull shape parameter
                              ti = 0.1                                          # turbulence intensity, optional
                             )
    
    wf_model = NOJ(site, windTurbines)
    sim_res = wf_model(xsim, ysim,     # wind turbine positions
                       wd=site.default_wd,  # Wind direction
                       ws=8,  # Wind speed
                      )
    
    wakeloss = [sim_res.aep(with_wake_loss=True)[i] for i in range(len(site.default_ws))]
    nowakeloss = [sim_res.aep(with_wake_loss=False)[i] for i in range(len(site.default_ws))]
#     wakeloss = sim_res.aep(with_wake_loss=True)[8]
#     nowakeloss = sim_res.aep(with_wake_loss=False)[8]
    aep = 100 * (sum(nowakeloss) - sum(wakeloss)) / (sum(nowakeloss))
#     aep = 100 * (nowakeloss - wakeloss) / (nowakeloss)

#     aep = sim_res.aep()[2]
    ax1, ax2 = plt.subplots(1,2, figsize=(12,4))[1]
    ax1.plot(site.default_wd, aep)
    ax1.set_xlabel('Wind direction, °')
    ax1.set_ylabel('AEP, GWh')
    ax1.set_ylabel('Wake Loss, %')
    ax1.set_title("Wake losses in wind directions for 12m/s wind speed")
    marker = [5 for i in range(len(xD))]
    ax2.scatter(xD,yD, c='black', s=marker)
    ax2.set_aspect('equal', adjustable='box')
#     sim_res.flow_map().plot_wake_map(ax=ax2)
    ax2.set_xlabel('x, D')
    ax2.set_ylabel('y, D')
#     ax2.set_xlim((-4,4))
    ax2.set_title("Hornsea 1&2 Plot")
    
    return

Directional(tritonknoll)