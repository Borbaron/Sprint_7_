import pytest
import allure
from api.courier_api import CourierApiClient
from data import generate_courier_data
import copy


@pytest.fixture(scope="class")
def courier_client():
    client = CourierApiClient()
    yield client


@pytest.fixture(scope="function")
def courier_data():
    return generate_courier_data()



@allure.suite("Курьер")
class TestCreateCourier:

    @allure.title("Запрос на создание курьера возвращает код ответа 201 для успешного создания")
    def test_create_courier_returns_201_on_success(self, courier_client, courier_data):
        response = courier_client.create_courier(courier_data)
        assert response.status_code == 201, f"Ожидался код ответа 201, получен {response.status_code}"

        assert response.json() == {"ok": True}, "Ожидалось тело ответа {'ok': True}"

    @allure.title("Курьера можно создать")
    def test_can_create_courier(self, courier_client, courier_data):
         response = courier_client.create_courier(courier_data)
         assert response.status_code == 201, f"Ожидался код ответа 201, получен {response.status_code}"
         assert response.json() == {"ok": True}, f"Ожидалось тело ответа {{'ok': True}}, получено {response.json()}"

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_cannot_create_duplicate_couriers(self, courier_client, courier_data):
        response1 = courier_client.create_courier(courier_data)
        assert response1.status_code == 201

        response2 = courier_client.create_courier(courier_data)
        assert response2.status_code == 409
        assert "Этот логин уже используется" in response2.text

    @allure.title("Чтобы создать курьера, нужно передать все обязательные поля")
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_create_courier_missing_required_field(self, courier_client, courier_data, missing_field):
        modified_data = copy.deepcopy(courier_data)

        del modified_data[missing_field]

        response = courier_client.create_courier(modified_data)

        assert response.status_code == 400, f"Ожидался код 400, получен {response.status_code}. Текст ответа: {response.text}"
        assert "Недостаточно данных для создания учетной записи" in response.text 

    @allure.title("Если создать пользователя с логином, который уже есть, возвращается ошибка")
    def test_create_user_with_existing_login_returns_error(self, courier_client, courier_data):
        response1 = courier_client.create_courier(courier_data)
        assert response1.status_code == 201

        new_courier_data = generate_courier_data() 
        new_courier_data['login'] = courier_data['login'] 
        response2 = courier_client.create_courier(new_courier_data) 
        assert response2.status_code == 409
        assert "Этот логин уже используется" in response2.text  
