### Doing up the function with a weibull function
from scipy.stats import weibull_min
from scipy.optimize import curve_fit
from scipy.stats import exponweib
from scipy.optimize import fmin

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import csv
from key_funcs import csv_wind_extract, csv_farm_model

from py_wake import NOJ
from py_wake.site import UniformWeibullSite
from py_wake.superposition_models import SquaredSum
from py_wake.ground_models import Mirror
from turbinemodels import *


def fitweibull(x):
   def optfun(theta):
      return -np.sum(np.log(exponweib.pdf(x, 1, theta[0], scale = theta[1], loc = 0)))
   logx = np.log(x)
   shape = 1.2 / np.std(logx)
   scale = np.exp(np.mean(logx) + (0.572 / shape))
   return fmin(optfun, [shape, scale], xtol = 0.01, ftol = 0.01, disp = 0)

def freq4weib(dirnum, speeds, freq):
    weibfreq = []
    for i in range(len(speeds)):
        for j in range(freq[dirnum][i]):
            if speeds[i] != 0:
                weibfreq.append(speeds[i])
    return weibfreq

def weibull_farm_sim(farm):
    ## Extracting from CSV file
    filename, maxy, windTurbines, winddatafilename = farm[0], farm[1], farm[2], farm[3]
    speeds, directions, freq =  csv_wind_extract(winddatafilename)
    xsim, ysim = csv_farm_model(filename, maxy)
    print("Number of turbines: ",len(xsim))
    
    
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
    noj = NOJ(
                site,
                windTurbines,
                k=0.05,
                superpositionModel=SquaredSum(),
                deflectionModel=None,
                turbulenceModel=None,                        ## NOJ does not need turbulenceModel
                groundModel=Mirror(),
            )

    simulationResult = noj(xsim,ysim)

    countwith = aep_with_wake_loss = float(simulationResult.aep_ilk(normalize_probabilities=False, with_wake_loss=True).sum()) #* f[i]
    countwithout = aep_without_wake_loss = float(simulationResult.aep_ilk(normalize_probabilities=False, with_wake_loss=False).sum()) #* f[i]
    totalwith += countwith # TOTAL AEP WITH WAKELOSSES
    totalwithout += countwithout # TOTAL AEP WITHOUT WAKELOSSES
    
    print("Wake AEP(GWh):", totalwith)
    print("No-wake AEP (GWh):", totalwithout)
    print("Wake-loss percentage: ", (100 * (totalwithout-totalwith))/ totalwithout)
    plt.title("Directional Wind Distribution")
    site.plot_wd_distribution(n_wd=12, ws_bins=speeds)

    return 