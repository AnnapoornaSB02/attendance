from attendance import check_eligibility

def test_eligible():
    assert check_eligibility(100, 80) == "Eligible"

def test_boundary():
    assert check_eligibility(100, 75) == "Eligible"

def test_not_eligible():
    assert check_eligibility(100, 50) == "Not Eligible"