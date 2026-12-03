## 第三題：`q3_coupon_report.py`

### 判斷與統計重點
* **R2（`raw_orders = "0"`）**：不是缺漏，也不會進 `except ValueError`；`int("0")` 為 `0`，在 `0 <= orders <= visits`（`visits = 20 + S > 0`）內，屬 `有效`[cite: 1]。
* **R4（`raw_orders = None`）**：先以 `raw is None` 判為 `缺漏`，不進 `int()` 也不進 `except ValueError`[cite: 1]。
* **R6（`raw_orders = "3"`）**：`int("3")` 成功（不進 `except ValueError`）。測試一 `visits = 2` 時 `3 > 2` 為 `範圍錯誤`；測試二改成 `visits = 3` 時 `0 <= 3 <= 3` 轉為 `有效`[cite: 1]。
* **R8（`raw_orders = "2.5"`）**：`int("2.5")` 會引發 `ValueError`，進入 `except ValueError`，狀態為 `格式錯誤`[cite: 1]。
* **刪除一筆合法零兌換（如 `orders = 0`、`visits > 0` 的批次）的影響**：有效筆數減 `1`；分子（總兌換數）不變（加 `0` 與不加相同）；分母（總到站人次）會減少該筆的 `visits`，因此加總轉換率（`總兌換 / 總到站人次`）分母變小、數值會上升（或若原本總人次為 `0` 則維持 `None`）[cite: 1]。

### 程式參考（`q3_coupon_report.py`）

```python
# 作業編號：HW11｜姓名：陳韋婷｜學號：D1446004 執行時由 input() 輸入

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# --- 原始資料設定 ---
base_records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]

# --- 測試一：R6 visits = 2, raw_orders = "3" ---
records = []
for r in base_records:
    records.append({
        "id": r["id"],
        "visits": r["visits"],
        "raw_orders": r["raw_orders"],
    })

print("學號", student_id, "測試一", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for rec in records:
    raw = rec["raw_orders"]
    visits = rec["visits"]

    if raw is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(rec["id"], "狀態:", status, "兌換:", None, "轉換率:", None)
    else:
        try:
            orders = int(raw)
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(rec["id"], "狀態:", status, "兌換:", None, "轉換率:", None)
        else:
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(rec["id"], "狀態:", status, "兌換:", None, "轉換率:", None)
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                if visits == 0:
                    rate = None
                else:
                    rate = orders / visits
                print(rec["id"], "狀態:", status, "兌換:", orders, "轉換率:", rate)

if total_visits == 0:
    overall_rate = None
else:
    overall_rate = total_orders / total_visits

print("四類筆數:", counts)
print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders, "加總轉換率:", overall_rate)

# --- 測試二：R6 visits = 3, raw_orders = "3" ---
records = []
for r in base_records:
    records.append({
        "id": r["id"],
        "visits": r["visits"],
        "raw_orders": r["raw_orders"],
    })
records[5]["visits"] = 3

print("學號", student_id, "測試二", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for rec in records:
    raw = rec["raw_orders"]
    visits = rec["visits"]

    if raw is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(rec["id"], "狀態:", status, "兌換:", None, "轉換率:", None)
    else:
        try:
            orders = int(raw)
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(rec["id"], "狀態:", status, "兌換:", None, "轉換率:", None)
        else:
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(rec["id"], "狀態:", status, "兌換:", None, "轉換率:", None)
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                if visits == 0:
                    rate = None
                else:
                    rate = orders / visits
                print(rec["id"], "狀態:", status, "兌換:", orders, "轉換率:", rate)

if total_visits == 0:
    overall_rate = None
else:
    overall_rate = total_orders / total_visits

print("四類筆數:", counts)
print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders, "加總轉換率:", overall_rate)
```[cite: 1]

---