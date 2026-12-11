# 🗂️ Day 02 Q&A Log & Spaced Repetition

> **Lab:** Day 02 – Closures, Enclosing Cache & `try/finally` Resource Hygiene  
> **Created:** 2026-12-10 · **Tracker:** [`progress/spaced_repetition_log.md`](../../../../progress/spaced_repetition_log.md)

File này ghi lại các khái niệm bạn đã hỏi trong quá trình làm bài để ôn tập theo chu kỳ **Spaced Repetition** (`+1d`, `+3d`, `+7d`, `+21d`).

---

## 📅 Lịch ôn tập (Spaced Repetition Schedule)

| Concept | +1d | +3d | +7d | +21d | Confidence (1–5) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 1. `Callable[[Args...], Return]` & Higher-Order Function | ☐ | ☐ | ☐ | ☐ | — |
| 2. `typing.Protocol` (Structural Subtyping / Duck Typing) | ☐ | ☐ | ☐ | ☐ | 4 |
| 3. Closure & Mutable Enclosing State (`_handle_cache`) | ☐ | ☐ | ☐ | ☐ | 4 |
| 4. `try / except / finally` Resource Hygiene & Bare `raise` | ☐ | ☐ | ☐ | ☐ | 4 |
| 5. Duck Typing vs. Structural vs. Nominal Subtyping | ☐ | ☐ | ☐ | ☐ | — |
| 6. IDE & Static Type Checker (`mypy` / `pyright`) | ☐ | ☐ | ☐ | ☐ | — |
| 7. `@runtime_checkable` & Heavy-Import Decoupling (`Protocol`) | ☐ | ☐ | ☐ | ☐ | — |
| 8. Closure vs. Inheritance (`class` / `is-a`) | ☐ | ☐ | ☐ | ☐ | — |
| 9. API: Web API vs. Library/Function API | ☐ | ☐ | ☐ | ☐ | — |
| 10. Từ khóa `nonlocal` (vs `local` & `global`) | ☐ | ☐ | ☐ | ☐ | 4 |
| 11. Leading Underscore `_name` vs. Standalone `_` | ☐ | ☐ | ☐ | ☐ | — |
| 12. `dict.pop(key, None)` (Safe Eviction) | ☐ | ☐ | ☐ | ☐ | 5 |
| 13. Lazy Cache (`if k not in cache:` vs `.setdefault()` Trap) | ☐ | ☐ | ☐ | ☐ | 1 |
| 14. Bare `raise` vs `raise e` | ☐ | ☐ | ☐ | ☐ | 4 |

---

## 📝 Khái niệm đã hỏi & Câu hỏi ôn tập

### 1. `Callable[[Args...], Return]` & Higher-Order Function
- **Ghi chú:** **Higher-Order Function** là hàm nhận hàm khác làm tham số (`open_table_fn`, `write_fn`) hoặc trả về một hàm mới (`process_batch`). Type hint `Callable[[Any, MicroBatch, int], None]` mô tả một hàm nhận 3 tham số có kiểu `(Any, MicroBatch, int)` và trả về `None`.
- **Mental Model:** *"`Protocol` mô tả hình dáng của 1 **object** (có những method nào), thì `Callable` mô tả hình dáng của 1 **hàm** (nhận tham số gì, trả về kiểu gì)."*
- **Câu hỏi nhắc lại:** *Ý nghĩa của `Callable[[MicroBatch, int], None]` ở kiểu trả về của `create_batch_processor` là gì?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Nó cho biết `create_batch_processor` trả về một hàm (chính là `process_batch`) nhận 2 tham số kiểu `MicroBatch` và `int`, và trả về `None` — khớp đúng chữ ký mà PySpark `foreachBatch` yêu cầu.
  </details>

---

### 2. `typing.Protocol` (Structural Subtyping / Duck Typing)
- **Ghi chú:** `Protocol` định nghĩa một "hợp đồng" các method cần có (ở đây là `.persist()`, `.unpersist()`, `.is_empty()`). Bất kỳ object nào có đủ các method đó (dù là Spark `DataFrame` thật hay class giả trong unit test) đều hợp lệ mà **không cần kế thừa** từ `MicroBatch`.
- **Tại sao quan trọng:**
  - **Production (Decoupling & Third-party libs):** Bạn không thể sửa code `pyspark.sql.DataFrame` để bắt nó kế thừa `ABC` của bạn, nhưng dùng `Protocol` thì Spark `DataFrame` tự khớp. Cũng giúp đổi backend dễ dàng (`S3Writer`, `BigQueryWriter`, `LocalWriter`) mà không ràng buộc kế thừa.
  - **Testing:** Cho phép tạo fake/mock object trong Python thuần để test cực nhanh mà không cần bật `SparkSession`.
