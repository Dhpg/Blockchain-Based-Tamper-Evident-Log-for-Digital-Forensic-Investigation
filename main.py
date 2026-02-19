import json
from fastapi import FastAPI
from pydantic import BaseModel
from web3 import Web3

# 1. Initialize FastAPI
app = FastAPI()

# 2. Connect to Ganache
# Make sure this port matches your Ganache (usually 7545 or 8545)
ganache_url = "http://127.0.0.1:8545"
w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8545'))

# 3. Blockchain Credentials
# Replace these with your actual details from Remix/Ganache
CONTRACT_ADDRESS = "0x076d24c77254A3E9E15cF6741D14C18faedDEf88" 
with open("abi.json", "r") as f:
    CONTRACT_ABI = json.load(f)
    

# Use the FIRST account address and private key from Ganache
account_address = "0xB28C7A203A624Bea8324F60Fe11dbf08CDe517db"
private_key = "0xa68b948474a230f23def0e07f66415d93bfbaa8e3e3a79ba08e4b8ff866aa555"

contract = w3.eth.contract(address=CONTRACT_ADDRESS, abi=CONTRACT_ABI)

# 4. Data Model for the Agent
class LogRequest(BaseModel):
    server_id: str
    log_hash: str
    metadata: str

# 5. The Endpoint
@app.post("/submit-log")
async def submit_log(request: LogRequest):
    """Receives JSON from agent.py and sends it to the Blockchain"""
    
    server_id = request.server_id
    log_hash = request.log_hash
    metadata = request.metadata

    # Get the latest transaction count for the account
    nonce = w3.eth.get_transaction_count(account_address)
    
    # Build the transaction to call the Smart Contract function
    tx = contract.functions.commitLogHash(
        server_id, 
        log_hash, 
        metadata
    ).build_transaction({
        'from': account_address,
        'nonce': nonce,
        'gas': 2000000,
        'gasPrice': w3.to_wei('20', 'gwei')
    })

    # Sign and Send
    signed_tx = w3.eth.account.sign_transaction(tx, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
    
    return {
        "status": "Success", 
        "transaction_id": tx_hash.hex(),
        "block": w3.eth.get_block('latest')['number']
    }