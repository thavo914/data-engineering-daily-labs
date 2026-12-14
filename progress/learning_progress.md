# 📍 Learning Progress Tracker

> **Nguyên tắc cốt lõi:** Tiến độ tính theo **số buổi học thực tế (Active Study Days)**, **không** tính theo ngày lịch.
> - Ngày nào **không học** → **không tăng `Current Day`**, giữ nguyên vị trí hiện tại.
> - Chỉ tăng `Current Day` sang bài tiếp theo khi bạn đã hoàn thành bài hiện tại (implement `starter/`, pass `pytest`, và nắm được ý chính).
> - **Đồng bộ với `spaced_repetition_log.md`:** Dùng `learning_progress.md` làm nơi cập nhật duy nhất trong tuần (Day 01–05) để tránh lệch dữ liệu; đến **Day 06** mới tổng hợp ngày hoàn thành & độ khó sang [`progress/spaced_repetition_log.md`](spaced_repetition_log.md).

---

## 🎯 Trạng thái hiện tại (Current State)

| Thuộc tính | Giá trị |
| :--- | :--- |
| **Current Day** | `Day 04` — Daemon Watchdog & Threading |
| **Week / Phase** | Phase 1 · Week 01 (`week-01-python-for-de`) |
| **Active Study Days** | `5` |
| **Planned Start Date** | `2026-12-07` |
| **Last Studied Date** | `2026-12-14` |
| **Status** | ⏳ Ready for Day 04 |

---

## 📋 Danh sách bài học — Phase 1 · Week 01

| Day | Topic | Lab Path | Status | Started Date | Completed Date | Notes |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **Day 01** | Dataclass Config Registry | `curriculum/phase-1-python-and-pyspark/week-01-python-for-de/day-01-dataclass-config-registry` | ✅ Done | `2026-12-08` | `2026-12-09` | Pass 4/4 pytest, `ruff` OK, hoàn thành Active Recall & `qa_spaced_repetition.md` |
| **Day 02** | Closures & Batch Factory | `curriculum/phase-1-python-and-pyspark/week-01-python-for-de/day-02-closures-and-batch-factory` | ✅ Done | `2026-12-10` | `2026-12-11` | Pass 3/3 pytest, `ruff` OK, hoàn thành Active Recall & `qa_spaced_repetition.md` |
| **Day 03** | OCC Retry & Backoff | `curriculum/phase-1-python-and-pyspark/week-01-python-for-de/day-03-retry-and-occ-backoff` | ✅ Done | `2026-12-14` | `2026-12-14` | Pass 3/3 pytest, `ruff` OK, hoàn thành Active Recall & `+3d Review` Day 01–02 |
| **Day 04** | Daemon Watchdog & Threading | `curriculum/phase-1-python-and-pyspark/week-01-python-for-de/day-04-daemon-watchdog-and-threading` | ⬜ Todo | — | — | — |
| **Day 05** | Incident Lab: Blind Subprocess Timeout | `curriculum/phase-1-python-and-pyspark/week-01-python-for-de/day-05-incident-triage-log-stream-and-timeout` | ⬜ Todo | — | — | — |
| **Day 06** | Week 1 Spaced Repetition | `curriculum/phase-1-python-and-pyspark/week-01-python-for-de/day-06-spaced-repetition-and-review` | ⬜ Todo | — | — | Ôn tập + tổng hợp sang `spaced_repetition_log.md` |

> **Quy ước Status:** `⬜ Todo` · `🔄 Restart` · `⏳ In Progress` · `✅ Done`

---

## 🗓️ Nhật ký buổi học (Study Sessions Log)

Mỗi hôm có học, thêm 1 dòng vào bảng dưới đây. Ngày nghỉ **không cần ghi** và **không tăng `Current Day`**.

| Date | Day | Duration | Outcome | Notes / Blockers |
| :--- | :---: | :---: | :--- | :--- |
| `2026-12-05` | Day 01 | — | Reset & Lên lịch | Reset progress, đặt lịch bắt đầu lại từ thứ 2 `2026-12-07` |
| `2026-12-08` | Day 01 | — | Bắt đầu lại | Review bối cảnh Production & starter `config_registry.py` |
| `2026-12-09` | Day 01 | — | ✅ Done (4/4 pytest) | Hoàn thiện `TableConfig` & `load_table_registry`, pass `ruff` + Active Recall |
| `2026-12-10` | Day 02 | — | Học khái niệm | `Protocol`, `Callable`, Closure & `try/finally` trong `batch_factory.py` |
| `2026-12-11` | Day 02 | — | ✅ Done (3/3 pytest) | Hoàn thiện `process_batch`, pass `ruff` + Active Recall (`nonlocal`, `.pop`, `.setdefault()`) |
| `2026-12-14` | Day 03 | — | ✅ Done (3/3 pytest) | Hoàn thiện `occ_retry.py`, pass `ruff` + Active Recall Day 03 + `+3d Review` Day 01–02 |
