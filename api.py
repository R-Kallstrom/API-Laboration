import requests
import time

#Time-critical API.
# Flow:
#  1) Fetch a token
#  2) Verify it within the deadline to obtain a token-specific secret
#  3) Exchange token + secret for a flag before it expires.

base_url = "http://10.3.10.104:3000"

def TokenResponse():
    try:
        response = requests.get(base_url)
        print("[+] Connection established to:", base_url)
        try:
            url = f"{base_url}/api/token"
            print("[+] Sending POST request to acquire API token from", url)
            token_response = requests.post(url)
            json_resp = token_response.json()
            print("[+] Aquired token:", json_resp["token"])

        except KeyError:
            return ErrorResponse(token_response.status_code)
        else:
            return VerifyResponse(json_resp["token"])
    except:
        print("[!] No connection to API established. Code:", response.status_code)


def VerifyResponse(token):
    try:
        headers = {
            "Authorization": "Bearer " + str(token)
        }
        verify_response = requests.post(f"{base_url}/api/verify", headers=headers)
        verify_secret = verify_response.json()
        print("[+] Verify status:", verify_secret["status"], "| Secret:", verify_secret["secret"])

        #Handle API-level error
        if "error" in verify_secret:
            return ErrorResponse("Verify", verify_response.status_code)
        
    except KeyError:
        return print("Invalid JSON response")
    else:
        return FlagRequest(token,verify_secret["secret"])

def FlagRequest(token, secret):
    try:
        headers = {
            "Authorization": "Bearer "+ str(token)
        }

        secret_json = {'secret': str(secret)}
        print("[+] Sending Token:", token, "and Secret:", secret, "to", f"{base_url}/api/flag")
        flag_response = requests.post(f"{base_url}/api/flag", headers=headers, json=secret_json)
        maybe_flag = flag_response.json()

        #Handle API-level error
        if "error" in maybe_flag:
            return ErrorResponse("Flag", flag_response.status_code)
        
    except KeyError:
        return print("Invalid JSON response")
    else:
        return FlagResponse(maybe_flag)

def FlagResponse(flag):
    print(f"[+] Acquired flag: {flag["flag"]}")

def ErrorResponse(instance, Error):
# Error handling
    match Error:
        case 400 if instance == "Verify":
            print("[!] Verification failed")
        case 400 if instance == "Flag":
            print("[!] Token not verified or window passed")
        case 401:
            print("[!] Missing Authorization header")
        case 403:
            print("[!] Wrong secret")
        case 404:
            print("[!] Token missing/unknown")
        case 408:
            print("[!] Claim window passed")
        case 409:
            print("[!] Token already used")
        case 410:
            print("[!] Token expired")



start = time.time()
TokenResponse()
end = time.time()
print("Runtime: ", end - start)