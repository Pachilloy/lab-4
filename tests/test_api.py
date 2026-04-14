import os
from pathlib import Path

TEST_DB_PATH = Path('test_lab4.db')
if TEST_DB_PATH.exists():
    TEST_DB_PATH.unlink()

os.environ['DATABASE_URL'] = f'sqlite:///{TEST_DB_PATH.resolve()}'

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_root():
    response = client.get('/')
    assert response.status_code == 200
    assert response.json()['message'] == 'Library API is running'


def test_get_books():
    response = client.get('/books')
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 3
    assert data[0]['title'] == 'Clean Code'


def test_create_book():
    payload = {
        'title': 'Python Tricks',
        'author': 'Dan Bader',
        'genre': 'Programming',
        'price': 31.5,
        'year': 2017,
    }
    response = client.post('/books', json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data['title'] == payload['title']
    assert data['id'] >= 1


def test_update_book():
    response = client.put('/books/1', json={'price': 44.0})
    assert response.status_code == 200
    assert response.json()['price'] == 44.0


def test_delete_book():
    response = client.delete('/books/2')
    assert response.status_code == 200
    assert response.json()['message'] == 'Book deleted successfully'


def test_stats():
    response = client.get('/stats')
    assert response.status_code == 200
    data = response.json()
    assert 'total_books' in data
    assert 'average_price' in data


def test_validation_error():
    payload = {
        'title': 'Bad Book',
        'author': 'Tester',
        'genre': 'Programming',
        'price': -5,
        'year': 2024,
    }
    response = client.post('/books', json=payload)
    assert response.status_code == 422


def test_not_found():
    response = client.get('/books/999')
    assert response.status_code == 404
    assert response.json()['detail'] == 'Book not found'
