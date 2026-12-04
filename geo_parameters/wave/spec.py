from .wave import WaveParameter

class Ef(WaveParameter):
    """Spectral density parameter (frequency domain).
    
    Represents the variance spectral density of waves as a function of frequency.
    """
    name = "ef"
    _long_name = "spectral density"
    _standard_name = "sea_surface_wave_variance_spectral_density"
    _unit = 'm**2/Hz'


class Efth(WaveParameter):
    """Directional spectral density parameter (frequency-direction domain).
    
    Represents the directional variance spectral density of waves as a function of frequency and direction.
    """
    name = "efth"
    _long_name = "directional spectral density"
    _standard_name = "sea_surface_wave_directional_variance_spectral_density"
    _unit = 'm**2/Hz/rad'


class Fk(WaveParameter):
    """Spectral density parameter (wavenumber domain).
    
    Represents the variance spectral density of waves as a function of wavenumber.
    """
    name = "fk"
    _long_name = "spectral density"
    _standard_name = "sea_surface_wave_variance_spectral_density"
    _unit = 'm**3'


class Fkth(WaveParameter):
    """Directional spectral density parameter (wavenumber-direction domain).
    
    Represents the directional variance spectral density of waves as a function of wavenumber and direction.
    """
    name = "fkth"
    _long_name = "directional spectral density"
    _standard_name = "sea_surface_wave_directional_variance_spectral_density"
    _unit = 'm**3/rad'

class Qv(WaveParameter):
    """Action spectral density parameter (frequency domain).
    
    Represents the action spectral density of waves (variance spectral density divided by frequency).
    """
    name = "qv"
    _long_name = "spectral density"
    _standard_name = "sea_surface_wave_variance_spectral_density"
    _unit = 'm**3*s'


class Qvth(WaveParameter):
    """Directional action spectral density parameter (frequency-direction domain).
    
    Represents the directional action spectral density of waves as a function of frequency and direction.
    """
    name = "qvth"
    _long_name = "directional spectral density"
    _standard_name = "sea_surface_wave_directional_variance_spectral_density"
    _unit = 'm**3*s/rad'


class Efth_max(WaveParameter):
    """Maximum directional spectral density parameter.
    
    Represents the maximum value of the directional variance spectral density in the frequency-direction space.
    """
    name = "efth_max"
    _long_name = "maximum of directional spectral density"
    _standard_name = "sea_surface_wave_energy_at_variance_spectral_density_maximum"
    _unit = 'm**2/Hz/rad'


class Ef_max(WaveParameter):
    """Maximum spectral density parameter.
    
    Represents the maximum value of the variance spectral density at the variance spectral density maximum.
    """
    name = "emax"
    _long_name = "maximum of spectral density"
    _standard_name = "sea_surface_wave_energy_at_variance_spectral_density_maximum"
    _unit = 'm**2/Hz'


class Freq(WaveParameter):
    """Wave frequency parameter.
    
    Represents the frequency coordinate of the wave spectrum.
    """
    name = "freq"
    _long_name = "frequency"
    _standard_name = ["wave_frequency", "sea_surface_wave_frequency"]
    _unit = 'Hz'

class Dirs(WaveParameter):
    """Wave direction parameter.
    
    Represents the direction coordinate of the wave spectrum.
    """
    name = "dirs"
    _long_name = "wave direction"
    _standard_name = "wave_direction"
    _unit = 'deg'
    _cf = False


class DirsFrom(WaveParameter):
    """Wave from-direction parameter.
    
    Represents the direction from which waves are coming as a spectrum coordinate.
    """
    name = "dirs"
    _long_name = "wave from-direction"
    _standard_name = "wave_from_direction"
    _unit = 'deg'
    _cf = False


class DirsTo(WaveParameter):
    """Wave to-direction parameter.
    
    Represents the direction toward which waves are propagating as a spectrum coordinate.
    """
    name = "dirs"
    _long_name = "wave to-direction"
    _standard_name = "wave_to_direction"
    _unit = 'deg'
    _cf = False
