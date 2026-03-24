import requests

def extract():
    """
    extraer data de randomuser
    """
    URL = "https://restcountries.com/v3.1/region/America"
    response = requests.get(URL)
    
    try:
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error en la extracción: {e}")
        return []
    