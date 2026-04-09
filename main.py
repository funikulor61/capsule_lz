from meteo_data import Weather_check
from logger1 import dec_log


choice = int(input("Задание:(1 или 2)? "))
match choice:
    case 1:
        dec_log()
    case 2:
        year = int(input('Год который хотите рассмотреть с 2000 по 2009 :\n'))
        my_cities = {'BASEL_sunshine':'BASEL', 'BUDAPEST_sunshine': 'BUDAPEST', 'DE_BILT_sunshine':'DE_BILT', 'DRESDEN_sunshine':'DRESDEN', 'DUSSELDORF_sunshine': 'DUSSELDORF', 'HEATHROW_sunshine':'HEATHROW', 'KASSEL_sunshine': 'KASSEL', 'LJUBLJANA_sunshine':'LJUBLJANA', 'MAASTRICHT_sunshine':'MAASTRICHT', 'MUENCHEN_sunshine':'MUENCHEN', 'OSLO_sunshine':'OSLO', 'ROMA_sunshine':'ROMA', 'SONNBLICK_sunshine':'SONNBLICK', 'STOCKHOLM_sunshine':'STOCKHOLM'}
        proc = Weather_check('weather_prediction_dataset.csv')    
        proc.sunny_days(my_cities, year)