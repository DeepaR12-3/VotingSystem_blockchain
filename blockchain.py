import hashlib
import time
import json

class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = time.time()
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.compute_hash()

    def compute_hash(self):
        block_contents = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash
        }, sort_keys=True).encode()
        return hashlib.sha256(block_contents).hexdigest()


class VoteBlockchain:
    def __init__(self):
        self.chain = []
        self.chain.append(self.create_genesis_block())

    def create_genesis_block(self):
        return Block(0, {"message": "Genesis Block"}, "0")

    def get_last_block(self):
        return self.chain[-1]

    def add_vote(self, vote_data):
        last_block = self.get_last_block()
        new_block = Block(
            index=len(self.chain),
            data=vote_data,
            previous_hash=last_block.hash
        )
        self.chain.append(new_block)
        return new_block

    def has_voted(self, voter_hash, product_id):
        for block in self.chain:
            if block.index == 0:
                continue
            data = block.data
            # guard against missing keys (defensive)
            if data.get("voter_id") == voter_hash and data.get("product_id") == product_id:
                return True
        return False
