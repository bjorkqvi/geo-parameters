Wind Parameters
===============

Overview
--------

**Module Location:** ``geo_parameters.wind``

This module contains 21 parameters describing 10-meter wind observations, including wind speed, components, gusts, and friction velocity. Wind parameters form families with components in different coordinate systems.

Using Parameter Families
~~~~~~~~~~~~~~~~~~~~~~~~

Wind parameters come in complementary component representations:

.. code-block:: python

   import geo_parameters as gp
   
   # Wind family
   wind = gp.wind.Wind
   family = wind.my_family()
   # {'x': XWind, 'y': YWind, 'east': EastWind, 'north': NorthWind, 
   #  'magnitude': Wind, 'direction': WindDir, 'opposite_direction': WindDirTo}
   
   # Rotate between coordinate systems
   x_wind = gp.wind.EastWind
   rotated = x_wind.rot()  # XWind (transforms geographic to grid coords)


Complete Parameter Reference
-----------------------------

.. _EastFrictionVelocity:

EastFrictionVelocity
~~~~~~~~~~~~~~~~~~~~

**Standard Name:** ``eastward_friction_velocity_in_air``

**Long Name:** ``friction velocity east-component``

**Default Short Name:** ``u_fv``

**Units:** m/s

**Role in Family:** east

**Family Members:**

- :ref:`XFrictionVelocity` (x)
- :ref:`YFrictionVelocity` (y)
- :ref:`NorthFrictionVelocity` (north)
- :ref:`FrictionVelocity` (magnitude)
- :ref:`FrictionVelocityDir` (direction)
- :ref:`FrictionVelocityDirTo` (opposite_direction)

.. _EastGust:

EastGust
~~~~~~~~

**Standard Name:** ``eastward_wind_gust``

**Long Name:** ``wind gust east-component``

**Default Short Name:** ``u_gust``

**Units:** m/s

**Role in Family:** east

**Family Members:**

- :ref:`XGust` (x)
- :ref:`YGust` (y)
- :ref:`NorthGust` (north)
- :ref:`Gust` (magnitude)
- :ref:`GustDir` (direction)
- :ref:`GustDirTo` (opposite_direction)

.. _EastWind:

EastWind
~~~~~~~~

**Standard Name:** ``eastward_wind``

**Long Name:** ``wind east-component``

**Default Short Name:** ``u_wind``

**Units:** m/s

**Role in Family:** east

**Family Members:**

- :ref:`XWind` (x)
- :ref:`YWind` (y)
- :ref:`NorthWind` (north)
- :ref:`Wind` (magnitude)
- :ref:`WindDir` (direction)
- :ref:`WindDirTo` (opposite_direction)

.. _FrictionVelocity:

FrictionVelocity
~~~~~~~~~~~~~~~~

**Standard Name:** ``magnitude_of_surface_friction_velocity_in_air``

**Long Name:** ``friction velocity``

**Default Short Name:** ``fv``

**Units:** m/s

**Role in Family:** magnitude

**Family Members:**

- :ref:`XFrictionVelocity` (x)
- :ref:`YFrictionVelocity` (y)
- :ref:`EastFrictionVelocity` (east)
- :ref:`NorthFrictionVelocity` (north)
- :ref:`FrictionVelocityDir` (direction)
- :ref:`FrictionVelocityDirTo` (opposite_direction)

.. _FrictionVelocityDir:

FrictionVelocityDir
~~~~~~~~~~~~~~~~~~~

**Standard Name:** ``friction_velocity_in_air_from_direction``

**Long Name:** ``friction velocity from-direction``

**Default Short Name:** ``fv_dir``

**Units:** deg

**Directional Convention:** from

**Role in Family:** direction

**Family Members:**

- :ref:`XFrictionVelocity` (x)
- :ref:`YFrictionVelocity` (y)
- :ref:`EastFrictionVelocity` (east)
- :ref:`NorthFrictionVelocity` (north)
- :ref:`FrictionVelocity` (magnitude)
- :ref:`FrictionVelocityDirTo` (opposite_direction)

.. _FrictionVelocityDirTo:

FrictionVelocityDirTo
~~~~~~~~~~~~~~~~~~~~~

