==============
Geo-parameters
==============

**Metadata of geophysical parameters with CF standard names and relationships**

Geo-parameters is a Python package that provides a unified interface for working with geophysical parameters. Each parameter is represented as a class that follows the CF (Climate and Forecast) standard names, making it easy to understand relationships between parameters and work with geophysical data consistently.

It's designed to be used as a core component of the `geo-skeletons <https://github.com/bjorkqvi/geo-skeletons>`_ package, which provides a framework for handling geophysical data with CF (Climate and Forecast) conventions.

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
   print(param.standard_name())

   # Find related parameters
   param = gp.wind.Wind
   family = param.my_family()
   
   # Navigate between family members
   x_component = param.my_family('x')
   y_component = x_component.my_twin()
   north_component = y_component.rot()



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
