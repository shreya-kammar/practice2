from usd import ind_to_usd
def test_ind_to_usd():
    assert ind_to_usd(198)==(198)
def test_ind_to_usd_zero():
    assert ind_to_usd(0)==(0)