**Standard Name:** ``friction_velocity_in_air_to_direction``

**Long Name:** ``friction velocity to-direction``

**Default Short Name:** ``fv_dir``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`XFrictionVelocity` (x)
- :ref:`YFrictionVelocity` (y)
- :ref:`EastFrictionVelocity` (east)
- :ref:`NorthFrictionVelocity` (north)
- :ref:`FrictionVelocity` (magnitude)
- :ref:`FrictionVelocityDir` (direction)

.. _Gust:

Gust
~~~~

**Standard Name:** ``wind_speed_of_gust``

**Long Name:** ``wind gust``

**Default Short Name:** ``gust``

**Units:** m/s

**Role in Family:** magnitude

**Family Members:**

- :ref:`XGust` (x)
- :ref:`YGust` (y)
- :ref:`EastGust` (east)
- :ref:`NorthGust` (north)
- :ref:`GustDir` (direction)
- :ref:`GustDirTo` (opposite_direction)

.. _GustDir:

GustDir
~~~~~~~

**Standard Name:** ``wind_gust_from_direction``

**Long Name:** ``wind gust from-direction``

**Default Short Name:** ``gust_dir``

**Units:** deg

**Directional Convention:** from

**Role in Family:** direction

**Family Members:**

- :ref:`XGust` (x)
- :ref:`YGust` (y)
- :ref:`EastGust` (east)
- :ref:`NorthGust` (north)
- :ref:`Gust` (magnitude)
- :ref:`GustDirTo` (opposite_direction)

.. _GustDirTo:

GustDirTo
~~~~~~~~~

**Standard Name:** ``wind_gust_to_direction``

**Long Name:** ``wind gust to-direction``

**Default Short Name:** ``gust_dir``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`XGust` (x)
- :ref:`YGust` (y)
- :ref:`EastGust` (east)
- :ref:`NorthGust` (north)
- :ref:`Gust` (magnitude)
- :ref:`GustDir` (direction)

.. _NorthFrictionVelocity:

NorthFrictionVelocity
~~~~~~~~~~~~~~~~~~~~~

**Standard Name:** ``northward_friction_velocity_in_air``

**Long Name:** ``friction velocity north-component``

**Default Short Name:** ``v_fv``

**Units:** m/s

**Role in Family:** north

**Family Members:**

- :ref:`XFrictionVelocity` (x)
- :ref:`YFrictionVelocity` (y)
- :ref:`EastFrictionVelocity` (east)
- :ref:`FrictionVelocity` (magnitude)
- :ref:`FrictionVelocityDir` (direction)
- :ref:`FrictionVelocityDirTo` (opposite_direction)

.. _NorthGust:

NorthGust
~~~~~~~~~

**Standard Name:** ``northward_wind_gust``

**Long Name:** ``wind gust north-component``

**Default Short Name:** ``v_gust``

**Units:** m/s

**Role in Family:** north

**Family Members:**

- :ref:`XGust` (x)
- :ref:`YGust` (y)
- :ref:`EastGust` (east)
- :ref:`Gust` (magnitude)
- :ref:`GustDir` (direction)
- :ref:`GustDirTo` (opposite_direction)

.. _NorthWind:

NorthWind
~~~~~~~~~

**Standard Name:** ``northward_wind``

**Long Name:** ``wind north-component``

**Default Short Name:** ``v_wind``

**Units:** m/s

**Role in Family:** north

**Family Members:**

- :ref:`XWind` (x)
- :ref:`YWind` (y)
- :ref:`EastWind` (east)
- :ref:`Wind` (magnitude)
- :ref:`WindDir` (direction)
- :ref:`WindDirTo` (opposite_direction)

.. _Wind:

Wind
~~~~

**Standard Name:** ``wind_speed``

**Long Name:** ``windspeed``

**Default Short Name:** ``ff``

**Units:** m/s

**Role in Family:** magnitude

**Family Members:**

- :ref:`XWind` (x)
- :ref:`YWind` (y)
- :ref:`EastWind` (east)
- :ref:`NorthWind` (north)
- :ref:`WindDir` (direction)
- :ref:`WindDirTo` (opposite_direction)

.. _WindDir:

WindDir
~~~~~~~

