import streamlit as st
import requests

st.title('TitanicCrashed')
api_url = 'http://127.0.0.1:8000/predict/'


person_Pclass = st.number_input('Класс пассажира', min_value=1, max_value=3, step=1)
person_Sex = st.selectbox('Пол', ['male', 'female'])
person_age = st.number_input('Возраст', min_value=0, max_value=100, value=20, step=1)
person_Fare = st.number_input('Стоимость билета', min_value=0, step=10)
person_Embarked = st.selectbox('Порт посадки', ['S', 'Q', 'C'])


titanic_data = {
    'Pclass': person_Pclass,
    'Age': person_age,
    'Fare': person_Fare,
    'Sex': person_Sex,
    'Embarked': person_Embarked
}

if st.button('Проверка'):
    try:
        response = requests.post(api_url, json=titanic_data, timeout=10)

        if response.status_code == 200:
            result = response.json()
            st.success(f'Результат: {result['Answer']}')
        else:
            st.error(f'Ошибка {response.status_code}: {response.text}')

    except requests.exceptions.RequestException as e:
        st.error(f'Ошибка Сервера: {e}')