import azure.functions as func
from day_5_cicd.function_app import http_hello

def test_http_trigger_with_name():
    """Tests the function when a 'name' parameter is provided."""
    # Arrange: Create a mock HTTP request with a 'name' parameter.
    req = func.HttpRequest(
        method='GET',
        body=None,
        url='/api/hello',
        params={'name': 'Pytest'}
    )

    # Act: Call the function with the mock request.
    response = http_hello(req)

    # Assert: Use simple Python 'assert' statements to check the results.
    assert response.status_code == 200
    assert "Hello, Pytest" in response.get_body().decode()

