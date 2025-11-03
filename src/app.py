import streamlit as st
from services.blob_service import upload_blob


def configure_interface():
    st.title("Upload de Arquivo DIO - Desafio 1 - Azure - Fake Docs")
    uploaded_file = st.file_uploader("Escolha um arquivo", type=["png","jpg","jpeg"])


    if uploaded_file is not None:
        fileName = uploaded_file.name
        #Envirar para o Azure Blob Storage
        blob_url = upload_blob(uploaded_file, fileName)
        if blob_url:
            st.write(f"Arquivo {fileName} enviado com sucesso para o Azure Blob Storage.")
            credits_card_info = ""#Chamar a função que retorna as informações do cartão de crédito
            show_image_and_validation(blob_url, credits_card_info)
        else:
            st.write("Erro ao enviar o arquivo {fileName} para o Azure Blob Storage.")   

def show_image_and_validation(blob_url, credit_card_info):
    st.image(blob_url, caption="Imagem enviada", use_column_width=True)
    st.white("Resultado da Validação:")
    if credit_card_info and credit_card_info["card_name"]:
      st.markdown(f"<h1 style='color: green;'>Cartão Válido</h1>", unsafe_allow_html=True)
      st.write(f"Nome do Titular: {credit_card_info['card_name']}")    
      st.write(f"Bamco Emissor: {credit_card_info['bank_name']}")
      st.write(f"Data de validade: {credit_card_info['expiration_date']}")
    else:
      st.markdown(f"<h1 style='color: red;'>Cartão Inválido</h1>", unsafe_allow_html=True)
      st.write("CARTÃO INVÁLIDO.")

if __name__ == "__main__":
    configure_interface()