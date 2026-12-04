Wave Parameters
===============

Overview
--------

**Module Location:** ``geo_parameters.wave``

This module contains 96 parameters for describing ocean waves, including wave height, period, frequency, direction, and spectral characteristics. Parameters are organized into logical families showing their relationships.

Using Parameter Families
~~~~~~~~~~~~~~~~~~~~~~~~

Wave parameters often come in related groups. Use ``my_family()`` to discover relationships:

.. code-block:: python

   import geo_parameters as gp
   
   # Period-frequency relationship
   tp = gp.wave.Tp
   family = tp.my_family()
   # {'period': Tp, 'frequency': Fp, 'angular_frequency': Wp}
   
   # Direction variants
   dirm = gp.wave.Dirm
   opposite = dirm.my_family('opposite_direction')  # DirmTo


Complete Parameter Reference
-----------------------------

.. _Dirm:

Dirm
~~~~

**Standard Name:** ``sea_surface_wave_from_direction``

**Long Name:** ``mean wave direction``

**Default Short Name:** ``dirm``

**Units:** deg

**Directional Convention:** from

**Role in Family:** direction

**Family Members:**

- :ref:`DirmTo` (opposite_direction)

.. _DirmSea:

DirmSea
~~~~~~~

**Standard Name:** ``sea_surface_wind_wave_from_direction``

**Long Name:** ``mean wind sea direction``

**Default Short Name:** ``dirm_sea``

**Units:** deg

**Directional Convention:** from

**Role in Family:** direction

**Family Members:**

- :ref:`DirmSeaTo` (opposite_direction)

.. _DirmSeaTo:

DirmSeaTo
~~~~~~~~~

**Standard Name:** ``sea_surface_wind_wave_to_direction``

**Long Name:** ``mean wind sea direction``

**Default Short Name:** ``dirm_sea``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`DirmSea` (direction)

.. _DirmSwell:

DirmSwell
~~~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_from_direction``

**Long Name:** ``mean swell direction``

**Default Short Name:** ``dirm_swell``

**Units:** deg

**Directional Convention:** from

**Role in Family:** direction

**Family Members:**

- :ref:`DirmSwellTo` (opposite_direction)

.. _DirmSwell1:

DirmSwell1
~~~~~~~~~~

**Standard Name:** ``sea_surface_primary_swell_wave_from_direction``

**Long Name:** ``mean primary swell direction``

**Default Short Name:** ``dirm_swell1``

**Units:** deg

**Directional Convention:** from

**Role in Family:** direction

**Family Members:**

- :ref:`DirmSwell1To` (opposite_direction)

.. _DirmSwell1To:

DirmSwell1To
~~~~~~~~~~~~

**Standard Name:** ``sea_surface_primary_swell_wave_to_direction``

**Long Name:** ``mean primary swell direction``

**Default Short Name:** ``dirm_swell1``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`DirmSwell1` (direction)

.. _DirmSwell2:

DirmSwell2
~~~~~~~~~~

**Standard Name:** ``sea_surface_secondary_swell_wave_from_direction``

**Long Name:** ``mean secondary swell direction``

**Default Short Name:** ``dirm_swell2``

**Units:** deg

**Directional Convention:** from

**Role in Family:** direction

**Family Members:**

- :ref:`DirmSwell2To` (opposite_direction)

.. _DirmSwell2To:

DirmSwell2To
~~~~~~~~~~~~

**Standard Name:** ``sea_surface_secondary_swell_wave_to_direction``

**Long Name:** ``mean secondary swell direction``

**Default Short Name:** ``dirm_swell2``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`DirmSwell2` (direction)

.. _DirmSwell3:

DirmSwell3
~~~~~~~~~~

**Standard Name:** ``sea_surface_tertiary_swell_wave_from_direction``

**Long Name:** ``mean tertiary swell direction``

**Default Short Name:** ``dirm_swell3``

**Units:** deg

**Directional Convention:** from

**Role in Family:** direction

**Family Members:**

- :ref:`DirmSwell3To` (opposite_direction)

.. _DirmSwell3To:

DirmSwell3To
~~~~~~~~~~~~

