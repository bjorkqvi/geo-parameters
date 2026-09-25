import xarray as xr
import geo_parameters as gp
from pathlib import Path

def test_find_first():
    current_dir = Path(__file__).parent
    file_path = current_dir / 'meps_wind_only_small_area.nc'
    ds = xr.open_dataset(file_path)

    assert gp.wave.Hs.find_me_in_ds(ds, return_first=True) == "hs"


def test_find_all():
    current_dir = Path(__file__).parent
    file_path = current_dir / 'ds_with_2_hs_variables.nc'
    ds = xr.open_dataset(file_path)
    assert gp.wave.Hs.find_me_in_ds(ds) == ["hs", "h13"]


def test_lon():
    current_dir = Path(__file__).parent
    file_path = current_dir / 'ds_with_2_hs_variables.nc'
    ds = xr.open_dataset(file_path)
    ds["lon"] = ds.lon.assign_attrs(standard_name="longitude")
    assert gp.grid.Lon.find_me_in_ds(ds, return_first=True) == "lon"


def test_empty():
    current_dir = Path(__file__).parent
    file_path = current_dir / 'ds_with_2_hs_variables.nc'
    ds = xr.open_dataset(file_path)
    assert gp.grid.Lon.find_me_in_ds(ds, return_first=True) is None
    assert gp.grid.Lon.find_me_in_ds(ds) == []
