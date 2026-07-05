import requests
import allure

from data import URL, Endpoints, StatusCode
from helpers import Ingredients


class TestCreateOrder:

    @allure.title('Создание заказа: с авторизацией и с ингредиентами')
    def test_create_order_authorized_with_ingredients_success(self, create_new_user):
        _, create_response = create_new_user
        token = create_response.json().get("accessToken")
        headers = {"Authorization": token}
        
        with allure.step("Отправить POST запрос на создание заказа"):
            response = requests.post(
                URL.base_url + Endpoints.CREATE_ORDER, 
                json=Ingredients.correct_ingredients_data, 
                headers=headers
            )
            
        assert response.status_code == StatusCode.OK
        assert response.json().get("success") is True
        assert "order" in response.json()

    @allure.title('Создание заказа: с авторизацией и без ингредиентов')
    def test_create_order_authorized_without_ingredients_bad_request(self, create_new_user):
        _, create_response = create_new_user
        token = create_response.json().get("accessToken")
        headers = {"Authorization": token}
        
        with allure.step("Отправить POST запрос с пустым списком ингредиентов"):
            response = requests.post(
                URL.base_url + Endpoints.CREATE_ORDER, 
                json=Ingredients.incorrect_ingredients_data_without_filling, 
                headers=headers
            )
            
        assert response.status_code == StatusCode.BAD_REQUEST
        assert response.json().get("success") is False

    @allure.title('Создание заказа: с авторизацией и с неверным хэшем')
    def test_create_order_authorized_with_invalid_hash_server_error(self, create_new_user):
        _, create_response = create_new_user
        token = create_response.json().get("accessToken")
        headers = {"Authorization": token}
        
        with allure.step("Отправить POST запрос с некорректным хэшем ингредиентов"):
            response = requests.post(
                URL.base_url + Endpoints.CREATE_ORDER, 
                json=Ingredients.incorrect_ingredients_data_hash, 
                headers=headers
            )
            
        assert response.status_code == StatusCode.INTERNAL_SERVER_ERROR



    @allure.title('Создание заказа: без авторизации и с ингредиентами')
    def test_create_order_unauthorized_with_ingredients_success(self):
        with allure.step("Отправить POST запрос на создание заказа без токена"):
            response = requests.post(
                URL.base_url + Endpoints.CREATE_ORDER, 
                json=Ingredients.correct_ingredients_data
            )
            
        assert response.status_code == StatusCode.OK
        assert response.json().get("success") is True

    @allure.title('Создание заказа: без авторизации и без ингредиентов')
    def test_create_order_unauthorized_without_ingredients_bad_request(self):
        with allure.step("Отправить POST запрос с пустым списком ингредиентов без токена"):
            response = requests.post(
                URL.base_url + Endpoints.CREATE_ORDER, 
                json=Ingredients.incorrect_ingredients_data_without_filling
            )
            
        assert response.status_code == StatusCode.BAD_REQUEST
        assert response.json().get("success") is False

    @allure.title('Создание заказа: без авторизации и с неверным хэшем')
    def test_create_order_unauthorized_with_invalid_hash_server_error(self):
        with allure.step("Отправить POST запрос с некорректным хэшем ингредиентов без токена"):
            response = requests.post(
                URL.base_url + Endpoints.CREATE_ORDER, 
                json=Ingredients.incorrect_ingredients_data_hash
            )
            
        assert response.status_code == StatusCode.INTERNAL_SERVER_ERROR
