==============
Geo-parameters
==============

**Metadata of geophysical parameters with CF standard names and relationships**

Geo-parameters is a Python package that provides a unified interface for working with geophysical parameters. Each parameter is represented as a class that follows the CF (Climate and Forecast) standard names, making it easy to understand relationships between parameters and work with geophysical data consistently.

.. toctree::
   :maxdepth: 2
   :caption: Contents:

   getting_started
   user_guide/index
   reference/index
   examples

**Quick Start**

Install geo-parameters with pip:

.. code-block:: bash

   pip install geo-parameters

Then use it in your code:

.. code-block:: python

   import geo_parameters as gp

   # Access parameters
   param = gp.wave.Hs
   print(param.standard_name())  # 'sea_surface_wave_significant_height'

   # Find related parameters
   family = param.my_family()
   print(family)  # View all related parameters

**Key Features**

- **Standard Names**: All parameters follow CF conventions
- **Parameter Relationships**: Discover how parameters relate to each other (components, directions, opposites)
- **XArray Integration**: Find parameters in xarray Datasets
- **Multiple Modules**: Ocean, wave, wind, atmospheric, and grid parameters
- **Easy Lookup**: Find parameters by standard name or alias

**About**

Geo-parameters forms the basis for generating "aware" Python classes for actual geophysical data using the `geo-skeletons <https://github.com/bjorkqvi/skeletons>`_ package.

.. image:: https://github.com/bjorkqvi/geo-parameters/actions/workflows/tests.yml/badge.svg
   :target: https://github.com/bjorkqvi/geo-parameters/actions/workflows/tests.yml
   :alt: Tests (python)
