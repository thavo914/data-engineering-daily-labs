# 🗂️ Day 03 Q&A Log & Spaced Repetition

> **Lab:** Day 03 – Delta OCC Concurrency Retry & Snapshot Reload  
> **Created:** 2026-12-14 · **Tracker:** [`progress/spaced_repetition_log.md`](../../../../progress/spaced_repetition_log.md)

File này ghi lại các khái niệm bạn đã hỏi trong quá trình làm bài để ôn tập theo chu kỳ **Spaced Repetition** (`+1d`, `+3d`, `+7d`, `+21d`).

---

## 📅 Lịch ôn tập (Spaced Repetition Schedule)

| Concept | +1d | +3d | +7d | +21d | Confidence (1–5) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 1. OCC (Optimistic Concurrency Control) & Snapshot Reload | ☐ | ☐ | ☐ | ☐ | 5 |
| 2. `TypeVar("T")` (Generic Type Hint) | ☐ | ☐ | ☐ | ☐ | 5 |
| 3. Selective Exception Classification (Transient vs. Permanent) | ☐ | ☐ | ☐ | ☐ | 5 |
| 4. Linear Backoff & `sleep_fn` Dependency Injection | ☐ | ☐ | ☐ | ☐ | 1 |
| 5. `any(...)` & `str(exc)` Exception Classification | ☐ | ☐ | ☐ | ☐ | — |
| 6. Delta Lake Snapshot & `_delta_log` Versioning | ☐ | ☐ | ☐ | ☐ | — |
| 7. Pyright Return-Path Analysis & Guard Clause | ☐ | ☐ | ☐ | ☐ | 4 |

---

## 📝 Khái niệm đã hỏi & Câu hỏi ôn tập

### 1. OCC (Optimistic Concurrency Control) & Snapshot Reload
- **Ghi chú:** Delta Lake không khóa cứng bảng khi đọc; 2 job (ví dụ Streaming MERGE và Hourly Compaction) có thể cùng đọc snapshot `v1` và cùng cố commit `v2`. Job đến sau bị từ chối với lỗi OCC (`ConcurrentAppendException`, `MetadataChangedException`). Khi retry, bắt buộc gọi `on_retry_reload()` để nạp snapshot mới nhất trước khi chạy lại.
- **Câu hỏi nhắc lại:** *Nếu retry khi gặp lỗi OCC mà quên gọi `on_retry_reload()`, điều gì sẽ xảy ra?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Job vẫn giữ trạng thái/snapshot cũ đã lỗi thời nên khi thử commit lại sẽ tiếp tục va chạm vào phiên bản cũ và thất bại tiếp.
  </details>

---

### 2. `TypeVar("T")` (Generic Type Hint)
- **Ghi chú:** `T = TypeVar("T")` dùng cho hàm wrapper tổng quát như `execute_with_occ_retry(operation_fn: Callable[[], T]) -> T`. Nó nói với IDE/`mypy` rằng: *"Hàm `operation_fn` trả về kiểu gì (`int`, `str`, `DataFrame`...), thì `execute_with_occ_retry` trả về đúng kiểu đó"* — thay vì dùng `Any` làm mất autocomplete.
- **Câu hỏi nhắc lại:** *Vì sao ở `execute_with_occ_retry` ta dùng `T = TypeVar("T")` thay vì ghi kiểu trả về là `Any`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  `Any` làm mất thông tin kiểu trả về đối với IDE/`mypy`. `TypeVar("T")` bảo toàn chính xác kiểu mà `operation_fn` trả về (ví dụ truyền hàm trả về `int` thì IDE biết kết quả là `int`).
  </details>

---

### 3. Selective Exception Classification (Transient vs. Permanent Error)
- **Ghi chú:**
  - **Transient error (lỗi tạm thời):** Xung đột OCC nhất thời (`CONCURRENCY_KEYWORDS`) → **nên retry**.
  - **Permanent error (lỗi vĩnh viễn):** Lỗi schema, thiếu quyền, `ValueError` → thử lại 100 lần vẫn sai → **re-raise ngay ở attempt 1**.
- **Câu hỏi nhắc lại:** *Tại sao không nên dùng `except Exception:` rồi retry mù quáng mọi lỗi?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Retry lỗi vĩnh viễn (như sai schema hay thiếu cột) chỉ làm lãng phí thời gian backoff và tài nguyên cluster mà chắc chắn vẫn fail; cần phân loại có chọn lọc để Fail-Fast với lỗi không thể tự khỏi.
  </details>