- **Câu hỏi nhắc lại:** *Sự khác biệt giữa kế thừa từ `ABC` (Abstract Base Class) và dùng `Protocol` là gì?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Với `ABC`, class con bắt buộc phải kế thừa tường minh (`class MyDF(MicroBatch)`). Với `Protocol`, không cần kế thừa — chỉ cần class có đủ method/chữ ký khớp là type checker chấp nhận (*duck typing* tĩnh).
  </details>

---

### 3. Closure & Mutable Enclosing State (`_handle_cache`)
- **Ghi chú:** **Closure** là hàm con (`process_batch`) ghi nhớ và truy cập được các biến ở hàm cha (`create_batch_processor`) ngay cả sau khi hàm cha đã trả về. `_handle_cache: dict[str, Any] = {}` nằm ở enclosing scope và sống xuyên suốt các lần gọi `process_batch`.
- **Tại sao không cần `nonlocal`:** Ta chỉ *thay đổi nội dung bên trong* dict (`_handle_cache[table_name] = ...`, `_handle_cache.pop(...)`), không gán lại biến `_handle_cache = ...` nên không cần `nonlocal`.
- **Câu hỏi nhắc lại:** *Tại sao sửa dict `_handle_cache` trong `process_batch` không cần từ khóa `nonlocal`, nhưng nếu viết `_handle_cache = {}` bên trong `process_batch` lại bị lỗi `UnboundLocalError`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Vì `dict` là mutable: `_handle_cache[k] = v` gọi method trên object dict hiện có mà không tạo biến cục bộ mới. Còn phép gán `_handle_cache = ...` làm Python coi `_handle_cache` là biến local của `process_batch`, che mất biến ở enclosing scope.
  </details>

---

### 4. `try / except / finally` Resource Hygiene & Bare `raise`
- **Ghi chú:**
  - `finally:` **luôn chạy** dù trong `try:` có `return` sớm (khi `is_empty()`) hay có exception từ `write_fn`, đảm bảo `persisted.unpersist()` luôn được gọi để tránh rò rỉ Executor RAM.
  - Trong `except Exception:`, xóa cache stale bằng `_handle_cache.pop(table_name, None)` rồi dùng **bare `raise`** (không đối số) để ném lại đúng exception gốc kèm nguyên vẹn traceback cho Spark/caller xử lý.
- **Câu hỏi nhắc lại:** *Nếu trong `try:` có `if persisted.is_empty(): return`, thì khối `finally: persisted.unpersist()` có chạy không?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Có! Python đảm bảo khối `finally:` luôn thực thi trước khi hàm thực sự thoát ra bởi `return` hay bởi `raise` exception.
  </details>

---

### 5. Duck Typing vs. Structural Subtyping vs. Nominal Subtyping
- **Ghi chú:**
  - **Duck Typing (Runtime):** *"Đi như vịt, kêu như vịt thì là vịt"* — không quan tâm tên class, cứ có method cần gọi lúc chạy là được (nhưng sai thì tới lúc chạy mới nổ `AttributeError`).
  - **Nominal Subtyping (Kế thừa truyền thống `ABC`):** Phải kế thừa tường minh (`class Child(Parent)`) mới được coi là kiểu con.
  - **Structural Subtyping (`Protocol`):** Là **Duck Typing được kiểm tra tĩnh (static)** bởi IDE/`mypy` trước khi chạy — chỉ cần có đủ method/chữ ký khớp, không cần kế thừa.
- **Câu hỏi nhắc lại:** *Vì sao người ta gọi `Protocol` (Structural Subtyping) là "static duck typing"?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Vì giống duck typing ở chỗ không cần kế thừa (chỉ cần có đủ hành vi/method khớp), nhưng khác ở chỗ được kiểm tra tĩnh ngay lúc viết code bằng IDE/`mypy` trước khi chương trình chạy.
  </details>

---

### 6. IDE & Static Type Checker (`mypy` / `pyright`)
- **Ghi chú:**
  - **IDE** (*Integrated Development Environment*, như VS Code, PyCharm): Môi trường viết code tích hợp autocomplete, debug, chạy test, và báo lỗi trực tiếp khi gõ.
  - **`mypy` / `pyright`**: Công cụ **kiểm tra kiểu tĩnh** (*static type checker*) cho Python. Nó đọc type hints (`str`, `Optional[T]`, `Callable`, `Protocol`) để bắt lỗi sai kiểu **trước khi chạy code**.
