
import matplotlib.pyplot as plt

# # graph plots 
Names_list = ["North Hoyle", "Barrow", "Robin Rigg", "Burbo Bank w/ extension", "Walney West", "Galloper", "Gwynt y Môr", "Rampion", "Sheringham Shoal", "Seagreen", "Kentish Flats", "Triton Knoll", "Westermost Rough", "Middelgrunden","Rodsand II", "Burbo_Orig", "Burbo_Ext", "Hornsea 1&2", "Hornsea 1", "Hornsea 2" ]
wakes_list = [7.36, 6.46, 12.82, 7.24, 6.32, 11.46, 13.55, 15.5, 11.21, 6.84, 6.55, 8.81, 8.16, 7.57, 9.55, 8.57, 3.92, 8.07, 7.12, 6.88]
Numturb_list = [30, 30, 58, 57, 60, 56, 160, 116, 88, 114, 45, 90, 35, 20, 90, 25, 32, 339, 174, 165] 
long_spacings_list = [10, 8.3, 5.1, 10, 7.4, 5.6, 6.8, 6.7, 7, 9.3, 7.8, 10.4, 7.5, 0, 10.6, 7, 13, 0, 15.18, 0]
lat_spacings_list = [4.4, 5.6, 5.1, 7.35, 7, 4.2, 6.8, 6.7, 6, 6.6, 7.8, 5.5, 6, 2.4, 8, 5.4, 9.34,0, 8.88, 0]
AEP_list = [141.6, 163.7, 426, 795.97, 519, 915.3, 1243.6, 842.5, 891.1, 3114.3, 349.1, 2391.3, 622.6, 102, 536.4, 212.9, 583.0656, 10629.94464, 4972.07088, 5657.87376]
AEP_per_Turb_list = [4.72, 5.456666667, 7.344827586, 13.96, 8.65, 16.34464286, 7.7725, 7.262931034, 10.12613636, 27.31842105, 7.757777778, 26.57, 17.78857143, 5.1, 5.96, 8.516, 28.242240000000002, 31.35676885, (4972.07088/Numturb_list[18]) , (5657.8737599999995/Numturb_list[19])]
Area_list = [10, 7.881296847, 25.759944,36.2793, 117, 95.88, 80, 70, 35, 433.5, 10, 145, 31.7397240006,0.5275099999999996, 34, 5.41, 30.8693, 869, 407, 462]
Diameters = [80, 90, 90, 139, 154, 154, 107, 112, 107,164, 90, 164, 154, 76, 93, 107, 164, 160.327, 154, 167]
Area_p_turbine_list = [Area_list[i]/Numturb_list[i] for i in range(len(Numturb_list))]
Area_D_list = [Area_list[i]/(Diameters[i]/1000)**2 for i in range(len(Area_p_turbine_list))]
Area_p_turbineD_list = [Area_D_list[i]/Numturb_list[i] for i in range(len(Numturb_list))]
AEP_p_unit_Area_list = [AEP_list[i]/Area_list[i] for i in range(len(Numturb_list))]
AEP_p_unit_AreaD_list = [AEP_list[i]/Area_D_list[i] for i in range(len(Numturb_list))]

# Grid comprises of: North hoyle, robbin rig, Westermost rough
grid_array = [[wakes_list[0], wakes_list[2], wakes_list[12]],
            [Numturb_list[0], Numturb_list[2], Numturb_list[12]],
            [long_spacings_list[0], long_spacings_list[2], long_spacings_list[12]],
            [lat_spacings_list[0], lat_spacings_list[2], lat_spacings_list[12]],
            [AEP_per_Turb_list[0], AEP_per_Turb_list[2], AEP_per_Turb_list[12]],
            [Area_list[0], Area_list[2], Area_list[12]],
            [Area_p_turbine_list[0], Area_p_turbine_list[2], Area_p_turbine_list[12]],
            [Area_D_list[0], Area_D_list[2], Area_D_list[12]],
              [Area_p_turbineD_list[0], Area_p_turbineD_list[2], Area_p_turbineD_list[12]],
            [AEP_p_unit_Area_list[0], AEP_p_unit_Area_list[2], AEP_p_unit_Area_list[12]],
              [AEP_p_unit_AreaD_list[0], AEP_p_unit_AreaD_list[2], AEP_p_unit_AreaD_list[12]],
            [Names_list[0], Names_list[2], Names_list[12]]
            ]
