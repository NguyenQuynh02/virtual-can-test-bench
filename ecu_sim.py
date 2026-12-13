import can, time

with can.Bus(interface='virtual', channel='test', receive_own_messages=True) as bus:
    printer = can.Printer()
    notifier = can.Notifier(bus, [printer])
    for speed in range(0, 120, 20):
        msg = can.Message(arbitration_id=0x100, data=[speed, 0, 0, 0], is_extended_id=False)
        bus.send(msg)
        time.sleep(0.5)
    msg2 = can.Message(arbitration_id=0x200, data=[speed, 0, 0, 0], is_extended_id=False)
    bus.send(msg2)
    time.sleep(0.5)
    notifier.stop()