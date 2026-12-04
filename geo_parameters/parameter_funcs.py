from __future__ import annotations

import inspect

from . import atm, grid, ocean, wave, wind
from .atm import AtmosphereParameter
from .grid import GridParameter
from .metaparameter import MetaParameter
from .ocean import OceanParameter
from .wave import WaveParameter
from .wind import WindParameter


BaseParameters = [
    MetaParameter,
    AtmosphereParameter,
    GridParameter,
    OceanParameter,
    WaveParameter,
    WindParameter,
]


def list_of_parameters() -> list:
    """Get a list of all available geo-parameters"""
    parameter_list = []
    modules_to_inspect = [atm, grid, ocean, wave, wind]
    for module in modules_to_inspect:
        for __, obj in inspect.getmembers(module):
            if inspect.isclass(obj):
                if issubclass(obj, MetaParameter) and not obj in BaseParameters:
                    parameter_list.append(obj)
    return parameter_list


def dict_of_parameters(alias: bool = False, short: bool = False) -> dict:
    """Get a dict of all available geo-parameters.

    Args:
        alias: If True, use alias instead of primary standard name as key.
        short: If True, use short names as keys instead of standard names.
        
    Returns:
        Dictionary mapping parameter names to parameter classes.
    """
    if short:
        return {c.name: c for c in list_of_parameters()}
    else:
        return {c.standard_name(alias=alias): c for c in list_of_parameters()}


def get(key: str):
    """Find a geo-parameter based on a string of the standard_name (or an alias)."""
    return dict_of_parameters().get(key) or dict_of_parameters(alias=True).get(key)


def shortget(key: str):
    """Find a geo-parameter based on its short name.
    
    Args:
        key: The short name of a parameter (e.g., 'hs', 'tp', 'ff').
        
    Returns:
        The parameter class if found, None otherwise.
    """
    return dict_of_parameters(short=True).get(key)


def create_parameter_dict(parameter_strings: list[str]):
    """Create a dict of geo-parameters based on a list of strings of standard_names"""
    metaparameter_dict = {}
    for param in parameter_strings:
        val = get(param)
        if val is not None:
            metaparameter_dict[param] = val
    return metaparameter_dict
