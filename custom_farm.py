import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import csv
import os
    ## Pywake
import py_wake

from py_wake import NOJ
from py_wake.site import UniformWeibullSite 
from py_wake.superposition_models import SquaredSum
from py_wake.ground_models import Mirror

from turbinemodels import *


## Custom Farm Design 

rows = 4
columns = 4
num_turbines = rows * columns
rowSpacing = 6 #Diameters
columnSpacing = 6 #Diameters

D = 80 #m, turbine diameters
windTurbines = V80()
staggerdeg = 15 #degrees, angle of 2nd turbine in a row
stagger = staggerdeg * np.pi/180 # Same but in radians
yaw = [20 if i % 2 == 0 else -20 for i in range(16)]
# print("Total number of turbines: ", num_turbines)

# Wind conditions
freestream = 12 #m/s
wdirection= 90 # degrees

windrange = np.linspace(0, 330, 11)

    #####################################################################################

    # Function to generate own farm with generic positioning
def generate_locations(rows, columns, stagger, columnSpacing, rowSpacing):
    stagger = staggerdeg * np.pi/180 # Same but in radians
    xturbine_positions = []
    yturbine_positions = []
    for i in range(rows):
        for j in range(columns):
            x = (j * (columnSpacing * D) * np.cos(stagger)) + (i * (rowSpacing * D) * np.sin(stagger))
            y = (j * (columnSpacing * D) * np.sin(stagger)) + (i * (rowSpacing * D) * np.cos(stagger))
            xturbine_positions.append(x)
            yturbine_positions.append(y)
    return xturbine_positions, yturbine_positions

#########################################################################################

    # Function for generic model based on a farm
def farm_model(farm):
    frows, fcolumns, fstaggerdeg, fcolumnSpacing, frowSpacing, fD = farm[0], farm[1], farm[2], farm[3], farm[4], farm[5]
    # Find the centroid of the wind farm shape
    fstagger = fstaggerdeg * np.pi/180 # Same but in radians
    xturbine_positions = []
    yturbine_positions = []
    for i in range(frows):
        for j in range(fcolumns):
            x = (j * (fcolumnSpacing * fD) * np.cos(fstagger)) + (i * (frowSpacing * fD) * np.sin(fstagger))
            y = (j * (fcolumnSpacing * fD) * np.sin(fstagger)) + (i * (frowSpacing * fD) * np.cos(fstagger))
            xturbine_positions.append(x)
            yturbine_positions.append(y)
    
    return xturbine_positions, yturbine_positions


    #####################################################################################
    
    # Plot farm from generated model points
def plot_farm_model(farm, windTurbines, freestream, wdirection):
    xsim, ysim = farm_model(farm)
    #specifying the necessary parameters for the UniformWeibullSite object
    site = UniformWeibullSite(p_wd = [.20,.25,.35,.25],                         # sector frequencies
                              a = [9.176929,  9.782334,  9.531809,  9.909545],  # Weibull scale parameter
                              k = [2.392578, 2.447266, 2.412109, 2.591797],     # Weibull shape parameter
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

    print ("Total AEP: %f GWh"%simulationResult.aep().sum())
    aep_with_wake_loss = float(simulationResult.aep().sum())
    aep_without_wake_loss = float(simulationResult.aep(with_wake_loss=False).sum())
    print('wake loss percentage:',(100 * (aep_without_wake_loss-aep_with_wake_loss) / aep_without_wake_loss))

    plt.figure()
    flow_map = simulationResult.flow_map(ws=freestream, wd=wdirection)
    plt.figure(figsize=(18,10))
    flow_map.plot_wake_map()
    plt.xlabel('x [m]')
    plt.ylabel('y [m]')
    plt.title('Wake map for' + f' {freestream} m/s and {wdirection} deg')
    
    ###########################################################################

    # ~Extract farm plot data from prewritten csv file
def csv_farm_model(filename, maxy): #,diameter,shiftx,shifty):
    # Initialize lists to store x and y coordinates
    xturbine_positions = []
    yturbine_positions = []

    # Path to your CSV file
    csv_file = filename

    # Read data from CSV file
    with open(csv_file, 'r', encoding='utf-8-sig') as file:
        # Create a CSV reader object
        csv_reader = csv.reader(file)

        # Read each row of the CSV file
        for row in csv_reader:
            # Assuming the first column contains x coordinates and the second column contains y coordinates
            xturbine_positions.append(((float(row[0]))))#/diameter) -shiftx)  # Convert to float if necessary
            yturbine_positions.append(((maxy-(float(row[1])))))#/diameter)-shifty)  # Convert to float if necessary
    
    
    return xturbine_positions, yturbine_positions

#####################################################################################

    # Generate plot from csv file of premade points
def plot_csv_farm_model(farm, windTurbines, maxy, freestream, wdirection, turb1,turb2, turbD):
    xsim, ysim = csv_farm_model(farm, maxy)
    site = py_wake.site.UniformSite(p_wd=[wdirection], ti=0.1, ws=freestream, interp_method='nearest', shear=None, initial_position=[xsim, ysim])
#             site = py_wake.site.UniformSite(p_wd=j, ti=0.1, ws=i, interp_method='nearest', shear=None, initial_position=[xsim, ysim])
    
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

#     print ("Total AEP: %f GWh"%simulationResult.aep().sum())
#     aep_with_wake_loss = float(simulationResult.aep(normalize_probabilities=True, with_wake_loss=True).sum())
#     aep_without_wake_loss = float(simulationResult.aep(normalize_probabilities=True, with_wake_loss=False).sum())
#     print('wake loss percentage:',(100 * (aep_without_wake_loss-aep_with_wake_loss) / aep_without_wake_loss))


#     dist = ((xsim[turb1]-xsim[turb2])**2 + (ysim[turb1]-ysim[turb2])**2)**0.5
#     print("Distance between ", turb1," and ", turb2, ": ", dist/turbD )
    
    plt.figure()
    flow_map = simulationResult.flow_map(ws=freestream, wd=wdirection)
    plt.figure(figsize=(18,10))
    flow_map.plot_wake_map()
#     plt.gca().invert_yaxis()

####Plotting burbo correction
# plt.xlim(6000,11000)
#     plt.ylim(6500,9000)
    plt.xlabel('x [D]')
    plt.ylabel('y [D]')
    plt.title('Wake map for' + f' {freestream} m/s and {wdirection} deg')

ormondeplot = ['ormonde.csv', 5745,R126_5000() , 'barrowwinddata.csv']
farm = ormondeplot
diameter = 90 #m
shiftx = 10
shifty = 8
plt.figure()
plt.scatter(csv_farm_model(farm[0], farm[1], diameter, shiftx, shifty)[0], csv_farm_model(farm[0], farm[1], diameter,shiftx,shifty)[1], c='black', s= 10, marker="+")
print("Num Turbs: ", len(csv_farm_model(farm[0], farm[1], diameter, shiftx, shifty)[0]))
ax = plt.gca()
ax.set_aspect('equal', adjustable='box')
plt.xlabel("Distance, D")
plt.ylabel("Distance, D")


plt.show()