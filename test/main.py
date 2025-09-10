import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from emphyra.link.mac import MACAddress, MACFrame

# 定义源/目的 MAC
src = MACAddress("aa:bb:cc:dd:ee:ff")
dst = MACAddress("11:22:33:44:55:66")

# 创建 MACFrame 对象
mac_frame = MACFrame(src, dst)

# 封装
payload = b"hello"
frame = mac_frame.encapsulate(payload)
print("封装后的帧:", frame)

# 解封
src2, dst2, restored = mac_frame.decapsulate(frame)
print("源:", src2, "目的:", dst2, "数据:", restored)
