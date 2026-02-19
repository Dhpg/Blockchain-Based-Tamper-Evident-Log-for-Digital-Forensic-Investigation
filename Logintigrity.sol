// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract LogIntegrity {
    // This structure holds the evidence
    struct LogEntry {
        string logHash;    // The SHA-256 fingerprint from your Agent
        uint256 timestamp; // When it was recorded on-chain
        string metadata;   // e.g., "Web-Server-01" or "SystemLogs"
    }

    // A mapping acts like a database: ServerName => List of Log Entries
    mapping(string => LogEntry[]) private logHistory;

    // This function records the hash. It is the "Commit" part of your abstract.
    function commitLogHash(string memory _serverID, string memory _hash, string memory _meta) public {
        logHistory[_serverID].push(LogEntry(_hash, block.timestamp, _meta));
    }

    // This function lets the React Dashboard check the latest recorded hash
    function getLatestHash(string memory _serverID) public view returns (string memory) {
        uint256 count = logHistory[_serverID].length;
        require(count > 0, "No records found for this server");
        return logHistory[_serverID][count - 1].logHash;
    }
}