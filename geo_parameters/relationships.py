"""This module keeps track of the relationships between the parameters"""

PARAM_TYPES = [
    "magnitude",
    "direction",
    "opposite_direction",
    "x",
    "y",
    "period",
    "frequency",
    "angular_frequency",
    "east",
    "north"
]

RELATIONSHIPS = [
    {
        "x": "XWind",
        "y": "YWind",
        "east": "EastWind",
        "north": "NorthWind",
        "magnitude": "Wind",
        "direction": "WindDir",
        "opposite_direction": "WindDirTo",
    },
    {
        "x": "XGust",
        "y": "YGust",
        "east": "EastGust",
        "north": "NorthGust",
        "magnitude": "Gust",
        "direction": "GustDir",
        "opposite_direction": "GustDirTo",
    },
    {
        "x": "XFrictionVelocity",
        "y": "YFrictionVelocity",
        "east": "EastFrictionVelocity",
        "north": "NorthFrictionVelocity",
        "magnitude": "FrictionVelocity",
        "direction": "FrictionVelocityDir",
        "opposite_direction": "FrictionVelocityDirTo",
    },
    {
        "x": "XCurrent",
        "y": "YCurrent",
        "east": "EastCurrent",
        "north": "NorthCurrent",
        "magnitude": "Current",
        "direction": "CurrentDir",
        "opposite_direction": "CurrentDirFrom",
    },
    {
        "x": "XStokes",
        "y": "YStokes",
        "east": "EastStokes",
        "north": "NorthStokes",
        "magnitude": "Stokes",
        "direction": "StokesDir",
        "opposite_direction": "StokesDirFrom",
    },
    {"direction": "Dirp", "opposite_direction": "DirpTo"},
    {"direction": "Dirm", "opposite_direction": "DirmTo"},
    {"direction": "DirmSwell", "opposite_direction": "DirmSwellTo"},
    {"direction": "DirpSwell", "opposite_direction": "DirpSwellTo"},
    {"direction": "DirmSwell1", "opposite_direction": "DirmSwell1To"},
    {"direction": "DirpSwell1", "opposite_direction": "DirpSwell1To"},
    {"direction": "DirmSwell2", "opposite_direction": "DirmSwell2To"},
    {"direction": "DirpSwell2", "opposite_direction": "DirpSwell2To"},
    {"direction": "DirmSwell3", "opposite_direction": "DirmSwell3To"},
    {"direction": "DirpSwell3", "opposite_direction": "DirpSwell3To"},
    {"direction": "DirmSea", "opposite_direction": "DirmSeaTo"},
    {"direction": "DirpSea", "opposite_direction": "DirpSeaTo"},
    {"direction": "Dirs", "opposite_direction": "DirsTo"},
    {"period": "Tp", "frequency": "Fp", "angular_frequency": "Wp"},
    {"period": "TpSwell", "frequency": "FpSwell", "angular_frequency": "WpSwell"},
    {"period": "TpSwell1", "frequency": "FpSwell1", "angular_frequency": "WpSwell1"},
    {"period": "TpSwell2", "frequency": "FpSwell2", "angular_frequency": "WpSwell2"},
    {"period": "TpSwell3", "frequency": "FpSwell3", "angular_frequency": "WpSwell3"},
    {"period": "TpSea", "frequency": "FpSea", "angular_frequency": "WpSea"},
    {"period": "Tm01", "frequency": "Fm", "angular_frequency": "Wm"},
    {"period": "Tm01Swell", "frequency": "FmSwell", "angular_frequency": "WmSwell"},
    {"period": "Tm01Sea", "frequency": "FmSea", "angular_frequency": "WmSea"},
]


def _verify_param_type(param_type: str) -> None:
    """Verifies that the given parameter type is known"""
    if param_type is not None and param_type not in PARAM_TYPES:
        raise ValueError(f"'param_type' need to be {PARAM_TYPES}, not {param_type}!")


def _get_family_dict(cls) -> dict:
    """Gets a family dictionary of parameters as strings"""
    cls_name = cls.__name__ if isinstance(cls, type) else type(cls).__name__
    for rel_dict in RELATIONSHIPS:
        if cls_name in rel_dict.values():
            return rel_dict

    return {}
