from __future__ import annotations

from typing import Optional, Union

from geo_parameters.metaparameter import MetaParameter
from geo_parameters.relationships import _get_family_dict, _verify_param_type


class WindParameter(MetaParameter):
    @classmethod
    def my_family(
        cls, param_type: Optional[str] = None
    ) -> Union[dict[str, type["WindParameter"]], type["WindParameter"], None]:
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
                # E.g. eval("XWind"), which can't be done outside of this module
                return_dict[key] = eval(value)
            return return_dict
        else:  # Return class for requested parameter type
            return eval(family_dict.get(param_type, "None"))




    
class XWind(WindParameter):
    """Wind x-component parameter.
    
    Represents the x-component of wind velocity in grid coordinates.
    """
    name = "x_wind"
    _long_name = "wind x-component"
    _standard_name = [
        "x_wind",
        "grid_eastward_wind",
    ]
    _unit = 'm/s'
    _projection_type = 'xy'


class YWind(WindParameter):
    """Wind y-component parameter.
    
    Represents the y-component of wind velocity in grid coordinates.
    """
    name = "y_wind"
    _long_name = "wind y-component"
    _standard_name = [
        "y_wind",
        "grid_northward_wind",
    ]
    _unit = 'm/s'
    _projection_type = 'xy'


class EastWind(WindParameter):
    """Wind east-component parameter.
    
    Represents the eastward component of wind velocity in geographic coordinates.
    """
    name = "u_wind"
    _long_name = "wind east-component"
    _standard_name = "eastward_wind"
    _unit = 'm/s'
    _projection_type = 'lonlat'


class NorthWind(WindParameter):
    """Wind north-component parameter.
    
    Represents the northward component of wind velocity in geographic coordinates.
    """
    name = "v_wind"
    _long_name = "wind north-component"
    _standard_name = "northward_wind"
    _unit = 'm/s'
    _projection_type = 'lonlat'

class Wind(WindParameter):
    """Wind speed parameter.
    
    Represents the magnitude of wind velocity.
    """
    name = "ff"
    _long_name = "windspeed"
    _standard_name = "wind_speed"
    _unit = 'm/s'


class WindDir(WindParameter):
    """Wind from-direction parameter.
    
    Represents the direction from which wind blows (meteorological convention).
    """
    name = "dd_from"
    _long_name = "wind from-direction"
    _standard_name = "wind_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class WindDirTo(WindParameter):
    """Wind to-direction parameter.
    
    Represents the direction toward which wind blows (oceanographic convention).
    """
    name = "dd_to"
    _long_name = "wind to-direction"
    _standard_name = "wind_to_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'


class XGust(WindParameter):
    """Wind gust x-component parameter.
    
    Represents the x-component of wind gust in grid coordinates.
    """
    name = "x_gust"
    _long_name = "wind gust x-component"
    _standard_name = "x_wind_gust"
    _unit = 'm/s'
    _projection_type = 'xy'


class YGust(WindParameter):
    """Wind gust y-component parameter.
    
    Represents the y-component of wind gust in grid coordinates.
    """
    name = "y_gust"
    _long_name = "wind gust y-component"
    _standard_name = "y_wind_gust"
    _unit = 'm/s'
    _projection_type = 'xy'


class EastGust(WindParameter):
    """Wind gust east-component parameter.
    
    Represents the eastward component of wind gust in geographic coordinates.
    """
    name = "u_gust"
    _long_name = "wind gust east-component"
    _standard_name = "eastward_wind_gust"
    _unit = 'm/s'
    _projection_type = 'lonlat'
    _cf = False


class NorthGust(WindParameter):
    """Wind gust north-component parameter.
    
    Represents the northward component of wind gust in geographic coordinates.
    """
    name = "v_gust"
    _long_name = "wind gust north-component"
    _standard_name = "northward_wind_gust"
    _unit = 'm/s'
    _projection_type = 'lonlat'
    _cf = False


class Gust(WindParameter):
    """Wind gust speed parameter.
    
    Represents the magnitude of wind gust.
    """
    name = "gust"
    _long_name = "wind gust"
    _standard_name = "wind_speed_of_gust"
    _unit = 'm/s'


class GustDir(WindParameter):
    """Wind gust from-direction parameter.
    
    Represents the direction from which wind gust blows.
    """
    name = "gust_dir"
    _long_name = "wind gust from-direction"
    _standard_name = "wind_gust_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class GustDirTo(WindParameter):
    """Wind gust to-direction parameter.
    
    Represents the direction toward which wind gust blows.
    """
    name = "gust_dir"
    _long_name = "wind gust to-direction"
    _standard_name = "wind_gust_to_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'
    _cf = False


class XFrictionVelocity(WindParameter):
    """Friction velocity x-component parameter.
    
    Represents the x-component of friction velocity in grid coordinates.
    """
    name = "x_fv"
    _long_name = "friction velocity x-component"
    _standard_name = "x_friction_velocity_in_air"
    _unit = 'm/s'
    _cf = False
    _projection_type = 'xy'

class YFrictionVelocity(WindParameter):
    """Friction velocity y-component parameter.
    
    Represents the y-component of friction velocity in grid coordinates.
    """
    name = "y_fv"
    _long_name = "friction velocity y-component"
    _standard_name = "y_friction_velocity_in_air"
    _unit = 'm/s'
    _cf = False
    _projection_type = 'xy'

class EastFrictionVelocity(WindParameter):
    """Friction velocity east-component parameter.
    
    Represents the eastward component of friction velocity in geographic coordinates.
    """
    name = "u_fv"
    _long_name = "friction velocity east-component"
    _standard_name = "eastward_friction_velocity_in_air"
    _unit = 'm/s'
    _projection_type = 'lonlat'


class NorthFrictionVelocity(WindParameter):
    """Friction velocity north-component parameter.
    
    Represents the northward component of friction velocity in geographic coordinates.
    """
    name = "v_fv"
    _long_name = "friction velocity north-component"
    _standard_name = "northward_friction_velocity_in_air"
    _unit = 'm/s'
    _projection_type = 'lonlat'

class FrictionVelocity(WindParameter):
    """Friction velocity parameter.
    
    Represents the magnitude of friction velocity.
    """
    name = "fv"
    _long_name = "friction velocity"
    _standard_name = "magnitude_of_surface_friction_velocity_in_air"
    _unit = 'm/s'


class FrictionVelocityDir(WindParameter):
    """Friction velocity from-direction parameter.
    
    Represents the direction from which friction velocity acts.
    """
    name = "fv_dir"
    _long_name = "friction velocity from-direction"
    _standard_name = "friction_velocity_in_air_from_direction"
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class FrictionVelocityDirTo(WindParameter):
    """Friction velocity to-direction parameter.
    
    Represents the direction toward which friction velocity acts.
    """
    name = "fv_dir"
    _long_name = "friction velocity to-direction"
    _standard_name = "friction_velocity_in_air_to_direction"
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'