# Stagger : Barrow, Sheringham Shoal, Kentish flats, RodsandII, Burbo
stagg_array = [[wakes_list[1], wakes_list[8], wakes_list[10], wakes_list[14], wakes_list[15]],
            [Numturb_list[1], Numturb_list[8], Numturb_list[10], Numturb_list[14], Numturb_list[15]],
            [long_spacings_list[1], long_spacings_list[8], long_spacings_list[10], long_spacings_list[14], long_spacings_list[15]],
            [lat_spacings_list[1], lat_spacings_list[8], lat_spacings_list[10], lat_spacings_list[14], lat_spacings_list[15]],
            [AEP_per_Turb_list[1], AEP_per_Turb_list[8], AEP_per_Turb_list[10], AEP_per_Turb_list[14], AEP_per_Turb_list[15]],
            [Area_list[1], Area_list[8], Area_list[10], Area_list[14], Area_list[15]],
            [Area_p_turbine_list[1], Area_p_turbine_list[8], Area_p_turbine_list[10], Area_p_turbine_list[14], Area_p_turbine_list[15]],
           [Area_D_list[1], Area_D_list[8], Area_D_list[10], Area_D_list[14], Area_D_list[15]],
           [Area_p_turbineD_list[1], Area_p_turbineD_list[8], Area_p_turbineD_list[10], Area_p_turbineD_list[14], Area_p_turbineD_list[15]],
           [AEP_p_unit_Area_list[1], AEP_p_unit_Area_list[8], AEP_p_unit_Area_list[10], AEP_p_unit_Area_list[14], AEP_p_unit_Area_list[15]],
            [AEP_p_unit_AreaD_list[1], AEP_p_unit_AreaD_list[8], AEP_p_unit_AreaD_list[10], AEP_p_unit_AreaD_list[14], AEP_p_unit_AreaD_list[15]],
               [Names_list[1], Names_list[8], Names_list[10],Names_list[14], Names_list[15]]
            ]
# Cluster+Rows: Walney West, Galloper, Seagreen
clustrows_array = [[wakes_list[4], wakes_list[5], wakes_list[9]],
            [Numturb_list[4], Numturb_list[5], Numturb_list[9]],
            [long_spacings_list[4], long_spacings_list[5], long_spacings_list[9]],
            [lat_spacings_list[4], lat_spacings_list[5], lat_spacings_list[9]],
            [AEP_per_Turb_list[4], AEP_per_Turb_list[5], AEP_per_Turb_list[9]],
            [Area_list[4], Area_list[5], Area_list[9]],
            [Area_p_turbine_list[4], Area_p_turbine_list[5], Area_p_turbine_list[9]],
           [Area_D_list[4], Area_D_list[5], Area_D_list[9]],
           [Area_p_turbineD_list[4], Area_p_turbineD_list[5], Area_p_turbineD_list[9]],
           [AEP_p_unit_Area_list[4], AEP_p_unit_Area_list[5], AEP_p_unit_Area_list[9]],
           [AEP_p_unit_AreaD_list[4], AEP_p_unit_AreaD_list[5], AEP_p_unit_AreaD_list[9]],
            [Names_list[4], Names_list[5], Names_list[9]]
            ]

# Hexagonal = Gwynt y Mor, Rampion
Hex_array = [[wakes_list[6], wakes_list[7]],
             [Numturb_list[6], Numturb_list[7]],
             [long_spacings_list[6], long_spacings_list[7]],
             [lat_spacings_list[6], lat_spacings_list[7]],
             [AEP_per_Turb_list[6], AEP_per_Turb_list[7]],
             [Area_list[6], Area_list[7]],
             [Area_p_turbine_list[6], Area_p_turbine_list[7]],
             [Area_D_list[6], Area_D_list[7]],
             [Area_p_turbineD_list[6], Area_p_turbineD_list[7]],
             [AEP_p_unit_Area_list[6], AEP_p_unit_Area_list[7]],
             [AEP_p_unit_AreaD_list[6], AEP_p_unit_AreaD_list[7]],
             [Names_list[6], Names_list[7]]
            ]

#Outline Clusters/Rows = Triton Knoll, Burbo Extension, Hornsea 1&2
OutlineRowClust_array = [[wakes_list[11], wakes_list[16], wakes_list[17], wakes_list[18], wakes_list[19]],
             [Numturb_list[11], Numturb_list[16], Numturb_list[17], Numturb_list[18], Numturb_list[19]],
             [long_spacings_list[11], long_spacings_list[16], long_spacings_list[17], long_spacings_list[18], long_spacings_list[19]],
             [lat_spacings_list[11], lat_spacings_list[16], lat_spacings_list[17], lat_spacings_list[18], lat_spacings_list[19]],
             [AEP_per_Turb_list[11], AEP_per_Turb_list[16], AEP_per_Turb_list[17], AEP_per_Turb_list[18], AEP_per_Turb_list[19]],
             [Area_list[11], Area_list[16], Area_list[17], Area_list[18], Area_list[19]],
             [Area_p_turbine_list[11], Area_p_turbine_list[16], Area_p_turbine_list[17], Area_p_turbine_list[18], Area_p_turbine_list[19]],
             [Area_D_list[11], Area_D_list[16], Area_D_list[17], Area_D_list[18], Area_D_list[19]],
             [Area_p_turbineD_list[11], Area_p_turbineD_list[16], Area_p_turbineD_list[17], Area_p_turbineD_list[18], Area_p_turbineD_list[19]],
             [AEP_p_unit_Area_list[11], AEP_p_unit_Area_list[16], AEP_p_unit_Area_list[17], AEP_p_unit_Area_list[18], AEP_p_unit_Area_list[19]],
             [AEP_p_unit_AreaD_list[11], AEP_p_unit_AreaD_list[16], AEP_p_unit_AreaD_list[17], AEP_p_unit_AreaD_list[18], AEP_p_unit_AreaD_list[19]],
             [Names_list[11], Names_list[16], Names_list[17], Names_list[18], Names_list[19]]
            ]

