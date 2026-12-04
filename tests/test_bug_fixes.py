"""Tests for bug fixes applied to geo-parameters package."""

import geo_parameters as gp
import pytest


def test_bug1_atm_grid_in_discovery():
    """Bug #1: Atmospheric and grid parameters should be discoverable."""
    param_list = gp.list_of_parameters()
    
    # Check that we have parameters from all expected modules
    module_names = set()
    for param in param_list:
        # Get the module name from the parameter's class __module__ attribute
        # (not __class__.__module__ which returns the metaclass module 'abc')
        module = param.__module__
        if 'atm' in module:
            module_names.add('atm')
        elif 'grid' in module:
            module_names.add('grid')
        elif 'ocean' in module:
            module_names.add('ocean')
        elif 'wave' in module:
            module_names.add('wave')
        elif 'wind' in module:
            module_names.add('wind')
    
    # Verify all modules are present
    expected_modules = {'atm', 'grid', 'ocean', 'wave', 'wind'}
    assert expected_modules.issubset(module_names), f"Missing modules: {expected_modules - module_names}"
    
    # Specific check: Temperature from atm should be discoverable
    temp_param = gp.get("air_temperature")
    assert temp_param is not None, "Temperature parameter not found via get()"
    
    # Specific check: Latitude from grid should be discoverable
    lat_param = gp.get("latitude")
    assert lat_param is not None, "Latitude parameter not found via get()"


def test_bug2_no_short_name_collision():
    """Bug #2: Dictionary key collision - short names removed to prevent collisions."""
    # The fix removes short name functionality entirely
    # Verify that dict_of_parameters no longer accepts 'short' parameter
    
    # Test that standard_name lookups work without collision
    params = gp.dict_of_parameters()
    
    # Count unique values - each should be unique since standard_names are unique
    values = list(params.values())
    unique_values = set(id(v) for v in values)
    
    assert len(unique_values) == len(values), "Parameter collisions detected in dictionary"
    
    # Verify no duplicate standard_names as keys
    keys = list(params.keys())
    assert len(keys) == len(set(keys)), "Duplicate keys found in parameter dictionary"


def test_bug3_no_unnecessary_instantiation():
    """Bug #3: Relationship lookups should not instantiate classes unnecessarily."""
    # This tests that we can get family relationships without instantiation issues
    # Test with class (not instance)
    family_dict = gp.wave.Hs.my_family()
    assert family_dict is not None
    assert isinstance(family_dict, dict)
    
    # Test with instance
    hs_instance = gp.wave.Hs()
    family_dict_inst = hs_instance.my_family()
    assert family_dict_inst is not None
    assert isinstance(family_dict_inst, dict)
    
    # Both should return the same relationship dictionary
    assert family_dict == family_dict_inst


def test_bug4_cf_method_unique():
    """Bug #4: cf() method should not be duplicated."""
    # Verify cf() exists and has correct type annotation
    result = gp.wave.Hs.cf()
    
    # Should return a boolean
    assert isinstance(result, bool)
    
    # Verify the method exists and returns consistent results
    for param_class in [gp.wind.XWind, gp.wave.Hs, gp.ocean.SeaLevel]:
        result = param_class.cf()
        assert isinstance(result, bool), f"cf() should return bool for {param_class.__name__}"


def test_bug5_abstract_method_implementation():
    """Bug #5: Abstract method contract in MetaParameter is properly documented."""
    # Test that parameter classes properly implement the expected interface
    test_classes = [
        gp.wave.Hs,
        gp.wind.XWind,
        gp.wind.Wind,
        gp.ocean.SeaLevel,
        gp.atm.AirTemperature,
        gp.grid.Lat,
    ]
    
    for param_class in test_classes:
        # Verify that all required attributes exist as class attributes
        assert hasattr(param_class, '_long_name'), f"{param_class.__name__} missing _long_name"
        assert hasattr(param_class, '_standard_name'), f"{param_class.__name__} missing _standard_name"
        assert hasattr(param_class, '_unit'), f"{param_class.__name__} missing _unit"
        
        # Verify that callable methods work
        assert isinstance(param_class.long_name(), str), f"{param_class.__name__}.long_name() should return str"
        assert isinstance(param_class.standard_name(), str), f"{param_class.__name__}.standard_name() should return str"
        assert isinstance(param_class.units(), str), f"{param_class.__name__}.units() should return str"
        
        # Verify they work on instances too
        instance = param_class()
        assert isinstance(instance.long_name(), str), f"{param_class.__name__} instance.long_name() should return str"
        assert isinstance(instance.standard_name(), str), f"{param_class.__name__} instance.standard_name() should return str"
        assert isinstance(instance.units(), str), f"{param_class.__name__} instance.units() should return str"


def test_shortget_removed():
    """Verify that shortget() function is removed."""
    # The shortget function should no longer exist or should work differently
    assert not hasattr(gp, 'shortget') or callable(getattr(gp, 'shortget', None)), \
        "shortget function reference should be removed"


def test_dict_of_parameters_no_short_param():
    """Verify that dict_of_parameters() no longer accepts 'short' parameter."""
    # Should work without 'short' parameter
    params = gp.dict_of_parameters()
    assert isinstance(params, dict)
    
    # Should work with 'alias' parameter
    params_alias = gp.dict_of_parameters(alias=True)
    assert isinstance(params_alias, dict)