**Standard Name:** ``sea_surface_tertiary_swell_wave_to_direction``

**Long Name:** ``mean tertiary swell direction``

**Default Short Name:** ``dirm_swell3``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`DirmSwell3` (direction)

.. _DirmSwellTo:

DirmSwellTo
~~~~~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_to_direction``

**Long Name:** ``mean swell direction``

**Default Short Name:** ``dirm_swell``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`DirmSwell` (direction)

.. _DirmTo:

DirmTo
~~~~~~

**Standard Name:** ``sea_surface_wave_to_direction``

**Long Name:** ``mean wave direction``

**Default Short Name:** ``dirm``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`Dirm` (direction)

.. _Dirp:

Dirp
~~~~

**Standard Name:** ``sea_surface_wave_from_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave direction``

**Default Short Name:** ``dirp``

**Units:** deg

**Directional Convention:** from

**Role in Family:** direction

**Family Members:**

- :ref:`DirpTo` (opposite_direction)

.. _DirpSeaTo:

DirpSeaTo
~~~~~~~~~

**Standard Name:** ``sea_surface_wind_wave_to_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak wind sea direction``

**Default Short Name:** ``dirp_sea``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- `DirpSea <#dirpsea>`_ (direction)

.. _DirpSwell1To:

DirpSwell1To
~~~~~~~~~~~~

**Standard Name:** ``sea_surface_primary_swell_wave_to_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak primary swell direction``

**Default Short Name:** ``dirp_swell1``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- `DirpSwell1 <#dirpswell1>`_ (direction)

.. _DirpSwell2To:

DirpSwell2To
~~~~~~~~~~~~

**Standard Name:** ``sea_surface_secondary_swell_wave_to_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak secondary swell direction``

**Default Short Name:** ``dirp_swell2``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- `DirpSwell2 <#dirpswell2>`_ (direction)

.. _DirpSwell3To:

DirpSwell3To
~~~~~~~~~~~~

**Standard Name:** ``sea_surface_tertiary_swell_wave_to_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak tertiary swell direction``

**Default Short Name:** ``dirp_swell3``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- `DirpSwell3 <#dirpswell3>`_ (direction)

.. _DirpSwellTo:

DirpSwellTo
~~~~~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_to_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak swell direction``

**Default Short Name:** ``dirp_swell``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- `DirpSwell <#dirpswell>`_ (direction)

.. _DirpTo:

DirpTo
~~~~~~

**Standard Name:** ``sea_surface_wave_to_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave direction``

**Default Short Name:** ``dirp``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`Dirp` (direction)

.. _Dirs:

Dirs
~~~~

**Standard Name:** ``wave_direction``

**Long Name:** ``wave direction``

**Default Short Name:** ``dirs``

**Units:** deg


**Role in Family:** direction

**Family Members:**

- :ref:`DirsTo` (opposite_direction)

.. _DirsFrom:

DirsFrom
~~~~~~~~

**Standard Name:** ``wave_from_direction``

**Long Name:** ``wave from-direction``

**Default Short Name:** ``dirs``

**Units:** deg

**Directional Convention:** from

.. _DirsTo:

DirsTo
~~~~~~

**Standard Name:** ``wave_to_direction``

**Long Name:** ``wave to-direction``

**Default Short Name:** ``dirs``

**Units:** deg

**Directional Convention:** to

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`Dirs` (direction)

.. _EastStokes:

EastStokes
~~~~~~~~~~

**Standard Name:** ``sea_surface_wave_stokes_drift_eastward_velocity``

**Long Name:** ``stokes east-component``

**Default Short Name:** ``x_stokes``

**Units:** m/s

**Role in Family:** east

**Family Members:**

- :ref:`XStokes` (x)
- :ref:`YStokes` (y)
- :ref:`NorthStokes` (north)
- :ref:`Stokes` (magnitude)
- :ref:`StokesDir` (direction)
- :ref:`StokesDirFrom` (opposite_direction)

Efth_max
~~~~~~~~

**Standard Name:** ``sea_surface_wave_energy_at_variance_spectral_density_maximum``

