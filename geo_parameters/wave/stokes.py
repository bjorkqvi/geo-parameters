from .wave import WaveParameter

class EastStokes(WaveParameter):
    """Stokes drift eastward velocity component parameter.
    
    Represents the eastward component of wave-induced Stokes drift velocity.
    """
    name = "x_stokes"
    _long_name = "stokes east-component"
    _standard_name = "sea_surface_wave_stokes_drift_eastward_velocity"
    _unit = 'm/s'
    _projection_type = 'lonlat'

class NorthStokes(WaveParameter):
    """Stokes drift northward velocity component parameter.
    
    Represents the northward component of wave-induced Stokes drift velocity.
    """
    name = "y_stokes"
    _long_name = "stokes north-component"
    _standard_name = "sea_surface_wave_stokes_drift_northward_velocity"
    _unit = 'm/s'
    _projection_type = 'lonlat'


class XStokes(WaveParameter):
    """Stokes drift x-component velocity parameter.
    
    Represents the x-component of wave-induced Stokes drift velocity in Cartesian coordinates.
    """
    name = "x_stokes"
    _long_name = "stokes x-component"
    _standard_name = "sea_surface_wave_stokes_drift_x_velocity"
    _unit = 'm/s'
    _projection_type = 'xy'


class YStokes(WaveParameter):
    """Stokes drift y-component velocity parameter.
    
    Represents the y-component of wave-induced Stokes drift velocity in Cartesian coordinates.
    """
    name = "y_stokes"
    _long_name = "stokes y-component"
    _standard_name = "sea_surface_wave_stokes_drift_y_velocity"
    _unit = 'm/s'
    _projection_type = 'xy'


class Stokes(WaveParameter):
    """Stokes drift speed parameter.
    
    Represents the magnitude of wave-induced Stokes drift velocity.
    """
    name = "stokes"
    _long_name = "stokes drift"
    _standard_name = "sea_surface_wave_stokes_drift_speed"
    _unit = 'm/s'


class StokesDir(WaveParameter):
    """Stokes drift to-direction parameter.
    
    Represents the direction toward which the Stokes drift is pointing.
    """
    name = "stokes_dir"
    _long_name = "stokes to-direction"
    _standard_name = "sea_surface_wave_stokes_drift_to_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class StokesDirFrom(WaveParameter):
    """Stokes drift from-direction parameter.
    
    Represents the direction from which the Stokes drift is coming.
    """
    name = "stokes_dir"
    _long_name = "stokes from-direction"
    _standard_name = "sea_surface_wave_stokes_drift_from_direction"
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'