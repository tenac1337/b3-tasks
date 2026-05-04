def create_user(name, email, age):
    return {'name': name, 'email': email, 'age': age}

def validate_user(user):
    return user['age'] >= 18
