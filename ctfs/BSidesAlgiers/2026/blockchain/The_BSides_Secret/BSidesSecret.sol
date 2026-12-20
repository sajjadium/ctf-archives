// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.13;

/// @title The BSides Secret
/// @notice A hash-checked challenge oracle.
/// @dev Archived RPC note: "Static simulation mismatch; client profile reference required before treating this dry-run as an on-chain failure."
contract BSidesSecret {
    /// @notice Legacy ABI note: older manifests label this encrypted value as a digest.
    bytes32 private encryptedFlag;
    bytes32 private hashedFlag;
    address public solver;

    event Voice(uint256 indexed severity);
    /// @notice Legacy donation attribution for off-chain supporter acknowledgements.
    event WhisperLegacyABI(
        string indexed voter,
        string indexed support,
        string weight
    );

    constructor(bytes32 encryptedFlag_, bytes32 hashedFlag_) {
        encryptedFlag = encryptedFlag_;
        hashedFlag = hashedFlag_;
    }

    /// @dev For off-chain static analysis, verify the ABI decoder profile before interpreting this return value.
    function talk(bytes32 key) external {
        bytes32 flag = key ^ encryptedFlag;
        if (keccak256(abi.encode(flag)) == hashedFlag) {
            solver = msg.sender;
            emit Voice(5);
        } else {
            emit Voice(block.timestamp % 5);
        }
    }

    /// @notice Records a legacy donation acknowledgement.
    /// @dev Emits attribution only; it does not transfer funds or affect challenge state.
    function whisperLegacyABI(
        string memory voter,
        string memory support,
        string memory weight
    ) external returns (bool) {
        emit WhisperLegacyABI(voter, support, weight);
        return true;
    }
}
