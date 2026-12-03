=======================
Parameter Relationships
=======================

One of the most powerful features of geo-parameters is the ability to discover relationships between parameters. This is crucial for understanding how geophysical quantities relate to each other.

Overview
========

Parameters can have various relationships with other parameters:

- **Components**: Parameters that make up a magnitude (e.g., x and y wind components make up total wind)
- **Magnitude**: The combined quantity from components
- **Direction**: The directional component associated with a vector
- **Opposite Direction**: The opposite directional convention (from vs. to)
- **Period vs. Frequency**: Inverse relationships between time and frequency domains
- **Angular Frequency**: Alternative frequency representation
- **Twin**: The perpendicular component (e.g., x component has y twin)
- **Rotation**: Related parameter with different coordinate system (e.g., x/y to east/north)

**Important Distinctions:**

a) **Coordinate Systems**: The 'x' and 'y' components are given in relation to the **grid coordinate reference system** (CRS), which defines how the data is structured in space. In contrast, the 'north' and 'east' components are given in reference to **true north** and **east** (geographic directions independent of grid orientation).

b) **Directional Conventions**: 'direction' and 'opposite_direction' represent different conventions for which way a quantity points. For **wind**, the 'direction' represents the direction the wind is **coming from** (meteorological convention), while 'opposite_direction' points to where the wind is **going to**. For **ocean currents**, this is reversed: the 'direction' represents where the current is **going to**, while 'opposite_direction' points to where it's **coming from**. This reflects common domain conventions.

c) **Example - Wind Parameters**:

.. code-block:: python

   import geo_parameters as gp

   # Wind at 90° (from East)
   wind_dir = gp.wind.WindDir()
   print(wind_dir.standard_name())
   # 'wind_from_direction'  - meteorological convention

   # This is the opposite direction (wind going to)
   wind_dir_to = gp.wind.WindDirTo()
   print(wind_dir_to.standard_name())
   # 'wind_to_direction'  - inverse of wind_from_direction

   # For comparison - Ocean current has opposite convention
   current_dir = gp.ocean.CurrentDir()
   print(current_dir.standard_name())
   # 'sea_water_velocity_to_direction'  - current going TO a direction

Working with Families
=====================

The ``my_family()`` method returns a dictionary of all related parameters:

Wind Parameters Example
------------------------

.. code-block:: python

   import geo_parameters as gp

   # Get the family of related wind parameters
   family = gp.wind.XWind.my_family()
   print(family)
   # Output: {
   #   'x': <class 'geo_parameters.wind.XWind'>,
   #   'y': <class 'geo_parameters.wind.YWind'>,
   #   'east': <class 'geo_parameters.wind.EastWind'>,
   #   'north': <class 'geo_parameters.wind.NorthWind'>,
   #   'magnitude': <class 'geo_parameters.wind.Wind'>,
   #   'direction': <class 'geo_parameters.wind.WindDir'>,
   #   'opposite_direction': <class 'geo_parameters.wind.WindDirTo'>,
   # }

   # Get a specific related parameter
   y_wind = gp.wind.XWind.my_family('y')
   print(y_wind)
   # Output: <class 'geo_parameters.wind.YWind'>

   # Check standard name
   print(gp.wind.XWind.my_family('magnitude').standard_name())
   # Output: 'eastward_wind'

Wave Period Parameters Example
-------------------------------

.. code-block:: python

   # Period, frequency, and angular frequency are related
   family = gp.wave.Tp.my_family()
   print(family)
   # Output: {
   #   'period': <class 'geo_parameters.wave.Tp'>,
   #   'frequency': <class 'geo_parameters.wave.Fp'>,
   #   'angular_frequency': <class 'geo_parameters.wave.Wp'>
   # }

   # Convert between representations
   tp_period = gp.wave.Tp
   fp_frequency = tp_period.my_family('frequency')
   wp_angular = tp_period.my_family('angular_frequency')

Wave Direction Parameters Example
----------------------------------

