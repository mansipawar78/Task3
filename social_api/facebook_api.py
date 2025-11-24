import requests

PAGE_ID = "122103049689127023"
PAGE_ACCESS_TOKEN ="EAA7pGAZBWCVwBQO4Lka0tpRrMs17J3dcyQOVAC1IZBDrfbiKT7IkQjpvJXFAXplIbP7v13j4nTxwyNdcdnah3oMZCVlrtKiWjAcOxtiIbEIKw3OtzkO40RYr6jx1BBCEChgEQ1yDDV22oqlHLGbHZB3jRasZC0NMTN0pw0BbXxHG5vjrDXzD02fQBSaOtljSHCoLirpPgHwvMe6ZCMFud6qlmQrv1T8H4qHZB3A0eVGYRZCOmJZB61wTIFjFnpS5ZAIJLvAoMyfeZCNSTCaef3o"

def post_to_facebook(content):
    url = f"https://graph.facebook.com/v17.0/{PAGE_ID}/feed"

    payload = {
        "message": content,
        "access_token": PAGE_ACCESS_TOKEN
    }

    response = requests.post(url, data=payload)
    return response.json()