---

### 4. Linear Backoff & `sleep_fn` Dependency Injection
- **Ghi chú:**
  - **Linear Backoff:** Thời gian chờ tăng đều theo số lần thử: `base_backoff_sec * attempt` (`2s`, `4s`, ...), giúp các writer tách nhau ra thay vì đâm đầu vào nhau cùng lúc.
  - **Dependency Injection (`sleep_fn = time.sleep`):** Production ngủ thật bằng `time.sleep`; Unit Test truyền hàm giả `lambda s: sleeps.append(s)` để test chạy tức thì (~0.01s) mà vẫn kiểm chứng được đúng danh sách thời gian ngủ.
- **Câu hỏi nhắc lại:** *Tại sao truyền `sleep_fn: Callable[[float], None] = time.sleep` làm tham số lại tốt hơn gọi thẳng `time.sleep(...)` bên trong hàm?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Giúp unit test thay thế bằng fake sleep (ghi nhận số giây vào list mà không chờ thật), khiến test chạy trong vài mili-giây và không phụ thuộc vào đồng hồ hệ thống, trong khi production vẫn mặc định dùng `time.sleep`.
  </details>

---

### 5. `any(...)` & `str(exc)` Exception Classification
- **Ghi chú:** Trong PySpark/Delta Lake, exception từ JVM thường được bọc thành `RuntimeError` hoặc `Py4JJavaError`, nên ta dùng `str(exc)` để đọc nội dung thông báo lỗi và `any(kw in str(exc) for kw in CONCURRENCY_KEYWORDS)` để kiểm tra xem có chứa từ khóa OCC nào không. `any(...)` dừng ngay (*short-circuit*) khi gặp kết quả `True` đầu tiên.
- **Câu hỏi nhắc lại:** *Vì sao ở `is_concurrency_error(exc)` ta kiểm tra từ khóa trong `str(exc)` thay vì chỉ `isinstance(exc, ...)`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Vì các lỗi Delta/Spark từ JVM thường được bọc chung dưới `RuntimeError` hoặc `Py4JJavaError`, tên lỗi thật (`ConcurrentAppendException`, `MetadataChangedException`) nằm trong chuỗi thông báo `str(exc)`.
  </details>

---

### 6. Delta Lake Snapshot & `_delta_log` Versioning
- **Ghi chú:** Một bảng Delta Lake gồm các file Parquet + transaction log (`_delta_log/00001.json`, `00002.json`...). **Snapshot** là trạng thái chính xác của bảng (tập hợp các file Parquet đang hợp lệ) tại một phiên bản `vN`. Khi một job khác commit tạo ra `v2` trong lúc bạn đang xử lý trên `v1`, commit của bạn bị từ chối (OCC conflict) và cần `on_retry_reload()` để nạp lại snapshot `v2` mới nhất trước khi thử lại.
- **Câu hỏi nhắc lại:** *Trong Delta Lake, "snapshot mới nhất" của một bảng thực chất là gì?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Là trạng thái dữ liệu (danh sách các file Parquet hợp lệ và metadata) ở phiên bản commit mới nhất được ghi nhận trong `_delta_log/`.
  </details>

---

### 7. Pyright Return-Path Analysis & Guard Clause
- **Ghi chú:** Trình kiểm tra kiểu tĩnh (`Pyright`) không tính trước được số lần lặp của `for attempt in range(1, max_attempts + 1)`. Nếu không có `raise` ở cuối hàm, Pyright cho rằng hàm có thể rơi xuống cuối và trả về `None` (sai kiểu `T`).
  - `raise RuntimeError(...)` ở cuối hàm: đóng mọi đường thoát trả về `None` để pass Pyright.
  - `if max_attempts < 1: raise ValueError(...)` ở đầu hàm: Fail-Fast bảo vệ runtime khỏi đầu vào vô nghĩa (`0` hoặc số âm).
- **Câu hỏi nhắc lại:** *Vì sao dù đã viết `if max_attempts < 1: raise ValueError(...)` ở đầu hàm, Pyright vẫn có thể báo lỗi nếu thiếu `raise` ở cuối vòng `for`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Vì Pyright không suy luận toán học từ điều kiện `max_attempts >= 1` để khẳng định `range(1, max_attempts + 1)` luôn chạy ít nhất 1 vòng; nó vẫn cần một câu lệnh `raise` hoặc `return` ở cuối hàm để chắc chắn không có nhánh nào rơi ra trả về `None`.
  </details>
