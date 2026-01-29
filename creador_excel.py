import pandas as pd

# Dataframe creation
data = {
    'Piezas': ['Pata', 'Tablero', 'Puerta', 'Estante', 'Panel lateral'],
    'Centimetros': [40, 60, 80, 30, 50],
}

df = pd.DataFrame(data)

# Export to Excel
df.to_excel('piezas_muebles.xlsx', index=False)