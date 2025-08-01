import selenium.common.exceptions
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.keys import Keys
import time
from datetime import datetime
import re
from users_hotline import users_hotline as uhl
import pandas as pd
import os


def input_field(element: str, inf: str):
    field = wait.until(ec.presence_of_element_located((By.XPATH, element)))
    field.click()
    field.send_keys(inf)


def input_field_enter(element: str, inf: str):
    field = wait.until(ec.presence_of_element_located((By.XPATH, element)))
    actions = ActionChains(driver)
    actions.double_click(field).perform()
    time.sleep(1)
    field.send_keys(inf)
    field.send_keys(Keys.ENTER)
    time.sleep(2)


def click_field(element: str):
    field = wait.until(ec.presence_of_element_located((By.XPATH, element)))
    field.click()
    time.sleep(1)


def extract_number_from_string(input_string: str) -> int:
    match = re.search(r'\d+', input_string)
    if match:
        return int(match.group(0))
    return 0


def get_user_name(text_nm: str) -> str:
    users_hotline = uhl
    return users_hotline.get(text_nm, text_nm)


now = datetime.now()
time_start = str(now.strftime("%d.%m.%Y 00:00"))
time_end = str(now.strftime("%d.%m.%Y %H:%M"))

print(f'Отчет {now.strftime('%d.%m.%Y')} c 8:00 до {now.strftime('%H:%M')}')

auth_file = 'auth.txt'
with open(auth_file, 'r', encoding='utf-8') as file:
    lines = file.readlines()
auth_info = [line.strip() for line in lines]

chrome_options = Options()
chrome_options.add_argument("--ignore-certificate-errors")
chrome_options.add_argument("--start-fullscreen")
# chrome_options.add_argument("--headless")
driver = webdriver.Chrome(options=chrome_options)
driver.get(auth_info[3])

sum_count_accepted = 0

try:
    wait = WebDriverWait(driver, 10)

    input_field('/html/body/div[1]/div[2]/div[1]/div[3]/div/div/form/div[1]/div/label', auth_info[0])
    input_field('/html/body/div[1]/div[2]/div[1]/div[3]/div/div/form/div[2]/div/label/input', auth_info[1])
    input_field('/html/body/div[1]/div[2]/div[1]/div[3]/div/div/form/div[3]/div/label/input', auth_info[2])
    click_field('/html/body/div[1]/div[2]/div[1]/div[3]/div/div/form/div[4]/div[1]/button')

    click_field('/html/body/div[1]/div[2]/div[1]/nav/ul[1]/li[3]/a/div/div')
    click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[2]/table/tbody/tr[7]/td[1]/a')
    click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[1]/nav/div/div/div/button[3]/div[2]')
    time.sleep(4)

    click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[2]/div/a[1]')

    input_field_enter('/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[2]/form/div[1]/div[2]/'
                      'div/input', time_end)
    click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[2]/form/div[2]/div[1]/div[1]')
    click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[2]/form/div[2]/div[2]/ul/li[2]')
    click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[2]/form/button')
    time.sleep(4)
    stats = wait.until(ec.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div[2]/div[1]/div/main/div/'
                                                                   'div[2]/div[3]/div/span')))
    text_stats = stats.text
    text_stats = extract_number_from_string(text_stats)
    print(f'Всего - {text_stats}')

    values = [2, 3]

    for i in values:
        click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[2]/form/div[3]/div[1]/div[1]')
        click_field(f'/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[2]/form/div[3]/div[2]/ul/li[{i}]')
        click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[2]/form/button')
        time.sleep(5)
        stats = wait.until(ec.visibility_of_element_located(
            (By.XPATH, '/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[3]/div/span')))
        text_stats = stats.text
        text_stats = extract_number_from_string(text_stats)

        if i == 2:
            print(f'Принято - {text_stats}')
        else:
            print(f'Не принято - {text_stats}')

    click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[1]/nav/div/div/div/button[1]/div[2]')

    print('\nПринятые')
    i = 1
    while True:
        i += 1
        try:
            click_field(f'/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[2]/div[2]/div[3]/div/div[{i}]/'
                        f'div[1]/div/div[2]/a')
            driver.execute_script("window.scrollTo(0, 0);")
            user_number = wait.until(ec.visibility_of_element_located(
                 (By.XPATH, '/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[2]/div[1]/div[1]/div/div/div[2]/'
                            'div[1]/span[1]')))
            text_user_number = user_number.text

            click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[2]/div[1]/nav/div/div/div/button[3]/div[2]')
            time.sleep(3)
            ur_number = wait.until(ec.visibility_of_element_located(
                (By.XPATH, '/html/body/div[1]/div[2]/div[1]/div/main/div/div[1]/div[3]/div/div[1]/h1')))
            text_ur_number = ur_number.text
            text_ur_number = text_ur_number.replace("Онлайн", "")
            print(f'{get_user_name(text_ur_number)} -', end=' ')

            click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[3]/form/div[1]/div[2]/a[1]')

            input_field_enter('/html/body/div[1]/div[2]/div[1]/div/main/div/div[3]/form/div[1]/div[1]/div[2]'
                              '/div/input', time_end)


            click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[3]/form/div[3]/div[1]/div[1]')
            click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[3]/form/div[3]/div[2]/ul/li[2]')
            click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[3]/form/div[2]/div[1]/div[1]')
            click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[3]/form/div[2]/div[2]/ul/li[2]')
            click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[3]/form/div[4]/button')
            time.sleep(4)
            single_stat = wait.until(ec.visibility_of_element_located(
                (By.XPATH, '/html/body/div[1]/div[2]/div[1]/div/main/div/div[4]/div/span')))
            text_single_stat = single_stat.text
            text_single_stat = extract_number_from_string(text_single_stat)
            time.sleep(4)
            if text_single_stat != 0:
                click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[3]/form/div[4]/div/span')
                time.sleep(5)
                file_path = f'file {text_user_number[0:7]}.xlsx'
                df = pd.read_excel(file_path)
                count_accepted = df[df['Тип'] == 'Групповой (принят мной)'].shape[0]
                os.remove(file_path)
                print(count_accepted)
                sum_count_accepted += int(count_accepted)
            else:
                print(f'{text_single_stat}')
        except selenium.common.exceptions.WebDriverException as e:
            print(f'0')
        finally:
            click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[1]/div[2]/a')
            click_field('/html/body/div[1]/div[2]/div[1]/div/main/div/div[4]/div/div[3]/div/div[2]/ul/li[3]/a')
        if i > 16:
            break

except selenium.common.exceptions.WebDriverException as e:
    print(f'Ошибка веб драйвера: {e}')

finally:
    print(f'Сумма звонков по пользователям: {sum_count_accepted}')
    driver.quit()