import random

# ---------- المدخلات ----------
M = 9              # أقصى مخزون
N = 4              # عدد الأيام في الدورة
CYCLES = 3         # عدد الدورات

# التوزيعات: (القيمة، نهاية الـ segment من 100)
demand_dist = [(0, 10), (1, 35), (2, 70), (3, 91), (4, 100)]
lead_dist = [(1, 60), (2, 90), (3, 100)]


def get_random(dist):
    digits = random.randint(1, 100)
    for value, limit in dist:
        if digits <= limit:
            return value


# ---------- المحاكاة ----------
inventory = M          # المخزون في البداية
shortage = 0           # العجز
order_qty = 0          # كمية الطلب اللي في الطريق
days_left = None       # الأيام المتبقية لوصول الطلب
total_inventory = 0
shortage_days = 0

print("Cycle Day Begin Demand End Shortage Order DaysLeft")

for cycle in range(1, CYCLES + 1):
    for day in range(1, N + 1):

        # 1) لو الطلب وصل (الأيام المتبقية = 0) نزوده على المخزون
        if days_left == 0:
            inventory += order_qty
            order_qty = 0
        begin = inventory

        # 2) الطلب العشوائي
        demand = get_random(demand_dist)

        # 3) مخزون آخر اليوم (بنطرح الطلب والعجز القديم)
        end = begin - demand - shortage

        # 4) لو سالب يبقى فيه عجز
        if end < 0:
            shortage = -end
            end = 0
        else:
            shortage = 0
        inventory = end

        # 5) آخر يوم في الدورة: اعمل طلب جديد
        new_order = ""
        if day == N:
            order_qty = M - end + shortage
            new_order = order_qty
            days_left = get_random(lead_dist)
        elif days_left is not None:
            if days_left == 0:
                days_left = None
            else:
                days_left -= 1

        # 6) اطبع الصف
        print(cycle, day, begin, demand, end, shortage, new_order, days_left)

        total_inventory += end
        if shortage > 0:
            shortage_days += 1

# ---------- النتائج ----------
total_days = N * CYCLES
print("Average Ending Inventory:", total_inventory / total_days)
print("Average shortage days:", shortage_days / total_days)
