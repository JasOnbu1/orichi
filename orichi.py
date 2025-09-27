import asyncio
import random
import re
import sys
from asyncio import Semaphore
from datetime import datetime
from io import BytesIO
from curl_cffi.requests import AsyncSession
from eth_account import Account
from eth_account.messages import encode_defunct
from loguru import logger
from web3 import AsyncWeb3
from random_username.generate import generate_username
import csv
import os
Account.enable_unaudited_hdwallet_features()
logger.remove()
logger.add(
    sys.stdout,
    colorize=True,
    format="<g>{time:HH:mm:ss:SSS}</g> | <c>{level}</c> | <level>{message}</level>",
)

EMAIL_DOMAINS  = [
            "wibucrypto.pro", "oishi.sbs", "zerexvnz.cfd", "pocari.space", "vegmail.xyz", 
            "ginyumail.xyz", "mailnao.xyz", "pigpog.xyz", "wenlo.xyz", "genlola.xyz",
            "animoca.xyz", "mavmail.xyz", "nearmail.xyz", "nfpmail.xyz", "acemail.xyz",
            "zengmail.xyz", "nodepayy.xyz", "idnmail.xyz", "jtexmall.xyz", "salsabilfoundation.org",
            "kaneapp.top", "melvinscharity.org", "d3code.my", "energyinstitue.forum", "gptlearning.info",
            "wibudaos.fun", "code2earn.xyz", "tiptip.lol", "pixelstorm.org", "nftmail.digital",
            "reverb.quest", "angelswat.xyz", "blueskytech.forum", "mindink.sbs", "bytenest.cfd",
            "codespark.my", "tuanhoang.xyz", "coolbin.xyz", "ubismxc.homes", "gatm.pics",
            "grimoire.sbs", "ftmo.my", "heliosacademy.forum"
]


class Mail:
    def __init__(self, username, proxy=None):
        self.username = username
        self.http = AsyncSession(timeout=120, proxy=proxy)
        self.codeMail = None

    async def get_code(self):

        for i in range(10):
            try:
                response = await self.http.get(f"https://tmail.wibucrypto.pro/api/messages/{self.username}/ASxzIlNq7Tc5rwMORmGh")
                json_data = response.json()
                mail_content = json_data[0]['content']

                pattern = r'https://auth\.orochi\.network\?token=([\w-]+)'
                
                match = re.search(pattern, str(mail_content))
                if match:
                    self.codeMail = match.group(1)  # The captured token is the first group
                    return True
            except Exception as e:
                logger.error(f"Error fetching email code: {e}")
            await asyncio.sleep(10)
        return False 
    

