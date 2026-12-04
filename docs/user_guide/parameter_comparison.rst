=======================
Parameter Comparison
=======================

This guide covers the different ways to compare and check parameters.

Type Checking
=============

Identifying Geo-Parameters
---------------------------

Use the utility functions to check if something is a geo-parameter:

.. code-block:: python

   import geo_parameters as gp

   # Check if something is any type of geo-parameter
   print(gp.is_gp(gp.wave.Hs))
   # Output: True

   print(gp.is_gp(gp.wave.Hs()))
   # Output: True

   print(gp.is_gp("not_a_parameter"))
   # Output: False

   print(gp.is_gp(123))
   # Output: False

Checking for Classes
---------------------

Distinguish between classes and instances:

.. code-block:: python

   param_class = gp.wave.Hs
   param_instance = gp.wave.Hs('swh')

   # Check if it's a class
   print(gp.is_gp_class(param_class))
   # Output: True

   print(gp.is_gp_class(param_instance))
   # Output: False

Checking for Instances
-----------------------

.. code-block:: python

   param_class = gp.wave.Hs
   param_instance = gp.wave.Hs('swh')

   # Check if it's an instance
   print(gp.is_gp_instance(param_class))
   # Output: False

   print(gp.is_gp_instance(param_instance))
   # Output: True

Comparing Parameters
====================

Using is_same()
---------------

The recommended way to compare parameters is using ``is_same()``:

.. code-block:: python

   # Compare class with class
   print(gp.wave.Hs.is_same(gp.wave.Hs))
   # Output: True

   # Compare instance with instance (name doesn't matter)
   hs1 = gp.wave.Hs('swh')
   hs2 = gp.wave.Hs('hsig')
   print(hs1.is_same(hs2))
   # Output: True

   # Compare class with instance
   print(gp.wave.Hs.is_same(gp.wave.Hs()))
   # Output: True

   # Different parameters
   print(gp.wave.Hs.is_same(gp.wave.Tp))
   # Output: False

Using Class Comparison
-----------------------

Alternative approach using the ``cls`` attribute:

.. code-block:: python

   param1 = gp.wave.Hs
   param2 = gp.wave.Hs('custom_name')

   # Compare classes
   print(param1.cls == param2.cls)
   # Output: True

   # Works with instances too
   inst1 = gp.wave.Hs('name1')
   inst2 = gp.wave.Hs('name2')
   print(inst1.cls == inst2.cls)
   # Output: True

Checking if Same Class
----------------------

Utility function for checking if objects are the same class:

.. code-block:: python

   param1 = gp.wave.Hs
   param2 = gp.wave.Hs('swh')
   param3 = gp.wave.Tp

   # Check same class
   print(gp.is_same_class(param1, param2))
   # Output: True

   print(gp.is_same_class(param1, param3))
   # Output: False

   # Works with instances
   inst1 = gp.wave.Hs('swh')
   inst2 = gp.wave.Hs('hsig')
   print(gp.is_same_class(inst1, inst2))
   # Output: True

Decoding Parameters
===================

Converting Between Types
------------------------

The ``decode()`` function converts between strings and parameter objects:

.. code-block:: python

   # Decode a string
   name, param = gp.decode('hs')
   print(name)      # Output: 'hs'
   print(param)     # Output: None

   # Decode a class
   name, param = gp.decode(gp.wave.Hs)
   print(name)      # Output: 'hs'
   print(param)     # Output: <class 'geo_parameters.wave.Hs'>

   # Decode an instance
   hs_inst = gp.wave.Hs('custom_name')
   name, param = gp.decode(hs_inst)
   print(name)      # Output: 'custom_name'
   print(param)     # Output: gp.wave.Hs('custom_name')

Initializing During Decode
---------------------------

You can initialize a class during decoding:

.. code-block:: python

   # Initialize if only class is provided
   name, param = gp.decode(gp.wave.Hs, init=True)
   print(name)      # Output: 'hs'
   print(param)     # Output: gp.wave.Hs()
   print(type(param))  # Output: <class 'geo_parameters.wave.Hs'>

Practical Examples
==================

Type-Safe Parameter Handling
-----------------------------

Write functions that handle both classes and instances:

.. code-block:: python

   def process_parameter(param):
       # Normalize input to class
       if gp.is_gp_instance(param):
           param_class = param.cls
       elif gp.is_gp_class(param):
           param_class = param
       else:
           raise TypeError(f"Expected geo-parameter, got {type(param)}")

       # Now work with param_class
       print(f"Standard name: {param_class.standard_name()}")
       print(f"Units: {param_class.units()}")
       print(f"CF compliant: {param_class.cf()}")

   # Use with class
   process_parameter(gp.wave.Hs)

   # Use with instance
   process_parameter(gp.wave.Hs('swh'))

Polymorphic Collections
-----------------------

Handle collections with mixed parameter types:

.. code-block:: python

   parameters = [
       gp.wave.Hs,
       gp.wave.Hs('custom'),
       gp.wave.Tp,
       gp.wind.Wind,
   ]

   # Find all unique parameter classes
   unique_classes = set()
   for param in parameters:
       name, param_obj = gp.decode(param, init=True)
       unique_classes.add(param_obj.cls)

   print(len(unique_classes))
   # Output: 3
