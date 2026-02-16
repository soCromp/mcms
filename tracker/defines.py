import os

#########################################################################################
############################ TRACKER MODULE SETTINGS ####################################
#########################################################################################

# location of the source code that is required to run
source_code_folder = '/home/sonia/mcms/'

# # location of the slp data to be copied into the data directory
# SLP folder should cotain the data for slp in the format slp.2010.nc

slp_data_directory = '/home/cyclone/'
topo_file = '/home/cyclone/topo.nc'
model = 'era5'
over_write_years = [2011, 2024]

# location to which to save the outputs from the tracker
# also this is the location from which the tracker will be run 
# NOTE: the tracker does not run from the source code location
main_folder_location = '/home/sonia/mcms/tracker/aaa/' #track_1940_to_1942_grid0.5_6hr_may28 (see track_finder_v4.py line 702)

# creating the links to other folder locations that are called by other python codes
main_folder = os.path.join(main_folder_location, model) + '/'
code_folder = os.path.join(main_folder, 'CODE') + '/'
out_folder = os.path.join(main_folder, 'out_%s'%(model)) + '/'
read_folder = os.path.join(main_folder, 'read_%s'%(model)) + '/'
out_files_folder = os.path.join(out_folder, '%s_files'%(model)) + '/'
slp_folder = os.path.join(main_folder, 'data') + '/'
images_folder = os.path.join(read_folder, 'images') + '/'
fronts_folder = os.path.join(read_folder, 'fronts') + '/'
data_folder = os.path.join(main_folder, 'var_data') + '/'

# threshold for height to defining land mask and topo.
# JJJ - b/c of interpolation and non-zero height of some SST region,
# need to use a value larger than 0 otherwise parts of the ocean become land.
thresh_landsea_hgt = 50.0 # in meters
thresh_landsea_lsm = 50.0/100.0 # in fractional amount of land

# Print a lot to screen to debug
verbose = 0

# Flag to hard copy data files over to the RUN directory
# If false, it will only create a symbolic link to outputs folder
hard_copy = False

################ ADDITIONAL OPTIONS
# set this flag to create the tracked cyclones into matlab dictionaries
# the .mat files are required to compute statistics and create plots
create_matlab_dictionaries = True


#########################################################################################
####################### FRONT DETECTION MODULE SETTINGS #################################
#########################################################################################

# change below if you want to run the front deteciton module for different set of years
front_years = over_write_years

#########################################################################################
########################## TRANSECT ANALYSIS  ###########################################
#########################################################################################

# change below if you want to run the front deteciton module for different set of years
transect_years = over_write_years

# transect_var_list = ['w', 'u', 'v', 't']
# transect_var_list = ['clc', 'cls']

# transect_var_list = ['rh', 'clc', 'cls']
# This variable sets all values below the threshold as NaN, before doing any calculations
# Set to none, if you don't want to apply a threshold
# transect_var_thres = [None, None, None] 
transect_hemis_list = ['NH', 'SH']

transect_var_list = ['rh',  'clc', 'cls', 'w', 'u', 'v', 't']
transect_var_thres = [None, None, None, None, None, None, None] 

# possible seasons ['all', 'djf', 'jja', 'son', 'mam']
# transect_season_list = ['all'] 
# transect_season_list = ['all', 'djf', 'jja', 'son', 'mam']
transect_season_list = ['all', 'djf', 'jja', 'son', 'mam', 'warm']

# colormap for the plots
transect_cmap = 'default'

# setting the center range that we consider for the centers of our cyclones (in Latitudes)
# the latitude range provided here will be flipped for the SH
# transect_centers_range = [30, 40]
# transect_centers_range = [40, 60]
transect_centers_range = [30, 60]

#########################################################################################
########################## COMPOSITE ANALYSIS SETTINGS ##################################
#########################################################################################

# Number of cores used to process the datacyc creation, set it to 1 for serial processing
# num_cores = mp.cpu_count() - 2
# if I am running the new code, then I can't really do the parallel processing 
# num_cores = 4
# import multiprocessing as mp
num_cores = 1

# composite_var_list = ['pr']
# composite_var_list = ['prw']
# composite_var_list = ['wap500', 'clt', 'prw', 'slp', 'cls850']
composite_var_list = ['pr', 'prw', 'uv10']
composite_hem_list = ['NH', 'SH']
composite_season_list = ['all', 'djf', 'jja', 'son', 'mam', 'warm']

# bins for histogram
circ = {
    'dist_div': 100., 
    'ang_div': 20.,
    'dist_max': 1500.,
    }

area = {
    'dist_div': 100., 
    'dist_max': 1500.
    }

