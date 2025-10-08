from dotenv import load_dotenv
import os
from googleSearch import GoogleSearch

load_dotenv()

#Leemos la clave API (máximo 100 peticiones/día)
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')

#Leemos el identificador del buscador
SEARCH_ENGINE_ID = os.getenv('SEARCH_ENGINE_ID')


#query = 'filetype:sql "MySQL dump" (pass|password|passwd|pwd)'
query = 'Adidas'

gsearch = GoogleSearch(GOOGLE_API_KEY, SEARCH_ENGINE_ID)

resultados = gsearch.search(query, pages=2)
print(resultados)