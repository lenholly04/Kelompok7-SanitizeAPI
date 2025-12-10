from app.main import app

def test_api_character_replacement():
    client = app.test_client()

    res = client.post(
        "/sanitize",
        json={"text": "Kotor itu jorok"}
    )

    assert res.status_code == 200
    assert res.get_json()["cleaned"] == "K0t0r 1t0 j0r0k"