========
Examples
========

Practical examples showing how to use geo-parameters in real-world scenarios.

Working with Wave Data
======================

Basic Wave Parameter Access
----------------------------

.. code-block:: python

   import geo_parameters as gp
   
   # Access wave parameters
   significant_height = gp.wave.Hs
   peak_period = gp.wave.Tp
   mean_direction = gp.wave.Dirp
   
   # Get metadata
   print(f"Significant Wave Height: {significant_height.long_name()}")
   print(f"Units: {significant_height.units()}")
   print(f"Standard Name: {significant_height.standard_name()}")

Finding Related Wave Parameters
-------------------------------

.. code-block:: python

   import geo_parameters as gp
   
   # Start with period, find frequency
   period = gp.wave.Tp
   family = period.my_family()
   
   frequency = family['frequency']  # Fp
   angular_freq = family['angular_frequency']  # Wp
   
   print(f"Period: {period.standard_name()}")
   print(f"Frequency: {frequency.standard_name()}")
   print(f"Angular Frequency: {angular_freq.standard_name()}")

Directional Wave Parameters
-----------------------------

.. code-block:: python

   import geo_parameters as gp
   
   # Peak wave direction (from convention)
   dir_from = gp.wave.Dirp
   
   # Same direction, to convention
   dir_to = dir_from.my_family('opposite_direction')
   
   print(f"From: {dir_from.standard_name()}")
   print(f"To: {dir_to.standard_name()}")
   
   # Get the convention
   print(f"Direction type: {dir_from.dir_type()}")  # 'from'
   print(f"Direction type: {dir_to.dir_type()}")    # 'to'

Working with Wind Data
======================

Wind Components and Magnitude
-----------------------------

.. code-block:: python

   import geo_parameters as gp
   
   # Get wind components
   x_wind = gp.wind.XWind
   y_wind = gp.wind.YWind
   
   # Get magnitude
   magnitude = x_wind.my_family('magnitude')
   
   print(f"X Component: {x_wind.standard_name()}")
   print(f"Y Component: {y_wind.standard_name()}")
   print(f"Magnitude: {magnitude.standard_name()}")

Coordinate System Rotations
----------------------------

.. code-block:: python

   import geo_parameters as gp
   
   # Start with x/y coordinates
   x_wind = gp.wind.XWind
   
   # Rotate to east/north coordinates
   east_wind = x_wind.rot()
   
   # Get the perpendicular component
   north_wind = east_wind.my_twin()
   
   print(f"X Wind: {x_wind.standard_name()}")
   print(f"East Wind: {east_wind.standard_name()}")
   print(f"North Wind: {north_wind.standard_name()}")
   
   # Rotate back
   back_to_x = east_wind.rot()
   print(f"Back to X: {back_to_x.standard_name()}")

Working with XArray Datasets
=============================

Extracting Parameters from Dataset
-----------------------------------

.. code-block:: python

   import geo_parameters as gp
   import xarray as xr
   import numpy as np
   
   # Create sample dataset with CF attributes
   ds = xr.Dataset({
       'significant_wave_height': (('time', 'lat', 'lon'),
                                   np.random.rand(5, 10, 10)),
       'peak_period': (('time', 'lat', 'lon'),
                      np.random.rand(5, 10, 10)),
   })
   
   # Add CF standard names
   ds['significant_wave_height'].attrs['standard_name'] = \
       gp.wave.Hs.standard_name()
   ds['peak_period'].attrs['standard_name'] = \
       gp.wave.Tp.standard_name()
   
   # Find parameters
   hs_var = gp.wave.Hs.find_me_in_ds(ds, return_first=True)
   tp_var = gp.wave.Tp.find_me_in_ds(ds, return_first=True)
   
   # Extract data
   hs_data = ds[hs_var]
   tp_data = ds[tp_var]
   
   print(f"Hs shape: {hs_data.shape}")
   print(f"Tp shape: {tp_data.shape}")

Automated Parameter Discovery
------------------------------

.. code-block:: python

   import geo_parameters as gp
   import xarray as xr
   
   # Assume dataset has CF standard names
   ds = xr.Dataset({...})  # your dataset
   
   # Discover all available parameters
   found_params = {}
   for param_class in gp.list_of_parameters():
       vars = param_class.find_me_in_ds(ds)
       if vars:
           found_params[param_class.__name__] = vars[0]
   
   print(f"Found {len(found_params)} parameters in dataset")
   for param_name, var_name in found_params.items():
       print(f"  {param_name}: {var_name}")

Working with Parameter Lists
=============================

Finding Parameters in Collections
-----------------------------------

.. code-block:: python

   import geo_parameters as gp
   
   # Create a mixed collection
   params = [
       gp.wave.Tp,
       gp.wave.Tp('period'),
       'some_string',
       gp.wave.Hs('swh'),
       gp.wind.Wind,
   ]
   
   # Find all Tp parameters
   tp_in_list = gp.wave.Tp.find_me_in(params)
   print(f"Found {len(tp_in_list)} Tp parameters")
   
   # Find first Hs
   hs_found = gp.wave.Hs.find_me_in(params, return_first=True)
   print(f"Hs found: {hs_found}")
   
   # Check if parameter is in list
   has_tp = gp.wave.Tp.is_in(params)
   has_current = gp.ocean.Current.is_in(params)
   print(f"Has Tp: {has_tp}, Has Current: {has_current}")

Filtering Parameters by Properties
-----------------------------------

.. code-block:: python

   import geo_parameters as gp
   
   # Get all parameters
   all_params = gp.list_of_parameters()
   
   # Filter by module
   wave_params = [p for p in all_params if 'wave' in p.__module__]
   wind_params = [p for p in all_params if 'wind' in p.__module__]
   
   # Filter by property
   directional = [p for p in all_params if p.dir_type() is not None]
   
   # Filter by family
   has_magnitude = [p for p in all_params 
                    if 'magnitude' in p.my_family()]
   
   print(f"Wave parameters: {len(wave_params)}")
   print(f"Wind parameters: {len(wind_params)}")
   print(f"Directional parameters: {len(directional)}")
   print(f"Parameters with magnitude: {len(has_magnitude)}")