**Long Name:** ``maximum of directional spectral density``

**Default Short Name:** ``efth_max``

**Units:** m**2/Hz/rad

.. _EtaMax:

EtaMax
~~~~~~

**Standard Name:** ``sea_surface_wave_maximum_crest_height``

**Long Name:** ``maximum crest height``

**Default Short Name:** ``eta_max``

**Units:** m

.. _Fm:

Fm
~~

**Standard Name:** ``sea_surface_wave_mean_frequency``

**Long Name:** ``mean wave frequency``

**Default Short Name:** ``fm``

**Units:** Hz

**Role in Family:** frequency

**Family Members:**

- :ref:`Tm01` (period)
- :ref:`Wm` (angular_frequency)

.. _FmSea:

FmSea
~~~~~

**Standard Name:** ``sea_surface_wind_wave_wave_frequency``

**Long Name:** ``mean wave frequency of wind sea``

**Default Short Name:** ``fm_sea``

**Units:** Hz

**Role in Family:** frequency

**Family Members:**

- :ref:`Tm01Sea` (period)
- :ref:`WmSea` (angular_frequency)

.. _FmSwell:

FmSwell
~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_frequency``

**Long Name:** ``mean wave frequency of swell``

**Default Short Name:** ``fm_swell``

**Units:** Hz

**Role in Family:** frequency

**Family Members:**

- :ref:`Tm01Swell` (period)
- :ref:`WmSwell` (angular_frequency)

.. _FmSwell1:

FmSwell1
~~~~~~~~

**Standard Name:** ``sea_surface_primary_swell_wave_frequency``

**Long Name:** ``mean wave frequency of primary swell``

**Default Short Name:** ``fm_swell1``

**Units:** Hz

.. _FmSwell2:

FmSwell2
~~~~~~~~

**Standard Name:** ``sea_surface_secondary_swell_wave_frequency``

**Long Name:** ``mean wave frequency of secondary swell``

**Default Short Name:** ``fm_swell2``

**Units:** Hz

.. _FmSwell3:

FmSwell3
~~~~~~~~

**Standard Name:** ``sea_surface_tertiary_swell_wave_frequency``

**Long Name:** ``mean wave frequency of tertiary swell``

**Default Short Name:** ``fm_swell3``

**Units:** Hz

.. _Fp:

Fp
~~

**Standard Name:** ``sea_surface_wave_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave frequency``

**Default Short Name:** ``fp``

**Units:** Hz

**Role in Family:** frequency

**Family Members:**

- :ref:`Tp` (period)
- :ref:`Wp` (angular_frequency)

.. _FpSea:

FpSea
~~~~~

**Standard Name:** ``sea_surface_wind_wave_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave frequency of wind sea``

**Default Short Name:** ``fp_sea``

**Units:** Hz

**Role in Family:** frequency

**Family Members:**

- :ref:`TpSea` (period)
- :ref:`WpSea` (angular_frequency)

.. _FpSwell:

FpSwell
~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave frequency of swell``

**Default Short Name:** ``fp_swell``

**Units:** Hz

**Role in Family:** frequency

**Family Members:**

- :ref:`TpSwell` (period)
- :ref:`WpSwell` (angular_frequency)

.. _FpSwell1:

FpSwell1
~~~~~~~~

**Standard Name:** ``sea_surface_primary_swell_wave_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave frequency of primary swell``

**Default Short Name:** ``fp_swell1``

**Units:** Hz

**Role in Family:** frequency

**Family Members:**

- :ref:`TpSwell1` (period)
- :ref:`WpSwell1` (angular_frequency)

.. _FpSwell2:

FpSwell2
~~~~~~~~

**Standard Name:** ``sea_surface_secondary_swell_wave_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave frequency of secondary swell``

**Default Short Name:** ``fp_swell2``

**Units:** Hz

**Role in Family:** frequency

**Family Members:**

- :ref:`TpSwell2` (period)
- :ref:`WpSwell2` (angular_frequency)

.. _FpSwell3:

FpSwell3
~~~~~~~~

**Standard Name:** ``sea_surface_tertiary_swell_wave_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave frequency of tertiary swell``

