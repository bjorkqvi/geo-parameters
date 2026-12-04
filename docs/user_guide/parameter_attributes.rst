=======================
Parameter Attributes
=======================

Understanding Parameter Metadata
=================================

Each parameter has metadata that provides information about the quantity it represents.

Standard Names
--------------

The CF standard name is a unique identifier for a parameter:

.. code-block:: python

   import geo_parameters as gp

   param = gp.wave.Hs
   print(param.standard_name())
   # Output: 'sea_surface_wave_significant_height'

   # Some parameters have aliases
   print(gp.wave.Hs.standard_name(alias=True))
   # Output: 'significant_height_of_wind_and_swell_waves'

   # Get all aliases
   aliases = gp.wave.Hs.standard_aliases()
   print(aliases)
   # Output: ['sea_surface_wave_significant_height', 'significant_height_of_wind_and_swell_waves']

Long Names
----------

A human-readable description of the parameter:

.. code-block:: python

   param = gp.wave.Tp
   print(param.long_name())
   # Output: 'peak wave period'

Units
-----

The standard unit for the parameter:

.. code-block:: python

   print(gp.wave.Hs.units())
   # Output: 'm'

   print(gp.wave.Tp.units())
   # Output: 's'

   print(gp.wind.Wind.units())
   # Output: 'm/s'

CF Convention Compliance
------------------------

Check if a parameter follows CF conventions:

.. code-block:: python

   print(gp.wave.Hs.cf())
   # Output: True

   # All standard parameters follow CF conventions
   for param in gp.list_of_parameters():
       assert param.cf() == True

Directional Conventions
-----------------------

For directional parameters, check the convention being used:

.. code-block:: python

   # 'from' direction convention
   param = gp.wave.Dirp
   print(param.dir_type())
   # Output: 'from'

   print(param.standard_name())
   # Output: 'sea_surface_wave_from_direction_at_variance_spectral_density_maximum'

   # 'to' direction convention
   param_to = gp.wave.DirpTo
   print(param_to.dir_type())
   # Output: 'to'

   print(param_to.standard_name())
   # Output: 'sea_surface_wave_to_direction_at_variance_spectral_density_maximum'

   # Non-directional parameters return None
   print(gp.wave.Hs.dir_type())
   # Output: None

Projection Types
----------------

For grid parameters, check the projection type:

.. code-block:: python

   param = gp.grid.Latitude
   print(param.projection_type())
   # Output: None

   # Rotated latitude
   param_rot = gp.grid.RotatedLatitude
   print(param_rot.projection_type())
   # Output: 'rotated'

Working with Parameter Classes
===============================

Class Accessor
--------------

Get the class from either a class or instance:

.. code-block:: python

   param_class = gp.wave.Hs
   param_inst = gp.wave.Hs('custom_name')

   # Both return the same class
   print(param_class.cls)
   # Output: <class 'geo_parameters.wave.Hs'>

   print(param_inst.cls)
   # Output: <class 'geo_parameters.wave.Hs'>

   # Useful in polymorphic code
   def get_class(param):
       return param.cls

Parameter Metadata Dictionary
-----------------------------

Get a complete dictionary of parameter metadata:

.. code-block:: python

   metadata = gp.wave.Tp.meta_dict()
   print(metadata)
   # Output: {
   #   'long_name': 'peak wave period',
   #   'units': 's',
   #   'cf': True,
   #   'standard_name': 'sea_surface_wave_period_at_variance_spectral_density_maximum',
   #   ...
   # }

Attributes for Parameters in xarray
====================================

When working with xarray datasets, parameter metadata can be used as variable attributes:

.. code-block:: python

   param = gp.wave.Hs

   # Create xarray DataArray with metadata
   import xarray as xr
   da = xr.DataArray(
       data=[[1.0, 2.0], [3.0, 4.0]],
       coords={'x': [0, 1], 'y': [0, 1]},
       name=param.name
   )

   # Add standard name as attribute
   da.attrs['standard_name'] = param.standard_name()
   da.attrs['long_name'] = param.long_name()
   da.attrs['units'] = param.units()

   print(da)
