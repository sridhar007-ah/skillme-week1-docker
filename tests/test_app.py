import os

os.environ['TESTING'] = '1'

import pytest  # noqa: E402
from unittest.mock import patch  # noqa: E402
from app import app  # noqa: E402


class MockCursor:
    def execute(self, *args, **kwargs):
        pass

    def fetchall(self):
        return [('Test note 1',), ('Test note 2',)]

    def close(self):
        pass


class MockConnection:
    def cursor(self):
        return MockCursor()

    def commit(self):
        pass

    def close(self):
        pass


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_health(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_home(client):
    response = client.get('/')
    assert response.status_code == 200


def test_get_notes(client):
    with patch(
        'app.get_db_connection',
        return_value=MockConnection()
    ):
        response = client.get('/notes')
        assert response.status_code == 200
        assert response.get_json() == ['Test note 1', 'Test note 2']


def test_add_note_success(client):
    with patch(
        'app.get_db_connection',
        return_value=MockConnection()
    ):
        response = client.post(
            '/notes', json={"content": "A new note"}
        )
        assert response.status_code == 201
        assert response.get_json() == {
            "message": "Note added successfully"
        }


def test_add_note_empty(client):
    response = client.post('/notes', json={"content": ""})
    assert response.status_code == 400


def test_add_note_missing_content(client):
    response = client.post('/notes', json={})
    assert response.status_code == 400


def test_add_note_invalid_json(client):
    response = client.post(
        '/notes',
        data="not json",
        content_type='application/json'
    )
    assert response.status_code == 400


def test_deliberately_failing(client):
    response = client.get('/health')
    assert response.status_code == 200