class Orichi:
    def __init__(
        self,
        ref_code,
        proxy: str = "http://d01c0b4c73953dada580__cr.af,al,dz,ad,aq,ar,am,au,at,bs,bh,bd,by,be,bo,br,bg,kh,ca,ky,cl,cn,cr,hr,cu,cy,cz,ci,ec,eg,ee,fi,fr,ge,de,gh,gr,gl,gt,hk,hu,is,in,ir,iq,im,il,it,jm,jp,jo,kz,ke,la,lv,lb,li,lu,mo,my,mv,mt,mx,mc,mn,ma,mm,nl,ni,ng,no,om,pk,pa,pg,py,pe,ph,pl,pt,pr,qa,cg,ro,ru,kn,sa,sn,rs,sc,sg,sk,si,za,kr,es,lk,se,ch,tw,tz,th,tt,tn,tr,ua,ae,gb,us,uy,uz,ve,vn,zm,xk:9ac7e90dfc0a3651@148.251.5.30:823",
    ) -> None:
        self.headers = {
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

        self.http = AsyncSession(
            timeout=30,
            headers=self.headers,
            impersonate="chrome120",
            proxy=proxy,
        )

        self.web3 = AsyncWeb3(
            AsyncWeb3.AsyncHTTPProvider("https://blast.blockpi.network/v1/rpc/public")
        )
        acct, mnemonic = Account.create_with_mnemonic()
        self.accountweb3 = self.web3.eth.account.from_key(acct.key.hex())
        self.ref_code = ref_code

        # Generate random nonce
        self.nonce = None

        # init twitter client
        self.private_key = acct.key.hex()
        self.token = None
        self.walletConnected = False
        emaildomain_cfg = random.choice(EMAIL_DOMAINS)
        self.username = str(generate_username(1)[0])[:10]
        self.tele =  self.username + str(random.randrange(1,9999))  
        self.email = self.tele.lower() +'@'+ emaildomain_cfg
        self.mail_client = Mail(self.email, proxy)
        self.logincode = None
        self.temp_headers = None
        self.bearer_token = None
        self.ref_code  = ref_code
    
    async def send_TOP(self):
        try:
            data = {
                    "operationName": "UserSendOTP",
                    "variables": {
                        "email": self.email,
                        "recaptchaToken": "recaptchaToken"
                    },
                    "query": """
                    mutation UserSendOTP($recaptchaToken: String!, $email: String!) {
                        userSendOTP(recaptchaToken: $recaptchaToken, email: $email)
                    }
                    """
                }

            response = await self.http.post(
                "https://auth-api.orochi.network/graphql", json=data
            )

            if response.status_code == 200:
                response_json = response.json()
                if response_json.get("errors"):
                    logger.error(f"Error sending OTP: {response_json['errors']}")
                    return False
                else:
                    logger.success(f"OTP sent to {self.email}")
                    return True
            else:   
                logger.error(f"Error sending OTP: {response.status_code}")
                return False
        except Exception as e:
            logger.error(f"Error sending OTP: {e}")
            return False
        

    
    async def verify_code(self):
        if not await self.send_TOP():
            return False
        try:
            await self.mail_client.get_code()
            token = self.mail_client.codeMail
            data = {
                        "operationName": "UserSignInWithEmail",
                        "variables": {
                            "email": self.email,
                            "token": token,
                            "redirectUrl": "https://onprover.orochi.network"
                        },
                        "query": """
                        mutation UserSignInWithEmail($email: String!, $token: String!, $redirectUrl: String!) {
                            userSignInWithEmail(email: $email, token: $token, redirectUrl: $redirectUrl)
                        }
                        """
                    }
            response = await self.http.post("https://auth-api.orochi.network/graphql", json=data)
            if response.status_code == 200:
                response_json = response.json()
                if response_json.get("errors"):
                    logger.error(f"Error verifying code: {response_json['errors']}")
                    return False
                else:
                    url = response_json['data']['userSignInWithEmail']
                    match = re.search(r'code=([\w-]+)', url)
                    if match:
                        self.logincode = match.group(1)
                        logger.success(f"Extracted code: {self.logincode}")
                    else:
                        logger.error("Code not found in URL.")
                        return False
                    
                    logger.success(f"Code verified successfully")
                    return True
            else:   
                logger.error(f"Error verifying code: {response.status_code}")
                return False
        except Exception as e:
            logger.error(f"Error verifying code: {e}")
            return False
        
    async def login(self):
        if not await self.verify_code():
            return False
        self.temp_headers = {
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
        try:
            data = {
                    "operationName": "UserLoginWithOrochiId",
                    "variables": {
                        "orochiIdCode": self.logincode,
                        "referralCode": self.ref_code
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

            response = await self.http.post(
                "https://auth-api.orochi.network/graphql", json=data,headers=self.temp_headers
            )

            if response.status_code == 200:
                response_json = response.json()
                if response_json.get("errors"):
                    logger.error(f"Error logging in: {response_json['errors']}")
                    return False
                else:
                    auth_data = response_json["data"]["userLoginWithOrochiId"]
                    self.bearer_token = auth_data["accessToken"]
                    self.temp_headers.update({"authorization": f"Bearer {self.bearer_token}"})
                    logger.success(f"Logged in successfully. Bearer token set.")
                    return True
            else:
                logger.error(f"Error logging in: {response.status_code}")
                return False
        except Exception as e:
            logger.error(f"Error logging in: {e}")
            return False

    async def sign_message(self, message):
        try:
            encoded_msg = encode_defunct(text=message)
            signed = Account.sign_message(encoded_msg, private_key=self.private_key)
            final_signature = '0x'+signed.signature.hex()
            return final_signature
        except Exception as e:
            logger.error(f"Error signing message: {e}")
            return None
        
    async def get_message(self):
        if not await self.login():
            return False
        try:
            data = {
                            "operationName": "cryptoWalletWithNone",
                            "variables": {},
                            "query": "query cryptoWalletWithNone {\n  cryptoWalletWithNone\n}"
                        }

            response = await self.http.post(
                "https://auth-api.orochi.network/graphql", json=data, headers=self.temp_headers
            )

            if response.status_code == 200:
                response_json = response.json()
                if response_json.get("errors"):
                    logger.error(f"Error getting message: {response_json['errors']}")
                    return False
                else:
                    message = response_json["data"]["cryptoWalletWithNone"]
                    logger.success(f"Message retrieved: {message}")
                    return message
            else:
                logger.error(f"Error getting message: {response.status_code}")
                return False
        except Exception as e:
            logger.error(f"Error getting message: {e}")
            return False


    async def connect_wallet(self):
        message = await self.get_message()
        signature = await self.sign_message(message)
        try:
            data = {
                "operationName": "UserConnectCryptoWallet",
                "variables": {
                    "signature": signature,
                    "address": self.accountweb3.address
                },
                "query": """
                mutation UserConnectCryptoWallet($signature: String!, $address: String!) {
                userConnectCryptoWallet(signature: $signature, address: $address) {
                    connectCompleted
                    userUuid
                    address
                    __typename
                }
                }
                """
            }

            response = await self.http.post(
                "https://auth-api.orochi.network/graphql", json=data, headers=self.temp_headers
            )

            if response.status_code == 200:
                response_json = response.json()
                if response_json.get("errors"):
                    logger.error(f"Error connecting wallet: {response_json['errors']}")
                    return False
                else:
                    logger.success(f"Wallet connected successfully")
                    return True
            else:
                logger.error(f"Error connecting wallet: {response.status_code}")
                return False
        except Exception as e:      
            logger.error(f"Error connecting wallet: {e}")
            return False
        
    async def save_credentials_to_csv(self, filename="credentials.csv"):
        if not await self.connect_wallet():
            return False
        
        try:
            file_exists = os.path.isfile(filename)

            with open(filename, mode="a", newline="") as file:
                writer = csv.writer(file)

                if not file_exists:
                    writer.writerow(["email", "privatekey"])
                
                writer.writerow([self.email, self.private_key])
            
            logger.success(f"Saved credentials for {self.email} to {filename}")
            return True
        except Exception as e:
            logger.error(f"Failed to save credentials: {e}")
            return False

async def main():
    ref_code = "your_referral_code"  # Replace with your referral code if needed
    proxy = None  # Replace with your proxy if needed

    orichi = Orichi(ref_code, proxy)
    await orichi.save_credentials_to_csv()

if __name__ == "__main__":
    asyncio.run(main())
