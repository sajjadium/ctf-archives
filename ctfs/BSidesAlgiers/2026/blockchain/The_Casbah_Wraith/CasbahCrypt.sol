// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.0;
// [TODO]: replace with the fixed version: 0.8.28

/// @title Shellmates: The Casbah Wraith
/// @notice The sealed reserve contract for the Shellmates BSides event.
contract CasbahCrypt {
    struct Tomb {
        bytes32 epitaph;
        Tomb[] alcoves;
        uint256 ward;
        bytes32 seal;
    }

    uint256 public constant PRIZE_CHEST = 10 ether;
    bytes32 private constant _TRUE_EPITAPH =
        keccak256("SHELLMATES_BSIDES_ALGIERS_CASBAH");

    address public immutable guest;
    address private _statementAuthor;
    bool private _statementClosed;
    uint8 private _descentStage;
    Tomb private _crypt;

    constructor(address guest_) payable {
        require(guest_ != address(0), "invalid guest");
        require(msg.value == PRIZE_CHEST, "incorrect prize chest");
        guest = guest_;

        _crypt.epitaph = keccak256("THE_CASBAH");
        _crypt.alcoves.push();
        _crypt.alcoves.push();

        _crypt.alcoves[0].epitaph = keccak256("NORTH_WING");
        _crypt.alcoves[0].alcoves.push();
        _crypt.alcoves[0].alcoves.push();
        _seedTomb(_crypt.alcoves[0].alcoves[0], keccak256("FALSE_NORTH_A"));
        _seedTomb(_crypt.alcoves[0].alcoves[1], keccak256("FALSE_NORTH_B"));

        _crypt.alcoves[1].epitaph = keccak256("SOUTH_WING");
        _crypt.alcoves[1].alcoves.push();
        _crypt.alcoves[1].alcoves.push();
        _seedTomb(_crypt.alcoves[1].alcoves[0], _TRUE_EPITAPH);
        _seedTomb(_crypt.alcoves[1].alcoves[1], keccak256("FALSE_SOUTH_B"));
    }

    function _seedTomb(Tomb storage tomb, bytes32 epitaph) private {
        tomb.epitaph = epitaph;
        tomb.ward = 1;
        tomb.seal = keccak256(abi.encode(epitaph, uint256(0xB51D35)));
    }

    function readTomb(
        uint256 wing,
        uint256 alcove
    ) external view returns (bytes32 epitaph, uint256 ward, bytes32 seal) {
        require(wing < _crypt.alcoves.length, "unknown wing");
        require(alcove < _crypt.alcoves[wing].alcoves.length, "unknown alcove");
        Tomb storage tomb = _crypt.alcoves[wing].alcoves[alcove];
        return (tomb.epitaph, tomb.ward, tomb.seal);
    }

    function submitStatement() external {
        require(tx.origin == guest, "origin mismatch");
        require(msg.sender != guest, "invalid submitter");
        require(!_statementClosed, "statement closed");

        _statementAuthor = msg.sender;
    }

    function closeStatement() external {
        require(tx.origin == guest, "origin mismatch");
        require(msg.sender == _statementAuthor, "unknown statement");
        require(!_statementClosed, "statement closed");

        _statementClosed = true;
    }

    function enterWing(uint256 wing) external {
        require(_statementClosed, "statement unresolved");
        require(_descentStage == 0, "descent already started");
        require(wing < _crypt.alcoves.length, "unknown wing");

        _crypt = _crypt.alcoves[wing];
        _descentStage = 1;
    }

    function exhume(uint256 alcove) external {
        require(_statementClosed, "statement unresolved");
        require(_descentStage == 1, "enter a wing first");
        require(alcove < _crypt.alcoves.length, "unknown alcove");

        _crypt = _crypt.alcoves[alcove];
        _descentStage = 2;

        require(_crypt.epitaph == _TRUE_EPITAPH, "wrong tomb");
        require(_crypt.ward == 0, "the ward still holds");
        require(_crypt.seal == bytes32(0), "the seal remains");

        (bool success, ) = payable(guest).call{value: address(this).balance}("");
        require(success, "guest transfer failed");
    }

    receive() external payable {}
}
