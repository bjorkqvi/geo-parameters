Core Functions
==============

.. _list_of_parameters:

list_of_parameters()
--------------------

.. code-block:: python

   geo_parameters.list_of_parameters()

Returns a list of all available parameter classes.

**Returns:**
    ``list[type[MetaParameter]]`` - List of all parameter classes

**Example:**

.. code-block:: python

   import geo_parameters as gp
   
   all_params = gp.list_of_parameters()
   print(f"Total parameters: {len(all_params)}")  # Output: 152

---

.. _dict_of_parameters:

dict_of_parameters(alias=False)
-------------------------------

.. code-block:: python

   geo_parameters.dict_of_parameters(alias=False)

Returns a dictionary mapping standard names to parameter classes.

**Parameters:**
    ``alias`` (bool, optional): If True, include aliases in the dictionary. Default: False

**Returns:**
    ``dict`` - Dictionary with standard names as keys and parameter classes as values

**Example:**

.. code-block:: python

   import geo_parameters as gp
   
   # Get parameters with standard names
   params = gp.dict_of_parameters()
   
   # Get with aliases
   params_with_aliases = gp.dict_of_parameters(alias=True)

---

.. _get:

get(key)
--------

.. code-block:: python

   geo_parameters.get(key)

Find a parameter by its standard name or alias.

**Parameters:**
    ``key`` (str): The standard name or alias to search for

**Returns:**
    ``type[MetaParameter] | None`` - The parameter class if found, None otherwise

**Example:**

.. code-block:: python

   import geo_parameters as gp
   
   hs = gp.get("sea_surface_wave_significant_height")
   
   # Also works with aliases
   hs_alias = gp.get("significant_height_of_wind_and_swell_waves")

---

.. _create_parameter_dict:

create_parameter_dict(parameter_strings)
-----------------------------------------

.. code-block:: python

   geo_parameters.create_parameter_dict(parameter_strings)

Create a parameter dictionary from a list of standard names.

**Parameters:**
    ``parameter_strings`` (list[str]): List of standard names

**Returns:**
    ``dict`` - Dictionary mapping standard names to parameter classes

**Example:**

.. code-block:: python

   import geo_parameters as gp
   
   params = gp.create_parameter_dict([
       'sea_surface_wave_significant_height',
       'eastward_wind_component',
   ])

---
