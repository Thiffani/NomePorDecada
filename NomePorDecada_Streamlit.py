import requests
import pandas as pd
import streamlit as st


def obter_request(url, params = None):
    """Faz uma requisição get e retorna em JSON"""
    
    try:
        response = requests.get(url, params = params)
        response.raise_for_status()
        return response.json()

    except requests.HTTPError as e:
        print(f"Erro no request: {e}")
        return None
     
def frequencia_nome(name):
    """Obtém um dicionário de frequencia de nomes por década no formato {década: frequencia}"""
    url = f"https://servicodados.ibge.gov.br/api/v2/censos/nomes/{name}"
    dados_nome = obter_request(url) or []
    dict_dados = {
        dados["periodo"].strip("[]").replace(",", "-"): dados["frequencia"]
        for dados in dados_nome[0].get("res", [])
    }
    df = pd.DataFrame.from_dict(dict_dados, orient="index", columns=["Frequência"])
    df.index.name = "Década"

    return df

    
def main():
    st.title("Web API")
    st.header("Dados API IBGE")
    in_name = st.text_input("Digite um nome")
    if not in_name:
        st.stop()

    df = frequencia_nome(in_name)
    col1, col2 = st.columns([0.3, 0.7])
    with col1:
        st.write("Frequência por decada")
        st.dataframe(df)
    with col2:
        st.write("Gráfico de linha")
        st.line_chart(df)

if __name__ == "__main__":
    main()
    