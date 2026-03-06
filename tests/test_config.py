from codesage.config import settings

def test_settings_load():
    assert settings.otel_service_name == "codesage"
    assert settings.max_retry_iterations == 5
