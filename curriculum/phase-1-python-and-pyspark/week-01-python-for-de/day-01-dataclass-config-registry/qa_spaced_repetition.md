# 🗂️ Day 01 Q&A Log & Spaced Repetition

> **Lab:** Day 01 – Declarative Dataclass Config Registry  
> **Created:** 2026-12-09 · **Tracker:** [`progress/spaced_repetition_log.md`](../../../../progress/spaced_repetition_log.md)

File này ghi lại các khái niệm bạn đã hỏi trong quá trình làm bài để ôn tập theo chu kỳ **Spaced Repetition** (`+1d`, `+3d`, `+7d`, `+21d`).

---

## 📅 Lịch ôn tập (Spaced Repetition Schedule)

| Concept | +1d | +3d | +7d | +21d | Confidence (1–5) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 1. Fail-Fast Validation | ☐ | ☐ | ☐ | ☐ | 4 |
| 2. `@dataclass` vs `dict` & Boilerplate | ☐ | ☐ | ☐ | ☐ | 5 |
| 3. Derived `@property` | ☐ | ☐ | ☐ | ☐ | 4 |
| 4. Hook & cơ chế `__post_init__` trong `dataclasses.py` | ☐ | ☐ | ☐ | ☐ | 3 |
| 5. Built-in `hasattr(cls, name)` | ☐ | ☐ | ☐ | ☐ | 3 |
| 6. `NotImplementedError` & Unreachable Code | ☐ | ☐ | ☐ | ☐ | — |
| 7. `Optional[T]` & Function Signature Type Hints | ☐ | ☐ | ☐ | ☐ | — |
| 8. Throwaway Variable `_` (`_ = yaml`) | ☐ | ☐ | ☐ | ☐ | — |
| 9. YAML & `yaml.safe_load` | ☐ | ☐ | ☐ | ☐ | — |
| 10. `dict["key"]` vs `dict.get("key", default)` | ☐ | ☐ | ☐ | ☐ | 5 |

---

## 📝 Khái niệm đã hỏi & Câu hỏi ôn tập

### 1. Fail-Fast Validation
- **Ghi chú:** Kiểm tra tính hợp lệ của config ngay lúc khởi động (lúc parse YAML và khởi tạo object) và `raise ValueError` lập tức nếu sai, thay vì đợi pipeline chạy nửa chừng mới chết.
- **Tại sao quan trọng:** Spark job tốn thời gian xin cluster/khởi tạo `SparkSession`; Fail-Fast giúp bắt lỗi trong vài mili-giây, tránh tốn tài nguyên và tránh ghi dữ liệu rác.
- **Câu hỏi nhắc lại:** *Nếu bỏ check `primary_key` rỗng ở `__post_init__` và để đến lúc PySpark `writeStream` mới phát hiện ra thì hậu quả thực tế là gì?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Job mất vài phút khởi tạo SparkSession và đọc dữ liệu từ Kafka rồi mới fail, gây lãng phí tài nguyên cluster, khó debug hơn (stacktrace nằm sâu trong executor), và có nguy cơ ghi dữ liệu lỗi/trùng lặp nửa vời.
  </details>

---

### 2. `@dataclass` vs `dict` & Boilerplate
- **Ghi chú:** `@dataclass` tự sinh `__init__`, `__repr__`, `__eq__` (giảm ~55 dòng boilerplate cho `TableConfig` 9 fields). So với `dict` thô từ YAML, `@dataclass` có schema rõ ràng, type hints đầy đủ và IDE autocomplete.
- **Câu hỏi nhắc lại:** *Nếu không dùng `@dataclass` cho một class có 9 fields và sau này bạn thêm 1 field mới (ví dụ `retention_days`), bạn phải sửa tối thiểu bao nhiêu chỗ trong class thường?*
  <details>
  <summary>Đáp án gợi ý</summary>
  4 chỗ: tham số của `__init__`, dòng `self.retention_days = retention_days`, chuỗi trong `__repr__`, và tuple so sánh trong `__eq__`. Với `@dataclass`, chỉ cần thêm đúng 1 dòng khai báo field.
  </details>

---

