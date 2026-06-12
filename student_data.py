import pandas as pd
# import numpy as np

student_data = pd.read_excel("student_data.xlsx")
t3 = pd.read_excel("student_data/CONTROLE_MOYENNES_T3.xls")

columns = student_data.columns
student_data = student_data.dropna(subset='Classe').reset_index()

clean_data = student_data[[
    columns[0], columns[1], columns[2], columns[4], columns[9],
    columns[12], columns[6], columns[4], columns[19], columns[7]
    ]]
clean_data.columns = clean_data.columns.str.lower()

student_list = pd.merge(
    clean_data,
    t3[[t3.columns[0], t3.columns[23], t3.columns[24]]],
    on=t3.columns[0],
    how='inner'
    )

student_list['rang'] = (
    student_list.groupby(student_list.columns[6])[student_list.columns[-2]]
    .rank(ascending=False).astype(int)
    )
student_list.insert(0, 'ID', range(1, len(student_list)+1))

student_list.columns.values[8] = 'gen'
student_list = student_list.drop(columns=student_list.columns[8])

student_list.loc[495] = [496, '20035803X', 'OUATTARA', 'DOH KASSOUM', 'M',
                         '22/11/2008', 'IVOIRIENNE', '2NDE C', 'NRED', 'ESP',
                         12.12, 5, ]
# a = student_list['moy_trim3']
# conditions = [
#         (a <= 20 & a >= 16),
#         (a >= 14),
#         (a >= 12),
#         (a >= 10)
#         ]
# choices = [
#         'Très bien',
#         'Bien',
#         'Assez bien',
#         'pasable'
#         ]

student_list['DIST'] = ''
student_list['periode'] = '2025-2026 3ème TRIMESTRE'


student_list['etablissement'] = 'Collège privé Domigban'

student_list.to_excel("liste_nominative_3è_trim.xlsx", index=False)
clean_data.to_excel("students_info.xlsx", index=False)
print(columns, (lambda x: [i for i in range(len(x))])(columns))
print(clean_data)
print(t3.columns, (lambda x: [i for i in range(len(x))])(t3.columns))

print(student_list)