**Default Short Name:** ``fp_swell3``

**Units:** Hz

**Role in Family:** frequency

**Family Members:**

- :ref:`TpSwell3` (period)
- :ref:`WpSwell3` (angular_frequency)

.. _Freq:

Freq
~~~~

**Standard Name:** ``wave_frequency``

**Long Name:** ``frequency``

**Default Short Name:** ``freq``

**Units:** Hz

.. _Hmax:

Hmax
~~~~

**Standard Name:** ``sea_surface_wave_maximum_height``

**Long Name:** ``maximum wave height``

**Default Short Name:** ``hmax``

**Units:** m

.. _Hs:

Hs
~~

**Standard Name:** ``sea_surface_wave_significant_height``

**Long Name:** ``significant wave height``

**Default Short Name:** ``hs``

**Units:** m

.. _Hs110:

Hs110
~~~~~

**Standard Name:** ``sea_surface_wave_mean_height_of_highest_tenth``

**Long Name:** ``highest tenth wave height``

**Default Short Name:** ``hs_110``

**Units:** m

.. _HsIG:

HsIG
~~~~

**Standard Name:** ``sea_surface_infragravity_wave_significant_height``

**Long Name:** ``significant infragravity wave height``

**Default Short Name:** ``hs_ig``

**Units:** m

.. _HsSea:

HsSea
~~~~~

**Standard Name:** ``sea_surface_wind_wave_significant_height``

**Long Name:** ``significant wind sea height``

**Default Short Name:** ``hs_sea``

**Units:** m

.. _HsSwell:

HsSwell
~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_significant_height``

**Long Name:** ``significant swell height``

**Default Short Name:** ``hs_swell``

**Units:** m

.. _HsSwell1:

HsSwell1
~~~~~~~~

**Standard Name:** ``sea_surface_primary_swell_wave_significant_height``

**Long Name:** ``significant primary swell height``

**Default Short Name:** ``hs_swell1``

**Units:** m

.. _HsSwell2:

HsSwell2
~~~~~~~~

**Standard Name:** ``sea_surface_secondary_swell_wave_significant_height``

**Long Name:** ``significant secondary swell height``

**Default Short Name:** ``hs_swell2``

**Units:** m

.. _HsSwell3:

HsSwell3
~~~~~~~~

**Standard Name:** ``sea_surface_tertiary_swell_wave_significant_height``

**Long Name:** ``significant tertiary swell height``

**Default Short Name:** ``hs_swell3``

**Units:** m

.. _Km:

Km
~~

**Standard Name:** ``sea_surface_wave_mean_wavenumber_from_variance_spectral_density_first_wavenumber_moment``

**Long Name:** ``mean wavenumber``

**Default Short Name:** ``km``

**Units:** rad/m

Lm_10
~~~~~

**Standard Name:** ``sea_surface_wave_mean_wavelength_from_variance_spectral_density_inverse_wavenumber_moment``

**Long Name:** ``inverse moment mean wavelength``

**Default Short Name:** ``lm_10``

**Units:** m

.. _M0:

M0
~~

**Standard Name:** ``sea_surface_zeroth_wave_moment``

**Long Name:** ``zeroth wave moment``

**Default Short Name:** ``m0``

**Units:** m**2

.. _M1:

M1
~~

**Standard Name:** ``sea_surface_first_wave_moment``

**Long Name:** ``first wave moment``

**Default Short Name:** ``m1``

**Units:** m**2/s

.. _M2:

M2
~~

**Standard Name:** ``sea_surface_second_wave_moment``

**Long Name:** ``second wave moment``

**Default Short Name:** ``m2``

**Units:** m**2/s**2

.. _M3:

M3
~~

**Standard Name:** ``sea_surface_thirds_wave_moment``

**Long Name:** ``third wave moment``

**Default Short Name:** ``m3``

**Units:** m**2/s**3

.. _M4:

M4
~~

**Standard Name:** ``sea_surface_fourth_wave_moment``

**Long Name:** ``fourth wave moment``

**Default Short Name:** ``m4``

**Units:** m**2/s**4

.. _M5:

