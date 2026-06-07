import itertools 

teams_list    = [] 
match_schedule = [] 

def input_teams():
    global teams_list

    print("--- NHẬP DANH SÁCH ---")
    raw = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    parts = raw.split(',')
    names = [p.strip().upper() for p in parts]
    unique = []
    for name in names:
        if name not in unique:
            unique.append(name)
    teams_list = unique
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")

def create_schedule():
    global match_schedule

    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return
    pairs = list(itertools.combinations(teams_list, 2))
    match_schedule = [f"{a} vs {b}" for a, b in pairs]

    for i, match in enumerate(match_schedule, start=1):
        print(f"{i}. {match}")

    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")

def create_match_id():
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")

    if len(match_schedule) == 0:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return

    for i, match in enumerate(match_schedule, start=1):
        parts = match.split(' vs ')
        team_a = parts[0]
        team_b = parts[1]
        code_a = f"{team_a[0:3]:X<3}"
        code_b = f"{team_b[0:3]:X<3}"

        match_id = f"M{i:02d}-{code_a}-{code_b}"

        print(f"Trận {i} ({match}) -> ID: {match_id}")


if __name__ == "__main__":
    while True:
        choice = int(input("""
    ============= ESPORTS MATCHMAKER =============
1. Nhập danh sách Đội tuyển
2. Tạo lịch thi đấu (Combinations)
3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)
4. Đóng hệ thống
==============================================
Chọn chức năng (1-4): """))
        
        match choice:
            case 1:
                input_teams()
            case 2:
                create_schedule()
            case 3:
                create_match_id()
            case 4:
                print("Đã thoát chương trình")
                break
            case _:
                print("Nhập sai vui lòng nhập lại(1-4)")