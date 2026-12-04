Ocean Parameters
================

Overview
--------

**Module Location:** ``geo_parameters.ocean``

This module contains 14 parameters describing ocean water properties and motion, including currents, temperature, salinity, sea level, and sea ice.

Using Parameter Families
~~~~~~~~~~~~~~~~~~~~~~~~

Ocean current parameters form families with components in different coordinate systems:

.. code-block:: python

   import geo_parameters as gp
   
   # Current family
   current = gp.ocean.Current
   family = current.my_family()
   # {'x': XCurrent, 'y': YCurrent, 'east': EastCurrent, 'north': NorthCurrent, 
   #  'magnitude': Current, 'direction': CurrentDir, 'opposite_direction': CurrentDirFrom}
   
   # Rotate between coordinate systems
   rotated = gp.ocean.EastCurrent.rot()  # XCurrent


Complete Parameter Reference
-----------------------------

.. _Current:

Current
~~~~~~~

**Standard Name:** ``sea_water_speed``

**Long Name:** ``current speed``

**Default Short Name:** ``current``

**Units:** m/s

**Role in Family:** magnitude

**Family Members:**

- :ref:`XCurrent` (x)
- :ref:`YCurrent` (y)
- :ref:`EastCurrent` (east)
- :ref:`NorthCurrent` (north)
- :ref:`CurrentDir` (direction)
- :ref:`CurrentDirFrom` (opposite_direction)

.. _CurrentDir:

CurrentDir
~~~~~~~~~~

**Standard Name:** ``sea_water_velocity_to_direction``

**Long Name:** ``current to-direction``

**Default Short Name:** ``current_dir``

**Units:** deg

**Directional Convention:** to

**Role in Family:** direction

**Family Members:**

- :ref:`XCurrent` (x)
- :ref:`YCurrent` (y)
- :ref:`EastCurrent` (east)
- :ref:`NorthCurrent` (north)
- :ref:`Current` (magnitude)
- :ref:`CurrentDirFrom` (opposite_direction)

.. _CurrentDirFrom:

CurrentDirFrom
~~~~~~~~~~~~~~

**Standard Name:** ``sea_water_velocity_from_direction``

**Long Name:** ``current from-direction``

**Default Short Name:** ``current_dir``

**Units:** deg

**Directional Convention:** from

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`XCurrent` (x)
- :ref:`YCurrent` (y)
- :ref:`EastCurrent` (east)
- :ref:`NorthCurrent` (north)
- :ref:`Current` (magnitude)
- :ref:`CurrentDir` (direction)

.. _EastCurrent:

EastCurrent
~~~~~~~~~~~

**Standard Name:** ``eastward_sea_water_velocity``

**Long Name:** ``current east-component``

**Default Short Name:** ``u_current``

**Units:** m/s

**Role in Family:** east

**Family Members:**

- :ref:`XCurrent` (x)
- :ref:`YCurrent` (y)
- :ref:`NorthCurrent` (north)
- :ref:`Current` (magnitude)
- :ref:`CurrentDir` (direction)
- :ref:`CurrentDirFrom` (opposite_direction)

.. _IceFraction:

IceFraction
~~~~~~~~~~~

**Standard Name:** ``sea_ice_area_fraction``

**Long Name:** ``sea ice fraction``

**Default Short Name:** ``ice_fraction``

**Units:** %

.. _IceThickness:

IceThickness
~~~~~~~~~~~~

**Standard Name:** ``sea_ice_thickness``

**Long Name:** ``sea ice thickness``

**Default Short Name:** ``ice_thickness``

**Units:** m

.. _NorthCurrent:

NorthCurrent
~~~~~~~~~~~~

**Standard Name:** ``northward_sea_water_velocity``

**Long Name:** ``current north-component``

**Default Short Name:** ``v_current``

**Units:** m/s

**Role in Family:** north

**Family Members:**

- :ref:`XCurrent` (x)
- :ref:`YCurrent` (y)
- :ref:`EastCurrent` (east)
- :ref:`Current` (magnitude)
- :ref:`CurrentDir` (direction)
- :ref:`CurrentDirFrom` (opposite_direction)

.. _SeaLevel:

SeaLevel
~~~~~~~~

**Standard Name:** ``sea_surface_elevation``

**Long Name:** ``sea surface height``

**Default Short Name:** ``eta``

**Units:** m

.. _SeaSurfaceDensity:

SeaSurfaceDensity
~~~~~~~~~~~~~~~~~

**Standard Name:** ``sea_surface_density``

**Long Name:** ``sea surface density``

**Default Short Name:** ``ssd``

**Units:** kg/m**3

.. _SeaSurfaceSalinity:

SeaSurfaceSalinity
~~~~~~~~~~~~~~~~~~

**Standard Name:** ``sea_surface_salinity``

**Long Name:** ``sea surface salinity``

**Default Short Name:** ``sss``

**Units:** g/kg

.. _SeaSurfaceTemperature:

SeaSurfaceTemperature
~~~~~~~~~~~~~~~~~~~~~

**Standard Name:** ``sea_surface_temperature``

**Long Name:** ``sea surface temperature``

**Default Short Name:** ``sst``

**Units:** K

.. _WaterDepth:

WaterDepth
~~~~~~~~~~

**Standard Name:** ``sea_floor_depth_below_sea_surface``

**Long Name:** ``water_depth``

**Default Short Name:** ``depth``

**Units:** m

.. _XCurrent:

XCurrent
~~~~~~~~

**Standard Name:** ``sea_water_x_velocity``

**Long Name:** ``current x-component``

**Default Short Name:** ``x_current``

**Units:** m/s

**Role in Family:** x

**Family Members:**

- :ref:`YCurrent` (y)
- :ref:`EastCurrent` (east)
- :ref:`NorthCurrent` (north)
- :ref:`Current` (magnitude)
- :ref:`CurrentDir` (direction)
- :ref:`CurrentDirFrom` (opposite_direction)

.. _YCurrent:

YCurrent
~~~~~~~~

**Standard Name:** ``sea_water_y_velocity``

**Long Name:** ``current y-component``

**Default Short Name:** ``y_current``

**Units:** m/s

**Role in Family:** y

**Family Members:**

- :ref:`XCurrent` (x)
- :ref:`EastCurrent` (east)
- :ref:`NorthCurrent` (north)
- :ref:`Current` (magnitude)
- :ref:`CurrentDir` (direction)
- :ref:`CurrentDirFrom` (opposite_direction)
