ds = [
    {"sohieu": "vn001", "giave": 1, "soghe": "a1"},
    {"sohieu": "vn002", "giave": 2, "soghe": "b2"},
    {"sohieu": "vn005", "giave": 3, "soghe": "a5"},
    {"sohieu": "vn003", "giave": 4, "soghe": "c3"},
    {"sohieu": "vn004", "giave": 5, "soghe": "e4"},
    {"sohieu": "vn007", "giave": 6, "soghe": "a4"},
    {"sohieu": "vn008", "giave": 7, "soghe": "d4"},
    {"sohieu": "vn006", "giave": 8, "soghe": "b6"}
]
# Đếm số chuyến bay có giá vé lớn hơn 5
def tim_gia(ds, i, cnt=0):
    if i == len(ds):
        return cnt
    if ds[i]["giave"] > 5:
        cnt+=1
    return tim_gia(ds, i+1, cnt)
print("Số chuyến bay giá > 5 là: ")
gia = tim_gia(ds, 0)
print(gia)

# Tính tổng giá vé của tất cả chuyến bay bằng đệ quy.
def tim_tong(ds, i):
    if i == len(ds):
        return 0
    return ds[i]["giave"] + tim_tong(ds, i+1)

print("Tổng giá tất cả chuyến bay là: ")
print(tim_tong(ds, 0))

# Tìm chuyến bay có số ghế bắt đầu bằng chữ 'a' bằng đệ quy (trả về danh sách).
def tim_ghe(ds, i):
    if i == len(ds):
        return []
    if str(ds[i]["soghe"]).lower().startswith("a"):
        return [ds[i]] + tim_ghe(ds, i+1)
    else:
        return tim_ghe(ds, i+1)

tim = tim_ghe(ds, 0)
print("số ghế a là: ")
for i in tim:
    print(i)

# In danh sách chuyến bay từ cuối lên đầu bằng đệ quy (không dùng vòng lặp đảo).
def in_nguoc(ds, i=0):
    if i == len(ds):
        return
    in_nguoc(ds, i+1)
    print(ds[i])
print("ds ngược là: ")
in_nguoc(ds)
# dùng lặp đảo
def re_display(ds, i):
    if i < 0:
        return
    print(ds[i])
    re_display(ds, i-1)

print("danh sách hiển thị ngược là: ")
re_display(ds, len(ds)-1)

# Tìm chuyến bay theo số hiệu nhập vào bằng đệ quy (trả về None nếu không có).
def tim_sh(ds, sohieu, i=0):
    if i == len(ds): 
        return None
    if ds[i]["sohieu"] == sohieu:
        return ds[i]
    return tim_sh(ds, sohieu, i + 1)


sh_tim = 'vn001' #input("Nhập số hiệu chuyến bay cần tìm: ").strip()
ket_qua = tim_sh(ds, sh_tim)

if ket_qua:
    print("Tìm thấy chuyến bay:")
    print(ket_qua)
else:
    print("Không tìm thấy số hiệu")

# Tìm chuyến bay có giá vé gần với 900.000 nhất.
def gan_900(ds, left, right, muc_tieu=900000):
    # Trường hợp chỉ còn 1 phần tử
    if left == right:
        return ds[left]

    mid = (left + right) // 2
    trai = gan_900(ds, left, mid, muc_tieu)
    phai = gan_900(ds, mid + 1, right, muc_tieu)

    # Chọn chuyến gần nhất
    if abs(trai["giave"] - muc_tieu) <= abs(phai["giave"] - muc_tieu):
        return trai
    else:
        return phai


# tìm giá min bằng đệ quy
def tim_min_gia(ds, i, min1):
    if i <= 0:
        return min1
    if min1["giave"] > ds[i]["giave"]:
        min1 = ds[i]
    return tim_min_gia(ds, i - 1, min1)


# def priceFlight(ds, i, toHop):
#     if sum([x["giave"] for x in toHop]) >= 0:
#         print([x["giave"] for x in toHop])

#     for j in range(i, len(ds)):
#         toHop.append(ds[j])
#         priceFlight(ds, j + 1, toHop)
#         toHop.pop()

# priceFlight(ds, 0, [])



# def sinh_th4(ds, i, chon):
#     if len(chon) == 4:
#         print([x["sohieu"] for x in chon])
#         hoan_vi(chon, [False] * 4, [])
#         print('_'*40)
#         return
#     for j in range(i, len(ds)):
#         chon.append(ds[j])
#         sinh_th4(ds, j+1, chon)
#         chon.pop()


# def hoan_vi(chosen, used, current):
#     if len(current) == len(chosen):
#         print([cb["sohieu"] for cb in current])
#         return
#     for i in range(len(chosen)):
#         if not used[i]:
#             used[i] = True
#             current.append(chosen[i])
#             hoan_vi(chosen, used, current)
#             current.pop()
#             used[i] = False

# print("Tổ hợp là: ")
# sinh_th4(ds, 0, [])


# tìm max
def tim_max(ds):
    if len(ds) == 1:
        return ds[0]
    
    mid = len(ds) // 2
    left = tim_max(ds[:mid])
    right = tim_max(ds[mid:])

    return max(left, right, key=lambda x:x["giave"])

print("gt max là: ")
gt_max = tim_max(ds)
for i in ds:
    if gt_max["giave"] == i["giave"]:
        print(f"{i-1}")

# sắp xếp trộn
def sx_tron(ds):
    if len(ds) == 1:
        return ds
    
    mid = len(ds) // 2
    lh = sx_tron(ds[:mid])
    rh = sx_tron(ds[mid:])

    return tron(lh, rh)

def tron(l, r):
    result = []
    i = j = 0

    while i < len(l) and j < len(r):
        if l[i]["sohieu"] < r[j]["sohieu"]:
            result.append(l[i])
            i+=1
        else:
            result.append(r[j])
            j+=1
    
    result.extend(l[i:])
    result.extend(r[j:])

    return result

print("ds sau sắp xếp là: ")
ds_sx = sx_tron(ds)
for i in ds_sx:
    print(i)
    

# def display_gv(ds, i):
#     if i == len(ds):
#         return
#     if ds[i]["giave"] > 700:
#         print(ds[i])
#     display_gv(ds, i+1)
# print("Danh sách > 700 là: ")
# display_gv(ds, 0)

# tìm min bằng chia để trị
def tim_min(ds, l, r):
    if l == r:
        return ds[l]
    m = (l+r) // 2
    min_l = tim_min(ds, l, m)
    min_r = tim_min(ds, m+1, r)
    return min_l if min_l["giave"] < min_r["giave"] else min_r

print("Chuyến bay có giá vé min là: ")
gt_min = tim_min(ds, 0, len(ds)-1)
for x in ds:
    if x["giave"] == gt_min["giave"]:
        print(x)
# sinh th 4
def sinh_th4(ds, i, chon):
    if len(chon) == 4:
        print([ds[x]["sohieu"] for x in chon])
        return
    for j in range(i, len(ds)):
        chon.append(j)
        sinh_th4(ds, j+1, chon)
        chon.pop()

print("danh sách tổ hợp 4 là: ")
sinh_th4(ds, 0, [])

# def re_display(ds, i):
#     if i < 0:
#         return
#     print(ds[i])
#     re_display(ds, i-1)

# print("danh sách hiển thị ngược là: ")
# re_display(ds, len(ds)-1)