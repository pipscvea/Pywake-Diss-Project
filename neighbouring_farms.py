from py_wake.wind_farm_models import PropagateDownwind
from py_wake.deficit_models import NOJDeficit
from py_wake import NOJ
from py_wake import WindTurbines

from py_wake.site import UniformWeibullSite
from py_wake.superposition_models import SquaredSum

import numpy as np
from key_funcs import csv_wind_extract, csv_farm_model, freq4weib, fitweibull
import matplotlib.pyplot as plt

from farms import *
from turbinemodels import *


#neighbouring arrays data
# combo = [first, neighbour, xseperation, yseperation]
burbo = [burbobank, burbobankextension, 10700, 2325]
hornsea = [hornsea1, hornsea2, 0, 0 ]
kentishflatscomb = [kentishflats, kentishflatsextension, 0, 0]
nysted = [rodsandI, rodsandII, 15000, -2000]
nystedadjust = [rodsandI, sheringhamshoalnysted, 12000, 0]

def neighbour(combo):

    farm, nfarm, xsep, ysep = combo

    filename, maxy, windTurb, winddatafilename = farm[0], farm[1], farm[2], farm[3]
    nfilename, nmaxy, nwindTurb, nwinddatafilename = nfarm[0], nfarm[1], nfarm[2], nfarm[3]

    speeds, directions, freq =  csv_wind_extract(winddatafilename)

    xsim, ysim = csv_farm_model(filename, maxy)
    nxsim, nysim = csv_farm_model(nfilename, nmaxy)
    print("Number of turbines: ",len(xsim))
    print("Number of extension turbines: ",len(nxsim))
    print("Total turbines: ", len(xsim)+len(nxsim))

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

    
    # setup current, neighbour and all positions
    wt_x, wt_y = xsim, ysim
    n_x, n_y = [nxsim[i]-xsep for i in range(len(nxsim))], [nysim[i]-ysep for i in range(len(nysim))]
#     n_x[4] +=1010
    all_x, all_y = np.r_[wt_x,n_x], np.r_[wt_y,n_y]
#     all_x[29] += 1010

    windTurbines = WindTurbines.from_WindTurbine_lst([windTurb,nwindTurb])
    windTurbines._names = ["Original ","Neighbour wind farm "]
    types = [0]*len(wt_x) + [1]*len(n_x)

    wf_model = PropagateDownwind(site, windTurbines,
                                 wake_deficitModel=NOJDeficit(),
                                 superpositionModel=SquaredSum())

    # Consider wd=270 +/- 30 deg only
    wd_lst = np.arange(0,359)

    wsp = 12
    wdir = 270

    plt.figure(figsize=(16, 6))
    wf_model(all_x, all_y, type=types, wd=wdir, ws=wsp, h=110).flow_map().plot_wake_map()
#     plt.xlim((-9000,-5000))
#     plt.ylim((1200,3000))
    plt.xlabel('x [m]')
    plt.ylabel('y [m]')
    plt.title('Wake map for'+ f' {wdir} deg and {wsp} m/s')
    
    
    noj = NOJ(
                site,
                windTurbines,
                k=0.05,
                superpositionModel=SquaredSum(),
                deflectionModel=None,
                turbulenceModel=None,                        ## NOJ does not need turbulenceModel
#                 groundModel=Mirror(),
            )

#     Finding wake performance for original farm
    origsimulationResult = noj(wt_x, wt_y)
    aep_with_wake_loss = float(origsimulationResult.aep_ilk(normalize_probabilities=False, with_wake_loss=True).sum()) #* f[i]
    aep_without_wake_loss = float(origsimulationResult.aep_ilk(normalize_probabilities=False, with_wake_loss=False).sum()) #* f[i]
    print("Original Farm Wake AEP(GWh):", aep_with_wake_loss)
    print("Original Farm No-wake AEP (GWh):", aep_without_wake_loss)
    print("Original Farm Wake-loss percentage: ", (100 * (aep_without_wake_loss-aep_with_wake_loss))/ aep_without_wake_loss)

#     Finding wake performance for extension farm
    nsimulationResult = noj(n_x, n_y)
    n_aep_with_wake_loss = float(nsimulationResult.aep_ilk(normalize_probabilities=False, with_wake_loss=True).sum()) #* f[i]
    n_aep_without_wake_loss = float(nsimulationResult.aep_ilk(normalize_probabilities=False, with_wake_loss=False).sum()) #* f[i]
    print("Neighbour Farm Wake AEP(GWh):", n_aep_with_wake_loss)
    print("Neighbour Farm No-wake AEP (GWh):", n_aep_without_wake_loss)
    print("Neighbour Farm Wake-loss percentage: ", (100 * (n_aep_without_wake_loss-n_aep_with_wake_loss))/ n_aep_without_wake_loss)

#     Finding combined performance across both farms
    csimulationResult = noj(all_x, all_y)
    c_aep_with_wake_loss = float(csimulationResult.aep_ilk(normalize_probabilities=False, with_wake_loss=True).sum()) #* f[i]
    c_aep_without_wake_loss = float(csimulationResult.aep_ilk(normalize_probabilities=False, with_wake_loss=False).sum()) #* f[i]
    print("Combined Farm Wake AEP(GWh):", c_aep_with_wake_loss)
    print("Combined Farm No-wake AEP (GWh):", c_aep_without_wake_loss)
    print("Combined Farm Wake-loss percentage: ", (100 * (c_aep_without_wake_loss-c_aep_with_wake_loss))/ c_aep_without_wake_loss)
    
neighbour(burbo)