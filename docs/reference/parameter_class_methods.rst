MetaParameter Class Methods
============================

All parameter classes inherit from ``MetaParameter`` and provide these methods for accessing metadata and performing operations.

.. _standard_name:

standard_name(strict=False, alias=False)
----------------------------------------

.. code-block:: python

   param_class.standard_name(strict=False, alias=False)

Get the CF standard name.

**Parameters:**
    ``strict`` (bool, optional): If True, enforce strict CF conventions. Default: False
    ``alias`` (bool, optional): If True, return an alias if available. Default: False

**Returns:**
    ``str`` - The standard name

---

.. _long_name:

long_name()
-----------

.. code-block:: python

   param_class.long_name()

Get the long descriptive name.

**Returns:**
    ``str`` - The long descriptive name

---

.. _units:

units()
-------

.. code-block:: python

   param_class.units()

Get the standard units.

**Returns:**
    ``str`` - The units string

---

.. _cf:

cf()
----

.. code-block:: python

   param_class.cf()

Check if the parameter follows CF conventions.

**Returns:**
    ``bool`` - Always True for geo-parameters (all follow CF conventions)

---

.. _my_family:

my_family()
-----------

.. code-block:: python

   param_class.my_family()

Get the dictionary of related parameters.

Returns a dictionary showing all parameters in the same family, keyed by their role or relationship type (e.g., 'x', 'y', 'magnitude', 'direction').

**Returns:**
    ``dict`` - Dictionary of related parameters

**Example:**

.. code-block:: python

   import geo_parameters as gp
   
   # Wind family
   family = gp.wind.Wind.my_family()
   # {'x': XWind, 'y': YWind, 'east': EastWind, 'north': NorthWind, 
   #  'magnitude': Wind, 'direction': WindDir, 'opposite_direction': WindDirTo}

---

.. _i_am:

i_am()
------

.. code-block:: python

   param_class.i_am()

Get the role of this parameter in its family.

Returns the role identifier (e.g., 'x', 'y', 'magnitude', 'direction') or None if the parameter is standalone.

**Returns:**
    ``str | None`` - The role in the family or None

---

.. _my_twin:

my_twin()
---------

.. code-block:: python

   param_class.my_twin()

Get the perpendicular component (for vector components).

For 2D vector components (e.g., XWind), returns the perpendicular component (e.g., YWind).

**Returns:**
    ``type[MetaParameter] | None`` - The twin component or None

---

.. _rot:

rot()
-----

.. code-block:: python

   param_class.rot()

Get the same parameter in a different coordinate system.

Transforms between geographic (east/north) and grid (x/y) coordinate systems.

**Returns:**
    ``type[MetaParameter] | None`` - The same parameter in rotated coordinates or None

**Example:**

.. code-block:: python

   import geo_parameters as gp
   
   # Transform between coordinate systems
   rotated = gp.wind.EastWind.rot()  # XWind (geographic to grid)
   rotated_back = gp.wind.XWind.rot()  # EastWind (grid to geographic)

---

.. _opposite_direction:

opposite_direction()
--------------------

.. code-block:: python

   param_class.opposite_direction()

Get the parameter with opposite directional convention.

For direction parameters with 'from' convention, returns the 'to' convention and vice versa.

**Returns:**
    ``type[MetaParameter] | None`` - The same parameter with opposite direction or None

---

.. _dir_type:

dir_type()
----------

.. code-block:: python

   param_class.dir_type()

Get the directional convention.

**Returns:**
    ``str | None`` - 'from', 'to', or None

---

.. _projection_type:

projection_type()
-----------------

.. code-block:: python

   param_class.projection_type()

Get the projection type.

**Returns:**
    ``str | None`` - Projection type or None

---

.. _find_me_in_ds:

find_me_in_ds(ds, return_first=False)
-------------------------------------

.. code-block:: python

   param_class.find_me_in_ds(ds, return_first=False)

Find this parameter in an xarray Dataset.

Searches all variables in the dataset for one that matches this parameter.

**Parameters:**
    ``ds`` - xarray Dataset to search
    ``return_first`` (bool, optional): If True, return first match. Default: False

**Returns:**
    ``str | list[str] | None`` - Variable name(s) or None if not found

---

.. _find_me_in:

find_me_in(collection, return_first=False)
-------------------------------------------

.. code-block:: python

   param_class.find_me_in(collection, return_first=False)

Find this parameter in a list or collection.

**Parameters:**
    ``collection`` - List or collection to search
    ``return_first`` (bool, optional): If True, return first match. Default: False

**Returns:**
    ``object | list | None`` - Matching object(s) or None if not found

---

.. _is_in:

is_in(collection)
-----------------

.. code-block:: python

   param_class.is_in(collection)

Check if this parameter is in a list or collection.

**Parameters:**
    ``collection`` - List or collection to check

**Returns:**
    ``bool`` - True if parameter is in collection

---

.. _is_same:

is_same(other)
--------------

.. code-block:: python

   param_class.is_same(other)

Check if another parameter represents the same quantity.

Useful for comparing parameters that may be in different coordinate systems or with different naming conventions.

**Parameters:**
    ``other`` - Parameter class or instance to compare

**Returns:**
    ``bool`` - True if both represent the same parameter

---

.. _standard_aliases:

standard_aliases()
------------------

.. code-block:: python

   param_class.standard_aliases()

Get list of all standard name aliases.

Returns alternative standard names by which this parameter is known.

**Returns:**
    ``list[str]`` - List of alias standard names

---

.. _meta_dict:

meta_dict()
-----------

.. code-block:: python

   param_class.meta_dict()

Get a dictionary of all metadata.

Returns a comprehensive dictionary containing all metadata about this parameter.

**Returns:**
    ``dict`` - Complete metadata dictionary

---