M5
~~

**Standard Name:** ``sea_surface_fifth_wave_moment``

**Long Name:** ``fifth wave moment``

**Default Short Name:** ``m5``

**Units:** m**2/s**5

M_1
~~~

**Standard Name:** ``sea_surface_first_inverse_wave_moment``

**Long Name:** ``first inverse wave moment``

**Default Short Name:** ``m_1``

**Units:** m**2*s

.. _NorthStokes:

NorthStokes
~~~~~~~~~~~

**Standard Name:** ``sea_surface_wave_stokes_drift_northward_velocity``

**Long Name:** ``stokes north-component``

**Default Short Name:** ``y_stokes``

**Units:** m/s

**Role in Family:** north

**Family Members:**

- :ref:`XStokes` (x)
- :ref:`YStokes` (y)
- :ref:`EastStokes` (east)
- :ref:`Stokes` (magnitude)
- :ref:`StokesDir` (direction)
- :ref:`StokesDirFrom` (opposite_direction)

.. _Qv:

Qv
~~

**Standard Name:** ``sea_surface_wave_variance_spectral_density``

**Long Name:** ``spectral density``

**Default Short Name:** ``qv``

**Units:** m**3*s

.. _Qvth:

Qvth
~~~~

**Standard Name:** ``sea_surface_wave_directional_variance_spectral_density``

**Long Name:** ``directional spectral density``

**Default Short Name:** ``qvth``

**Units:** m**3*s/rad


.. _Spr:

Spr
~~~

**Standard Name:** ``sea_surface_wave_directional_spread``

**Long Name:** ``wave directional spread``

**Default Short Name:** ``spr``

**Units:** deg


.. _SprP:

SprP
~~~~

**Standard Name:** ``sea_surface_wave_directional_spread_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave directional spread``

**Default Short Name:** ``sprp``

**Units:** deg


.. _SprPSea:

SprPSea
~~~~~~~

**Standard Name:** ``sea_surface_wind_wave_from_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak wind sea directional spread``

**Default Short Name:** ``sprp_sea``

**Units:** deg

**Directional Convention:** from

.. _SprPSwell:

SprPSwell
~~~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_from_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak swell directional spread``

**Default Short Name:** ``sprp_swell``

**Units:** deg

**Directional Convention:** from

.. _SprPSwell1:

SprPSwell1
~~~~~~~~~~

**Standard Name:** ``sea_surface_primary_swell_wave_from_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak primary swell directional spread``

**Default Short Name:** ``sprp_swell1``

**Units:** deg

**Directional Convention:** from

.. _SprPSwell2:

SprPSwell2
~~~~~~~~~~

**Standard Name:** ``sea_surface_secondary_swell_wave_from_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak secondary swell directional spread``

**Default Short Name:** ``sprp_swell2``

**Units:** deg

**Directional Convention:** from

.. _SprPSwell3:

SprPSwell3
~~~~~~~~~~

**Standard Name:** ``sea_surface_tertiary_swell_wave_from_direction_at_variance_spectral_density_maximum``

**Long Name:** ``peak tertiary swell directional spread``

**Default Short Name:** ``sprp_swell3``

**Units:** deg

**Directional Convention:** from

.. _SprSea:

SprSea
~~~~~~

**Standard Name:** ``sea_surface_wind_wave_directional_spread``

**Long Name:** ``wind sea directional spread``

**Default Short Name:** ``spr_sea``

**Units:** deg


.. _SprSwell:

SprSwell
~~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_directional_spread``

**Long Name:** ``swell directional spread``

**Default Short Name:** ``spr_swell``

**Units:** deg


.. _SprSwell1:

SprSwell1
~~~~~~~~~

**Standard Name:** ``sea_surface_primary_swell_wave_directional_spread``

**Long Name:** ``primary swell directional spread``

**Default Short Name:** ``spr_swell1``

**Units:** deg


.. _SprSwell2:

SprSwell2
~~~~~~~~~

**Standard Name:** ``sea_surface_scondary_swell_wave_directional_spread``

**Long Name:** ``secondary swell directional spread``

**Default Short Name:** ``spr_swell2``

