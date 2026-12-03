====================
XArray Integration
====================

One of the most useful features of geo-parameters is seamless integration with xarray datasets.

Finding Parameters in Datasets
===============================

Searching by Standard Name
---------------------------

If your xarray Dataset has variables with CF standard_name attributes, you can find them using geo-parameters:

.. code-block:: python

   import geo_parameters as gp
   import xarray as xr
   import numpy as np

   # Create a sample dataset with CF attributes
   ds = xr.Dataset(
       {
           'significant_wave_height': (('time', 'lat', 'lon'),
                                       np.random.rand(10, 5, 5)),
           'peak_period': (('time', 'lat', 'lon'),
                          np.random.rand(10, 5, 5)),
       },
       coords={
           'time': np.arange(10),
           'lat': np.arange(5),
           'lon': np.arange(5),
       }
   )

   # Add CF standard names
   ds['significant_wave_height'].attrs['standard_name'] = \
       'sea_surface_wave_significant_height'
   ds['peak_period'].attrs['standard_name'] = \
       'sea_surface_wave_period_at_variance_spectral_density_maximum'

   # Find the data variable for Hs
   var_name = gp.wave.Hs.find_me_in_ds(ds, return_first=True)
   print(var_name)
   # Output: 'significant_wave_height'

   # Get the data
   data = ds[var_name]
   print(data)

Finding Multiple Variables
---------------------------

If you want all variables matching a parameter:

.. code-block:: python

   # Find all variables for a parameter (might have multiple names)
   var_names = gp.wave.Hs.find_me_in_ds(ds)
   print(var_names)
   # Output: ['significant_wave_height']

   # Find with optional return
   var_name = gp.wave.Tp.find_me_in_ds(ds, return_first=True)
   print(var_name)
   # Output: 'peak_period'

Workflow Example
================

Complete workflow for working with xarray datasets:

.. code-block:: python

   import geo_parameters as gp
   import xarray as xr
   import numpy as np

   # Create a dataset
   ds = xr.Dataset({
       'hs': (('time',), np.array([1.0, 2.0, 1.5])),
       'tp': (('time',), np.array([8.0, 10.0, 9.0])),
       'wind_speed': (('time',), np.array([5.0, 10.0, 7.0])),
   })

   # Add CF standard names
   ds['hs'].attrs['standard_name'] = \
       gp.wave.Hs.standard_name()
   ds['tp'].attrs['standard_name'] = \
       gp.wave.Tp.standard_name()
   ds['wind_speed'].attrs['standard_name'] = \
       gp.wind.Wind.standard_name()

   # Access using geo-parameters
   hs = ds[gp.wave.Hs.find_me_in_ds(ds, return_first=True)]
   tp = ds[gp.wave.Tp.find_me_in_ds(ds, return_first=True)]
   wind = ds[gp.wind.Wind.find_me_in_ds(ds, return_first=True)]

   # Work with related parameters
   family = gp.wave.Tp.my_family()
   if 'frequency' in family:
       # Could extract frequency information if available
       pass

   # Print summary
   print(f"Significant wave height: {hs.values} {gp.wave.Hs.units()}")
   print(f"Peak period: {tp.values} {gp.wave.Tp.units()}")
   print(f"Wind speed: {wind.values} {gp.wind.Wind.units()}")

Matching Parameters in Lists
==============================

Finding Parameters in Collections
-----------------------------------

You can search for parameters in lists of mixed types:

.. code-block:: python

   param_list = [
       gp.wave.Tp,
       'some_string',
       gp.wave.Hs('custom_name'),
       gp.wave.Fp,
   ]

   # Find all Hs parameters
   results = gp.wave.Hs.find_me_in(param_list)
   print(results)
   # Output: [gp.wave.Hs('custom_name')]

   # Return just the first match
   result = gp.wave.Hs.find_me_in(param_list, return_first=True)
   print(result)
   # Output: gp.wave.Hs('custom_name')

   # Get nothing if not found
   results = gp.wave.Dirm.find_me_in(param_list)
   print(results)
   # Output: []

Checking if Parameter is in List
---------------------------------

.. code-block:: python

   param_list = [
       gp.wave.Tp,
       gp.wave.Hs('swh'),
       gp.wave.Fp,
   ]

   # Check if Hs is in list (regardless of instance name)
   is_in = gp.wave.Hs.is_in(param_list)
   print(is_in)
   # Output: True

   # Check if Dirm is in list
   is_in = gp.wave.Dirm.is_in(param_list)
   print(is_in)
   # Output: False

Comparing Parameters
====================

Proper Parameter Comparison
----------------------------

Use ``is_same()`` to compare parameters correctly:

.. code-block:: python

   # Direct comparison doesn't work reliably
   hs1 = gp.wave.Hs
   hs2 = gp.wave.Hs()

   # Use is_same() instead
   print(hs1.is_same(hs2))
   # Output: True

   # Compare instances with different names
   hs1 = gp.wave.Hs('swh')
   hs2 = gp.wave.Hs('significant_wave_height')

   print(hs1.is_same(hs2))
   # Output: True

   # Compare with different parameter
   print(gp.wave.Hs.is_same(gp.wave.Tp))
   # Output: False

   # Compare class and instance
   print(gp.wave.Hs.is_same(gp.wave.Hs()))
   # Output: True

Class Comparison
----------------

You can also compare parameter classes directly:

.. code-block:: python

   hs_class = gp.wave.Hs
   hs_inst = gp.wave.Hs('swh')

   # Both have the same class
   print(hs_class.cls == hs_inst.cls)
   # Output: True