- **Câu hỏi nhắc lại:** *`mypy` có thực sự chạy code Python của bạn để tìm lỗi không, và nó dựa vào cái gì để kiểm tra?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Không — `mypy` chỉ phân tích tĩnh (*static analysis*) dựa trên các **type hints** (`table_name: str`, `MicroBatch(Protocol)`, `Callable[...]`) mà không thực thi chương trình, giúp phát hiện lỗi truyền sai kiểu trước khi chạy.
  </details>

---

### 7. `@runtime_checkable` & Heavy-Import Decoupling với `Protocol`
- **Ghi chú:** Ngoài việc hỗ trợ `mypy`/IDE, `Protocol` còn có 3 giá trị lớn:
  1. **`@runtime_checkable`**: Gắn lên `Protocol` để dùng được `isinstance(obj, MyProtocol)` ngay lúc **runtime** (ví dụ kiểm tra plugin bên ngoài có đủ method không).
  2. **Tránh Heavy Imports / Circular Imports**: `batch_factory.py` không cần `from pyspark.sql import DataFrame` (nặng, đòi hỏi JVM/Spark) mà vẫn dùng được với Spark `DataFrame`.
  3. **Self-documenting Contract & Autocomplete**: Người đọc code biết ngay object cần có những method gì mà không phải mò sang file khác.
- **Câu hỏi nhắc lại:** *Nếu muốn dùng `isinstance(obj, MicroBatch)` lúc runtime thì cần gắn decorator gì lên `MicroBatch(Protocol)`, và làm sao `Protocol` giúp tránh `import pyspark`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Gắn `@runtime_checkable` (từ `typing`). `Protocol` chỉ mô tả chữ ký các method cần có (`persist`, `unpersist`, `is_empty`) nên không cần import class `DataFrame` thật từ `pyspark` — giúp code nhẹ và chạy test không cần Spark.
  </details>

---

### 8. Closure vs. Inheritance (`class` / `is-a`)
- **Ghi chú:**
  - **Kế thừa (Inheritance):** Quan hệ *is-a* giữa các **class** (`class OrdersProcessor(BaseProcessor)`). Dùng để chia sẻ code/cấu trúc giữa các loại object; nặng nề nếu chỉ muốn đóng gói vài biến cấu hình cho 1 callback.
  - **Closure:** Kỹ thuật hàm lồng nhau để **gói dữ liệu vào một hàm** (không cần tạo `class`). Nhẹ, gọn, trả về thẳng callable khớp chữ ký API (như `foreachBatch`).
- **Câu hỏi nhắc lại:** *Khi chỉ cần tạo các callback 2 tham số `(batch_df, batch_id)` cho nhiều bảng khác nhau trong `foreachBatch`, tại sao Closure thường gọn hơn việc dùng Kế thừa (`class`)?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Closure không cần khai báo thêm class hay viết `__init__`/`__call__`, chỉ cần gọi factory function với `table_name` khác nhau để nhận về hàm mang sẵn ngữ cảnh & cache riêng của từng bảng.
  </details>

---

### 9. API: Web API vs. Library / Function API
- **Ghi chú:** **API** (*Application Programming Interface*) là bất kỳ giao diện/cánh cửa nào mà một phần mềm hoặc thư viện mở ra để code bên ngoài gọi vào — không chỉ riêng HTTP/REST API.
  - **Web/REST API:** Gọi qua mạng (`GET /orders`).
  - **Library/Function API:** Các hàm/method mà thư viện cung cấp cho bạn gọi trong code (ví dụ `writeStream.foreachBatch(fn)` là API của PySpark).
- **Câu hỏi nhắc lại:** *Khi nói "API `foreachBatch` của PySpark ép chữ ký 2 tham số", từ "API" ở đây có phải là gọi qua HTTP không?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Không — đó là **Library/Function API** (hàm/method mà thư viện PySpark mở ra để code Python của bạn tương tác với Spark engine).
  </details>

---

### 10. Từ khóa `nonlocal` (vs `local` & `global`)
- **Ghi chú:** `nonlocal` dùng trong **hàm con** để cho phép **gán lại (`=`)** một biến nằm ở **hàm cha bọc ngoài** (*enclosing scope*), thay vì tạo biến local mới.
  - `global x`: Trỏ tới biến ngoài cùng file (module scope).
  - `nonlocal x`: Trỏ tới biến của hàm cha gần nhất (enclosing scope).
  - Nếu là kiểu **immutable** (`int`, `str`) mà viết `count += 1` trong hàm con không có `nonlocal count` → nổ `UnboundLocalError`.
