// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/// @notice Guess the famous number.
/// I am the smallest number that can be written as the sum of
/// two positive cubes in two different ways.
contract Guess {
    // keccak256(abi.encode(<the number>)), so the source doesn't give it away
    bytes32 private constant ANSWER =
        0x76771c02f9df833c35efe606b1301d192e9d94d2e76a17acdf31b47424f1a210;

    bool public solved;

    function guess(uint256 n) external {
        require(keccak256(abi.encode(n)) == ANSWER, "nope");
        solved = true;
    }
}
