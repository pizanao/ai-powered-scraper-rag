from app.llm import LocalProvider
from app.models import RawPage


def test_local_provider():
    r = LocalProvider().enrich(RawPage(url='x', title='Biometric',
                                       body='Biometric attendance has privacy risk and downtime risk in operations.'))
    assert r.category == 'Operations'
