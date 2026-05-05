from app.vector import Store, Doc


def test_search():
    s = Store()
    s.add(Doc('biometric privacy risk', 'a', 'A'))
    s.add(Doc('payroll api audit', 'b', 'B'))
    assert s.search('privacy biometric', 1)[0][0].source == 'a'
