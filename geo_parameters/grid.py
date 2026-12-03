from geo_parameters.metaparameter import MetaParameter
from typing import Optional, Union
from .relationships import _get_family_dict, _verify_param_type


class GridParameter(MetaParameter):
    @classmethod
    def my_family(
        cls, param_type: Optional[str] = None
    ) -> Union[dict[str, type["GridParameter"]], type["GridParameter"], None]:
        """Returns the dictonary containing the parameters where cls is in.
        Use .my_family('direction') to get the parameter isntead of a dict"""

        _verify_param_type(param_type)
        family_dict = _get_family_dict(cls)

        if param_type is None:  # Return entire family_dict
            return_dict = {}
            for key, value in family_dict.items():
                # E.g. eval("Lon"), which can't be done outside of this module
                return_dict[key] = eval(value)
            return return_dict
        else:  # Return class for requested parameter type
            param_name = family_dict.get(param_type)
            if param_name is None:
                return None
            return eval(param_name)


class Lon(GridParameter):
    name = "lon"
    _long_name = "longitude"
    _standard_name = "longitude"
    _unit = "degrees_east"
    _projection_type = 'lonlat'


class Lat(GridParameter):
    name = "lat"
    _long_name = "latitude"
    _standard_name = "latitude"
    _unit = "degrees_north"
    _projection_type = 'lonlat'


class X(GridParameter):
    name = "x"
    _long_name = "easting"
    _standard_name = "projection_x_coordinate"
    _unit = 'm'
    _projection_type = 'xy'

class Y(GridParameter):
    name = "y"
    _long_name = "northing"
    _standard_name = "projection_y_coordinate"
    _unit = 'm'
    _projection_type = 'xy'

class RLon(GridParameter):
    name = "x"
    _long_name = "rotated longitude"
    _standard_name = "grid_longitude"
    _unit = 'degrees'
    _projection_type = 'xy'

class RLat(GridParameter):
    name = "y"
    _long_name = "rotated latitude"
    _standard_name = "grid_latitude"
    _unit = 'degrees'
    _projection_type = 'xy'

class Inds(GridParameter):
    name = "inds"
    _long_name = "index of points"
    _standard_name = "index_of_geophysical_points"
    _unit = "1"
    _cf = False
