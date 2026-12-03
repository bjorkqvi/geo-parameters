===============
Getting Started
===============

About geo-parameters
====================

The geo-parameters package is a metadata repository for geophysical parameters, with a primary focus on wave parameters. It's designed to be used as a core component of the `geo-skeletons <https://github.com/bjorkqvi/geo-skeletons>`_ package, which provides a framework for handling geophysical data with CF (Climate and Forecast) conventions.

This package defines standardized metadata for 152+ geophysical parameters across five categories: wave, wind, ocean, atmospheric, and grid parameters.

Installation
============

Installing geo-parameters is straightforward using pip or conda:

**Using pip:**

.. code-block:: bash

   pip install geo-parameters

**Using conda:**

.. code-block:: bash

   conda install -c conda-forge geo-parameters

Basic Usage
===========

Importing the Package
---------------------

.. code-block:: python

   import geo_parameters as gp

Accessing Parameters
--------------------

Parameters are organized into modules based on their physical property:

.. code-block:: python

   # Wave parameters
   hs = gp.wave.Hs
   tp = gp.wave.Tp

   # Wind parameters
   x_wind = gp.wind.XWind
   wind_magnitude = gp.wind.Wind

   # Ocean parameters
   current = gp.ocean.Current

   # Atmospheric parameters
   temperature = gp.atm.Temperature

   # Grid parameters
   latitude = gp.grid.Latitude

Understanding Parameter Information
------------------------------------

Each parameter has metadata that follows CF conventions:

.. code-block:: python

   # Get the CF standard name
   hs = gp.wave.Hs
   print(hs.standard_name())
   # Output: 'sea_surface_wave_significant_height'

   # Get the long descriptive name
   print(hs.long_name())
   # Output: 'significant wave height'

   # Get the units
   print(hs.units())
   # Output: 'm'

   # Check if CF conventions are used
   print(hs.cf())
   # Output: True

Working with Family Relationships
==================================

One of the most powerful features of geo-parameters is the ability to access related parameters through **family relationships**. Many geophysical parameters come in multiple forms (components, different coordinate systems, different conventions), and the package makes it easy to navigate between them.

Understanding Families
----------------------

Parameters often come in related groups. For example, wave direction parameters include:

- ``DirmSea`` (direction from mean direction)
- ``DirmSeaTo`` (direction to mean direction)
- ``DirmSeaX`` (x-component in relation to grid)
- ``DirmSeaY`` (y-component in relation to grid)

You can access all family members:

.. code-block:: python

   # Get a parameter
   dir_param = gp.wave.DirmSea

   # Find all family members
   family = dir_param.my_family()
   print(family)
   # Output: [DirmSea, DirmSeaTo, DirmSeaX, DirmSeaY]

   # Check if two parameters are in the same family
   is_twin = gp.wave.DirmSea.my_twin(gp.wave.DirmSeaX)
   print(is_twin)
   # Output: True

Finding Related Components
---------------------------

For vector parameters (wind, current, etc.), find x/y components:

.. code-block:: python

   # Wind family
   wind = gp.wind.Wind
   family = wind.my_family()
   # Output: [Wind, XWind, YWind]

   # Ocean current family
   current = gp.ocean.Current
   family = current.my_family()
   # Output: [Current, XCurrent, YCurrent]

Working with Instances
----------------------

You can create parameter instances with custom names:

.. code-block:: python

   # Create instance with default name
   hs_instance = gp.wave.Hs()
   print(hs_instance.name)
   # Output: 'hs'

   # Create instance with custom name
   hs_custom = gp.wave.Hs('hsig')
   print(hs_custom.name)
   # Output: 'hsig'

   # Instance still has access to metadata
   print(hs_custom.standard_name())
   # Output: 'sea_surface_wave_significant_height'

Finding Parameters
==================

Finding by Standard Name
------------------------

Use the ``get()`` function to find parameters by their standard name:

.. code-block:: python

   param = gp.get("sea_surface_wave_significant_height")
   print(param)
   # Output: <class 'geo_parameters.wave.Hs'>

   # Also works with aliases
   param = gp.get("significant_height_of_wind_and_swell_waves")
   print(param)
   # Output: <class 'geo_parameters.wave.Hs'>

Listing All Parameters
----------------------

Get a dictionary of all available parameters:

.. code-block:: python

   all_params = gp.dict_of_parameters()
   print(len(all_params))
   # Output: 152 (total number of parameters)

   # Get with aliases
   params_with_aliases = gp.dict_of_parameters(alias=True)

Getting a List of All Parameters
---------------------------------

.. code-block:: python

   param_list = gp.list_of_parameters()
   print(len(param_list))
   # Output: 152

Working with Type Checking
===========================

The package provides utility functions to check parameter types:

.. code-block:: python

   # Check if something is a geo-parameter
   gp.is_gp(gp.wave.Hs)  # True
   gp.is_gp(gp.wave.Hs())  # True
   gp.is_gp("not a parameter")  # False

   # Check if it's a class
   gp.is_gp_class(gp.wave.Hs)  # True
   gp.is_gp_class(gp.wave.Hs())  # False

   # Check if it's an instance
   gp.is_gp_instance(gp.wave.Hs)  # False
   gp.is_gp_instance(gp.wave.Hs())  # True

Decoding Parameters
-------------------

Convert between strings and parameter objects:

.. code-block:: python

   # Decode a string
   name, param = gp.decode('hs')
   print(name, param)  # Output: hs, None

   # Decode a class
   name, param = gp.decode(gp.wave.Hs)
   print(name, param)  # Output: hs, <class 'geo_parameters.wave.Hs'>

   # Decode an instance
   hs_inst = gp.wave.Hs('hsig')
   name, param = gp.decode(hs_inst)
   print(name, param)  # Output: hsig, gp.wave.Hs('hsig')

   # Initialize if class is provided
   name, param = gp.decode(gp.wave.Hs, init=True)
   print(name, param)  # Output: hs, gp.wave.Hs()

Next Steps
==========

Now that you understand the basics, explore:

- :doc:`user_guide/index` - Learn about parameter relationships and advanced features
- :doc:`examples` - See practical examples of using geo-parameters
- :doc:`reference/index` - Browse parameter modules and their contents
