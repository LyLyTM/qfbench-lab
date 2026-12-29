# qfbench-lab

Kiểm chứng số học chính xác (số nguyên/`Fraction`, thư viện chuẩn thuần) các con số
headline của **QuantitativeFinance-Bench (QF-Bench)** — benchmark thực thi cho tác tử
AI trên các bài toán tài chính định lượng thật: mỗi task chạy trong container Docker
cách ly mạng với dữ liệu tài chính thật, và một lượt chạy chỉ pass khi mọi deliverable
bắt buộc cùng mọi checkpoint của verifier đều thành công.

Nguồn duy nhất đã đọc: abstract arXiv:2612.44333 (Zeyu Cao và 28 đồng tác giả; nộp
28/12/2026). Lab **không** tái lập benchmark gốc; nó hình thức hoá những gì các con
số đã công bố hàm ý, chặn được, hoặc còn để ngỏ. Abstract không nêu mẫu số của hai
tỉ lệ pass, số lần lặp mỗi task, phân phối assertion theo task, tỉ lệ ba lớp lỗi,
hay "hệ tốt nhất" và "baseline một lần gọi" được chọn từ tập cấu hình nào.

Số liệu abstract công bố: 86 task do người làm nghề viết, phủ 8 lĩnh vực (phái sinh,
thu nhập cố định, tín dụng, quản trị rủi ro, factor, backtesting, vi cấu trúc, NLP
tài chính); khung kiểm chứng phân cấp với hơn 3.300 assertion mã hoá các kiểm tra
chuyên ngành (cận no-arbitrage, put-call parity, chẩn đoán hội tụ); Finance-Zero là
baseline không-tác-tử để hiệu chuẩn độ khó, kèm gán lỗi tự động ba lớp Computation /
Convention / Mislabeling; đánh giá 38 cấu hình model nền Finance-Zero và 9 cấu hình
CLI-agent sản xuất, hệ tốt nhất đạt 61,7% pass@1 trong khi baseline một lần gọi đạt
42,6%.

## Phát hiện chính

- **61,7% và 42,6% đều không thể là k/86:** một task ở n=86 là 1,16 điểm, và các
  ứng viên làm tròn một chữ số thập phân cho cả hai tỉ lệ đều rỗng (53/86 = 61,63%
  làm tròn 61,6; 37/86 = 43,02% làm tròn 43,0). Cũng không khớp k/87, và mẫu số lặp
  86·r chỉ khớp cả hai từ r=10 (531/860 và 366/860). Mẫu số chung nhỏ nhất khớp cả
  hai là 47 (29/47 và 20/47) — trùng với tổng số cấu hình 38+9, nhưng đó chỉ là quan
  sát số học, không phải bằng chứng. Cách đọc hợp lý là tỉ lệ được trung bình hoá
  qua nhiều lượt chạy/seed hoặc có trọng số; abstract không nói, và đây là câu hỏi
  đối chiếu toàn văn đầu tiên vì mọi suy luận bất định đều phụ thuộc mẫu số thật.
- **Khoảng cách 19,1 điểm đóng đúng một phần ba headroom:** tỉ lệ pass gấp
  617/426 ≈ 1,448 lần, odds ratio ≈ 2,17, và 19,1/57,4 ≈ 33,3% khối thất bại của
  baseline bị xoá; ngược lại baseline thất bại gấp 574/383 ≈ 1,499 lần hệ tốt nhất.
  Hai cách nói "gấp 1,45 lần pass" và "thất bại gấp 1,50 lần" cùng một dữ kiện.
