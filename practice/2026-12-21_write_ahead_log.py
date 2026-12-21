import io
import json
from typing import Dict, Any, List, Tuple

class WriteAheadLog:
    """An in-memory Write-Ahead Log implementation providing append and recovery."""
    def __init__(self) -> None:
        self._buffer: io.BytesIO = io.BytesIO()

    def append(self, op: str, key: str, value: Any) -> int:
        """Appends a log entry and returns its offset."""
        record = {"op": op, "key": key, "value": value}
        data = json.dumps(record).encode("utf-8")
        length = len(data)
        
        self._buffer.seek(0, io.SEEK_END)
        offset = self._buffer.tell()
        
        # Write length prefix (4 bytes) followed by record data
        self._buffer.write(length.to_bytes(4, byteorder="big"))
        self._buffer.write(data)
        return offset

    def recover(self) -> Dict[str, Any]:
        """Replays the WAL from the beginning and returns the reconstructed state."""
        self._buffer.seek(0)
        state: Dict[str, Any] = {}
        
        while True:
            length_bytes = self._buffer.read(4)
            if not length_bytes or len(length_bytes) < 4:
                break
            length = int.from_bytes(length_bytes, byteorder="big")
            data = self._buffer.read(length)
            if not data or len(data) < length:
                break
                
            record = json.loads(data.decode("utf-8"))
            op = record.get("op")
            key = record.get("key")
            value = record.get("value")
            
            if op == "SET":
                state[key] = value
            elif op == "DEL":
                state.pop(key, None)
                
        return state

if __name__ == "__main__":
    wal = WriteAheadLog()
    wal.append("SET", "user:1", "Alice")
    wal.append("SET", "user:2", "Bob")
    wal.append("DEL", "user:1", None)
    wal.append("SET", "user:3", "Charlie")
    
    recovered_state = wal.recover()
    
    assert "user:1" not in recovered_state
    assert recovered_state.get("user:2") == "Bob"
    assert recovered_state.get("user:3") == "Charlie"
    print("WAL recovery tests passed successfully.")