**Standard Name:** ``wind_from_direction``

**Long Name:** ``wind from-direction``

**Default Short Name:** ``dd``

**Units:** deg

**Directional Convention:** from

**Role in Family:** direction

**Family Members:**

- :ref:`XWind` (x)
- :ref:`YWind` (y)
- :ref:`EastWind` (east)
- :ref:`NorthWind` (north)
- :ref:`Wind` (magnitude)
- :ref:`WindDirTo` (opposite_direction)

.. _WindDirTo:

WindDirTo
~~~~~~~~~

**Standard Name:** ``wind_to_direction``

**Long Name:** ``wind to-direction``

**Default Short Name:** ``dd``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`XWind` (x)
- :ref:`YWind` (y)
- :ref:`EastWind` (east)
- :ref:`NorthWind` (north)
- :ref:`Wind` (magnitude)
- :ref:`WindDir` (direction)

.. _XFrictionVelocity:

XFrictionVelocity
~~~~~~~~~~~~~~~~~

**Standard Name:** ``x_friction_velocity_in_air``

**Long Name:** ``friction velocity x-component``

**Default Short Name:** ``x_fv``

**Units:** m/s

**Role in Family:** x

**Family Members:**

- :ref:`YFrictionVelocity` (y)
- :ref:`EastFrictionVelocity` (east)
- :ref:`NorthFrictionVelocity` (north)
- :ref:`FrictionVelocity` (magnitude)
- :ref:`FrictionVelocityDir` (direction)
- :ref:`FrictionVelocityDirTo` (opposite_direction)

.. _XGust:

XGust
~~~~~

**Standard Name:** ``x_wind_gust``

**Long Name:** ``wind gust x-component``

**Default Short Name:** ``x_gust``

**Units:** m/s

**Role in Family:** x

**Family Members:**

- :ref:`YGust` (y)
- :ref:`EastGust` (east)
- :ref:`NorthGust` (north)
- :ref:`Gust` (magnitude)
- :ref:`GustDir` (direction)
- :ref:`GustDirTo` (opposite_direction)

.. _XWind:

XWind
~~~~~

**Standard Name:** ``x_wind``

**Long Name:** ``wind x-component``

**Default Short Name:** ``x_wind``

**Units:** m/s

**Role in Family:** x

**Family Members:**

- :ref:`YWind` (y)
- :ref:`EastWind` (east)
- :ref:`NorthWind` (north)
- :ref:`Wind` (magnitude)
- :ref:`WindDir` (direction)
- :ref:`WindDirTo` (opposite_direction)

.. _YFrictionVelocity:

YFrictionVelocity
~~~~~~~~~~~~~~~~~

**Standard Name:** ``y_friction_velocity_in_air``

**Long Name:** ``friction velocity y-component``

**Default Short Name:** ``y_fv``

**Units:** m/s

**Role in Family:** y

**Family Members:**

- :ref:`XFrictionVelocity` (x)
- :ref:`EastFrictionVelocity` (east)
- :ref:`NorthFrictionVelocity` (north)
- :ref:`FrictionVelocity` (magnitude)
- :ref:`FrictionVelocityDir` (direction)
- :ref:`FrictionVelocityDirTo` (opposite_direction)

.. _YGust:

YGust
~~~~~

**Standard Name:** ``y_wind_gust``

**Long Name:** ``wind gust y-component``

**Default Short Name:** ``y_gust``

**Units:** m/s

**Role in Family:** y

**Family Members:**

- :ref:`XGust` (x)
- :ref:`EastGust` (east)
- :ref:`NorthGust` (north)
- :ref:`Gust` (magnitude)
- :ref:`GustDir` (direction)
- :ref:`GustDirTo` (opposite_direction)

.. _YWind:

YWind
~~~~~

**Standard Name:** ``y_wind``

**Long Name:** ``wind y-component``

**Default Short Name:** ``y_wind``

**Units:** m/s

**Role in Family:** y

**Family Members:**

- :ref:`XWind` (x)
- :ref:`EastWind` (east)
- :ref:`NorthWind` (north)
- :ref:`Wind` (magnitude)
- :ref:`WindDir` (direction)
- :ref:`WindDirTo` (opposite_direction)
