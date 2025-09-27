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
    "operationName": "UserSignInWithEmail",
    "variables": {
        "email": "contabua23@minlin.xyz",
        "token": "JmLp3wkYpgwM",
        "redirectUrl": "https://onprover.orochi.network"
    },
    "query": """
    mutation UserSignInWithEmail($email: String!, $token: String!, $redirectUrl: String!) {
        userSignInWithEmail(email: $email, token: $token, redirectUrl: $redirectUrl)
    }
    """
}

# Send the request with SSL verification disabled
response = requests.post(url, json=data, headers=headers, verify=False)

# Print the response (you can also handle it as per your need)
print(response.json())
