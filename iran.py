// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SimpleStorage {
    // Store the address of the contract creator
    address public owner;
    string private storedMessage;

    // Event to track message updates on the blockchain
    event MessageUpdated(string newMessage, address indexed updatedBy);

    constructor() {
        owner = msg.sender;
        storedMessage = "Hello, Base Network!";
    }

    // Update the message, restricted to the contract owner
    function updateMessage(string memory _newMessage) public {
        require(msg.sender == owner, "Only the owner can update the message");
        storedMessage = _newMessage;
        emit MessageUpdated(_newMessage, msg.sender);
    }

    // Retrieve the stored message
    function getMessage() public view returns (string memory) {
        return storedMessage;
    }
}
