import geo_parameters as gp


def test_grid():
    assert gp.grid.Lon.projection_type() == "lonlat"
    assert gp.grid.Lat.projection_type() == "lonlat"
    assert gp.grid.X.projection_type() == "xy"
    assert gp.grid.Y.projection_type() == "xy"

def test_wave():
    assert gp.wave.Dirp.projection_type() == "lonlat"
    assert gp.wave.XStokes.projection_type() == "xy"
    assert gp.wave.NorthStokes.projection_type() == "lonlat"
    assert gp.wave.Hs.projection_type() is None

def test_wind():
    assert gp.wind.WindDir.projection_type() == "lonlat"
    assert gp.wind.XWind.projection_type() == "xy"
    assert gp.wind.NorthWind.projection_type() == "lonlat"
    assert gp.wind.Wind.projection_type() is None

def test_current():
    assert gp.ocean.CurrentDir.projection_type() == "lonlat"
    assert gp.ocean.XCurrent.projection_type() == "xy"
    assert gp.ocean.NorthCurrent.projection_type() == "lonlat"
    assert gp.ocean.Current.projection_type() is None