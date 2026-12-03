from .wave import WaveParameter

class Spr(WaveParameter):
    """Wave directional spread parameter.
    
    Represents the directional spread of wave energy as a measure of how concentrated the wave direction is.
    """
    name = "spr"
    _long_name = "wave directional spread"
    _standard_name = "sea_surface_wave_directional_spread"
    _unit = 'deg'


class SprP(WaveParameter):
    """Peak wave directional spread parameter.
    
    Represents the directional spread of wave energy at the peak frequency.
    """
    name = "sprp"
    _long_name = "peak wave directional spread"
    _standard_name = (
        "sea_surface_wave_directional_spread_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'


class SprSwell(WaveParameter):
    """Swell directional spread parameter.
    
    Represents the directional spread of swell wave energy.
    """
    name = "spr_swell"
    _long_name = "swell directional spread"
    _standard_name = "sea_surface_swell_wave_directional_spread"
    _unit = 'deg'


class SprPSwell(WaveParameter):
    """Peak swell directional spread parameter.
    
    Represents the directional spread of swell wave energy at the peak frequency.
    """
    name = "sprp_swell"
    _long_name = "peak swell directional spread"
    _standard_name = (
        "sea_surface_swell_wave_from_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _cf = False


class SprSwell1(WaveParameter):
    """Primary swell directional spread parameter.
    
    Represents the directional spread of primary swell wave energy.
    """
    name = "spr_swell1"
    _long_name = "primary swell directional spread"
    _standard_name = "sea_surface_primary_swell_wave_directional_spread"
    _unit = 'deg'


class SprPSwell1(WaveParameter):
    """Peak primary swell directional spread parameter.
    
    Represents the directional spread of primary swell wave energy at the peak frequency.
    """
    name = "sprp_swell1"
    _long_name = "peak primary swell directional spread"
    _standard_name = "sea_surface_primary_swell_wave_from_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _cf = False


class SprSwell2(WaveParameter):
    """Secondary swell directional spread parameter.
    
    Represents the directional spread of secondary swell wave energy.
    """
    name = "spr_swell2"
    _long_name = "secondary swell directional spread"
    _standard_name = "sea_surface_scondary_swell_wave_directional_spread"
    _unit = 'deg'


class SprPSwell2(WaveParameter):
    """Peak secondary swell directional spread parameter.
    
    Represents the directional spread of secondary swell wave energy at the peak frequency.
    """
    name = "sprp_swell2"
    _long_name = "peak secondary swell directional spread"
    _standard_name = "sea_surface_secondary_swell_wave_from_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _cf = False


class SprSwell3(WaveParameter):
    """Tertiary swell directional spread parameter.
    
    Represents the directional spread of tertiary swell wave energy.
    """
    name = "spr_swell3"
    _long_name = "tertiary swell directional spread"
    _standard_name = "sea_surface_tertiary_swell_wave_directional_spread"
    _unit = 'deg'


class SprPSwell3(WaveParameter):
    """Peak tertiary swell directional spread parameter.
    
    Represents the directional spread of tertiary swell wave energy at the peak frequency.
    """
    name = "sprp_swell3"
    _long_name = "peak tertiary swell directional spread"
    _standard_name = "sea_surface_tertiary_swell_wave_from_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _cf = False


class SprSea(WaveParameter):
    """Wind sea directional spread parameter.
    
    Represents the directional spread of wind-generated wave energy.
    """
    name = "spr_sea"
    _long_name = "wind sea directional spread"
    _standard_name = "sea_surface_wind_wave_directional_spread"
    _unit = 'deg'


class SprPSea(WaveParameter):
    """Peak wind sea directional spread parameter.
    
    Represents the directional spread of wind-generated wave energy at the peak frequency.
    """
    name = "sprp_sea"
    _long_name = "peak wind sea directional spread"
    _standard_name = (
        "sea_surface_wind_wave_from_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _cf = False