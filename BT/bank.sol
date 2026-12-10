
 // SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Bank {

    uint public balance;

    // Deposit Money
    function deposit() public payable {
        require(msg.value > 0, "Enter valid amount");
        balance += msg.value;
    }

    // Withdraw Money
    function withdraw(uint amount) public {
        require(amount > 0, "Invalid amount");
        require(amount <= balance, "Insufficient balance");

        balance -= amount;
        payable(msg.sender).transfer(amount);
    }

    // Show Balance
    function showBalance() public view returns (uint) {
        return balance;
    }
}
