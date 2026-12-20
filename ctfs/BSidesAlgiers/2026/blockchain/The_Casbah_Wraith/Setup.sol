// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.0;

import "./CasbahCrypt.sol";

/// @title Shellmates: The Casbah Wraith
/// @notice A fictional Shellmates treasury challenge at BSides Algiers.
contract Setup {
    CasbahCrypt public immutable TARGET;
    address immutable public playerAddress;

    constructor(address playerAddress_) payable {
        TARGET = new CasbahCrypt{value: msg.value}(playerAddress_);
        playerAddress = playerAddress_;
    }

    function isSolved() external view returns (bool) {
        return address(TARGET).balance == 0;
    }
}
