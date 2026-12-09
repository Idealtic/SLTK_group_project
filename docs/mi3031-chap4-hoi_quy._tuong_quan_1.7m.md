---
source_file: "mi3031-chap4-hoi_quy._tuong_quan_1.7m.pdf"
total_slides: 205
topic: "mi3031-chap4-hoi_quy._tuong_quan_1.7m"
---

<!-- SLIDE_START: ID=1 | PAGE_RAW=1 -->
# [TITLE] Slide 1

## [CONTENT]
Chương 4
HỒI QUY VÀ TƯƠNG QUAN

NGUYỄN THỊTHU THỦY(1)

KHOA TOÁN - TIN

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=2 | PAGE_RAW=2 -->
# [TITLE] NỘI DUNG

## [CONTENT]
1
Hồi quy tuyến tính đơn

2
Tương quan

3
Hồi quy tuyến tính bộ i

4
Tương quan và hồi quy phi tuyến

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=3 | PAGE_RAW=3 -->
# [TITLE] MỤC TIÊU

## [CONTENT]
(1) Đối với hồi quy tuyến tính đơn:

1
Sử dụng hồi quy tuyến tính để xây dựng các mô hình thực nghiệm cho dữliệu kỹthuật và
khoa họ c.

2
Hiểu cách sử dụng phương pháp bình phương nhỏnhất để ước lượng các tham số trong mô
hình hồi quy tuyến tính.

3
Phân tích phần dư để xác định xem mô hình hồi quy có phù hợp với dữliệu hay không hoặc
để xem liệu có bất kỳ giả thiết cơ bản nào bị vi phạm hay không.

4
Kiểm định các giả thuyết thống kê và xây dựng khoảng tin cậy cho các tham số của mô hình
hồi quy.

5
Sử dụng mô hình hồi quy để đưa ra dựđoán về một quan sát trong tương lai và xây dựng
một khoảng dựđoán thích hợp cho quan sát trong tương lai.

6
Áp dụng mô hình tương quan.

7
Sử dụng các phép biến đổi đơn giả n để đạt được mô hình hồi quy tuyến tính.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=4 | PAGE_RAW=4 -->
# [TITLE] MỤC TIÊU

## [CONTENT]
(2) Đối với hồi quy tuyến tính bộ i:

1
Sử dụng nhiều kỹthuật hồi quy để xây dựng các mô hình thực nghiệm cho dữliệu kỹthuật
và khoa họ c.

2
Hiểu phương pháp bình phương nhỏnhất, mởrộng phù hợp với nhiều mô hình hồi quy.

3
Đánh giá tính đầy đủcủa mô hình hồi quy.

4
Kiểm tra giả thuyết và xây dựng khoảng tin cậy cho các hệ số hồi quy.

5
Sử dụng mô hình hồi quy để ước lượng phản hồi trung bình, đưa ra dựđoán và xây dựng
khoảng tin cậy và khoảng dựđoán.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=5 | PAGE_RAW=5 -->
# [TITLE] 4.1 HỒI QUY TUYẾN TÍNH ĐƠN

## [CONTENT]
- Mô hình hồi quy tuyến tính đơn biến

- Phương pháp bình phương nhỏnhất

- Kiểm định giả thuyết trong hồi quy tuyến

tính

- Khoảng tin cậy trong hồi quy tuyến tính

- Tính đủcủa mô hình hồi quy

- Hối quy trên các phép biến đổi

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=6 | PAGE_RAW=6 -->
# [TITLE] NỘI DUNG

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn

## [CONTENT]
1
4.1 Hồi quy tuyến tính đơn
4.1.1 Mô hình hồi quy tuyến tính đơn biến
4.1.2 Phương pháp bình phương nhỏnhất
4.1.3 Tính chất của ước lượng bình phương nhỏnhất
4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính
4.1.5 Khoảng tin cậy trong hồi quy tuyến tính
4.1.6 Tính đủcủa mô hình hồi quy
4.1.7 Hồi quy trên các phép biến đổi
2
4.2 Tương quan
4.2.1 Hệsốtương quan
4.2.2 Kiểm định giả thuyết về hệ số tương quan
4.2.3 Khoảng tin cậy cho hệ số tương quan
4.2.4 Tương quan và nhân quả
3
4.3 Hồi quy tuyến tính bộ i
4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i
4.3.2 Phương pháp ước lượng bình phương nhỏnhất
4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i
4.3.4 Tính chất của ước lượng bình phương cực tiểu

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=7 | PAGE_RAW=7 -->
# [TITLE] GIỚI THIỆU VỀ HỒI QUY TUYẾN TÍNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Nhiều vấn đềtrong kỹthuật và khoa họ c liên quan đến việc nghiên cứu hoặc phân tích mối quan

hệgiữa hai hoặc nhiều biến ngẫu nhiên. Ví dụ:

(1) Áp suất của khí trong bình chứa có liên quan đến nhiệt độ;

(2) Vận tốc của nước chảy trong kênh đào có liên quan đến chiều rộng của kênh;

(3) Sựdịch chuyển của hạt (vật lý) tại một thời điểm nhất định có liên quan đến vận tốc của nó.

- Trong ví dụthứba, nếu gọi d0 là độ dời (khoảng cách ngắn nhất từ vịtrí ban đầu đến vịtrí hiện

tại của vật chuyển độ ng) của hạt so với điểm gốc tại thời điểm t = 0 và v là vận tốc, thì độ dời
tại thời điểm t là dt = d0 + vt.

- Đây là một ví dụvềmối quan hệtuyến tính xác định, bởi vì (ngoài các sai số đo lường), mô hình

dựđoán sựdịch chuyển một cách hoàn hảo.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=8 | PAGE_RAW=8 -->
# [TITLE] GIỚI THIỆU VỀ HỒI QUY TUYẾN TÍNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Có nhiều tình huống mà mối quan hệgiữa các biến là không xác định. Ví dụ:

(1) Mức tiêu thụnăng lượng điện của một ngôi nhà (y) có liên quan đến kích thước của ngôi nhà (x,

tính bằng mét vuông), nhưng nó không chắc là một mối quan hệxác định.

(2) Mức sử dụng nhiên liệu của ô tô (y) có liên quan đến trọng lượng xe (x), nhưng mối quan hệnày

không phải là một mối quan hệtất định.

- Trong cả hai ví dụnày, giá trịcủa biến quan tâm y (tiêu thụnăng lượng, sử dụng nhiên liệu)

không thể được dựđoán một cách hoàn hảo từ thông tin về x tương ứng.

- Các loại ô tô khác nhau có thể sử dụng nhiên liệu khác nhau ngay cả khi chúng có trọng lượng

như nhau.

- Các ngôi nhà khác nhau có thể sử dụng lượng điện khác nhau ngay cả khi chúng có cùng diện tích.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=9 | PAGE_RAW=9 -->
# [TITLE] GIỚI THIỆU VỀ HỒI QUY TUYẾN TÍNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Tập hợp các công cụ thống kê được sử dụng để mô hình hóa và khám phá mối quan hệgiữa các

biến có liên quan theo cách không xác định được gọi là phân tích hồi quy.

- Các vấn đềthuộc loại này xảy ra rất thường xuyên trong nhiều ngành kỹthuật và khoa họ c, nên

phân tích hồi quy là một trong những công cụ thống kê được sử dụng rộng rãi nhất.

- Ví dụ, trong một quy trình hóa họ c, giả sử sản lượng của sản phẩm liên quan đến nhiệt độ hoạt

độ ng của quy trình. Phân tích hồi quy có thể được sử dụng để xây dựng mô hình dựđoán sản
lượng ở mức nhiệt độ nhất định. Mô hình này cũng có thể được sử dụng để tối ưu hóa quy trình,
chẳng hạn như tìm mức nhiệt độ tối đa hóa sản lượng hoặc cho mục đích kiểm soát quy trình.

Mục này sẽ phân tích tình huống:

- Chỉcó một biến độ c lập hoặc biến dựbáo x;

- Mối quan hệx với biến phụthuộc y là tuyến tính.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=10 | PAGE_RAW=10 -->
# [TITLE] GIỚI THIỆU VỀ HỒI QUY TUYẾN TÍNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
Ví dụ1

Giả sử ta có dữliệu mô tảmối quan hệgiữa điểm kiểm tra quá trình (x) và điểm thi hết môn (y)
môn Suy luận thống kê (thang điểm 100) của 10 sinh viên như sau:

Số thứ tựsinh viên
Điểm kiểm tra quá trình
Điểm thi hết môn

1
39
65
2
43
78
3
21
52
4
64
82
5
57
92
6
47
89
7
28
73
8
75
98
9
34
56
10
52
75

Bảng 1: Điểm kiểm tra quá trình và điểm thi hết môn Suy luận thống kê

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=11 | PAGE_RAW=11 -->
# [TITLE] GIỚI THIỆU VỀ HỒI QUY TUYẾN TÍNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Hình 1 biểu thịbiểu đồphân tán của dữliệu

trong Bảng 1.

- Đây là một đồthịmà mỗi cặp (x_i, y_i) được

biểu diễn dưới dạng một điểm được vẽtrong
hệtọa độ hai chiều Oxy.

- Kiểm tra biểu đồphân tán này ta thấy, mặc

dù không có đường cong nào đi qua chính
xác tất cả các điểm, nhưng có một dấu hiệu
mạnh mẽcho thấy các điểm nằm rải rác ngẫu
nhiên xung quanh một đường thẳng nào đó.

x

y

20
40
60
80
30
50
70

60

80

100

50

70

90

Hình 1: Biểu đồphân tán giữa điểm kiểm
tra quá trình và điểm thi hết môn từ Bảng 1

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=12 | PAGE_RAW=12 -->
# [TITLE] GIỚI THIỆU VỀ HỒI QUY TUYẾN TÍNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
Ví dụ2

Số lượng thành viên trong mỗi hộgia đình x và số tiền chi cho cửa hàng tạp hóa mỗi tuần y (đơn
vị: USD) được khảo sát cho sáu hộgia đình trong một khu đô thị:

x_i
2
2
3
4
1
5

y_i
95, 75
110, 19
118, 33
150, 92
85, 86
180, 62

Sáu điểm dữliệu {(x_i, y_i), i = 1, \dots , 6} được vẽtrong Hình 2 cho thấy sáu cặp được đánh dấu là
sáu dấu chấm.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=13 | PAGE_RAW=13 -->
# [TITLE] GIỚI THIỆU VỀ HỒI QUY TUYẾN TÍNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Ta thấy một mẫu, ngay cả khi chỉcó sáu cặp

dữliệu, chi phí cho hàng tạp hóa hàng tuần
tăng lên theo số lượng thành viên trong gia
đình trong một mối quan hệđường thẳng rõ
ràng.

- Giả sử hộgia đình thứ bảy có hai thành viên

đã chi 165 USD cho hàng tạp hóa trong
tuần.

- Quan sát này được thể hiện dưới dạng dấu X

trong Hình 2. Nó không phù hợp với mô hình
tuyến tính của sáu quan sát khác và được
phân loại là ngoại lệ. Có thể hai người này đã
tổchức tiệc trong tuần khảo sát!

x

y

1
2
3
4
5

90

X

120

150

180

Hình 2: Biểu đồphân tán của dữliệu trong
Ví dụ2

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=14 | PAGE_RAW=14 -->
# [TITLE] GIỚI THIỆU VỀ HỒI QUY TUYẾN TÍNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Phân tích các biểu đồphân tán trong các

Hình 1 và 2, ta thấy, mặc dù không có đường
thẳng nào đi qua chính xác tất cả các điểm,
nhưng có dấu hiệu cho thấy một xu hướng có
thể được mô tảnhư một mô hình tuyến tính.

- Do đó, có vẻhợp lý khi cho rằng giá trị

trung bình của biến ngẫu nhiên Y có liên
quan đến x theo mối quan hệđường thẳng

### [FORMULA]
E(Y |x) = \muY |x = \beta_0 + \beta_1x,

ở đây, \beta_0 là hệ số chặn và \beta_1 là hệ số góc
(hay độ dốc) của đường thẳng (xem Hình 3).

x

y

\muY |x = \beta_0 + \beta_1x

)

\beta_0

Hình 3: Mô hình tuyến tính; \beta_0: hệ số chặn;
\beta_1: hệ số góc

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=15 | PAGE_RAW=15 -->
# [TITLE] GIỚI THIỆU VỀ HỒI QUY TUYẾN TÍNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Ta thấy, giá trịtrung bình của Y là một hàm tuyến tính của x, nhưng giá trịquan sát thực tếy

lại không nằm chính xác trên một đường thẳng. Cách thích hợp để khái quát điều này thành một
mô hình xác suất tuyến tính là giả thiết rằng kỳ vọng của Y là một hàm tuyến tính theo x, nhưng
đối với một giá trịcốđịnh của x, thì giá trịthực tếcủa Y được xác định bởi hàm giá trịtrung
bình (mô hình tuyến tính) cộng với một số hạng sai số ngẫu nhiên, chẳng hạn

Y = \beta_0 + \beta_1x + \varepsilon,
(1)

trong đó \varepsilon là sai số ngẫu nhiên. Chúng ta sẽ gọi mô hình này là mô hình hồi quy tuyến tính đơn vì
nó chỉcó một biến độ c lập (hay biến hồi quy). Đôi khi một mô hình như vậy sẽ phát sinh từ một
mối quan hệlý thuyết. Trong một số trường hợp, chúng ta không có thông tin lý thuyết về mối
quan hệgiữa x và Y và việc lựa chọn mô hình sẽ dựa trên việc kiểm tra biểu đồphân tán như
trong các Hình 1 và 2.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=16 | PAGE_RAW=16 -->
# [TITLE] GIỚI THIỆU VỀ HỒI QUY TUYẾN TÍNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Để hiểu rõ hơn về mô hình này, chúng ta giả sử có thể cốđịnh giá trịcủa x và quan sát giá trị

của biến ngẫu nhiên Y . Nếu x được cốđịnh, thì thành phần sai số ngẫu nhiên \varepsilon ở vếphải của mô
hình (1) xác định các tính chất của Y .

- Giả sử\varepsilon có phân phối chuẩn với trung bình là 0 và phương sai là \sigma^2. Khi đó,

### [FORMULA]
E(Y |x) = E(\beta_0 + \beta_1x + \varepsilon) = \beta_0 + \beta_1x + E(\varepsilon) = \beta_0 + \beta_1x.

Lưu ý rằng đây là mối quan hệgiống như mối quan hệmà ta đã viết ra ban đầu theo kinh nghiệm
từ việc kiểm tra sơ đồphân tán, chẳng hạn trong Hình 1.

- Phương sai của Y với điều kiện x là

### [FORMULA]
V (Y |x) = V (\beta_0 + \beta_1x + \varepsilon) = V (\beta_0 + \beta_1x) + V (\varepsilon) = 0 + \sigma^2 = \sigma^2.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=17 | PAGE_RAW=17 -->
# [TITLE] GIỚI THIỆU VỀ HỒI QUY TUYẾN TÍNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Do đó, mô hình hồi quy thực sựlà một đường giá trịtrung bình; nghĩa là, chiều cao của đường

hồi quy tại bất kỳ giá trịx nào chỉlà kỳ vọng có điều kiện của Y với điều kiện x đó. Độ dốc có
thể được hiểu là sựthay đổi giá trịtrung bình của Y đối với một đơn vịthay đổi trong x. Hơn
nữa, sựthay đổi của Y tại một giá trịx cụ thể được xác định bởi phương sai sai số ngẫu nhiên
\sigma^2. Điều này ngụý rằng có một phân phối các giá trị Y tại mỗi x và phương sai của phân phối
này là như nhau tại mỗi x.

- Trong hầu hết các bài toán thực tế, các giá trịcủa hệ số chặn \beta_0, hệ số góc \beta_1 và phương sai sai

số ngẫu nhiên \sigma^2 sẽ không được biết và chúng phải được ước lượng từ dữliệu mẫu. Khi đó, mô
hình hoặc phương trình hồi quy phù hợp thường được sử dụng để dựđoán các quan sát trong
tương lai của Y hoặc để ước lượng phản hồi trung bình ở một giá trịcụ thể của x.

- Chẳng hạn, ta quan tâm đến việc ước lượng điểm thi cuối kỳ của một sinh viên khi điểm kiểm tra

giữa kỳ của sinh viên đó là x = 35. Mục này thảo luận về các thủtục và ứng dụng như vậy cho
mô hình hồi quy tuyến tính đơn biến.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=18 | PAGE_RAW=18 -->
# [TITLE] MÔ HÌNH HỒI QUY TUYẾN TÍNH ĐƠN BIẾN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
Ta phân tích chủđềhồi quy tuyến tính đơn, chỉxét trường hợp một biến hồi quy đơn trong đó mối
quan hệgiữa y và x là tuyến tính.

- Biểu diễn một mẫu ngẫu nhiên có kích thước n theo tập {(x_i, y_i), i = 1, \dots , n}.

- Nếu các mẫu bổsung được lấy chính xác cùng giá trịx, thì các giá trịy vẫn có thể thay đổi.

- Do đó, giá trịyi trong cặp có thứ tự(x_i, y_i) là giá trịcủa một biến ngẫu nhiên Y_i.

- Phân tích mối quan hệgiữa Y và x đòi hỏi phải có tuyên bốvềmô hình thống kê.

- Mô hình phải bao gồm tập dữliệu, {(x_i, y_i), i = 1, \dots , n}, của n cặp giá trị(x, y).

- Chú ý rằng giá trịyi phụthuộc vào x_i thông qua một cấu trúc tuyến tính cũng có thành phần

ngẫu nhiên liên quan.

- Cơ sởcho việc sử dụng mô hình thống kê liên quan đến cách biến ngẫu nhiên Y di chuyển với x

và thành phần ngẫu nhiên.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=19 | PAGE_RAW=19 -->
# [TITLE] MÔ HÌNH HỒI QUY TUYẾN TÍNH ĐƠN BIẾN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Mô hình thống kê cho hồi quy tuyến tính đơn được đưa ra như sau

Y = \beta_0 + \beta_1x + \varepsilon,
(2)

ở đây, Y là biến phụthuộc, x là biến độ c lập x, \beta_0 là hệ số chặn, \beta_1 hệ số góc và \varepsilon là một sai số
ngẫu nhiên thỏa mãn Giả thiết 1.

Giả thiết 1

Giả sử rằng sai số ngẫu nhiên \varepsilon thỏa mãn các điều kiện sau:

(1) Độ c lập theo nghĩa xác suất.

### [FORMULA]
(2) E(\varepsilon) = 0 và V (\varepsilon) = \sigma^2.

(3) Có phân phối chuẩn.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=20 | PAGE_RAW=20 -->
# [TITLE] MÔ HÌNH HỒI QUY TUYẾN TÍNH ĐƠN BIẾN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
Sai số ngẫu nhiên \varepsilon có phân phối chuẩn thỏa mãn Giả thiết 1(1)(2) được ký hiệu là Nid(0, \sigma^2). Mô
hình (2) được gọi là mô hình hồi quy tuyến tính đơn. Trong mô hình (2):

1
Biến phụthuộc Y là biến mà ta đang quan tâm đến giá trịcủa nó, còn được gọi là biến được
giải thích hay biến phản ứng.

2
Biến độ c lập x là biến được cho là có tác độ ng đến biến phụthuộc, còn được gọi là biến giải
thích hay biến điều khi ển; biến này có giá trịquan sát được.

3
Sai số ngẫu nhiên \varepsilon là yếu tốđại diện cho các yếu tốcó tác độ ng tới Y ngoài x; sai số ngẫu
nhiên không quan sát được, do đó, để sử dụng mô hình xác suất này và đưa ra các suy luận, ta
cần phải có thêm các điều kiện cho \varepsilon, chẳng hạn Giả thiết 1.

4
Hệsốhồi quy \beta_0 và \beta_1 thể hiện mối quan hệgiữa biến x và Y khi các yếu tốbao hàm trong \varepsilon
không đổi. \beta_0 còn được gọi là hệ số chặn, \beta_1 là hệ số góc hay độ dốc.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=21 | PAGE_RAW=21 -->
# [TITLE] MÔ HÌNH HỒI QUY TUYẾN TÍNH ĐƠN BIẾN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Đại lượng Y là một biến ngẫu nhiên vì \varepsilon là biến ngẫu nhiên.

- Giá trịx của biến hồi quy không phải là biến ngẫu nhiên và trên thực tế, nó được đo với sai số

không đáng kể.

- Đại lượng \varepsilon, thường được gọi là sai số ngẫu nhiên hoặc nhiễu ngẫu nhiên, có phương sai không

đổi. Phần giả thiết này thường được gọi là giả thiết phương sai đồng nhất. Sựhiện diện của sai số
ngẫu nhiên \varepsilon này ngăn không cho mô hình trởthành một phương trình xác định đơn thuần.

### [FORMULA]
- Giả thiết E(\varepsilon) = 0 ngụý rằng tại một x cụ thể, các giá trịy được phân phối xung quanh đường

hồi quy đúng y = \beta_0 + \beta_1x.

- Chú ý rằng trong thực tế, \beta_0 và \beta_1 là chưa biết và phải được ước lượng từ dữliệu.

- Ta không bao giờquan sát được giá trịthực \varepsilon trong thực tếvà do đó, không bao giờvẽđược

đường hồi quy đúng (nhưng giả thiết rằng nó tồn tại), mà chỉcó thể vẽmột đường ước lượng.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=22 | PAGE_RAW=22 -->
# [TITLE] MÔ HÌNH HỒI QUY TUYẾN TÍNH ĐƠN BIẾN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
Hình 4 mô tảbản chất của dữliệu giả thiết (x, y) nằm rải rác xung quanh một đường hồi quy đúng
trong trường hợp có n = 5 quan sát. Những gì ta thấy trong Hình 4 không phải là đường mà nhà khoa
họ c hoặc kỹsư sử dụng. Hình ảnh chỉmô tảý nghĩa của các giả thiết!

x

y

\varepsilon2
\varepsilon1

\varepsilon3

\varepsilon4

\varepsilon5

Đường hồi quy đúng \muY |x = \beta_0 + \beta_1x

Hình 4: Dữliệu giả định (x, y) nằm rải rác xung quanh đường hồi quy đúng với n = 5.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=23 | PAGE_RAW=23 -->
# [TITLE] HÀM HỒI QUY LÝ THUYẾT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
### [FORMULA]
Với Giả thiết 1(2), E(\varepsilon|x) = 0, ta có thể biểu diễn lại mô hình hồi quy (2) dưới dạng:

### [FORMULA]
E(Y |x) = \beta_0 + \beta_1x
(3)

và gọi là hàm hồi quy lý thuyết (hoặc tổng thể). Khi đó, các hệ số\beta_0 và \beta_1 còn gọi là các tham số của
tổng thể(cũng được gọi là các hệ số hồi quy lý thuyết) có ý nghĩa như sau:

1
Hệsốchặn \beta_0 chính bằng giá trịtrung bình của biến phụthuộc y khi biến độ c lập x nhận giá trị
bằng 0. Như vậy, nó cho biết phương trình hồi quy có đi qua gốc tọa độ hay không và điểm xuất
phát của y khi x = 0 là bao nhiêu.

2
Hệsốgóc \beta_1 (hay độ dốc) thể hiện quan hệgiữa biến độ c lập và giá trịtrung bình của biến phụ
thuộc: cho biết khi biến độ c lập x tăng một đơn vịthì giá trịtrung bình của biến y sẽ tăng hay
giảm bao nhiêu đơn vị.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=24 | PAGE_RAW=24 -->
# [TITLE] HÀM HỒI QUY LÝ THUYẾT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Nếu biết được các hệ số hồi quy tổng thể\beta_0 và \beta_1 thì ta hoàn toàn có thể đánh giá được tác

độ ng của biến độ c lập lên giá trịtrung bình của biến phụthuộc; kiểm nghiệm về mối quan hệphụ
thuộc giữa các biến; dựbáo về giá trịcủa biến phụthuộc khi biết giá trịcủa biến độ c lập. Vì
không có được số liệu của toàn bộ tổng thể nên ta sẽ ước lượng giá trịcủa các hệ số này thông
qua mẫu dữliệu.

