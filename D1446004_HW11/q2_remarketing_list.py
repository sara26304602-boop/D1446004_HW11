## 第二題：`q2_remarketing_list.py`

### 流程與行銷解讀重點
* **遇到昂貴的 C 為何不能 `break`**：C 的成本高於目前剩餘預算只是當下「預算不足」，後續名單中可能還有成本較低甚至 `0` 元（免費管道）的對象仍可發送[cite: 1]。
* **為何不能把 `remaining > 0` 當作迴圈繼續條件**：即使剩餘預算變成 `0`，成本為 `0` 的免費管道仍可能成功發送，因此不能在 `remaining == 0` 時提前結束檢查[cite: 1]。
* **前 4 筆追蹤（以 `BUDGET = 100 + S` 為例）**：
  1. 第 1 筆（`*-A`，成本 `BUDGET//2`，未退訂）：`已發送`，預算從 `BUDGET` 變為 `BUDGET - BUDGET//2`，成功人數 `1`[cite: 1]。
  2. 第 2 筆（`*-A`，成本 `BUDGET//2`，未退訂）：ID 已在成功名單，狀態 `重複`，預算與成功人數不變[cite: 1]。
  3. 第 3 筆（`*-B`，成本 `1`，`unsubscribed=True`）：狀態 `已退訂`，預算與成功人數不變[cite: 1]。
  4. 第 4 筆（`*-C`，成本 `BUDGET+1`）：成本大於剩餘預算，狀態 `預算不足`，預算與成功人數不變[cite: 1]。

### 程式參考（`q2_remarketing_list.py`）

```python
# 作業編號：HW11｜姓名：陳韋婷｜學號：D1446004 執行時由 input() 輸入

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# --- 原始資料設定 ---
BUDGET = 100 + S
base_candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2,   "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]

# --- 測試一：MAX_SENDS = 3 ---
MAX_SENDS = 3
candidates = []
for person in base_candidates:
    candidates.append({
        "id": person["id"],
        "cost": person["cost"],
        "unsubscribed": person["unsubscribed"],
    })

print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = candidates[i]
    i += 1
    checked += 1

    if person["id"] in sent_ids:
        status = "重複"
    elif person["unsubscribed"]:
        status = "已退訂"
    elif person["cost"] > remaining:
        status = "預算不足"
    else:
        status = "已發送"
        remaining -= person["cost"]
        sent_ids.append(person["id"])

    print(person["id"], "狀態:", status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("成功ID:", sent_ids, "總花費:", total_spent, "剩餘預算:", remaining, "已檢查:", checked, "未檢查:", unchecked)

# --- 測試二：MAX_SENDS = 4 ---
MAX_SENDS = 4
candidates = []
for person in base_candidates:
    candidates.append({
        "id": person["id"],
        "cost": person["cost"],
        "unsubscribed": person["unsubscribed"],
    })

print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = candidates[i]
    i += 1
    checked += 1

    if person["id"] in sent_ids:
        status = "重複"
    elif person["unsubscribed"]:
        status = "已退訂"
    elif person["cost"] > remaining:
        status = "預算不足"
    else:
        status = "已發送"
        remaining -= person["cost"]
        sent_ids.append(person["id"])

    print(person["id"], "狀態:", status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("成功ID:", sent_ids, "總花費:", total_spent, "剩餘預算:", remaining, "已檢查:", checked, "未檢查:", unchecked)
```[cite: 1]

---