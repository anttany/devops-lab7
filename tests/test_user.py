from fastapi.testclient import TestClient

from user_backend.db.session import engine
from user_backend.models.user import User

from user_backend.__main__ import app

client = TestClient(app)

users = [
    {
        'id': 1,
        'name': 'Ivan Ivanov',
        'age': 20,
        'male': True,
    }
]


def test_get_existed_user(user_id):
    """Получение существующего пользователя"""
    response = client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 200
    assert response.json() == users[0]


def test_get_unexisted_user():
    """Получение несуществующего пользователя"""
    response = client.get("/api/v1/users/9999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_create_user_with_valid_data():
    """Создание пользователя"""
    data = {"name": "Petr Petrov", "age": 25, "male": True}
    response = client.post("/api/v1/users", json=data)
    assert response.status_code == 201

    new_id = response.json()
    assert isinstance(new_id, int)

    response = client.get(f"/api/v1/users/{new_id}")
    assert response.status_code == 200
    assert response.json() == {"id": new_id, **data}


def test_update_user_name(user_id):
    """Изменение имени пользователя"""
    response = client.put(f"/api/v1/users/{user_id}", json={"name": "Ivan Petrov"})
    assert response.status_code == 204

    response = client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Ivan Petrov"


def test_delete_user(user_id):
    """Удаление пользователя"""
    response = client.delete(f"/api/v1/users/{user_id}")
    assert response.status_code == 204

    with engine.connect() as conn:
        assert conn.execute(User.__table__.select()).first() is None

    response = client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 404
