import geo_parameters as gp


def test_no_role():
    assert gp.wave.Hs.rot() is None
    assert gp.wave.SprPSwell.rot() is None


def test_period():
    assert gp.wave.Tp().rot() is None
    assert gp.wave.Fp().rot() is None
    assert gp.wave.Wp().rot() is None


def test_x():
    assert gp.wind.XWind.rot() == gp.wind.EastWind
    assert gp.wind.XGust().rot() == gp.wind.EastGust
    assert gp.wave.XStokes().rot() == gp.wave.EastStokes
    assert gp.ocean.XCurrent().rot() == gp.ocean.EastCurrent
    assert gp.wind.XFrictionVelocity.rot() == gp.wind.EastFrictionVelocity


def test_y():
    assert gp.wind.YWind.rot() == gp.wind.NorthWind
    assert gp.wind.YGust().rot() == gp.wind.NorthGust
    assert gp.wave.YStokes().rot() == gp.wave.NorthStokes
    assert gp.ocean.YCurrent().rot() == gp.ocean.NorthCurrent
    assert gp.wind.YFrictionVelocity.rot() == gp.wind.NorthFrictionVelocity



def test_east():
    assert gp.wind.EastWind.rot() == gp.wind.XWind
    assert gp.wind.EastGust().rot() == gp.wind.XGust
    assert gp.wave.EastStokes().rot() == gp.wave.XStokes
    assert gp.ocean.EastCurrent().rot() == gp.ocean.XCurrent
    assert gp.wind.EastFrictionVelocity.rot() == gp.wind.XFrictionVelocity


def test_north():
    assert gp.wind.NorthWind.rot() == gp.wind.YWind
    assert gp.wind.NorthGust().rot() == gp.wind.YGust
    assert gp.wave.NorthStokes().rot() == gp.wave.YStokes
    assert gp.ocean.NorthCurrent().rot() == gp.ocean.YCurrent
    assert gp.wind.NorthFrictionVelocity.rot() == gp.wind.YFrictionVelocity


def test_is_mag():
    assert gp.wind.Wind.rot() is None
    assert gp.wind.Gust().rot() is None
    assert gp.wave.Stokes().rot() is None
    assert gp.ocean.Current().rot() is None
    assert gp.wind.FrictionVelocity.rot() is None


def test_is_dir():
    assert gp.wind.WindDir.rot() is None
    assert gp.wind.GustDir().rot() is None
    assert gp.wave.StokesDir().rot() is None
    assert gp.ocean.CurrentDir().rot() is None
    assert gp.wind.FrictionVelocityDir.rot() is None


def test_is_opposite_dir():
    assert gp.wind.WindDirTo.rot() is None
    assert gp.wind.GustDirTo().rot() is None
    assert gp.wave.StokesDirFrom().rot() is None
    assert gp.ocean.CurrentDirFrom().rot() is None
    assert gp.wind.FrictionVelocityDirTo.rot() is None

