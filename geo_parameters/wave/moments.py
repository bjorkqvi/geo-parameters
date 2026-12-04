from .wave import WaveParameter

class M0(WaveParameter):
    """Zeroth wave moment parameter.
    
    Represents the variance of the wave surface elevation (spectral density moment of order 0).
    """
    name = "m0"
    _long_name = "zeroth wave moment"
    _standard_name = "sea_surface_zeroth_wave_moment"
    _unit = 'm**2'
    _cf = False


class M1(WaveParameter):
    """First wave moment parameter.
    
    Represents the first frequency moment of the wave variance spectral density.
    """
    name = "m1"
    _long_name = "first wave moment"
    _standard_name = "sea_surface_first_wave_moment"
    _unit = 'm**2/s'
    _cf = False


class M_1(WaveParameter):
    """First inverse wave moment parameter.
    
    Represents the inverse frequency moment of the wave variance spectral density.
    """
    name = "m_1"
    _long_name = "first inverse wave moment"
    _standard_name = "sea_surface_first_inverse_wave_moment"
    _unit = 'm**2*s'
    _cf = False


class M2(WaveParameter):
    """Second wave moment parameter.
    
    Represents the second frequency moment of the wave variance spectral density.
    """
    name = "m2"
    _long_name = "second wave moment"
    _standard_name = "sea_surface_second_wave_moment"
    _unit = 'm**2/s**2'
    _cf = False


class M3(WaveParameter):
    """Third wave moment parameter.
    
    Represents the third frequency moment of the wave variance spectral density.
    """
    name = "m3"
    _long_name = "third wave moment"
    _standard_name = "sea_surface_thirds_wave_moment"
    _unit = 'm**2/s**3'
    _cf = False


class M4(WaveParameter):
    """Fourth wave moment parameter.
    
    Represents the fourth frequency moment of the wave variance spectral density.
    """
    name = "m4"
    _long_name = "fourth wave moment"
    _standard_name = "sea_surface_fourth_wave_moment"
    _unit = 'm**2/s**4'
    _cf = False


class M5(WaveParameter):
    """Fifth wave moment parameter.
    
    Represents the fifth frequency moment of the wave variance spectral density.
    """
    name = "m5"
    _long_name = "fifth wave moment"
    _standard_name = "sea_surface_fifth_wave_moment"
    _unit = 'm**2/s**5'
    _cf = False
