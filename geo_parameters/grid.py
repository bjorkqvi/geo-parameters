from __future__ import annotations

from typing import Optional, Union

from geo_parameters.metaparameter import MetaParameter
from geo_parameters.relationships import _get_family_dict, _verify_param_type


class GridParameter(MetaParameter):
    @classmethod
    def my_family(
        cls, param_type: Optional[str] = None
    ) -> Union[dict[str, type["GridParameter"]], type["GridParameter"], None]:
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
                # E.g. eval("Lon"), which can't be done outside of this module
                return_dict[key] = eval(value)
            return return_dict
        else:  # Return class for requested parameter type
            param_name = family_dict.get(param_type)
            if param_name is None:
                return None
            return eval(param_name)


class Lon(GridParameter):
    """Longitude parameter.
    
    Represents geographic longitude coordinate.
    """
    name = "lon"
    _long_name = "longitude"
    _standard_name = "longitude"
    _unit = "degrees_east"
    _projection_type = 'lonlat'


class Lat(GridParameter):
    """Latitude parameter.
    
    Represents geographic latitude coordinate.
    """
    name = "lat"
    _long_name = "latitude"
    _standard_name = "latitude"
    _unit = "degrees_north"
    _projection_type = 'lonlat'


class X(GridParameter):
    """X coordinate parameter.
    
    Represents the x-coordinate in grid/projected coordinates.
    """
    name = "x"
    _long_name = "easting"
    _standard_name = "projection_x_coordinate"
    _unit = 'm'
    _projection_type = 'xy'

class Y(GridParameter):
    """Y coordinate parameter.
    
    Represents the y-coordinate in grid/projected coordinates.
    """
    name = "y"
    _long_name = "northing"
    _standard_name = "projection_y_coordinate"
    _unit = 'm'
    _projection_type = 'xy'

class RLon(GridParameter):
    """Rotated longitude parameter.
    
    Represents longitude in rotated coordinate system.
    """
    name = "x"
    _long_name = "rotated longitude"
    _standard_name = "grid_longitude"
    _unit = 'degrees'
    _projection_type = 'xy'

class RLat(GridParameter):
    """Rotated latitude parameter.
    
    Represents latitude in rotated coordinate system.
    """
    name = "y"
    _long_name = "rotated latitude"
    _standard_name = "grid_latitude"
    _unit = 'degrees'
    _projection_type = 'xy'

class Inds(GridParameter):
    """Index of points parameter.
    
    Represents an index identifying specific geophysical points.
    """
    name = "inds"
    _long_name = "index of points"
    _standard_name = "index_of_geophysical_points"
    _unit = "1"
    _cf = False
