from .wave import WaveParameter

class Fp(WaveParameter):
    """Peak wave frequency parameter.
    
    Represents the frequency of waves with the maximum variance spectral density.
    """
    name = "fp"
    _long_name = "peak wave frequency"
    _standard_name = "sea_surface_wave_frequency_at_variance_spectral_density_maximum"
    _unit = 'Hz'


class FpSea(WaveParameter):
    """Peak wind sea wave frequency parameter.
    
    Represents the frequency of wind-generated waves with maximum variance spectral density.
    """
    name = "fp_sea"
    _long_name = "peak wave frequency of wind sea"
    _standard_name = (
        "sea_surface_wind_wave_frequency_at_variance_spectral_density_maximum"
    )
    _unit = 'Hz'
    _cf = False


class FpSwell(WaveParameter):
    """Peak swell wave frequency parameter.
    
    Represents the frequency of swell waves with maximum variance spectral density.
    """
    name = "fp_swell"
    _long_name = "peak wave frequency of swell"
    _standard_name = (
        "sea_surface_swell_wave_frequency_at_variance_spectral_density_maximum"
    )
    _unit = 'Hz'
    _cf = False


class FpSwell1(WaveParameter):
    """Peak primary swell wave frequency parameter.
    
    Represents the frequency of primary swell waves with maximum variance spectral density.
    """
    name = "fp_swell1"
    _long_name = "peak wave frequency of primary swell"
    _standard_name = (
        "sea_surface_primary_swell_wave_frequency_at_variance_spectral_density_maximum"
    )
    _unit = 'Hz'
    _cf = False


class FpSwell2(WaveParameter):
    """Peak secondary swell wave frequency parameter.
    
    Represents the frequency of secondary swell waves with maximum variance spectral density.
    """
    name = "fp_swell2"
    _long_name = "peak wave frequency of secondary swell"
    _standard_name = "sea_surface_secondary_swell_wave_frequency_at_variance_spectral_density_maximum"
    _unit = 'Hz'
    _cf = False


class FpSwell3(WaveParameter):
    """Peak tertiary swell wave frequency parameter.
    
    Represents the frequency of tertiary swell waves with maximum variance spectral density.
    """
    name = "fp_swell3"
    _long_name = "peak wave frequency of tertiary swell"
    _standard_name = (
        "sea_surface_tertiary_swell_wave_frequency_at_variance_spectral_density_maximum"
    )
    _unit = 'Hz'
    _cf = False


class Fm(WaveParameter):
    """Mean wave frequency parameter.
    
    Represents the mean frequency across all waves in the sea surface.
    """
    name = "fm"
    _long_name = "mean wave frequency"
    _standard_name = "sea_surface_wave_mean_frequency"
    _unit = 'Hz'
    _cf = False


class FmSea(WaveParameter):
    """Mean wind sea wave frequency parameter.
    
    Represents the mean frequency of wind-generated waves.
    """
    name = "fm_sea"
    _long_name = "mean wave frequency of wind sea"
    _standard_name = "sea_surface_wind_wave_wave_frequency"
    _unit = 'Hz'
    _cf = False


class FmSwell(WaveParameter):
    """Mean swell wave frequency parameter.
    
    Represents the mean frequency of swell waves.
    """
    name = "fm_swell"
    _long_name = "mean wave frequency of swell"
    _standard_name = "sea_surface_swell_wave_frequency"
    _unit = 'Hz'
    _cf = False


class FmSwell1(WaveParameter):
    """Mean primary swell wave frequency parameter.
    
    Represents the mean frequency of primary swell waves.
    """
    name = "fm_swell1"
    _long_name = "mean wave frequency of primary swell"
    _standard_name = "sea_surface_primary_swell_wave_frequency"
    _unit = 'Hz'
    _cf = False


class FmSwell2(WaveParameter):
    """Mean secondary swell wave frequency parameter.
    
    Represents the mean frequency of secondary swell waves.
    """
    name = "fm_swell2"
    _long_name = "mean wave frequency of secondary swell"
    _standard_name = "sea_surface_secondary_swell_wave_frequency"
    _unit = 'Hz'
    _cf = False


class FmSwell3(WaveParameter):
    """Mean tertiary swell wave frequency parameter.
    
    Represents the mean frequency of tertiary swell waves.
    """
    name = "fm_swell3"
    _long_name = "mean wave frequency of tertiary swell"
    _standard_name = "sea_surface_tertiary_swell_wave_frequency"
    _unit = 'Hz'
    _cf = False


class Wp(WaveParameter):
    """Peak angular wave frequency parameter.
    
    Represents the angular frequency (in radians per second) of waves with maximum variance spectral density.
    """
    name = "wp"
    _long_name = "peak angular wave frequency"
    _standard_name = (
        "sea_surface_angular_wave_frequency_at_variance_spectral_density_maximum"
    )
    _unit = 'rad/s'
    _cf = False


class Wm(WaveParameter):
    """Mean angular wave frequency parameter.
    
    Represents the mean angular frequency (in radians per second) across all waves.
    """
    name = "wm"
    _long_name = "mean angular wave frequency"
    _standard_name = "sea_surface_angular_wave_mean_frequency"
    _unit = 'rad/s'
    _cf = False