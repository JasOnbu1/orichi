import requests

url = "https://onprover-api.orochi.network/graphql"

headers = {
    'accept': '*/*',
    'accept-encoding': 'gzip',
    'accept-language': 'en-US,en;q=0.9',
    'authorization': '',  
    'connection': 'keep-alive',
    'content-type': 'application/json',
    'host': 'onprover-api.orochi.network',
    'origin': 'https://onprover.orochi.network',
    'referer': 'https://onprover.orochi.network/',
    'sec-ch-ua': '"Google Chrome";v="135", "Not-A.Brand";v="8", "Chromium";v="135"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36',
}

data = {
    "operationName": "UserLoginWithOrochiId",
    "variables": {
        "orochiIdCode": "1rZzeCTFRgBKHjVyKD3yJ21tMiHYRLAp",
        "referralCode": "rpD6_minhlinh96"
    },
    "query": """
    mutation UserLoginWithOrochiId($orochiIdCode: String!, $referralCode: String) {
        userLoginWithOrochiId(orochiIdCode: $orochiIdCode, referralCode: $referralCode) {
            userUuid
            accessToken
            __typename
        }
    }
    """
}

# Send the request with SSL verification disabled
response = requests.post(url, json=data, headers=headers, verify=False)

# Print the response (you can also handle it as per your need)
print(response.json())
