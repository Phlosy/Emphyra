# emphyra/link/mac_address.py

import re
from emphyra.utils.errors import raise_error

class MACAddress:
    """表示一个 MAC 地址的对象"""

    def __init__(self, mac: str):
        if not self.is_valid(mac):
            raise_error("MAC", f"无效的 MAC 地址: {mac}")
        self.mac = self.normalize(mac)

    @staticmethod
    def is_valid(mac: str) -> bool:
        """校验 MAC 地址格式"""
        pattern = re.compile(r"^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$")
        return bool(pattern.match(mac))

    @staticmethod
    def normalize(mac: str) -> str:
        """标准化为小写冒号分隔"""
        return ":".join(part.zfill(2) for part in mac.lower().replace("-", ":").split(":"))

    def to_bytes(self) -> bytes:
        """转换为 6 字节表示"""
        return bytes(int(part, 16) for part in self.mac.split(":"))

    @classmethod
    def from_bytes(cls, data: bytes) -> "MACAddress":
        """从字节序列构造对象"""
        if len(data) != 6:
            raise_error("MAC", "MAC 地址必须是 6 字节")
        mac_str = ":".join(f"{b:02x}" for b in data)
        return cls(mac_str)

    def __str__(self):
        return self.mac


    def __eq__(self, other):
        if isinstance(other, MACAddress):
            return self.mac == other.mac
        return False

    def __hash__(self):
        return hash(self.mac)


class MACFrame:
    """带有源/目的 MAC 地址的数据帧"""

    def __init__(self, src: MACAddress, dst: MACAddress):
        self.src = src
        self.dst = dst

    def encapsulate(self, payload: bytes) -> bytes:
        """封装：MAC header + payload"""
        return self.dst.to_bytes() + self.src.to_bytes() + payload

    def decapsulate(self, frame: bytes):
        """解封：解析出 src, dst, payload"""
        if len(frame) < 12:
            raise ValueError("Frame too short for MAC header")
        dst = MACAddress.from_bytes(frame[0:6])
        src = MACAddress.from_bytes(frame[6:12])
        payload = frame[12:]
        return src, dst, payload
