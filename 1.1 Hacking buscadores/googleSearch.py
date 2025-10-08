import requests

class GoogleSearch:
    def __init__(self, api_key, engine_id):
        '''
        Inicializa una nueva instancia de GoogleSearch.
        '''
        self.api_key = api_key
        self.engine_id = engine_id

    def search(self, query, start_page=1, pages=1, lang='lang_es'):
        '''
        Realiza una búsqueda en Google usando su API.
        '''
        final_results = []
        results_per_page = 10

        for page in range(pages):
            start_index = (start_page - 1) * results_per_page + 1 + (page * results_per_page)
            URL = f'https://www.googleapis.com/customsearch/v1?key={self.api_key}&cx={self.engine_id}&q={query}&start={start_index}&lr={lang}'
            response = requests.get(URL, verify=False)

            if response.status_code == 200:
                data = response.json()
                results = data.get('items', [])
                if results:
                    cresults = self.custom_results(results)
                    final_results.extend(cresults)
                else:
                    print(f'No se encontraron resultados para la página {page + 1}')
            else:
                print(f'Error al consultar la página {page + 1}: HTTP:{response.status_code}')
                break
        return final_results

    def custom_results(self, results):
        '''
        Filtra los resultados de la consulta.
        '''
        custom_results = []
        for r in results:
            cresults = {
                'title': r.get('title'),
                'description': r.get('snippet'),
                'link': r.get('link')
            }
            custom_results.append(cresults)
        return custom_results
