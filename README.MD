
# CaroAI

**Mô tả**
- Trò chơi Caro (Gomoku) có AI đơn giản. Giao diện sử dụng `pygame`, AI dùng Minimax / Alpha-Beta.

**Tính năng**
- Chọn chế độ AI: `minimax` hoặc `alphabeta`.
- Chọn quân X hoặc O.
- AI có thể suy nghĩ và đánh nước tiếp theo tự động.

**Yêu cầu**
- Python 3.8+ (khuyến nghị)
- Thư viện: `pygame` (đã khai báo trong `requirements.txt`)

**Cài đặt**
Từ thư mục gốc project, cài dependencies:

```powershell
python -m pip install -r requirements.txt
```

**Chạy ứng dụng**

```powershell
python main.py
```

**Cách chơi (ngắn gọn)**
- Mở game, chọn chế độ AI (MINIMAX hoặc ALPHA-BETA).
- Chọn quân (Player X / Player O). Nếu AI đi trước nó sẽ tự đánh.
- Click chuột trái vào ô trên bàn để đi khi tới lượt bạn.
- Sau khi kết thúc, bấm `PLAY AGAIN` để chơi lại.

**Cấu trúc thư mục**
- `main.py` — entry point (chạy game)
- `ai.py` — logic AI (minimax, alpha-beta)
- `gui/` — giao diện: `interface.py`, `button.py`
- `assets/` — hình ảnh (board, X/O, nút)
- `source/utils.py` — hàm tiện ích (toạ độ, pattern, zobrist)
- `requirements.txt` — danh sách thư viện (pygame)