- **Mật độ assertion tự nó đặt độ khó (đồ chơi độc lập):** hơn 3.300/86 ≈ 38,37
  assertion/task, và pass yêu cầu mọi checkpoint thành công. Nếu mỗi assertion đậu
  độc lập với xác suất p, pass/task là p^38,37: p=0,99 cho 68,0%, p=0,98 cho 46,1%,
  p=0,95 cho 14,0%. Hai headline hàm ý p ≈ 0,9875 so với 0,9780 — chênh chưa tới
  một điểm ở mức assertion, khuếch đại thành 19,1 điểm ở mức task. Hệ quả cơ học:
  nhân đôi assertion/task (cùng p) bình phương tỉ lệ pass, 61,7% → 38,1% và
  42,6% → 18,1%, nên tỉ lệ pass giữa các benchmark có mật độ kiểm chứng khác nhau
  không so trực tiếp được.
- **Census chạy:** 47 cấu hình × 86 task = 4.042 lượt cấu hình–task nếu mọi cấu hình
  làm mọi task một lần, tức hơn 155.100 lượt kiểm assertion. Trung bình 10,75
  task/lĩnh vực nên một task trong một lĩnh vực trung bình là 9,3 điểm — tỉ lệ theo
  lĩnh vực (nếu công bố) rất thô, một task lật là nhảy gần mười điểm.
- **Bất định ở n=86 không nhỏ (đồ chơi):** SE của mỗi tỉ lệ ≈ 5,2–5,3 điểm; Wilson
  95% cho đếm gần nhất 53/86 là [51,1; 71,2]% và 37/86 là [33,1; 53,6]% — hai khoảng
  chồng nhau. Ghép cặp theo task thì kết luận phụ thuộc chồng lấp không công bố:
  McNemar chính xác cho biên 53 so với 37 chạy từ p ≈ 3,1×10⁻⁵ (chồng lấp tối đa)
  tới p ≈ 0,097 (chồng lấp tối thiểu), tức biên số một mình không quyết định được
  ý nghĩa thống kê. Phát hiện chênh 19,1 điểm với hai mẫu độc lập ở power 80% cần
  ~104 task/nhóm, hơn 86 task hiện có; ghép cặp là thứ cứu power, và nó cần bảng
  bất đồng được công bố.
- **"Hệ tốt nhất" là cực đại đã chọn (đồ chơi winner's curse):** nếu mọi cấu hình
  có tỉ lệ thật bằng nhau, cực đại kỳ vọng của 9 cấu hình nâng ~8,1 điểm và của 47
  cấu hình nâng ~12,0 điểm trên tỉ lệ thật tại n=86 (E[max z] ≈ 1,49 và 2,22, SE
  ≈ 5,4 điểm tại p=0,5). So cực đại đã chọn với một baseline đơn lẻ không cùng chế
  độ chọn lọc; abstract không nêu hai con số được chọn từ tập nào, nên phần nào của
  19,1 điểm là chọn lọc và phần nào là năng lực còn để ngỏ.

## Chạy

```bash
python3 -m unittest discover -s tests   # 24 test
python3 benchmarks/run_benchmarks.py     # 7 bảng kiểm chứng
```

Thư viện chuẩn thuần, không phụ thuộc ngoài. Mọi phép tính headline dùng `Fraction`
chính xác; mô hình đồ chơi (assertion độc lập, xấp xỉ chuẩn, winner's curse) được
ghi nhãn rõ và chỉ dùng số thực.

## English summary

Exact-arithmetic audit of the QuantitativeFinance-Bench headlines
(arXiv:2612.44333; abstract only). Findings: neither 61.7% nor 42.6% can be k/86
(or k/87; repeat denominators 86r first fit both at r=10), and the smallest common
denominator is 47 — the rates must be averaged or weighted over runs the abstract
does not describe. The 19.1-point gap is a 1.448× pass ratio, OR ≈ 2.17, closing
33.3% of baseline failure mass. At >38.37 assertions/task with all-checkpoints-pass,
the headlines imply per-assertion pass ≈ 0.9875 vs 0.9780 under an independence toy,
and doubling assertion density squares pass rates. At n=86, Wilson intervals for the
nearest counts overlap, exact McNemar p over all overlaps spans [3.1e-5, 0.097], and
best-of-47 selection alone is worth ~12 points in the toy — so the denominator,
discordant table, and selection sets are the first full-text checks.
