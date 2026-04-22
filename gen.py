import hashlib
import os

def generate_key():
    os.system('clear')
    print(f"      ✨ KO'S KEY GENERATOR (V12 PRO) ✨")
    print(f"==========================================")
    
    # ၁။ User ဆီက Device ID ကို တောင်းပါ
    u_id = input("[+] Enter User Device ID: ")
    
    # ၂။ Ko ပေးချင်တဲ့ သက်တမ်းကုန်မည့်ရက်ကို ရိုက်ပါ (Format: YYYY-MM-DD)
    u_expiry = input("[+] Enter Expiry Date (YYYY-MM-DD): ")
    
    # ၃။ Key ထုတ်ပေးသည့် Logic
    secret_salt = "KO_SECRET_777"
    raw_data = f"{u_id}|{u_expiry}|{secret_salt}"
    activation_key = hashlib.md5(raw_data.encode()).hexdigest()[:12].upper()
    
    print(f"==========================================")
    print(f"[✔] Generated Success!")
    print(f"[✔] User ID     : {u_id}")
    print(f"[✔] Expiry Date : {u_expiry}")
    print(f"[✔] Activation Key : {activation_key}")
    print(f"==========================================")
    print(f"\n[!] ဒီ အချက်အလက် (၃) ခုလုံးကို User ဆီ ပို့ပေးလိုက်ပါ Ko။")

if __name__ == "__main__":
    generate_key()
