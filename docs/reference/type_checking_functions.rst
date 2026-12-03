Type Checking Functions
=======================

.. _is_gp:

is_gp(obj)
----------

.. code-block:: python

   geo_parameters.is_gp(obj)

Check if an object is a geo-parameter (class or instance).

**Parameters:**
    ``obj`` - Object to check

**Returns:**
    ``bool`` - True if obj is a parameter class or instance

---

.. _is_gp_class:

is_gp_class(obj)
----------------

.. code-block:: python

   geo_parameters.is_gp_class(obj)

Check if an object is a parameter class.

**Parameters:**
    ``obj`` - Object to check

**Returns:**
    ``bool`` - True if obj is a parameter class

---

.. _is_gp_instance:

is_gp_instance(obj)
-------------------

.. code-block:: python

   geo_parameters.is_gp_instance(obj)

Check if an object is a parameter instance.

**Parameters:**
    ``obj`` - Object to check

**Returns:**
    ``bool`` - True if obj is a parameter instance

---

.. _is_same_class:

is_same_class(obj1, obj2)
-------------------------

.. code-block:: python

   geo_parameters.is_same_class(obj1, obj2)

Check if two objects are instances of the same parameter class.

**Parameters:**
    ``obj1`` - First object (class or instance)
    ``obj2`` - Second object (class or instance)

**Returns:**
    ``bool`` - True if both objects represent the same parameter

---

.. _decode:

decode(obj, init=False)
-----------------------

.. code-block:: python

   geo_parameters.decode(obj, init=False)

Decode a parameter or string to a name and parameter.

**Parameters:**
    ``obj`` - Parameter class, instance, or string
    ``init`` (bool, optional): If True and obj is a class, initialize an instance. Default: False

**Returns:**
    ``tuple[str, type[MetaParameter] | None]`` - Tuple of (name, parameter)

**Example:**

.. code-block:: python

   import geo_parameters as gp
   
   # Decode different types
   name, param = gp.decode('hs')  # (name='hs', param=None)
   name, param = gp.decode(gp.wave.Hs)  # (name='hs', param=<class Hs>)
   name, param = gp.decode(gp.wave.Hs('swh'))  # (name='swh', param=Hs('swh'))

---