- Một câu hỏi đặt ra là mô hình hồi quy tuyến tính (2) có phù hợp hay không? Để trảlời câu hỏi

này, ta thu thập một mẫu dữliệu kích thước n về x và Y , nhận được bộ dữliệu cặp
{(x_i, y_i), i = 1, 2, \dots , n}. Biểu diễn mỗi cặp dữliệu {(x_i, y_i), i = 1, 2, \dots , n} bằng một điểm
(x_i, y_i) với hoành độ x_i và tung độ y_i. Khi đó ta có một biểu đồphân tán trên mặt phẳng Oxy.
Nếu các điểm trong biểu đồphân tán này tập xung quanh một đường thẳng thì có thể cho rằng
mô hình tuyến tính (2) là phù hợp tức là Y có hồi quy tuyến tính theo x.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=25 | PAGE_RAW=25 -->
# [TITLE] ĐƯỜNG HỒI QUY ĐƯỢC HIỆU CHỈNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Một khía cạnh quan trọng của phân tích hồi quy là ước lượng các tham số\beta_0 và \beta_1 (còn gọi là

ước lượng các hệ số hồi quy).

- Ký hiệu các ước lượng cho \beta_0 và \beta_1 tương ứng là \hat{\beta}_0 và \hat{\beta}_1. Khi đó, đường hồi quy được ước

lượng hoặc được hiệu chỉnh là

$$\hat{y} = \hat{eta}_0 + \hat{eta}_1 x$$,

trong đó, \hat{y} là giá trịdựđoán hoặc giá trịđược hiệu chỉnh.

- Rõ ràng, đường hiệu chỉnh là ước lượng của đường hồi quy đúng. Chúng ta mong muốn rằng

đường hiệu chỉnh sẽ gần với đường hồi quy đúng khi có một số lượng lớn dữliệu.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=26 | PAGE_RAW=26 -->
# [TITLE] ĐƯỜNG HỒI QUY ĐƯỢC HIỆU CHỈNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
Minh họ a đường hồi quy được hiệu chỉnh và đường hồi quy đúng giả định bằng sơ đồphân tán giữa
điểm kiểm tra quá trình và điểm thi hết môn Suy luận thống kê từ Bảng 1 trong Hình 5.

x

y

20
40
60
80
30
50
70

60

80

100

50

70

90
$$\hat{y} = \hat{eta}_0 + \hat{eta}_1 x$$

\muY |x = \beta_0 + \beta_1x

Hình 5: Biểu đồphân tán giữa điểm kiểm tra quá trình và điểm thi hết môn Suy luận thống kê và
đường hồi quy của dữliệu trong Bảng 1

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=27 | PAGE_RAW=27 -->
# [TITLE] VỀ GIẢTHIẾT CỦA MÔ HÌNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
- Mởrộng Hình 4 bằng cách minh họ a không chỉvịtrí của \varepsiloni trên đồthịmà còn cả ý nghĩa của giả

thiết chuẩn của \varepsiloni.

- Giả sử ta có hồi quy tuyến tính đơn với n = 6 giá trịx cách đều nhau và một giá trịy duy nhất

tại mỗi x.

- Minh họ a trong Hình 6 cung cấp cho ta một biểu diễn rõ ràng về mô hình và các giả thiết liên

quan.

- Đường thẳng trong đồthịlà đường hồi quy đúng. Các điểm được vẽlà các điểm thực tế(x, y)

### [FORMULA]
nằm rải rác trên và xung quanh đường thẳng. Mỗi điểm đều có phân phối chuẩn riêng với tâm
phân phối (tức là giá trịtrung bình của y) nằm trên đường thẳng. Điểm này chắc chắn là kỳ vọng
vì E(Y ) = \beta_0 + \beta_1x.

- Kết quả là, đường hồi quy đúng đi qua các giá trịtrung bình của phản hồi và các quan sát thực tế

nằm trên phân phối xung quanh các giá trịtrung bình.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=28 | PAGE_RAW=28 -->
# [TITLE] VỀ GIẢTHIẾT CỦA MÔ HÌNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.1 Mô hình hồi quy tuyến tính đơn biến

## [CONTENT]
Cũng lưu ý rằng tất cả các phân phối đều có cùng phương sai \sigma^2. Tất nhiên, độ lệch giữa một y
riêng lẻvà điểm trên đường thẳng sẽ là giá trịriêng lẻcủa nó. Điều này rõ ràng vì

### [FORMULA]
y_i −E(Y_i) = y_i −(η0 + \beta_1xi) = \varepsiloni.

Do đó, tại mỗi x, thì Y và \varepsilon tương ứng đều có phương sai là \sigma^2.

x

y

x_1
x_2
x_3
x_4
x_5
x_6

Đường hồi quy đúng

\muY |x = \beta_0 + \beta_1x

\beta_0 + \beta_1x1

\beta_0 + \beta_1x2

\beta_0 + \beta_1x3

\beta_0 + \beta_1x4

\beta_0 + \beta_1x5

\beta_0 + \beta_1x6

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=29 | PAGE_RAW=29 -->
# [TITLE] ƯỚC LƯỢNG HỆSỐHỒI QUY LÝ THUYẾT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
- Trong mục này, ta thảo luận về phương pháp hiệu chỉnh đường hồi quy ước lượng cho dữliệu.

Điều này tương đương với việc tìm ước lượng \hat{\beta}_0 cho \beta_0 và \hat{\beta}_1 cho \beta_1. Từ đó, cho phép tính toán
các giá trịdựđoán từ đường hiệu chỉnh $$\hat{y} = \hat{eta}_0 + \hat{eta}_1 x$$; các phân tích và thông tin dựđoán khác sẽ
xác định được mức độ của mối quan hệvà tính đầy đủcủa mô hình hiệu chỉnh.

- Giả sử Y có hồi quy tuyến tính theo x. Bài toán đặt ra là hãy ước lượng hệ số hồi quy lý thuyết

\beta_0 và \beta_1 dựa trên mẫu dữliệu thu được.

- Với các mô hình hồi quy tuyến tính, phương pháp ước lượng thông dụng nhất là phương pháp

bình phương cực tiểu. Đây là một phương pháp tối ưu hóa để lựa chọn một đường phù hợp nhất
cho một bộ dữliệu ứng với cực trịcủa tổng các bình phương sai số thống kê giữa đường phù hợp
nhất và dữliệu.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=30 | PAGE_RAW=30 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
- Giả sử chúng ta có n cặp quan sát {(x_i, y_i) | i = 1, \dots , n}.

- Hình 7 cho thấy một biểu đồphân tán điển hình của dữliệu quan sát được và một ví dụcho

đường hồi quy ước lượng.

- Các ước lượng của \beta_0 và \beta_1 sẽ tạo ra một đường (theo một nghĩa nào đó) “phù hợp nhất” với dữ

liệu. Karl Gauss (1777–1855), nhà khoa họ c người Đức, đã đềxuất ước lượng các tham số\beta_0 và
\beta_1 trong mô hình (2) để cực tiểu tổng bình phương của các độ lệch theo chiều dọc trong Hình 7.

- Chúng ta gọi tiêu chuẩn này để ước lượng hệ số hồi quy là phương pháp bình phương nhỏnhất.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=31 | PAGE_RAW=31 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
x

y

Đường hồi quy ước lượng

Giá trịquan sát

Hình 7: Độ lệch của dữliệu so với mô hình hồi quy ước lượng

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=32 | PAGE_RAW=32 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
- Xét mô hình hồi quy tổng thể(2) và cần ước lượng các hệ số\beta_0 và \beta_1.

- Tại mỗi quan sát {(x_i, y_i), i = 1, \dots , n}, mô hình tuyến tính (2) có dạng

y_i = \beta_0 + \beta_1xi + \varepsiloni, i = 1, 2, \dots , n
(4)

và tổng bình phương của độ lệch của các quan sát so với đường hồi quy đúng là

L =

n
X

i=1

\varepsilon2

i =

n
X

i=1

(y_i −\beta_0 −\beta_1xi)2.
(5)

- Để ước lượng các hệ số\beta_0 và \beta_1 trong mô hình này ta sử dụng định nghĩa sau.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=33 | PAGE_RAW=33 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
### [DEFINITION] Định nghĩa 1 (Ước lượng bình phương nhỏnhất)

Các số \hat{\beta}_0 và \hat{\beta}_1 được gọi là ước lượng bình phương nhỏnhất của \beta_0 và \beta_1 nếu

n
X

i=1

(y_i −\hat{\beta}_0 −\hat{\beta}_1xi)2 = min

n
X

i=1

(y_i −\beta_0 −\beta_1xi)2.
(6)

- Như vậy, phương pháp bình phương cực tiểu chủtrương xác định \hat{\beta}_0 và \hat{\beta}_1 thông qua việc giải bài

toán cực trị(6). Khi đó, \hat{\beta}_0 và \hat{\beta}_1 phải thỏa mãn

∂L
∂\beta_0

\hat{\beta}_0,\hat{\beta}_1

= −2

n
X

i=1

(y_i −\hat{\beta}_0 −\hat{\beta}_1xi)(−1) = 0.

∂L
∂\beta_1

\hat{\beta}_0,\hat{\beta}_1 = −2

n
X

i=1

(y_i −\hat{\beta}_0 −\hat{\beta}_1xi)x_i = 0.
(7)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=34 | PAGE_RAW=34 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
- Sắp xếp lại các số hạng trong hệ(7) ta nhận được các phương trình sau

n\hat{\beta}_0 + \hat{\beta}_1

n
X

i=1

x_i =

n
X

i=1

y_i và \hat{\beta}_0

n
X

i=1

x_i + \hat{\beta}_1

n
X

i=1

x_2

i =

n
X

i=1

xiyi.
(8)

- Các phương trình trong (8) được gọi là các phương trình chuẩn bình phương nhỏnhất.

- Nghiệm của các phương trình chuẩn là các ước lượng bình phương nhỏnhất \hat{\beta}_0 và \hat{\beta}_1.

- Việc kiểm tra điều kiện đủlà không cần thiết vì hàm L trong (5) là hàm dạng bình phương.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=35 | PAGE_RAW=35 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
### [THEOREM] Định lý 1

Với mẫu dữliệu {(x_i, y_i) | i = 1, \dots , n}, ước lượng bình phương nhỏnhất \hat{\beta}_0 và \hat{\beta}_1 của các hệ số
hồi quy lý thuyết \beta_0 và \beta_1 được xác định bởi

\hat{\beta}_0 =

Pn

i=1 y_i −b1

Pn

i=1
n
= y −\hat{\beta}_1x,

\hat{\beta}_1 =

Pn

i=1 xiyi −1

n

 Pn

i=1 x_i

 Pn

i=1 y_i

Pn

i=1 x_2

i −1

n

 Pn

i=1 x_i

2
=

Pn

i=1((x_i - \bar{x}))((y_i - \bar{y}))
Pn

i=1((x_i - \bar{x}))2
,
(9)

trong đó x = (1/n) Pn

i=1 x_i và y = (1/n) Pn

i=1 y_i.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=36 | PAGE_RAW=36 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
- \hat{\beta}_0 và \hat{\beta}_1 được xác định trong Định lý 1 được gọi là các hệ số hồi quy thực nghiệm, gọi tắt là hệ

số hồi quy.

- Để thuận tiện trong trình bày, chúng ta đưa ra một số ký hiệu đặc biệt cho tửsốvà mẫu số của

các biểu thứ c trong (9). Cho dữliệu {(x_i, y_i) | i = 1, \dots , n} và đặt

Sxx =

n
X

i=1

((x_i - \bar{x}))2 =

n
X

i=1

x_2

i −1

n

n
X

i=1

x_i

2

.
(10)

Sxy =

n
X

i=1

((x_i - \bar{x}))((y_i - \bar{y})) =

n
X

i=1

xiyi −1

n

n
X

i=1

x_i

n
X

i=1

y_i

.
(11)

Khi đó, \hat{\beta}_1 = Sxy/Sxx.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=37 | PAGE_RAW=37 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
- Từ Định lý 1, suy ra đường hồi quy ước

lượng hoặc đường hồi quy phù hợp là

$$\hat{y} = \hat{eta}_0 + \hat{eta}_1 x$$.
(12)

- Đường thẳng có phương trình (12) được gọi

là đường thẳng hồi quy thực nghiệm, gọi tắt
là đường thẳng hồi quy, hay đường phù hợp.

- Đường phù hợp cho dữliệu trong Ví dụ1

được thể hiện trong Hình 8.

- Các đường thẳng đứng được vẽtừđường dự

đoán đến từ ng điểm (x_i, y_i) thể hiện độ lệch
của các điểm quan sát so với đường thẳng.

x

y

20
40
60
80
30
50
70

60

80

100

50

70

90

Hình 8: Biểu đồphân tán của điểm kiểm tra
giữa kỳ và điểm thi hết môn Suy luận thống
kê và mô hình hồi quy
\hat{y} = 40, 78424 + 0, 76556x

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=38 | PAGE_RAW=38 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
- Từ Định lý 1 ta thấy trong tất cả các đường thẳng (∆) trên mặt phẳng thì đường thẳng hồi quy

(12) có khoảng cách tới điểm phân tán là bé nhất, ở đây khoảng cách từ một đường thẳng (∆)
tới tập hợp điểm {(x_i, y_i), i = 1, 2, \dots , n} là tổng bình phương các khoảng cách từ(x_i, y_i) tới
(∆), i = 1, 2, \dots , n.

- Đường thẳng hồi quy (12) sẽ đi qua trọng tâm của tập điểm, tức là điểm (x, y) sẽ nằm trên

đường thẳng đó, ở đây x, y được xác định trong Định lý 1.

- Chú ý rằng mỗi cặp quan sát đều thỏa mãn mối quan hệ

y_i = \hat{\beta}_0 + \hat{\beta}_1xi + e_i, i = 1, \dots , n,

ở đây e_i = y_i −\hat{y}_i được gọi là phần dư có tổng bình phương được ký hiệu và định nghĩa là

SSE =

n
X

i=1

e_2

i =

n
X

i=1

(y_i −\hat{y}_i)2.
(13)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=39 | PAGE_RAW=39 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
- Về mặt hình họ c, tổng (13) chính là tổng

bình phương khoảng cách (theo phương song
song với trục tung) từ các điểm quan sát
(x_i, y_i) đến đường thẳng hồi quy
$$\hat{y} = \hat{eta}_0 + \hat{eta}_1 x$$ (xem Hình 8).

- Rõ ràng, nếu một tập hợp n phần dư lớn, thì

sựphù hợp của mô hình là không tốt. Phần
dư nhỏlà dấu hiệu của sựphù hợp tốt.

- Hình 9 mô tảđường thẳng phù hợp với tập

dữliệu này, cụ thể là $$\hat{y} = \hat{eta}_0 + \hat{eta}_1 x$$ và đường
thẳng phản ánh mô hình \muY |x = \beta_0 + \beta_1x,
tất nhiên, \beta_0 và \beta_1 là các tham số chưa biết
và đường thẳng \muY |x = \beta_0 + \beta_1x là chưa
biết.

- Đường thẳng phù hợp là ước lượng của

đường thẳng do mô hình thống kê tạo ra.

x

y

\muY |x = \beta_0 + \beta_1x

