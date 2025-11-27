from zeep import Client

WSDL_URL = 'http://paraiso.datasus.gov.br/cep/cep.asmx?WSDL'

def obter_endereco_por_cep(cep: str):
    # Chama a função ObterEnderecoPorCEP do Web Service e exibe o resultado.
    print(f"--- Chamando ObterEnderecoPorCEP para o CEP: {cep} ---")
    try:
        #Cria o cliente SOAP
        client = Client(WSDL_URL)

        # Chama a função ObterEnderecoPorCEP do serviço
        # O Web Service espera o parâmetro chamado 'codigo'
        result = client.service.ObterEnderecoPorCEP(codigo=cep)
        
        '''print("\n--- Resultado Bruto ---")
        print(result)
        print("-----------------------\n")'''

        if result is not None:
            print("Endereço encontrado:")
            print(f"  - CEP: {result.Codigo}")
            print(f"  - Logradouro: {result.Logradouro}")
            print(f"  - Bairro: {result.Bairro}")
            print(f"  - Município: {result.Cidade}")
            print(f"  - UF: {result.UF}")
        else:
            print(f"CEP {cep} não encontrado.")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == '__main__':
    CEP_EXEMPLO = '88340055'
    obter_endereco_por_cep(CEP_EXEMPLO)