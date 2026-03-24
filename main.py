from tasks.extract import extract
from tasks.transform import transform
from tasks.load import load
from tabulate import tabulate

def main():
    data = extract()
    if not data:
        print("No se pudo extraer la data.")
        return
    
    clean_data = transform(data)
    
    headers = ["Nombre del Pais", "Capital", "Region", "Poblacion"]
    print(tabulate(clean_data, headers=headers))
    
    row_inserted = load(clean_data)
    print(f'Se insertaron {row_inserted} registros en la base de datos.')
    
if __name__ == "__main__":
    main()