(x_i, y_i)
$$\hat{y} = \hat{eta}_0 + \hat{eta}_1 x$$
(

\varepsiloni

e_i

Hình 9: So sánh \varepsiloni với phần dư e_i

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=40 | PAGE_RAW=40 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
Ví dụ3

Với dữliệu trong Ví dụ1, tìm đường phù hợp giữa điểm kiểm tra quá trình và điểm thi hết môn
Suy luận thống kê, cho nhận xét và dựđoán.

Lời giải.

- Gọi x_i là điểm kiểm tra quá trình và y_i là điểm thi hết môn Suy luận thống kê của sinh viên thứ i,

i = 1, 2, \dots , 10.

x_i
y_i
x_2

i
y_2

i
xiyi
39
65
1521
4225
2535
43
78
1849
6084
3354
21
52
441
2704
1092
64
82
4069
6724
5248
57
92
3249
8464
5244
47
89
2209
7921
4183
28
73
784
5329
2044
75
98
5625
9604
7350
34
56
1156
3136
1904
52
75
2704
5625
3900
P x_i = 460
P y_i =760
P x_2

i = 23634
P y_2

i = 59816
P xiyi = 36854

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=41 | PAGE_RAW=41 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
- Sử dụng kết quả trong Bảng 2, Định lý 1 và các công thứ c (10) và (11), ta tính được

x = 460

10 = 46; y = 760
10 = 76;

Sxx = 23634 −(460)2

10
= 2474; Sxy = 36854 −460 × 760

10
= 1894.

- Áp dụng công thứ c (9) ta nhận được

\hat{\beta}_1 = 1894

2474 ≈0, 76556; \hat{\beta}_0 = 76 −0, 76556 × 46 = 40, 78424,

suy ra, đường phù hợp nhất là

\hat{y} = 40, 78424 + 0, 76556x.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=42 | PAGE_RAW=42 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
Ta có nhận xét và dựđoán sau:

(a) Đồthịđường \hat{y} = 40, 78424 + 0, 76556x được thể hiện trong Hình 8. Các con số này ngụý rằng

điểm thi trung bình của sinh viên là khoảng 40, 78424 và cứtăng 1 điểm kiểm tra quá trình sẽ dẫn
tới điểm thi tăng 0, 76556.

(b) Ta có thể sử dụng phương trình này để dựđoán y khi cho một giá trịxác định của x. Chẳng hạn,

một sinh viên đạt điểm x = 50 trong bài kiểm tra quá trình, thì điểm thi hết môn được dựđoán là:

\hat{y} = 40, 78424 + 0, 76556 × 50 = 79, 06224.

(c) Hiệu số giữa giá trịthực tếvà giá trịdựđoán hay dựbáo gọi là phần dư. Chẳng hạn, với sinh viên

thứ hai có điểm kiểm tra giữkỳx1 = 39, điểm thi hết môn y_1 = 65, trong khi điểm thi hết môn
dựbáo là \hat{y}1 = 40, 78424 + 0, 76556 × 39 = 70, 64108. Suy ra, phần dư là
y_1 −\hat{y}1 = 65 −70, 64108 = −5, 64108.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=43 | PAGE_RAW=43 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
- Mặc dù kết quả ước lượng của hệ số là khá phù hợp, nhưng tại một số quan sát, sai lệch giữa giá

trịthực tếvà giá trịước lượng khá lớn. Điều này cho thấy để một kết quả có thể sử dụng được
thì cần quan tâm đến chất lượng của ước lượng một cách chi tiết.

- Ngoài ra, khi mô hình là đáng tin cậy, thì thông tin về phần dư sẽ hữu ích trong việc xem xét sâu

hơn hành vi của từ ng cá thể, chẳng hạn tại sao một sinh viên cụ thể nào đó lại có điểm thi thấp
hơn hẳn hoặc cao hơn hẳn điểm thi trung bình so với những sinh viên khác.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=44 | PAGE_RAW=44 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
Ví dụ4

Để xem xét mối quan hệgiữa cầu và giá thịt gà, người ta sử dụng số liệu quan sát ở35 tỉnh về nhu
cầu thịt gà trong một năm y (đơn vị: tấn) và giá một kg thịt x (đơn vị: nghìn đồng) và tìm được
phương trình hồi quy tuyến tính thực nghiệm sau đây:

\hat{y} = 90, 13 + 1, 5x.

Kết quả này cho rằng khi giá thịt gà tăng lên 1000 đồng/kg thì cầu về thịt gà trung bình sẽ tăng
1, 5 tấn. Con số này có vẻnhư không phù hợp, khi giá mặt hàng không thông thường như thịt gà
tăng thì cầu sẽ giảm khi các yếu tốkhác không đổi. Điều đó dẫn đến một băn khoăn rằng liệu kết
quả ước lượng này có thể hiện được đúng bản chất thực sựcủa mối quan hệgiữa cầu và giá thịt gà
hay không?

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=45 | PAGE_RAW=45 -->
# [TITLE] PHƯƠNG PHÁP BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.2 Phương pháp bình phương nhỏnhất

## [CONTENT]
- Từ các phân tích trên và Ví dụ4 ta đặt ra các câu hỏi sau: Khi nào \hat{\beta}_0 và \hat{\beta}_1 là các ước lượng

đáng tin cậy tương ứng cho các giá trịchưa biết \beta_0 và \beta_1?

- Nếu các ước lượng \hat{\beta}_0 và \hat{\beta}_1 là đáng tin cậy thì mức độ chính xác của các ước lượng này thếnào?

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=46 | PAGE_RAW=46 -->
# [TITLE] TÍNH CHẤT THỐNG KÊ CỦA ƯỚC LƯỢNG

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.3 Tính chất của ước lượng bình phương nhỏnhất

## [CONTENT]
- Các tính chất thống kê của ước lượng bình phương nhỏnhất \hat{\beta}_0 và \hat{\beta}_1 có thể được mô tảdễdàng.

Theo Giả thiết 1, ta đã giả thiết rằng sai số ngẫu nhiên \varepsiloni trong mô hình

Y_i = \beta_0 + \beta_1xi + \varepsiloni

là một biến ngẫu nhiên có giá trịtrung bình bằng 0 và phương sai \sigma^2 và \varepsilon1, \varepsilon2, \dots , \varepsilonn độ c lập.
Các giả thiết này cung cấp nền tảng để tìm các giá trịtrung bình và phương sai cho các ước
lượng của \beta_0 và \beta_1.

- Điều quan trọng cần nhớlà các giá trị\hat{\beta}_0 và \hat{\beta}_1 dựa trên một mẫu n quan sát nhất định, chỉlà

ước lượng của các tham số thực \beta_0 và \beta_1.

- Nếu thí nghiệm được lặp lại nhiều lần, mỗi lần sử dụng cùng các giá trịcốđịnh của x, thì ước

lượng kết quả của \beta_0 và \beta_1 rất có thể sẽ khác nhau giữa các thí nghiệm. Những ước lượng khác
nhau này có thể được xem là các giá trịđược giả định bởi các biến ngẫu nhiên B0 và B1, trong
khi \hat{\beta}_0 và \hat{\beta}_1 là các giá trịthực cụ thể.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=47 | PAGE_RAW=47 -->
# [TITLE] KỲ VỌNG, PHƯƠNG SAI CỦA ƯỚC LƯỢNG

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.3 Tính chất của ước lượng bình phương nhỏnhất

## [CONTENT]
- Vì các giá trịcủa x là cốđịnh, nên các giá trịcủa B0 và B1 phụthuộc vào các biến thiên trong

các giá trịcủa y hoặc, chính xác hơn, vào các giá trịcủa các biến ngẫu nhiên Y_1, Y_2, \dots , Y_n.

- Giả thiết 1 ngụý rằng Y_i, i = 1, \dots , n, cũng độ c lập, có phân phối chuẩn với trung bình

\muY |x_i = \beta_0 + \beta_1xi và các phương sai bằng nhau và bằng \sigma^2, nghĩa là

\sigma^2

### [FORMULA]
Y |x_i = \sigma^2, i = 1, \dots , n.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=48 | PAGE_RAW=48 -->
# [TITLE] KỲ VỌNG, PHƯƠNG SAI CỦA ƯỚC LƯỢNG

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.3 Tính chất của ước lượng bình phương nhỏnhất

## [CONTENT]
- Trước tiên ta xét B1. Từ Định lý 1, ước lượng

B1 =

Pn

i=1((x_i - \bar{x}))((Y_i - \bar{Y}) )
Pn

i=1((x_i - \bar{x}))2
=

Pn

i=1((x_i - \bar{x}))Y_i
Pn

i=1((x_i - \bar{x}))2

có dạng Pn

i=1 ciYi, trong đó, ci =
((x_i - \bar{x}))
Pn

i=1((x_i - \bar{x}))2 , i = 1, \dots , n.

- Vì B1 là một tổhợp tuyến tính của các quan sát Y_i ∼N(\beta_0 + \beta_1xi, \sigma^2), nên B1 ∼N(\muB1, \sigma^2

B1)
với kỳ vọng

\muB1 =

Pn

i=1((x_i - \bar{x}))(\beta_0 + \beta_1xi)
Pn

i=1((x_i - \bar{x}))2
= \beta_1
(14)

và phương sai

\sigma^2

B1 =

Pn

i=1((x_i - \bar{x}))2\sigma^2

Y_i
 Pn

i=1((x_i - \bar{x}))22 =
\sigma^2
Pn

### [FORMULA]
i=1((x_i - \bar{x}))2 = \sigma^2

Sxx

.
(15)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=49 | PAGE_RAW=49 -->
# [TITLE] KỲ VỌNG, PHƯƠNG SAI CỦA ƯỚC LƯỢNG

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.3 Tính chất của ước lượng bình phương nhỏnhất

## [CONTENT]
- Tương tự, ta cũng có B0 ∼N(\muB0, \sigma^2

B0) với kỳ vọng

\muB0 = \beta_0
(16)

- Phương sai

\sigma^2

B0 =

Pn

i=1 x_2

i \sigma^2

n Pn

### [FORMULA]
i=1((x_i - \bar{x}))2 = \sigma^2h 1

n + x_2

Sxx

i

.
(17)

### [THEOREM] Định lý 2

Nếu Giả thiết 1 được thỏa mãn thì ước lượng bình phương cực tiểu cho \beta_0 và \beta_1 đều là các ước
lượng không chệch.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=50 | PAGE_RAW=50 -->
# [TITLE] KỲ VỌNG, PHƯƠNG SAI CỦA ƯỚC LƯỢNG

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.3 Tính chất của ước lượng bình phương nhỏnhất

## [CONTENT]
- Tính không chệch là một tính chất tốt của ước lượng, nó cho biết trung bình của sai lệch của các

giá trị\hat{\beta}_0 và \hat{\beta}_1 thu được từ các mẫu khác nhau so với \beta_0 và \beta_1 bằng 0.

- Công thứ c (15) cho thấy phương sai của hệ số góc ước lượng phụthuộc vào phương sai của sai số

ngẫu nhiên \sigma^2. Điều này cũng phù hợp với trực quan thông thường: ta biết \sigma^2 cũng chính là
phương sai của biến phụthuộc Y , mà khi biến phụthuộc có độ dao độ ng càng cao thì việc đánh
giá tác độ ng của một biến độ c lập cụ thể nào đó lên biến phụthuộc sẽ trởnên kém chính xác.

- Phương sai của hệ số góc ước lượng còn phụthuộc vào độ phân tán của biến độ c lập xung quanh

giá trịtrung bình của nó Pn

i=1((x_i - \bar{x}))2: giá trịcủa x càng cách xa nhau thì càng dễthể hiện
được tác độ ng của x lên Y và do đó ước lượng càng chính xác.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=51 | PAGE_RAW=51 -->
# [TITLE] ƯỚC LƯỢNG CHO \sigma^2

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.3 Tính chất của ước lượng bình phương nhỏnhất

## [CONTENT]
- Để rút ra suy luận về\beta_0 và \beta_1, ta cần phải đưa ra ước lượng cho tham số\sigma^2 xuất hiện trong hai

công thứ c phương sai (15) và (17) của B0 và B1.

- Tham số\sigma^2, phương sai sai số mô hình, phản ánh sựbiến thiên ngẫu nhiên hoặc biến thiên sai số

thực nghiệm xung quanh đường hồi quy.

- Phần dư e_i = y_i −\hat{y}_i sẽ được sử dụng để ước lượng cho \sigma^2. Từ(13) ta tính được

### [FORMULA]
E(SSE) = (n −2)\sigma^2.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=52 | PAGE_RAW=52 -->
# [TITLE] ƯỚC LƯỢNG CHO \sigma^2

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.3 Tính chất của ước lượng bình phương nhỏnhất

## [CONTENT]
### [THEOREM] Định lý 3

Một ước lượng không chệch cho \sigma^2, phương sai của sai số ngẫu nhiên, là

s^2 = SSE

n −2 =

Pn

i=1(y_i −\hat{y}_i)2

n −2
,
(18)

trong đó, SSE là tổng bình phương sai số trong (13).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=53 | PAGE_RAW=53 -->
# [TITLE] ƯỚC LƯỢNG CHO \sigma^2

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.3 Tính chất của ước lượng bình phương nhỏnhất

## [CONTENT]
- Đại lượng s =

√

s^2 được gọi là sai số chuẩn của hàm hồi quy, nó đo sựphân tán của dữliệu
{(x_i, y_i) | i = 1, 2, \dots , n} xung quanh đường thẳng hồi quy $$\hat{y} = \hat{eta}_0 + \hat{eta}_1 x$$.

- Thay vì tính SSE = Pn

i=1(y_i −\hat{y}_i)2 như trong (18), ta sẽ sử dụng một công thứ c tính toán thuận
tiện hơn như sau:

SSE = SST −\hat{\beta}_1Sxy,
(19)

trong đó Sxy được cho trong (11) và

SST =

n
X

i=1

((y_i - \bar{y}))2 =

n
X

i=1

y_2

i −1

n

n
X

i=1

y_i

2

(20)

là tổng bình phương của biến phản hồi.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=54 | PAGE_RAW=54 -->
# [TITLE] ƯỚC LƯỢNG CHO \sigma^2

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.3 Tính chất của ước lượng bình phương nhỏnhất

## [CONTENT]
Ví dụ5

Tính sai số chuẩn của đường thẳng hồi quy \hat{y} = 40, 78424 + 0, 76556x trong Ví dụ3.

Lời giải.

- Sử dụng kết quả của Ví dụ3 và các công thứ c (9), (11) và (20) ta tính được

SST = 59, 816 −(760)2

10
= 2056;

SSE = 2056 −1894

2474 × 1894 = 2056 −1449, 9741 = 606, 0259.

- Từ(18) suy ra

s^2 = 606, 0259

10 −2
= 75, 7532.

- Ước lượng tốt nhất cho \sigma là s = √75, 7532 = 8, 70363.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=55 | PAGE_RAW=55 -->
# [TITLE] SAI SỐ CHUẨN ƯỚC LƯỢNG CỦA \beta_0, \beta_1

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.3 Tính chất của ước lượng bình phương nhỏnhất

## [CONTENT]
### [THEOREM] Định lý 4

Trong hồi quy tuyến tính đơn, sai số chuẩn ước lượng của hệ số góc và hệ số chặn tương ứng là

se(\hat{\beta}_1) =
s
√Sxx

và se(\hat{\beta}_0) = s

s

1
n + x_2

Sxx

,
(21)

ở đây s^2 được tính trong (18).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=56 | PAGE_RAW=56 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
- Một phần quan trọng của việc đánh giá tính đầy đủcủa mô hình hồi quy tuyến tính là kiểm tra

các giả thuyết thống kê về các tham số của mô hình và xây dựng các khoảng tin cậy tương ứng.

- Khi xét bài toán hồi quy tuyến tính, ta có thể đặt hai câu hỏi:

(1) Biến độ c lập x có hữu ích trong việc dựđoán biến phụthuộc Y không? Hay biến giải thích x

có thực sựgiải thích biến phụthuộc Y hay không?
(2) Nếu có thì nó tốt đến mức nào?

- Mục này phân tích một số bài toán kiểm định giả thuyết thống kê và các biện pháp giúp ta trảlời

được một số câu hỏi trên.

- Khi đã xác định rằng mô hình là hữu ích, ta có thể sử dụng mô hình để dựđoán biến phụthuộc

Y khi cho một giá trịxác định của x.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=57 | PAGE_RAW=57 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐGÓC

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
- Để kiểm định các giả thuyết về hệ số góc và hệ số chặn của mô hình hồi quy, ta cần có Giả thiết

1 đặt lên sai số ngẫu nhiên \varepsilon, tức là, \varepsilon ∼Nid(0, \sigma^2).

- Khi đó, Y_i ∼Nid(\beta_0 + \beta_1xi, \sigma^2).

- Từ phân tích ở mục trước, ta biết rằng B1 ∼N(\beta_1, \sigma^2/Sxx).

- Ngoài ra với giả thiết phân phối chuẩn cho phép chúng ta kết luận rằng (n −2)S^2/\sigma^2 có phân

phối khi-bình phương với n −2 bậc tựdo, độ c lập với biến ngẫu nhiên B1.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=58 | PAGE_RAW=58 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐGÓC

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
### [THEOREM] Định lý 5 (Sử dụng phân phối t)

Giả sử Giảthiết 1 được thỏa mãn. Khi đó, thống kê

T = (B1 −\beta_1)/(\sigma/√Sxx)

S/\sigma
= B1 −\beta_1

S/√Sxx

(22)

có phân phối t với n −2 bậc tựdo, ở đây, Sxx được cho trong (10).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=59 | PAGE_RAW=59 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐGÓC

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
(1) Đưa ra cặp giả thuyết cần kiểm định

### [FORMULA]
H0 : \beta_1 = \beta_1,0; H1 : \beta_1\neq \beta_1,0 với \beta_1,0 là số đã biết.
(23)

(2) Chọn tiêu chuẩn kiểm định

T0 = B1 −\beta_1,0

S/√Sxx

.
(24)

### [FORMULA]
Nếu giả thuyết H0 : \beta_1 = \beta_1,0 là đúng và nếu giả thiết trong Định lý 5 được thỏa mãn thì
T0 ∼t(n −2).

(3) Tính giá trịquan sát của tiêu chuẩn kiểm định

t0 =

\hat{\beta}_1 −\beta_1,0

s/√Sxx

=

\hat{\beta}_1 −\beta_1,0

se(\hat{\beta}_1)

,
(25)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=60 | PAGE_RAW=60 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐGÓC

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
(4) Miền bác bỏgiả thuyết H0 là

W\alpha = {t0 | |t0| > t\alpha/2,n−2},

trong đó, t\alpha/2,n−2 được xác định từ bảng giá trịtới hạn phân phối t với n −2 bậc tựdo.

(5) Xét xem t0 có thuộc W\alpha hay không để kết luận.

(a) Nếu t0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu t0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=61 | PAGE_RAW=61 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐCHẶN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
### [FORMULA]
- Cặp giả thuyết H0 : \beta_0 = \beta_0,0; H1 : \beta_0\neq \beta_0,0, trong đó \beta_0,0 là số đã biết và tiêu chuẩn kiểm định

T0 =
B0 −\beta_0,0

S

q

1
n +
x_2
Sxx

.
(26)

- Giá trịquan sát của tiêu chuẩn kiểm định (26) được xác định bởi

t0 =

\hat{\beta}_0 −\beta_0,0

s

q

1
n +
x_2
Sxx

=

\hat{\beta}_0 −\beta_0,0

se(\hat{\beta}_0)

.
(27)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=62 | PAGE_RAW=62 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
- Một trường hợp đặc biệt rất quan trọng của cặp giả thuyết (23) là

### [FORMULA]
H0 : \beta_1 = 0; H1 : \beta_1\neq 0.
(28)

### [FORMULA]
- Giả thuyết này liên quan đến ý nghĩa của hồi quy. Việc không bác bỏgiả thuyết H0 : \beta_1 = 0

tương đương với việc kết luận rằng không có mối quan hệtuyến tính giữa x và Y . Điều này ngụý
rằng hoặc x có ít giá trịtrong việc giải thích sựbiến đổi của Y và ước lượng tốt nhất của Y với
mọi x là \hat{y} = Y , xem Hình 10(a), hoặc x và Y không có mối quan hệtuyến tính, xem Hình 10(b).

x

y

(a)
x

y

(b)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=63 | PAGE_RAW=63 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
### [FORMULA]
- Ngược lại, nếu giả thuyết H0 : \beta_1 = 0 bị bác bỏ, thì x có giá trịtrong việc giải thích sựbiến đổi

của Y , xem Hình 11.

### [FORMULA]
- Bác bỏgiả thuyết H0 : \beta_1 = 0 có nghĩa là hoặc mô hình đường thẳng là phù hợp, xem Hình

11(a), hoặc mặc dù có ảnh hưởng tuyến tính của x, nhưng kết quả tốt hơn có thể thu được khi
bổsung các số hạng đa thứ c bậc cao hơn trong x, xem Hình 11(b).

x

y

(c)
x

y

(d)

### [FORMULA]
Hình 11: Giả thuyết H0 : \beta_1 = 0 bị bác bỏ

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=64 | PAGE_RAW=64 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
Ví dụ6

Xác định xem có mối quan hệtuyến tính đáng kểgiữa điểm thi và điểm kiểm tra quá trình môn
Suy luận thống kê với số liệu cho trong Ví dụ1 hay không? Kiểm định ở mức ý nghĩa 5%.

Lời giải. Đây là bài toán kiểm định giả thuyết liên quan đến ý nghĩa của hồi quy.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=65 | PAGE_RAW=65 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
### [FORMULA]
(1) Cặp giả thuyết cần kiểm định là H0 : \beta_1 = 0, H1 : \beta_1\neq 0.

### [FORMULA]
(2) Chọn tiêu chuẩn kiểm định (24). Nếu giả thuyết H0 : \beta_1 = 0 là đúng thì T0 ∼t(n −2).

(3) Sử dụng kết quả của Ví dụ3 và Ví dụ5, ta có \hat{\beta}_1 = 0, 76556, Sxx = 2474 và

s = √75, 7532 = 8, 7036, suy ra giá trịquan sát của tiêu chuẩn kiểm định là

t0 =

\hat{\beta}_1 −0
s/√Sxx

=
0, 76556
8, 7036/
√

2474 ≈4, 3750.

(4) Với mức ý nghĩa 5%, t0,025;8 = 2, 306, suy ra miền bác bỏgiả thuyết H0 là

W\alpha = (−∞; −2, 306) ∪(2, 306; +∞).

(5) Vì t0 = 4, 3750 ∈W\alpha nên bác bỏgiả thuyết H0, nghĩa là có mối quan hệtuyến tính giữa điểm thi

hết môn và điểm kiểm tra quá trình môn Suy luận thống kê.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=66 | PAGE_RAW=66 -->
# [TITLE] PHÂN TÍCH PHƯƠNG SAI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
- Một phương pháp gọi là phân tích phương sai có thể được sử dụng để kiểm tra ý nghĩa của hồi

quy. Quy trình này phân chia tổng biến thiên trong biến phản hồi thành các thành phần có ý
nghĩa làm cơ sởcho kiểm định giả thuyết.

- Phân tích nhận dạng phương sai như sau:

n
X

i=1

((Y_i - \bar{Y}) )2 =

n
X

i=1

(bYi −Y )2 +

n
X

i=1

(Y_i −bYi)2.
(29)

- Hai số hạng ở phía bên phải của (29) đo tương ứng, lượng biến thiên về Y_i tính bởi đường hồi quy

và biến độ ng còn lại mà đường hồi quy không giải thích được.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=67 | PAGE_RAW=67 -->
# [TITLE] PHÂN TÍCH PHƯƠNG SAI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
Xác định SSE, SSR và SST như sau:

1
SSE = Pn

i=1(Y_i −bYi)2 là tổng bình phương sai số, đo lường sựthay đổi “còn lại” trong dữliệu
mà không được giải thích bởi biến độ c lập x.

2
SSR = Pn

i=1(bYi −Y )2 là độ giao độ ng của giá trịước lượng, thể hiện sựbiến đổi của các giá trị
ước lượng bYi quanh giá trịtrung bình mẫu của nó và gọi là tổng bình phương hồi quy.

3
SST = Pn

i=1((Y_i - \bar{Y}) )2 là độ giao độ ng trong mẫu của biến phụthuộc, thể hiện sựbiến đổi của
biến Y quanh giá trịtrung bình mẫu của nó.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=68 | PAGE_RAW=68 -->
# [TITLE] PHÂN TÍCH PHƯƠNG SAI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
- Khi đó, (29) được viết là

SST = SSR + SSE.
(30)

- Từ(19), SST = B1Sxy + SSE, kết hợp với (30) suy ra SSR = B1Sxy. Tổng bình phương chung

SST có n −1 bậc tựdo, SSR và SSE có 1 và n −2 bậc tựdo tương ứng.

### [FORMULA]
- Ta thấy rằng, E[SSE/(n −2)] = \sigma^2, E(SSR) = \sigma^2 + \beta2

1Sxx và SSE/\sigma^2 và SSR/\sigma^2 là các biến
ngẫu nhiên độ c lập có phân phối khi-bình phương với 1 và n −2 bậc tựdo tương ứng. Do đó,
thống kê

F =
SSR/1
SSE/(n −2) = MSR

MSE

(31)

có phân phối F với 1 và n −2 bậc tựdo.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=69 | PAGE_RAW=69 -->
# [TITLE] PHÂN TÍCH PHƯƠNG SAI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
### [FORMULA]
(1) Đưa ra cặp giả thuyết cần kiểm định H0 : \beta_1 = 0; H1 : \beta_1\neq 0.

(2) Chọn tiêu chuẩn kiểm định

F0 =
SSR/1
SSE/(n −2) = MSR

MSE

.
(32)

### [FORMULA]
Nếu giả thuyết H0 : \beta_1 = 0 là đúng thì F0 ∼F(1, n −2).

(3) Tính giá trịquan sát f0 của tiêu chuẩn kiểm định (32).

(4) Miền bác bỏgiả thuyết H0 là W\alpha = {f0 | f0 > f\alpha,1,n−2}, trong đó, f\alpha,1,n−2 được xác định từ

bảng giá trịtới hạn phân phối F với 1 và n −2 bậc tựdo.

(5) Xét xem f0 có thuộc W\alpha hay không để kết luận.

(a) Nếu f0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu f0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=70 | PAGE_RAW=70 -->
# [TITLE] PHÂN TÍCH PHƯƠNG SAI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
- MSR và MSE trong (32) được gọi là bình phương trung bình hay phương sai. Nói chung, một

bình phương trung bình luôn được tính bằng cách chia tổng bình phương cho số bậc tựdo của nó.

- Quy trình kiểm tra được sắp xếp trong bảng phân tích phương sai (ANOVA) dưới đây:

Nguồn
Tổng bình phương
Bậc tựdo
Bình phương trung bình
f0

Hồi quy
SSR = \hat{\beta}_1Sxy
1
MSR
Sai số
SSE = SST −\hat{\beta}_1Sxy
n −2
MSE

Tổng
SST
n −1
MSR/MSE

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=71 | PAGE_RAW=71 -->
# [TITLE] PHÂN TÍCH PHƯƠNG SAI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
Ví dụ7

Kiểm định cặp giả thuyết trong Ví dụ6, bằng tiếp cận phân tích phương sai.

Lời giải.

- Ta có SST = 2056, \hat{\beta}_1 = 0, 76556, Sxy = 1894 và n = 10.

- Suy ra

SSR = \hat{\beta}_1Sxy = 0, 76556 × 1894 = 1449, 97064

và

SSE = SST −SSR = 2056 −1449, 97064 = 606, 02936.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=72 | PAGE_RAW=72 -->
# [TITLE] PHÂN TÍCH PHƯƠNG SAI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính

## [CONTENT]
- Giá trịquan sát của tiêu chuẩn kiểm định (32) là

f0 = MSR

MSE

- Với \alpha = 5%, thì f0,05;1;8 = 5, 32, suy ra miền bác bỏgiả thuyết H0 là

W\alpha = (5, 32; +∞).

- Vì f0 = 19, 1406 ∈W\alpha nên giả thuyết H0 bị bác bỏvới mức ý nghĩa 5%.

Kết luận này giống như kết luận trong Ví dụ6.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=73 | PAGE_RAW=73 -->
# [TITLE] KHOẢNG TIN CẬY CHO \beta_0, \beta_1

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
- Ngoài các ước lượng điểm của hệ số góc và hệ số chặn, ta có thể thu được các ước lượng bằng

khoảng tin cậy cho các tham số này.

- Độ rộng của các khoảng tin cậy này là thước đo chất lượng tổng thể của đường hồi quy.

- Ta sử dụng kết quả sau: các thống kê

B1 −\beta_1
S/√Sxx

và
B0 −\beta_0

S

q

1
n +
x_2
Sxx

(33)

có phân phối t với n −2 bậc tựdo.

- Các phân phối mẫu này được sử dụng để xây dựng các khoảng tin cậy cho \beta_0 và \beta_1 và kiểm tra

phạm vi các giá trịcó thể có của chúng.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=74 | PAGE_RAW=74 -->
# [TITLE] KHOẢNG TIN CẬY CHO \beta_0, \beta_1

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
### [THEOREM] Định lý 6 (Khoảng tin cậy cho hệ số góc và hệ số chặn)

Nếu Giả thiết 1 được thỏa mãn thì với mẫu dữliệu {(x_i, y_i) | i = 1, \dots , n}, khoảng tin cậy đối
xứng 100(1 −\alpha)% cho \beta_1 và \beta_0 tương ứng là

\hat{\beta}_1 −t\alpha/2,n−2

s

s^2

Sxx

< \beta_1 < \hat{\beta}_1 + t\alpha/2,n−2

s

s^2

Sxx

(34)

và

\hat{\beta}_0 −t\alpha/2,n−2

s

s^2

h 1

n + x_2

Sxx

i

< \beta_0 < \hat{\beta}_0 + t\alpha/2,n−2

s

s^2

h 1

n + x_2

Sxx

i

,
(35)

trong đó, t\alpha/2,n−2 được xác định từ bảng giá trịtới hạn phân phối t với n −2 bậc tựdo, \hat{\beta}_0, \hat{\beta}_1, s^2

và Sxx được tính theo các công thứ c (9), (10) và (18), tương ứng.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=75 | PAGE_RAW=75 -->
# [TITLE] KHOẢNG TIN CẬY CHO \beta_0, \beta_1

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
Ví dụ8

Tìm khoảng tin cậy đối xứng 95% cho độ dốc \beta_1 được xác định trong mô hình hồi quy tuyến tính
với dữliệu trong Ví dụ1.

Lời giải.

- Sử dụng các số liệu đã tính toán trong Ví dụ6 ta nhận được khoảng tin cậy cần tìm là

0, 766 −2, 306 ×

r

75, 7532
2474
< \beta_1 < 0, 766 + 2, 306 ×

r

75, 7532
2474

hay 0, 362 < \beta_1 < 1, 170.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=76 | PAGE_RAW=76 -->
# [TITLE] KHOẢNG TIN CẬY CHO \beta_0, \beta_1

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
- Vì khoảng tin cậy này không chứa 0, nên có thể kết luận rằng giá trịthực của \beta_1 không phải là 0

### [FORMULA]
và ta có thể bác bỏgiả thuyết H0 : \beta_1 = 0, chấp nhận đối thuyết H1 : \beta_1\neq 0, một kết luận phù
hợp với kết quả trong Ví dụ6.

- Hơn nữa, khoảng tin cậy chỉra rằng có sựgia tăng từ ít nhất là 0, 4 đến nhiều nhất là 1, 2 điểm

trong điểm thi cho mỗi lần tăng 1 điểm trong bài kiểm tra quá trình.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=77 | PAGE_RAW=77 -->
# [TITLE] KHOẢNG TIN CẬY CHO \muY |x_0

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
- Có một số lý do cần xây dựng hồi quy tuyến tính, trong đó, một lý do là để dựđoán các giá trị

phản hồi tại một hoặc nhiều giá trịcủa biến độ c lập.

- Phương trình $$\hat{y} = \hat{eta}_0 + \hat{eta}_1 x$$ có thể được sử dụng để dựđoán hoặc ước lượng phản hồi trung bình

\muY |x_0 tại x = x_0, trong đó x_0 không nhất thiết phải là một trong các giá trịđược chọn trước
hoặc có thể được sử dụng để dựđoán một giá trịy0 duy nhất của biến Y_0, khi x = x_0.

- Ta mong đợi sai số dựđoán sẽ cao hơn trong trường hợp một giá trịdựđoán duy nhất so với

trường hợp dựđoán trung bình. Do đó, điều này sẽ ảnh hưởng đến độ rộng của các khoảng tin
cậy đối với các giá trịđang được dựđoán.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=78 | PAGE_RAW=78 -->
# [TITLE] KHOẢNG TIN CẬY CHO \muY |x_0

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
- Giả sử ta cần xây dựng một khoảng tin cậy cho \muY |x_0. Ta sẽ sử dụng ước lượng điểm

bY0 = B0 + B1x để ước lượng cho \muY |x_0 = \beta_0 + \beta_1x0.

- Phân phối mẫu của bY0 là phân phối chuẩn với giá trịtrung bình

### [FORMULA]
\mubY0 = E(bY0) = E(B0 + B1x0) = \beta_0 + \beta_1x0 = \muY |x_0

và phương sai

\sigma^2

### [FORMULA]
bY0 = \sigma^2

### [FORMULA]
B0+B1x0 = \sigma^2

### [FORMULA]
Y +B1(x_0−x)2 = \sigma^2h 1

n + (x_0 −x)2

Sxx

i

,

vì cov(Y , B1) = 0.

- Thống kê

T =

bY0 −\muY |x_0
S

p

1/n + (x_0 −x)2/Sxx

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=79 | PAGE_RAW=79 -->
# [TITLE] KHOẢNG TIN CẬY CHO \muY |x_0

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
### [THEOREM] Định lý 7 (Khoảng tin cậy cho trung bình của biến phản ứng)

Nếu Giả thiết 1 được thỏa mãn thì với mẫu dữliệu {(x_i, y_i) | i = 1, \dots , n}, khoảng tin cậy đối
xứng 100(1 −\alpha)% cho \muY |x_0 là

\hat{y}0 −t\alpha/2,n−2

s

s^2

h 1

n + (x_0 −x)2

Sxx

i

< \muY |x_0 < \hat{y}0 + t\alpha/2,n−2

s

s^2

h 1

n + (x_0 −x)2

Sxx

i

,

trong đó, t\alpha/2,n−2 được xác định từ bảng giá trịtới hạn phân phối t với n −2 bậc tựdo,
\hat{y}0 = \hat{\beta}_0 + \hat{\beta}_1x0, s^2 và Sxx được tính theo các công thứ c (10) và (18), tương ứng.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=80 | PAGE_RAW=80 -->
# [TITLE] KHOẢNG TIN CẬY CHO \muY |x_0

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
Ví dụ9

Tìm khoảng tin cậy đối xứng 95% cho \muY |x_0 được xác định trong mô hình hồi quy tuyến tính với
dữliệu trong Ví dụ1 cho x_0 = 35.

Lời giải.

- Sử dụng các số liệu đã tính toán trong Ví dụ6 ta nhận được

\hat{y}0 = 40, 78424 + 0, 76556 × 35 = 67, 57884.

- Ngoài ra, vì x = 46, Sxx = 2474, s^2 = 75, 7532 và t0,025;8 = 2, 306, áp dụng Định lý 7 ta suy ra

khoảng tin cậy đối xứng 95% cho \muY |x_0 là

67, 57884 −2, 306 ×

r

75, 7532 ×
h 1

10 + (35 −46)2

2474

i

< \muY |x_0

< 67, 57884 + 2, 306 ×

r

75, 7532 ×
h 1

10 + (35 −46)2

2474

i

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=81 | PAGE_RAW=81 -->
# [TITLE] KHOẢNG TIN CẬY CHO \muY |x_0

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
- Lặp lại các phép tính này cho mỗi giá trịkhác nhau của x_0, ta thu được giới hạn tin cậy tương

ứng trên mỗi \muY |x_0.

- Mức độ tin cậy 95% chỉáp dụng cho khoảng thu được tại một giá trịx chứkhông áp dụng cho

toàn bộ tập hợp các giá trịx.

- Lưu ý rằng độ rộng của khoảng tin cậy trên \muY |x_0 tăng khi |x_0 −x| tăng.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=82 | PAGE_RAW=82 -->
# [TITLE] KHOẢNG DỰĐOÁN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
- Một loại khoảng khác thường bị hiểu sai và nhầm lẫn với khoảng được đưa ra cho \muY |x là khoảng

dựđoán cho phản ứng quan sát được trong tương lai.

- Trên thực tế, trong nhiều trường hợp, khoảng dựđoán có liên quan hơn đến nhà nghiên cứu so

với khoảng tin cậy về giá trịtrung bình.

- Trong Ví dụ1 về mối liên hệgiữa điểm kiểm tra quá trình và điểm thi hết môn Suy luận thống kê

của sinh viên, chắc chắn sẽ có sựquan tâm không chỉtrong việc ước lượng điểm thi trung bình ở
một điểm kiểm tra cụ thể nào đó, mà còn trong việc xây dựng một khoảng phản ánh sai số trong
việc dựđoán điểm thi hết môn quan sát được trong tương lai ở điểm kiểm tra giữa kỳ đã cho.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=83 | PAGE_RAW=83 -->
# [TITLE] KHOẢNG DỰĐOÁN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
- Để có được khoảng dựđoán cho bất kỳ giá trịđơn lẻy0 nào của biến Y_0, ta cần phải ước lượng

phương sai của các giá trịchênh lệch giữa các giá trị\hat{y}0, thu được từ các đường hồi quy được tính
toán trong quá trình lấy mẫu lặp lại khi x = x_0 và giá trịthực tương ứng y_0.

- Ta có thể coi chênh lệch \hat{y}0 −y_0 là giá trịcủa biến ngẫu nhiên bY0 −Y_0 và có thể chứng minh

phân phối mẫu của biến này là phân phối chuẩn với giá trịtrung bình

### [FORMULA]
\mubY0−Y_0 = E(bY0 −Y_0) = E[B0 + B1x0 −(\beta_0 + \beta_1x0 + \varepsilon0)] = 0

và phương sai

\sigma^2

### [FORMULA]
bY0−Y_0 = \sigma^2

### [FORMULA]
B0+B1x0−\varepsilon0 = \sigma^2

### [FORMULA]
Y +B1(x_0−x)2−\varepsilon0 = \sigma^2h

1 + 1
n + (x_0 −x)2

Sxx

i

.

- Khi đó, thống kê

T =

bY0 −Y_0
S

p

1 + 1/n + (x_0 −x)2/Sxx
có phân phối t với n −2 bậc tựdo.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=84 | PAGE_RAW=84 -->
# [TITLE] KHOẢNG DỰĐOÁN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
### [THEOREM] Định lý 8 (Khoảng dựđoán)

Nếu Giả thiết 1 được thỏa mãn thì với mẫu dữliệu {(x_i, y_i) | i = 1, \dots , n}, khoảng dựđoán
100(1 −\alpha)% về một quan sát trong tương lai y_0 ở giá trịx0 được cho bởi

\hat{y}0 −t\alpha/2,n−2

s

s^2

h

1 + 1
n + (x_0 −x)2

Sxx

i

< y_0 < \hat{y}0 + t\alpha/2,n−2

s

s^2

h

1 + 1
n + (x_0 −x)2

Sxx

i

,

trong đó, t\alpha/2,n−2 được xác định từ bảng giá trịtới hạn phân phối t với n −2 bậc tựdo,
\hat{y}0 = \hat{\beta}_0 + \hat{\beta}_1x0, s^2 và Sxx được tính theo các công thứ c (10) và (18), tương ứng.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=85 | PAGE_RAW=85 -->
# [TITLE] KHOẢNG DỰĐOÁN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
- Rõ ràng, có sựkhác biệt giữa khái niệm khoảng dựđoán và khoảng tin cậy được mô tảtrước đó.

Việc diễn giải khoảng tin cậy giống hệt với việc diễn giải cho tất cả các khoảng tin cậy trên các
tham số tổng thể được thảo luận trong toàn bộ cuốn sách. Thật vậy, \muY |x_0 là một tham số tổng
thể. Tuy nhiên, khoảng dựđoán được tính toán biểu thịmột khoảng có xác suất bằng 1 −\alpha
không chứa tham số mà là giá trịtương lai y_0 của biến ngẫu nhiên Y_0.

- Khoảng dựđoán có chiều rộng tối thiểu tại x_0 −x và độ rộng này tăng khi |x_0 −x| tăng. Bằng

cách so sánh hai công thứ c trong hai Định lý 7 và 8, chúng ta thấy rằng khoảng dựđoán tại điểm
x_0 luôn rộng hơn khoảng tin cậy tại x_0. Điều này là do khoảng dựđoán phụthuộc vào cả sai số
từ mô hình được và sai số liên quan đến các quan sát trong tương lai.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=86 | PAGE_RAW=86 -->
# [TITLE] KHOẢNG DỰĐOÁN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.5 Khoảng tin cậy trong hồi quy tuyến tính

## [CONTENT]
Ví dụ10

Tìm khoảng dựđoán 95% cho y_0 khi x_0 = 35 với dữliệu trong Ví dụ1.

Lời giải.

- Sử dụng các số liệu đã tính toán trong Ví dụ6 ta nhận được

\hat{y}0 = 40, 78424 + 0, 76556 × 35 = 67, 57884.

- Ngoài ra, vì x = 46, Sxx = 2474, s^2 = 75, 7532 và t0,025;8 = 2, 306, áp dụng Định lý 8 ta suy ra

khoảng dựđoán 95% cho y_0 là

67, 57884 −2, 306 ×

r

75, 7532 ×
h

1 + 1
10 + (35 −46)2

2474

i

< y_0

< 67, 57884 + 2, 306 ×

r

75, 7532 ×
h

1 + 1
10 + (35 −46)2

2474

i

hay 46, 0666 < y_0 < 89, 9119. Bằng cách lặp lại các phép tính nêu trên ở các mức khác nhau của
x_0, chúng ta thu được các khoảng dựđoán 95% tương ứng cho y_0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=87 | PAGE_RAW=87 -->
# [TITLE] PHÂN TÍCH PHẦN DƯ

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
- Phần dư từ mô hình hồi quy là e_i = y_i −\hat{y}_i, i = 1, \dots , n, trong đó, y_i là một quan sát thực tếvà

\hat{y}_i là giá trịphù hợp tương ứng từ mô hình hồi quy.

- Phân tích phần dư thường hữu ích trong việc kiểm tra giả thiết rằng các sai số xấp xỉphân phối

chuẩn với phương sai không đổi và trong việc xác định xem các điều kiện bổsung trong mô hình
có hữu ích hay không.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=88 | PAGE_RAW=88 -->
# [TITLE] PHÂN TÍCH PHẦN DƯ

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
- Để kiểm tra tính xấp xỉchuẩn, chúng ta có thể xây dựng biểu đồtần suất của các giá trịphần dư

hoặc biểu đồxác suất chuẩn của các giá trịphần dư.

- Nhiều chương trình máy tính sẽ tạo ra biểu đồxác suất chuẩn của các giá trịphần dư và vì kích

thước mẫu trong hồi quy thường nhỏnên phương pháp vẽbiểu đồxác suất chuẩn được ưa dùng
hơn.

- Cần phải có sựphán đoán để đánh giá tính bất thường của các biểu đồnhư vậy, tham khảo phần

thảo luận về phương pháp “bút chí béo”.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=89 | PAGE_RAW=89 -->
# [TITLE] PHÂN TÍCH PHẦN DƯ

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
- Ta cũng có thể chuẩn hóa các giá trịphần dư bằng cách tính di = e_i/s, i = 1, \dots , n.

- Nếu các sai số có phân phối chuẩn, thì khoảng 95% các giá trịphần dư được chuẩn hóa sẽ nằm

trong khoảng (−2; 2).

- Các giá trịphần dư nằm ngoài khoảng này có thể chỉra sựhiện diện của một giá trịngoại lai, tức

là một quan sát không điển hình cho phần còn lại của dữliệu.

- Nhiều quy tắc khác nhau đã được đềxuất để loại bỏcác giá trịngoại lai. Tuy nhiên, các giá trị

ngoại lai đôi khi cung cấp thông tin quan trọng về những trường hợp bất thường mà người thử
nghiệm quan tâm và không nên tựđộng loại bỏ.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=90 | PAGE_RAW=90 -->
# [TITLE] PHÂN TÍCH PHẦN DƯ

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
- Thường hữu ích khi vẽbiểu đồcác giá trịphần dư (1) theo trình tựthời gian (nếu biết); (2) so

với \hat{y}_i; và (3) so với biến độ c lập x. Các biểu đồnày thường trông giống như một trong bốn mô
hình chung được biểu thịtrong Hình 12.

e_i

0

(a)

e_i

0

(b)

e_i

0

(c)

e_i

0

(d)
(d)

Hình 12: Các mẫu cho các biểu đồphần dư: (a) Phù hợp; (b) Hình phễu; (c) Cung đôi; (d)
Không tuyến tính

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=91 | PAGE_RAW=91 -->
# [TITLE] PHÂN TÍCH PHẦN DƯ

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
- Mô hình (a) trong Hình 12 biểu thịtình huống lý tưởng, trong khi các mô hình (b), (c) và (d)

biểu thịcác tình huống bất thường.

- Nếu các giá trịphần dư xuất hiện như trong (b), thì phương sai của các quan sát có thể tăng theo

thời gian hoặc theo độ lớn của y_i hoặc x_i. Biến đổi dữliệu trên phản hồi y thường được sử dụng
để loại bỏvấn đềnày.

- Các phép biến đổi ổn định phương sai được sử dụng rộng rãi bao gồm việc sử dụng √y, ln y hoặc

1/t làm phản hồi.

- Biểu đồphần dư so với \hat{y}_i và x_i trông giống như (c) cũng chỉra sựbất thường về phương sai.

- Biểu đồphần dư trông giống như (d) chỉra sựkhông đầy đủcủa mô hình; nghĩa là, cần thêm các

số hạng bậc cao hơn vào mô hình, cần xem xét phép biến đổi trên biến x hoặc biến y (hoặc cả
hai) hoặc cần xem xét các hồi quy khác.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=92 | PAGE_RAW=92 -->
# [TITLE] HỆSỐXÁC ĐỊNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
- Một thước đo được sử dụng rộng rãi cho mô hình hồi quy là tỷ lệtổng bình phương. Nói chung sẽ

có sựsai lệch giữa các giá trịmẫu của biến phụthuộc y_i và các ước lượng của nó, \hat{y}_i. Nếu sai
lệch là nhỏthì ta nói rằng hàm hồi quy tuyến tính thực nghiệm là khá phù hợp với số liệu mẫu,
còn nếu sai lệch là lớn thì hàm hồi quy tuyến tính thực nghiệm là phù hợp thấp với số liệu mẫu.

- Trong trường hợp hàm hồi quy tuyến tính thực nghiệm là khá phù hợp với số liệu mẫu thì ta kỳ

vọng nó phản ánh tốt quan hệgiữa các biến trong tổng thể. Trong mô hình có hệ số chặn thì ta
có (30). Đối với một giá trịcụ thể của phản hồi y_i, ta có thể hình dung phân tích này trong biến
thể hiện bằng cách sử dụng khoảng cách dọc được minh họ a trong Hình 13.

- Ta có thể thấy rằng SSR là tổng bình phương độ lệch của sựkhác biệt giữa phản hồi ước lượng

mà không sử dụng x (y) và phản hồi ước lượng sử dụng x (đường hồi quy \hat{y}); SSE là tổng bình
phương chênh lệch giữa đường hồi quy (\hat{y}) và biến y.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=93 | PAGE_RAW=93 -->
# [TITLE] HỆSỐXÁC ĐỊNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
x

y

n

SSE

20
40
60
80
30
50
70

60

80

100

50

70

90
\hat{y} = 40, 78424 + 0, 76556x

SSR

Hình 13: Minh họ a tổng bình phương hồi quy và tổng bình phương sai số

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=94 | PAGE_RAW=94 -->
# [TITLE] HỆSỐXÁC ĐỊNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
- Chia cả hai vếcủa (30) cho SST ta nhận được

1 = SSR
SST

+ SSE

SST

.

- Tỷ sốSSR/SST thể hiện phần trăm sựbiến đổi của biến y trong mẫu được giải thích bằng mô

hình, còn gọi là hệ số xác định của hàm hồi quy, ký hiệu là R^2.

### [DEFINITION] Định nghĩa 2 (Hệsốxác định)

Hệsốxác định được ký hiệu và định nghĩa bởi

R^2 = SSR

SST

= 1 −SSE

SST

.
(36)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=95 | PAGE_RAW=95 -->
# [TITLE] HỆSỐXÁC ĐỊNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
- Hệsốnày thường được sử dụng để đánh giá tính đầy đủcủa mô hình hồi quy.

- Trong Mục 4.2, chúng ta sẽ thấy trong trường hợp X và Y là các biến ngẫu nhiên phân phối đồng

thời, thì R^2 chính là bình phương của hệ số tương quan giữa X và Y .

- Từ phân tích về tính chất của phương sai trong các phương trình (29) và (30) ta thấy 0 \leR2 \le1.

- Trường hợp đặc biệt khi hoàn toàn không có sựsai lệch giữa giá trịquan sát và giá trịước lượng,

e_i = 0, i = 1, \dots , n thì SSE = 0 và R^2 = 1. Tức là x giải thích được 100% sựthay đổi của biến
phụthuộc y. Khi R^2 = 0 thì x hoàn toàn không giải thích được sựthay đổi của biến y, khi đó, ta
nói rằng mô hình là không phù hợp.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=96 | PAGE_RAW=96 -->
# [TITLE] HỆSỐXÁC ĐỊNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
Ví dụ11

Hệsốxác định trong mô hình hồi quy của dữliệu trong Ví dụ1 là

R^2 = SSR

SST

= 1449, 97064

2056
≈0, 7052,

nghĩa là mô hình chiếm 70, 52% tính biến thiên trong dữliệu.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=97 | PAGE_RAW=97 -->
# [TITLE] HỆSỐXÁC ĐỊNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
Ví dụ12

Hàm hồi quy tuyến tính thực nghiệm thu được từ30 quan sát các biến số năm làm việc sau khi tốt
nghiệp ngành Hệthống thông tin quả n lý x và mức lương hằng năm Y (đơn vị: triệu đồng) là

\hat{y}_i = 71, 39 + 0, 45xi, i = 1, \dots , 30,

với hệ số xác định là R^2 = 0, 016. Ngụý ở đây là biến số năm kinh nghiệm chỉgiải thích được
1, 6% sựthay đổi của mức lương còn 98, 4% còn lại trong sựbiến đổi của lương là do các yếu tố
không đưa vào mô hình gây ra (trình độ họ c vấn, lĩnh vực kinh do anh, địa điểm làm việc\dots ). Nói
một cách khác là biến “số năm kinh nghiệm” không phải là một biến quan trọng trong việc xác
định mức lương.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=98 | PAGE_RAW=98 -->
# [TITLE] HỆSỐXÁC ĐỊNH

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
- Thống kê R^2 nên được sử dụng thận trọng, vì luôn có thể tạo ra sựthống nhất của R^2 chỉbằng

cách thêm đủsốhạng vào mô hình.

- Ví dụ, chúng ta có thể có được sựphù hợp “hoàn hảo” với n điểm dữliệu với đa thứ c bậc n −1.

- Ngoài ra, R^2 sẽ luôn tăng nếu chúng ta thêm một biến vào mô hình, nhưng điều này không nhất

thiết ngụý rằng mô hình mới vượt trội hơn mô hình cũ. Trừkhi tổng bình phương sai số trong mô
hình mới giảm đi một lượng bằng bình phương trung bình sai số ban đầu, mô hình mới sẽ có bình
phương trung bình sai số lớn hơn mô hình cũ, do mất một bậc tựdo sai số. Do đó, mô hình mới
sẽ thực sựtệhơn mô hình cũ.

- Có một số quan niệm sai lầm về R^2. Nhìn chung, R^2 không đo lường độ lớn của hệ số góc của

đường hồi quy. Giá trịR2 lớn không ngụý hệ số góc lớn. Hơn nữa, R^2 không đo lường tính phù
hợp của mô hình, vì nó có thể được thổi phồng một cách giả tạo bằng cách thêm các số hạng đa
thứ c bậc cao hơn trong x vào mô hình. Ngay cả khi y và x có liên quan theo cách phi tuyến tính,
thì R^2 thường cũng sẽ lớn. Ví dụ, R^2 đối với phương trình hồi quy trong Hình 11(b) sẽ tương đối
lớn, mặc dù phép xấp xỉtuyến tính là kém. Cuối cùng, mặc dù R^2 lớn, điều này không nhất thiết
ngụý rằng mô hình hồi quy sẽ cung cấp các dựđoán chính xác về các quan sát trong tương lai

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=99 | PAGE_RAW=99 -->
# [TITLE] Ý NGHĨA CỦA HỆSỐCHẶN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
Ví dụ13

(a) Giả sử ta có hàm hồi quy tổng thể về mối quan hệgiữa số năm kinh nghiệm x (đơn vị: năm)

và mức thu nhập của người lao độ ng Y (đơn vị: triệu đồng/tháng) trong ngành dệt may:

y = 3, 6 + 0, 6x + \varepsilon.

Khi đó, việc diễn giải ý nghĩa của hệ số chặn khá đơn giả n: khi số năm kinh nghiệm bằng 0,
nghĩa là người vừa mới bắt đầu làm việc, thì mức thu nhập trung bình của người lao độ ng là
3, 6 triệu/tháng.

(b) Xét hàm hồi quy tổng thể về mối quan hệgiữa giá và ng x và cầu về vàng Y :

y = 25 −0, 1x + \varepsilon.

Việc giải thích rằng cầu về vàng là 25 đơn vịkhi giá và ng bằng 0 là không có ý nghĩa trong
thực tế.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=100 | PAGE_RAW=100 -->
# [TITLE] Ý NGHĨA CỦA HỆSỐCHẶN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
(c) Xét hàm hồi quy tổng thể về sốkhách Y (đơn vị: trăm người) hàng ngày đến thực hiện các giao

dịch tại một ngân hàng và chỉsốdịch vụtại ngân hàng x (đơn vị: dịch vụ):

y = −10 + 15x + \varepsilon.

Khi đó, việc diễn giải ý nghĩa hệ số chặn là vô nghĩa, vì số dịch vụmà một ngân hàng cung cấp
không thể bằng 0 và số khách hàng cũng không thể nhận giá trịâm.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=101 | PAGE_RAW=101 -->
# [TITLE] Ý NGHĨA CỦA HỆSỐCHẶN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.6 Tính đủcủa mô hình hồi quy

## [CONTENT]
- Như vậy, hệ số chặn có ý nghĩa như đã trình bày ở trên chỉkhi biến độ c lập có nhận giá trị0.

- Trong phân tích hồi quy, ta không quan tâm nhiều đến ý nghĩa của hệ số chặn mà quan tâm chủ

yếu đến hệ số góc.

- Tuy hệ số chặn không có ý nghĩa thực tếtrong các mô hình trên, nhưng việc đưa nó vào mô hình

lại là cần thiết về mặt kỹthuật với các lý do sau: (1) Giúp xác định đúng bản chất của mối quan
hệgiữa biến độ c lập và biến phụthuộc: nếu không có hệ số này thì kỳ vọng của biến phụthuộc tỷ
lệvới biến độ c lập, điều này hiếm xảy ra trong thực tế. (2) Nó giúp làm giảm nhẹmức độ chặt
của Giả thiết 1(2). (3) Nó đảm bảo cho ý nghĩa của hệ số xác định.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=102 | PAGE_RAW=102 -->
# [TITLE] HỒI QUY TRÊN CÁC PHÉP BIẾN ĐỔI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.7 Hồi quy trên các phép biến đổi

## [CONTENT]
- Thỉnh thoảng chúng ta thấy rằng mô hình hồi quy đường thẳng Y = \beta_0 + \beta_1x + \varepsilon không phù hợp

vì hàm hồi quy thực sựlà phi tuyến tính.

- Đôi khi phi tuyến tính được xác định trực quan từ biểu đồphân tán và đôi khi, do kinh nghiệm

trước đó hoặc lý thuyết cơ bản, chúng ta biết trước rằng mô hình là phi tuyến tính. Trong một số
trường hợp, biểu đồphân tán sẽ thể hiện mối quan hệphi tuyến tính rõ ràng giữa Y và x.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=103 | PAGE_RAW=103 -->
# [TITLE] HỒI QUY TRÊN CÁC PHÉP BIẾN ĐỔI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.7 Hồi quy trên các phép biến đổi

## [CONTENT]
Ví dụ14

Một nhà phân phối rượu đã tiến hành một cuộc nghiên cứu về mối quan hệgiữa giá cả và nhu cầu
bằng cách sử dụng một loại rượu thường được bán với giá 10 USD một chai. Nhà phân phối ấy đã
bán loại rượu này ở10 khu vực tiếp thịkhác nhau trong khoảng thời gian 12 tháng, sử dụng năm
mức giá khác nhau từ10 USD đến 14 USD. Dữliệu được đưa ra trong bảng sau:

Nhu cầu (x_i)
23
21
19
18
15
17
19
20
25
24

Giá bán (y_i)
10
10
11
11
12
12
13
13
14
14

Mười điểm dữliệu {(x_i, y_i), i = 1, \dots , 10} được vẽtrong Hình 14. Nhận thấy rằng: khi giá tăng từ
10 USD đến 12 USD, lượng cầu giảm; tuy nhiên, khi giá tiếp tục tăng, từ12 USD lên 14 USD, nhu
cầu bắt đầu tăng lên.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=104 | PAGE_RAW=104 -->
# [TITLE] HỒI QUY TRÊN CÁC PHÉP BIẾN ĐỔI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.7 Hồi quy trên các phép biến đổi

## [CONTENT]
Dữliệu cho thấy một mô hình cong với mối quan hệthay đổi khi giá thay đổi. Ta giải thích thếnào
về mối quan hệnày? Có thể, giá tăng là một tín hiệu về chất lượng tăng lên đối với người tiêu dùng,
điều này làm tăng nhu cầu khi chi phí vượt quá 12 USD. Ta cũng có thể nghĩ đến những lý do khác,
hoặc có thể là một số biến số khác, chẳng hạn như thu nhập của những người trong khu vực tiếp thị,
có thể gây ra sựthay đổi.

x

y

23

21

19

15

17

19

25

10
11
12
13
14

Hình 14: Biểu đồphân tán của dữliệu trong Ví dụ14

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=105 | PAGE_RAW=105 -->
# [TITLE] HỒI QUY TRÊN CÁC PHÉP BIẾN ĐỔI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.7 Hồi quy trên các phép biến đổi

## [CONTENT]
Trong một số tình huống này, hàm phi tuyến tính có thể được biểu thịdưới dạng đường thẳng bằng
cách sử dụng phép biến đổi phù hợp. Các mô hình phi tuyến tính như vậy được gọi là tuyến tính nội tại.

(1) Ta xét một ví dụvềmô hình phi tuyến tính có bản chất tuyến tính sau:

Y = \beta_0e\beta_1x\varepsilon.

- Đây là một hàm mũ. Hàm này có bản chất tuyến tính, vì nó có thể được chuyển đổi thành

phương trình đường thẳng bằng phép biến đổi lôgarit

ln Y = ln \beta_0 + \beta_1x + ln \varepsilon.

- Phép biến đổi này yêu cầu các số hạng sai số ngẫu nhiên đã biến đổi ln \varepsilon có phân phối chuẩn và

độ c lập với trung bình 0 và phương sai \sigma^2.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=106 | PAGE_RAW=106 -->
# [TITLE] HỒI QUY TRÊN CÁC PHÉP BIẾN ĐỔI

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.7 Hồi quy trên các phép biến đổi

## [CONTENT]
(2) Một hàm tuyến tính nội tại khác là

Y = \beta_0 + \beta_1

 1

x

+ \varepsilon.

- Bằng cách sử dụng phép biến đổi nghịch đảo z = 1/x, mô hình được tuyến tính hóa thành

Y = \beta_0 + \beta_1z + \varepsilon.

(3) Đôi khi có thể sử dụng một số phép biến đổi cùng nhau để tuyến tính hóa một hàm. Ví dụ, xét

hàm

Y =
1
exp(\beta_0 + \beta_1x + \varepsilon).

- Đặt Y ∗= 1/Y , ta có dạng tuyến tính hóa

ln Y ∗= \beta_0 + \beta_1z + \varepsilon.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=107 | PAGE_RAW=107 -->
# [TITLE] TÓM TẮT MÔ HÌNH HỒI QUY TUYẾN TÍNH ĐƠN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.7 Hồi quy trên các phép biến đổi

## [CONTENT]
- Mô hình hồi quy tuyến tính

1
Khi dữliệu thể hiện mối quan hệtuyến tính, mô hình thích hợp là y = \beta_0 + \beta_1x + \varepsilon.

2
Sai số của mô hình \varepsilon ∼Nid(0, \sigma^2).

- Phương pháp bình phương cực tiểu

1
Các ước lượng \hat{\beta}_0 và \hat{\beta}_1 cho \beta_0 và \beta_1, được chọn để cực tiểu tổng bình phương các độ lệch
với đường hồi quy $$\hat{y} = \hat{eta}_0 + \hat{eta}_1 x$$.

2
Các ước lượng bình phương cực tiểu \hat{\beta}_1 = Sxy/Sxx và \hat{\beta}_0 = y −\hat{\beta}_1x.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=108 | PAGE_RAW=108 -->
# [TITLE] TÓM TẮT MÔ HÌNH HỒI QUY TUYẾN TÍNH ĐƠN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.7 Hồi quy trên các phép biến đổi

## [CONTENT]
- Phân tích phương sai

1
SST = SSR + SSE, ở đây SSR = (Sxy)2/Sxx

2
Ước lượng tốt nhất của phương sai \sigma^2 là MSE = SSE/(n −2).

- Kiểm định, ước lượng và dựđoán

### [FORMULA]
1
Kiểm định giả thuyết về ý nghĩa của hồi quy tuyến tính H0 : \beta_1 = 0 có thể được thực hiện
bằng cách sử dụng một trong hai tiêu chuẩn kiểm định

T0 =
B1
S/√Sxx

hoặc F0 = MSR

MSE

.

2
Mức độ của mối quan hệgiữa x và y có thể được đo bằng cách sử dụng

R^2 = SSR

SST

.

Nếu R^2 càng gần bằng 1 thì mối quan hệcàng chặt chẽ.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=109 | PAGE_RAW=109 -->
# [TITLE] 4.2 TƯƠNG QUAN

## [METADATA]
- **Section:** 4.1 Hồi quy tuyến tính đơn
- **Subsection:** 4.1.7 Hồi quy trên các phép biến đổi

## [CONTENT]
- Hệsốtương quan

- Kiểm định giả thuyết về hệ số tương quan

- Khoảng tin cậy cho hệ số tương quan

- Tương quan và nhân quả

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=110 | PAGE_RAW=110 -->
# [TITLE] NỘI DUNG

## [METADATA]
- **Section:** 4.2 Tương quan

## [CONTENT]
1
4.1 Hồi quy tuyến tính đơn
4.1.1 Mô hình hồi quy tuyến tính đơn biến
4.1.2 Phương pháp bình phương nhỏnhất
4.1.3 Tính chất của ước lượng bình phương nhỏnhất
4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính
4.1.5 Khoảng tin cậy trong hồi quy tuyến tính
4.1.6 Tính đủcủa mô hình hồi quy
4.1.7 Hồi quy trên các phép biến đổi
2
4.2 Tương quan
4.2.1 Hệsốtương quan
4.2.2 Kiểm định giả thuyết về hệ số tương quan
4.2.3 Khoảng tin cậy cho hệ số tương quan
4.2.4 Tương quan và nhân quả
3
4.3 Hồi quy tuyến tính bộ i
4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i
4.3.2 Phương pháp ước lượng bình phương nhỏnhất
4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i
4.3.4 Tính chất của ước lượng bình phương cực tiểu

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=111 | PAGE_RAW=111 -->
# [TITLE] TƯƠNG QUAN

## [METADATA]
- **Section:** 4.2 Tương quan

## [CONTENT]
- Trong quá trình phát triển phân tích hồi quy, chúng ta đã giả thiết rằng biến hồi quy x là một

biến biến vật lý hoặc khoa họ c nhưng không phải là một biến ngẫu nhiên.

- Trên thực tế, trong bối cả nh này, x thường được gọi là một biến toán họ c, trong quá trình lấy

mẫu, được đo với sai số không đáng kể.

- Trong nhiều ứng dụng của phân tích hồi quy liên quan đến các tình huống, trong đó, cả X và Y

đều là các biến ngẫu nhiên.

- Trong những tình huống này, chúng ta thường giả thiết rằng các quan sát

{(X_i, Y_i), i = 1, \dots , n}

là các biến ngẫu nhiên có phân phối xác suất đồng thời thu được từ hàm mật độ xác suất đồng
thời f X,Y (x, y) hoặc hàm xác suất đồng thời PX,Y (x, y).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=112 | PAGE_RAW=112 -->
# [TITLE] TƯƠNG QUAN

## [METADATA]
- **Section:** 4.2 Tương quan

## [CONTENT]
- Ví dụ, giả sử ta muốn phát triển một mô hình hồi quy liên hệgiữa cường độ cắt của mối hàn

điểm với đường kính mối hàn.

- Trong ví dụnày, đường kính mối hàn không thể được kiểm soát.

- Ta sẽ chọn ngẫu nhiên n mối hàn điểm và quan sát đường kính (X_i) và cường độ cắt (Y_i) cho

mỗi mối hàn.

- Do đó, (X_i, Y_i) là các biến ngẫu nhiên có phân phối xác suất đồng thời.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=113 | PAGE_RAW=113 -->
# [TITLE] PHÂN TÍCH TƯƠNG QUAN

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
- Mục này chúng ta sẽ xem xét bài toán đo lường mối quan hệgiữa hai biến X và Y .

- Ví dụ: nếu X biểu thịtuổi của một chiếc ô tô đã qua sử dụng và Y biểu thịgiá bán lẻcủa chiếc ô

tô đó, thì chúng ta sẽ mong đợi các giá trịlớn của X tương ứng với các giá trịnhỏcủa Y và các
giá trịnhỏcủa X tương ứng với các giá trịlớn của Y .

- Phân tích tương quan đo lường mức độ của các mối quan hệnhư vậy giữa hai biến bằng một con

số được gọi là hệ số tương quan.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=114 | PAGE_RAW=114 -->
# [TITLE] HỆSỐTƯƠNG QUAN LÝ THUYẾT

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
- Về mặt lý thuyết, ta giả thiết rằng phân phối xác suất đồng thời của (X_i, Y_i) là phân phối chuẩn

hai chiều và \muY và \sigma^2

Y là giá trịtrung bình và phương sai của Y , \muX và \sigma^2

X là giá trịtrung bình
và phương sai của X và ρ là hệ số tương quan giữa Y và X.

- Hệsốtương quan được xác định bởi

ρ = cov(X, Y )

\sigmaX\sigmaY

.
(37)

- Phân phối xác suất có điều kiện của Y với điều kiện X = x là

f Y |x(y) =
1
\sigmaY |x

√

2π exp
n

−1

2

hy −\beta_0 −\beta_1x

\sigmaY |x

2io

, −∞< x, y < +∞,
(38)

ở đây

### [FORMULA]
\beta_0 = \muY −\muXρ \sigmaY

\sigmaX

### [FORMULA]
và \beta_1 = \sigmaY

\sigmaX

ρ.
(39)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=115 | PAGE_RAW=115 -->
# [TITLE] HỆSỐTƯƠNG QUAN LÝ THUYẾT

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
- Phương sai của phân phối xác suất có điều kiện này là

\sigma^2

### [FORMULA]
Y |x = \sigma^2

Y (1 −ρ)2.
(40)

- Do đó, phân phối xác suất có điều kiện của Y với điều kiện X = x là phân phối chuẩn với kỳ vọng

\muY |x = \beta_0 + \beta_1x
(41)

và phương sai \sigma^2

Y |x.

- Như vậy, giá trịtrung bình của phân phối xác suất có điều kiện của Y với điều kiện X = x là một

mô hình hồi quy tuyến tính đơn biến.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=116 | PAGE_RAW=116 -->
# [TITLE] HỆSỐTƯƠNG QUAN LÝ THUYẾT

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
- Từ(39), suy ra ρ2 = 1 −\sigma^2

\sigma^2

Y = \beta2

1
\sigma^2

X
\sigma^2

Y .

- Hằng sốρ trong mô hình này được gọi là hệ số tương quan tổng thể hay hệ số tương quan lý

tuyết và đóng vai trò chính trong nhiều bài toán phân tích dữliệu hai biến.

- Trên thực tế, đường thẳng được cho bởi \muY |x = \beta_0 + \beta_1x vẫn được gọi là đường hồi quy như mục

trước và các ước lượng của \beta_0 và \beta_1 giống hệt với các ước lượng được đưa ra trong mục trước.

- Phương pháp hợp lý cực đại có thể được sử dụng để ước lượng các tham số\beta_0 và \beta_1. Có thể thấy

rằng các ước lượng hợp lý cực đại của các tham số đó là

\hat{\beta}_0 = Y −\hat{\beta}_1X
(42)

và

\hat{\beta}_1 = SXY

SXX

.
(43)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=117 | PAGE_RAW=117 -->
# [TITLE] HỆSỐTƯƠNG QUAN LÝ THUYẾT

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
- Ta thấy, có một mối quan hệgiữa hệ số tương quan ρ và độ dốc \beta_1. Từ phương trình thứ hai

trong (39), chúng ta thấy rằng nếu ρ = 0, thì \beta_1 = 0, điều này ngụý rằng không có hồi quy tuyến
tính của Y trên X. Nghĩa là, đường hồi quy nằm ngang và thông tin về X không giúp chúng ta
trong việc dựđoán Y .

- Vì \sigma^2

Y \ge\sigma^2, nên ρ2 \le1 và do đó −1 \leρ \le1. Các giá trịρ = ±1 chỉxảy ra khi \sigma^2 = 0, trong
trường hợp đó, chúng ta có mối quan hệtuyến tính hoàn hảo giữa hai biến.

- Do đó, giá trịρ bằng +1 ngụý mối quan hệtuyến tính hoàn hảo với độ dốc dương, trong khi giá

trịρ bằng −1 là kết quả của mối quan hệtuyến tính hoàn hảo với độ dốc âm.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=118 | PAGE_RAW=118 -->
# [TITLE] HỆSỐTƯƠNG QUAN LÝ THUYẾT

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
### [PROPERTY] Tính chất 1

(1) ρ là một số nằm trong [−1; 1], nó đo lường mức độ tương quan tuyến tính giữa hai biến X và

Y .

(2) Nếu ρ = 0 thì giữa X và Y không có sựtương quan tuyến tính hoặc có mối tương quan nhưng

không phải là tương quan tuyến tính.

(3) Nếu |ρ| = 1 thì Y là một hàm tuyến tính của X. Giá trịtuyệt đối của ρ càng gần 1 thì mức

độ tương quan tuyến tính giữa X và Y càng cao. Giá trịtuyệt đối của ρ càng bé thì mức độ
tương quan tuyến tính giữa X và Y càng thấp.

(3) Hai biến X và Y được gọi là có tương quan thuận nếu ρ > 0 và được gọi là có tương quan

nghịch nếu ρ < 0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=119 | PAGE_RAW=119 -->
# [TITLE] HỆSỐTƯƠNG QUAN LÝ THUYẾT

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
- Hệsốtương quan ρ được gọi là hệ số tương quan lý thuyết. Muốn tính được ρ ta cần biết được

toàn bộ dữliệu của tổng thể tức là toàn bộ các giá trịcó thể có của (X, Y ). Vì vậy, ta cũng sẽ có
bài toán ước lượng bằng khoảng tin cậy và kiểm định hệ số tương quan lý thuyết ρ căn cứtrên
một mẫu quan sát được.

- Chú ý rằng các ước lượng của hệ số chặn và hệ số góc trong các phương trình (42) và (43) giống

hệt với các ước lượng được đưa ra theo phương pháp bình phương nhỏnhất trong trường hợp X
được coi là một biến toán họ c. Nghĩa là, mô hình hồi quy với Y và X có cùng phân phối chuẩn
tương đương với mô hình với X được coi là một biến toán họ c. Điều này xảy ra vì các biến ngẫu
nhiên Y với điều kiện X = x là độ c lập và có phân phối chuẩn với trung bình \beta_0 + \beta_1x và phương
sai không đổi. Những kết quả này cũng sẽ đúng đối với bất kỳ phân phối xác suất đồng thời nào
của Y và X sao cho phân phối xác suất có điều kiện của Y với điều kiện X là phân phối chuẩn.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=120 | PAGE_RAW=120 -->
# [TITLE] HỆSỐTƯƠNG QUAN MẪU

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
### [DEFINITION] Định nghĩa 3 (Hệsốtương quan mẫu)

Ước lượng của ρ là hệ số tương quan mẫu

RX,Y =
SXY

SXXSST

(44)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=121 | PAGE_RAW=121 -->
# [TITLE] HỆSỐTƯƠNG QUAN MẪU

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
- Chú ý rằng

\hat{\beta}_1 =

 SST

SXX

RX,Y
(45)

vì vậy độ dốc chỉlà hệ số tương quan mẫu RX,Y nhân với một hệ số tỷ lệlà căn bậc hai của “độ
phân tán” của các giá trị Y chia cho “độ phân tán” của các giá trị X. Do đó, \hat{\beta}_1 và RX,Y có liên
quan chặt chẽ, mặc dù chúng cung cấp thông tin hơi khác nhau.

- Hệsốtương quan mẫu RX,Y đo lường mối liên hệtuyến tính giữa Y và X, trong khi \hat{\beta}_1 đo lường

sựthay đổi dựđoán trong giá trịtrung bình của Y đối với một đơn vịthay đổi trong X.

- Từ phương trình (45), ta cũng có thể viết,

R^2

X,Y = \hat{\beta}2

1
SXX

SST

=

\hat{\beta}_1SXY

SST

= SSR

SST

.

- Đây chính là hệ số xác định, nghĩa là, hệ số xác định R^2 chỉlà bình phương của hệ số tương quan

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=122 | PAGE_RAW=122 -->
# [TITLE] HỆSỐTƯƠNG QUAN MẪU

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
- Khi có một mẫu quan sát {(x_i, y_i) | i = 1, \dots , n} thì giá trịquan sát của RX,Y là

r =

Pn

i=1

(x_i - \bar{x})

(y_i - \bar{y})

qPn

i=1

(x_i - \bar{x})

2 Pn

i=1

(y_i - \bar{y})

2 =
Sxy
√SxxSST

(46)

và cũng được gọi là hệ số tương quan mẫu, trong đó, Sxx, Sxy và SST được xác định như trong
(10), (11) và (20).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=123 | PAGE_RAW=123 -->
# [TITLE] HỆSỐTƯƠNG QUAN MẪU

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
- Cũng giống như ρ, hệ số tương quan mẫu r là độ đo mức quan hệcũng như chiều hướng của

quan hệgiữa các giá trịxi và y_i, i = 1, 2, \dots , n.

- Nếu |r| = 1 thì biểu đồphân tán sẽ tập trung trên một đường thẳng.

- Nếu r > 0 thì đa số các giá trịlớn của y_i ứng với các giá trịlớn của x_i và ngược lại; ta có tương

quan dương hay tỷ lệthuận.

- Nếu r < 0 ta có tương quan âm và quan hệvới khuynh hướng tỷ lệnghịch.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=124 | PAGE_RAW=124 -->
# [TITLE] HỆSỐTƯƠNG QUAN MẪU

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
### [PROPERTY] Tính chất 2

(1) −1 \ler \le1.

(2) −1 \ler \le0, tương quan âm. Nếu r càng gần −1 thì mối quan hệtuyến tính nghịch giữa X và

Y càng mạnh.

(3) 0 \ler \le1, tương quan dương. Nếu r càng gần 1 thì mối quan hệtuyến tính thuận giữa X và

Y càng mạnh.

(4) r càng gần 0 thì quan hệtuyến tính càng yếu.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=125 | PAGE_RAW=125 -->
# [TITLE] HỆSỐTƯƠNG QUAN MẪU

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.1 Hệsốtương quan

## [CONTENT]
- Chú ý rằng, trong thực tế, do sai số quan sát, đo đạc hoặc tính toán mà r rất khó bằng ±1 (hoặc

bằng 0).

- Do đó, trong thực hành nếu |r| > 0, 76 ta có thể coi mối quan hệdạng tuyến tính (xấp xỉtuyến

tính) giữa hai biến đang xét.

- Bảng sau đây cho ta một xếp hạng sựtương quan căn cứtrên giá trịcủa r.

|r|
Tương quan

0, 00
Không tương quan
[0, 01; 0, 10]
Tương quan rất yếu
[0, 11; 0, 25]
Tương quan yếu đến trung bình
[0, 26; 0, 50]
Tương quan trung bình đến mạnh
[0, 51; 0, 75]
Tương quan mạnh
[0, 76; 0, 85]
Tương quan rất mạnh
> 0, 85
Tương quan hầu như hoàn hảo

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=126 | PAGE_RAW=126 -->
# [TITLE] CẶP GIẢ THUYẾT H0 : ρ = 0; H1 : ρ\neq 0

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.2 Kiểm định giả thuyết về hệ số tương quan

## [CONTENT]
Trong mục này ta xét bài toán kiểm định giả thuyết “liệu hai biến X và Y có tương quan tuyến tính
hay không?” Khi đó, cặp giả thuyết cần kiểm định là

### [FORMULA]
H0 : ρ = 0 (X và Y không có tương quan tuyến tính);

### [FORMULA]
H1 : ρ\neq 0 (X và Y có tương quan tuyến tính).

(47)

Việc xây dựng quy tắc kiểm định dựa trên định lý sau đây.

### [THEOREM] Định lý 9

### [FORMULA]
Giả sử(X, Y ) có phân phối chuẩn hai chiều. Khi đó, nếu giả thuyết H0 : ρ = 0 là đúng thì thống kê

T0 = RX,Y

√n −2
q

1 −R^2
X,Y

(48)

có phân phối t với n −2 bậc tựdo.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=127 | PAGE_RAW=127 -->
# [TITLE] CẶP GIẢ THUYẾT H0 : ρ = 0; H1 : ρ\neq 0

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.2 Kiểm định giả thuyết về hệ số tương quan

## [CONTENT]
(1) Đưa ra cặp giả thuyết cần kiểm định

### [FORMULA]
- H0 : ρ = 0; H1 : ρ = 0.

### [FORMULA]
- H0 : ρ = 0; H1 : ρ > 0.

### [FORMULA]
- H0 : ρ = 0; H1 : ρ < 0.

### [FORMULA]
(2) Chọn tiêu chuẩn kiểm định như trong (48). Nếu giả thuyết H0 : ρ = 0 là đúng và nếu giả thiết

trong Định lý 9 được thỏa mãn thì T0 ∼t(n −2).

(3) Lập mẫu cụ thể{(x_i, y_i) | i = 1, \dots , n}, tính giá trịquan sát của tiêu chuẩn kiểm định

t0 = r√n −2
√

1 −r2 ,
(49)

ở đây r là giá trịquan sát của RX,Y được xác định bởi (46).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=128 | PAGE_RAW=128 -->
# [TITLE] CẶP GIẢ THUYẾT H0 : ρ = 0; H1 : ρ\neq 0

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.2 Kiểm định giả thuyết về hệ số tương quan

## [CONTENT]
(4) Tìm miền bác bỏgiả thuyết H0:

H0
H1
W\alpha
ρ = 0
ρ\neq 0
{t0 | |t0| > t\alpha/2,n−2}
ρ = 0
ρ > 0
{t0 | t0 > t\alpha,n−2}
ρ = 0
ρ < 0
{t0 | t0 < −t\alpha,n−2}

trong đó t\alpha/2,n−2 và t\alpha,n−2 được xác định từ bảng giá trịtới hạn của phân phối t.

(5) Xét xem t0 có thuộc W\alpha hay không để kết luận.

- Nếu t0 ∈W\alpha thì bác bỏgiả thuyết H0.

- Nếu t0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=129 | PAGE_RAW=129 -->
# [TITLE] CẶP GIẢ THUYẾT H0 : ρ = 0; H1 : ρ\neq 0

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.2 Kiểm định giả thuyết về hệ số tương quan

## [CONTENT]
Ví dụ15

Giả sử X và Y là biến ngẫu nhiên chỉđiểm kiểm tra giữa kỳ và điểm thi hết môn Suy luận thống
kê với dữliệu quan sát cho ở Ví dụ1.

(a) Tính hệ số tương quan mẫu r.

(b) Kiểm định giả thuyết “Điểm kiểm tra quá trình không có tương quan với điểm thi hết môn

Suy luận thống kê của sinh viên” với mức ý nghĩa 5%. Giả thiết điểm thi/kiểm tra là biến
ngẫu nhiên có phân phối chuẩn.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=130 | PAGE_RAW=130 -->
# [TITLE] CẶP GIẢ THUYẾT H0 : ρ = 0; H1 : ρ\neq 0

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.2 Kiểm định giả thuyết về hệ số tương quan

## [CONTENT]
Lời giải. Gọi (x_i, y_i), i = 1, \dots , 10 là giá trịquan sát của (X, Y ).

(a) Từ kết quả trong Bảng 2, suy ra

Sxy = 36854 −460 × 760

10
= 1894; Sxx = 23634 −(460)2

10
= 2474;

SSt = 59816 −(760)2

10
= 2056.

Suy ra, hệ số tương quan mẫu theo (49) là

r =
1894
√2474 × 2056 ≈0, 8398.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=131 | PAGE_RAW=131 -->
# [TITLE] CẶP GIẢ THUYẾT H0 : ρ = 0; H1 : ρ\neq 0

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.2 Kiểm định giả thuyết về hệ số tương quan

## [CONTENT]
(b) Đây là bài toán kiểm định giả thuyết về hệ số tương quan của tổng thể. Ta tiến hành như sau.

### [FORMULA]
(1) Cặp giả thuyết cần kiểm định là H0 : ρ = 0, H1 : ρ\neq 0.

(2) Chọn tiêu chuẩn kiểm định T0 trong (48). Nếu giả thuyết H0 là đúng, thì T0 ∼t(n −2).

(3) Tính giá trịquan sát của tiêu chuẩn kiểm định theo (49):

t0 = 0, 8398 × √10 −2
p

1 −(0, 8389)2
= 4, 3594.

(4) Với \alpha = 5%, thì t0,025;8 = 2, 306, suy ra miền bác bỏgiả thuyết H0 là

(−∞; −2, 306) ∪(2, 306; +∞).

(5) Vì t0 = 4, 3594 ∈W\alpha nên bác bỏgiả thuyết H0, tức là có sựtương quan giữa điểm kiểm tra quá

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=132 | PAGE_RAW=132 -->
# [TITLE] CẶP GIẢ THUYẾT H0 : ρ = ρ0; H1 : ρ\neq ρ0, ρ0\neq 0

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.2 Kiểm định giả thuyết về hệ số tương quan

## [CONTENT]
- Xét cặp giả thuyết

### [FORMULA]
H0 : ρ = ρ0, H1 : ρ\neq ρ0,
(50)

trong đó, ρ0\neq 0 là một giá trịcho trước.

- Khi n lớn (trong thực hành cho phép vận dụng với n \ge25), thì thống kê

Z = 1

2 ln 1 + RX,Y_1 −RX,Y
(51)

xấp xỉphân phối chuẩn với kỳ vọng và phương sai tương ứng là

\muZ = 1

2 ln 1 + ρ0
1 −ρ0
và \sigma^2

Z =
1
n −3.
(52)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=133 | PAGE_RAW=133 -->
# [TITLE] CẶP GIẢ THUYẾT H0 : ρ = ρ0; H1 : ρ\neq ρ0, ρ0\neq 0

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.2 Kiểm định giả thuyết về hệ số tương quan

## [CONTENT]
- Do đó, để kiểm định cặp giả thuyết (50) chúng ta sử dụng tiêu chuẩn kiểm định

Z0 =
U −U0
p

1/(n −3)
với U = 1

2 ln 1 + RX,Y_1 −RX,Y
và U0 = 1

2 ln 1 + ρ0
1 −ρ0
.
(53)

### [FORMULA]
- Nếu kích thước mẫu lớn (n \ge25) và nếu giả thuyết không H0 : ρ = ρ0 là đúng thì thống kê Z0

xấp xỉphân phối chuẩn tắc N(0; 1).

- Khi đó, miền bác bỏgiả thuyết H0 là

W\alpha = (−∞; −z\alpha/2) ∪(z\alpha/2;+∞)

với z\alpha/2 được xác định từ bảng giá hàm phân phối chuẩn tắc

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=134 | PAGE_RAW=134 -->
# [TITLE] CẶP GIẢ THUYẾT H0 : ρ = ρ0; H1 : ρ\neq ρ0, ρ0\neq 0

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.2 Kiểm định giả thuyết về hệ số tương quan

## [CONTENT]
Ví dụ16

### [FORMULA]
Xét nghiệm máu của 35 người với mỗi người ta ghi tuổi X và Cho l\tilde{s}terol Y của họ. Từ đó ta tính
được hệ số tương quan mẫu r = 0, 8. Hãy kiểm định giả thuyết H0 : ρ = 0, 9 với mức ý nghĩa 5%.

Đây là bài toán kiểm định giả thuyết về hệ số tương quan của tổng thể. Ta tiến hành như sau.

### [FORMULA]
(1) Cặp giả thuyết cần kiểm định là H0 : ρ = 0, 9; H1 : ρ\neq 0, 9.

(2) Chọn tiêu chuẩn kiểm định Z0 cho bởi (53). Vì n = 35 > 25 nên, nếu giả thuyết H0 là đúng thì

Z0 xấp xỉphân phối chuẩn tắc N(0; 1).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=135 | PAGE_RAW=135 -->
# [TITLE] CẶP GIẢ THUYẾT H0 : ρ = ρ0; H1 : ρ\neq ρ0, ρ0\neq 0

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.2 Kiểm định giả thuyết về hệ số tương quan

## [CONTENT]
(3) Tính giá trịquan sát của tiêu chuẩn kiểm định

z0 =
u −u0
p

1/(n −3)
với u = 1

2 ln 1 + r
1 −r và u0 = 1
2 ln 1 + ρ0
1 −ρ0
,

ở đây

u = 1

2 ln 1 + 0, 8
1 −0, 8 = 1, 0986; u0 = 1
2 ln 1 + 0, 9
1 −0, 9 = 1, 4722;

r

1
n −3 =

r

1
32 = 0, 1768.

Suy ra

z0 = 1, 0986 −1, 4722

0, 1768
≈−2, 1131.

(4) Với \alpha = 5%, thì z0,025 = 1, 96, suy ra miền bác bỏgiả thuyết H0 là

(−∞; −1, 96) ∪(1, 96; +∞).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=136 | PAGE_RAW=136 -->
# [TITLE] KHOẢNG TIN CẬY

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.3 Khoảng tin cậy cho hệ số tương quan

## [CONTENT]
Thống kê Z trong (51) xấp xỉphân phối chuẩn với kỳ vọng và phương sai cho trong (52). Phân phối
mẫu này được dùng để xây dựng xấp xỉkhoảng tin cậy 100(1 −\alpha)% cho hệ số tương quan ρ.

### [THEOREM] Định lý 10 (Khoảng tin cậy cho hệ số tương quan)

Nếu (x_i, y_i) là các quan sát của cặp biến ngẫu nhiên (X_i, Y_i), i = 1, \dots , n với n \ge25, thì xấp xỉ
khoảng tin cậy 100(1 −\alpha)% cho ρ được cho bởi

tanh

arc tanh r −
z\alpha/2
√n −3

< ρ < tanh

arc tanh r +
z\alpha/2
√n −3

,
(54)

định từ bảng giá trịphân phối chuẩn.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=137 | PAGE_RAW=137 -->
# [TITLE] KHOẢNG TIN CẬY

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.3 Khoảng tin cậy cho hệ số tương quan

## [CONTENT]
Ví dụ17

Tìm khoảng tin cậy 95% cho hệ số tương quan của hai biến ngẫu nhiên trong Ví dụ15.

Lời giải.

- Sử dụng kết quả của Ví dụ15, ta xây dựng xấp xỉkhoảng tin cậy 95% cho ρ bằng sử dụng Định

lý 10 với arc tanh r = arc tanh 0, 8398 = 1, 2259 ta nhận được

tanh

1, 2259 −
1, 96
√10 −3

< ρ < tanh

1, 2259 +
1, 96
√10 −3

.

- Hay 0, 4503 < ρ < 0, 9612.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=138 | PAGE_RAW=138 -->
# [TITLE] TƯƠNG QUAN VÀ NHÂN QUẢ

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.4 Tương quan và nhân quả

## [CONTENT]
- Khái niệm nhân quả là một khái niệm trung tâm của khoa họ c. Với hai hiện tượng có tương quan

với nhau, cần lý giải xem cái gì là nguyên nhân, cái gì là hậu quả.

- Chẳng hạn, nhiễm vi rút và mắc bệnh cúm là hai hiện tượng có quan hệvới nhau, trong đó nhiễm

vi tút là nguyên nhân còn mắc bệnh cúm là hậu quả.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=139 | PAGE_RAW=139 -->
# [TITLE] TƯƠNG QUAN VÀ NHÂN QUẢ

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.4 Tương quan và nhân quả

## [CONTENT]
- Mối tương quan tuyến tính giữa hai biến X và Y được phát hiện bởi hệ số tương quan chỉlà một

chỉsốtoán họ c.

- Nó có thể không biểu thịmột mối quan hệnhân quả nào giữa hai biến đó.

- Hiện tượng khi biến X tăng (giảm) thì biến Y có xu hướng tăng (giảm) không nhất thiết có nghĩa

một biến là nguyên nhân, biến kia là hậu quả mà có khi chỉvì chúng có liên quan đến một biến
thứ ba nào đó, gọi là biến giấu mặt (lurking variable).

- Sựtăng giảm cùng chiều của hai biến X và Y chỉđơn thuần phản ánh một hiệu ứng chung của

việc gia tăng theo gần như cùng một nhịp của biến giấu mặt.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=140 | PAGE_RAW=140 -->
# [TITLE] TƯƠNG QUAN VÀ NHÂN QUẢ

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.4 Tương quan và nhân quả

## [CONTENT]
Ví dụ18

Tính toán trên các số liệu thống kê ở bang Frorida (Hoa Kỳ) cho thấy biến “Phạm tội” xác định
bởi tỷ lệphạm tội (số vụtội phạm trên 1000 dân) và biến “Trình độ văn hóa” xác định bởi tỷ lệ
dân trên 25 tuổi tốt nghiệp Trung họ c phổthông có hệ số tương quan dương r = 0, 47. Thật vô lý
nếu khẳng định rằng tỷ lệdân cư có họ c vấn cao sẽ kéo theo tỷ lệphạm tội cao. Để giải thích hiện
tượng này ta cần tìm một biến thứ ba đóng vai trò biến bí mật. Biến đó chính là biến “Đô thịhóa”
xác định bởi tỷ lệdân cư của bang số ng ở đô thị. Biến “Đô thịhóa” có hệ số tương quan mạnh
r = 0, 68 với biến “Phạm tội” và có hệ số tương quan rất mạnh r = 0, 79 với biến “Trình độ văn
hóa”. Rất hợp lý khi cho rằng mức độ đô thịhóa cao sẽ dẫn đến trình độ văn hóa cao và mức độ
dô thịhóa cao càng kéo theo tỷ lệtội phạm càng cao. Như vậy, sựtương quan dương giữa “Tội
phạm” và “Trình độ văn hóa” chỉđơn thuần phản ánh một hiệu ứng chung của việc gia tăng của
hai biến này theo biến “Đô thịhóa” gần như cùng một nhịp.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=141 | PAGE_RAW=141 -->
# [TITLE] 4.3 HỒI QUY TUYẾN TÍNH BỘ I

## [METADATA]
- **Section:** 4.2 Tương quan
- **Subsection:** 4.2.4 Tương quan và nhân quả

## [CONTENT]
- Mô hình hồi quy tuyến tính bộ i

- Phương pháp bình phương nhỏnhất

- Phương pháp tiếp cận ma trận cho hồi quy

tuyến tính bộ i

- Kiểm định giả thuyết trong hồi quy tuyến

tính bộ i

- Khoảng tin cậy trong hồi quy tuyến tính bộ i

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=142 | PAGE_RAW=142 -->
# [TITLE] NỘI DUNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i

## [CONTENT]
1
4.1 Hồi quy tuyến tính đơn
4.1.1 Mô hình hồi quy tuyến tính đơn biến
4.1.2 Phương pháp bình phương nhỏnhất
4.1.3 Tính chất của ước lượng bình phương nhỏnhất
4.1.4 Kiểm định giả thuyết trong hồi quy tuyến tính
4.1.5 Khoảng tin cậy trong hồi quy tuyến tính
4.1.6 Tính đủcủa mô hình hồi quy
4.1.7 Hồi quy trên các phép biến đổi
2
4.2 Tương quan
4.2.1 Hệsốtương quan
4.2.2 Kiểm định giả thuyết về hệ số tương quan
4.2.3 Khoảng tin cậy cho hệ số tương quan
4.2.4 Tương quan và nhân quả
3
4.3 Hồi quy tuyến tính bộ i
4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i
4.3.2 Phương pháp ước lượng bình phương nhỏnhất
4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i
4.3.4 Tính chất của ước lượng bình phương cực tiểu

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=143 | PAGE_RAW=143 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
- Mô hình hồi quy tuyến tính đơn trong Mục 4.1 cho phép đánh giá tác độ ng của một biến độ c lập

x lên giá trịtrung bình của biến phụthuộc Y khi Giả thiết 1 được thỏa mãn.

- Tuy nhiên, mô hình hồi quy tuyến tính đơn biến thường vi phạm Giả thiết 1(2), là một giả thiết

quan trọng, làm cho kết quả ước lượng không còn giá trịsử dụng.

- Điều này dẫn đến sựcần thiết của mô hình hồi quy với nhiều biến độ c lập, còn gọi là mô hình hồi

quy bộ i, hay mô hình hồi quy đa biến.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=144 | PAGE_RAW=144 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
Ví dụ19

Trong nhiều bài toán thực tiễn, biến phụthuộc Y , thay vì chỉphụthuộc và được giải thích bởi một
biến giải thích x, thường phụthuộc và được giải thích bởi một số biến giải thích x_1, x_2, \dots , x_k.
Chẳng hạn nếu Y là “giá của một ngôi nhà” thì Y sẽ phụthuộc vào một số yếu tốsau:

1
x_1: “Diện tích xây dựng”.

2
x_2: “Diện tích thửa đất”.

3
x_3: “Số phòng ngủ”.

4
x_4: “Số phòng vệsinh”.

5
x_5: “Vịtrí thửa đất”.

6
x_6: “Giá xây dựng”.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=145 | PAGE_RAW=145 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
- Một số câu hỏi nảy sinh, giống như chúng ta đã làm với hồi quy tuyến tính đơn:

(1) Mô hình phù hợp như thếnào?

(2) Mối quan hệgiữa Y và các biến dựbáo mạnh đến mức nào?

(3) Có giả thiết quan trọng nào bị vi phạm không?

(4) Các ước lượng và dựđoán tốt đến mức nào?

- Phương pháp phân tích hồi quy bộ i gần như luôn được thực hiện bằng chương trình phần mềm

máy tính có thể được sử dụng để trảlời những câu hỏi này.

- Mục này ta giới thiệu ngắn gọn về phân tích hồi quy bộ i và nhiệm vụkhó khăn là chọn đúng mô

hình cho một ứng dụng thực tế.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=146 | PAGE_RAW=146 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
Ví dụ20

Giả sử tuổi thọhiệu quả của một dụng cụ cắt phụthuộc vào tốc độ cắt và góc dụng cụ. Một mô
hình hồi quy bộ i có thể mô tảmối quan hệnày là

Y = \beta_0 + \beta_1x1 + \beta2x2 + \varepsilon
(55)

trong đó Y biểu diễn tuổi thọdụng cụ, x_1 biểu thịtốc độ cắt, x_2 biểu thịgóc dụng cụ và \varepsilon là một
sai số ngẫu nhiên.

- Đây là một mô hình hồi quy tuyến tính bộ i với hai biến hồi quy.

- Thuật ngữtuyến tính được sử dụng vì phương trình (55) là một hàm tuyến tính của các tham số

chưa biết \beta_0, \beta_1 và \beta2.

- Mô hình hồi quy trong phương trình (55) mô tảmột mặt phẳng trong không gian ba chiều của Y ,

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=147 | PAGE_RAW=147 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
- Hình 15 bên phải cho thấy mặt phẳng này cho mô hình hồi quy

### [FORMULA]
E(Y |x_1, x_2) = 50 + 10x1 + 7x2,
(56)

### [FORMULA]
trong đó ta đã giả thiết rằng kỳ vọng của sai số ngẫu nhiên là 0; tức là E(\varepsilon) = 0.

0
2
4
6
8
10 0
2
4
6
8
10

40

80

120

160

200

x_1

x_2

### [FORMULA]
E(Y )

200

150
150

100
100

0
2
4
6
8
10
0

2

4

6

8

10

x_1

x_2

Hình 15: Mặt phẳng hồi quy cho Ví dụ20

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=148 | PAGE_RAW=148 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
- Tham số\beta_0 là hệ số chặn, \beta_1 và \beta2 là hệ số góc của mặt phẳng.

- Đôi khi ta gọi \beta_1 và \beta2 là các hệ số hồi quy riêng, vì \beta_1 đo lường sựthay đổi kỳ vọng trong Y

trên mỗi đơn vịthay đổi trong x_1 khi x_2 được giữkhông đổi và \beta2 đo lường sựthay đổi kỳ vọng
trong Y trên mỗi đơn vịthay đổi trong x_2 khi x_1 được giữkhông đổi.

- Hình 15 bên phải cho thấy một biểu đồđường đồng mức của mô hình hồi quy, tức là các đường

### [FORMULA]
có hằng số E(Y ) dưới dạng hàm của x_1 và x_2. Lưu ý rằng các đường đồng mức trong biểu đồ
này là các đường thẳng.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=149 | PAGE_RAW=149 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
(1) Trong trường hợp tổng quát, biến phụthuộc hoặc phản hồi Y có thể liên quan đến k biến độ c lập

hoặc biến hồi quy, ký hiệu là x_1, x_2, \dots , x_k.

- Mô hình hồi quy tuyến tính cổđiển khẳng định rằng Y phụthuộc tuyến tính vào x_j,

j = 1, 2, \dots , k, nghĩa là Y là một biểu thứ c bậc nhất của (x_1, x_2, \dots , x_k) và sai số ngẫu nhiên \varepsilon.

- Ta có thể mởrộng mô hình tuyến tính (2) thành

Y = \beta_0 +

k
X

j=1

\betajxj + \varepsilon,
(57)

trong đó, \beta_0 là hệ số chặn, \beta_1, \dots , \betak là các hệ số góc chưa biết và được gọi chung là hệ số hồi
quy, \varepsilon là sai số ngẫu nhiên.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=150 | PAGE_RAW=150 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
- Mô hình này mô tảmột siêu phẳng trong không gian k-chiều của các biến hồi quy {x_j}.

- Các tham số\betaj, j = 1, \dots , n, biểu thịsựthay đổi dựkiến trong phản hồi Y trên mỗi đơn vịthay

đổi trong x_j khi tất cả các biến hồi quy còn lại x_i, i\neq j, được giữkhông đổi.

- Do đó trong mô hình hồi quy bộ i, các hệ số góc còn gọi là các hệ số hồi quy riêng.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=151 | PAGE_RAW=151 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
(2) Các mô hình có cấu trúc phức tạp hơn phương trình (57) vẫn có thể được phân tích bằng các kỹ

thuật hồi quy tuyến tính bộ i.

- Ví dụ, xét mô hình đa thứ c bậc ba một biến hồi quy

Y = \beta_0 + \beta_1x + \beta2x2 + \beta3x3 + \varepsilon.
(58)

- Nếu đặt x_1 = x, x_2 = x_2, x_3 = x_3, thì (58) được viết lại thành

Y = \beta_0 + \beta_1x1 + \beta2x2 + \beta3x3 + \varepsilon.
(59)

- Đây là mô hình hồi quy tuyến tính bộ i với ba biến hồi quy x_1, x_2, x_3.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=152 | PAGE_RAW=152 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
(3) Các mô hình bao gồm các hiệu ứng tương tác cũng có thể được phân tích bằng các phương pháp

hồi quy tuyến tính bộ i.

- Tương tác giữa hai biến có thể được biểu diễn bằng một thuật ngữtích chéo trong mô hình,

chẳng hạn như

Y = \beta_0 + \beta_1x1 + \beta2x2 + \beta_12x1x2 + \varepsilon.
(60)

- Nếu đặt x_3 = x1x2 và \beta3 = \beta_12, thì (60) được viết lại thành

Y = \beta_0 + \beta_1x1 + \beta2x2 + \beta3x3 + \varepsilon

và đây cũng là một mô hình hồi quy tuyến tính bộ i.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=153 | PAGE_RAW=153 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
- Hình 16 cho ta đồthịba chiều của mô hình

hồi quy

### [FORMULA]
E(Y |x_1, x_2) = 50 + 9x1 + 7x2 + 5x1x2

và đồthịđường đồng mức hai chiều tương
ứng.

- Lưu ý rằng, mặc dù mô hình này là mô hình

hồi quy tuyến tính, nhưng hình dạng của bề
mặt do mô hình tạo ra không phải là tuyến
tính.

- Nhìn chung, bất kỳ mô hình hồi quy nào

tuyến tính về tham số(các \beta) đều là mô

hình hồi quy tuyến tính, bất kểhình dạng
của bềmặt mà nó tạo ra.

0
2
4
6
8
10 0
2
4
6
8
10

0

200

400

600

x_1

x_2

### [FORMULA]
E(Y )

600

400

400

200

200

200

2
4
6
8
10

2

4

6

8

10

x_1

x_2

Hình 16: Mặt phẳng hồi quy cho Ví dụ20

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=154 | PAGE_RAW=154 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
- Hình 16 cung cấp một cách diễn giải đồhọa hay về tương tác.

- Nhìn chung, tương tác ngụý rằng hiệu ứng tạo ra bởi việc thay đổi một biến (ví dụx1) phụthuộc

vào mức độ của biến khác (x_2).

- Ví dụ, Hình 16 cho thấy việc thay đổi x_1 từ2 thành 8 tạo ra sựthay đổi nhỏhơn nhiều trong

### [FORMULA]
E(Y ) khi x_2 = 2 so với khi x_2 = 10.

- Hiệu ứng tương tác xảy ra thường xuyên trong nghiên cứu và phân tích các hệthống trong thực

tếvà các phương pháp hồi quy là một trong những kỹthuật mà chúng ta có thể sử dụng để mô
tảchúng.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=155 | PAGE_RAW=155 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
- Xét mô hình bậc hai với tương tác

Y = \beta_0 + \beta_1x1 + \beta2x2 + \beta_11x2

1
+ \beta22x2

2 + \beta_12x1x2 + \varepsilon,
(61)

- Nếu x_3 = x_2

1, x_4 = x_2
2, x_5 = x1x2, \beta3 = \beta_11,
\beta4 = \beta22 và \beta5 = \beta_12, thì (61) được viết lại
thành

Y = \beta_0 + \beta_1x1 + \beta2x2 + \beta3x3 + \beta4x4

+ \beta5x5 + \varepsilon.

- Hình 17 biểu thịđồthịba chiều và đồthị

đường đồng mức tương ứng cho

### [FORMULA]
E(Y ) = 800+9x1+7x2−8x2

1−5x2
2+3x1x2.

0
2
4
6
8
10 0
2
4
6
8
10
0

200

400

600

800

x_1

x_2

### [FORMULA]
E(Y )

800

600

600

400

400

400

200

200

0

0
2
4
6
8
10
0

2

4

6

8

10

x_1

x_2

Hình 17: Mặt phẳng hồi quy cho Ví dụ20

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=156 | PAGE_RAW=156 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
- Ta biết rằng, dù có đưa bao nhiêu biến độ c lập vào mô hình thì vẫn tồn tại những yếu tốcó tác

độ ng đến biến phụthuộc mà ta hoặc không có quan sát hoặc không thể hoặc không muốn đưa
vào mô hình như là các biến.

- Do đó, với mô hình k biến độ c lập vẫn tồn tại sai số ngẫu nhiên \varepsilon, đại diện cho các yếu tốngoài

các biến x_j, j = 1, \dots , k, có tác độ ng đến Y nhưng không đưa vào mô hình như là biến.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=157 | PAGE_RAW=157 -->
# [TITLE] GIỚI THIỆU MÔ HÌNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.1 Giới thiệu về mô hình hồi quy tuyến tính bộ i

## [CONTENT]
- Các hệ số trong mô hình hồi quy bộ i còn gọi là các hệ số hồi quy bộ i. Với giả thiết đặt lên sai số

ngẫu nhiên, thì (57) được viết lại thành

### [FORMULA]
E(Y |x_1, \dots , x_k) = \beta_0 +

k
X

j=1

\betajxj.
(62)

- Đây là một hàm tuyến tính của k biến và được gọi là hàm hồi quy tuyến tính lý thuyết của Y theo

k biến x_1, x_2, \dots , x_k, các hệ số\beta_0, \beta_1, \beta2, \dots , \betak được gọi là các hệ số hồi quy lý thuyết.

- Các biến x_1, x_2, \dots , x_k được gọi là các biến giải thích và biến Y được gọi là biến phụthuộc.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=158 | PAGE_RAW=158 -->
# [TITLE] PHƯƠNG PHÁP ƯỚC LƯỢNG BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.2 Phương pháp ước lượng bình phương nhỏnhất

## [CONTENT]
- Phương pháp bình phương nhỏnhất có thể được sử dụng để ước lượng hệ số hồi quy trong mô

hình hồi quy bộ i (57).

- Giả sử có k biến hồi quy và n > k quan sát. Ký hiệu xij biểu thịquan sát thứ i hoặc mức độ của

biến x_j. Các quan sát là

(xi1, xi2, \dots , xik; y_i), i = 1, 2, \dots , n, n > k.

- Mỗi quan sát (xi1, xi2, \dots , xik; y_i) thỏa mãn mô hình trong phương trình (57), tức là:

y_i = \beta_0 + \beta_1xi1 + \beta2xi2 + \dots + \betakxik + \varepsiloni = \beta_0 +

k
X

j=1

\betajxij + \varepsiloni, i = 1, 2, \dots , n.
(63)

- Hàm bình phương nhỏnhất là

L =

n
X

\varepsilon2

i =

n
X

y_i −\beta_0 −

n
X

\betajxij

2.
(64)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=159 | PAGE_RAW=159 -->
# [TITLE] PHƯƠNG PHÁP ƯỚC LƯỢNG BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.2 Phương pháp ước lượng bình phương nhỏnhất

## [CONTENT]
- Chúng ta muốn cực thiểu L đối với \beta_0, \beta_1 \dots , \betak.

- Các ước lượng bình phương nhỏnhất của \beta_0, \beta_1 \dots , \betak phải thỏa mãn

∂L
∂\beta_0

\hat{\beta}_0,\hat{\beta}_1...,\hat{\beta}k

L = −2

n
X

i=1

y_i −\hat{\beta}_0 −

n
X

i=j

\hat{\beta}jxij

= 0
(65)

và

∂L
∂\betaj

\hat{\beta}j,\hat{\beta}_1...,\hat{\beta}k

L = −2

n
X

i=1

y_i −\hat{\beta}_0 −

n
X

i=j

\hat{\beta}jxij

xij = 0, j = 1, \dots , k.
(66)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=160 | PAGE_RAW=160 -->
# [TITLE] PHƯƠNG PHÁP ƯỚC LƯỢNG BÌNH PHƯƠNG NHỎNHẤT

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.2 Phương pháp ước lượng bình phương nhỏnhất

## [CONTENT]
- Rút gọn các pương trình (65) và (66) ta nhận được phương trình chuẩn bình phương nhỏnhất

n\hat{\beta}_0 +

n
X

i=1

xi1 \hat{\beta}_1 +

n
X

i=1

xi2 \hat{\beta}2 + \dots +

n
X

i=1

xik \hat{\beta}k =

n
X

i=1

y_i

\hat{\beta}_0

n
X

i=1

xi1 + \hat{\beta}_1

n
X

i=1

x_2

i1 + \hat{\beta}2

n
X

i=1

xi1xi2 + \dots + \hat{\beta}k

n
X

i=1

xi1xik =

n
X

i=1

xi1yi

\dots

\hat{\beta}_0

n
X

i=1

xik + \hat{\beta}_1

n
X

i=1

xikxi1 + \hat{\beta}2

n
X

i=1

xi1xikxi2 + \dots + \hat{\beta}k

n
X

i=1

x_2

ik =

n
X

i=1

xikyi.
(67)

- Ta có p = k + 1 phương trình chuẩn. Nghiệm của các phương trình chuẩn sẽ là ước lượng bình

phương nhỏnhất của các hệ số hồi quy. Các phương trình chuẩn có thể được giải bằng bất kỳ
phương pháp nào phù hợp để giải hệphương trình tuyến tính.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=161 | PAGE_RAW=161 -->
# [TITLE] PHƯƠNG PHÁP TIẾP CẬN MA TRẬN

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Giả sử có k biến hồi quy và n quan sát, (xi1, xi2, \dots , xik; y_i), i = 1, \dots , n và mô hình liên hệcác

hồi quy với phản hồi là

y_i = \beta_0 + \beta_1xi1 + \beta2xi2 + \dots + \betakxik + \varepsiloni = \beta_0 +

k
X

j=1

\betajxij + \varepsiloni, i = 1, 2, \dots , n.

- Hệphương trình này có thể biểu diễn dưới dạng ma trận như sau:

y = X\beta + \varepsilon.
(68)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=162 | PAGE_RAW=162 -->
# [TITLE] PHƯƠNG PHÁP TIẾP CẬN MA TRẬN

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Trong đó,

y =







y_1
y_2
\dots

y_n





; X =








1
x_11
\dots
x1j
\dots
x1k
1
x_21
\dots
x2j
\dots
x2k
...
...
...
...
...
...
1
xn1
\dots
xnj
\dots
xnk






; \beta =







\beta_0
\beta_1
\dots

\betak





; \varepsilon =







\varepsilon1
\varepsilon2
\dots

\varepsilonn





.

- y là một vectơ n × 1 của các quan sát, X là một ma trận n × p của các mức của các biến độ c lập

(giả sử rằng giá trịcắt luôn được nhân với một giá trịhằng số, đơn vị), \beta là một vectơ p × 1 của
các hệ số hồi quy và \varepsilon là một vectơ n × 1 của các sai số ngẫu nhiên.

- Ma trận X thường được gọi là ma trận của mô hình.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=163 | PAGE_RAW=163 -->
# [TITLE] PHƯƠNG PHÁP TIẾP CẬN MA TRẬN

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
Giả thiết 2

1
Việc ước lượng dựa trên cơ sởmẫu ngẫu nhiên (X, y).

### [FORMULA]
2
E(\varepsilon|X) = 0 (ma trận 0).

### [FORMULA]
3
E(\varepsilon⊤\varepsilon|X) = \sigma^2In, In là ma trận đơn vịcấp n.

4
Tồn tại ma trận nghịch đảo (X⊤X)−1.

Nhận thấy rằng giả thiết thứ ba thực chất là giả thiết về phương sai sai số không đổi kết hợp với giả
thiết về mẫu ngẫu nhiên. Giả thiết thứ tư cho rằng giữa các biến độ c lập không có quan hệđa cộng
tuyến hoàn hảo và không có biến nào là hằng số trong tập số liệu.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=164 | PAGE_RAW=164 -->
# [TITLE] PHƯƠNG PHÁP TIẾP CẬN MA TRẬN

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Ta mong muốn tìm véctơ của các ước lượng bình phương nhỏnhất, \hat{\beta}, để cực tiểu

L =

n
X

i=1

\varepsilon2

i = \varepsilon⊤\varepsilon = (Y −X \hat{\beta})⊤(Y −X \hat{\beta}) = Y⊤Y −2 \hat{\beta}X⊤Y + \hat{\beta}X⊤X \hat{\beta}.

- Ước lượng bình phương nhỏnhất \hat{\beta} là nghiệm \beta trong các phương trình

∂L
∂\beta = 0.

- Các phương trình kết quả phải được giải là

X⊤X ˜\beta = X⊤y.
(69)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=165 | PAGE_RAW=165 -->
# [TITLE] PHƯƠNG PHÁP TIẾP CẬN MA TRẬN

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Các phương trình (69) là các phương trình chuẩn bình phương nhỏnhất ở dạng ma trận. Chúng

giống hệt với dạng vô hướng của các phương trình chuẩn được đưa ra trước đó trong các phương
trình (67).

- Để giải các phương trình chuẩn, theo Giả thiết 2(4), tồn tại ma trận nghịch đảo (X⊤X)−1, nên ta

nhân cả hai vếcủa các phương trình (69) với ma trận nghịch đảo này và nhận được ước lượng
bình phương nhỏnhất của \beta là

\hat{\beta} = (X⊤X)−1X⊤y.
(70)

Lưu ý rằng có p = k + 1 phương trình chuẩn với p = k + 1 ẩn số(các giá trịcủa \hat{\beta}_0, \hat{\beta}_1, \dots , \hat{\beta}k). Hơn
nữa, ma trận (X⊤X) luôn không kỳ dị, như đã giả thiết ở trên, do đó, các phương pháp được mô tả
trong sách giáo khoa về định thứ c và ma trận để nghịch đảo các ma trận này có thể được sử dụng để
tìm (X⊤X)−1. Trong thực tế, các phép tính hồi quy bộ i hầu như luôn được thực hiện bằng máy tính.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=166 | PAGE_RAW=166 -->
# [TITLE] PHƯƠNG PHÁP TIẾP CẬN MA TRẬN

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Mô hình hồi quy được điều chỉnh là

\hat{y}_i = \hat{\beta}_0 +

n
X

i=1

\hat{\beta}jxij, i = 1, \dots , n.
(71)

- Dạng ma trận của mô hình được điều chỉnh là

y = X \hat{\beta}.

- Sựkhác nhau giữa quan sát y_i và giá trịđược điều chỉnh \hat{y}_i là một phần dư, ký hiệu là

e_i = y_i −\hat{y}_i. Véctơ n × 1 của phần dư được biểu thịbằng

e = y −\hat{y}.
(72)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=167 | PAGE_RAW=167 -->
# [TITLE] PHƯƠNG PHÁP TIẾP CẬN MA TRẬN

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
Ví dụ21

Quan sát ảnh hưởng của chiều dài dây x_1, chiều cao khuôn x_2 đến cường độ kéo dây y ta có bộ dữ
liệu sau 25 quan sát sau:

Thứ tự
y
x_1
x_2
Thứ tự
y
x_1
x_2
1
9,95
2
50
14
11,66
2
360
2
24,45
8
110
15
21,65
4
205
3
31,75
11
120
16
17,89
4
400
4
35,00
10
550
17
69,00
20
600
5
25,02
8
295
18
10,30
1
585
6
16,86
4
200
19
34,93
10
540
7
14,38
2
375
20
46,59
15
250
8
9,60
2
52
21
44,88
15
290
9
24,35
9
100
22
54,12
16
510
10
27,50
8
300
23
56,63
17
590
11
17,08
4
412
24
22,13
6
100
12
37,00
11
400
25
21,15
5
400
13
41,95
12
500

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=168 | PAGE_RAW=168 -->
# [TITLE] PHƯƠNG PHÁP TIẾP CẬN MA TRẬN

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Giả sử,

y = \beta_0 + \beta_1x1 + \beta2x2 + \varepsilon.

- Sử dụng cách tiếp cận ma trận với

X =








1
2
50
1
8
110
...
...
... =
1
5
400







y =








9, 95
24, 45
...
21, 15








<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=169 | PAGE_RAW=169 -->
# [TITLE] PHƯƠNG PHÁP TIẾP CẬN MA TRẬN

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Khi đó,

X⊤X =








1
1
1
2
8
5
...

...

...
50
110
400















1
2
50
1
8
110
...

...

...
1
5
400






=





25
206
8294
206
2396
77177
8294
77177
3531848





X⊤y =








1
1
1
2
8
5
...
...
...
50
110
400














9, 95
24, 45
\dots
21, 15





=





725, 82
8008, 47
274816, 71





- Ước lượng bình phương nhỏnhất tìm được từ(70) là






\hat{\beta}_0
\hat{\beta}_1
\hat{\beta}2




=





25
206
8294
206
2396
77177
8294
77177
3531848





−1 



725, 82
8008, 47
274816, 71



=





2, 26379143
2, 74426964
0, 01252781





<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=170 | PAGE_RAW=170 -->
# [TITLE] PHƯƠNG PHÁP TIẾP CẬN MA TRẬN

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Do đó, mối quan hệgiữa cường độ kéo y, chiều dài dây x_1 và chiều cao khuôn x_2 của 25 quan sát

là

\hat{y} = 2, 26379 + 2, 74427x1 + 0, 01253x2.

- Mô hình hồi quy này có thể được sử dụng để dựđoán các giá trịcủa cường độ kéo với các giá trị

khác nhau của chiều dài dây (x_1) và chiều cao khuôn (x_2).

- Ta cũng có thể nhận được các giá trịphù hợp bằng cách thay thếmỗi quan sát (xi1, xi2),

i = 1, 2, \dots , n, vào phương trình. Chẳng hạn, quan sát đầu tiên có x_11 = 2 và x_12 = 50 và giá trị
dựbáo là

\hat{y}1 = 2, 26379 + 2, 74427(2) + 0, 01253(50) = 8, 38.

- Trong khi, giá trịquan sát đầu tiên là y_1 = 9, 95, suy ra phần dư tương ứng với quan sát đầu tiên

là

e_1 = y_1 −\hat{y}1 = 9, 95 −8, 38 = 1, 57.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=171 | PAGE_RAW=171 -->
# [TITLE] PHƯƠNG PHÁP TIẾP CẬN MA TRẬN

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Bảng dưới đây cho ta kết quả của giá trịquan sát, giá trịdựđoán và phần dư tương ứng.

Thứ tự
y_i
\hat{y}_i
e_i = y_i −\hat{y}_i
Thứ tự
y_i
\hat{y}_i
e_i = y_i −\hat{y}_i
1
9,95
8,38
1,57
14
11,66
12,26
−0, 60
2
24,45
25,60
−1, 15
15
21,65
15,81
5,84
3
31,75
33,95
−2, 20
16
17,89
18,25
−0, 36
4
35,00
36,60
−1, 60
17
69,00
64,67
4,33
5
25,02
27,91
−2.89
18
10,30
12,34
−2, 04
6
16,86
15,75
1,11
19
34,93
36,47
−1, 54
7
14,38
12,45
1,93
20
46,59
46,56
0,03
8
9,60
8,40
1,20
21
44,88
47,06
−2, 18
9
24,35
28,21
−3, 86
22
54,12
52,56
1,56
10
27,50
27,98
−0, 48
23
56,63
56,31
0,32
11
17,08
18,40
−1, 32
24
22,13
19,98
2,15
12
37,00
37,46
−0, 46
25
21,15
21,00
0,15
13
41,95
41,46
0,49

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=172 | PAGE_RAW=172 -->
# [TITLE] GIẢI THÍCH KẾT QUẢ

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
Ví dụ22

Mối quan hệgiữa chi tiêu Y (triệu đồng/năm), thu nhập x_1 (triệu đồng/năm) và giá trịtài sản x_2
(tỷ đồng) của quan sát 33 hộgia đình ta thu được kết quả

\hat{y} = 18, 86 + 0, 793x1 + 0, 015x2.

Kết quả này có thể được giải thích như sau:

- Hệsốchặn \hat{\beta}_0 = 18, 86 ngụý rằng với các hộgia đình không có thu nhập và không có tài sản thì

mức chi tiêu trung bình của họ vào khoảng 18,86 triệu đồng/năm. Hệsốchặn trong ví dụnày
không có ý nghĩa về mặt thực tế.

- Hệsốgóc \hat{\beta}_1 = 0, 793 thể hiện tác độ ng riêng phần của thu nhập lên mức chi tiêu của hộgia đình:

khi thu nhập tăng (giảm) 1 triệu đồng/năm và giá trịtài sản không đổi thì mức chi tiêu trung
bình của gia đình tăng (giảm) khoảng 0,793 triệu đồng/năm. Con số này phù hợp theo nghĩa khi
thu nhập tăng thì mức chi tiêu cũng gia tăng nhưng với mức tăng nhỏhơn mức thu nhập.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=173 | PAGE_RAW=173 -->
# [TITLE] GIẢI THÍCH KẾT QUẢ

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Hệsốgóc \hat{\beta}2 = 0, 015 thể hiện tác độ ng riêng phần của giá trịtài sản lên mức chi tiêu của hộgia

đình: nếu giá trịtài sản hộgia đình gia tăng 1 triệu mà mức thu nhập không đổi thì mức chi tiêu
trung bình hộgia đình tăng khoảng 0,015 triệu/năm.

- Cũng có thể cho rằng nếu thu nhập tăng 1 triệu đồng và tài sản gia tăng thêm 1 tỷ đồng thì mức

chi tiêu trung bình của hộgia đình sẽ gia tăng khoảng 0,808 triệu đồng (= 0, 793 + 0, 015).

- Kết quả ước lượng cũng cho phép ta dựbáo mức chi tiêu của các hộgia đình tại mức thu nhập

và giá trịtài sản nào đó, chẳng hạn với các hộgia đình có mức thu nhập 100 triệu đồng/năm, giá
trịtài sản là 2 tỷ thì mức chi tiêu trung bình là

\hat{y}|x_1=100,x_2=2 = 18, 68 + (0, 793)(100) + (0, 015)(2) = 98, 28.

- Như vậy các gia đình chi tiêu gần hết thu nhập của họ. Nếu thu nhập là 150 triệu đồng/năm và

tài sản trịgiá 2 tỷ thì con số này là 138 triệu, nghĩa là các gia đình này bắt đầu có tiền tiết kiệm
(trung bình là 12 triệu/năm).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=174 | PAGE_RAW=174 -->
# [TITLE] ƯỚC LƯỢNG PHƯƠNG SAI

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Cũng giống như trong hồi quy tuyến tính đơn, điều quan trọng là phải ước lượng \sigma^2, phương sai

của sai số ngẫu nhiên trong mô hình hồi quy bộ i.

- Nhớlại rằng trong hồi quy tuyến tính đơn, ước lượng của \sigma^2 nhận được bằng cách chia tổng các

phần dư bình phương cho n −2, trong đó 2 là số tham số trong mô hình hồi quy tuyến tính đơn.

- Do đó, trong hồi quy tuyến tính bộ i với p = k + 1 tham số, một ước lượng cho \sigma^2 là

s^2 =

Pn

i=1 e_2

i
n −p
=
SSE
n −k −1.
(73)

Đây là ước lượng không chệch của \sigma^2.

- Cũng giống như trong hồi quy tuyến tính đơn, ước lượng của \sigma^2 thường thu được từ việc phân

tích phương sai của mô hình hồi quy. Tửsốcủa phương trình (73) được gọi là sai số hoặc tổng
của bình phương phần dư, và mẫu số n −p được gọi là bậc tựdo phần dư.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=175 | PAGE_RAW=175 -->
# [TITLE] ƯỚC LƯỢNG PHƯƠNG SAI

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.3 Phương pháp tiếp cận ma trận cho hồi quy tuyến tính bộ i

## [CONTENT]
- Ta có thể tính SSE như sau

SSE =

n
X

i=1

(y_i −\hat{y}_i) =

n
X

i=1

e_2

i = e⊤e.

- Thay e = Y −X \hat{\beta} vào phương trình trên ta nhận được

SSE = y⊤y −\hat{\beta}

⊤X⊤y.
(74)

Ví dụ23

Với mô hình hồi quy tuyến tính bộ i trong Ví dụ21, ước lượng của \sigma^2 là

s^2 =
115
25 −2 −1 ≈5, 2364.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=176 | PAGE_RAW=176 -->
# [TITLE] ƯỚC LƯỢNG KHÔNG CHỆCH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.4 Tính chất của ước lượng bình phương cực tiểu

## [CONTENT]
- Giả thiết sai số ngẫu nhiên có phân phối NID(0, \sigma^2). Khi đó, các ước lượng bình phương cực tiểu

\hat{\beta}_0, \hat{\beta}_1, \dots , \hat{\beta}k là các ước lượng không chệch của các hệ số hồi quy \beta_0, \beta_1, \dots , \betak.

- Tính chất này có thể được phân tích như sau:

### [FORMULA]
E( \hat{\beta}) = E((X⊤X)−1X⊤Y) = E((X⊤X)−1X⊤(X\beta + \varepsilon))

### [FORMULA]
= E((X⊤X)−1X⊤X\beta + (X⊤X)−1X⊤\varepsilon) = \beta

### [FORMULA]
vì E(\varepsilon) = 0 và (X⊤X)−1X⊤X = I là ma trận đơn vị.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=177 | PAGE_RAW=177 -->
# [TITLE] PHƯƠNG SAI CỦA ƯỚC LƯỢNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.4 Tính chất của ước lượng bình phương cực tiểu

## [CONTENT]
- Các phương sai của \hat{\beta} được thể hiện theo các phần tửcủa nghịch đảo của ma trận X⊤X. Nghịch

đảo của X⊤X nhân với hằng số\sigma^2 biểu diễn ma trận hiệp phương sai của các hệ số hồi quy \hat{\beta}.

- Các phần tửđường chéo của (X⊤X)−1 là các phương sai của \hat{\beta}_0, \hat{\beta}_1, \dots , \hat{\beta}k và các phần tử

ngoài đường chéo của ma trận này là các hiệp phương sai.

- Ví dụ, nếu k = 2 biến hồi quy,

C = (X⊤X)−1 =





C00
C01
C02
C10
C11
C12
C20
C21
C22





là ma trận đối xứng vì ma trận (X⊤X)−1 là ma trận đối xứng và

### [FORMULA]
V (\hat{\beta}j) = \sigma^2Cjj, j = 0, 1, 2 và cov(\hat{\beta}i, \hat{\beta}j) = \sigma^2Cij, i\neq j.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=178 | PAGE_RAW=178 -->
# [TITLE] PHƯƠNG SAI CỦA ƯỚC LƯỢNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.4 Tính chất của ước lượng bình phương cực tiểu

## [CONTENT]
- Trong trường hợp tổng quát, ma trận hiệp phương sai của \hat{\beta} là ma trận đối xứng p × p có phần tử

thứ jj là phương sai của \hat{\beta}j và phần tửthứi, j là hiệp phương sai của \hat{\beta}i và \hat{\beta}j nghĩa là,

### [FORMULA]
cov( \hat{\beta}) = \sigma^2(X⊤X)−1 = \sigma^2C.

- Ước lượng phương sai của các hệ số hồi quy này được tính bằng cách thay thế\sigma^2 bằng một ước

lượng. Khi \sigma^2 được thay thếbằng ước lượng của nó, s^2, thì căn bậc hai của phương sai ước lượng
của hệ số hồi quy thứ j được gọi là sai số chuẩn ước lượng của \hat{\beta}j hoặc

se(\hat{\beta}j) =

q

\hat{\sigma}2Cjj, j = 0, 1, \dots , k.
(75)

- Các sai số chuẩn này là thước đo hữu ích về độchính xác của ước lượng đối với các hệ số hồi quy;

sai số tiêu chuẩn nhỏngụý độ chính xác tốt.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=179 | PAGE_RAW=179 -->
# [TITLE] PHƯƠNG SAI CỦA ƯỚC LƯỢNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.4 Tính chất của ước lượng bình phương cực tiểu

## [CONTENT]
Ví dụ24

Với mô hình hồi quy tuyến tính bộ i trong Ví dụ21, các sai số chuẩn của hệ số hồi quy là

se(\hat{\beta}_0) = 1, 060; se(\hat{\beta}_1) = 0, 09352; se(\hat{\beta}2) = 0, 002798.

Nhận thấy rằng, ước lượng của hệ số chặn có độ lớn gấp đôi độ lớn sai số tiêu chuẩn của nó, \hat{\beta}_1 và

\hat{\beta}2 lớn hơn đáng kểso với se(\hat{\beta}_1) và se(\hat{\beta}2). Điều này lý giải độ chính xác hợp lý của ước lượng,
mặc dù các tham số\beta_1 và \beta2 được ước lượng chính xác hơn nhiều so với ước lượng hệ số chặn
(điều này không bất thường trong hồi quy bộ i).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=180 | PAGE_RAW=180 -->
# [TITLE] TÍNH TỐT NHẤT CỦA ƯỚC LƯỢNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.4 Tính chất của ước lượng bình phương cực tiểu

## [CONTENT]
### [DEFINITION] Định nghĩa 4 (Ước lượng tuyến tính)

˜\betaj được gọi là ước lượng tuyến tính cho hệ số hồi quy \betaj nếu nó được biểu diễn dưới dạng là tổ
hợp tuyến tính của các giá trịcủa biến phụthuộc

˜\betaj = \alpha1Y1 + \alpha2Y2 + \dots + \alphanYn,
j = 1, 2, \dots , k,

trong đó, \alphai là các hằng số, y_i là giá trịcủa biến phụthuộc Y trong mẫu.

### [THEOREM] Định lý 11 (Gauss–Markov)

Nếu Giả thiết 2 được thỏa mãn thì các ước lượng thu được từ phương pháp bình phương cực tiểu
là các ước lượng tuyến tính, không chệch và có phương sai nhỏnhất trong lớp các ước lượng tuyến
tính không chệch.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=181 | PAGE_RAW=181 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
- Xét mô hình hồi quy tuyến tính bộ i

Y = \beta_0 +

k
X

j=1

\betajxj + \varepsilon.

- Từ kết quả ước lượng bình phương cực tiểu, để đưa ra các suy luận thống kê cho các hệ số hồi

quy \beta_0, \beta_1, \dots , \betak, ta cần biết phân phối xác suất của chúng.

### [THEOREM] Định lý 12

Nếu các Giả thiết 1 và 2 được thỏa mãn, thì

(1) \hat{\beta} ∼N(\beta; \sigma^2(X⊤X)−1).

(2) SSE

\sigma^2
∼\chi^2(n −p).

(3) \hat{\beta} và \hat{\sigma}2 là độ c lập.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=182 | PAGE_RAW=182 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
- Kiểm định ý nghĩa của hồi quy là kiểm định để xác định xem có tồn tại mối quan hệtuyến tính

giữa biến Y và tập con của các biến hồi quy x_1, x_2, \dots , x_k hay không.

- Các giả thuyết thích hợp là

### [FORMULA]
H0 : \beta_1 = \beta2 = \dots = \betak = 0;

### [FORMULA]
H1 : \betaj\neq 0 với ít nhất một j, j = 1, 2, \dots , k.

(76)

### [FORMULA]
- Việc bác bỏH0 : \beta_1 = \beta2 = \dots = \betak = 0 ngụý rằng ít nhất một trong các biến hồi quy

x_1, x_2, \dots , x_k có đóng góp đáng kểvào mô hình.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=183 | PAGE_RAW=183 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
- Sử dụng các ký hiệu như với mô hình hồi quy tuyến tính đơn: SSE, SST và SSR với ý nghĩa sau:

- SSE là tổng bình phương sai số đo lường sựthay đổi còn lại trong dữliệu mà các biến độ c
lập không giải thích được.

- SST là tổng bình phương chung.

- SSR là tổng bình phương hồi quy đo lường lượng biến thiên giải thích bằng cách sử dụng
phương trình hồi quy.

- khi mô hình có chứa hệ số chặn thì

SST = SSR + SSE.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=184 | PAGE_RAW=184 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định (76).

(2) Chọn tiêu chuẩn kiểm định

F0 =
SSR/k
SSE/(n −p) = MSR

MSE

.
(77)

### [FORMULA]
Nếu giả thuyết H0 : \beta_1 = \beta2 = \dots = \betak = 0 là đúng thì F0 có phân phối F với ν1 = k và
ν2 = n −p bậc tựdo.

(3) Dựa trên dữliệu quan sát được {(xi1, xi2, \dots , xik, y_i), i = 1, \dots , n}, tính giá trịquan sát của

tiêu chuẩn kiểm định:

f0 =
SSR/k
SSE/(n −p) = MSR

MSE

.
(78)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=185 | PAGE_RAW=185 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
Trong đó

SST = y⊤y −(Pn

i=1 y_i)2

n
,
(79)

SSR = \hat{\beta}

⊤X⊤y −(Pn

i=1 y_i)2

n
,
(80)

SSE = y⊤y −\hat{\beta}

⊤X⊤y.
(81)

(4) Tìm miền bác bỏgiả thuyết H0:

W\alpha = {f0 | f0 > f\alpha(k, n −p)},

ở đây, f\alpha(k, n −p) được xác định từ bảng giá trịtới hạn phân phối F với ν1 = k và ν2 = n −p
bậc tựdo.

(5) Xét xem f0 có thuộc W\alpha hay không để kết luận.

(a) Nếu f0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu f0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=186 | PAGE_RAW=186 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
Ví dụ25

Hãy kiểm định ý nghĩa của hồi quy của mô hình hồi quy tuyến tính bộ i cho trong Ví dụ21 với
\alpha = 0, 05.

Lời giải. Đây là bài toán kiểm định giả thuyết về tham số hồi quy. Ta tiến hành như sau.

### [FORMULA]
(1) Cặp giả thuyết cần kiểm định là H0 : \beta_1 = \beta2 = 0; H1 : \beta_1\neq 0 hoặc \beta2\neq 0.

### [FORMULA]
(2) Chọn tiêu chuẩn kiểm định (77). Nếu giả thuyết H0 : \beta_1 = \beta2 = 0 là đúng thì F0 có phân phối F

với ν1 = 2 và ν2 = 22 bậc tựdo.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=187 | PAGE_RAW=187 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
(3) Sử dụng kết quả của Ví dụ21, ta tính được

SST = 27178, 5316 −(725, 82)2

25
= 6105, 9447.

SSR = 27063, 3581 −(725, 82)2

25
= 5990, 7712.

SSE = 6105, 9447 −5990, 7712 = 115, 1716.

Bảng phân tích phương sai là

Nguồn
Tổng bình phương
Bậc tựdo
Phương sai
f0
Hồi quy
5990, 7712
2
2995, 3856
Sai số
115, 1716
22
5, 2352
Tổng
6105, 9447
24
572, 1626

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=188 | PAGE_RAW=188 -->
# [TITLE] KIỂM ĐỊNH Ý NGHĨA CỦA HỒI QUY

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
(4) Với \alpha = 5%, f\alpha(k, n −p) = f0,05(2, 22) = 3, 44, suy ra miền bác bỏgiả thuyết H0 là

W\alpha = (3, 44; +∞).

(5) Vì f0 = 572, 1626 ∈W\alpha nên bác bỏgiả thuyết H0 và kết luận rằng cường độ kéo có liên quan

tuyến tính với chiều dài dây hoặc chiều cao khuôn hoặc cả hai.

Chú ý rằng, việc bác bỏgiả thuyết H0 không nhất thiết mối quan hệđược tìm thấy là một mô hình
thích hợp để dựđoán độ bền kéo như một hàm của chiều dài dây và chiều cao khuôn. Chúng ta cần có
thêm các thửnghiệm về tính đầy đủcủa mô hình trước khi có thể thoải mái sử dụng mô hình này
trong thực tế.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=189 | PAGE_RAW=189 -->
# [TITLE] HỆSỐXÁC ĐỊNH. HỆSỐTƯƠNG QUAN BỘ I

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
### [DEFINITION] Định nghĩa 5 (Hệsốxác định)

Hệsốxác định bộ i của mô hình hồi quy tuyến tính bộ i được ký hiệu và định nghĩa là

R^2 = SSR

SST

= 1 −SSE

SST

.

### [DEFINITION] Định nghĩa 6 (Hệsốtương quan bộ i)

Căn bậc hai của R^2 được gọi là hệ số tương quan bộ i giữa Y và tập các biến độ c lập x_1, x_2, \dots , x_k.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=190 | PAGE_RAW=190 -->
# [TITLE] HỆSỐXÁC ĐỊNH. HỆSỐTƯƠNG QUAN BỘ I

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
Hệsốxác định có tính chất sau đây:

- R^2 nằm trong đoạn [0; 1]; R^2 càng lớn thì mối tương quan tuyến tính giữa biến phụthuộc và biến

giải thích càng cao.

- R^2 = 1 chỉkhi SSR = SST hay SSE = 0 tức là y_i −\hat{y}_i = 0 với mọi i = 1, 2, \dots , n. Khi đó mọi

dựbáo đều chính xác, không có sai số.

- R^2 = 0 khi và chỉkhi SST = SSE. Khi đó \hat{y}_i = y với mọi i = 1, 2, \dots , n. Trong trường hợp này

biến Y không có tương quan tuyến tính với mỗi biến giải thích x_i, i = 1, 2, \dots , k.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=191 | PAGE_RAW=191 -->
# [TITLE] HỆSỐXÁC ĐỊNH. HỆSỐTƯƠNG QUAN BỘ I

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
Ví dụ26

Trong Ví dụ21, đối với dữliệu về độbền kéo của dây, ta thấy

R^2 = SSR

SST

= 5990, 7712

6105, 9447 = 0, 9811.

Điều này có nghĩa là 98,11% sựthay đổi trong phản ứng cường độ kéo đã được giải thích bởi mô
hình hồi quy tuyến tính bộ i. Nếu ta xem xét mô hình hồi quy tuyến tính đơn liên hệgiữa cường độ
kéo Y với chiều dài dây x_1. Giá trịcủa R^2 cho mô hình này là R^2 = 0, 9640. Do đó, việc thêm biến
chiều cao khuôn x_2 vào mô hình đã làm tăng R^2 một lượng bằng 0, 9811 −0, 9640 = 0, 0171.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=192 | PAGE_RAW=192 -->
# [TITLE] HỆSỐXÁC ĐỊNH. HỆSỐTƯƠNG QUAN BỘ I

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
Ví dụ27

Để nghiên cứu sựphụthuộc của cân nặng Y của một vận độ ng viên vào chiều cao x_1, tỷ lệ%
lượng mỡtrong cơ thể x_2 và tuổi x_3 người ta tiến hành đo trên n = 64 vận độ ng viên nữtham dự
Thếvận hội tuổi từ17 đến 23 và tìm được phương trình hồi quy

\hat{y} = −97, 7 + 0, 43x1 + 1, 36x2 −0, 96x3

và bảng phân tích phương sai là

Nguồn
Bậc tựdo
Tổng bình phương
Phương sai
f0
Hồi quy
3
12407, 9
4135, 9697
Sai số
60
6131
102, 1833
Tổng
63
18538, 9
40, 4760

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=193 | PAGE_RAW=193 -->
# [TITLE] HỆSỐXÁC ĐỊNH. HỆSỐTƯƠNG QUAN BỘ I

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
### [FORMULA]
- Để kiểm định cặp giả thuyết H0 : \beta_1 = \beta2 = \beta3 = 0 và H1 : ít nhất một \betaj\neq 0, j = 1, 2, 3, với

mức ý nghĩa \alpha = 1% ta tính tỷ số

f0 = 4135, 9697

102, 1833 = 40, 4760.

- Với \alpha = 0, 01, tìm được f0,01(3; 60) = 4, 13. Vì f0 = 40, 4760 > 4, 13 nên bác bỏgiả thuyết H0

và chấp nhận giả thuyết H1 “có ít nhất một trong các hệ số\beta_1, \beta2, \beta3 khác không”.

- Để trảlời cho câu hỏi mô hình hồi quy phù hợp như thếnào, ta sử dụng hệ số xác định

R^2 = 0, 6693, tỷ lệcủa tổng biến thiên được giải thích bằng hồi quy của Y trên x_1, x_2, \dots , x_64.
Trong ví dụnày, 66,93% tổng biến độ ng đã được giải thích bằng mô hình hồi quy. Mô hình là phù
hợp!

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=194 | PAGE_RAW=194 -->
# [TITLE] HỆSỐXÁC ĐỊNH. HỆSỐTƯƠNG QUAN BỘ I

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
Mặc dù kết quả trong Ví dụ27 đã chỉra rằng hồi quy được mô hình giải thích là có ý nghĩa, nhưng
điều này không loại trừcác khảnăng sau:

- Mô hình hồi quy tuyến tính cho tập hợp x này không phải là mô hình duy nhất có thể được sử

dụng để giải thích dữliệu; thực tế, có thể có các mô hình khác với các phép biến đổi trên x đưa
ra giá trịlớn hơn giá trịcủa thống kê F0 trong (77).

- Mô hình có thể hiệu quả hơn khi đưa thêm các biến khác vào ngoài các biến đã có hoặc cũng có

thể xóa đi một hoặc nhiều biến trong mô hình.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=195 | PAGE_RAW=195 -->
# [TITLE] HỆSỐXÁC ĐỊNH. HỆSỐTƯƠNG QUAN BỘ I

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
- Mục trước đã thảo luận về những cạm bẫy khi sử dụng R^2 làm tiêu chí để so sánh các mô hình

cạnh tranh.

- Những cạm bẫy này vẫn có liên quan trong hồi quy tuyến tính bộ i.

- Trên thực tế, khi sử dụng R^2 trong hồi quy bộ i, những nguy cơ thậm chí còn rõ rệt hơn vì mức độ

cám dỗlà rất lớn.

- Luôn ghi nhớrằng R^2 ≈1 luôn có thể đạt được bằng cách đánh đổi sai số các bậc tựdo khi sử

dụng quá nhiều biến độ c lập trong mô hình. Tuy nhiên, R^2 = 1 lại mô tảmột mô hình có độ phù
hợp gần như hoàn hảo mà không phải lúc nào cũng tạo ra một mô hình dựđoán tốt.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=196 | PAGE_RAW=196 -->
# [TITLE] HỆSỐXÁC ĐỊNH ĐÃ HIỆU CHỈNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
- Nhận thấy, thống kê R^2 sẽ có vấn đềkhi dùng là thước đo chất lượng của sựphù hợp đối với mô

hình hồi quy bộ i vì nó sẽ không bao giờgiảm khi thêm một biến mới vào mô hình. Khi đó, rất khó
để đánh giá liệu mức tăng có cho chúng ta biết điều gì hữu ích hay không về biến hồi quy mới.

- Như vậy, R^2 chưa phải là một thước đo tốt khi muốn so sánh các mô hình với số biến khác nhau.

Do đó người ta đưa ra khái niệm R^2 hiệu chỉnh, là một biến thể của R^2 cung cấp một phép hiệu
chỉnh cho các bậc tựdo.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=197 | PAGE_RAW=197 -->
# [TITLE] HỆSỐXÁC ĐỊNH ĐÃ HIỆU CHỈNH

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
### [DEFINITION] Định nghĩa 7 (Hệsốxác định hiệu chỉnh)

Hệsốxác định đã hiệu chỉnh được ký hiệu và định nghĩa bởi

R^2

adj = 1 −SSE/(n −p)

SST /(n −1).
(82)

Vì SSE/(n −p) là sai số hoặc bình phương trung bình phần dư và SST /(n −1) là một hằng số, nên
R^2

adj sẽ chỉtăng khi một biến được thêm vào mô hình nếu biến mới làm giảm bình phương trung bình
sai số.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=198 | PAGE_RAW=198 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐHỒI QUY RIÊNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
Ta thường quan tâm đến việc kiểm tra các giả thuyết trên các hệ số hồi quy riêng lẻ. Các kiểm tra
như vậy sẽ hữu ích trong việc xác định giá trịtiềm năng của từ ng biến hồi quy trong mô hình hồi quy.
Ví dụ, mô hình có thể hiệu quả hơn khi đưa vào các biến bổsung hoặc có thể xóa một hoặc nhiều biến
hồi quy hiện có trong mô hình.

- Cặp giả thuyết để kiểm định giả thuyết về hệ số hồi quy riêng lẻlà

### [FORMULA]
H0 : \betaj = \betaj0, H1 : \betaj = \betaj0, j = 1, \dots , k.
(83)

- Việc phát triển một thủtục để kiểm định giả thuyết này yêu cầu các sai số ngẫu nhiên phải thỏa

mãn các Giả thiết 1 và Giả thiết 2. Do đó, các quan sát Y_i cũng độ c lập và
Y_i ∼N(\beta_0 + Pk

i=j \betajxij, \sigma^2).

- Vì ước lượng bình phương cực tiểu \hat{\beta} là một tổhợp tuyến tính của các quan sát, nên nó cũng có

phân phối chuẩn với véctơ trung bình \beta và ma trận hiệp phương sai \sigma^2(X⊤X)−1. Chú ý, ở đây
ta cũng dụng ký hiệu \hat{\beta}j, j = 1, \dots , n, là các biến ngẫu nhiên.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=199 | PAGE_RAW=199 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐHỒI QUY RIÊNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
### [THEOREM] Định lý 13

Nếu các Giả thiết 1 và Giả thiết 2 được thỏa mãn thì thống kê

Tj =

\hat{\beta}j −\betaj0
p

\sigma^2Cjj

=

\hat{\beta}j −\betaj0

se(\hat{\beta}j)

, j = 0, 1, \dots , k,
(84)

có phân phối t với (n −p) bậc tựdo, trong đó, Cjj là phần tửtrên đường chéo chính của ma trận
(X⊤X)−1.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=200 | PAGE_RAW=200 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐHỒI QUY RIÊNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định (83).

(2) Chọn tiêu chuẩn kiểm định

T0 =

\hat{\beta}j −\betaj0
p

\sigma^2Cjj

.
(85)

### [FORMULA]
Nếu giả thuyết H0 : \betaj = \betaj0 là đúng thì T0 ∼t(n −p).

(3) Dựa trên dữliệu quan sát được {(xi1, xi2, \dots , xik, y_i), i = 1, \dots , n}, tính giá trịquan sát của

tiêu chuẩn kiểm định:

t0 =

\hat{\beta}j −\betaj0

se(\hat{\beta}j)

.

(4) Tìm miền bác bỏgiả thuyết H0: W\alpha = {f0 | |t0| > t\alpha/2(k, n −p)}, ở đây, t\alpha/2(n −p) được xác

định từ bảng giá trịtới hạn phân phối t với n −p bậc tựdo.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=201 | PAGE_RAW=201 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐHỒI QUY RIÊNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
- Ta biết rằng, nếu x_j không tác độ ng đến Y thì \betaj = 0 và ngược lại nếu x_j tác độ ng đến Y thì

\betaj\neq 0. Do đó, một trường hợp đặc biệt quan trọng của cặp giả thuyết trong (83) là

### [FORMULA]
H0 : \betaj = 0, H1 : \betaj\neq 0.
(86)

- Kiểm định giả thuyết này được gọi là kiểm định từ ng phần hoặc kiểm định biên vì hệ số hồi quy

phụthuộc vào tất cả các biến hồi quy x_i khác (i\neq j) có trong mô hình.

### [FORMULA]
- Nếu giả thuyết H0 : \betaj = 0 không bị bác bỏ, thì biến hồi quy x_j có thể bị xóa khỏi mô hình.

- Việc thêm một biến vào mô hình hồi quy luôn làm cho tổng bình phương của hồi quy tăng lên và

tổng bình phương sai số giảm đi (đây là lý do tại sao R^2 luôn tăng khi một biến được thêm vào).

- Ta phải quyết định xem liệu sựgia tăng trong tổng hồi quy của các bình phương có đủlớn để biện

minh cho việc sử dụng biến bổsung trong mô hình hay không. Hơn nữa, việc thêm một biến
không quan trọng vào mô hình thực sựcó thể làm tăng bình phương sai số, cho thấy rằng việc
thêm một biến như vậy đã thực sựlàm cho mô hình kém phù hợp hơn với dữliệu (đây là lý do tại
sao R^2 hiệu chỉnh là thước đo tốt hơn của mô hình so với R^2).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=202 | PAGE_RAW=202 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐHỒI QUY RIÊNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
Ví dụ28

Trong mô hình của Ví dụ21, ta muốn xem hệ số hồi quy cho biến x_2 có bằng không hay không. Ta
kiểm định giả thuyết thống kê theo các bước sau.

### [FORMULA]
(1) Cặp giả thuyết cần kiểm định là H0 : \beta2 = \beta20, H1 : \beta2\neq \beta20 với \beta20 = 0.

(2) Chọn tiêu chuẩn kiểm định

T0 =

\hat{\beta}2 −\beta20
√\sigma^2C22

.

### [FORMULA]
Nếu giả thuyết H0 : \beta2 = 0 là đúng thì T0 ∼t(22).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=203 | PAGE_RAW=203 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐHỒI QUY RIÊNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
(3) Sử dụng kết quả của Ví dụ24, giá trịquan sát của tiêu chuẩn kiểm định là

t0 =

\hat{\beta}j −\betaj0

se(\hat{\beta}j)

= 0, 01253 −0

0, 002798
= 4, 4782.

(4) Với \alpha = 0, 05, thì t0,025(22) = 2, 074, suy ra miền bác bỏgiả thuyết H0 là

W\alpha = (−∞; −2, 074) ∪(2, 074; +∞).

### [FORMULA]
(5) Vì t0 = 4, 4782 ∈W\alpha nên bác bỏgiả thuyết H0 : \beta2 = 0 và kết luận rằng biến x_2 có đóng góp

đáng kểvào mô hình.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=204 | PAGE_RAW=204 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐHỒI QUY RIÊNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
Chú ý rằng, khi bác bỏgiả thuyết \beta2 = 0, ta cũng có thể nói rằng hệ số \hat{\beta}2 là có ý nghĩa thống kê.
Trường hợp không bác bỏđược giả thuyết này thì ta nói rằng ˆ\beta2 là không có ý nghĩa thống kê. Trong
nhiều trường hợp ta cũng muốn kiểm định giả thuyết về độlớn của \betaj, j = 1, \dots , k, chẳng hạn
\betaj > 0, 3 hay \betaj < 10 để phục vụcho việc ra quyết định.

Ví dụ29

Khi nghiên cứu các yếu tốtác độ ng lên tiền lương của người lao độ ng ngành may mặc, dựa trên
tập số liệu 30 quan sát ta thu được kết quả ước lượng \hat{y} = 2 + 0, 25x1 + 0, 2x2 với se(\hat{\beta}_0) = 0, 15,
se(\hat{\beta}_1) = 0, 02, se(\hat{\beta}2) = 0, 05, trong đó Y là mức lương (đơn vị: triệu đồng/tháng), x_1 là số năm đi
họ c (đơn vị: năm), x_2 là kinh nghiệm của người lao độ ng (đơn vị: năm). Giả sử mỗi năm lương của
viên chức nhà nước tăng ở mức cốđịnh là 0,15 triệu đồng. Vậy có thể cho rằng mức tăng theo số
năm kinh nghiệm của những người là ngành may mặc cao hơn so với viên chức nhà nước hay
không với mức ý nghĩa 5%?

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=205 | PAGE_RAW=205 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VỀ HỆSỐHỒI QUY RIÊNG

## [METADATA]
- **Section:** 4.3 Hồi quy tuyến tính bộ i
- **Subsection:** 4.3.5 Kiểm định giả thuyết trong hồi quy tuyến tính bộ i

## [CONTENT]
### [FORMULA]
- Cặp giả thuyết cần kiểm định là H0 : \beta2 = \beta20, H1 : \beta2 > \beta20 với \beta20 = 0, 15.

- Chọn tiêu chuẩn kiểm định

T0 =

\hat{\beta}2 −\beta20
√\sigma^2C22

.

- Giá trịquan sát của tiêu chuẩn kiểm định là t0 =

\hat{\beta}2 −0, 15

se(\hat{\beta}2)

= 0, 2 −0, 15

0, 05
= 1.

- Với \alpha = 0, 05, thì t0,025(27) = 1, 7, suy ra miền bác bỏgiả thuyết H0 là W\alpha = (1, 7; +∞).

- Vì t0 = 1 /∈W\alpha nên chưa có cơ sởđểbác bỏgiả thuyết H0. Như vậy, mặc dù hệ số ước lượng

cho biến “số năm kinh nghiệm” là 0,2 lớn hơn 0,15, nhưng sựkhác biệt giữa hai giá trịnày là chưa
đủlớn để có thể kết luận rằng hệ số tương ứng của tổng thể cũng lớn hơn 0,15. Trong trường hợp
này, sựkhác biệt giữa \hat{\beta}2 và 0,15 có thể là do sai số mẫu gây ra.

<!-- SLIDE_END -->
---
