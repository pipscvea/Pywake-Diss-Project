from turbinemodels import *




northhoyle = ['northhoyle.csv', 3112.5, V80(),'northhoylewinddata.csv']
sheringhamshoal = ['sheringhamshoal.csv', 9986.3, SWT_3600_107(), 'sheringhamshoalwinddata.csv']
# Teeside = 
barrow = ['barrow.csv' , 8064.36, V90(), 'barrowwinddata.csv'] 
scrobysands = ['scrobysands.csv', 3769.23, V80()]
innderdowsing = ['innerdowsing.csv', 6000, SWT_3600_107()]
lynn = ['lynn.csv', 3489.90, SWT_3600_107()]
rhylflats = ['rhylflats.csv', 3440,SWT_3600_107()]
gunfleetsands = ['gunfleetsands.csv',7523.32, SWT_3600_107()]
# robinrigg = ['robinrigg.csv', 6721.15, V90(), 'robinriggwinddata.csv' ] # Needs to have turbine 60 removed (misinput)
thanet = ['thanet.csv',7729.17, V90()]
walney1 = ['walney1.csv', 20684, SWT_3600_107(), 'walneywinddata.csv']
walney2 = ['walney2.csv', 20684, SWT_3600_120(), 'walneywinddata.csv']
# walney12 = ['walney1_2.csv', 20684, , 'walneywinddata.csv']
# walney12E = ['walney12E.csv', 20684, , 'walneywinddata.csv']
walneyW = ['walneyW.csv', 20684, SWT_3600_120(), 'walneywinddata.csv']
walney12EW = ['walney12EW.csv', 20684]
ugabbard = ['ugabbard.csv',18131, SWT_3600_107(), 'gabbardgalloperwinddata.csv'] # Top - first 102 are greater gabbard, rest are galloper
galloper = ['gallopers.csv',16119, SWT_6000_154(), 'galloperwinddata.csv']
ormonde = ['ormonde.csv', 5745,R126_5000() , 'barrowwinddata.csv']
lincs = ['lincs.csv', 13692, SWT_3600_120()]
LAP1 = ['LAP1.csv',14461, SWT_3600_120()]
westofduddonsands = ['westofduddonsands.csv', 10757, SWT_3600_120()] # reupload csv file
gwyntymor = ['gwyntymor.csv', 8770, SWT_3600_107(), 'gwyntymorwinddata.csv']
humbergateway = ['humbergateway.csv', 6816.51, V112()]
westermostrough = ['westermostrough.csv', 8636.36,SWT_6000_154(), 'westermostroughwinddata.csv']
dudgeon = ['dudgeon.csv', 13266, SWT_6000_154()]
racebank =['racebank.csv', 13697.25, SWT_6000_154()]
beatrice = ['beatrice.csv', 16586]
tritonknoll = ['tritonknoll.csv', 14736.47, V164_9500(), 'tritonknollwinddata.csv']
seagreen = ['seagreen.csv', 19119.50, V164_9500(), 'seagreenwinddata.csv']

hornsea1 = ['hornsea1.csv', 26645.55, SWT_7000_154(), 'hornseawind.csv']
hornsea2 = ['hornsea2.csv', 26645.55, SWT_8000_167(), 'hornseawind.csv']
hornsea12 = ['hornsea12.csv', 26644.74, SWT_8000_167(), 'hornseawind.csv'] 
kentishflats = ['kentishflats.csv', 4138.55, V90(), 'kentishflatswinddata.csv']
kentishflatsextension = ['kentishflatsextension.csv', 4138.55, V112(), 'kentishflatswinddata.csv']
burbobank = ['burbo.csv', 3780.3, SWT_3600_107(),'burbobankwind.csv']
burbobankextension = ['burbobankextension.csv',7340, V164_8000(), 'burbobankwind.csv']
bothburbo = ['allburbo.csv',15024.14, SWT_3600_107(), 'burbobankwind.csv']
bothburboext = ['allburbo.csv',15024.14, V164_8000(), 'burbobankwind.csv'] # for investigating ext

# tests
tritonknollxrampion = ['tritonknoll.csv', 14736.47, V112_3450(), 'rampionwinddataCattempt.csv']
gwyntymorxhornsea = ['gwyntymorxhornsea.csv', 8770, SWT_3600_107(), 'gwyntymorwinddata.csv']
gwyntymorxhornsea2 = ['gwyntymorxhornsea2.csv', 8770, SWT_3600_107(), 'gwyntymorwinddata.csv']


## Scandinavian Farms
rodsandI = ['rodsandI.csv', 6614.63, SWT_2300_82(), 'nystedwinddataCattempt.csv']
# rodsandII = ['rodsandII.csv', 6663.68, SWT_2300_82(), 'nystedwinddata.csv']
# middelgrunden =['middelgrunden.csv', 4188.89, B76_2000(), 'middelgrundenwinddata.csv']


## Corrections
middelgrunden =['middelgrunden.csv', 4188.89, B76_2000(), 'middelgrundenwinddataBATTEMPT.csv']
rampion =['rampion.csv', 8211, V112_3450(), 'rampionwinddataCattempt.csv']
rodsandII = ['rodsandII.csv', 6663.68, SWT_2300_82(), 'nystedwinddataCattempt.csv']
robinrigg = ['robinrigg.csv', 6721.15, V90(), 'robinriggBattempt.csv' ]
sheringhamshoalnysted = ['sheringhamshoal.csv', 9986.3, SWT_3600_107(), 'nystedwinddataCattempt.csv']