# Middelgrunden
SingleRow_array = [[wakes_list[13]],
            [Numturb_list[13]],
            [long_spacings_list[13]],
            [lat_spacings_list[13]],
            [AEP_per_Turb_list[13]],
            [Area_list[13]],
           [Area_p_turbine_list[13]],
           [Area_D_list[13]],
           [Area_p_turbineD_list[13]],
            [AEP_p_unit_Area_list[13]],
           [AEP_p_unit_AreaD_list[13]],
            [Names_list[13]]
            ]

# Burbo Bank
Grid_Outline_Rows_array = [[wakes_list[3]],
            [Numturb_list[3]],
            [long_spacings_list[3]],
            [lat_spacings_list[3]],
            [AEP_per_Turb_list[3]],
            [Area_list[3]],
            [Area_p_turbine_list[3]], 
           [Area_D_list[3]],
           [Area_p_turbineD_list[3]],
           [AEP_p_unit_Area_list[3]],
           [AEP_p_unit_AreaD_list[3]],
            [Names_list[3]]
            ]
    
labels = ["Wake Loss Percentage, %", "Number of Turbines", "Longitidinal Spacings, D", "Lateral Spacings, D",
          "Average AEP Per Turbine, GWh", "Area covered by Farm, $km^2$", "Average area per turbine, $km^2$",
          "Area in Turbine Diameters, $D^2 (km^2)$", "Average Area (in Turbine Diameters) per turbine, $D^2$",
          "AEP per Unit Area covered , $GWh/km^2$", "AEP per Unit Area covered , $GWh/D^2$"]
quality_x = 3
quality_y = 0


nameindex = 11

for i, name in enumerate(grid_array[nameindex]):
    plt.text(grid_array[quality_x][i], grid_array[quality_y][i], name, fontsize=6, ha='left')
plt.scatter(grid_array[quality_x], grid_array[quality_y], c='r', label="Grid", marker=".")

for i, name in enumerate(stagg_array[nameindex]):
    plt.text(stagg_array[quality_x][i], stagg_array[quality_y][i], name, fontsize=6, ha='left')
plt.scatter(stagg_array[quality_x], stagg_array[quality_y], c='b', label="Staggered", marker="x")

for i, name in enumerate(Hex_array[nameindex]):
    plt.text(Hex_array[quality_x][i], Hex_array[quality_y][i], name, fontsize=6, ha='right')
plt.scatter(Hex_array[quality_x], Hex_array[quality_y], c='g', label="Hexagonal", marker="*")

for i, name in enumerate(clustrows_array[nameindex]):
    plt.text(clustrows_array[quality_x][i], clustrows_array[quality_y][i], name, fontsize=6, ha='center')
plt.scatter(clustrows_array[quality_x], clustrows_array[quality_y], c='y', label="Cluster&Rows", marker="+")

for i, name in enumerate(OutlineRowClust_array[nameindex]):
    plt.text(OutlineRowClust_array[quality_x][i], OutlineRowClust_array[quality_y][i], name, fontsize=6, ha='right')
plt.scatter(OutlineRowClust_array[quality_x], OutlineRowClust_array[quality_y], c='m', label="Outline & Rows/Clusters", marker=">")

for i, name in enumerate(Grid_Outline_Rows_array[nameindex]):
    plt.text(Grid_Outline_Rows_array[quality_x][i], Grid_Outline_Rows_array[quality_y][i], name, fontsize=6, ha='center')
plt.scatter(Grid_Outline_Rows_array[quality_x], Grid_Outline_Rows_array[quality_y], c='black', label="Grid, Outline & Clusters", marker="<")

for i, name in enumerate(SingleRow_array[nameindex]):
    plt.text(SingleRow_array[quality_x][i], SingleRow_array[quality_y][i], name, fontsize=6, ha='left')
plt.scatter(SingleRow_array[quality_x], SingleRow_array[quality_y], c='teal', label="Single Row", marker="o")

# plt.title("Average Area per turbine against Average Annual Energy Production (AEP)")
plt.xlabel(labels[quality_x])
plt.ylabel(labels[quality_y])
# plt.ylim((0,0.55))
# # plt.xlim((0, 70))
# # plt.xlim((1,10))
# # plt.xlim((4,16.5))
# plt.xlim((4,16))
plt.xlim((2, 12))
plt.legend(loc='upper right', fontsize='9') #bbox_to_anchor=(1.05, 1),