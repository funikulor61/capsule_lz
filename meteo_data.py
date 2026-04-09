import pandas as pd
import matplotlib.pyplot as plt

class Weather_check:
    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)  #читаем файл
        self.df['YEAR'] = (self.df['DATE'] // 10000) #убираем лишни цифры из даты путем деления нацело 

    def sunny_days(self, cities, year):
        df_year = self.df[self.df['YEAR'] == year]  #выбираем только задаваемый нами год и убираем остальные   (https://sky.pro/wiki/python/ispolzovanie-operatorov-and-i-and-v-boolean-indeksatsii-pandas/)
        city = list(cities.keys())
        sun_days = (df_year[city] > 0).groupby(df_year['MONTH']).sum() # выбираем элементы больше 0, потом группируем с месяцами и считаем сумму
        sun_days = sun_days.rename(columns=cities)     #переименовать колонки для понятности графика(чтобы были чисто надписи городов)

        plot_data = sun_days.T # переворачиваем наш файл, чтобы города перешли на ось X
        plot_data.plot(kind='bar', figsize=(12,6), width =0.8, colormap='tab20')
        plt.title(f"Солнечные дни за {year} год")
        plt.legend(title='Месяц', bbox_to_anchor=(1,1)) #https://devpractice.ru/matplotlib-lesson-3-1-work-with-legend/
        plt.ylabel('Количество дней')
        plt.xticks(rotation = 45)   
        plt.grid(axis='y', alpha = 0.3)   #для сетки
        plt.tight_layout()      #для красивого графика
        x = plt.show()
        return x
