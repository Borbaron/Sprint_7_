import random
import string

def generate_courier_data(length=10):

    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    login = generate_random_string(length)
    password = generate_random_string(length)
    first_name = generate_random_string(length)

    return {
        "login": login,
        "password": password,
        "firstName": first_name
    }
