from web3 import Web3
import json

# 1. Connection to Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

# --- PASTE YOUR DATA FROM GANACHE HERE ---
account = "0xB28C7A203A624Bea8324F60Fe11dbf08CDe517db"
private_key = "0xa68b948474a230f23def0e07f66415d93bfbaa8e3e3a79ba08e4b8ff866aa555"
# -----------------------------------------

# 2. Load the Interface Files
with open("abi.json", "r") as f:
    abi = json.load(f)
with open("bytecode.txt", "r") as f:
    bytecode = f.read().strip()

print("🚀 Deploying to Ganache...")

# 3. Create the Contract Object
Contract = w3.eth.contract(abi=abi, bytecode=bytecode)

# 4. Build the Deployment Transaction
nonce = w3.eth.get_transaction_count(account)
transaction = Contract.constructor().build_transaction({
    "chainId": 1337,  # Default Ganache Chain ID
    "gas": 2000000,
    "gasPrice": w3.to_wei("20", "gwei"),
    "from": account,
    "nonce": nonce,
})

# 5. Sign and Send
signed_txn = w3.eth.account.sign_transaction(transaction, private_key=private_key)
tx_hash = w3.eth.send_raw_transaction(signed_txn.raw_transaction)

# 6. Wait for the block to be mined
receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("-" * 30)
print(f"✅ SUCCESS! Contract Deployed.")
print(f"CONTRACT_ADDRESS = '{receipt.contractAddress}'")
print("-" * 30)
print("Copy the address above and update main.py and verify.py!")