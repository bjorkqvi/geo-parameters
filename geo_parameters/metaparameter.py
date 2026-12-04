from abc import ABC, abstractmethod
from typing import Union, Iterable, Optional

class ClassAccessor:
    """Descriptor that returns the class when accessed.
    
    When accessed on a class (e.g., Test.cls), returns the class itself.
    When accessed on an instance (e.g., Test().cls), returns the instance's class.
    """
    def __get__(self, instance, owner):
        # owner is always the class (e.g. Test)
        if instance is None:
            # Accessed on the class: Test.cls
            return owner
        else:
            # Accessed on an instance: Test().cls
            # Return the instance's actual class (handles subclasses too)
            return instance.__class__


class MetaParameter(ABC):
    _cf = True
    _projection_type = None
    cls = ClassAccessor()


    def __init__(self, name: str = ""):
        """Initialize a MetaParameter instance.
        
        Args:
            name: Optional name for this parameter instance. If not provided,
                  defaults to the class-level name attribute.
        """
        self.name = name or self.name

    # Abstract attributes that must be defined in subclasses:
    # _long_name: str - The long descriptive name of the parameter
    # _standard_name: Union[str, list[str]] - Standard name(s) for this parameter
    # _unit: str - The unit of measurement for this parameter
    
    # Example subclass implementation:
    #   class XWind(WindParameter):
    #       _long_name = "wind x-component"
    #       _standard_name = ["x_wind", "grid_eastward_wind"]
    #       _unit = "m/s"

    @classmethod
    def cf(cls) -> bool:
        """Check if this parameter uses CF (Climate and Forecast) conventions.
        
        Returns:
            True if parameter follows CF conventions, False otherwise.
        """
        return cls._cf

    @classmethod
    def long_name(cls) -> str:
        """Get the long descriptive name of this parameter.
        
        Returns:
            A descriptive string name for the parameter.
        """
        return cls._long_name

    @classmethod
    def standard_name(cls, strict: bool = False, alias: bool = False) -> str:
        """Get the standard name of this parameter.
        
        Args:
            strict: If True, return empty string when not in CF conventions.
            alias: If True, return the last alias instead of the first.
            
        Returns:
            The standard name as a string.
        """
        names = cls._standard_name
        if not isinstance(names, list):
            names = [names]
        if cls.cf() or not strict:
            if alias:
                return str(names[-1])
            return str(names[0])

        return ""

    @classmethod
    def standard_aliases(cls, strict: bool = False) -> list[str]:
        """Get all standard name aliases for this parameter.
        
        Args:
            strict: If True, return empty list when not in CF conventions.
            
        Returns:
            List of standard name aliases.
        """
        if cls.cf() or not strict:
            if isinstance(cls._standard_name, list):
                return cls._standard_name
            else:
                return [cls._standard_name]

        return [""]

    @classmethod
    def units(cls) -> str:
        """Get the unit of measurement for this parameter.
        
        Returns:
            Unit string (e.g., 'm/s', 'm', 'rad').
        """
        return cls._unit

    @classmethod
    def projection_type(cls) -> Optional[str]:
        """Get the projection type for this parameter if applicable.
        
        Returns:
            Projection type string or None.
        """
        return cls._projection_type

    @classmethod
    def meta_dict(cls, alias: bool = False) -> dict:
        """Get a dictionary with metadata about this parameter.
        
        Args:
            alias: If True, return the alias instead of primary standard name.
            
        Returns:
            Dictionary with keys: short_name, long_name, standard_name, units.
        """
        return {
            "short_name": cls.name,
            "long_name": cls.long_name(),
            "standard_name": cls.standard_name(alias=alias),
            "units": str(cls.units()),
        }

    @classmethod
    def find_me_in_ds(
        cls, ds, return_first: bool = False
    ) -> Union[list[str], str, None]:
        """Find this parameter in an Xarray Dataset by standard name.
        
        Searches data variables and coordinates for a matching standard_name.
        
        Args:
            ds: An Xarray Dataset to search.
            return_first: If True, return first match as string; else return list.
            
        Returns:
            If return_first=True: variable name as str, or None if not found.
            If return_first=False: list of matching variable names (may be empty).
        """
        data_vars = list(ds.data_vars)
        coords = list(ds.coords)

        if not return_first:
            vars = []

        for var in data_vars:
            if hasattr(ds.get(var), "standard_name"):
                if ds.get(var).standard_name in cls.standard_aliases():
                    if return_first:
                        return var
                    else:
                        vars.append(var)

        for var in coords:
            if hasattr(ds.get(var), "standard_name"):
                if ds.get(var).standard_name in cls.standard_aliases():
                    if return_first:
                        return var
                    else:
                        vars.append(var)

        if return_first:
            return None
        else:
            return vars

    @classmethod
    def i_am(cls) -> Optional[str]:
        """Get the role this parameter plays in a family relationship.
        
        For component parameters (x/y or east/north), returns that component.
        For wave parameters, may return 'period', 'frequency', etc.
        
        Returns:
            The role string if this parameter is part of a family, None otherwise.
            
        Examples:
            gp.wind.XWind.i_am() -> 'x'
            gp.wind.Wind.i_am() -> None
        """
        if cls.my_family() is None:
            return None
        for key, value in cls.my_family().items():
            if cls.is_same(value):
                return key
        return None

    @classmethod
    def my_twin(cls) -> Optional[type["MetaParameter"]]:
        """Get the twin parameter (e.g., the other component in a component pair).
        
        For component parameters (x/y or east/north), returns the other component.
        
        Returns:
            The twin parameter class if one exists, None otherwise.
            
        Examples:
            gp.wind.XWind.my_twin() -> gp.wind.YWind
            gp.wind.Wind.my_twin() -> None
        """
        if cls.i_am() == 'x':
            return cls.my_family().get('y')
        elif cls.i_am() == 'y':
            return cls.my_family().get('x')
        elif cls.i_am() == 'east':
            return cls.my_family().get('north')
        elif cls.i_am() == 'north':
            return cls.my_family().get('east')
        return None

    @classmethod
    def rot(cls) -> Optional[type["MetaParameter"]]:
        """Get the rotated version of this parameter.
        
        For x/y coordinates, returns the east/north equivalent and vice versa.
        
        Returns:
            The rotated parameter class if rotation exists, None otherwise.
            
        Examples:
            gp.wind.XWind.rot() -> gp.wind.EastWind
            gp.wind.Wind.rot() -> None
        """
        if cls.i_am() == 'x':
            return cls.my_family().get('east')
        elif cls.i_am() == 'y':
            return cls.my_family().get('north')
        elif cls.i_am() == 'east':
            return cls.my_family().get('x')
        elif cls.i_am() == 'north':
            return cls.my_family().get('y')
        return None

    @classmethod
    def opposite_direction(cls) -> Optional[type["MetaParameter"]]:
        """Get the opposite direction parameter if it exists.
        
        For direction parameters, returns the opposite direction variant
        (e.g., 'from' becomes 'to').
        
        Returns:
            The opposite direction parameter class if it exists, None otherwise.
        """
        if cls.i_am() == 'direction':
            return cls.my_family().get('opposite_direction')
        elif cls.i_am() == 'opposite_direction':
            return cls.my_family().get('direction')
        return None


    @classmethod
    def is_same(cls, gp) -> bool:
        """Check if two parameters are the same based on type and standard name.
        
        Works with both parameter classes and instances.
        
        Args:
            gp: A parameter class, instance, or object to compare.
            
        Returns:
            True if both have same type and standard name, False otherwise.
            
        Examples:
            gp.wave.Hs.is_same(gp.wave.Hs) -> True
            gp.wave.Hs.is_same(gp.wave.Hs()) -> True
            gp.wave.Hs.is_same(gp.wave.Hs('swh')) -> True
            gp.wave.Hs.is_same(gp.wave.Hmax) -> False
        """
        try:
            gp = gp()
        except TypeError:
            pass

        type_match = type(cls()).__name__ == type(gp).__name__
        try:
            std_name_match = cls.standard_name() == gp.standard_name()
            return type_match and std_name_match
        except AttributeError:
            return False

    @classmethod
    def is_in(cls, parameters: Iterable) -> bool:
        """Check if this parameter is in a collection of parameters.
        
        Uses is_same() for comparison, so works with parameter classes and instances.
        
        Args:
            parameters: An iterable of parameter classes, instances, or mixed.
            
        Returns:
            True if a matching parameter is found, False otherwise.
            
        Examples:
            gp.wave.Hs.is_in([gp.wave.Hs, gp.wave.Tp]) -> True
            gp.wave.Hs.is_in([gp.wave.Dirp, gp.wave.Tp]) -> False
            gp.wave.Hs.is_in([gp.wave.Hs(), 'hs']) -> True
        """
        for param in parameters:
            if cls.is_same(param):
                return True
        return False

    @classmethod
    def find_me_in(
        cls, parameters: Iterable, return_first: bool = False
    ) -> Union[list["MetaParameter"], "MetaParameter", None]:
        """Find matching parameters in a collection using is_same().
        
        Args:
            parameters: An iterable of parameter classes or instances to search.
            return_first: If True, return first match; else return all matches.
            
        Returns:
            If return_first=True: First matching parameter or None.
            If return_first=False: List of matching parameters (possibly empty).
            
        Examples:
            gp.wave.Hs.find_me_in([gp.wave.Hs, gp.wave.Tp]) -> gp.wave.Hs
            gp.wave.Hs.find_me_in([gp.wave.Dirp, gp.wave.Tp]) -> None
            gp.wave.Hs.find_me_in([]) -> [] or None
        """
        matching_params = []
        for param in parameters:
            if cls.is_same(param):
                if return_first:
                    return param
                else:
                    matching_params.append(param)

        if return_first:
            return None
        else:
            return matching_params

    @classmethod
    def dir_type(cls) -> Optional[str]:
        """Get the directional convention type for this parameter.
        
        Checks the standard name to determine if this is a 'to' or 'from' direction.
        
        Returns:
            'to' for parameters with 'to_direction' in standard name.
            'from' for parameters with 'from_direction' in standard name.
            None for non-directional parameters or unknown conventions.
        """
        for std_name in cls.standard_aliases():
            if "to_direction" in std_name:
                return "to"
            if "from_direction" in std_name:
                return "from"
        return None

   
