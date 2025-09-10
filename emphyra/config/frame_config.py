# emphyra/config/frame_config.py

from dataclasses import dataclass

@dataclass
class FrameConfig:
    """数据帧配置类"""
    header: bytes = b"" # 帧头
    trailer: bytes = b"" # 帧尾
    max_len: int = 1500  # 默认最大帧长（类似以太网 MTU）

    def validate_payload(self, payload: bytes):
        """检查 payload 是否符合配置限制"""
        if len(payload) > self.max_len:
            raise ValueError(f"Payload too large: {len(payload)} > {self.max_len}")
