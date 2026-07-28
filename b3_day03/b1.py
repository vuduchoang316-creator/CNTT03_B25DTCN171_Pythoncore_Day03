inventory = [
    {"id": "SP1", "ten": "Tai nghe Sony", "gia": 1200000, "danh_muc": "Phụ kiện"},
    {"id": "SP2", "ten": "Chuột không dây", "gia": 450000, "danh_muc": "Phụ kiện"},
    {"id": "SP3", "ten": "Bàn phím Cơ", "gia": 950000, "danh_muc": "Phụ kiện"},
    {"id": "SP4", "ten": "Màn hình Dell 27 inch", "gia": 4500000, "danh_muc": "Thiết bị"},
    {"id": "SP5", "ten": "Sạc dự phòng 20000mAh", "gia": 350000, "danh_muc": "Phụ kiện"}
]

found_item = []
for item in inventory:
    if item['danh_muc'] == 'Phụ kiện' and item['gia'] <= 1000000:
        found_item.append(item)
print("Tìm thấy sản phẩm:")

for i,item in enumerate(found_item):
    print(f"-> [SP{i+1}] {item['ten']} | Giá:{item['gia']:,}VND")