### 3. Thuộc tính dẫn xuất (`@property`)
- **Ghi chú:** Thuộc tính không nhập tay trong YAML mà tự tính từ các field gốc (ví dụ `kafka_topic`, `bronze_path`, `silver_path`). Dùng `@property` để truy cập như biến (`cfg.bronze_path`, không cần `()`) và mặc định là read-only.
- **Tại sao quan trọng:** Giữ *Single Source of Truth*, tránh người vận hành gõ sai bucket hoặc lệch quy ước chữ hoa/thường.
- **Câu hỏi nhắc lại:** *Điểm khác biệt khi gọi một method bình thường vs một `@property` là gì, và chuyện gì xảy ra nếu code bên ngoài cố gán `cfg.bronze_path = "s3a://other"`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  `@property` gọi không có dấu ngoặc `()` (`cfg.bronze_path`). Vì không định nghĩa setter nên gán giá trị sẽ ném `AttributeError` (read-only), giúp bảo vệ đường dẫn chuẩn không bị ghi đè nhầm.
  </details>

---

### 4. Hook & Cơ chế `__post_init__` trong `dataclasses.py`
- **Ghi chú:**
  - **Hook:** Điểm chờ do framework/thư viện chừa sẵn để bạn móc logic riêng vào; bạn không tự gọi nó mà framework tự gọi đúng thời điểm.
  - **Trong CPython `dataclasses.py`:**
    1. Khai báo `_POST_INIT_NAME = '__post_init__'`.
    2. Trong `_process_class`: kiểm tra `has_post_init = hasattr(cls, _POST_INIT_NAME)`.
    3. Trong `_init_fn`: nếu `has_post_init` là `True`, tự động chèn `self.__post_init__(...)` vào **dòng cuối của `__init__`**.
- **Câu hỏi nhắc lại:** *Vì sao bạn không thấy tên `__post_init__` xuất hiện trong hàm `def dataclass(...)` mà nó vẫn chạy sau `__init__`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  `dataclass()` chỉ là wrapper gọi `_process_class()`. `_process_class()` dùng `hasattr(cls, _POST_INIT_NAME)` để kiểm tra, rồi truyền cờ `has_post_init` vào `_init_fn()` để ghép lời gọi `self.__post_init__()` vào cuối code của `__init__` được sinh tự động.
  </details>

---

### 5. Built-in `hasattr(obj, name)`
- **Ghi chú:** Hàm built-in của Python kiểm tra xem `obj` (object hoặc class) có thuộc tính/method tên `name` (dạng `str`) hay không, trả về `bool` (`True`/`False`).
- **Câu hỏi nhắc lại:** *Trong dòng `has_post_init = hasattr(cls, _POST_INIT_NAME)`, `cls` là gì và hàm trả về kiểu dữ liệu gì?*
  <details>
  <summary>Đáp án gợi ý</summary>
  `cls` là chính class đang được trang trí bởi `@dataclass` (ví dụ `TableConfig`), còn `hasattr` trả về `bool` (`True` nếu class hoặc class cha có định nghĩa `__post_init__`, ngược lại `False`).
  </details>

---

### 6. `NotImplementedError` & Unreachable Code
- **Ghi chú:** `raise NotImplementedError(...)` là placeholder giữ chỗ trong starter code (hoặc abstract base class) để báo rằng hàm chưa được cài đặt, thay vì trả về `None` một cách im lặng. Khi đã viết xong code, **phải xóa nó đi**:
  - Đặt sau `return` → thành **unreachable code** (code chết, linter cảnh báo).
  - Đặt cuối hàm không có `return` (như `__post_init__`) → luôn nổ lỗi khi gọi.
- **Câu hỏi nhắc lại:** *Tại sao trong `starter` code hay đặt `raise NotImplementedError(...)` thay vì `pass`, và điều gì xảy ra nếu bạn quên xóa nó ở cuối `__post_init__`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  `pass` sẽ khiến hàm trả về `None` một cách im lặng và dễ gây lỗi khó hiểu ở bước sau, còn `NotImplementedError` báo rõ ngay hàm nào chưa làm. Nếu quên xóa ở cuối `__post_init__`, mọi lần khởi tạo `TableConfig` đều nổ `NotImplementedError` dù validation phía trên đã chạy đúng.
  </details>

---

