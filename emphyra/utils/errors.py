# emphyra/utils/errors.py

class EmphyraError(Exception):
    """平台通用异常基类"""
    def __init__(self, module: str, message: str):
        self.module = module
        self.message = message
        super().__init__(f"[{module}] {message}")


def raise_error(module: str, message: str):
    """
    通用异常抛出函数

    参数:
        module (str): 模块名，例如 "MAC", "Frame"
        message (str): 错误信息
    """
    raise EmphyraError(module, message)
