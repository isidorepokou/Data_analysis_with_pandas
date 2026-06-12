import pandas as pd


clean_data = pd.read_excel("students_info.xlsx")

annual_result = pd.read_excel("annual.xlsx")
a = annual_result.copy()

a = a.drop(columns=[a.columns[0], a.columns[1]])

a['rang'] = (
    a.groupby('niveau')[a.columns[-4]]
    .rank(ascending=False).astype(int)
)
annual_list = pd.merge(
    clean_data, a[[a.columns[0], a.columns[-2], a.columns[-1]]],
    on=a.columns[0], how='inner'
    )

annual_list['moy_trim3'] = annual_list['moy_trim3'].round(2)

annual_list.insert(0, 'ID', range(1, len(annual_list) + 1))
annual_list = annual_list.drop(columns=annual_list.columns[-5])

annual_list.loc[495] = [496, '20035803X', 'OUATTARA', 'DOH KASSOUM', 'M',
                        '22/11/2008', 'IVOIRIENNE', '2NDE C', 'NRED', 'ESP',
                        12.2, 5]
# rename a column
annual_list.columns.values[7] = 'classe'
annual_list['dist'] = ''
annual_list['periode'] = '2025-2026 3ème TRIMESTRE'


annual_list['etablissement'] = 'Collège privé Domigban'

annual_list.to_excel("liste_nominative_annuelle.xlsx", index=False)
print(annual_list)
