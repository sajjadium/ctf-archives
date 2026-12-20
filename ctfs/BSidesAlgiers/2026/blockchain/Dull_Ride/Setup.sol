// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import {Guess} from "./DullRide.sol";

contract Setup {
    Guess public guessContract;

    constructor() {
        guessContract = new Guess();
    }

    
    function isSolved() external view returns (bool) {
        return guessContract.solved();
    }
}
