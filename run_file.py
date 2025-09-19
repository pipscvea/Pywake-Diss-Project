import numpy as np

from turbinemodels import *
from farms import *
from key_funcs import csv_farm_sim, plot_csv_farm_model
from wind_data_extraction import weibull_farm_sim, fitweibull


totest = gwyntymorxhornsea

def run(totest):
    weibull_farm_sim(totest)
    plot_csv_farm_model(totest[0], totest[2], totest[1], 12, 210, 1, 6, 90) # To plot diagram of farm with wake patterns

    