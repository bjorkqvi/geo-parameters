from .wave import WaveParameter

class Dirm(WaveParameter):
    """Mean wave direction parameter (from direction).
    
    Represents the mean direction from which waves are coming.
    """
    name = "dirm"
    _long_name = "mean wave direction"
    _standard_name = "sea_surface_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmTo(WaveParameter):
    """Mean wave direction parameter (to direction).
    
    Represents the mean direction toward which waves are propagating.
    """
    name = "dirm"
    _long_name = "mean wave direction"
    _standard_name = "sea_surface_wave_to_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'


class Dirp(WaveParameter):
    """Peak wave direction parameter (from direction).
    
    Represents the direction from which the peak waves are coming.
    """
    name = "dirp"
    _long_name = "peak wave direction"
    _standard_name = (
        "sea_surface_wave_from_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _projection_type = 'lonlat'


class DirpTo(WaveParameter):
    """Peak wave direction parameter (to direction).
    
    Represents the direction toward which the peak waves are propagating.
    """
    name = "dirp"
    _long_name = "peak wave direction"
    _standard_name = (
        "sea_surface_wave_to_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirmSwell(WaveParameter):
    """Mean swell wave direction parameter (from direction).
    
    Represents the mean direction from which swell waves are coming.
    """
    name = "dirm_swell"
    _long_name = "mean swell direction"
    _standard_name = "sea_surface_swell_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmSwellTo(WaveParameter):
    """Mean swell wave direction parameter (to direction).
    
    Represents the mean direction toward which swell waves are propagating.
    """
    name = "dirm_swell"
    _long_name = "mean swell direction"
    _standard_name = [
        "sea_surface_swell_wave_to_direction",
        "direction_of_swell_wave_velocity",
    ]
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSwell(WaveParameter):
    """Peak swell wave direction parameter (from direction).
    
    Represents the direction from which the peak swell waves are coming.
    """
    name = "dirp_swell"
    _long_name = "peak swell direction"
    _standard_name = (
        "sea_surface_swell_wave_from_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSwellTo(WaveParameter):
    """Peak swell wave direction parameter (to direction).
    
    Represents the direction toward which the peak swell waves are propagating.
    """
    name = "dirp_swell"
    _long_name = "peak swell direction"
    _standard_name = (
        "sea_surface_swell_wave_to_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirmSwell1(WaveParameter):
    """Mean primary swell wave direction parameter (from direction).
    
    Represents the mean direction from which primary swell waves are coming.
    """
    name = "dirm_swell1"
    _long_name = "mean primary swell direction"
    _standard_name = "sea_surface_primary_swell_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmSwell1To(WaveParameter):
    """Mean primary swell wave direction parameter (to direction).
    
    Represents the mean direction toward which primary swell waves are propagating.
    """
    name = "dirm_swell1"
    _long_name = "mean primary swell direction"
    _standard_name = "sea_surface_primary_swell_wave_to_direction"

    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirpSwell1(WaveParameter):
    """Peak primary swell wave direction parameter (from direction).
    
    Represents the direction from which the peak primary swell waves are coming.
    """
    name = "dirp_swell1"
    _long_name = "peak primary swell direction"
    _standard_name = "sea_surface_primary_swell_wave_from_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSwell1To(WaveParameter):
    """Peak primary swell wave direction parameter (to direction).
    
    Represents the direction toward which the peak primary swell waves are propagating.
    """
    name = "dirp_swell1"
    _long_name = "peak primary swell direction"
    _standard_name = "sea_surface_primary_swell_wave_to_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirmSwell2(WaveParameter):
    """Mean secondary swell wave direction parameter (from direction).
    
    Represents the mean direction from which secondary swell waves are coming.
    """
    name = "dirm_swell2"
    _long_name = "mean secondary swell direction"
    _standard_name = "sea_surface_secondary_swell_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmSwell2To(WaveParameter):
    """Mean secondary swell wave direction parameter (to direction).
    
    Represents the mean direction toward which secondary swell waves are propagating.
    """
    name = "dirm_swell2"
    _long_name = "mean secondary swell direction"
    _standard_name = "sea_surface_secondary_swell_wave_to_direction"

    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirpSwell2(WaveParameter):
    """Peak secondary swell wave direction parameter (from direction).
    
    Represents the direction from which the peak secondary swell waves are coming.
    """
    name = "dirp_swell2"
    _long_name = "peak secondary swell direction"
    _standard_name = "sea_surface_secondary_swell_wave_from_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSwell2To(WaveParameter):
    """Peak secondary swell wave direction parameter (to direction).
    
    Represents the direction toward which the peak secondary swell waves are propagating.
    """
    name = "dirp_swell2"
    _long_name = "peak secondary swell direction"
    _standard_name = "sea_surface_secondary_swell_wave_to_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirmSwell3(WaveParameter):
    """Mean tertiary swell wave direction parameter (from direction).
    
    Represents the mean direction from which tertiary swell waves are coming.
    """
    name = "dirm_swell3"
    _long_name = "mean tertiary swell direction"
    _standard_name = "sea_surface_tertiary_swell_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmSwell3To(WaveParameter):
    """Mean tertiary swell wave direction parameter (to direction).
    
    Represents the mean direction toward which tertiary swell waves are propagating.
    """
    name = "dirm_swell3"
    _long_name = "mean tertiary swell direction"
    _standard_name = "sea_surface_tertiary_swell_wave_to_direction"

    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirpSwell3(WaveParameter):
    """Peak tertiary swell wave direction parameter (from direction).
    
    Represents the direction from which the peak tertiary swell waves are coming.
    """
    name = "dirp_swell3"
    _long_name = "peak tertiary swell direction"
    _standard_name = "sea_surface_tertiary_swell_wave_from_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _projection_type = 'lonlat'


class DirpSwell3To(WaveParameter):
    """Peak tertiary swell wave direction parameter (to direction).
    
    Represents the direction toward which the peak tertiary swell waves are propagating.
    """
    name = "dirp_swell3"
    _long_name = "peak tertiary swell direction"
    _standard_name = "sea_surface_tertiary_swell_wave_to_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'


class DirmSea(WaveParameter):
    """Mean wind sea wave direction parameter (from direction).
    
    Represents the mean direction from which wind-generated waves are coming.
    """
    name = "dirm_sea"
    _long_name = "mean wind sea direction"
    _standard_name = "sea_surface_wind_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmSeaTo(WaveParameter):
    """Mean wind sea wave direction parameter (to direction).
    
    Represents the mean direction toward which wind-generated waves are propagating.
    """
    name = "dirm_sea"
    _long_name = "mean wind sea direction"
    _standard_name = [
        "sea_surface_wind_wave_to_direction",
        "direction_of_wind_wave_velocity",
    ]
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSea(WaveParameter):
    """Peak wind sea wave direction parameter (from direction).
    
    Represents the direction from which the peak wind-generated waves are coming.
    """
    name = "dirp_sea"
    _long_name = "peak wind sea direction"
    _standard_name = (
        "sea_surface_wind_wave_from_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSeaTo(WaveParameter):
    """Peak wind sea wave direction parameter (to direction).
    
    Represents the direction toward which the peak wind-generated waves are propagating.
    """
    name = "dirp_sea"
    _long_name = "peak wind sea direction"
    _standard_name = (
        "sea_surface_wind_wave_to_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'