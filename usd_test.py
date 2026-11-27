from usd import ind_to_usd
def test_ind_to_usd():
    assert ind_to_usd(98)==(1)
def test_ind_to_usd_zero():
    assert ind_to_usd(0)==(0)