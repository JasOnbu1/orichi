import requests

url = "https://onprover-api.orochi.network/graphql"

headers = {
    "accept": "*/*",
    "accept-language": "en-US,en;q=0.9",
    "authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJpZCI6Ijg0NjUwIiwidXVpZCI6IjYzMTQ4ZWIwLTM2ZGYtNDIyYS1iM2EwLTEyMzNiODE4YWQ2YSIsInVzZXJuYW1lIjoiMHhlY2VkMmQzYTI2MjdmMDcyM2I5ZmIwNThiNWNmYmM4OGY0MjliYzAwIiwiYmFuVW50aWwiOm51bGwsImlzQWN0aXZlIjp0cnVlLCJwcm9maWxlIjpudWxsLCJjcmVhdGVkQXQiOiIyMDI1LTA0LTE4VDE4OjA1OjU2LjMwNFoiLCJ1cGRhdGVkQXQiOiIyMDI1LTA0LTE4VDE4OjA1OjU2LjMwNFoiLCJzaWQiOiJkNWJjZmM3Yy1kZTdlLTRkMTgtOWQ2MC02NTk0MWQ3NGY3ZDkiLCJleHAiOjE3NDc1OTE1NTZ9.BTqhnktD9CoR9fhbonEKMPcCnZeA3K0pStixbCrqBMI",
    "content-type": "application/json",
    "origin": "https://onprover.orochi.network",
    "priority": "u=1, i",
    "referer": "https://onprover.orochi.network/",
    "sec-ch-ua": "\"Google Chrome\";v=\"135\", \"Not-A.Brand\";v=\"8\", \"Chromium\";v=\"135\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-site",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
}

payload = {
    "operationName": "cryptoWalletWithNone",
    "variables": {},
    "query": "query cryptoWalletWithNone {\n  cryptoWalletWithNone\n}"
}

response = requests.post(url, headers=headers, json=payload)

print(response.status_code)
print(response.json())