**Units:** deg


.. _SprSwell3:

SprSwell3
~~~~~~~~~

**Standard Name:** ``sea_surface_tertiary_swell_wave_directional_spread``

**Long Name:** ``tertiary swell directional spread``

**Default Short Name:** ``spr_swell3``

**Units:** deg


.. _Stokes:

Stokes
~~~~~~

**Standard Name:** ``sea_surface_wave_stokes_drift_speed``

**Long Name:** ``stokes drift``

**Default Short Name:** ``stokes``

**Units:** m/s

**Role in Family:** magnitude

**Family Members:**

- :ref:`XStokes` (x)
- :ref:`YStokes` (y)
- :ref:`EastStokes` (east)
- :ref:`NorthStokes` (north)
- :ref:`StokesDir` (direction)
- :ref:`StokesDirFrom` (opposite_direction)

.. _StokesDir:

StokesDir
~~~~~~~~~

**Standard Name:** ``sea_surface_wave_stokes_drift_to_direction``

**Long Name:** ``stokes to-direction``

**Default Short Name:** ``stokes_dir``

**Units:** deg

**Directional Convention:** to

**Role in Family:** direction

**Family Members:**

- :ref:`XStokes` (x)
- :ref:`YStokes` (y)
- :ref:`EastStokes` (east)
- :ref:`NorthStokes` (north)
- :ref:`Stokes` (magnitude)
- :ref:`StokesDirFrom` (opposite_direction)

.. _StokesDirFrom:

StokesDirFrom
~~~~~~~~~~~~~

**Standard Name:** ``sea_surface_wave_stokes_drift_from_direction``

**Long Name:** ``stokes from-direction``

**Default Short Name:** ``stokes_dir``

**Units:** deg

**Directional Convention:** from

**Role in Family:** opposite_direction

**Family Members:**

- :ref:`XStokes` (x)
- :ref:`YStokes` (y)
- :ref:`EastStokes` (east)
- :ref:`NorthStokes` (north)
- :ref:`Stokes` (magnitude)
- :ref:`StokesDir` (direction)

.. _T110:

T110
~~~~

**Standard Name:** ``sea_surface_wave_mean_period_of_highest_tenth``

**Long Name:** ``highest tenth wave period``

**Default Short Name:** ``t110``

**Units:** s

.. _T13:

T13
~~~

**Standard Name:** ``sea_surface_wave_significant_period``

**Long Name:** ``significant wave period``

**Default Short Name:** ``t13``

**Units:** s

.. _Tm01:

Tm01
~~~~

**Standard Name:** ``sea_surface_wave_mean_period_from_variance_spectral_density_first_frequency_moment``

**Long Name:** ``first moment mean wave period``

**Default Short Name:** ``tm01``

**Units:** s

**Role in Family:** period

**Family Members:**

- :ref:`Fm` (frequency)
- :ref:`Wm` (angular_frequency)

.. _Tm01Sea:

Tm01Sea
~~~~~~~

**Standard Name:** ``sea_surface_wind_wave_mean_period_from_variance_spectral_density_first_frequency_moment``

**Long Name:** ``first moment mean wave period of wind sea``

**Default Short Name:** ``tm01_sea``

**Units:** s

**Role in Family:** period

**Family Members:**

- :ref:`FmSea` (frequency)
- :ref:`WmSea` (angular_frequency)

.. _Tm01Swell:

Tm01Swell
~~~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_mean_period_from_variance_spectral_density_first_frequency_moment``

**Long Name:** ``first moment mean wave period of swell``

**Default Short Name:** ``tm01_swell``

**Units:** s

**Role in Family:** period

**Family Members:**

- :ref:`FmSwell` (frequency)
- :ref:`WmSwell` (angular_frequency)

.. _Tm02:

Tm02
~~~~

**Standard Name:** ``sea_surface_wave_mean_period_from_variance_spectral_density_second_frequency_moment``

**Long Name:** ``second moment mean wave period``

**Default Short Name:** ``tm02``

**Units:** s

.. _Tm02Sea:

Tm02Sea
~~~~~~~

