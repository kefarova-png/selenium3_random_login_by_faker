#  Импортируем необходимые библиотеки и модули
import time
from selenium.webdriver.common.keys import Keys
from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


#  Chrome. Создаём переменную для опций браузера
options = webdriver.ChromeOptions()
#  Пишем в опции: detach, True -- чтобы Chrome не закрывал окно браузера после завершения работы кода
options.add_experimental_option("detach",True)
#  Создаём вебдрайвер Chrome, с автоматической проверкой/установкой драйвера и c настройками, которые в options
driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install()),
    options=options
)
#  Открываем вебдрайвером ссылку
driver.get('https://saucedemo.com/')
#  Устанавливаем размер окна
driver.set_window_size(1080,1080)

#  Генерируем "fake" name (случайное имя)
fake = Faker("en_US")  #  устанавливаем язык -- английский США
fake_name = fake.first_name()
print(f'A random name "{fake_name}" has been generated for use as a login')

#  Находим элемент для логина, используя XPATH, и Вводим в поле логина сгенерированное "fake" name
user_name = driver.find_element(By.XPATH, "//input[@id='user-name']")
user_name.send_keys(fake_name)
print(f'Login "{fake_name}" entered')

time.sleep(6)
driver.close()  #  Закрываем браузер