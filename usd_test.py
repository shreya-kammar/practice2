from usd import ind_to_usd, usd_to_ind
def test_ind_to_usd():
    assert ind_to_usd(98)==(1)
def test_ind_to_usd_zero():
    assert ind_to_usd(0)==(0)
def test_usd_to_ind():
    assert usd_to_ind (98)==(9604)