**Standard Name:** ``sea_surface_wind_wave_mean_period_from_variance_spectral_density_second_frequency_moment``

**Long Name:** ``second moment mean wave period of wind sea``

**Default Short Name:** ``tm02_sea``

**Units:** s

.. _Tm02Swell:

Tm02Swell
~~~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_mean_period_from_variance_spectral_density_second_frequency_moment``

**Long Name:** ``second moment mean wave period of swell``

**Default Short Name:** ``tm02_swell``

**Units:** s

Tm_10
~~~~~

**Standard Name:** ``sea_surface_wave_mean_period_from_variance_spectral_density_inverse_frequency_moment``

**Long Name:** ``inverse moment mean wave period``

**Default Short Name:** ``tm_10``

**Units:** s

Tm_10Sea
~~~~~~~~

**Standard Name:** ``sea_surface_wind_wave_mean_period_from_variance_spectral_density_inverse_frequency_moment``

**Long Name:** ``inverse moment mean wave period of wind sea``

**Default Short Name:** ``tm_10_sea``

**Units:** s

Tm_10Swell
~~~~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_mean_period_from_variance_spectral_density_inverse_frequency_moment``

**Long Name:** ``inverse moment mean wave period of swell``

**Default Short Name:** ``tm_10_swell``

**Units:** s

.. _Tp:

Tp
~~

**Standard Name:** ``sea_surface_wave_period_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave period``

**Default Short Name:** ``tp``

**Units:** s

**Role in Family:** period

**Family Members:**

- :ref:`Fp` (frequency)
- :ref:`Wp` (angular_frequency)

.. _TpSea:

TpSea
~~~~~

**Standard Name:** ``sea_surface_wind_wave_period_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave period of wind sea``

**Default Short Name:** ``tp_sea``

**Units:** s

**Role in Family:** period

**Family Members:**

- :ref:`FpSea` (frequency)
- :ref:`WpSea` (angular_frequency)

.. _TpSwell:

TpSwell
~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_period_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave period of swell``

**Default Short Name:** ``tp_swell``

**Units:** s

**Role in Family:** period

**Family Members:**

- :ref:`FpSwell` (frequency)
- :ref:`WpSwell` (angular_frequency)

.. _TpSwell1:

TpSwell1
~~~~~~~~

**Standard Name:** ``sea_surface_primary_swell_wave_period_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave period of primary swell``

**Default Short Name:** ``tp_swell1``

**Units:** s

**Role in Family:** period

**Family Members:**

- :ref:`FpSwell1` (frequency)
- :ref:`WpSwell1` (angular_frequency)

.. _TpSwell2:

TpSwell2
~~~~~~~~

**Standard Name:** ``sea_surface_secondary_swell_wave_period_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave period of secondary swell``

**Default Short Name:** ``tp_swell2``

**Units:** s

**Role in Family:** period

**Family Members:**

- :ref:`FpSwell2` (frequency)
- :ref:`WpSwell2` (angular_frequency)

.. _TpSwell3:

TpSwell3
~~~~~~~~

**Standard Name:** ``sea_surface_tertiary_swell_wave_period_at_variance_spectral_density_maximum``

**Long Name:** ``peak wave period of tertiary swell``

**Default Short Name:** ``tp_swell3``

**Units:** s

**Role in Family:** period

**Family Members:**

- :ref:`FpSwell3` (frequency)
- :ref:`WpSwell3` (angular_frequency)

.. _Tz:

Tz
~~

**Standard Name:** ``sea_surface_wave_mean_period``

**Long Name:** ``zero-upcrossing period``

**Default Short Name:** ``tz``

**Units:** s

.. _Wm:

Wm
~~

**Standard Name:** ``sea_surface_angular_wave_mean_frequency``

**Long Name:** ``mean angular wave frequency``

**Default Short Name:** ``wm``

**Units:** rad/s

**Role in Family:** angular_frequency

**Family Members:**

- :ref:`Tm01` (period)
- :ref:`Fm` (frequency)

.. _Wp:

Wp
~~

**Standard Name:** ``sea_surface_angular_wave_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak angular wave frequency``

