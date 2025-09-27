import requests

url = "https://auth-api.orochi.network/graphql"

headers = {
    'accept': '*/*',
    'accept-encoding': 'gzip',
    'accept-language': 'en-US,en;q=0.9',
    'connection': 'keep-alive',
    'content-type': 'application/json',
    'host': 'auth-api.orochi.network',
    'origin': 'https://auth.orochi.network',
    'referer': 'https://auth.orochi.network/',
    'sec-ch-ua': '"Google Chrome";v="135", "Not-A.Brand";v="8", "Chromium";v="135"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36',
    'x-orochi-client-id': 'iFvBuwOVtJcrn3IqRySz',
}

data = {
    "operationName": "UserSendOTP",
    "variables": {
        "email": "boluclac@minlin.xyz",
        "recaptchaToken": "recaptchaToken"
    },
    "query": """
    mutation UserSendOTP($recaptchaToken: String!, $email: String!) {
        userSendOTP(recaptchaToken: $recaptchaToken, email: $email)
    }
    """
}

response = requests.post(url, json=data, headers=headers,verify=False)

# Print the response
print(response.json())
