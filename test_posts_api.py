import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10  # 초. requests는 기본값으로 타임아웃이 없습니다.


def test_get_post_returns_200():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT)
    assert response.status_code == 200


def test_get_post_body_has_expected_fields():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT)
    body = response.json()
    assert body["id"] == 1
    assert body["userId"] == 1
    assert isinstance(body["title"], str) and body["title"] != ""


def test_get_missing_post_returns_404():
    response = requests.get(f"{BASE_URL}/posts/9999", timeout=TIMEOUT)
    assert response.status_code == 404


def test_create_post_echoes_request():
    new_post = {"title": "QA 20년차의 첫 API 테스트", "body": "연습", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=new_post, timeout=TIMEOUT)
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == new_post["title"]
    assert "id" in body