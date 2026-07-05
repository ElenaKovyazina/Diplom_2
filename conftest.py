import pytest
import requests
import allure
from helpers import Person
from data import URL, Endpoints

@pytest.fixture
def create_new_user():
    
    payload = Person.create_data_correct_user()
    
    with allure.step("Регистрируем нового пользователя"):
        response = requests.post(URL.base_url + Endpoints.CREATE_USER, json=payload)
    
    yield payload, response
    
    with allure.step("Удаление пользователя"):
        if response.status_code == 200 and response.json().get("success"):

            token = response.json().get("accessToken")
            if token:
                requests.delete(URL.base_url + Endpoints.DELETE_USER, headers={"Authorization": token})
