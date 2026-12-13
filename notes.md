# Week 0 notes

- A CAN frame has an ID and up to 8 data bytes.
- python-can's virtual bus lets me test without hardware.
- Sent ID 0x123 with data 11 22 33 and received it on a second node.

ID nhỏ hơn thì thắng, cơ chế này gọi là arbitration (phân xử).

Lý do: trên bus CAN, bit 0 là dominant (lấn át) và bit 1 là recessive. Khi nhiều node cùng gửi một lúc, mỗi node vừa gửi ID vừa đọc lại bus từng bit một. Node nào gửi 1 mà đọc lại thấy 0 thì biết mình thua, nên dừng gửi và chờ lượt sau. ID nhỏ hơn có nhiều bit 0 ở đầu hơn nên luôn thắng.

Ví dụ: 0x100 và 0x123 cùng gửi. Hai ID giống nhau tới bit thứ 6, rồi 0x100 gửi 0 còn 0x123 gửi 1, nên 0x100 thắng. Node thua không mất frame, chỉ gửi lại sau.

Vì vậy tin nhắn quan trọng (phanh, airbag) được gán ID thấp. Hơn nữa, vì không frame nào bị hủy khi tranh bus nên cơ chế này gọi là non-destructive.

Một câu hỏi phỏng vấn hay gặp: "Hai node gửi cùng ID thì sao?" Trả lời: không được phép xảy ra. Mỗi ID chỉ do một node gửi, nếu không sẽ gây lỗi bit

The smaller ID wins; this mechanism is called arbitration.  

Reason: on the CAN bus, bit 0 is dominant and bit 1 is recessive. When multiple nodes transmit at the same time, each node transmits its ID while reading back the bus bit by bit. If a node sends a 1 but reads a 0, it knows it lost, so it stops sending and waits for the next turn. Smaller IDs have more leading 0s, so they always win.  

Example: 0x100 and 0x123 transmit at the same time. Their IDs are identical up to the 6th bit, then 0x100 sends 0 while 0x123 sends 1, so 0x100 wins. The losing node doesn’t lose the frame; it just retransmits later.  

That’s why important messages (like brakes or airbags) are given low IDs. Also, since no frame gets destroyed during bus contention, this mechanism is called non-destructive.  

A common interview question: 'What if two nodes send the same ID?' Answer: that’s not allowed. Each ID should only be sent by one node, otherwise it will cause a bit error. ...


DLC (Data Length Code) là trường 4 bit nằm trong phần Control của frame CAN. Nó cho biết phần Data có bao nhiêu byte, từ 0 đến 8 với CAN classic.
DLC (Data Length Code): a 4-bit field in the Control section that tells how many data bytes the frame carries (0–8 in classic CAN). In python-can, it is set automatically from the length of data