from .wave import WaveParameter

class Dirm(WaveParameter):
    name = "dirm"
    _long_name = "mean wave direction"
    _standard_name = "sea_surface_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmTo(WaveParameter):
    name = "dirm"
    _long_name = "mean wave direction"
    _standard_name = "sea_surface_wave_to_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'


class Dirp(WaveParameter):
    name = "dirp"
    _long_name = "peak wave direction"
    _standard_name = (
        "sea_surface_wave_from_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _projection_type = 'lonlat'


class DirpTo(WaveParameter):
    name = "dirp"
    _long_name = "peak wave direction"
    _standard_name = (
        "sea_surface_wave_to_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirmSwell(WaveParameter):
    name = "dirm_swell"
    _long_name = "mean swell direction"
    _standard_name = "sea_surface_swell_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmSwellTo(WaveParameter):
    name = "dirm_swell"
    _long_name = "mean swell direction"
    _standard_name = [
        "sea_surface_swell_wave_to_direction",
        "direction_of_swell_wave_velocity",
    ]
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSwell(WaveParameter):
    name = "dirp_swell"
    _long_name = "peak swell direction"
    _standard_name = (
        "sea_surface_swell_wave_from_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSwellTo(WaveParameter):
    name = "dirp_swell"
    _long_name = "peak swell direction"
    _standard_name = (
        "sea_surface_swell_wave_to_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirmSwell1(WaveParameter):
    name = "dirm_swell1"
    _long_name = "mean primary swell direction"
    _standard_name = "sea_surface_primary_swell_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmSwell1To(WaveParameter):
    name = "dirm_swell1"
    _long_name = "mean primary swell direction"
    _standard_name = "sea_surface_primary_swell_wave_to_direction"

    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirpSwell1(WaveParameter):
    name = "dirp_swell1"
    _long_name = "peak primary swell direction"
    _standard_name = "sea_surface_primary_swell_wave_from_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSwell1To(WaveParameter):
    name = "dirp_swell1"
    _long_name = "peak primary swell direction"
    _standard_name = "sea_surface_primary_swell_wave_to_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirmSwell2(WaveParameter):
    name = "dirm_swell2"
    _long_name = "mean secondary swell direction"
    _standard_name = "sea_surface_secondary_swell_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmSwell2To(WaveParameter):
    name = "dirm_swell2"
    _long_name = "mean secondary swell direction"
    _standard_name = "sea_surface_secondary_swell_wave_to_direction"

    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirpSwell2(WaveParameter):
    name = "dirp_swell2"
    _long_name = "peak secondary swell direction"
    _standard_name = "sea_surface_secondary_swell_wave_from_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSwell2To(WaveParameter):
    name = "dirp_swell2"
    _long_name = "peak secondary swell direction"
    _standard_name = "sea_surface_secondary_swell_wave_to_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirmSwell3(WaveParameter):
    name = "dirm_swell3"
    _long_name = "mean tertiary swell direction"
    _standard_name = "sea_surface_tertiary_swell_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmSwell3To(WaveParameter):
    name = "dirm_swell3"
    _long_name = "mean tertiary swell direction"
    _standard_name = "sea_surface_tertiary_swell_wave_to_direction"

    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'

class DirpSwell3(WaveParameter):
    name = "dirp_swell3"
    _long_name = "peak tertiary swell direction"
    _standard_name = "sea_surface_tertiary_swell_wave_from_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _projection_type = 'lonlat'


class DirpSwell3To(WaveParameter):
    name = "dirp_swell3"
    _long_name = "peak tertiary swell direction"
    _standard_name = "sea_surface_tertiary_swell_wave_to_direction_at_variance_spectral_density_maximum"
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'


class DirmSea(WaveParameter):
    name = "dirm_sea"
    _long_name = "mean wind sea direction"
    _standard_name = "sea_surface_wind_wave_from_direction"
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirmSeaTo(WaveParameter):
    name = "dirm_sea"
    _long_name = "mean wind sea direction"
    _standard_name = [
        "sea_surface_wind_wave_to_direction",
        "direction_of_wind_wave_velocity",
    ]
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSea(WaveParameter):
    name = "dirp_sea"
    _long_name = "peak wind sea direction"
    _standard_name = (
        "sea_surface_wind_wave_from_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _projection_type = 'lonlat'

class DirpSeaTo(WaveParameter):
    name = "dirp_sea"
    _long_name = "peak wind sea direction"
    _standard_name = (
        "sea_surface_wind_wave_to_direction_at_variance_spectral_density_maximum"
    )
    _unit = 'deg'
    _cf = False
    _projection_type = 'lonlat'