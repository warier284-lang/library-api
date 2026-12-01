def test_register_user(client):
    response = client.post(
        '/auth/register',
        json={'username': 'testuser', 'password': 'testpassword123'})
    
    assert response.status_code == 200 #assert - утверждение, если 200 - идет дальше, нет - падает с FAILED
    
    data = response.json() #.json() - превращает объект ответа в словарь
    assert data['username'] == 'testuser'
    assert 'id' in data
    
def test_create_book_without_token(client):
    response = client.post(
        "/books/",
        json={"title": "Тестовая книга", "pages": 100, "author_id": 1}
    )
    
    assert response.status_code == 401
    
def test_get_books(client):
    response = client.get('/books/')
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert 'total' in data
    assert 'skip' in data
    assert 'limit' in data
    assert 'items' in data
    
    assert isinstance(data['items'], list) #isinstance(объект, тип) - возращает true или false
    
def test_create_book(client):
    #author response для author_id
    author_response = client.post(
        '/authors/',
        json={'name': 'test_author', 'age': 30, 'bio': 'Био'}
    )
    
    assert author_response.status_code == 201
    author_id = author_response.json()['id']
    
    #register
    
    client.post(
        '/auth/register',
        json = {'username': 'test_name', 'password': 'test_password123'}
    )
    
    #login
    login_response = client.post(
        '/auth/login',
        data = {'username': 'test_name', 'password': 'test_password123'}
    )
    
    
    assert login_response.status_code == 200
    token = login_response.json()['access_token']
    
    book_response = client.post(
        '/books/',
        json={'title': 'Книга с токеном', 'pages': 254, 'author_id': author_id},
        headers={'Authorization': f'Bearer {token}'}
    )
    
    assert book_response.status_code == 201
    data = book_response.json()
    assert data['title'] == 'Книга с токеном'
    assert data['pages'] == 254
    assert data['author']['id'] == author_id