def is_same_class(param1, param2) -> bool:
    """Check if two parameters are the same parameter class.
    
    Works with both parameter classes and instances.
    
    Args:
        param1: A parameter class, instance, or object to compare.
        param2: A parameter class, instance, or object to compare.
        
    Returns:
        True if both have the same parameter class, False otherwise.
        
    Examples:
        gp.is_same_class(gp.wave.Hs, gp.wave.Hs) -> True
        gp.is_same_class(gp.wave.Hs, gp.wave.Hs('swh')) -> True
        gp.is_same_class(gp.wave.Hs, gp.wave.Tp) -> False
    """
    __, p1 = decode(param1, init=True)
    __, p2 = decode(param2, init=True)

    return p1.__class__.mro()[0].__name__ == p2.__class__.mro()[0].__name__


def decode(parameter, init: bool = False) -> tuple[str, Optional["MetaParameter"]]:
    """Decode a geo-parameter, string, or class.
    
    Handles both geo-parameter classes and instances, returning the name and
    optionally an instantiated version.
    
    Args:
        parameter: A geo-parameter class, instance, or string to decode.
        init: If True and parameter is a class, return an instantiated version.

    Returns:
        A tuple of (name: str, parameter: Optional[MetaParameter]).
        The parameter component is None if input was a string.

    Raises:
        TypeError: If parameter is not a MetaParameter, instance thereof, or string.

    Examples:
        gp.decode(gp.wave.Hs('hsig')) -> ('hsig', gp.wave.Hs('hsig'))
        gp.decode('hsig') -> ('hsig', None)
        gp.decode(gp.wave.Hs) -> ('hs', gp.wave.Hs)
        gp.decode(gp.wave.Hs, init=True) -> ('hs', gp.wave.Hs())
    """
    if is_gp(parameter):
        if init and is_gp_class(parameter):
            parameter = parameter()
        return parameter.name, parameter
    elif isinstance(parameter, str):
        return parameter, None
    else:
        raise TypeError(
            f"Can only decode types 'MetaParameter' and 'str', not '{type(parameter).__name__}'"
        )


def is_gp(parameter) -> bool:
    """Check if an object is a geo-parameter class or instance.
    
    Args:
        parameter: Object to check.
        
    Returns:
        True if parameter is a MetaParameter class or instance, False otherwise.
    """
    return is_gp_instance(parameter) or is_gp_class(parameter)


def is_gp_instance(parameter) -> bool:
    """Check if an object is a geo-parameter instance.
    
    Args:
        parameter: Object to check.
        
    Returns:
        True if parameter is an instance of MetaParameter, False otherwise.
    """
    return isinstance(parameter, MetaParameter)


def is_gp_class(parameter) -> bool:
    """Check if an object is a geo-parameter class.
    
    Args:
        parameter: Object to check.
        
    Returns:
        True if parameter is a subclass of MetaParameter, False otherwise.
    """
    try:
        return issubclass(parameter, MetaParameter)
    except TypeError:
        return False
