from faker import Faker

class Person:
        
    @staticmethod
    def create_data_correct_user():
        faker_ru = Faker('ru_RU')
        faker_en = Faker()
        data = {
            "email": faker_en.email(),
            "password": faker_en.password(),
            "name": faker_ru.first_name()
        }
        return data

    
class Ingredients:

    correct_ingredients_data = {"ingredients": ["61c0c5a71d1f82001bdaaa6d",
                                                "61c0c5a71d1f82001bdaaa6f", 
                                                "61c0c5a71d1f82001bdaaa70",
                                                "61c0c5a71d1f82001bdaaa72",
                                                "61c0c5a71d1f82001bdaaa73"]}

   
    incorrect_ingredients_data_hash = {"ingredients": ["12345abc12345", 
                                                       "wqerty7896101"]}


    incorrect_ingredients_data_without_filling = {"ingredients": []}