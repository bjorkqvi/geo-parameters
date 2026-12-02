from abc import ABC, abstractmethod
import numpy as np
from typing import Union

from .relationships import RELATIONSHIPS
from typing import Iterable, Callable, Optional
from geo_parameters import compute_funcs

class ClassAccessor:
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
        self.name = name or self.name

    @staticmethod
    @abstractmethod
    def _long_name() -> str:
        pass

    @staticmethod
    @abstractmethod
    def _standard_name() -> str:
        pass

    @staticmethod
    @abstractmethod
    def _unit() -> str:
        pass

    @classmethod
    def cf(cls) -> bool:
        return cls._cf

    @classmethod
    def long_name(cls) -> str:
        return cls._long_name

    @classmethod
    def standard_name(cls, strict: bool = False, alias: bool = False) -> str:
        names = np.atleast_1d(cls._standard_name)
        if cls.cf() or not strict:
            if alias:
                return str(names[-1])
            return str(names[0])

        return ""

    @classmethod
    def standard_aliases(cls, strict=False) -> list[str]:
        """Returns a list of all aliases, possible a list of only one name"""
        if cls.cf() or not strict:
            if isinstance(cls._standard_name, list):
                return cls._standard_name
            else:
                return [cls._standard_name]

        return [""]

    @classmethod
    def units(cls) -> str:
        return cls._unit

    @classmethod
    def cf(cls) -> str:
        return cls._cf

    @classmethod
    def projection_type(cls) -> str:
        return cls._projection_type

    @classmethod
    def meta_dict(cls, alias: bool = False) -> dict:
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
        """Takes an Xarray Dataset and returns list of all variable names that matches the parameter based on standard_name

        If return_first = True, then returns first name as a sting"""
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
    def i_am(cls) -> str:
        """Finds what role this parameter has in a possible relationship to other parameters.
        Roles are:
        'x', 'y', 'mag', 'dir', 'opposite_dir'
        'period', 'frequency', 'angular_frequency'
        """
        if cls.my_family() is None:
            return None
        for key, value in cls.my_family().items():
            if cls.is_same(value):
                return key
        return None

    @classmethod
    def my_twin(cls):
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
    def rot(cls):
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
    def opposite_direction(cls):
        if cls.i_am() == 'direction':
            return cls.my_family().get('opposite_direction')
        elif cls.i_am() == 'opposite_direction':
            return cls.my_family().get('direction')
        return None


    @classmethod
    def is_same(cls, gp) -> bool:
        """Compares name of parameter and standard_name and returns true if they match

        param = gp.wave.Hs
        param.is_same(gp.wave.Hs) [True]
        param.is_same(gp.wave.Hs()) [True]
        param.is_same(gp.wave.Hs('other_name')) [True]
        param.is_same(gp.wave.Hmax) [False]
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
        """Checks if the parameter class is in (using .is_same()) in the list of provided parameters

        Examples:
        >> gp.wave.Hs.is_in([gp.wave.Hs, gp.wave.Tp]) -> True
        >> gp.wave.Hs.is_in([gp.wave.Dirp, gp.wave.Tp]) -> False
        >> gp.wave.Hs.is_in([]) -> False
        >> gp.wave.Hs.is_in(['hs']) -> False
        >> gp.wave.Hs.is_in([gp.wave.Hs(), 'hs']) -> True
        """

        for param in parameters:
            if cls.is_same(param):
                return True
        return False

    @classmethod
    def find_me_in(
        cls, parameters: Iterable, return_first: bool = False
    ) -> Union[list, None]:
        """Gets the parameters in list that matches the class (using .is_same())

        Examples:
        >> gp.wave.Hs.find_me_in([gp.wave.Hs, gp.wave.Tp]) -> gp.wave.Hs
        >> gp.wave.Hs.find_me_in([gp.wave.Dirp, gp.wave.Tp]) -> None
        >> gp.wave.Hs.find_me_in([]) -> None
        >> gp.wave.Hs.find_me_in(['hs']) -> None
        >> swh = gp.wave.Hs("swh")
        >> gp.wave.Hs.find_me_in([swh, 'hs']) -> swh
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
    def dir_type(cls) -> str:
        for std_name in cls.standard_aliases():
            if "to_direction" in std_name:
                return "to"
            if "from_direction" in std_name:
                return "from"
        return None

    @classmethod
    def compute_from(cls, param: "MetaParameter", param2: Optional["MetaParameter"]=None) -> Callable:
        """Finds a way to compute the parameter cls from parameter(s) param (and param2)
        
        param2 can be None."""
        if param2 is None:
            if is_same_class(cls, param):
                return compute_funcs.id
            return compute_funcs.get_compute_function_one_var(cls, param)


        if is_same_class(param, param2):
            return None
        return compute_funcs.get_compute_function_two_vars(cls, param, param2)
    
def is_same_class(param1, param2) -> bool:
    """Checks if parameters (possibly initiated instances) are the same parameter class
    
    gp.is_same_class(gp.wave.Hs, gp.wave.Hs) -> True
    gp.is_same_class(gp.wave.Hs, gp.wave.Hs('swh')) -> True
    gp.is_same_class(gp.wave.Hs, gp.wave.Tp) -> False"""
    __, p1 = decode(param1, init=True)
    __, p2 = decode(param2, init=True)

    return p1.__class__.mro()[0].__name__ == p2.__class__.mro()[0].__name__


def decode(parameter, init: bool = False) -> tuple[str, MetaParameter]:
    """Returns the name of the geo-parameter and the geo-parameter.
    If a string is given, the string and None is returned, otherwise an error is thrown.

    Examples:
    >> gp.decode(gp.wave.Hs('hsig)) -> ('hsig', gp.wave.Hs('hsig'))
    >> gp.decode('hsig') -> ('hsig', None)
    >> gp.decode(gp.wave.Hs) -> ('hs', gp.wave.Hs)
    >> gp.decode(gp.wave.Hs, init=True) -> ('hs', gp.wave.Hs())
    >> gp.decode(<xr.DataArray>) -> *** TypeError: Can only decode types 'MetaParameter' and 'str', not 'DataArray'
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
    """Checks if the given objects is an instance or class of a geo-parameter"""
    return is_gp_instance(parameter) or is_gp_class(parameter)


def is_gp_instance(parameter) -> bool:
    """Checks if the given object is an instance of a geo-parameter"""
    return isinstance(parameter, MetaParameter)


def is_gp_class(parameter) -> bool:
    """Checks if the given object is a geo-parameter class (i.e. a subclass of MetaParameter"""
    try:
        return issubclass(parameter, MetaParameter)
    except TypeError:
        return False
