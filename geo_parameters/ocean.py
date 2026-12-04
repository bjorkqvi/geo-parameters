from __future__ import annotations

from typing import Optional, Union

from geo_parameters.metaparameter import MetaParameter
from geo_parameters.relationships import _get_family_dict, _verify_param_type

class OceanParameter(MetaParameter):
    @classmethod
    def my_family(
        cls, param_type: Optional[str] = None
    ) -> Union[dict[str, type["OceanParameter"]], type["OceanParameter"], None]:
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
                # E.g. eval("WaterDepth"), which can't be done outside of this module
                return_dict[key] = eval(value)
            return return_dict
        else:  # Return class for requested parameter type
            param_name = family_dict.get(param_type)
            if param_name is None:
                return None
            return eval(param_name)


class WaterDepth(OceanParameter):
    """Water depth parameter.
    
    Represents the depth of water below the sea surface.
    """
    name = "depth"
    _long_name = "water_depth"
    _standard_name = "sea_floor_depth_below_sea_surface"
    _unit = 'm'


class SeaLevel(OceanParameter):
    """Sea level parameter.
    
    Represents the elevation of the sea surface.
    """
    name = "eta"
    _long_name = "sea surface height"
    _standard_name = [
        "sea_surface_elevation",
        "sea_surface_elevation_anomaly",
        "sea_surface_height_above_geoid",
    ]
    _unit = 'm'


class XCurrent(OceanParameter):
    """Ocean current x-component parameter.
    
    Represents the x-component of ocean current in grid coordinates.
    """
    name = "x_current"
    _long_name = "current x-component"
    _standard_name = [
        "sea_water_x_velocity",
        "x_sea_water_velocity",
    ]
    _unit = 'm/s'
    _projection_type = 'xy'

class YCurrent(OceanParameter):
    """Ocean current y-component parameter.
    
    Represents the y-component of ocean current in grid coordinates.
    """
    name = "y_current"
    _long_name = "current y-component"
    _standard_name = [
        "sea_water_y_velocity",
        "y_sea_water_velocity",
    ]
    _unit = 'm/s'
    _projection_type = 'xy'


class EastCurrent(OceanParameter):
    """Ocean current east-component parameter.
    
    Represents the eastward component of ocean current in geographic coordinates.
    """
    name = "u_current"
    _long_name = "current east-component"
    _standard_name = "eastward_sea_water_velocity"
    _unit = 'm/s'
    _projection_type = 'lonlat'


class NorthCurrent(OceanParameter):
    """Ocean current north-component parameter.
    
    Represents the northward component of ocean current in geographic coordinates.
    """
    name = "v_current"
    _long_name = "current north-component"
    _standard_name = "northward_sea_water_velocity"
    _unit = 'm/s'
    _projection_type = 'lonlat'


class Current(OceanParameter):
    """Ocean current speed parameter.
    
    Represents the magnitude of ocean current velocity.
    """
    name = "current"
    _long_name = "current speed"
    _standard_name = "sea_water_speed"
    _unit = 'm/s'


class CurrentDir(OceanParameter):
    """Ocean current to-direction parameter.
    
    Represents the direction toward which ocean current flows.
    """
    name = "current_dir_to"
    _long_name = "current to-direction"
    _standard_name = [
        "sea_water_velocity_to_direction",
        "sea_water_to_direction",
        "direction_of_sea_water_velocity",
    ]
    _unit = 'deg'
    _projection_type = 'lonlat'

class CurrentDirFrom(OceanParameter):
    """Ocean current from-direction parameter.
    
    Represents the direction from which ocean current flows.
    """
    name = "current_dir_from"
    _long_name = "current from-direction"
    _standard_name = [
        "sea_water_velocity_from_direction",
        "sea_water_from_direction",
    ]
    _unit = 'deg'
    _projection_type = 'lonlat'


class IceFraction(OceanParameter):
    """Sea ice fraction parameter.
    
    Represents the areal fraction covered by sea ice.
    """
    name = "ice_fraction"
    _long_name = "sea ice fraction"
    _standard_name = "sea_ice_area_fraction"
    _unit = '%'


class IceThickness(OceanParameter):
    """Sea ice thickness parameter.
    
    Represents the thickness of sea ice.
    """
    name = "ice_thickness"
    _long_name = "sea ice thickness"
    _standard_name = "sea_ice_thickness"
    _unit = 'm'


class SeaSurfaceTemperature(OceanParameter):
    """Sea surface temperature parameter.
    
    Represents the temperature of the sea surface.
    """
    name = 'sst'
    _long_name = 'sea surface temperature'
    _standard_name = "sea_surface_temperature"
    _unit = 'K'

class SeaSurfaceSalinity(OceanParameter):
    """Sea surface salinity parameter.
    
    Represents the salinity of the sea surface.
    """
    name = 'sss'
    _long_name = 'sea surface salinity'
    _standard_name = "sea_surface_salinity"
    _unit = 'g/kg'

class SeaSurfaceDensity(OceanParameter):
    """Sea surface density parameter.
    
    Represents the density of the sea surface.
    """
    name = 'ssd'
    _long_name = 'sea surface density'
    _standard_name = "sea_surface_density"
    _unit = 'kg/m**3'

