from geo_parameters.metaparameter import MetaParameter
from typing import Optional, Union
from .relationships import _get_family_dict, _verify_param_type
from typing import Callable


class WindParameter(MetaParameter):
    @classmethod
    def my_family(
        cls, param_type: Optional[str] = None
    ) -> Union[dict[str, type["WindParameter"]], type["WindParameter"], None]:
        """Returns the dictonary containing the parameters where cls is in.
        Use .my_family('direction') to get the parameter isntead of a dict"""

        _verify_param_type(param_type)
        family_dict = _get_family_dict(cls)

        if param_type is None:  # Return entire family_dict
            return_dict = {}
            for key, value in family_dict.items():
                # E.g. eval("XWind"), which can't be done outside of this module
                return_dict[key] = eval(value)
            return return_dict
        else:  # Retrun class for requested parameter type
            return eval(family_dict.get(param_type, "None"))




    
class XWind(WindParameter):
    name = "x_wind"
    _long_name = "wind x-component"
    _standard_name = [
        "x_wind",
        "grid_eastward_wind",
    ]
    _unit = 'm/s'
    _projection_type = 'xy'


class YWind(WindParameter):
    name = "y_wind"
    _long_name = "wind y-component"
    _standard_name = [
        "y_wind",
        "grid_northward_wind",
    ]
    _unit = 'm/s'
    _projection_type = 'xy'


class EastWind(WindParameter):
    name = "u_wind"
    _long_name = "wind east-component"
    _standard_name = "eastward_wind"
    _unit = 'm/s'
    _projection_type = 'lonlat'


class NorthWind(WindParameter):
    name = "v_wind"
    _long_name = "wind north-component"
    _standard_name = "northward_wind"
    _unit = 'm/s'
    _projection_type = 'lonlat'

class Wind(WindParameter):
    name = "ff"
    _long_name = "windspeed"
    _standard_name = "wind_speed"
    _unit = 'm/s'


class WindDir(WindParameter):
    name = "dd"
    _long_name = "wind from-direction"
    _standard_name = "wind_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class WindDirTo(WindParameter):
    name = "dd"
    _long_name = "wind to-direction"
    _standard_name = "wind_to_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'


class XGust(WindParameter):
    name = "x_gust"
    _long_name = "wind gust x-component"
    _standard_name = "x_wind_gust"
    _unit = 'm/s'
    _projection_type = 'xy'


class YGust(WindParameter):
    name = "y_gust"
    _long_name = "wind gust y-component"
    _standard_name = "y_wind_gust"
    _unit = 'm/s'
    _projection_type = 'xy'


class EastGust(WindParameter):
    name = "u_gust"
    _long_name = "wind gust east-component"
    _standard_name = "eastward_wind_gust"
    _unit = 'm/s'
    _projection_type = 'lonlat'
    _cf = False


class NorthGust(WindParameter):
    name = "v_gust"
    _long_name = "wind gust north-component"
    _standard_name = "northward_wind_gust"
    _unit = 'm/s'
    _projection_type = 'lonlat'
    _cf = False


class Gust(WindParameter):
    name = "gust"
    _long_name = "wind gust"
    _standard_name = "wind_speed_of_gust"
    _unit = 'm/s'


class GustDir(WindParameter):
    name = "gust_dir"
    _long_name = "wind gust from-direction"
    _standard_name = "wind_gust_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class GustDirTo(WindParameter):
    name = "gust_dir"
    _long_name = "wind gust to-direction"
    _standard_name = "wind_gust_to_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'
    _cf = False


class XFrictionVelocity(WindParameter):
    name = "x_fv"
    _long_name = "friction velocity x-component"
    _standard_name = "x_friction_velocity_in_air"
    _unit = 'm/s'
    _cf = False
    _projection_type = 'xy'

class YFrictionVelocity(WindParameter):
    name = "y_fv"
    _long_name = "friction velocity y-component"
    _standard_name = "y_friction_velocity_in_air"
    _unit = 'm/s'
    _cf = False
    _projection_type = 'xy'

class EastFrictionVelocity(WindParameter):
    name = "u_fv"
    _long_name = "friction velocity east-component"
    _standard_name = "eastward_friction_velocity_in_air"
    _unit = 'm/s'
    _projection_type = 'lonlat'


class NorthFrictionVelocity(WindParameter):
    name = "v_fv"
    _long_name = "friction velocity north-component"
    _standard_name = "northward_friction_velocity_in_air"
    _unit = 'm/s'
    _projection_type = 'lonlat'

class FrictionVelocity(WindParameter):
    name = "fv"
    _long_name = "friction velocity"
    _standard_name = "magnitude_of_surface_friction_velocity_in_air"
    _unit = 'm/s'


class FrictionVelocityDir(WindParameter):
    name = "fv_dir"
    _long_name = "friction velocity from-direction"
    _standard_name = "friction_velocity_in_air_from_direction"
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class FrictionVelocityDirTo(WindParameter):
    name = "fv_dir"
    _long_name = "friction velocity to-direction"
    _standard_name = "friction_velocity_in_air_to_direction"
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'
