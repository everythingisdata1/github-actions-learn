from starlette.testclient import TestClient

from main import app

test_client = TestClient(app)


def test_greetings():

    response = test_client.get("/githubAction/greetings")
    assert response.status_code == 200
    print(response.json())
    assert response.json() == {
        "message": "FastAPI :: GIT_ACTIONS_LEARNING"
    }
