ds = [
    {"ten": "Dung", "ho_dem": "Pham Thi", "nam_sinh": 2003, "dia_chi": "Hue"},
    {"ten": "Binh", "ho_dem": "Tran Thi", "nam_sinh": 2004, "dia_chi": "Hai Phong"},
    {"ten": "An", "ho_dem": "Nguyen Van", "nam_sinh": 2005, "dia_chi": "Ha Noi"},
    {"ten": "Em", "ho_dem": "Hoang Van", "nam_sinh": 2005, "dia_chi": "Quang Ninh"},
    {"ten": "Giau", "ho_dem": "Do Thi", "nam_sinh": 2002, "dia_chi": "Can Tho"},
    {"ten": "Cuong", "ho_dem": "Le Van", "nam_sinh": 2006, "dia_chi": "Da Nang"}
]

# def sx_tron(ds):
#     if len(ds) == 1:
#         return ds
    
#     mid = len(ds) // 2
#     lh = sx_tron(ds[:mid])
#     rh = sx_tron(ds[mid:])

#     return tron(lh, rh)

# def tron(l, r):
#     result = []
#     i = j = 0

#     while i < len(l) and j < len(r):
#         if l[i]["ten"] < r[j]["ten"]:
#             result.append(l[i])
#             i+=1
#         else:
#             result.append(r[j])
#             j+=1

#     result.extend(l[i:])
#     result.extend(r[j:])
#     return result

# print("Danh sách đã sắp xếp là: ")
# ds_new = sx_tron(ds)
# for i in ds_new:
#     print(i)

def sinh_th4(ds, i, chon):
    if len(chon) == 4:
        print([ds[x]["ten"] for x in chon])
        return
    for j in range(i, len(ds)):
        chon.append(j)
        sinh_th4(ds, j+1, chon)
        chon.pop()

print("Tổ hợp 4 là: ")
sinh_th4(ds, 0, [])
# def sx_tron(ds):
#     if len(ds) == 1:
#         return ds
    
#     m = len(ds) // 2
#     lh = sx_tron(ds[:m])
#     rh = sx_tron(ds[m:])

#     return tron(lh, rh)

# def tron(l, r):
#     result = []
#     i = j = 0

#     while i < len(l) and j < len(r):
#         if l[i]["ten"] < r[j]["ten"]:
#             result.append(l[i])
#             i+=1
#         else:
#             result.append(r[j])
#             j+=1

#     result.extend(l[i:])
#     result.extend(r[j:])
#     return result

# print("Danh sách đã sắp xếp là: ")
# ds_sx = sx_tron(ds)
# for i in ds_sx:
#     print(i)

# ds_new = sorted(ds, key=lambda x:x["ten"])
# def tim_hs(ds, name):
#     if not ds:
#         return -1

#     mid = len(ds) // 2
#     if name == ds[mid]["ten"]:
#         return ds[mid]
#     elif name > ds[mid]["ten"]:
#         return tim_hs(ds[mid+1:], name)
#     else:
#         return tim_hs(ds[:mid], name)
    
# name = input("Nhập tên học sinh muốn tìm kiếm: ")
# hs_tim = tim_hs(ds_new, name)
# if hs_tim != -1:
#     print(f"Tìm thấy học sinh {name} ở vị trí")
# else: 
#     print(f"Không tìm thấy học sinh có tên {name}")


# def sinh_th4(ds, i, chon):
#     if len(chon) == 4:
#         print([ds[x]["ten"] for x in chon])
#         return
#     for j in range(i, len(ds)):
#         chon.append(j)
#         sinh_th4(ds, j+1, chon)
#         chon.pop()

# print("Tổ hợp 4 là: ")
# sinh_th4(ds, 0, [])


    
    

