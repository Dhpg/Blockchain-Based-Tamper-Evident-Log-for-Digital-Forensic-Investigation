# Blockchain-Based-Tamper-Evident-Log-for-Digital-Forensic-Investigation
In this work we present a new infrastructure for log integrity preservation which does not depend upon trusted third parties or specialized hardware. The system uses a blockchain to store non-repudiable proofs of existence for all generated log records.

Running the project

Step 1 .Install the Python dependencies

Step 2 .Start Ganache - Desktop application 
             2.1 Open Ganache UI and select Quickstart.
             2.2 Ensure the RPC Server is running on http://127.0.0.1:8545.

Syep 3. Deployment
             3.1 Configure credentials:
                    -  Open deploy.py.
                    -  Paste your first Ganache Account Address and Private Key into the designated variables.
             3.2 Deploy the Smart Contract:
                    - Note: Copy the CONTRACT_ADDRESS printed in the terminal.
                    - Update the CONTRACT_ADDRESS variable in main.py, agent.py, and verify.py.

Step 4. Running the Project
Follow this sequence in separate terminal windows:
               4.1. Start the Backend (FastAPI)
               4.2. Start the Monitoring Agent
               4.3. Generate a Log Change
                       - Open system_logs.txt.
                       - Add a new line of text and Save.
                       - Observe the Agent terminal for a Success message.

Step 5. Verify Integrity
Testing Tamper Detection 
                5.1 Stop the agent.py.
                5.2 Manually modify a previous entry in system_logs.txt and save.
                5.3 Run python verify.py.
                5.4 The system will output: "WARNING: TAMPERING DETECTED!"
