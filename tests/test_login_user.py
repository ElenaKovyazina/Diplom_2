import requests
import allure
from data import URL, Endpoints, StatusCode
from helpers import Person

class TestLoginUser:

    @allure.title('Проверка успешного входа под существующим пользователем')
    def test_login_existing_user_success(self, create_new_user):

        payload, create_response = create_new_user
        
        assert create_response.status_code == StatusCode.OK
        assert create_response.json().get("success") is True
        
        login_payload = {
            "email": payload["email"],
            "password": payload["password"]
        }
        
        with allure.step("Отправить POST запрос для авторизации существующего пользователя"):
            response = requests.post(URL.base_url + Endpoints.LOGIN, json=login_payload)
            
        assert response.status_code == StatusCode.OK
        assert response.json().get("success") is True
        assert "accessToken" in response.json()

    @allure.title('Проверка ошибки авторизации под несуществующим пользователем')
    def test_login_non_existent_user_unauthorized(self):
        non_existent_payload = Person.create_data_correct_user()
        
        login_payload = {
            "email": non_existent_payload["email"],
            "password": non_existent_payload["password"]
        }
        
        with allure.step("Отправить POST запрос для авторизации несуществующего пользователя"):
            response = requests.post(URL.base_url + Endpoints.LOGIN, json=login_payload)
            
        assert response.status_code == StatusCode.UNAUTHORIZED
        assert response.json().get("success") is False
