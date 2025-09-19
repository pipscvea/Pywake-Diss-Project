import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import csv

py_wake
from py_wake import NOJ
from py_wake.site import UniformWeibullSite
from py_wake.superposition_models import SquaredSum
from py_wake.ground_models import Mirror
from turbinemodels import *


def csv_wind_extract(filename):
    # Read the CSV file using pandas
    df = pd.read_csv(filename)

    # Extract column headers (directions) and row headers (speeds)
    speedslist = df.columns.tolist()
    angles = df['angles']
    directions = angles.tolist()
    
    del speedslist[0]

    speeds = []
    for i in speedslist:
        speeds.append(float(i))

    # Remove the first row (speeds) and first column (directions)
#     df = df.drop(0)
    df = df.reset_index(drop=True)
    df = df.drop(columns=[df.columns[0]])

    
    # Convert dataframe to array of frequencies
    frequencies = df.values.tolist()

    return speeds, directions, frequencies


def csv_farm_sim(farm):
    ## Extracting from CSV file
    filename, maxy, windTurbines, winddatafilename = farm[0], farm[1], farm[2], farm[3]
    speeds, directions, freq =  csv_wind_extract(winddatafilename)    
    xsim, ysim = csv_farm_model(filename, maxy)
    print("Number of turbines: ",len(xsim))

    totalwith = 0
    totalwithout = 0
    directionalaepwake = [[] for i in directions]
    directionalaep = [[] for i in directions]
    f = [(sum(sub)/8760) for sub in freq]
    

    for i in range(len(speeds)):
        for j in range(len(directions)):
            site = py_wake.site.UniformSite(p_wd=f, ti=0.1, ws=speeds[i], interp_method='nearest', shear=None, initial_position=[xsim, ysim])
#             site = XRSite(ds=xr.Dataset(data_vars={'WS': speeds[i], 'P': ('directions', f), 'TI': 0.1},
#                             coords={'wd': directions}))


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

            countwith = aep_with_wake_loss = float(simulationResult.aep_ilk(normalize_probabilities=False, with_wake_loss=True).sum()) * (freq[j][i]/8760)
            countwithout = aep_without_wake_loss = float(simulationResult.aep_ilk(normalize_probabilities=False, with_wake_loss=False).sum()) * (freq[j][i]/8760)
            totalwith += countwith # TOTAL AEP WITH WAKELOSSES
            totalwithout += countwithout # TOTAL AEP WITHOUT WAKELOSSES
           

            print ("AEP for direction ",directions[j],"degrees, speed ", speeds[i]," m/s, with freq ",(freq[j][i]/8760)," : %f GWh"% countwith)
    
    print("AEP: ", totalwithout, "GWh")
    print("AEP with wake losses: ", totalwith, "GWh")
    print("Wake loss percentage: ", (100*(totalwithout-totalwith))/totalwithout)
    plt.title("Directional Wind Distribution")
    site.plot_wd_distribution(n_wd=15, ws_bins=speeds)

    
#             directionalaepwake[j].append(countwith)
#             directionalaep[j].append(countwithout)
#     for i in range(len(directions)):
#         print(directions[i], " degrees: AEP - ", sum(directionalaep[i]), "GWh, AEP with wake losses - ", sum(directionalaepwake[i]), "Gwh, wake loss percentage ->", (100 * (sum(directionalaep[i]