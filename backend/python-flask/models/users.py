import bcrypt

users = [
    {
        "id": 1,
        "username": "john",
        "password": bcrypt.hashpw("password123".encode(), bcrypt.gensalt()),
        "role": "user"
    },
    {
        "id": 2,
        "username": "jane",
        "password": bcrypt.hashpw("mypassword".encode(), bcrypt.gensalt()),
        "role": "admin"
    }
]