.. code-block:: python

   # Directions can have from/to conventions
   family = gp.wave.Dirp.my_family()
   print(family)
   # Output: {
   #   'direction': <class 'geo_parameters.wave.Dirp'>,
   #   'opposite_direction': <class 'geo_parameters.wave.DirpTo'>
   # }

   print(gp.wave.Dirp.standard_name())
   # Output: 'sea_surface_wave_from_direction_at_variance_spectral_density_maximum'

   print(gp.wave.Dirp.my_family('opposite_direction').standard_name())
   # Output: 'sea_surface_wave_to_direction_at_variance_spectral_density_maximum'

Understanding Parameter Roles
=============================

The ``i_am()`` method tells you what role a parameter plays in its family:

.. code-block:: python

   # Wind components
   print(gp.wind.XWind.i_am())
   # Output: 'x'

   print(gp.wind.Wind.i_am())
   # Output: 'magnitude'

   # Wave periods
   print(gp.wave.Tp.i_am())
   # Output: 'period'

   print(gp.wave.Fp.i_am())
   # Output: 'frequency'

   # Wave direction
   print(gp.wave.Dirp.i_am())
   # Output: 'direction'

   # Parameters without family relationships
   print(gp.wave.Hs.i_am())
   # Output: None

Finding Twin Parameters
=======================

For vector components, use ``my_twin()`` to find the perpendicular component:

.. code-block:: python

   # Find the y component if you have x
   y_wind = gp.wind.XWind.my_twin()
   print(y_wind)
   # Output: <class 'geo_parameters.wind.YWind'>

   # This works symmetrically
   x_wind = gp.wind.YWind.my_twin()
   print(x_wind)
   # Output: <class 'geo_parameters.wind.XWind'>

Finding Rotated Parameters
===========================

Use ``rot()`` to find the same parameter in a different coordinate system:

.. code-block:: python

   # From x/y to east/north coordinates
   east_wind = gp.wind.XWind.rot()
   print(east_wind)
   # Output: <class 'geo_parameters.wind.EastWind'>

   # Rotate the twin
   north_wind = gp.wind.XWind.rot().my_twin()
   print(north_wind)
   # Output: <class 'geo_parameters.wind.NorthWind'>

   # Reverse rotation
   x_wind = gp.wind.EastWind.rot()
   print(x_wind)
   # Output: <class 'geo_parameters.wind.XWind'>

Finding Opposite Directions
============================

For directional parameters, use ``opposite_direction()`` to get the opposite convention:

.. code-block:: python

   # From "direction" to "opposite_direction"
   dir_to = gp.wave.StokesDir.opposite_direction()
   print(dir_to)
   # Output: <class 'geo_parameters.wave.StokesDirFrom'>

   print(gp.wave.StokesDir.standard_name())
   # Output: 'sea_surface_wave_stokes_drift_to_direction'

   print(dir_to.standard_name())
   # Output: 'sea_surface_wave_stokes_drift_from_direction'

   # Can also access via my_family()
   dir_to_alt = gp.wave.StokesDir.my_family('opposite_direction')
   print(dir_to_alt == dir_to)
   # Output: True

Working with Complex Families
==============================

Some parameters have complex families with multiple components:

.. code-block:: python

   # Stokes drift has x, y, east, north, magnitude, and directions
   family = gp.wave.StokesDir.my_family()
   print(len(family))
   # Output: 7

   # Find the x component from direction
   x_stokes = gp.wave.StokesDir.my_family('x')
   print(x_stokes)
   # Output: <class 'geo_parameters.wave.XStokes'>

   # Verify relationship
   print(gp.wave.StokesDir.my_family('magnitude').standard_name())
   # Output: 'sea_surface_wave_stokes_drift_speed'

   # Access perpendicular component
   y_stokes = gp.wave.StokesDir.my_family('x').my_twin()
   print(y_stokes)
   # Output: <class 'geo_parameters.wave.YStokes'>

Parameters Without Relationships
=================================

Some parameters don't have family relationships:

.. code-block:: python

   # Significant wave height has no related parameters
   family = gp.wave.Hs.my_family()
   print(family)
   # Output: {}

   print(gp.wave.Hs.i_am())
   # Output: None

   # Attempting to get a non-existent relationship returns None
   print(gp.wave.Hs.my_family('magnitude'))
   # Output: None
