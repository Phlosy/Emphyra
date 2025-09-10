# emphyra/link/framing.py

from emphyra.config.frame_config import FrameConfig


class Frame:
    """数据帧对象，支持封装与解封"""

    def __init__(self, config: FrameConfig):
        self.config = config
        self.header = config.header
        self.trailer = config.trailer
        self.max_len = config.max_len

    def encapsulate(self, payload: bytes) -> bytes:
        """
        根据配置封装数据帧
        """
        self.config.validate_payload(payload)
        return self.header + payload + self.trailer

    def decapsulate(self, frame: bytes) -> bytes:
        """
        根据配置解封数据帧，还原 payload
        """
        if self.header and not frame.startswith(self.header):
            raise ValueError("Invalid frame: missing or incorrect header")
        if self.trailer and not frame.endswith(self.trailer):
            raise ValueError("Invalid frame: missing or incorrect trailer")

        start = len(self.header)
        end = len(frame) - len(self.trailer) if self.trailer else len(frame)
        return frame[start:end]

    def __bytes__(self):
        """允许直接用 bytes(frame) 转换"""
        return self.header + self.trailer
