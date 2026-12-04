from __future__ import annotations

from typing import Optional, Union

from geo_parameters.metaparameter import MetaParameter
from geo_parameters.relationships import _get_family_dict, _verify_param_type


class AtmosphereParameter(MetaParameter):
    @classmethod
    def my_family(
        cls, param_type: Optional[str] = None
    ) -> Union[dict[str, type["AtmosphereParameter"]], type["AtmosphereParameter"], None]:
        """Returns the dictionary containing the parameters where cls is in.
        
        Use .my_family('direction') to get the parameter instead of a dict.
        
        Args:
            param_type: The type of parameter to retrieve (e.g., 'x', 'y', 'magnitude').
                       If None, returns the entire family dictionary.
            
        Returns:
            If param_type is None: Dictionary mapping parameter roles to parameter classes.
            If param_type is specified: The parameter class for that role, or None if not found.
        """

        _verify_param_type(param_type)
        family_dict = _get_family_dict(cls)

        if param_type is None:  # Return entire family_dict
            return_dict = {}
            for key, value in family_dict.items():
                # E.g. eval("AirTemperature"), which can't be done outside of this module
                return_dict[key] = eval(value)
            return return_dict
        else:  # Return class for requested parameter type
            param_name = family_dict.get(param_type)
            if param_name is None:
                return None
            return eval(param_name)


class AirTemperature(AtmosphereParameter):
    """Air temperature parameter.
    
    Represents the temperature of the air.
    """
    name = "t"
    _long_name = "air temperature"
    _standard_name = "air_temperature"
    _unit = 'K'

class RelativeHumidity(AtmosphereParameter):
    """Relative humidity parameter.
    
    Represents the relative humidity of the air.
    """
    name = "r"
    _long_name = "relative humidity"
    _standard_name = "relative_humidity"
    _unit = '%'

class SpecificHumidity(AtmosphereParameter):
    """Specific humidity parameter.
    
    Represents the specific humidity (mass of water vapor per unit mass of moist air).
    """
    name = "q"
    _long_name = "specific humidity"
    _standard_name = "specific_humidity"
    _unit = '-'

class MeanSeaLevelPressure(AtmosphereParameter):
    """Mean sea level pressure parameter.
    
    Represents the atmospheric pressure at mean sea level.
    """
    name = 'mslp'
    _long_name = 'mean sea level pressure'
    _standard_name = ['air_pressure_at_mean_sea_level', 'air_pressure_at_sea_level']
    _unit = 'N/m**2'
