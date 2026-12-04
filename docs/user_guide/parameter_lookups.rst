====================
Parameter Lookups
====================

Finding and Retrieving Parameters
==================================

Finding by Standard Name
------------------------

The most reliable way to find a parameter is by its CF standard name:

.. code-block:: python

   import geo_parameters as gp

   # Find by exact standard name
   param = gp.get("sea_surface_wave_significant_height")
   print(param)
   # Output: <class 'geo_parameters.wave.Hs'>

   # Case-sensitive matching
   param = gp.get("Sea_Surface_Wave_Significant_Height")
   print(param)
   # Output: None

Finding by Alias
----------------

Many parameters have alternative standard names (aliases):

.. code-block:: python

   # Primary standard name
   param1 = gp.get("sea_surface_wave_significant_height")

   # Alternative standard name (alias)
   param2 = gp.get("significant_height_of_wind_and_swell_waves")

   # Both return the same parameter
   print(param1 == param2)
   # Output: True

   # Non-existent name returns None
   param3 = gp.get("nonexistent_parameter")
   print(param3)
   # Output: None

Getting All Parameters
======================

Dictionary of All Parameters
-----------------------------

Get a dictionary mapping standard names to parameters:

.. code-block:: python

   all_params = gp.dict_of_parameters()
   print(len(all_params))
   # Output: 152

   # Access parameter by name
   hs = all_params['sea_surface_wave_significant_height']
   print(hs)
   # Output: <class 'geo_parameters.wave.Hs'>

With Aliases
------------

Include aliases in the dictionary:

.. code-block:: python

   params_with_aliases = gp.dict_of_parameters(alias=True)
   print(len(params_with_aliases))
   # Output: 165 (more than 152 due to aliases)

   # Access by alias
   hs_alias = params_with_aliases['significant_height_of_wind_and_swell_waves']
   print(hs_alias)
   # Output: <class 'geo_parameters.wave.Hs'>

List of All Parameters
----------------------

Get a list of all parameter classes:

.. code-block:: python

   param_list = gp.list_of_parameters()
   print(len(param_list))
   # Output: 152

   # Useful for iteration
   for param in param_list:
       print(f"{param.__name__}: {param.standard_name()}")

   # Find by property
   wave_params = [p for p in param_list 
                  if 'wave' in p.__module__]
   print(len(wave_params))
   # Output: 54

Creating Parameter Dictionaries
================================

From Parameter Strings
-----------------------

Create a dictionary from a list of standard names:

.. code-block:: python

   param_strings = [
       'sea_surface_wave_significant_height',
       'eastward_wind_component',
       'latitude',
   ]

   param_dict = gp.create_parameter_dict(param_strings)
   print(param_dict)
   # Output: {
   #   'sea_surface_wave_significant_height': <class 'geo_parameters.wave.Hs'>,
   #   'eastward_wind_component': <class 'geo_parameters.wind.XWind'>,
   #   'latitude': <class 'geo_parameters.grid.Latitude'>,
   # }

Filtering by Module
===================

Getting Parameters from Specific Modules
-----------------------------------------

.. code-block:: python

   all_params = gp.list_of_parameters()

   # Wave parameters
   wave_params = [p for p in all_params if 'wave' in p.__module__]
   print(f"Wave: {len(wave_params)} parameters")
   # Output: Wave: 54 parameters

   # Wind parameters
   wind_params = [p for p in all_params if 'wind' in p.__module__]
   print(f"Wind: {len(wind_params)} parameters")
   # Output: Wind: 21 parameters

   # Ocean parameters
   ocean_params = [p for p in all_params if 'ocean' in p.__module__]
   print(f"Ocean: {len(ocean_params)} parameters")
   # Output: Ocean: 14 parameters

   # Atmospheric parameters
   atm_params = [p for p in all_params if 'atm' in p.__module__]
   print(f"Atmospheric: {len(atm_params)} parameters")
   # Output: Atmospheric: 4 parameters

   # Grid parameters
   grid_params = [p for p in all_params if 'grid' in p.__module__]
   print(f"Grid: {len(grid_params)} parameters")
   # Output: Grid: 7 parameters

Searching by Properties
=======================

Finding Related Parameters
---------------------------

Use parameter relationships to find related parameters:

.. code-block:: python

   # Start with Hs, find all wave parameters
   family = gp.wave.Hs.my_family()
   # Even though Hs has no family, we can search by module

   # Find all periods and frequencies
   time_params = []
   for param in gp.list_of_parameters():
       role = param.i_am()
       if role in ['period', 'frequency', 'angular_frequency']:
           time_params.append(param)

   print(f"Found {len(time_params)} time-domain parameters")

Finding Directional Parameters
-------------------------------

.. code-block:: python

   directional = []
   for param in gp.list_of_parameters():
       if param.dir_type() is not None:
           directional.append(param)

   print(f"Found {len(directional)} directional parameters")

   # Separate by convention
   from_dir = [p for p in directional if p.dir_type() == 'from']
   to_dir = [p for p in directional if p.dir_type() == 'to']

   print(f"'From' convention: {len(from_dir)} parameters")
   print(f"'To' convention: {len(to_dir)} parameters")

Summary
=======

Parameter lookup summary:

| Task | Function | Returns |
|------|----------|---------|
| Find by standard name | ``gp.get(name)`` | Parameter class or None |
| Get all parameters dict | ``gp.dict_of_parameters()`` | Dictionary |
| Get all with aliases | ``gp.dict_of_parameters(alias=True)`` | Dictionary with aliases |
| Get list of all | ``gp.list_of_parameters()`` | List of parameter classes |
| Create from names | ``gp.create_parameter_dict(names)`` | Dictionary |
| Find in dataset | ``param.find_me_in_ds(ds)`` | List of variable names |
| Find in list | ``param.find_me_in(list)`` | Matching parameters |
| Check if in list | ``param.is_in(list)`` | Boolean |
