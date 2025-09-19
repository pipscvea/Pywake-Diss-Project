import xarray as xr


from py_wake.utils.profiling import timeit, profileit
from py_wake.utils.plotting import setup_plot
xr.set_options(display_expand_data=False)

from py_wake import NOJ
from py_wake.site import UniformWeibullSite
from turbinemodels import *
import matplotlib.pyplot as plt
from key_funcs import csv_wind_extract, csv_farm_model, freq4weib, fitweibull

def indiTurbSim(farm, turbnum):

    ## Extracting from CSV file
    filename, maxy, windTurbines, winddatafilename = farm[0], farm[1], farm[2], farm[3]
    speeds, directions, freq =  csv_wind_extract(winddatafilename)
    xsim, ysim = csv_farm_model(filename, maxy)
    angle = [i for i in range(0, 360)]
    
  # Establishing site profile  
    shapes = []
    scales = []
    for count in range(len(directions)):
        shapes.append(fitweibull(freq4weib(count, speeds, freq))[0])
        scales.append(fitweibull(freq4weib(count, speeds, freq))[1])
        
    f = [((sum(sub))/8760) for sub in freq]
    totalwith = 0
    totalwithout = 0


    site = UniformWeibullSite(p_wd = f,                         # sector frequencies
                              a = scales,  # Weibull scale parameter
                              k = shapes,     # Weibull shape parameter
                              ti = 0.1                                          # turbulence intensity, optional
                             )

    wf_model = NOJ(site, windTurbines)

    #this allows you to see what type of engineering models you are simulating
    print(wf_model)

    sim_res = wf_model(xsim, ysim,     # wind turbine positions
#                        type=0,   # Wind turbine types
                       wd=site.default_wd,  # Wind direction
                       ws=site.default_ws,  # Wind speed
                      )
    ax1, ax2 = plt.subplots(1,2, figsize=(12,4))[1]
    sim_res.Power.sel(wt=turbnum).T.plot(ax=ax1)

    ax1.set_xlabel('wind direction [deg]')
    ax1.set_ylabel('wind speed [m/s]')
    ax1.set_title("Investigating WT")
    windTurbines.plot(xsim,ysim, ax=ax2)
    ax2.plot(xsim[turbnum],ysim[turbnum],'or')
    ax2.set_xlabel('x [m]')
    print("For Wind turbine", turbnum)
    
    return sim_res