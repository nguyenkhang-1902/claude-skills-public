---
name: observability-and-instrumentation
description: "Gắn telemetry để hành vi trên production nhìn thấy và chẩn đoán được: structured log có correlation ID, metric RED/USE với label giới hạn, distributed tracing OpenTelemetry, cảnh báo theo triệu chứng kèm runbook. Dùng khi thêm service/endpoint/background job/tích hợp ngoài, khi ship tính năng chạy production, khi sự cố mất quá lâu để chẩn đoán, hoặc khi thiết lập/review quy tắc cảnh báo (\"thêm log\", \"giám sát\", \"alert\", \"tracing\", \"runbook\"). Chẩn đoán lỗi đang xảy ra thì dùng superpowers:systematic-debugging."
metadata:
  author: "Addy Osmani (bản gốc), Nguyễn Khang (chắt lọc, viết lại tiếng Việt)"
---

# /observability-and-instrumentation — Code phải quan sát được

Code không quan sát được thì không vận hành được. Viết instrumentation **cùng lúc** với tính năng, như viết test; ship không telemetry thì lỗi đầu tiên người dùng báo là một cuộc điều tra thủ công thay vì một câu truy vấn.

> Chắt lọc từ [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (MIT), viết lại bằng tiếng Việt, không chép nguyên văn.

## 1. Đặt câu hỏi trước khi gắn
Viết 2–4 câu mà người trực ca sẽ hỏi (vd với retry thanh toán: bao nhiêu % thành công lần đầu so với sau retry? thất bại vĩnh viễn do đâu? provider có chậm hơn bình thường không?). Mỗi tín hiệu phải trả lời ít nhất 1 câu; không đặt được câu hỏi thì chưa gắn.

## 2. Chọn loại tín hiệu
Metric cho biết **có** vấn đề, trace cho biết **ở đâu**, log cho biết **vì sao**.

## 3. Structured log
- Log theo **sự kiện**, mỗi dòng là JSON với tên sự kiện ổn định (`payment_failed`) và trường máy đọc được; không nội suy chuỗi văn xuôi.
- Mức: `error` (vi phạm bất biến, cần xử lý) · `warn` (suy giảm nhưng đã xử lý) · `info` (sự kiện nghiệp vụ) · `debug` (tắt mặc định ở production).
- **Correlation/request ID bắt buộc:** tạo hoặc nhận ở biên hệ thống, gắn vào mọi log, span và lời gọi ra ngoài (trả lại qua header `x-request-id`).
- Log sink có nhiều điểm vào (scheduler, replay, CLI thủ công) → thêm trường **`entryPoint`** đặt lúc bắt đầu và truyền cùng ID (đừng dùng tên `source`, ECS giữ cho trường mạng).
- **Không log secret, token, mật khẩu, PII đầy đủ**; dùng allowlist trường, không log cả request body. Với app dính PII/tài chính: IP băm, nhật ký thao tác nhạy cảm chỉ-thêm.

## 4. Metric
- **RED** cho mọi endpoint và dependency ngoài: Rate, Errors, Duration (histogram, **không dùng trung bình**, đọc p50/p95/p99). **USE** cho tài nguyên (queue, pool, host): Utilization, Saturation, Errors.
- **Cardinality là nguyên nhân thất bại chính:** label lấy từ tập nhỏ cố định (route template `/api/tasks/:id`, status class `5xx`, tên provider). **Cấm** user_id, email, request_id, URL đầy đủ, nội dung lỗi làm label; tra cứu cardinality cao thuộc về log/trace.
- Dùng OpenTelemetry metrics API cho trung lập nhà cung cấp.

## 5. Tracing
OpenTelemetry; auto-instrumentation phủ HTTP/gRPC/DB phổ biến, import module tracing trước mọi thứ khác. Chỉ thêm span thủ công quanh đơn vị công việc có ý nghĩa, kèm thuộc tính dùng để lọc. Truyền context qua mọi ranh giới bất đồng bộ (header HTTP, metadata queue) kẻo trace đứt. Mặc định head-based sampling tỷ lệ thấp, giữ 100% lỗi nếu backend hỗ trợ tail sampling.

## 6. Cảnh báo theo triệu chứng người dùng cảm nhận
Gọi người trực khi: tỷ lệ lỗi > 1% trong 5 phút, p99 > 2s, tuổi queue > 10 phút. CPU 85%, pod restart, đĩa 70% chỉ lên dashboard. Mỗi cảnh báo: làm được việc gì đó (nếu phản hồi là "bỏ qua, tự hết" thì xóa), có link **runbook**, ngưỡng và thời lượng có căn cứ (SLO hoặc dữ liệu lịch sử), chỉ **2 mức: page** (xử lý ngay) và **ticket** (trong tuần). Runbook ba dòng để trong `docs/runbooks/`, tên theo cảnh báo: *Means / First check / Escalate to*; cập nhật khi đóng sự cố.

## 7. Kiểm chính telemetry (nó cũng là code, cũng sai được)
Gây lỗi ở staging rồi tìm theo `requestId`, trường có cấu trúc (không phải `[object Object]`) · gửi traffic thử, metric ra đúng label, giá trị hợp lý · theo một request qua các service, không đứt span · kích hoạt từng cảnh báo mới một lần (hạ ngưỡng tạm), đến đúng kênh, link runbook sống · một lỗi gây ra ở staging phải xác định được **chỉ bằng telemetry**.

## Dấu hiệu làm sai
PR có retry/queue/gọi ngoài mà không có telemetry mới · log ghép chuỗi · không có correlation ID · label là user ID hoặc URL thô · độ trễ chỉ theo dõi bằng trung bình · cảnh báo nổ mỗi ngày bị xác nhận mà không làm gì · cảnh báo theo nguyên nhân (CPU) gọi người trực trong khi tỷ lệ lỗi người dùng không được giám sát · secret hay request body đầy đủ xuất hiện trong log · "chạy được trên máy tôi" là bằng chứng duy nhất.

## Phối hợp
`superpowers:systematic-debugging` (chẩn đoán lỗi đang xảy ra). Skill này lo tầng **ứng dụng**, không thay giám sát cấp máy.
