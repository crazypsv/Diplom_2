from faker import Faker

fake = Faker()

class User:

    @staticmethod
    def create_data_user():

        reg_data = {
            "email": fake.email(),
            "password": fake.password(),
            "name": fake.name()}
        return reg_data

    data_correct = {
        "email": 'puzachev_250405@gmail.com',
        "password": "crazypsv41"}

    wrong_password_data = {
        "email": 'puzachev_2504405@gmail.com',
        "password": "crazypsv411"}

    wrong_username_data = {
        "email": 'puzachev_250444405@gmail.com',
        "password": "crazypsv41"}

    data_double = {
        "email": 'puzachev_250405@gmail.com',
        "password": "crazypsv41",
        "name": "Username"}

    data_without_email = {
        "email": '',
        "password": "crazypsv41",
        "name": "Username"}

    data_without_password = {
        "email": 'puzachev_250405@gmail.com',
        "password": "",
        "name": "Username"}

    data_without_name = {
        "email": 'puzachev_250405@gmail.com',
        "password": "password",
        "name": ""}

    data_updated = {
        "email": 'puzachev_250405@gmail.com',
        "password": "crazypsv41",
        "name": "Test"}