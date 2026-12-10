#16.6. Рефакторинг: в цикле, извлекающем данные из all_eq_dicts, используются пере-
#менные для сохранения магнитуды, долготы, широты и заголовка каждого землетрясения
#перед присоединением этих значений к соответствующим спискам. Такой подход был вы-
#бран для того, чтобы процесс извлечения данных из файла JSON был более понятным, но
#в вашем коде он необязателен. Вместо использования временных переменных извлеките
#каждое значение из eq_dict и присоедините его к соответствующему списку в одной стро-
#ке. В результате тело цикла сократится до четырех строк.

import json

filename = 'eq_data_30_day_m1.geojson'
with open(filename) as f:
    all_eq_data = json.load(f)

all_eq_dicts = all_eq_data['features']

mags, lons, lats, hover_texts = [], [], [], []
for eq_dict in all_eq_dicts:
    mags.append(eq_dict['properties']['mag'])
    lons.append(eq_dict['geometry']['coordinates'][0])
    lats.append(eq_dict['geometry']['coordinates'][1])
    hover_texts.append(eq_dict['properties']['title'])

#16.7. Автоматизированный заголовок: в этом разделе заголовок задавался вручную при
#определении my_layout; это означает, что вы должны обновлять заголовок при каждом из-
#менении исходного файла. Вместо этого можно воспользоваться заголовком набора дан-
#ных из метаданных файла JSON. Извлеките это значение, присвойте его переменной и ис-
#пользуйте для заголовка карты при определении my_layout.

import json

filename = 'eq_data_30_day_m1.geojson'
with open(filename) as f:
    all_eq_data = json.load(f)

title = all_eq_data['metadata']['title']
print(title)


