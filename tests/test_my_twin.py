import geo_parameters as gp


def test_no_role():
    assert gp.wave.Hs.my_twin() is None
    assert gp.wave.SprPSwell.my_twin() is None


def test_period():
    assert gp.wave.Tp().my_twin() is None
    assert gp.wave.Fp().my_twin() is None
    assert gp.wave.Wp().my_twin() is None


def test_x():
    assert gp.wind.XWind.my_twin() == gp.wind.YWind
    assert gp.wind.XGust().my_twin() == gp.wind.YGust
    assert gp.wave.XStokes().my_twin() == gp.wave.YStokes
    assert gp.ocean.XCurrent().my_twin() == gp.ocean.YCurrent
    assert gp.wind.XFrictionVelocity.my_twin() == gp.wind.YFrictionVelocity


def test_y():
    assert gp.wind.YWind.my_twin() == gp.wind.XWind
    assert gp.wind.YGust().my_twin() == gp.wind.XGust
    assert gp.wave.YStokes().my_twin() == gp.wave.XStokes
    assert gp.ocean.YCurrent().my_twin() == gp.ocean.XCurrent
    assert gp.wind.YFrictionVelocity.my_twin() == gp.wind.XFrictionVelocity



def test_east():
    assert gp.wind.EastWind.my_twin() == gp.wind.NorthWind
    assert gp.wind.EastGust().my_twin() == gp.wind.NorthGust
    assert gp.wave.EastStokes().my_twin() == gp.wave.NorthStokes
    assert gp.ocean.EastCurrent().my_twin() == gp.ocean.NorthCurrent
    assert gp.wind.EastFrictionVelocity.my_twin() == gp.wind.NorthFrictionVelocity


def test_north():
    assert gp.wind.NorthWind.my_twin() == gp.wind.EastWind
    assert gp.wind.NorthGust().my_twin() == gp.wind.EastGust
    assert gp.wave.NorthStokes().my_twin() == gp.wave.EastStokes
    assert gp.ocean.NorthCurrent().my_twin() == gp.ocean.EastCurrent
    assert gp.wind.NorthFrictionVelocity.my_twin() == gp.wind.EastFrictionVelocity


def test_is_mag():
    assert gp.wind.Wind.my_twin() is None
    assert gp.wind.Gust().my_twin() is None
    assert gp.wave.Stokes().my_twin() is None
    assert gp.ocean.Current().my_twin() is None
    assert gp.wind.FrictionVelocity.my_twin() is None


def test_is_dir():
    assert gp.wind.WindDir.my_twin() is None
    assert gp.wind.GustDir().my_twin() is None
    assert gp.wave.StokesDir().my_twin() is None
    assert gp.ocean.CurrentDir().my_twin() is None
    assert gp.wind.FrictionVelocityDir.my_twin() is None


def test_is_opposite_dir():
    assert gp.wind.WindDirTo.my_twin() is None
    assert gp.wind.GustDirTo().my_twin() is None
    assert gp.wave.StokesDirFrom().my_twin() is None
    assert gp.ocean.CurrentDirFrom().my_twin() is None
    assert gp.wind.FrictionVelocityDirTo.my_twin() is None

