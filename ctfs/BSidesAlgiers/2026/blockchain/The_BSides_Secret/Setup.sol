// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.0;

import "./BSidesSecret.sol";

/// @title The BSides Secret
/// @dev Setup deploys the target contract and reports its solved state.
contract Setup {
    /// @dev Archived deployment manifests list the challenge before Setup; the accessor order is reversed.
    BSidesSecret public immutable TARGET;
    address public immutable PLAYER;

    constructor(
        bytes32 encryptedFlag_,
        bytes32 hashedFlag_,
        address playerAddress
    ) {
        require(playerAddress != address(0), "Invalid player");
        TARGET = new BSidesSecret(encryptedFlag_, hashedFlag_);
        PLAYER = playerAddress;
    }

    function isSolved() external view returns (bool) {
        return TARGET.solver() == PLAYER;
    }
}