### 7. `Optional[T]` & Function Signature Type Hints
- **Ghi chú:** `Optional[List[str]] = None` nghĩa là tham số có thể nhận `List[str]` **hoặc** `None` (viết tắt của `Union[List[str], None]`), và mặc định là `None` nếu người gọi không truyền. Kiểu trả về `-> List[TableConfig]` cho biết hàm trả về danh sách các object `TableConfig`.
- **Tại sao quan trọng:** Giúp IDE autocomplete, công cụ kiểm tra kiểu (`mypy`/`pyright`) bắt lỗi truyền sai kiểu trước khi chạy pipeline.
- **Câu hỏi nhắc lại:** *Trong `tier_filter: Optional[List[str]] = None`, tại sao vừa cần `Optional[List[str]]` vừa cần `= None`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  `Optional[List[str]]` là **type hint** báo cho người đọc/IDE biết giá trị có thể là `None` hoặc `List[str]`; còn `= None` là **giá trị mặc định** khi caller bỏ qua tham số (ví dụ `load_table_registry(yaml_content)`). Thiếu `= None` thì tham số vẫn bắt buộc phải truyền.
  </details>

---

### 8. Throwaway Variable `_` (`_ = yaml`)
- **Ghi chú:** Trong Python, `_` là quy ước cho biến "bỏ đi / không dùng tới". Dòng `_ = yaml` ở starter code dùng để đánh lừa linter (`ruff`/`flake8`) khỏi báo lỗi `unused import` khi bạn chưa viết code gọi `yaml.safe_load(...)`. Khi đã dùng `yaml` ở dưới, có thể xóa dòng này.
- **Câu hỏi nhắc lại:** *Dòng `_ = yaml` có tác dụng gì lúc runtime không, và khi nào bạn nên xóa nó?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Không có tác dụng logic lúc runtime — nó chỉ giúp tránh cảnh báo `unused import` của linter trong file starter. Khi bạn đã dùng `yaml.safe_load(...)` trong hàm thì nên xóa `_ = yaml` đi cho sạch code.
  </details>

---

### 9. YAML & `yaml.safe_load`
- **Ghi chú:** **YAML** (*YAML Ain't Markup Language*) là định dạng file cấu hình dạng text dễ đọc, dùng thụt lề (indentation) thay cho `{}` của JSON. Trong Python, `import yaml` nạp module `PyYAML`; hàm `yaml.safe_load(text)` chuyển YAML thành `dict` / `list` / `str` / `bool` / `None` của Python một cách an toàn (không cho thực thi code tùy ý như `yaml.load`).
- **Câu hỏi nhắc lại:** *`yaml.safe_load(yaml_content)` trả về kiểu dữ liệu gì khi file YAML rỗng, và tại sao ta nên dùng `safe_load` thay vì `load`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Khi file YAML rỗng (hoặc chỉ có comment), `yaml.safe_load` trả về `None` (nên hay viết `yaml.safe_load(...) or {}`). Dùng `safe_load` để chặn lỗ hổng bảo mật (arbitrary code execution) từ các tag YAML không tin cậy.
  </details>

---

### 10. `dict["key"]` vs `dict.get("key", default)`
- **Ghi chú:**
  - `d["key"]`: Dùng cho **trường bắt buộc**. Nếu thiếu key sẽ ném `KeyError` ngay lập tức (Fail-Fast).
  - `d.get("key", default)`: Dùng cho **trường tùy chọn** có giá trị mặc định (mặc định là `None` nếu không truyền `default`).
- **Tại sao quan trọng:** Nếu dùng `.get("name")` cho trường bắt buộc `name` mà YAML thiếu `name`, nó âm thầm truyền `None` vào `TableConfig` rồi mãi sau mới nổ `AttributeError: 'NoneType' object has no attribute 'lower'`.
- **Câu hỏi nhắc lại:** *Khi parse YAML config thành `TableConfig`, khi nào nên dùng `tbl["key"]` và khi nào nên dùng `tbl.get("key", default)`?*
  <details>
  <summary>Đáp án gợi ý</summary>
  Dùng `tbl["key"]` cho các trường bắt buộc (`name`, `source_database`, `source_schema`, `primary_key`) để Fail-Fast bằng `KeyError` nếu thiếu. Dùng `tbl.get("key", default)` cho các trường tùy chọn có default (`tier`, `stream_source`, `enabled`, `partition_column`).
  </details>
