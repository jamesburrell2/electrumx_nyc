"""NewYorkCoin blocks that contain witness data, plain and merge-mined."""
import json
import os

from electrumx.lib.coins import Newyorkcoin
from electrumx.lib.hash import hash_to_hex_str
from electrumx.lib.tx import DeserializerAuxPow

# Block 246 of a private regtest chain, mined by NewYorkCoin Core v2.1.1.
WITNESS_BLOCK = bytes.fromhex(
    '00000030596138212068812471c6ab135cc4edd211374165b463174e2343db8848a6a4228cc8'
    '85eca03692d984383301041e60fedee2314f3e0196f36a81ae498b0215c45611346bffff7f20'
    '0000000002020000000001010000000000000000000000000000000000000000000000000000'
    '000000000000ffffffff0502f6000101ffffffff0240787a10f35a00001600141aaebed99430'
    '9d1acb37caf96f7cf9d1bf69547c0000000000000000266a24aa21a9edf6d3730d294893a269'
    '29f011b6e66207a0ec9ab1fbef089c8e0619fd912e6724012000000000000000000000000000'
    '000000000000000000000000000000000000000000000001000000000101ba2360cfc5b82bf1'
    'd28c9b7357206b91bf42e18456fab29606bdaaf11db00cd40000000000feffffff0200e1f505'
    '000000001600147d0346d4b44439b70273600bbad3fc1eec99ed79c026840af35a00001976a9'
    '14fbc8c165366413a9a57245f924c1a38810d2898f88ac02473044022063bacb79cda4c8fe47'
    'aa28e2a56791a473c767a906f731e5ec94d49464795d41022001f1a0e074f37c05a1397784e4'
    '91f7b83a817a7025c2d5a7636d26ad4747ec6f012102a083fb1a9647bb9ef0a32efd0cdd3f1f'
    'b75eca5875bbbb96ae0ab19c96a9373df5000000'
)
TXIDS = [
    '5403efd55b20450268105a2210952f5b64de81baa9aecec5227a7228c6ab65e3',
    '16d1afc9804d859c04bfd09507ae24ae3048dbc290d0f9529800e8130b3b3c37',
]
WTXIDS = [
    '1f8b6acf73c7fb29c319c73b2f559d2cf63b94a7fcb73ab7f3fe576eff4946bf',
    '8cc2ca50969221ae0b8067d0bea941fd91ad7d1b5fb4ca913ddb796f95cc8296',
]
VSIZES = [143, 144]

MERGE_MINED = os.path.join(
    os.path.dirname(__file__), '..', 'blocks', 'newyorkcoin_mainnet_13328560.json')


def check(raw_block):
    block = Newyorkcoin.block(raw_block, 13_500_000)
    assert [hash_to_hex_str(tx.txid) for tx in block.transactions] == TXIDS
    assert [hash_to_hex_str(tx.wtxid) for tx in block.transactions] == WTXIDS
    return block


def test_block_with_witness_data():
    check(WITNESS_BLOCK)


def test_merge_mined_block_with_witness_data():
    with open(MERGE_MINED) as f:
        raw_block = bytes.fromhex(json.load(f)['block'])
    header = DeserializerAuxPow(raw_block).read_header(Newyorkcoin.BASIC_HEADER_SIZE)
    assert len(header) > Newyorkcoin.BASIC_HEADER_SIZE
    block = check(header + WITNESS_BLOCK[Newyorkcoin.BASIC_HEADER_SIZE:])
    assert block.header == header


def test_mempool_transaction_size():
    deserializer = Newyorkcoin.DESERIALIZER(WITNESS_BLOCK, start=Newyorkcoin.BASIC_HEADER_SIZE + 1)
    assert [deserializer.read_tx_and_vsize()[1] for _ in VSIZES] == VSIZES
