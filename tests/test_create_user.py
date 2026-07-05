import pytest
import requests
import allure
from data import URL, Endpoints, StatusCode, TextResponse
from helpers import Person


class TestCreateUser:

    @allure.title('Проверка создания уникального пользователя')
    def test_create_unique_user_is_created(self):
        payload = Person.create_data_correct_user()
        
        with allure.step("Отправить POST запрос для создания пользователя"):
            response = requests.post(URL.base_url + Endpoints.CREATE_USER, json=payload)
        
        assert response.status_code == StatusCode.OK
        assert response.json().get("success") is True
        
        token = response.json().get("accessToken")
        if token:
            with allure.step("Отправить DELETE запрос для удаления пользователя"):
                requests.delete(URL.base_url + Endpoints.DELETE_USER, headers={"Authorization": token})

    @allure.title('Проверка создания пользователя, который уже зарегистрирован')
    def test_create_double_user_is_not_created(self, create_new_user):
        payload, create_response = create_new_user
        
        assert create_response.status_code == StatusCode.OK
        assert create_response.json().get("success") is True
        
        with allure.step("Отправить повторный POST запрос для создания дубликата пользователя"):
            response_double_register = requests.post(URL.base_url + Endpoints.CREATE_USER, json=payload)
            
        assert response_double_register.status_code == StatusCode.FORBIDDEN
        assert response_double_register.json().get("message") == TextResponse.CREATE_DOUBLE_USER
    
    @allure.title('Проверка создания пользователя без одного обязательного поля')
    @pytest.mark.parametrize('missing_field', ['email', 'name', 'password'])
    def test_create_user_wwithout_one_field(self, missing_field):
        payload = Person.create_data_correct_user()
        
        payload.pop(missing_field)
        
        with allure.step(f"Отправить POST запрос для создания пользователя без поля: {missing_field}"):
            response = requests.post(URL.base_url + Endpoints.CREATE_USER, json=payload)
            
        assert response.status_code == StatusCode.FORBIDDEN
        assert response.json().get("success") is False
