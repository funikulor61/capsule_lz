from datetime import date           #импорты
from datetime import datetime
import os
import pandas as pd

def dec_log():   
    def logger(func):
        def wrapper(*args, **kwargs):
            log_file = 'logs.csv'           #указываем имя лога
            file_check = os.path.isfile(log_file)       #проверка существования файла
            if file_check:          #определяем для новой записи id
                current_id  = len(pd.read_csv(log_file))
            else:
                current_id =  0

            #задаем словарь 
            info = {'pc_username' : os.getlogin(), 'function_name': func.__name__, 'Date': date.today(), 'Time': datetime.now().time()}

            df = pd.DataFrame([info], index=[current_id])     #превращаем словарь в Pandas dataframe

            #делаем дозапись,указываем название для id, и пишем заголовок только тогда когда файла не существует, также добавим sep чтобы было адаптировано под Excel
            df.to_csv(log_file, mode="a", index_label='id', header = not file_check, sep=';',encoding='UTF-8')

            result = func(*args, **kwargs)

            return result
        return wrapper
    
    @logger
    def example(*args):
        all = ''
        for i in args:
            all+= i
        return all
    print(example('Bo','Ris'))