- **Câu hỏi nhắc lại:** *Khi viết bộ đếm `count = 0` ở hàm cha và `count += 1` ở hàm con, tại sao phải thêm `nonlocal count`, trong khi dùng `_handle_cache[k] = v` lại không cần?*
  <details>
  <summary>Đáp án gợi ý</summary>
  `count += 1` thực chất là phép gán lại biến `count = count + 1` (vì `int` immutable), nên Python mặc định coi `count` là biến local và báo `UnboundLocalError` nếu thiếu `nonlocal`. Còn `_handle_cache[k] = v` chỉ sửa nội dung bên trong `dict` (mutable) chứ không gán lại biến `_handle_cache`.
  </details>

---

### 11. Leading Underscore `_name` vs. Standalone `_`
- **Ghi chú:**
  - `_handle_cache` (**leading underscore** `_name`): Quy ước PEP 8 báo hiệu biến/hàm **nội bộ (*internal / private*)**, chỉ dùng bên trong module/closure này, không phải API công khai cho bên ngoài gọi.
  - `_` (**đứng một mình**, như `_ = yaml`): Quy ước biến **bỏ đi / không dùng tới** (*throwaway variable*).
- **Câu hỏi nhắc lại:** *Dấu `_` ở đầu tên `_handle_cache` khác gì với biến `_` đứng một mình trong `_ = yaml`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  `_handle_cache` là quy ước đánh dấu biến dùng nội bộ (private/internal), vẫn được dùng bình thường bên trong closure; còn `_` đứng một mình là biến bỏ đi, không định dùng lại giá trị đó.
  </details>

---

### 12. `dict.pop(key, None)` (Safe Eviction)
- **Ghi chú:**
  - `d.pop(key)` (1 tham số): Nếu `key` không tồn tại sẽ ném `KeyError`.
  - `d.pop(key, None)` (2 tham số): Tham số thứ 2 là giá trị mặc định trả về nếu `key` không có trong dict → xóa an toàn, **không bao giờ ném `KeyError`**.
- **Câu hỏi nhắc lại:** *Vì sao trong khối `except:` nên viết `_handle_cache.pop(table_name, None)` thay vì `_handle_cache.pop(table_name)`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Nếu lỗi xảy ra ở `open_table_fn(table_name)` trước khi `table_name` kịp được lưu vào `_handle_cache`, gọi `.pop(table_name)` không có `None` sẽ ném thêm `KeyError` và che mất exception gốc.
  </details>

---

### 13. Lazy Cache (`if k not in cache:` vs `.setdefault()` Trap)
- **Ghi chú:**
  - **Lazy populate & reuse:** Chỉ gọi `open_table_fn(table_name)` khi `table_name not in _handle_cache`.
  - **Bẫy cần tránh:** Không dùng `_handle_cache.setdefault(table_name, open_table_fn(table_name))` vì Python evaluate đối số trước khi gọi hàm → `open_table_fn` sẽ bị gọi lại ở **mọi** micro-batch dù đã có trong cache!
- **Câu hỏi nhắc lại:** *Tại sao dùng `_handle_cache.setdefault(table_name, open_table_fn(table_name))` lại làm hỏng cơ chế cache?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Vì Python tính toán giá trị các tham số trước khi thực thi `.setdefault(...)`, nên `open_table_fn(table_name)` vẫn bị gọi ở mọi batch kể cả khi `table_name` đã có sẵn trong `_handle_cache`.
  </details>

---

### 14. Bare `raise` vs `raise e`
- **Ghi chú:**
  - **Bare `raise`** (trong `except Exception:`): Ném lại exception đang bắt và **giữ nguyên vẹn stacktrace gốc** trỏ thẳng về nơi lỗi thật sự phát sinh.
  - **`raise e`** (trong `except Exception as e:`): Nếu chỉ ném lại đúng lỗi cũ thì dư biến `e` và thêm frame tại dòng `raise e` vào traceback. Chỉ dùng `as e` khi cần log `e` hoặc bọc thành lỗi khác (`raise NewError(...) from e`).
- **Câu hỏi nhắc lại:** *Khi chỉ muốn xóa cache rồi ném lại nguyên vẹn lỗi cho Spark xử lý, tại sao nên viết `except Exception:` + `raise` thay vì `except Exception as e:` + `raise e`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Bare `raise` sạch hơn (không tạo biến `e` thừa) và giữ nguyên stacktrace gốc trỏ đúng vào dòng gây lỗi trong `write_fn` thay vì thêm frame ở dòng `raise e`.
  </details>
