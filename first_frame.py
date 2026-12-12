import can

# Hai "node" cùng nối vào một bus ảo tên "test"
sender = can.Bus(interface="virtual", channel="test")
receiver = can.Bus(interface="virtual", channel="test")

msg = can.Message(arbitration_id=0x123, data=[0x11, 0x22, 0x33], is_extended_id=False)
sender.send(msg)

received = receiver.recv(timeout=1.0)
print("Received:", received)

sender.shutdown()
receiver.shutdown()