from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentintelligenceClient
from azure.ai.documentintelligence.models import AnalyzerDocumentRequest
from ultils.Config import Config

def analize_credit_card(card_url):
    try:
        credential = AzureKeyCredential(Config.KEY)

        documente_intelligrence_client = DocumentintelligenceClient(Config.ENDPOINT, credential)

        card_info = document_Client.begin_analyze_document("prebuilt-id-card", AnalyzerDocumentRequest(document_url=card_url)).result()
        result = card_info.result()    
    
    for document in result.documents:
        fields = document.get('fields', {}  )

        return {
            "card_name": fields.get("CardholderName").value if "CardholderName" in fields else None,
            "bank_name": fields.get("Issuer").value if "Issuer" in fields else None,
            "expiration_date": fields.get("ExpirationDate").value if "ExpirationDate" in fields else None
        }

    except Exception as ex:
        return None