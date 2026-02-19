import hashlib, json
from pathlib import Path
from web3 import Web3
from web3.exceptions import ContractLogicError

BASE = Path(__file__).parent
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

CONTRACT_ADDRESS = "0x076d24c77254A3E9E15cF6741D14C18faedDEf88"
with open(BASE / "abi.json", "r") as f:
    CONTRACT_ABI = json.load(f)

SERVER_ID = "Dhana-Forensics-Node-01"
LOG_FILE_PATH = BASE / "system_logs.txt"
contract = w3.eth.contract(address=CONTRACT_ADDRESS, abi=CONTRACT_ABI)

def verify_logs():
    # connectivity & contract sanity checks
    if not w3.is_address(CONTRACT_ADDRESS):
        print(f"[error] {CONTRACT_ADDRESS} is not a valid address.")
        return
    if not w3.is_connected():
        print("[error] Cannot reach Ganache at 127.0.0.1:8545.")
        return
    #if w3.eth.get_code(CONTRACT_ADDRESS) in (b"", b"\x00"):
      #  print("[error] No contract at this address. Did Ganache restart? Re‑deploy and update CONTRACT_ADDRESS.")
       # return

    # hash local file
    with open(LOG_FILE_PATH, "rb") as f:
        current_hash = hashlib.sha256(f.read()).hexdigest()
    print(f"Current File Hash: {current_hash}")

    # fetch last on-chain hash
    try:
        blockchain_hash = contract.functions.getLatestHash(SERVER_ID).call()
    except ContractLogicError as e:
        if "No records found" in str(e):
            print("[warn] No blockchain records for this server yet. Run agent.py once to seed the first hash.")
            return
        print(f"[error] Contract reverted: {e}")
        return
    except Exception as e:
        print(f"[error] Blockchain read failed: {e}")
        return

    print(f"Blockchain Hash:   {blockchain_hash}")
    if current_hash == blockchain_hash:
        print("✅ VERIFICATION SUCCESS: Logs are authentic.")
    else:
        print("❌ VERIFICATION FAILED: Local file does not match blockchain!")

if __name__ == "__main__":
    verify_logs()