**Default Short Name:** ``wp``

**Units:** rad/s

**Role in Family:** angular_frequency

**Family Members:**

- :ref:`Tp` (period)
- :ref:`Fp` (frequency)

.. _WpSea:

WpSea
~~~~~

**Standard Name:** ``sea_surface_wind_wave_angular_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak angular wave frequency of wind sea``

**Default Short Name:** ``wp_sea``

**Units:** rad/s

**Role in Family:** angular_frequency

**Family Members:**

- :ref:`TpSea` (period)
- :ref:`FpSea` (frequency)

.. _WpSwell:

WpSwell
~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_angular_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak angular wave frequency of swell``

**Default Short Name:** ``wp_swell``

**Units:** rad/s

**Role in Family:** angular_frequency

**Family Members:**

- :ref:`TpSwell` (period)
- :ref:`FpSwell` (frequency)

.. _WpSwell1:

WpSwell1
~~~~~~~~

**Standard Name:** ``sea_surface_primary_swell_wave_angular_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak angular wave frequency of primary swell``

**Default Short Name:** ``wp_swell1``

**Units:** rad/s

**Role in Family:** angular_frequency

**Family Members:**

- :ref:`TpSwell1` (period)
- :ref:`FpSwell1` (frequency)

.. _WpSwell2:

WpSwell2
~~~~~~~~

**Standard Name:** ``sea_surface_secondary_swell_wave_angular_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak angular wave frequency of secondary swell``

**Default Short Name:** ``wp_swell2``

**Units:** rad/s

**Role in Family:** angular_frequency

**Family Members:**

- :ref:`TpSwell2` (period)
- :ref:`FpSwell2` (frequency)

.. _WpSwell3:

WpSwell3
~~~~~~~~

**Standard Name:** ``sea_surface_tertiary_swell_wave_angular_frequency_at_variance_spectral_density_maximum``

**Long Name:** ``peak angular wave frequency of tertiary swell``

**Default Short Name:** ``wp_swell3``

**Units:** rad/s

**Role in Family:** angular_frequency

**Family Members:**

- :ref:`TpSwell3` (period)
- :ref:`FpSwell3` (frequency)

.. _WmSwell:

WmSwell
~~~~~~~

**Standard Name:** ``sea_surface_swell_wave_mean_angular_frequency``

**Long Name:** ``mean angular wave frequency of swell``

**Default Short Name:** ``wm_swell``

**Units:** rad/s

**Role in Family:** angular_frequency

**Family Members:**

- :ref:`Tm01Swell` (period)
- :ref:`FmSwell` (frequency)

.. _WmSea:

WmSea
~~~~~

**Standard Name:** ``sea_surface_wind_wave_mean_angular_frequency``

**Long Name:** ``mean angular wave frequency of wind sea``

**Default Short Name:** ``wm_sea``

**Units:** rad/s

**Role in Family:** angular_frequency

**Family Members:**

- :ref:`Tm01Sea` (period)
- :ref:`FmSea` (frequency)

.. _XStokes:

XStokes
~~~~~~~

**Standard Name:** ``sea_surface_wave_stokes_drift_x_velocity``

**Long Name:** ``stokes x-component``

**Default Short Name:** ``x_stokes``

**Units:** m/s

**Role in Family:** x

**Family Members:**

- :ref:`YStokes` (y)
- :ref:`EastStokes` (east)
- :ref:`NorthStokes` (north)
- :ref:`Stokes` (magnitude)
- :ref:`StokesDir` (direction)
- :ref:`StokesDirFrom` (opposite_direction)

.. _YStokes:

YStokes
~~~~~~~

**Standard Name:** ``sea_surface_wave_stokes_drift_y_velocity``

**Long Name:** ``stokes y-component``

**Default Short Name:** ``y_stokes``

**Units:** m/s

**Role in Family:** y

**Family Members:**

- :ref:`XStokes` (x)
- :ref:`EastStokes` (east)
- :ref:`NorthStokes` (north)
- :ref:`Stokes` (magnitude)
- :ref:`StokesDir` (direction)
- :ref:`StokesDirFrom` (opposite_direction)
