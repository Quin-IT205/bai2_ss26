from abc import ABC, abstractmethod 
class Hero:

    @abstractmethod
    def use_ultimate(self):
        pass

class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")


class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(), Assassin()] 
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()


# Vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện tính chất Đa hình (Polymorphism): cùng interface, khác hành vi
# văng lỗi NotImplementedError vào đúng khoảnh khắc: 
# Đúng lúc chạy đến: hero.use_ultimate() - Tức là trong GIAO TRANH (runtime)

# Vì sao  lại là thảm họa đối với trải nghiệm người chơi?
# - Game load xong -> người chơi vào trận -> đến lúc combat mới crash
# - Trải nghiệm rất tệ (lỗi muộn, khó debug, mất dữ liệu trận)

# 3. Dùng abc + @abstractmethod
#  Nếu Assassin KHÔNG override use_ultimate()
# -> Lỗi xảy ra NGAY khi tạo object: Assassin()

# Cụ thể:
# - TypeError: Can't instantiate abstract class Assassin...
# - Xảy ra ở giai đoạn LOADING (team_heroes = [...])
# => Không đợi tới giao tranh mới lỗi


# 4. Nguyên lý Fail Fast
# ABC giúp "fail sớm":
# - Phát hiện lỗi ngay khi khởi tạo object
# - Không cho object sai lọt vào hệ thống

# Lợi ích:
# - Debug dễ hơn
# - Tránh crash giữa trận
# - Hệ thống ổn định hơn
