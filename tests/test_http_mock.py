import httpx


def test_mock_http_response():
    def handler(request):
        return httpx.Response(
            200,
            json={"status": "ok", "message": "Sample data"},
        )

    transport = httpx.MockTransport(handler)

    with httpx.Client(transport=transport) as client:
        response = client.get("https://example.invalid")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"




def test_mock_http_error():
    def handler(request):
        return httpx.Response(503)

    transport = httpx.MockTransport(handler)

    with httpx.Client(transport=transport) as client:
        response = client.get("https://example.invalid")

    assert response.status_code == 503
    assert response.is_server_error