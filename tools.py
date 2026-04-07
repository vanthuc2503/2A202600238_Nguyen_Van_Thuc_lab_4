from langchain_core.tools import tool

FLIGHTS_DB = {
    ("Hà Nội", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "07:20", "price": 1_450_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "14:00", "arrival": "15:20", "price": 2_800_000, "class": "business"},
        {"airline": "VietJet Air", "departure": "08:30", "arrival": "09:50", "price": 890_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "11:00", "arrival": "12:20", "price": 1_200_000, "class": "economy"}
    ],
    ("Hà Nội", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "07:00", "arrival": "09:15", "price": 2_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "10:00", "arrival": "12:15", "price": 1_350_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "16:00", "arrival": "18:15", "price": 1_100_000, "class": "economy"}
    ],
    ("Hà Nội", "Hồ Chí Minh"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "08:10", "price": 1_600_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "07:30", "arrival": "09:40", "price": 950_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "12:00", "arrival": "14:10", "price": 1_300_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "18:00", "arrival": "20:10", "price": 3_200_000, "class": "business"}
    ],
    ("Hồ Chí Minh", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "09:00", "arrival": "10:20", "price": 1_300_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "13:00", "arrival": "14:20", "price": 780_000, "class": "economy"}
    ],
    ("Hồ Chí Minh", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "08:00", "arrival": "09:00", "price": 1_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "15:00", "arrival": "16:00", "price": 650_000, "class": "economy"}
    ]
}

HOTELS_DB = {
    "Đà Nẵng": [
        {"name": "Mường Thanh Luxury", "stars": 5, "price_per_night": 1_800_000, "area": "Mỹ Khê", "rating": 4.5},
        {"name": "Sala Danang Beach", "stars": 4, "price_per_night": 1_200_000, "area": "Mỹ Khê", "rating": 4.3},
        {"name": "Fivitel Danang", "stars": 3, "price_per_night": 650_000, "area": "Sơn Trà", "rating": 4.1},
        {"name": "Memory Hostel", "stars": 2, "price_per_night": 250_000, "area": "Hải Châu", "rating": 4.6},
        {"name": "Christina's Homestay", "stars": 2, "price_per_night": 350_000, "area": "An Thượng", "rating": 4.7}
    ],
    "Phú Quốc": [
        {"name": "Vinpearl Resort", "stars": 5, "price_per_night": 3_500_000, "area": "Bãi Dài", "rating": 4.4},
        {"name": "Sol by Meliá", "stars": 4, "price_per_night": 1_500_000, "area": "Bãi Trường", "rating": 4.2},
        {"name": "Lahana Resort", "stars": 3, "price_per_night": 800_000, "area": "Dương Đông", "rating": 4.0},
        {"name": "9Station Hostel", "stars": 2, "price_per_night": 200_000, "area": "Dương Đông", "rating": 4.5}
    ],
    "Hồ Chí Minh": [
        {"name": "Rex Hotel", "stars": 5, "price_per_night": 2_800_000, "area": "Quận 1", "rating": 4.3},
        {"name": "Liberty Central", "stars": 4, "price_per_night": 1_400_000, "area": "Quận 1", "rating": 4.1},
        {"name": "Cochin Zen Hotel", "stars": 3, "price_per_night": 550_000, "area": "Quận 3", "rating": 4.4},
        {"name": "The Common Room", "stars": 2, "price_per_night": 180_000, "area": "Quận 1", "rating": 4.6}
    ]
}

@tool
def search_flights(origin: str, destination: str) -> str:
    """Tìm kiếm chuyến bay giữa hai thành phố."""
    routes = FLIGHTS_DB.get((origin, destination)) or FLIGHTS_DB.get((destination, origin))
    
    if not routes:
        return f"Không tìm thấy chuyến bay từ {origin} đến {destination}."
    
    res = f"Danh sách chuyến bay {origin} - {destination}:\n"
    for f in routes:
        res += f"- {f['airline']} ({f['departure']}): {f['price']:,}₫ [{f['class']}]\n"
    return res

@tool
def search_hotels(city: str, max_price_per_night: int = 99999999) -> str:
    """Tìm khách sạn, lọc theo giá và sắp xếp theo rating giảm dần."""
    hotels = HOTELS_DB.get(city, [])
    filtered = [h for h in hotels if h['price_per_night'] <= max_price_per_night]
    filtered.sort(key=lambda x: x['rating'], reverse=True)
    
    if not filtered:
        return f"Không tìm thấy khách sạn tại {city} dưới {max_price_per_night:,}₫."
    
    res = f"Khách sạn tại {city} (Ưu tiên rating cao):\n"
    for h in filtered:
        res += f"- {h['name']} ({h['stars']}*): {h['price_per_night']:,}₫/đêm - Rating: {h['rating']}\n"
    return res

@tool
def calculate_budget(total_budget: int, expenses: str) -> str:
    """Tính toán ngân sách còn lại. 
    Format expenses: 'vé: 1000000, khách sạn: 500000'"""
    try:
        total_expense = 0
        detail = ""
        items = expenses.split(",")
        for item in items:
            name, price = item.split(":")
            price_val = int(price.strip())
            total_expense += price_val
            detail += f"- {name.strip().capitalize()}: {price_val:,}₫\n"
        
        remaining = total_budget - total_expense
        status = f"Còn lại: {remaining:,}₫" if remaining >= 0 else f"VƯỢT NGÂN SÁCH: {abs(remaining):,}₫!"
        
        return f"--- BẢNG CHI PHÍ ---\n{detail}Tổng chi: {total_expense:,}₫\nNgân sách: {total_budget:,}₫\n{status}"
    except Exception as e:
        return "Lỗi định dạng expenses. Vui lòng dùng định dạng 'tên: số tiền, tên: số tiền'."