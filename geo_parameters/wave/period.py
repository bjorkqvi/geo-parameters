from .wave import WaveParameter


class Tp(WaveParameter):
    """Peak wave period parameter.
    
    Represents the period of the waves with the maximum variance spectral density.
    """
    name = "tp"
    _long_name = "peak wave period"
    _standard_name = "sea_surface_wave_period_at_variance_spectral_density_maximum"
    _unit = 's'


class Tz(WaveParameter):
    """Zero-upcrossing wave period parameter.
    
    Represents the mean period of waves calculated from zero-upcrossing method.
    """
    name = "tz"
    _long_name = "zero-upcrossing period"
    _standard_name = [
        "sea_surface_wave_mean_period",
        "sea_surface_wave_zero_upcrossing_period",
    ]
    _unit = 's'


class T13(WaveParameter):
    """Significant wave period parameter.
    
    Represents the mean period of the highest one-third of waves.
    """
    name = "t13"
    _long_name = "significant wave period"
    _standard_name = "sea_surface_wave_significant_period"
    _unit = 's'


class T110(WaveParameter):
    """Highest tenth wave period parameter.
    
    Represents the mean period of the highest tenth of waves.
    """
    name = "t110"
    _long_name = "highest tenth wave period"
    _standard_name = "sea_surface_wave_mean_period_of_highest_tenth"
    _unit = 's'


class Tm01(WaveParameter):
    """First moment mean wave period parameter.
    
    Represents the mean wave period calculated from the first frequency moment of the spectrum.
    """
    name = "tm01"
    _long_name = "first moment mean wave period"
    _standard_name = "sea_surface_wave_mean_period_from_variance_spectral_density_first_frequency_moment"
    _unit = 's'


class Tm_10(WaveParameter):
    """Inverse moment mean wave period parameter.
    
    Represents the mean wave period calculated from the inverse frequency moment of the spectrum.
    """
    name = "tm_10"
    _long_name = "inverse moment mean wave period"
    _standard_name = "sea_surface_wave_mean_period_from_variance_spectral_density_inverse_frequency_moment"
    _unit = 's'


class Tm02(WaveParameter):
    """Second moment mean wave period parameter.
    
    Represents the mean wave period calculated from the second frequency moment of the spectrum.
    """
    name = "tm02"
    _long_name = "second moment mean wave period"
    _standard_name = "sea_surface_wave_mean_period_from_variance_spectral_density_second_frequency_moment"
    _unit = 's'


class TpSwell(WaveParameter):
    """Peak swell wave period parameter.
    
    Represents the period of swell waves with the maximum variance spectral density.
    """
    name = "tp_swell"
    _long_name = "peak wave period of swell"
    _standard_name = (
        "sea_surface_swell_wave_period_at_variance_spectral_density_maximum"
    )
    _unit = 's'


class Tm01Swell(WaveParameter):
    """First moment mean swell wave period parameter.
    
    Represents the mean swell wave period calculated from the first frequency moment of the spectrum.
    """
    name = "tm01_swell"
    _long_name = "first moment mean wave period of swell"
    _standard_name = "sea_surface_swell_wave_mean_period_from_variance_spectral_density_first_frequency_moment"
    _unit = 's'


class Tm_10Swell(WaveParameter):
    """Inverse moment mean swell wave period parameter.
    
    Represents the mean swell wave period calculated from the inverse frequency moment of the spectrum.
    """
    name = "tm_10_swell"
    _long_name = "inverse moment mean wave period of swell"
    _standard_name = "sea_surface_swell_wave_mean_period_from_variance_spectral_density_inverse_frequency_moment"
    _unit = 's'


class Tm02Swell(WaveParameter):
    """Second moment mean swell wave period parameter.
    
    Represents the mean swell wave period calculated from the second frequency moment of the spectrum.
    """
    name = "tm02_swell"
    _long_name = "second moment mean wave period of swell"
    _standard_name = "sea_surface_swell_wave_mean_period_from_variance_spectral_density_second_frequency_moment"
    _unit = 's'


class TpSwell1(WaveParameter):
    """Peak primary swell wave period parameter.
    
    Represents the period of primary swell waves with maximum variance spectral density.
    """
    name = "tp_swell1"
    _long_name = "peak wave period of primary swell"
    _standard_name = (
        "sea_surface_primary_swell_wave_period_at_variance_spectral_density_maximum"
    )
    _unit = 's'


class TpSwell2(WaveParameter):
    """Peak secondary swell wave period parameter.
    
    Represents the period of secondary swell waves with maximum variance spectral density.
    """
    name = "tp_swell2"
    _long_name = "peak wave period of secondary swell"
    _standard_name = (
        "sea_surface_secondary_swell_wave_period_at_variance_spectral_density_maximum"
    )
    _unit = 's'


class TpSwell3(WaveParameter):
    """Peak tertiary swell wave period parameter.
    
    Represents the period of tertiary swell waves with maximum variance spectral density.
    """
    name = "tp_swell3"
    _long_name = "peak wave period of tertiary swell"
    _standard_name = (
        "sea_surface_tertiary_swell_wave_period_at_variance_spectral_density_maximum"
    )
    _unit = 's'


class TpSea(WaveParameter):
    """Peak wind sea wave period parameter.
    
    Represents the period of wind-generated waves with maximum variance spectral density.
    """
    name = "tp_sea"
    _long_name = "peak wave period of wind sea"
    _standard_name = "sea_surface_wind_wave_period_at_variance_spectral_density_maximum"
    _unit = 's'


class Tm01Sea(WaveParameter):
    """First moment mean wind sea wave period parameter.
    
    Represents the mean wind sea wave period calculated from the first frequency moment of the spectrum.
    """
    name = "tm01_sea"
    _long_name = "first moment mean wave period of wind sea"
    _standard_name = "sea_surface_wind_wave_mean_period_from_variance_spectral_density_first_frequency_moment"
    _unit = 's'


class Tm_10Sea(WaveParameter):
    """Inverse moment mean wind sea wave period parameter.
    
    Represents the mean wind sea wave period calculated from the inverse frequency moment of the spectrum.
    """
    name = "tm_10_sea"
    _long_name = "inverse moment mean wave period of wind sea"
    _standard_name = "sea_surface_wind_wave_mean_period_from_variance_spectral_density_inverse_frequency_moment"
    _unit = 's'


class Tm02Sea(WaveParameter):
    """Second moment mean wind sea wave period parameter.
    
    Represents the mean wind sea wave period calculated from the second frequency moment of the spectrum.
    """
    name = "tm02_sea"
    _long_name = "second moment mean wave period of wind sea"
    _standard_name = "sea_surface_wind_wave_mean_period_from_variance_spectral_density_second_frequency_moment"
    _unit = 's'



## Wavenumbers and wavelengths
class Km(WaveParameter):
    """Mean wavenumber parameter.
    
    Represents the mean wavenumber calculated from the first wavenumber moment of the spectrum.
    """
    name = "km"
    _long_name = "mean wavenumber"
    _standard_name = "sea_surface_wave_mean_wavenumber_from_variance_spectral_density_first_wavenumber_moment"
    _unit = 'rad/m'


class Lm_10(WaveParameter):
    """Inverse moment mean wavelength parameter.
    
    Represents the mean wavelength calculated from the inverse wavenumber moment of the spectrum.
    """
    name = "lm_10"
    _long_name = "inverse moment mean wavelength"
    _standard_name = "sea_surface_wave_mean_wavelength_from_variance_spectral_density_inverse_wavenumber_moment"
    _unit = 'm'
