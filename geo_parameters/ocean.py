from geo_parameters.metaparameter import MetaParameter
from typing import Optional, Union
from .relationships import _get_family_dict, _verify_param_type

class OceanParameter(MetaParameter):
    @classmethod
    def my_family(
        cls, param_type: Optional[str] = None
    ) -> Union[dict[str, type["OceanParameter"]], type["OceanParameter"], None]:
        """Returns the dictonary containing the parameters where cls is in.
        Use .my_family('direction') to get the parameter isntead of a dict"""

        _verify_param_type(param_type)
        family_dict = _get_family_dict(cls)

        if param_type is None:  # Return entire family_dict
            return_dict = {}
            for key, value in family_dict.items():
                # E.g. eval("WaterDepth"), which can't be done outside of this module
                return_dict[key] = eval(value)
            return return_dict
        else:  # Return class for requested parameter type
            param_name = family_dict.get(param_type)
            if param_name is None:
                return None
            return eval(param_name)


class WaterDepth(OceanParameter):
    name = "depth"
    _long_name = "water_depth"
    _standard_name = "sea_floor_depth_below_sea_surface"
    _unit = 'm'


class SeaLevel(OceanParameter):
    name = "eta"
    _long_name = "sea surface height"
    _standard_name = [
        "sea_surface_elevation",
        "sea_surface_elevation_anomaly",
        "sea_surface_height_above_geoid",
    ]
    _unit = 'm'


class XCurrent(OceanParameter):
    name = "x_current"
    _long_name = "current x-component"
    _standard_name = [
        "sea_water_x_velocity",
        "x_sea_water_velocity",
    ]
    _unit = 'm/s'
    _projection_type = 'xy'

class YCurrent(OceanParameter):
    name = "y_current"
    _long_name = "current y-component"
    _standard_name = [
        "sea_water_y_velocity",
        "y_sea_water_velocity",
    ]
    _unit = 'm/s'
    _projection_type = 'xy'


class EastCurrent(OceanParameter):
    name = "u_current"
    _long_name = "current east-component"
    _standard_name = "eastward_sea_water_velocity"
    _unit = 'm/s'
    _projection_type = 'lonlat'


class NorthCurrent(OceanParameter):
    name = "v_current"
    _long_name = "current north-component"
    _standard_name = "northward_sea_water_velocity"
    _unit = 'm/s'
    _projection_type = 'lonlat'


class Current(OceanParameter):
    name = "current"
    _long_name = "current speed"
    _standard_name = "sea_water_speed"
    _unit = 'm/s'


class CurrentDir(OceanParameter):
    name = "current_dir"
    _long_name = "current to-direction"
    _standard_name = [
        "sea_water_velocity_to_direction",
        "sea_water_to_direction",
        "direction_of_sea_water_velocity",
    ]
    _unit = 'deg'
    _projection_type = 'lonlat'

class CurrentDirFrom(OceanParameter):
    name = "current_dir"
    _long_name = "current from-direction"
    _standard_name = [
        "sea_water_velocity_from_direction",
        "sea_water_from_direction",
    ]
    _unit = 'deg'
    _projection_type = 'lonlat'


class IceFraction(OceanParameter):
    name = "ice_fraction"
    _long_name = "sea ice fraction"
    _standard_name = "sea_ice_area_fraction"
    _unit = '%'


class IceThickness(OceanParameter):
    name = "ice_thickness"
    _long_name = "sea ice thickness"
    _standard_name = "sea_ice_thickness"
    _unit = 'm'


class SeaSurfaceTemperature(OceanParameter):
    name = 'sst'
    _long_name = 'sea surface temperature'
    _standard_name = "sea_surface_temperature"
    _unit = 'K'

class SeaSurfaceSalinity(OceanParameter):
    name = 'sss'
    _long_name = 'sea surface salinity'
    _standard_name = "sea_surface_salinity"
    _unit = 'g/kg'

class SeaSurfaceDensity(OceanParameter):
    name = 'ssd'
    _long_name = 'sea surface density'
    _standard_name = "sea_surface_density"
    _unit = 'kg/m**3'

