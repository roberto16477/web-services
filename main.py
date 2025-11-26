from zeep import Client

# URL do WSDL do Web Service do DataSUS
WSDL_URL = 'http://paraiso.datasus.gov.br/cep/cep.asmx?WSDL'

def obter_ufs():
    """Chama a função ObterUFs do Web Service e exibe o resultado."""
    print("--- Chamando ObterUFs ---")
    try:
        # Cria o cliente SOAP usando a URL do WSDL
        client = Client(WSDL_URL)

        # Chama a função ObterUFs do serviço
        result = client.service.ObterUFs()

        # Exibe o resultado
        print(f"Tipo de retorno: {type(result)}")
        print(f"Total de UFs encontradas: {len(result)}")
        print("\nPrimeiras 5 UFs:")
        for uf in result[:5]:
            print(f"  - Sigla: {uf.Sigla}, Nome: {uf.Nome}")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == '__main__':
    obter_ufs()