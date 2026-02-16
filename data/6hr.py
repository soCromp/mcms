import os 
import xarray as xr
import pandas as pd
import numpy as np

path = '/home/cyclone/slp/'
for year in range(2011, 2025):
    ds = xr.open_dataset(os.path.join(path, f'slp.{year}.nc'))
    print(ds)
    # ds = ds.resample(time='6H').mean()  
    correct_time = ds['time'].values[0] + pd.to_timedelta(np.arange(ds.dims['time']) * 6, unit='h')
    print(ds)
    ds.to_netcdf(os.path.join(path, f'slp.{year}.nc'))