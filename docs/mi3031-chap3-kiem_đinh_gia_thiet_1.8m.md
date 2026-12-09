---
source_file: "mi3031-chap3-kiem_đinh_gia_thiet_1.8m.pdf"
total_slides: 207
topic: "mi3031-chap3-kiem_đinh_gia_thiet_1.8m"
---

<!-- SLIDE_START: ID=1 | PAGE_RAW=1 -->
# [TITLE] Slide 1

## [CONTENT]
Chương 3
KIỂM ĐỊNH GIẢ THUYẾT THỐNG KÊ

NGUYỄN THỊTHU THỦY(1)

KHOA TOÁN - TIN

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=2 | PAGE_RAW=2 -->
# [TITLE] NỘI DUNG

## [CONTENT]
1
Giả thuyết thống kê và quy tắc kiểm định

2
Kiểm định giả thuyết về tham số của một tổng thể

3
Kiểm định giả thuyết về tham số của hai tổng thể

4
Phân tích phương sai

5
Kiểm định phi tham số

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=3 | PAGE_RAW=3 -->
# [TITLE] MỤC TIÊU

## [CONTENT]
1
Xây dựng bài toán kiểm định giả thuyết.

2
Kiểm định giả thuyết về kỳ vọng, phương sai, độ lệch chuẩn của biến ngẫu nhiên có phân phối
chuẩn; về tỷ lệcủa tổng thể với mẫu kích thước lớn.

3
Tính toán hiệu lực của kiểm định, xác suất mắc sai lầm loại II và đưa ra quyết định lựa chọn kích
thước mẫu cho các thửnghiệm về trung bình, phương sai và tỷ lệ.

4
Giải thích và sử dụng mối quan hệgiữa khoảng tin cậy và kiểm định giả thuyết.

5
Sử dụng thành thạo phân phối chuẩn, phân phối Student, phân phối khi-bình phương và phân
phối Fisher trong kiểm định các giả thuyết về tham số của tổng thể.

6
Sử dụng phân phối khi bình phương để kiểm tra các giả thuyết về phân phối xác suất.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=4 | PAGE_RAW=4 -->
# [TITLE] Slide 4

## [CONTENT]
3.1 GIẢ THUYẾT THỐNG KÊ VÀ
QUY TẮC KIỂM ĐỊNH

- Giả thuyết thống kê

- Kiểm định giả thuyết thống kê

- Mối quan hệgiữa kiểm định giả thuyết và

khoảng tin cây

- Các bước giải bài toán kiểm định giả thuyết

thống kê

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=5 | PAGE_RAW=5 -->
# [TITLE] NỘI DUNG

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định

## [CONTENT]
1
3.1 Giả thuyết thống kê và quy tắc kiểm định
3.1.1 Giả thuyết thống kê
3.1.2 Quy tắc kiểm định giả thuyết thống kê
3.1.3 Kiểm định một phía và hai phía
3.1.3 Mối liên hệgiữa kiểm định giả thuyết và khoảng tin cậy
3.1.4 Các bước giải bài toán kiểm định giả thuyết thống kê
2
3.2 Kiểm định giả thuyết về tham số của một tổng thể
3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết
3.2.2 Kiểm định giả thuyết về kỳ vọng, mẫu kích thước lớn
3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết
3.2.4 Kiểm định giả thuyết về phương sai
3.2.5 Kiểm định giả thuyết về tỷ lệ
3
3.3 Kiểm định giả thuyết về tham số của hai tổng thể
3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết
3.3.2 So sánh hai kỳ vọng, hai mẫu kích thước lớn
3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết
3.3.4 So sánh hai kỳ vọng, mẫu cặp
3.3.5 So sánh hai phương sai

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=6 | PAGE_RAW=6 -->
# [TITLE] GIẢ THUYẾT THỐNG KÊ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.1 Giả thuyết thống kê

## [CONTENT]
### [DEFINITION] Định nghĩa 1 (Giả thuyết thống kê)

Giả thuyết thống kê là một tuyên bốvềcác tham số của một hoặc nhiều tổng thể.

- Vì ta sử dụng phân phối xác suất để biểu diễn tổng thể, nên giả thuyết thống kê cũng có thể

được coi là một tuyên bốvềphân phối xác suất của một biến ngẫu nhiên.

- Giả thuyết thường sẽ liên quan đến một hoặc nhiều tham số của phân phối xác suất này.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=7 | PAGE_RAW=7 -->
# [TITLE] GIẢ THUYẾT THỐNG KÊ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.1 Giả thuyết thống kê

## [CONTENT]
- Giả sử cần nghiên cứu tham số\theta của biến ngẫu nhiên gốc X và có cơ sởnào đó để nêu lên giả

thuyết \theta = \theta0. Giả thuyết này ký hiệu là H0, còn gọi là giả thuyết không.

- Mệnh đềđối lập hoặc trái ngược với giả thuyết H0 ký hiệu là H1, còn gọi là được gọi là giả

thuyết thay thếhay đối thuyết.

- Dạng tổng quát nhất của H1 là \theta\neq \theta0. Vì đối thuyết chỉđịnh các giá trịcủa \theta có thể lớn hơn

hoặc nhỏhơn \theta0, nên nó được gọi là đối thuyết hai phía.

### [FORMULA]
- Trong một số trường hợp, ta muốn xây dựng một đối thuyết một phía là H1 : \theta > \theta0 hoặc

### [FORMULA]
H1 : \theta < \theta0.

- Giả thuyết không và đối thuyết thường được phát biểu thành cặp:

### [FORMULA]
H0 : \theta = \theta0; H1 : \theta\neq \theta0.

### [FORMULA]
H0 : \theta = \theta0; H1 : \theta > \theta0.

### [FORMULA]
H0 : \theta = \theta0; H1 : \theta < \theta0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=8 | PAGE_RAW=8 -->
# [TITLE] GIẢ THUYẾT THỐNG KÊ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.1 Giả thuyết thống kê

## [CONTENT]
Ví dụ1

- Ta quan tâm đến việc quyết định xem liệu trọng lượng trung bình của một loại sản phẩm do

một nhà máy sản xuất ra có phải là 30 gam hay không? Khi đó, ta có thể diễn đạt điều này
như sau:

### [FORMULA]
H0 : \mu = 30 gam; H1 : \mu\neq 30 gam,
(1)

### [FORMULA]
trong đó, \mu là trọng lượng trung bình của sản phẩm của nhà máy. Phát biểu H0 : \mu = 30 gam
trong (1) là giả thuyết không và phát biểu H1 : \mu\neq 30 gam là đối thuyết.

- Trong một số trường hợp, ta cần xây dựng các đối thuyết một phía, thì

### [FORMULA]
H0 : \mu = 30 gam; H1 : \mu > 30 gam.

### [FORMULA]
H0 : \mu = 30 gam; H1 : \mu < 30 gam.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=9 | PAGE_RAW=9 -->
# [TITLE] GIẢ THUYẾT THỐNG KÊ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.1 Giả thuyết thống kê

## [CONTENT]
- Chú ý: các giả thuyết luôn là các phát biểu về tổng thể hoặc phân phối xác suất đang nghiên

cứu, chứkhông phải các phát biểu về mẫu.

- Giá trịcủa tham số của tổng thể được chỉđịnh trong giả thuyết H0, chẳng hạn 30 gam như trong

Ví dụ1, thường được xác định theo một trong ba cách sau đây.

- Thứ nhất, nó có thể là kết quả của kinh nghiệm hoặc kiến thứ c trước đây về quy trình, hoặc
thậm chí từ các thửnghiệm trước đó. Do đó, mục tiêu của kiểm định giả thuyết trong
trường hợp này thường xác định xem giá trịtham số có thay đổi không.

- Thứ hai, giá trịnày có thể được xác định từ một số lý thuyết hoặc mô hình liên quan đến
quy trình đang được nghiên cứu. Trong trường hợp này, mục tiêu của kiểm định giả thuyết là
xác minh lý thuyết hoặc mô hình.

- Tình huống thứ ba phát sinh khi giá trịcủa tham số của tổng thể là kết quả của các cân nhắc
bên ngoài, chẳng hạn như thông số kỹthuật thiết kếhoặc từ các nghĩa vụhợp đồng. Trong
trường hợp này, mục tiêu thông thường của kiểm định giả thuyết là kiểm định sựphù hợp.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=10 | PAGE_RAW=10 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT THỐNG KÊ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Một quy trình dẫn đến quyết định về một giả thuyết cụ thể được gọi là kiểm định giả thuyết.

- Các quy trình kiểm định giả thuyết dựa trên việc sử dụng thông tin trong một mẫu ngẫu nhiên lấy

từ tổng thể mà ta quan tâm:

- Nếu thông tin này phù hợp với giả thuyết, thì ta sẽ không bác bỏgiả thuyết.

- Nếu thông tin này không phù hợp với giả thuyết, thì ta sẽ kết luận rằng giả thuyết là sai.

- Nhấn mạnh rằng tính đúng đắn hay sai lầm của một giả thuyết cụ thể không bao giờcó thể

được biết chắc chắn, trừkhi chúng ta kiểm tra toàn bộ tổng thể. Điều này thường là không thể
xảy ra trong hầu hết các tình huống thực tế.

- Để xây dựng quy tắc kiểm định giả thuyết trong chương này, giả thuyết H0 sẽ luôn được nêu sao

cho nó chỉđịnh một giá trịchính xác của tham số, như phát biểu trong (1).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=11 | PAGE_RAW=11 -->
# [TITLE] TIÊU CHUẨN KIỂM ĐỊNH. MỨC Ý NGHĨA. MIỀN BÁC BỎ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Quy tắc kiểm định giả thuyết thống kê dựa trên hai nguyên lý sau:

- Nguyên lý xác suất nhỏ: “Nếu một sựkiện có xác suất rất nhỏthì trong một lần thực hiện
phép thửsựkiện đó coi như không xảy ra”.

- Phương pháp phản chứng: “Để bác bỏ A ta giả sử A đúng, nếu A đúng dẫn đến một điều vô
lý thì bác bỏ A”.

- Phương pháp chung để kiểm định một giả thuyết thống kê:

- Giả sử giả thuyết H0 đúng. Trên cơ sởđó xây dựng một sựkiện A nào đó, sao cho xác suất
xảy ra A bằng \alpha bé đến mức có thể sử dụng nguyên lý xác suất nhỏ, tức là có thể coi A
không xảy ra trong phép thửvềsựkiện này.

- Thực hiện một phép thửđối với sựkiện A: (1) Nếu A xảy ra thì bác bỏgiả thuyết H0. (2)
Nếu A không xảy ra thì chưa có cơ sởđểbác bỏgiả thuyết H0.

- Các bước tiến hành:

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=12 | PAGE_RAW=12 -->
# [TITLE] TIÊU CHUẨN KIỂM ĐỊNH. MỨC Ý NGHĨA. MIỀN BÁC BỎ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
(1) Giả sử cần kiểm định giả cặp giả thuyết {H0, H1} phát biểu về tham số\theta của biến ngẫu nhiên

gốc X. Từ biến ngẫu nhiên X, lập mẫu ngẫu nhiên W_{X} = (X_1, X_2, \dots , X_n) kích thước n và
chọn một thống kê thích hợp phụthuộc vào tham số\theta

G(X, \theta) = g(X_1, X_2, \dots , X_n; \theta)
(2)

sao cho, nếu giả thuyết H0 là đúng thì phân phối xác suất của G hoàn toàn xác định.

(2) Với một giá trịthực \alpha bé gần 0 cho trước, dựa vào phân phối xác suất đã xác định của thống kê

G, tìm miền W\alpha sao cho

### [FORMULA]
P(G ∈W\alpha|H0) = \alpha.
(3)

Vì \alpha rất nhỏ, nên theo nguyên lý xác suất nhỏ, có thể coi G không nhận giá trịtrong miền W\alpha
đối với một lần thực hiện phép thử.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=13 | PAGE_RAW=13 -->
# [TITLE] TIÊU CHUẨN KIỂM ĐỊNH. MỨC Ý NGHĨA. MIỀN BÁC BỎ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
(3) Thực hiện một phép thửđối với mẫu ngẫu nhiên W_{X} = (X_1, X_2, \dots , X_n) ta thu được mẫu cụ

thể W_{x} = (x_1, x_2, \dots , x_n) và tính được giá trịcụ thể của G trong (2), gọi là giá trịquan sát của
tiêu chuẩn kiểm định, hay thống kê kiểm định, ký hiệu là gqs.

(4) Xét xem giá trịquan sát gqs có thuộc miền W\alpha hay không để kết luận.

(a) Nếu gqs ∈W\alpha thì bác bỏgiả thuyết H0 thừa nhận H1.
(b) Nếu gqs /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=14 | PAGE_RAW=14 -->
# [TITLE] TIÊU CHUẨN KIỂM ĐỊNH. MỨC Ý NGHĨA. MIỀN BÁC BỎ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Thống kê G được gọi là tiêu chuẩn kiểm định.

- Xác suất \alpha được gọi là mức ý nghĩa của kiểm định (thông thường yêu cầu \alpha \le0, 05).

- Miền W\alpha được gọi là miền bác bỏgiả thuyết H0 với mức ý nghĩa \alpha.

Với cùng mức ý nghĩa \alpha đối với một tiêu chuẩn kiểm định G có thể có vô số miền bác bỏgiả thuyết
H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=15 | PAGE_RAW=15 -->
# [TITLE] TIÊU CHUẨN KIỂM ĐỊNH. MỨC Ý NGHĨA. MIỀN BÁC BỎ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
Ví dụ2

- Xét tình huống trong Ví dụ1.

- Giả thuyết H0: trọng lượng trung bình là 30 gam; đối thuyết H1: trọng lượng trung bình
không bằng 30 gam.

### [FORMULA]
- Nghĩa là, ta muốn kiểm tra cặp giả thuyết {H0 : \mu = 30; H1 : \mu\neq 30}.

- Giả sử ta cân thửn = 10 sản phẩm do nhà máy này sản xuất và trọng lượng trung bình của

10 sản phẩm này là x. Trung bình mẫu x là một ước lượng điểm cho trọng lượng trung bình \mu
của sản phẩm của nhà máy.

- Nếu giá trịtrung bình mẫu x gần với giá trịgiả thuyết \mu = 30 thì không xung độ t với
giả thuyết H0 rằng trọng lượng trung bình thực sựlà 30 gam.

- Nếu trung bình mẫu x khác đáng kểso với 30 sẽ là bằng chứng ủng hộcho đối thuyết H1.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=16 | PAGE_RAW=16 -->
# [TITLE] TIÊU CHUẨN KIỂM ĐỊNH. MỨC Ý NGHĨA. MIỀN BÁC BỎ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Giá trịtrung bình mẫu có thể có nhiều giá trịkhác nhau.

### [FORMULA]
- Giả sử, nếu 28, 5 \lex \le31, 5 thì ta sẽ không bác bỏgiả thuyết H0 : \mu = 30.

### [FORMULA]
- Nếu hoặc x < 28, 5 hoặc x > 31, 5 thì ta sẽ bác bỏgiả thuyết H0 và ủng hộđối thuyết
H1 : \mu\neq 30 (xem Hình 1).

- Các giá trịcủa x nhỏhơn 28, 5 và lớn hơn 31, 5 tạo thành miền bác bỏgiả thuyết H0, trong khi

tất cả các giá trịnằm trong khoảng 28, 5 \lex \le31, 5 tạo thành một miền mà chúng ta sẽ không
bác bỏgiả thuyết H0. Theo quy ước, đây thường được gọi là miền chấp nhận.

- Các ranh giới giữa các miền bác bỏgiả thuyết H0 và miền chấp nhận được gọi là các giá trịtới

hạn. Trong ví dụnày, các giá trịtới hạn là 28, 5 và 31, 5.

- Thông thường, người ta sẽ nêu kết luận liên quan đến giả thuyết H0. Do đó:

- Bác bỏH0 để ủng hộH1 nếu thống kê kiểm định nằm trong miền bác bỏgiả thuyết H0.

- Không bác bỏH0 nếu trái lại.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=17 | PAGE_RAW=17 -->
# [TITLE] TIÊU CHUẨN KIỂM ĐỊNH. MỨC Ý NGHĨA. MIỀN BÁC BỎ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
x_30
28, 5
31, 5

Bác bỏH0
\mu\neq 30 gam
\mu\neq 30 gam

Bác bỏH0
Không bác bỏH0

\mu = 30 gam

### [FORMULA]
Hình 1: Tiêu chí ra quyết định khi kiểm định cặp giả thuyết {H0 : \mu = 30; H1 : \mu\neq 30}

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=18 | PAGE_RAW=18 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
Quy trình ra quyết định này có thể dẫn đến một trong hai kết luận sai.

Ví dụ3

Xét tình huống trong Ví dụ1.

- Giả sử, trọng lượng trung bình thực sựcủa sản phẩm của nhà máy là 30 gam. Tuy nhiên, đối

với các mẫu sản phẩm được chọn ngẫu nhiên để cân thửnghiệm, có thể giá trịcủa thống kê
thửnghiệm rơi vào miền bác bỏgiả thuyết H0. Vì thế, ta sẽ bác bỏgiả thuyết H0 và ủng hộ
đối thuyết H1, trong khi thực tế, H0 thực sựđúng. Loại kết luận sai này được gọi là sai lầm
loại I.

- Bây giờgiảsửrằng trọng lương trung bình thực tếkhác với 30 gam, nhưng giá trịtrung bình

mẫu lại nằm trong vùng chấp nhận. Trong trường hợp này, chúng ta sẽ không bác bỏH0
trong khi nó sai. Kiểu kết luận sai này được gọi là sai lầm loại II.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=19 | PAGE_RAW=19 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
### [DEFINITION] Định nghĩa 2 (Sai lầm loại I)

Sai lầm loại I là sai lầm mà ta bác bỏgiả thuyết H0 trong khi H0 đúng.

Xác suất sai lầm loại I chính là \alpha.

### [FORMULA]
P(G ∈W\alpha|H0) = \alpha.
(4)

### [DEFINITION] Định nghĩa 3 (Sai lầm loại II)

Sai lầm loại II là sai lầm mà ta thừa nhận giả thuyết H0 trong khi H0 sai.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=20 | PAGE_RAW=20 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
Ví dụ4 (Tính xác suất sai lầm loại I)

Trong Ví dụ3, sai lầm loại I sẽ xảy ra khi x < 28, 5 hoặc x > 31, 5, trong khi trọng lượng trung
bình của sản phẩm thực sựlà \mu = 30 gam.

- Giả sử trọng lượng sản phẩm có phân phối

xấp xỉphân phối chuẩn với độ lệch chuẩn
là \sigma = 2, 5 gam.

- Khi đó, phân phối xác suất của trung bình

mẫu X xấp xỉchuẩn với giá trịtrung bình
\mu = 30 và độ lệch chuẩn
\sigma/√n = 2, 5/

√

10 = 0, 79.

- Xác suất sai lầm loại I bằng tổng diện tích

các miền được tô bóng trong Hình 2:

\mu = 30

\alpha/2
\alpha/2

31, 5
28, 5
x

### [FORMULA]
Hình 2: Miền bác bỏgiả thuyết
H0 : \mu = 30; H1 : \mu\neq 30 và n = 10

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=21 | PAGE_RAW=21 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Xác suất sai lầm loại I là

\alpha = P

(X < 28, 5)

(\mu = 30)

+ P

(X > 31, 5)

(\mu = 30)

.

- Hay

\alpha = Φ

28, 5 −30

0, 79

+ 1 −Φ

31, 5 −30

0, 79

= 2[1 −Φ(1, 9)] = 2 × (1 −0, 971283) = 0, 057434.

- Xác suất này ngụý rằng 5, 7434% của tất cả các mẫu ngẫu nhiên sẽ dẫn đến việc bác bỏgiả

thuyết H0 khi trọng lượng trung bình thật thực sựlà 30 gam.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=22 | PAGE_RAW=22 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Từ Hình 2, ta có thể làm giảm xác suất sai lầm loại I bằng cách mởrộng miền chấp nhận. Chẳng

hạn, nếu ta đặt các giá trịtới hạn là 28 và 32, thì bằng cách tương tựtrên ta tìm được

\alpha = Φ

28 −30

0, 79

+ 1 −Φ

32 −30

0, 79

= 2[1 −Φ(2, 53)] = 2 × (1 −0, 994297) = 0, 011406.

- Ta cũng có thể giảm xác suất sai lầm loại I trong Ví dụ4 bằng cách tăng kích thước mẫu.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=23 | PAGE_RAW=23 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
Ví dụ5 (Ảnh hưởng của kích thước mẫu)

Trong Ví dụ4 thay n = 10 bằng n = 16 thì \sigma/√n = 2, 5/

√

16 = 0, 625 và sử dụng miền bác bỏgiả
thuyết H0 ban đầu như trong Hình 1, ta tính được

\alpha = Φ

28, 5 −30

0, 625

+ 1 −Φ

31, 5 −30

0, 625

= 2[1 −Φ(2, 4)] = 2 × (1 −0, 991802) = 0, 016396.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=24 | PAGE_RAW=24 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Trong quá trình đánh giá một quy trình kiểm định giả thuyết, điều quan trọng là phải xét đến xác

suất sai lầm loại II, được ký hiệu là \beta:

### [FORMULA]
\beta = P(G /∈W\alpha|H1) = 1 −P(G ∈W\alpha|H1).
(5)

- Để tính \beta, ta phải có đối thuyết cụ thể, nghĩa là, ta phải có một giá trịcụ thể của \mu.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=25 | PAGE_RAW=25 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
Ví dụ6 (Tính xác suất sai lầm loại II)

### [FORMULA]
Trong Ví dụ2, giả sử để bác bỏgiả thuyết H0 : \mu = 30 thì trọng lượng trung bình phải lớn hơn 32
gam hoặc nhỏhơn 28 gam.

- Ta có thể tính xác suất sai lầm loại II, \beta,

với các giá trị\mu = 32 và \mu = 28 và sử dụng
kết quả này để cho biết xem quy trình
kiểm định sẽ được thực hiện thếnào nếu ta
muốn phát hiện sai lầm?

- Do tính đối xứng, ta chỉcần tính một

### [FORMULA]
trong hai trường hợp, giả sử, tính xác suất
chấp nhận giả thuyết H0 : \mu = 30 gam khi
giá trịtrung bình thực là \mu = 32 gam.

x_32
34
24
30
28

### [FORMULA]
H0 : \mu = 30
H1 : \mu = 32

Hình 3: Xác suất mắc sai lầm loại II khi
\mu = 32 và n = 10

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=26 | PAGE_RAW=26 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Hình 3 giúp ta phân tích việc tính xác suất sai lầm loại II. Phân phối chuẩn ở hình bên trái là

### [FORMULA]
phân phối xác suất của thống kê X khi giả thuyết H0 : \mu = 30 là đúng và phân phối chuẩn ở hình
bên phải là phân phối xác suất của X khi đối thuyết H1 là đúng và giá trịtrung bình là 32.

- Sai lầm loại II sẽ xuất hiện nếu giá trịtrung bình mẫu X nằm trong khoảng 28, 5 đến 31, 5 (ranh

giới miền chấp nhận) khi \mu = 32. Do đó, từ Hình 3,

\beta = P

(28, 5 \leX \le31, 5)

(\mu = 32)

.

- Hay

\beta = Φ

31, 5 −32

0, 79

−Φ

28, 5 −32

0, 79

= Φ(−0, 63) −Φ(−4, 43) = 0, 99997 −0, 735653 = 0, 264314.

### [FORMULA]
- Do đó, nếu ta kiểm tra giả thuyết H0 : \mu = 30 với đối thuyết H1 : \mu\neq 30, kích thước mẫu quan

sát n = 10 và giá trịtrung bình thực tếlà \mu = 32 thì xác suất không bác bỏgiả thuyết sai H0 là
0, 264314.

- Vì tính đối xứng, nên nếu giá trịthực của giá trịtrung bình là \mu = 28, thì giá trịcủa \beta cũng sẽ là

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=27 | PAGE_RAW=27 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Xác suất sai lầm loại II sẽ tăng khi giá trị

thực của \mu gần với giá trịgiả thuyết H0.

- Ví dụ, xem Hình 4, giá trịthực của trung

### [FORMULA]
bình là \mu = 30, 5 và giá trịgiả thuyết là
H0 : \mu = 30. Giá trịthực của \mu là rất gần 30
và giá trịcủa \beta là

\beta = P

(28, 5 \leX \le31, 5)

(\mu = 30, 5)

.

- Từ đó,

\beta = Φ

31, 5 −30, 5

0, 79

−Φ

28, 5 −30, 5

0, 79

= 0, 897958 + 0, 994297 −1 = 0, 892255.

Ta thấy khi giá trịtrung bình thực là
\mu = 30, 5 gam thì xác suất sai lầm loại II cao

hơn nhiều so với trường hợp trung bình là
\mu = 32 gam.

x_32
34
24
30
28

### [FORMULA]
H0 : \mu = 30
H1 : \mu = 30.5

Hình 4: Xác suất mắc sai lầm loại II khi
\mu = 30, 5 và n = 10

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=28 | PAGE_RAW=28 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Trong nhiều tình huống thực tế, ta sẽ không quan tâm đến sai lầm loại II nếu giá trịtrung bình

“gần” với giá trịđược chỉđịnh trong giả thuyết H0.

- Ta sẽ quan tâm nhiều hơn đến việc phát hiện sựkhác biệt lớn giữa giá trịtrung bình thực và giá

trịđược chỉđịnh trong giả thuyết H0.

- Xác suất sai lầm loại II cũng phụthuộc vào kích thước mẫu n.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=29 | PAGE_RAW=29 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
Ví dụ7 (Ảnh hưởng của kích thước mẫu)

### [FORMULA]
Giả sử giả thuyết H0 : \mu = 30 gam và giá trịthực của giá trịtrung bình là \mu = 32.

- Cho n = 16. Phân phối chuẩn ở hình bên

trái, phải Hình 5 là phân phối của X khi
\mu = 30 và \mu = 32 tương ứng.

- Xác suất sai lầm loại II là

\beta = P

(28, 5 \leX \le31, 5)

(\mu = 32)

.

- Với n = 16 thì độ lệch chuẩn của X là

\sigma/√n = 2, 5/

√

16 = 0, 625. Do đó,

\beta = Φ

31, 5 −32

0, 625

−Φ

28, 5 −32

0, 625

x_32
34
24
30
28

### [FORMULA]
H0 : \mu = 30
H1 : \mu = 32

Hình 5: Xác suất sai lầm loại II khi \mu = 32
và n = 16

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=30 | PAGE_RAW=30 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Với \mu = 32 và n = 10 ta đã tìm được \beta = 0, 264314; như vậy, khi kích thước mẫu tăng đã làm

giảm xác suất sai lầm loại II.

- Bằng một và i phép tính tương tựta nhận được kết quả trong bảng sau. Các giá trịtới hạn được

điều chỉnh để nhận được xác suất sai lầm loại I bằng nhau khi n = 10 và n = 16.

Miền chấp nhận
Kích thước mẫu
\alpha
\beta tại \mu = 32
\beta tại \mu = 30, 5
28, 50 < x < 31, 50
10
0, 0576
0, 2643
0, 8923
28, 00 < x < 32, 00
10
0, 0114
0, 5000
0, 9705
28, 81 < x < 31, 19
16
0, 0576
0, 0966
0, 8606
28, 42 < x < 31, 58
16
0, 0114
0, 2515
0, 9578

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=31 | PAGE_RAW=31 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
Từ bảng này cho ta bốn nhận xét quan trọng sau đây:

(1) Kích thước của miền bác bỏgiả thuyết H0 và do đó xác suất sai lầm loại I, luôn có thể được giảm

xuống bằng cách lựa chọn các giá trịtới hạn thích hợp.

(2) Sai lầm loại I và loại II có liên quan với nhau. Việc giảm xác suất của loại sai lầm này luôn làm

tăng xác suất của loại sai lầm kia khi kích thước mẫu n không thay đổi.

(3) Kích thước mẫu tăng lên sẽ làm giảm \beta, với điều kiện \alpha không đổi.

(4) Khi giả thuyết H0 là sai, \beta tăng khi giá trịthực của tham số càng gần với giá trịđược giả thuyết

trong H0. Giá trịcủa \beta giảm khi sựkhác nhau giữa giá trịtrung bình thực và giá trịgiả thuyết
tăng lên.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=32 | PAGE_RAW=32 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Nhìn chung, xác suất sai lầm loại I, \alpha, sẽ kiểm soát được bằng cách lựa chọn miền bác bỏgiả

thuyết H0. Do đó, chúng ta thường dễdàng lựa chọn xác suất sai lầm loại I ở(hoặc gần) bất kỳ
một giá trịmong muốn nào. Vì ta có thể trực tiếp kiểm soát được xác suất bác bỏgiả thuyết H0
trong khi nó đúng, nên ta luôn coi việc bác bỏgiả thuyết H0 là một kết luận mạnh mẽ.

- Vì ta có thể kiểm soát được xác suất sai lầm loại I (hay mức ý nghĩa của kiểm định giả thuyết

thống kê), nên một câu hỏi hợp lý đặt ra là ta nên sử dụng giá trịnào.

- Xác suất sai lầm loại I là thước đo mức độ rủi ro, cụ thể là mức độ rủi ro khi kết luận rằng giả

thuyết H0 là sai khi thực tếkhông phải như vậy. Do đó, giá trị\alpha được chọn để phản ánh hậu quả
(kinh tế, xã hội v.v..) của việc bác bỏsai giả thuyết H0.

- Một quy trình được sử dụng rộng rãi trong kiểm định giả thuyết là sử dụng xác suất sai lầm loại I

hoặc mức ý nghĩa là \alpha = 5%. Giá trịnày đã thay đổi theo kinh nghiệm và có thể không phù hợp
với mọi tình huống.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=33 | PAGE_RAW=33 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Xác suất sai lầm loại II, \beta, không phải là hằng số mà phụthuộc vào giá trịthực của tham số. Nó

cũng phụthuộc vào kích thước mẫu mà ta đã chọn.

- Vì xác suất sai lầm loại II, \beta, là hàm của cả kích thước mẫu và mức độ giả thuyết H0 sai, nên

thông thường người ta coi việc quyết định chấp nhận H0 là một kết luận yếu, trừkhi ta biết
rằng \beta là nhỏcó thể chấp nhận được.

- Do đó, thay vì nói rằng ta “chấp nhận H0”, thì chúng ta dùng thuật ngữ“chưa có cơ sởbác bỏ

H0”. Chưa có cơ sởbác bỏH0 ngụý rằng chúng ta chưa tìm thấy đủbằng chứng để bác bỏH0,
tức là đưa ra một tuyên bốmạnh mẽ. Chưa có cơ sởbác bỏH0 không nhất thiết có nghĩa là có
xác suất cao rằng H0 là đúng. Nó có thể chỉcó nghĩa là cần nhiều dữliệu hơn để đi đến một kết
luận mạnh mẽ. Điều này có thể có ý nghĩa quan trọng đối với việc xây dựng các giả thuyết.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=34 | PAGE_RAW=34 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Có một phép tương tựhữu ích giữa kiểm định giả thuyết và phiên tòa xét xửbằng bồi thẩm đoàn.

Trong phiên tòa, bị cáo được coi là vô tội (điều này giống như việc cho rằng giả thuyết H0 là
đúng).

- Nếu tìm thấy bằng chứng mạnh mẽngược lại, bị cáo được tuyên bốlà có tội (chúng ta bác bỏgiả

thuyết không). Nếu không có đủbằng chứng, bị cáo được tuyên bốlà không có tội. Điều này
không giống như việc chứng minh bị cáo vô tội và do đó, giống như không bác bỏđược giả thuyết
không, đây là một kết luận yếu.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=35 | PAGE_RAW=35 -->
# [TITLE] SAI LẦM LOẠI I. SAI LẦM LOẠI II

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Khi kiểm tra bất kỳ giả thuyết thống kê nào, bốn tình huống khác nhau sẽ xác định xem quyết

định cuối cùng là đúng hay sai. Các tình huống này được trình bày trong Bảng 1.

- Vì quyết định của chúng ta dựa trên các biến ngẫu nhiên, nên xác suất có thể được liên kết với sai

lầm loại I và sai lầm loại II trong Bảng 1.

XXXXXXXXXXX
Quyết định

Thực tế
H0 đúng
H0 sai

Bác bỏH0
Sai lầm loại I
Quyết định đúng
Xác suất bằng \alpha
Xác suất bằng 1 −\beta
Không bác bỏH0
Quyết định đúng
Sai lầm loại II
Xác suất bằng 1 −\alpha
Xác suất bằng \beta

Bảng 1: Bốn tình huống có thể xảy ra trong kiểm định giả thuyết thống kê

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=36 | PAGE_RAW=36 -->
# [TITLE] HIỆU LỰC CỦA KIỂM ĐỊNH

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Một khái niệm quan trọng mà ta sẽ sử dụng trong kiểm định giả thuyết thống kê là hiệu lực.

- Từ(5), xác suất bác bỏgiả thuyết H0 nếu nó sai là

### [FORMULA]
P(G ∈W\alpha|H1) = 1 −\beta,

nó chính là xác suất “không mắc sai lầm loại II”. Xác suất này gọi là hiệu lực của kiểm định.

### [DEFINITION] Định nghĩa 4 (Hiệu lực)

Hiệu lực của kiểm định giả thuyết thống kê là xác suất bác bỏgiả thuyết H0 khi đối thuyết H1 là
đúng.

Ta thường đánh giá các bài toán kiểm định giả thuyết thống kê bằng cách so sánh các hiệu lực của
chúng.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=37 | PAGE_RAW=37 -->
# [TITLE] HIỆU LỰC CỦA KIỂM ĐỊNH

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
Ví dụ8

### [FORMULA]
Trong Ví dụ1, ta quan tâm đến trọng lượng trung bình của sản phẩm với giả thuyết H0 : \mu = 30
gam so với H1 : \mu\neq 30 gam.

- Giả sử giá trịthực của trọng lượng trung bình là \mu = 32 gam. Khi n = 10, ta tìm được

\beta = 0, 264314, do đó, hiệu lực của kiểm định này là 1 −\beta = 0, 735659 khi \mu = 32.

- Hiệu lực là một thước đo mô tảngắn gọn về độnhạy của một bài toán kiểm định giả thuyết

thống kê, trong đó, độ nhạy có nghĩa là khảnăng kiểm tra để phát hiện ra sựkhác biệt.

- Trong ví dụnày, độ nhạy của kiểm tra để phát hiện sựkhác biệt giữa trọng lượng trung bình

### [FORMULA]
30 gam và 32 gam là 0, 735659. Tức là, nếu giá trịtrung bình thực là 32 gam, kiểm tra này sẽ
bác bỏH0 : \mu = 30 và “phát hiện” sựkhác biệt này 73, 5659%. Nếu giá trịhiệu lực này được
đánh giá là quá thấp, ta có thể tăng \alpha hoặc kích thước mẫu n.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=38 | PAGE_RAW=38 -->
# [TITLE] HIỆU LỰC CỦA KIỂM ĐỊNH

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.2 Quy tắc kiểm định giả thuyết thống kê

## [CONTENT]
- Như đã thảo luận ở trên, một kiểm định giả thuyết thống kê lý tưởng là tìm được một tiêu chuẩn

kiểm định làm cực tiểu cả hai loại xác suất sai lầm. Tuy nhiên, điều đó là không thực hiện được.

- Trong thống kê, ta cốgắng tìm một tiêu chuẩn kiểm định cho phép khống chếxác suất sai lầm

loại I ở một mức \alpha bé gần 0 chấp nhận được, đồng thời, tiêu chuẩn kiểm định này có xác suất
mắc sai lầm loại II càng bé càng tốt.

- Khi kiểm định giả thuyết thống kê, với mức ý nghĩa \alpha đã chọn và một mẫu cụ thể

W_{x} = (x_1, x_2, \dots , x_n) kích thước n đã xác định, vấn đềcòn lại là trong vô số miền bác bỏgiả
thuyết H0, ta sẽ chọn một miền W\alpha sao cho xác suất sai lầm loại II là nhỏnhất hay hiệu lực của
kiểm định lớn nhất:

### [FORMULA]
P(G ∈W\alpha|H0) = \alpha và P(G ∈W\alpha|H1) = 1 −\beta →max .
(6)

- Một quy tắc kiểm định giả thuyết thống kê có tính chất nêu trên được gọi là quy tắc kiểm định

giả thuyết mạnh đều nhất. Các tiêu chuẩn kiểm định giả thuyết thống kê được xét trong các phần
dưới đây được xây dựng theo tiêu chí này.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=39 | PAGE_RAW=39 -->
# [TITLE] KIỂM ĐỊNH MỘT PHÍA. KIỂM ĐỊNH HAI PHÍA

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
- Khi xây dựng giả thuyết, ta sẽ luôn nêu giả thuyết không là một đẳng thứ c để xác suất sai lầm

loại I, \alpha, có thể được kiểm soát ở một giá trịcụ thể.

- Đối thuyết có thể là một phía hoặc hai phía, tùy thuộc vào kết luận được rút ra nếu H0 bị bác bỏ.

- Nếu mục tiêu là đưa ra một tuyên bốliên quan đến các phát biểu như lớn hơn, nhỏhơn, vượt trội

hơn, vượt quá, ít nhất v.v.., thì đối thuyết một phía là phù hợp.

- Nếu tuyên bố“không bằng” được đưa ra, thì nên sử dụng đối thuyết hai phía.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=40 | PAGE_RAW=40 -->
# [TITLE] KIỂM ĐỊNH MỘT PHÍA. KIỂM ĐỊNH HAI PHÍA

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
Ví dụ9

Trong ví dụkiểm tra trọng lượng của sản phẩm. Giả sử trọng lượng trung bình nhỏhơn 30 gam và
ta muốn chứng minh điều này bằng một kết luận mạnh mẽ. Các giả thuyết nên được đặt ra là

### [FORMULA]
H0 : \mu = 30 gam; H1 : \mu < 30 gam.

Trong trường hợp này, miền bác bỏgiả thuyết H0 nằm ở đuôi dưới của phân phối xác suất của X.
Vì việc bác bỏgiả thuyết H0 luôn là một kết luận mạnh nên tuyên bốnày của các giả thuyết sẽ
tạo ra kết quả mong muốn nếu H0 bị bác bỏ. Lưu ý rằng, mặc dù giả thuyết H0 được nêu bằng
dấu “=”, nhưng nó được hiểu là bao gồm bất kỳ giá trịnào của \mu không được chỉđịnh bởi đối
thuyết. Do đó, việc không bác bỏH0 không có nghĩa là chính xác \mu = 30 gam, mà chỉcó nghĩa là
chúng ta không có bằng chứng mạnh mẽđểủng hộcho H1.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=41 | PAGE_RAW=41 -->
# [TITLE] KIỂM ĐỊNH MỘT PHÍA. KIỂM ĐỊNH HAI PHÍA

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
Ví dụ10

Trong ví dụkiểm tra trọng lượng của sản phẩm. Giả sử rằng trọng lượng trung bình nhỏhơn 30
gam và ta muốn chứng minh điều này bằng một kết luận mạnh mẽ. Cặp giả thuyết được đặt ra là

### [FORMULA]
H0 : \mu = 30 gam; H1 : \mu < 30 gam.

Trong trường hợp này, miền bác bỏgiả thuyết H0 nằm ở đuôi dưới của phân phối xác suất của X.
Vì việc bác bỏgiả thuyết H0 luôn là một kết luận mạnh nên tuyên bốnày của các giả thuyết sẽ
tạo ra kết quả mong muốn nếu H0 bị bác bỏ. Lưu ý rằng, mặc dù giả thuyết H0 được nêu bằng
dấu “=”, nhưng nó được hiểu là bao gồm bất kỳ giá trịnào của \mu không được chỉđịnh bởi đối
thuyết. Do đó, việc không bác bỏH0 không có nghĩa là chính xác \mu = 30 gam, mà chỉcó nghĩa là
chúng ta không có bằng chứng mạnh mẽđểủng hộcho H1.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=42 | PAGE_RAW=42 -->
# [TITLE] KIỂM ĐỊNH MỘT PHÍA. KIỂM ĐỊNH HAI PHÍA

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
Trong một số bài toán thực tếmà các quy trình kiểm tra một phía được chỉđịnh, đôi khi rất khó để
chọn một công thứ c thích hợp cho đối thuyết.

Ví dụ11

Giả sử một công ty đóng chai đồuống mua loại chai thủy tinh 0, 25 lít từ một nhà sản xuất chai.
Công ty đóng chai muốn chắc chắn rằng các chai thủy tinh này đáp ứng thông số kỹthuật về áp
suất bên trong hoặc độ bền của chai. Đối với chai thủy tinh 0, 25 lít, độ bền tối thiểu là 13, 8 bar
(một đơn vịđo áp suất). Công ty đóng chai đã quyết định xây dựng quy trình kiểm tra một lô chai
cụ thể như một bài toán kiểm định giả thuyết thống kê. Có hai cặp giả thuyết khảthi cho bài toán
này, hoặc

### [FORMULA]
H0 : \mu = 13, 8 bar; H1 : \mu > 13, 8 bar
(7)

hoặc

### [FORMULA]
H0 : \mu = 13, 8 bar; H1 : \mu < 13, 8 bar.
(8)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=43 | PAGE_RAW=43 -->
# [TITLE] KIỂM ĐỊNH MỘT PHÍA. KIỂM ĐỊNH HAI PHÍA

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
- Xét cặp giả thuyết (7).

- Nếu giả thuyết H0 bị bác bỏ, thì các chai thủy tinh sẽ được đánh giá là đạt yêu cầu.

- Nếu H0 không bị bác bỏ, hàm ý là các chai không đảm bảo các thông số kỹthuật và không
nên sử dụng.

- Vì bác bỏH0 là một kết luận mạnh mẽ, nên cặp giả thuyết này buộc nhà sản xuất chai phải
“chứng minh” rằng độ bền trung bình của chai vượt quá thông số kỹthuật đưa ra.

- Xét cặp giả thuyết (8).

- Trong tình huống này, các chai sẽ được đánh giá là đạt yêu cầu trừkhi H0 bị bác bỏ.

- Nghĩa là, chúng ta kết luận rằng các chai là đạt yêu cầu trừkhi có bằng chứng mạnh mẽ
ngược lại.

Một câu hỏi được đặt ra là cặp giả thuyết nào nên được sử dụng? Câu trảlời sẽ tùy thuộc vào mục
tiêu khi phân tích tình huống.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=44 | PAGE_RAW=44 -->
# [TITLE] KIỂM ĐỊNH MỘT PHÍA. KIỂM ĐỊNH HAI PHÍA

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
- Đối với cặp giả thuyết (7), có một số khảnăng là H0 sẽ không bị bác bỏ(tức là chúng ta sẽ

quyết định rằng các chai không đạt yêu cầu), mặc dù giá trịtrung bình thực tếlớn hơn một chút
so với 13, 8 bar. Cặp giả thuyết này ngụý rằng chúng ta muốn nhà sản xuất chai chứng minh rằng
sản phẩm của họ đáp ứng hoặc vượt quá thông số kỹthuật đưa ra. Một cặp giả thuyết như vậy
có thể phù hợp nếu nhà sản xuất đã từ ng gặp khó khăn trong việc đáp ứng các thông số kỹthuật
trong quá khứhoặc nếu các cân nhắc về an toàn sản phẩm buộc chúng ta phải tuân thủchặt chẽ
thông số kỹthuật 13, 8 bar.

- Đối với cặp giả thuyết (8), có một số khảnăng là H0 sẽ được chấp nhận và các chai thủy tinh

### [FORMULA]
được đánh giá là đạt yêu cầu, mặc dù độ bền trung bình thực tếnhỏhơn một chút so với 13, 8
bar. Chúng ta sẽ kết luận rằng các chai không đạt yêu cầu chỉkhi có bằng chứng mạnh mẽcho
thấy giá trịtrung bình không vượt quá 13, 8 bar, nghĩa là khi H0 : \mu = 13, 8 bar bị bác bỏ. Cặp
giả thuyết này phù hợp khi chúng ta tương đối hài lòng với chất lượng chai thủy tinh trước đây
của nhà sản xuất và những sai lệch nhỏso với thông số kỹthuật \mu \ge13, 8 bar là không có hại.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=45 | PAGE_RAW=45 -->
# [TITLE] KIỂM ĐỊNH MỘT PHÍA. KIỂM ĐỊNH HAI PHÍA

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
- Khi xây dựng các đối thuyết một phía, chúng ta nên nhớrằng việc bác bỏH0 luôn là một kết luận

mạnh mẽ. Do đó, chúng ta nên đưa ra tuyên bốmà điều quan trọng là đưa ra một kết luận mạnh
mẽtrong đối thuyết.

- Trong các bài toán thực tế, điều này thường phụthuộc vào quan điểm và kinh nghiệm của chúng

ta với tình huống đặt ra.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=46 | PAGE_RAW=46 -->
# [TITLE] KIỂM ĐỊNH VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
- Một cách để báo cáo kết quả của kiểm định giả thuyết thống kê là tuyên bốrằng giả thuyết H0 bị

bác bỏhoặc không bị bác bỏvới mức ý nghĩa \alpha cốđịnh. Đây được gọi là kiểm định với mức ý
nghĩa cốđịnh.

- Phương pháp tiếp cận mức ý nghĩa cốđịnh để kiểm tra giả thuyết thống kê là rất tốt vì nó dẫn

trực tiếp đến các khái niệm về sai lầm loại II và hiệu lực của kiểm định, điều này có giá trịđáng kể
trong việc xác định kích thước mẫu thích hợp cần sử dụng trong bài toán kiểm định giả thuyết
thống kê.

- Tuy nhiên phương pháp này cũng có một số hạn chế.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=47 | PAGE_RAW=47 -->
# [TITLE] KIỂM ĐỊNH VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
Ví dụ12

### [FORMULA]
Trong Ví dụ2, ta có thể nói rằng H0 : \mu = 30 bị bác bỏởmức ý nghĩa \alpha = 0, 05. Tuyên bốcủa kết
luận này thường không đầy đủvì nó không cho người ra quyết định biết liệu giá trịquan sát của
tiêu chuẩn kiểm định nằm trong miền bác bỏgiả thuyết H0 hay nó nằm ở rất xa điểm tới hạn.
Hơn nữa, việc đưa ra kết luận theo cách này áp đặt mức ý nghĩa xác định cho trước đối với những
người dùng các thông tin khác nhau. Cách tiếp cận này có thể chưa đạt yêu cầu vì một số người ra
quyết định có thể không thoải mái với những rủi ro được cho bởi \alpha = 0, 05.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=48 | PAGE_RAW=48 -->
# [TITLE] P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
- Để tránh những hạn chếkhi kiểm định với mức ý nghĩa cốđịnh, phương pháp P-giá trịđã được

đưa ra và được áp dụng rộng rãi trong thực tế.

- P-giá trịlà xác suất mà tiêu chuẩn kiểm định sẽ nhận một giá trị(ít nhất là giá trịcực trị) bằng

giá trịquan sát của tiêu chuẩn kiểm định khi giả thuyết H0 là đúng.

- Do đó, P-giá trịtruyền tải nhiều thông tin có trọng lượng về bằng chứng chống lại H0 và do đó

người ra quyết định có thể đưa ra kết luận ở bất kỳ mức ý nghĩa cụ thể nào.

### [DEFINITION] Định nghĩa 5 (P-giá trị)

P-giá trịlà mức ý nghĩa nhỏnhất có thể dẫn đến việc bác bỏgiả thuyết H0 với dữliệu đã cho.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=49 | PAGE_RAW=49 -->
# [TITLE] P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
- Thông thường, ta nói tiêu chuẩn kiểm định (và dữliệu) là có ý nghĩa khi giả thuyết H0 bị bác bỏ,

do đó, ta có thể coi P-giá trịlà mức xác suất nhỏnhất mà tại đó dữliệu có ý nghĩa. Nói cách
khác, P-giá trịlà mức ý nghĩa quan sát được. Khi đã biết P-giá trị, người ra quyết định có thể
xác định mức độ quan trọng của dữliệu mà không cần nhà phân tích dữliệu áp đặt mức ý nghĩa
đã chọn trước.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=50 | PAGE_RAW=50 -->
# [TITLE] P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
Ví dụ13

Xét dữliệu trong Ví dụ2 với n = 16 và \sigma = 2, 5. Giả sử trung bình mẫu quan sát được là x = 31, 3
gam. Hình 6 cho thấy miền bác bỏgiả thuyết H0 cho phép thửnày với giá trịcủa x = 31, 3 và giá
trịđối xứng là 28, 7. P-giá trịcủa kiểm định giả thuyết thống kê trong ví dụnày là

P-giá trị= 1 −P(28, 7 < X < 31, 3) = 1 −

h

Φ

31, 3 −30, 0

2, 5/
√

16

−Φ

28, 7 −30, 0

2, 5/
√

16

i

= 1 −

Φ(2, 08) −Φ(−2, 08)

= 2 −2 × 0, 981237 = 0, 037526.

28, 7
31, 3
30
z

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=51 | PAGE_RAW=51 -->
# [TITLE] P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
### [FORMULA]
- P-giá trịcho ta biết nếu giả thuyết H0 : \mu = 30 là đúng thì xác suất lấy được mẫu ngẫu nhiên có

### [FORMULA]
giá trịtrung bình thấp nhất từ30 đến 31, 3 (hoặc đến 28, 7) là 0, 037526. Do đó, trung bình mẫu
quan sát được là 31, 3 là một sựkiện khá hiếm nếu giả thuyết H0 : \mu = 30 là thực sựđúng.

- So với mức ý nghĩa “chuẩn” 0, 05, thì P-giá trịquan sát được là nhỏhơn. Nếu ta sử dụng mức ý

### [FORMULA]
nghĩa \alpha = 0, 05, giả thuyết H0 sẽ bị bác bỏ, trong khi trên thực tế, giả thuyết H0 : \mu = 30 sẽ bị
bác bỏởbất kỳ mức ý nghĩa nào lớn hơn hoặc bằng 0, 037526.

- Điều này minh họ a Định nghĩa 5 ở trên: P-giá trịlà mức ý nghĩa nhỏnhất có thể dẫn đến việc

bác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=52 | PAGE_RAW=52 -->
# [TITLE] P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Kiểm định một phía và hai phía

## [CONTENT]
- Trong thực hành, ngay cả khi P-giá trịtính được, ta cũng so sánh nó với mức ý nghĩa xác định

trước (thường là 0, 05) để đưa ra quyết định. Tuy nhiên, khi trình bày kết quả và kết luận, thông
thường là báo cáo P-giá trịquan sát được cùng với quyết định được đưa ra liên quan đến giả
thuyết H0.

- Rõ ràng, P-giá trịcung cấp một thước đo độ tin cậy của giả thuyết H0, cụ thể là mức độ rủi ro

của quyết định không chính xác nếu bác bỏgiả thuyết H0. P-giá trịkhông phải là xác suất mà
giả thuyết H0 là sai, 1 −P cũng không phải là xác suất để giả thuyết H0 là đúng.

- Không phải lúc nào cũng dễdàng tính được P-giá trịchính xác cho một bài toán kiểm định giả

thuyết thống kê. Tuy nhiên, hầu hết các gói phần mềm thống kê hiện đại báo cáo kết quả của các
bài toán kiểm định giả thuyết thống kê đều sử dụng P-giá trị. Do đó, khi sử dụng các phần mềm
thống kê để giải bài toán kiểm định giả thuyết ta không cần định trước mức \alpha. Máy tính sẽ cho ta
biết P-giá trịcủa bài toán:

- Nếu chọn \alpha \geP-giá trịthì kết luận là “bác bỏH0”.

- Nếu chọn \alpha < P-giá trịthì kết luận là “chưa có cơ sởđểbác bỏH0”.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=53 | PAGE_RAW=53 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VÀ KHOẢNG TIN CẬY

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Mối liên hệgiữa kiểm định giả thuyết và khoảng tin cậy

## [CONTENT]
- Có một mối quan hệchặt chẽgiữa việc kiểm định một giả thuyết về bất kỳ tham số nào, ký

hiệu là \theta và khoảng tin cậy đối xứng cho \theta.

- Nếu gọi (\hat{\theta}1, \hat{\theta}2) là một khoảng tin cậy 100(1 −\alpha)% cho tham số\theta, thì kiểm định ở mức ý nghĩa

\alpha của cặp giả thuyết

### [FORMULA]
H0 : \theta = \theta0; H1 : \theta\neq \theta0

sẽ dẫn đến việc bác bỏH0 nếu và chỉnếu \theta0 không nằm trong khoảng tin cậy 100(1 −\alpha)%
(\hat{\theta}1, \hat{\theta}2).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=54 | PAGE_RAW=54 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VÀ KHOẢNG TIN CẬY

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Mối liên hệgiữa kiểm định giả thuyết và khoảng tin cậy

## [CONTENT]
Ví dụ14

### [FORMULA]
Xét Ví dụ2 với x = 31, 3; \sigma = 2, 5 và n = 16. Giả thuyết H0 : \mu = 30 đã bị bác bỏkhi sử dụng
\alpha = 0, 05. Khoảng tin cậy đối xứng cho \mu với độ tin cậy 95% tính toán được bằng cách sử dụng
công thứ c

31, 3 −1, 96 × 2, 5
√

16 < \mu < 31, 3 + 1, 96 × 2, 5
√

16

### [FORMULA]
hay 30, 075 < \mu < 32, 525. Vì giá trị\mu0 = 30 không thuộc khoảng này, nên giả thuyết H0 : \mu = 30
bị bác bỏ.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=55 | PAGE_RAW=55 -->
# [TITLE] KIỂM ĐỊNH GIẢ THUYẾT VÀ KHOẢNG TIN CẬY

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.3 Mối liên hệgiữa kiểm định giả thuyết và khoảng tin cậy

## [CONTENT]
- Mặc dù bài toán kiểm định giả thuyết và ước lượng bằng khoảng tin cậy là các thủtục tương

đương với điều kiện có liên quan đến việc ra quyết định hoặc suy luận cho \theta, nhưng mỗi thủtục
lại phục vụcho những mục tiêu khác nhau.

- Nếu khoảng tin cậy cung cấp phạm vi các giá trịcó khảnăng xảy ra với mức độ tin cậy cho trước

thì kiểm định giả thuyết cho biết các mức rủi ro khi ra quyết định.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=56 | PAGE_RAW=56 -->
# [TITLE] NHẬN XÉT

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.4 Các bước giải bài toán kiểm định giả thuyết thống kê

## [CONTENT]
- Như trên đã phân tích, ta thấy có sựkhác biệt về cách tiếp cận và triết lý giữa cách tiếp cận cổ

điển với mức ý nghĩa \alpha cốđịnh và cách tiếp cận P-giá trịtrong bài toán kiểm định giả thuyết.

- Trong cách tiếp cận P-giá trị, không có \alpha cốđịnh nào được xác định và các kết luận được rút ra

dựa trên quy mô của P-giá trịphù hợp với phán đoán chủquan của kỹsư hoặc nhà khoa họ c.
Mặc dù phần mềm máy tính hiện đại sẽ đưa ra P-giá trị, tuy nhiên, điều quan trọng là người đọc
phải hiểu cả hai cách tiếp cận để đánh giá được toàn bộ các khái niệm. Do đó, mục này sẽ trình
bày một sách ngắn gọn về các bước thủtục về bài toán kiểm định giả thuyết cho cả hai cách tiếp
cận trên.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=57 | PAGE_RAW=57 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.4 Các bước giải bài toán kiểm định giả thuyết thống kê

## [CONTENT]
1
Phát biểu giả thuyết không H0 và đối thuyết H1 thích hợp.

2
Chọn mức ý nghĩa \alpha cốđịnh.

3
Xác định một tiêu chuẩn kiểm định thích hợp và xây dựng miền bác bỏgiả thuyết H0 dựa vào \alpha.

4
Tính giá trịquan sát của tiêu chuẩn kiểm định.

5
Quyết định xem có nên bác bỏH0 hay không và báo cáo điều đó trong bối cả nh bài toán.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=58 | PAGE_RAW=58 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.4 Các bước giải bài toán kiểm định giả thuyết thống kê

## [CONTENT]
1
Phát biểu giả thuyết không H0 và đối thuyết H1 thích hợp.

2
Xác định một tiêu chuẩn kiểm định thích hợp và tính giá trịquan sát của tiêu chuẩn kiểm định.

3
Tính P-giá trịdựa trên giá trịquan sát của tiêu chuẩn kiểm định.

4
Sử dụng phán đoán dựa trên P-giá trịvà kiến thứ c của hệthống khoa họ c.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=59 | PAGE_RAW=59 -->
# [TITLE] 3.1.4 Các bước giải bài toán kiểm định giả thuyết thống kê

## [METADATA]
- **Section:** 3.1 Giả thuyết thống kê và quy tắc kiểm định
- **Subsection:** 3.1.4 Các bước giải bài toán kiểm định giả thuyết thống kê

## [CONTENT]
3.2 KIỂM ĐỊNH GIẢ THUYẾT VỀ THAM SỐ
CỦA MỘT TỔNG THỂ

- Kiểm định giả thuyết về kỳ vọng

- Kiểm định giả thuyết về phương sai

- Kiểm định giả thuyết về tỷ lệ

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=60 | PAGE_RAW=60 -->
# [TITLE] NỘI DUNG

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể

## [CONTENT]
1
3.1 Giả thuyết thống kê và quy tắc kiểm định
3.1.1 Giả thuyết thống kê
3.1.2 Quy tắc kiểm định giả thuyết thống kê
3.1.3 Kiểm định một phía và hai phía
3.1.3 Mối liên hệgiữa kiểm định giả thuyết và khoảng tin cậy
3.1.4 Các bước giải bài toán kiểm định giả thuyết thống kê
2
3.2 Kiểm định giả thuyết về tham số của một tổng thể
3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết
3.2.2 Kiểm định giả thuyết về kỳ vọng, mẫu kích thước lớn
3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết
3.2.4 Kiểm định giả thuyết về phương sai
3.2.5 Kiểm định giả thuyết về tỷ lệ
3
3.3 Kiểm định giả thuyết về tham số của hai tổng thể
3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết
3.3.2 So sánh hai kỳ vọng, hai mẫu kích thước lớn
3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết
3.3.4 So sánh hai kỳ vọng, mẫu cặp
3.3.5 So sánh hai phương sai

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=61 | PAGE_RAW=61 -->
# [TITLE] BÀI TOÁN

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
### [FORMULA]
Giả sử biến ngẫu nhiên gốc X của tổng thể có phân phối chuẩn N(\mu, \sigma^2) với V (X) = \sigma^2 đã biết còn
kỳ vọng E(X) = \mu chưa biết nhưng có cơ sởđểnêu lên giả thuyết H0 : \mu = \mu0, ở đây \mu0 là số đã biết.
Hãy kiểm định giả thuyết về kỳ vọng ở một trong ba dạng của cặp giả thuyết sau:

### [FORMULA]
1
H0 : \mu = \mu0; H1 : \mu\neq \mu0.

### [FORMULA]
2
H0 : \mu = \mu0; H1 : \mu > \mu0.

### [FORMULA]
3
H0 : \mu = \mu0; H1 : \mu < \mu0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=62 | PAGE_RAW=62 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
- Từ biến ngẫu nhiên gốc X, ta lập một mẫu ngẫu nhiên W_{X} = (X_1, X_2, \dots , X_n) kích thước n.

- Phân phối mẫu của trung bình mẫu X là phân phối chuẩn N(\mu, \sigma^2/n) và thống kê Z = X−\mu

\sigma/√n có

phân phối chuẩn tắc N(0; 1).

### [FORMULA]
- Nếu giả thuyết không H0 : \mu = \mu0 là đúng thì E(X) = \mu0 và thống kê X−\mu0

\sigma/√n có phân phối chuẩn

tắc, do đó,

P

−z\alpha/2 < X −\mu0

\sigma/√n < z\alpha/2

= 1 −\alpha

được sử dụng để xây dựng miền bác bỏgiả thuyết không H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=63 | PAGE_RAW=63 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

(2) Chọn tiêu chuẩn kiểm định

Z0 = X −\mu0

\sigma/√n .
(9)

### [FORMULA]
Nếu giả thuyết H0 : \mu = \mu0 là đúng, thì Z0 có phân phối chuẩn tắc N(0; 1).

(3) Xây dựng miền bác bỏgiả thuyết không H0 phụthuộc vào đối thuyết H1.

### [FORMULA]
(a) Kiểm định hai phía H0 : \mu = \mu0, H1 : \mu\neq \mu0. Vì Z0 ∼N(0; 1), nên với mức ý nghĩa \alpha cho

trước, giả thuyết H0 bị bác bỏnếu

P

|Z0| > z\alpha/2

### [FORMULA]
(\mu = \mu0)

= \alpha.

Do đó, miền bác bỏgiả thuyết không H0 là, xem Hình 7(a),

W\alpha = (−∞, −z\alpha/2) ∪(z\alpha/2, +∞).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=64 | PAGE_RAW=64 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
### [FORMULA]
(b) Kiểm định phía phải H0 : \mu = \mu0, H1 : \mu > \mu0. Với mức ý nghĩa \alpha cho trước, ta tìm giá trịz\alpha

sao cho

P

h

Z0 > z\alpha

### [FORMULA]
(\mu = \mu0)

i

= \alpha

và xác định được miền bác bỏgiả thuyết không H0 là, xem Hình 7(b),

W\alpha = (z\alpha, +∞).

### [FORMULA]
(c) Kiểm định phía trái H0 : \mu = \mu0, H1 : \mu < \mu0. Với mức ý nghĩa \alpha cho trước, ta tìm giá trịz\alpha sao

cho

P

h

Z0 < −z\alpha

### [FORMULA]
(\mu = \mu0)

i

= \alpha

và xác định được miền bác bỏgiả thuyết không H0 là, xem Hình 7(c),

W\alpha = (−∞; −z\alpha).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=65 | PAGE_RAW=65 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
Tóm lại, miền bác bỏgiả thuyết không H0 được xác định như sau:

### [FORMULA]
H0
H1
Miền W\alpha
\mu = \mu0
\mu\neq \mu0
(−∞, −z\alpha/2) ∪(z\alpha/2, +∞)
\mu = \mu0
\mu > \mu0
(z\alpha, +∞)
\mu = \mu0
\mu < \mu0
(−∞, −z\alpha)

trong đó, z\alpha/2 và z\alpha được xác định từ bảng giá trịhàm phân phối chuẩn tắc trong Phụlục A
Bảng 1.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=66 | PAGE_RAW=66 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
(4) Lập mẫu cụ thể W_{x} = (x_1, x_2, \dots , x_n), tính giá trịtrung bình mẫu x và tính giá trịquan sát của

tiêu chuẩn kiểm định:

z0 = x −\mu0

\sigma/√n .
(10)

(5) Xét xem z0 có thuộc W\alpha hay không để kết luận.

1
Nếu z0 ∈W\alpha thì bác bỏgiả thuyết H0.

2
Nếu z0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=67 | PAGE_RAW=67 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
−z\alpha/2
z\alpha/2
\alpha/2
\alpha/2

N(0; 1)

0
z

Miền chấp nhận

Kiểm định hai phía

(a)

z\alpha

\alpha

N(0; 1)

0
z

Miền chấp nhận

Kiểm định phía phải

(b)

−z\alpha
\alpha

N(0; 1)

0
z

Miền chấp nhận

Kiểm định phía trái

(c)

### [FORMULA]
Hình 7: Phân phối mẫu của Z0 khi H0 : \mu = \mu0 là đúng và miền bác bỏgiả thuyết H0 ứng với (a)
H1 : \mu\neq \mu0, (b) H1 : \mu > \mu0, (c) H1 : \mu < \mu0

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=68 | PAGE_RAW=68 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
Ví dụ15

Một hãng bảo hiểm thông báo rằng số tiền trung bình hãng chi trảcho khách hàng bị tai nạn ô tô
là 17 triệu đồng. Để kiểm tra lại, người ta kiểm tra ngẫu nhiên hồsơ chi trảcủa 25 khách hàng thì
thấy số tiền trung bình chi trảlà 17, 8 triệu đồng. Giả sử số tiền chi trảlà biến ngẫu nhiên có phân
phối chuẩn với độ lệch chuẩn là 5, 2 triệu đồng. Hãy kiểm định lại thông báo của hãng bảo hiểm
trên với mức ý nghĩa 5%.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=69 | PAGE_RAW=69 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
### [FORMULA]
Lời giải. Gọi X là số tiền hãng bảo hiểm chi trảcho khách hàng, X ∼N(\mu, \sigma^2) với \sigma = 5, 2 triệu
đồng. Số tiền trung bình hãng chi trảcho khách hàng là E(X) = \mu chưa biết.

### [FORMULA]
1
Cặp giả thuyết cần kiểm định là H0 : \mu = \mu0, H1 : \mu\neq \mu0 với \mu0 = 17.

2
Chọn tiêu chuẩn kiểm định Z0 = X −\mu0

### [FORMULA]
\sigma/√n . Nếu giả thuyết H0 : \mu = \mu0 là đúng thì Z0 ∼N(0; 1).

3
Với \alpha = 0, 05, thì z0,025 = 1, 96 (Bảng 1). Miền bác bỏgiả thuyết không H0 là

W\alpha = (−∞; −1, 96) ∪(1, 96; +∞).

4
Tính giá trịquan sát của tiêu chuẩn kiểm định với n = 25, x = 17, 8 và \sigma = 5, 2,

z0 = x −\mu0

\sigma/√n = 17, 8 −17

5, 2/
√

25 ≈0, 7692.

5
Vì z0 = 0, 7692 /∈W\alpha nên chưa có cơ sởđểbác bỏgiả thuyết H0. Do đó, chưa có cơ sởđểbác
bỏthông báo của hãng bảo hiểm với mức ý nghĩa 5%.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=70 | PAGE_RAW=70 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
Ví dụ16

Nếu máy móc hoạt độ ng bình thường thì trọng lượng sản phẩm là biến ngẫu nhiên có phân phối
chuẩn với trọng lượng trung bình là 100 gam, độ lệch chuẩn là 2 gam. Qua một thời gian sản xuất
người ta nghi ngờtrọng lượng sản phẩm có xu hướng tăng lên, cân thử100 sản phẩm thì trọng
lượng trung bình của chúng là 100,4 gam. Với mức ý nghĩa \alpha = 5% hãy kết luận về điều nghi ngờ
trên.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=71 | PAGE_RAW=71 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
Lời giải. Gọi X là trọng lượng sản phẩm thì X ∼N(\mu; \sigma^2) với \sigma = 2 gam.

### [FORMULA]
1
Cặp giả thuyết cần kiểm đinh là H0 : \mu = \mu0, H1 : \mu > \mu0 với \mu0 = 100.

2
Chọn tiêu chuẩn kiểm định Z0 = X −\mu0

### [FORMULA]
\sigma/√n . Nếu giả thuyết không H0 : \mu = \mu0 là đúng thì

Z0 ∼N(0; 1).

3
Với \alpha = 0, 05, thì z0,05 = 1, 645 (Bảng 1). Miền bác bỏgiả thuyết H0 là

W\alpha = (1, 645; +∞).

4
Tính giá trịquan sát của tiêu chuẩn kiểm định với n = 100, x = 100, 4 và \sigma = 2,

z0 = x −\mu0

\sigma/√n = 100, 4 −100

2/
√

100
= 2.

5
Vì z0 = 2 ∈W\alpha nên bác bỏgiả thuyết H0. Tức là điều nghi ngờnói trên là có cơ sởvới mức ý
nghĩa 5%.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=72 | PAGE_RAW=72 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

### [FORMULA]
(2) Chọn tiêu chuẩn kiểm định như trong (9). Nếu giả thuyết H0 : \mu = \mu0 là đúng, thì Z0 trong (9)

có phân phối chuẩn tắc N(0; 1).

(3) Lập mẫu cụ thể W_{x} = (x_1, x_2, \dots , x_n), tính giá trịtrung bình mẫu x và tính giá trịquan sát của

tiêu chuẩn kiểm định z0 theo (10).

(4) Tìm P-giá trịdựa vào z0 và phụthuộc vào đối thuyết H1 như sau:

### [FORMULA]
(a) Kiểm định hai phía H0 : \mu = \mu0, H1 : \mu\neq \mu0. Vì tính đối xứng của hàm phân phối chuẩn tắc, nên

P-giá trịlà, xem minh họ a ở Hình 8(a),

P = 2

1 −Φ(|z0|)

.
(11)

### [FORMULA]
(b) Kiểm định phía phải H0 : \mu = \mu0, H1 : \mu > \mu0. Vì bài toán kiểm định phải nên chỉcác giá trịx

lớn hơn \mu0 mới phù hợp với đối thuyết H1. Do đó, P-giá trịtrong trường hợp này, minh họ a ở
Hình 8(b), là:

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=73 | PAGE_RAW=73 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
### [FORMULA]
(c) Kiểm định phía trái H0 : \mu = \mu0, H1 : \mu < \mu0. Vì bài toán kiểm định trái nên chỉcác giá trịx nhỏ

hơn \mu0 mới phù hợp với đối thuyết H1. Do đó, P-giá trịtrong trường hợp này, mình họ a ở Hình
8(c), là:

P = Φ(z0).
(13)

(5) Nếu \alpha \geP-giá trịthì kết luận là “bác bỏH0” còn nếu \alpha < P-giá trịthì kết luận là “chưa có cơ sở

để bác bỏH0”.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=74 | PAGE_RAW=74 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
−z0
z0

N(0; 1)

0
z

P = 2[1 −Φ(|z0|)]

Kiểm định hai phía

(a)

z0

N(0; 1)

0
z

P = Φ(z0)

Kiểm định phía phải

(b)

−z0

N(0; 1)

0
z

P = 1 −Φ(z0)

Kiểm định phía trái

(c)

### [FORMULA]
Hình 8: P-giá trịkhi H0 : \mu = \mu0 là đúng ứng với (a) H1 : \mu\neq \mu0, (b) H1 : \mu > \mu0, (c) H1 : \mu < \mu0

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=75 | PAGE_RAW=75 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
### [FORMULA]
Giả thuyết không
H0 : \mu = \mu0
Tiêu chuẩn kiểm định
Z0 = X−\mu0

### [FORMULA]
\sigma/√n
Đối thuyết
P-giá trị
Miền bác bỏH0 với mức ý nghĩa cốđịnh
H1 : \mu\neq \mu0
P = 2[1 −Φ(|z0|)]
z0 > z\alpha/2 hoặc z0 < −z\alpha/2
H1 : \mu > \mu0
P = 1 −Φ(z0)
z0 > z\alpha
H1 : \mu < \mu0
P = Φ(z0)
z0 < −z\alpha

Bảng 2: P-giá trịvà miền bác bỏgiả thuyết H0 cho những tình huống được thể hiện trong Hình 7 và 8

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=76 | PAGE_RAW=76 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
Ví dụ17

Trọng lượng trung bình của một loại sản phẩm do một nhà máy sản xuất theo quy định là 30 gam.
Giả sử trọng lượng sản phẩm là biến ngẫu nhiên có phân phối chuẩn với độ lệch chuẩn là \sigma = 2
gam. Đoàn kiểm tra quyết định chỉđịnh xác suất sai lầm loại I (hay mức ý nghĩa) là \alpha = 0, 05 và
chọn một mẫu ngẫu nhiên kích thước n = 25 sản phẩm và thu được trọng lượng trung bình là
x = 31, 3 gam. Với dữliệu này có thể xem trọng lượng trung bình của sản phẩm là 30 gam không?

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=77 | PAGE_RAW=77 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
### [FORMULA]
Lời giải. Gọi X là trọng lượng của sản phẩm, thì X ∼N(\mu, \sigma^2 với \sigma = 2. Tham số quan tâm trong ví
dụnày là trọng lượng trung bình của sản phẩm E(X) = \mu chưa biết.

### [FORMULA]
1
Cặp giả thuyết cần kiểm định là H0 : \mu = 30 gam, H1 : \mu\neq 30 gam.

2
Chọn tiêu chuẩn kiểm định Z0 = X−\mu0

### [FORMULA]
\sigma/√n . Nếu giả thuyết H0 : \mu = \mu0 là đúng thì Z0 ∼N(0; 1).

3
Từ sốliệu đầu bài với n = 25, \mu0 = 30, \sigma = 2, x = 31, 3 suy ra

z0 = x −\mu0

\sigma/√n = 31, 3 −30

2/
√

25
= 3, 25.

4
Từ z0 = 3, 25 suy ra

P-giá trị= 2[1 −Φ(3, 25)] = 2 × (1 −0, 999423) = 0, 00115.

### [FORMULA]
Vì P-giá trị= 0, 00115 < 0, 05. Do đó, bác bỏH0 : \mu = 30 với mức ý nghĩa \alpha = 0, 05.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=78 | PAGE_RAW=78 -->
# [TITLE] SAI LẦM LOẠI II VÀ KÍCH THƯỚC MẪU

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
- Xét cặp giả thuyết

### [FORMULA]
H0 : \mu = \mu0; H1 : \mu\neq \mu0.

### [FORMULA]
- Giả sử giả thuyết H0 : \mu = \mu0 là sai và giá trịđúng của \mu là \mu = \mu0 + \delta, \delta > 0.

- Khi đó tiêu chuẩn kiểm định Z0 được viết thành

Z0 = X −\mu0

\sigma/√n = X −(\mu0 + \delta)

\sigma/√n
+ \delta√n

\sigma
(14)

- Phân phối mẫu của Z0 khi H1 đúng là

Z0 ∼N

\delta√n

\sigma
; 1

.
(15)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=79 | PAGE_RAW=79 -->
# [TITLE] SAI LẦM LOẠI II VÀ KÍCH THƯỚC MẪU

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
- Phân phối mẫu của Z0 dưới điều kiện H0 và

H1 cho trong Hình 9.

- Nếu H1 đúng thì sai lầm loại II sẽ xảy ra khi

−z\alpha/2 < Z0 < z\alpha/2 với Z0 ∼N

 \delta√n

\sigma ; 1

.
Nghĩa là xác suất sai lầm loại II, \beta, là xác
suất sao cho Z0 thuộc khoảng (−z\alpha/2; z\alpha/2)
với điều kiện H1 là đúng. Xác suất này là
diện tích của phần bóng mờtrong Hình 9 và
được xác định như sau:

\beta = Φ

z\alpha/2 −\delta√n

\sigma

−Φ

−z\alpha/2 −\delta√n

\sigma

,

(16)

trong đó Φ(.) là hàm phân phối chuẩn tắc.

N(0; 1)
N(\delta√n

\sigma ; 1)

0
z
\delta√n

\sigma

### [FORMULA]
H0 : \mu = \mu0
H1 : \mu\neq \mu0

z\alpha/2

\beta

−z\alpha/2

Hình 9: Phân phối mẫu của Z0 với giả
thuyết H0 và H1

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=80 | PAGE_RAW=80 -->
# [TITLE] SAI LẦM LOẠI II VÀ KÍCH THƯỚC MẪU

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
Chú ý rằng công thứ c (16) vẫn đúng nếu \delta < 0 do tính đối xứng của phân phối chuẩn. Ta có thể suy
ra một phương trình tương tựnhư (16) cho kiểm định một phía.

Ví dụ18

Xét bài toán trong Ví dụ17. Tính xác suất sai lầm loại II, \beta, khi thực hiện bài toán kiểm định hai
phía cho \mu với \alpha = 0, 05; \sigma = 2, n = 25 và \delta = 1.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=81 | PAGE_RAW=81 -->
# [TITLE] SAI LẦM LOẠI II VÀ KÍCH THƯỚC MẪU

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
Lời giải.

- Vì \delta = 1 và z\alpha/2 = 1, 96 (Bảng 1), nên từ(16) suy ra

\beta = Φ(−0, 54) −Φ(−4, 46) = 0, 999967 −0, 705401 = 0, 2946.

- Xác suất là khoảng 0, 3 khi sựkhác biệt này so với 30 gam không được phát hiện. Nghĩa là xác

suất là khoảng 0, 3 để thửnghiệm không bác bỏgiả thuyết H0 khi trọng lượng trung bình thực sự
là 29 gam.

- Như vậy, với kích thước mẫu n = 25 kết quả đạt được là hợp lý, nhưng hiệu lực của kiểm định

không lớn hơn 1 −0, 3 = 0, 7.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=82 | PAGE_RAW=82 -->
# [TITLE] SAI LẦM LOẠI II VÀ KÍCH THƯỚC MẪU

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
- Bây giờta sẽ xây dựng công thứ c xác định kích thước mẫu n thích hợp để nhận được giá trịcụ

thể của \beta với \delta và \alpha cho trước.

- Đối với bài toán kiểm định hai phía, \beta được xác định từ phương trình (16) hay, nếu \delta > 0,

\beta ≈Φ

z\alpha/2 −\delta√n

\sigma

(17)

vì Φ

−z\alpha/2 −\delta√n

\sigma

≈0 với \delta > 0.

- Giả sử z\beta là giá trịcủa hàm phân phối chuẩn tắc sao cho \beta = Φ(−z\beta). Từ(17) suy ra

−z\beta ≈z\alpha/2 −\delta√n

\sigma
hay

n ≈(z\alpha/2 + z\beta)2\sigma^2

### [FORMULA]
\delta2
ở đây \delta = \mu −\mu0.
(18)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=83 | PAGE_RAW=83 -->
# [TITLE] SAI LẦM LOẠI II VÀ KÍCH THƯỚC MẪU

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết

## [CONTENT]
Ví dụ19

### [FORMULA]
Xem xét bài toán trong Ví dụ18. Giả sử ban thanh tra muốn thiết kếthửnghiệm sao cho trọng
lượng sản phẩm trung bình thực tếkhác 30 gam nhiều nhất là 1 gam, thửnghiệm sẽ phát hiện ra
điều này (tức là bác bỏgiả thuyết không H0 : \mu = 30) với xác suất 0, 9 thì cần thửnghiệm với mẫu
kích thước n là bao nhiêu?

Lời giải.

- Ta có \sigma = 2, \delta = 1, \alpha = 0, 05 và \beta = 1 −0, 9 = 0, 1.

- Từ z\alpha/2 = 1, 96, z\beta = 1, 28 (Bảng 1), kích thước mẫu cần thiết được tìm thấy từ(18) là

n = (1, 96 + 1, 28)2 × 22

12
≈42.

- Xấp xỉnày khá tốt vì Φ(−z\alpha/2 −\delta√n/\sigma) = Φ(−1, 96 −

√

\beta. Để đạt được hiệu lực của kiểm định tầm 0, 9 ta cần một mẫu kích thước n = 42 lớn hơn đáng
kểso với n = 25.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=84 | PAGE_RAW=84 -->
# [TITLE] BÀI TOÁN

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.2 Kiểm định giả thuyết về kỳ vọng, mẫu kích thước lớn

## [CONTENT]
- Trong nhiều tình huống thực tế, phương sai \sigma^2 của tổng thể không biết, thêm nữa, ta không chắc

chắn rằng tổng thể có được mô hình hóa bởi biến ngẫu nhiên có phân phối chuẩn hay không.

- Trong trường hợp này, khi kích thước mẫu n đủlớn, ta vẫn dùng tiêu chuẩn kiểm định như Mục

3.2.1, trong đó độ lệch chuẩn \sigma được thay bằng độ lệch chuẩn mẫu hiệu chỉnh S.

- Trong thực hành cho phép vận dụng với n \ge40.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=85 | PAGE_RAW=85 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.2 Kiểm định giả thuyết về kỳ vọng, mẫu kích thước lớn

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

(2) Chọn tiêu chuẩn kiểm định:

Z0 = X −\mu0

S/√n .
(19)

### [FORMULA]
Nếu n đủlớn và nếu giả thuyết H0 : \mu = \mu0 là đúng thì Z0 có phân phối xấp xỉphân phối chuẩn
tắc N(0; 1).

(3) Xây dựng miền bác bỏgiả thuyết không H0 phụthuộc vào đối thuyết H1.

### [FORMULA]
H0
H1
W\alpha
\mu = \mu0
\mu\neq \mu0
(−∞; −z\alpha/2) ∪(z\alpha/2; +∞)
\mu = \mu0
\mu > \mu0
(z\alpha; +∞)
\mu = \mu0
\mu < \mu0
(−∞; −z\alpha)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=86 | PAGE_RAW=86 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.2 Kiểm định giả thuyết về kỳ vọng, mẫu kích thước lớn

## [CONTENT]
(4) Lập mẫu cụ thể W_{x} = (x_1, \dots , x_n), tính giá trịquan sát của tiêu chuẩn kiểm định:

z0 = x −\mu0

s/√n .
(20)

(5) Xét xem z0 có thuộc W\alpha hay không để kết luận.

(a) Nếu z0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu z0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=87 | PAGE_RAW=87 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

(2) Chọn tiêu chuẩn kiểm định:

T0 = X −\mu0

S/√n.
(21)

### [FORMULA]
Nếu giả thuyết H0 : \mu = \mu0 là đúng thì T0 ∼t(n −1).

### [FORMULA]
(3) Miền bác bỏgiả thuyết H0 : \mu = \mu0 được xây dựng phụthuộc vào đối thuyết H1 (xem Hình 10).

### [FORMULA]
H0
H1
W\alpha
\mu = \mu0
\mu\neq \mu0

−∞; −t\alpha/2(n −1)

∪

t\alpha/2(n −1); +∞

### [FORMULA]
\mu = \mu0
\mu > \mu0

t\alpha(n −1); +∞

### [FORMULA]
\mu = \mu0
\mu < \mu0

−∞; −t\alpha(n −1)

trong đó, t\alpha/2(n −1) và t\alpha(n −1) được xác định từ bảng giá trịtới hạn phân phối t trong Phụ
lục A Bảng 3.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=88 | PAGE_RAW=88 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết

## [CONTENT]
(4) Lập mẫu cụ thể W_{x} = (x_1, x_2, \dots , x_n) và tính giá trịquan sát của tiêu chuẩn kiểm định:

t0 = x −\mu0

s/√n .
(22)

(5) Xét xem t0 có thuộc W\alpha hay không để kết luận.

(a) Nếu t0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu t0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

−t\alpha/2(n −1)
t\alpha/2(n −1)
\alpha/2
\alpha/2

t(n −1)

0
t

Kiểm định hai phía

(a)

t\alpha(n −1)

\alpha

t(n −1)

0
t

Kiểm định phía phải

(b)

−t\alpha(n −1)

\alpha

t(n −1)

0
t

Kiểm định phía trái

(c)

### [FORMULA]
Hình 10: Phân phối mẫu của T0 khi H0 : \mu = \mu0 là đúng và miền bác bỏgiả thuyết H0 ứng với (a)
H1 : \mu\neq \mu0, (b) H1 : \mu > \mu0, (c) H1 : \mu < \mu0

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=89 | PAGE_RAW=89 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết

## [CONTENT]
Trong thực hành, khi n \ge30, thì thống kê T có phân phối xấp xỉphân phối chuẩn tắc N(0; 1). Do
đó, nếu n < 30 ta áp dụng tiêu chuẩn kiểm định (21), trường hợp n \ge30 ta thực hiện tiêu chuẩn kiểm
định (19).

Ví dụ20

Một công ty sản xuất đồnhựa tuyên bốrằng trọng lượng trung bình của sản phẩm là 21, 5 gam.
Cân thửtrọng lượng 16 sản phẩm (đơn vị: gam) ta thu được dữliệu sau:

19, 2
18, 7
22, 4
20, 3
16, 8
25, 1
17, 0
15, 8

21, 0
18, 6
23, 7
24, 1
23, 4
19, 8
21, 7
18, 9

Dựa vào kết quả này hãy xác nhận xem tuyên bốcủa công ty có đúng không với mức ý nghĩa
\alpha = 0, 05. Biết rằng trọng lượng sản phẩm là một biến ngẫu nhiên có phân phối xấp xỉchuẩn.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=90 | PAGE_RAW=90 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết

## [CONTENT]
Lời giải. Gọi X là trọng lượng sản phẩm nhựa, thì X ∼N(\mu, \sigma^2).

### [FORMULA]
1
Cặp giả thuyết cần kiểm định là H0 : \mu = \mu0, H1 : \mu\neq \mu0 với \mu0 = 21, 5.

2
Chọn tiêu chuẩn kiểm định T0 = X −\mu0

### [FORMULA]
S/√n . Nếu giả thuyết H0 : \mu = \mu0 là đúng thì T0 ∼t(n −1).

3
Với \alpha = 0, 05, thì t\alpha/2,2n−1 = t0,025;15 = 2, 131 (Bảng 3). Miền bác bỏgiả thuyết H0 là

W\alpha = (−∞; −2, 131) ∪(2, 131; +∞).

4
Tính giá trịquan sát của tiêu chuẩn kiểm định với n = 16; x = 20, 406 và s = 3, 038

t0 = x −\mu0

s/√n = 20, 406 −21, 5

3, 038/
√

16
= −1, 4404.

5
Vì t0 = −1, 4404 /∈W\alpha nên chưa có cơ sởđểbác bỏgiả thuyết H0. Nghĩa là, với số liệu này có
thể chấp nhận lời tuyên bốcủa công ty với mức ý nghĩa 5%.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=91 | PAGE_RAW=91 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

### [FORMULA]
(2) Chọn tiêu chuẩn kiểm định như (21). Nếu giả thuyết H0 : \mu = \mu0 là đúng thì T0 ∼t(n −1).

(3) Lập mẫu cụ thể W_{x} = (x_1, x_2, \dots , x_n) và tính giá trịquan sát t0 của tiêu chuẩn kiểm định theo

(22).

(4) P-giá trịđược xác định phụthuộc vào t0 đối thuyết H1.

### [FORMULA]
H0
H1
P-giá trị
Miền bác bỏvới mức ý nghĩa cốđịnh
\mu = \mu0
\mu\neq \mu0
2P(T > |t0|)
t0 > t\alpha/2(n −1) hoặc t0 < −t\alpha/2(n −1)
\mu = \mu0
\mu > \mu0
P(T > t0)
t0 > t\alpha(n −1)
\mu = \mu0
\mu < \mu0
P(T < t0)
t0 < −t\alpha(n −1)

(5) Nếu chọn \alpha \geP-giá trịthì kết luận là “bác bỏH0” còn nếu chọn \alpha < P-giá trịthì kết luận là

“chưa có cơ sởđểbác bỏH0”.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=92 | PAGE_RAW=92 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết

## [CONTENT]
P-giá trịvà miền bác bỏgiả thuyết H0 cho những tình huống này được thể hiện trong Hình 11 và
(10).

−t0
t0

t(n −1)

0
t

P-giá trị

Kiểm định hai phía

(a)

t0

t(n −1)

0
t

P-giá trị

Kiểm định phía phải

(b)

−t0

t(n −1)

0
t

P-giá trị

Kiểm định phía trái

(c)

### [FORMULA]
Hình 11: P-giá trịkhi H0 : \mu = \mu0 là đúng ứng với (a) H1 : \mu\neq \mu0, (b) H1 : \mu > \mu0, (c) H1 : \mu < \mu0

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=93 | PAGE_RAW=93 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết

## [CONTENT]
Ví dụ21

Trọng lượng (đơn vị: gam) của sản phẩm A do một nhà máy sản xuất ra là một biến ngẫu nhiên có
phân phối chuẩn. Để xác định xem có bằng chứng (với mức ý nghĩa 5%) hỗtrợcho tuyên bốrằng
trọng lượng trung bình của sản phẩm này vượt quá 0, 82 gam hay không, người ta cân thử15 sản
phẩm và thu được kết quả sau:

0, 8411
0, 8191
0, 8182
0, 8125
0, 8750
0, 8580
0, 8532
0, 8483

0, 8276
0, 7983
0, 8042
0, 8730
0, 8282
0, 8359
0, 8660

Kết luận gì được rút ra?

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=94 | PAGE_RAW=94 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết

## [CONTENT]
Lời giải. Gọi X là trọng lượng sản phẩm A, thì X ∼N(\mu, \sigma^2). Tham số quan tâm trong bài toán này
là trọng lượng trung bình \mu. Đây là bài toán kiểm định giả thuyết cho kỳ vọng của biến ngẫu nhiên
phân phối chuẩn, phương sai chưa biết, kích thước mẫu n = 15 < 30.

### [FORMULA]
1
Cặp giả thuyết cần kiểm định là H0 : \mu = \mu0; H1 : \mu > \mu0 với \mu0 = 0, 82.

2
Chọn tiêu chuẩn kiểm định T0 = X −\mu0

### [FORMULA]
S/√n . Nếu giả thuyết không H0 : \mu = \mu0 là đúng, thì

T0 ∼t(n −1).

3
Từ sốliệu đầu bài tính được n = 15, x = 0, 83725, s = 0, 02456 với \mu0 = 0, 82 suy ra

t0 = x −\mu0

s/√n = 0, 83725 −0, 82

0, 02456/
√

15
= 2, 72.

4
Từ Bảng 3 với 15 bậc tựdo, t0 = 2, 72 rơi vào giữa 2, 624 ứng với \alpha = 0, 01 và 2, 947 ứng với
\alpha = 0, 005, suy ra P-giá trịthuộc khoảng (0, 01; 0, 005).

5
Vì P-giá trị< 0, 05 nên bác bỏgiả thuyết H0 và kết luận rằng trọng lượng trung bình vượt quá
0, 82 gam.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=95 | PAGE_RAW=95 -->
# [TITLE] BÀI TOÁN

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.4 Kiểm định giả thuyết về phương sai

## [CONTENT]
- Phương sai \sigma^2 hay độ lệch chuẩn \sigma của tổng thể là số đo mức độ phân tán của tổng thể đó.

- Một phép đo có sai số lớn đồng nghĩa với việc phép đo hay dụng cụ đo không chính xác, sựsai

khác về kết quả giữa các lần đo tương ứng sẽ lớn.

- Trong kỹthuật, người ta thường đặt ra một giá trịngưỡng chấp nhận được, nếu vượt qua ngưỡng

này hệthống hay các thiết bị được xem là không dùng được hoặc cần phải chỉnh sử a. Để xét xem
có cần chỉnh sử a hệthống hay không ta cần kiểm định xem phương sai hay độ lệch chuẩn đã vượt
ngưỡng hay chưa.

### [FORMULA]
- Giả sử biến ngẫu nhiên gốc X ∼N(\mu, \sigma^2) với V (X) = \sigma^2 chưa biết, nhưng có cơ sởđểnêu lên

### [FORMULA]
giả thuyết \sigma^2 = \sigma^2

0, trong đó \sigma^2
0 đã biết. Hãy kiểm định giả thuyết về phương sai \sigma^2 ở một trong
ba dạng của cặp giả thuyết

### [FORMULA]
1
H0 : \sigma^2 = \sigma^2

### [FORMULA]
0; H1 : \sigma^2\neq \sigma^2
0.

### [FORMULA]
2
H0 : \sigma^2 = \sigma^2

### [FORMULA]
0; H1 : \sigma^2 > \sigma^2
0.

### [FORMULA]
3
H0 : \sigma^2 = \sigma^2

### [FORMULA]
0; H1 : \sigma^2 < \sigma^2
0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=96 | PAGE_RAW=96 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.4 Kiểm định giả thuyết về phương sai

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

(2) Chọn tiêu chuẩn kiểm định

K2

0 = (n −1)S^2

\sigma^2

0
.
(23)

### [FORMULA]
Nếu giả thuyết H0 : \sigma^2 = \sigma^2

0 là đúng, thì thống kê K2
0 xác định bởi (23) có phân phối chi-bình
phương với n −1 bậc tựdo.

1
Xây dựng miền bác bỏgiả thuyết H0 phụthuộc vào đối thuyết H1 (xem Hình 12).

### [FORMULA]
H0
H1
W\alpha
\sigma^2 = \sigma^2

0
\sigma^2\neq \sigma^2

0
(−∞; \chi^2

### [FORMULA]
1−\alpha/2(n −1)) ∪(\chi^2
\alpha/2(n −1); +∞)
\sigma^2 = \sigma^2

0
\sigma^2 > \sigma^2

0
(\chi^2

### [FORMULA]
\alpha(n −1); +∞)
\sigma^2 = \sigma^2

0
\sigma^2 < \sigma^2

0
(−∞; \chi^2

1−\alpha(n −1))

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=97 | PAGE_RAW=97 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.4 Kiểm định giả thuyết về phương sai

## [CONTENT]
(4) Lập mẫu cụ thể W_{x} = (x_1, \dots , x_n), tính giá trịquan sát của tiêu chuẩn kiểm định:

k2

0 = (n −1)s^2

\sigma^2

0
.
(24)

(5) Xét xem k2

0 có thuộc W\alpha hay không để kết luận.
(a) Nếu k2

0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu k2

0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

\chi^2

\alpha/2(n −1)
\chi^2

1−\alpha/2(n −1)
0
\alpha/2
\alpha/2

\chi^2(n −1)

x

(a)

Kiểm định hai phía

\chi^2

\alpha(n −1)
0
\alpha

\chi^2(n −1)

x

(b)

Kiểm định phía phải

\chi^2

1−\alpha(n −1)
0
\alpha

\chi^2(n −1)

x

(c)

Kiểm định phía trái

Hình 12: Phân phối mẫu của K2

### [FORMULA]
0 khi H0 : \sigma = \sigma0 =là đúng và miền bác bỏH0 ứng với (a)
H1 : \sigma\neq \sigma0, (b) H1 : \sigma > \sigma0, (c) H1 : \sigma < \sigma0

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=98 | PAGE_RAW=98 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.4 Kiểm định giả thuyết về phương sai

## [CONTENT]
Ví dụ22

Để kiểm tra chất lượng của một loại sản phẩm, người kỹsư đo đường kính của 12 sản phẩm của
một dây chuyền sản xuất tính được độ lệch chuẩn hiệu chỉnh mẫu là s = 0, 3. Biết rằng, nếu độ
biến độ ng của các sản phẩm lớn hơn 0,2 thì dây chuyền sản xuất phải dừng lại để điều chỉnh. Với
mức ý nghĩa 5% người kỹsư nên rút ra kết luận gì? Giả thiết rằng đường kính của các sản phẩm
là biến ngẫu nhiên có phân phối chuẩn.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=99 | PAGE_RAW=99 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.4 Kiểm định giả thuyết về phương sai

## [CONTENT]
Lời giải. Gọi X là đường kính của loại sản phẩm nói trên, thì X ∼N(\mu, \sigma^2).

### [FORMULA]
1
Cặp giả thuyết cần kiểm định là H0 : \sigma^2 = \sigma^2

### [FORMULA]
0, H1 : \sigma^2 > \sigma^2
0 với \sigma^2
0 = (0, 2)2 = 0, 04.

2
Chọn tiêu chuẩn kiểm định K2

0 = (n −1)S^2

\sigma^2

### [FORMULA]
0
. Nếu giả thuyết H0 : \sigma^2 = \sigma^2

0 là đúng thì

K2

0 ∼\chi^2(n −1).

3
Với \alpha = 0, 05, thì \chi^2

\alpha(n −1) = \chi^2

0,05(11) = 19, 68 (Bảng 2). Miền bác bỏgiả thuyết H0 là

W\alpha = (19, 68; +∞).

4
Tính giá trịquan sát của tiêu chuẩn kiểm định với n = 12 và s = 0, 3,

k2

0 = (n −1)s^2

\sigma^2

0
= 11 × (0, 3)2

0, 04
= 24, 75.

5
Vì k2

0 = 24, 75 ∈W\alpha nên bác bỏgiả thuyết H0. Tức là dây chuyền cần điều chỉnh vì độ biến độ ng
đã lớn hơn mức cho phép.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=100 | PAGE_RAW=100 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.4 Kiểm định giả thuyết về phương sai

## [CONTENT]
- Chúng ta cũng có thể sử dụng phương pháp P-giá trị. Sử dụng Bảng 2, có thể dễdàng đặt giới

hạn cho giá trị P của phép kiểm định chi-bình phương.

- Trong ví dụtrên, ta thấy rằng chi2

0,005;11 = 26, 758 và \chi^2
0,05;11 = 19, 675. Vì
19, 675 < 24, 75 < 26, 758, nên ta kết luận rằng P-giá trịcho phép kiểm định trong Ví dụ22 nằm
trong khoảng 0, 005 <P−giá trị< 0, 05.

- P-giá trịthực tếcó thể được tính toán bằng các phần mềm thống kê.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=101 | PAGE_RAW=101 -->
# [TITLE] BÀI TOÁN

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.5 Kiểm định giả thuyết về tỷ lệ

## [CONTENT]
- Giả sử ta quan tâm đến một dấu hiệu A nào đó mà mỗi cá thể của tổng thể có thể có dấu hiệu

này hoặc không.

- Gọi p là tỷ lệcá thể có dấu hiệu A của tổng thể. Giả sử p chưa biết, nhưng có cơ sởđểnêu lên giả

### [FORMULA]
thuyết H0 : p = p0 với p0 là một tỷ lệđược giả định.

- Hãy kiểm định giả thuyết về tỷ lệp ở một trong ba dạng của cặp giả thuyết sau:

### [FORMULA]
1
H0 : p = p0; H1 : p\neq p0.

### [FORMULA]
2
H0 : p = p0; H1 : p > p0.

### [FORMULA]
3
H0 : p = p0; H1 : p < p0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=102 | PAGE_RAW=102 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.5 Kiểm định giả thuyết về tỷ lệ

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

(2) Chọn tiêu chuẩn kiểm định

Z0 =

b P −p0
p

p0(1 −p0)/n

.
(25)

### [FORMULA]
Nếu giả thuyết H0 : p = p0 là đúng và n đủlớn thì thống kê Z0 trong (25) xấp xỉphân phối
chuẩn tắc N(0; 1). Trong thực hành áp dụng với np0 \ge5 và n(1 −p0) \ge5.

(3) Xây dựng miền bác bỏgiả thuyết H0 phụthuộc vào thuyết đối H1.

H0
H1
W\alpha
p = p0
p\neq p0
(−∞, −z\alpha/2) ∪(z\alpha/2, +∞)
p = p0
p > p0
(z\alpha, +∞)
p = p0
p < p0
(−∞, −z\alpha)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=103 | PAGE_RAW=103 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.5 Kiểm định giả thuyết về tỷ lệ

## [CONTENT]
(4) Lập mẫu cụ thể và tính giá trịquan sát của tiêu chuẩn kiểm định:

z0 =
\hat{p} −p0
p

p0(1 −p0)/n

.
(26)

(5) Xét xem z0 có thuộc W\alpha hay không để kết luận.

(a) Nếu z0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu z0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

### [FORMULA]
Một tiêu chuẩn kiểm định khác tương đương với (25) được xây dựng như sau: nếu giả thuyết
H0 : p = p0 là đúng thì Y có phân phối xấp xỉphân phối chuẩn N(np0; np0(1 −p0). Khi đó, thống kê

Z0 =
Y −np0
p

np0(1 −p0)

(27)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=104 | PAGE_RAW=104 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.5 Kiểm định giả thuyết về tỷ lệ

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

### [FORMULA]
(2) Chọn tiêu chuẩn kiểm định như trong (25). Nếu giả thuyết H0 : p = p0 là đúng và n đủlớn thì

thống kê Z0 trong (25) xấp xỉphân phối chuẩn tắc N(0; 1). Trong thực hành áp dụng với
np0 \ge5 và n(1 −p0) \ge5.

(3) Lập mẫu cụ thể và tính giá trịquan sát của tiêu chuẩn kiểm định: z0 =
\hat{p} −p0
p

p0(1 −p0)/n

.

(4) P-giá trịđược xác định phụthuộc vào z0 đối thuyết H1.

H0
H1
P-giá trị
W\alpha
p = p0
p\neq p0
P = 2[1 −Φ(|z0|)]
z0 > z\alpha/2 hoặc z0 < −z\alpha/2
p = p0
p > p0
P = 1 −Φ(z0)
z0 > z\alpha
p = p0
p < p0
P = Φ(z0)
z0 < −z\alpha

(5) Nếu chọn \alpha \geP-giá trịthì kết luận là “bác bỏH0” còn nếu chọn \alpha < P-giá trịthì kết luận là

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=105 | PAGE_RAW=105 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.5 Kiểm định giả thuyết về tỷ lệ

## [CONTENT]
Ví dụ23

Một nhà sản xuất chất bán dẫn sản xuất bộ điều khi ển được sử dụng trong các ứng dụng độ ng cơ
ô tô. Khách hàng yêu cầu phần bị lỗi của quy trình ở bước sản xuất quan trọng không được vượt
quá 0, 05 và nhà sản xuất phải chứng minh được năng lực ở mức chất lượng này với mức ý nghĩa
\alpha = 0, 05. Nhà sản xuất lấy ngẫu nhiên 200 thiết bị và phát hiện ra có 4 thiết bị bịlỗi. Nhà sản
xuất có thể chứng minh được năng lực của mình cho khách hàng hay không?

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=106 | PAGE_RAW=106 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.5 Kiểm định giả thuyết về tỷ lệ

## [CONTENT]
Lời giải. Tham số quan tâm trong bài toán này là p, tỷ lệthiết bị bịlỗi. Đây là bài toán kiểm định giả
thuyết về tỷ lệcủa tổng thể với p0 = 0, 05 và mẫu kích thước n = 200 lớn thỏa mãn np0 = 10 > 5 và
n(1 −p0) = 190 > 5. Sử dụng phương pháp kiểm định với mức ý nghĩa \alpha = 0, 05 cho trước theo các
bước sau:

### [FORMULA]
1
Cặp giả thuyết cần kiểm định là H0 : p = p0, H1 : p < p0, p0 = 0, 05.

### [FORMULA]
2
Chọn tiêu chuẩn kiểm định (25). Vì np0 = 10 > 5 và n(1 −p0) = 190 > 5 nên nếu giả thuyết
H0 : p = p0 là đúng thì Z0 có phân phối xấp xỉphân phối chuẩn tắc N(0; 1).

3
Với \alpha = 0, 05, thì z0,05 = 1, 645 (Bảng 1). Miền bác bỏgiả thuyết H0 là W\alpha = (−∞; −1, 645).

4
Ta có n = 200, m = 4 tính được \hat{p} =
4
200 = 0, 02, với p0 = 0, 05 suy ra giá trịquan sát

z0 =
\hat{p} −p0
p

p0 × (1 −p0)

√n =
0, 02 −0, 05
√0, 05 × 0, 95

√

200 = −1, 95.

5
Vì z0 = −1, 95 ∈W\alpha nên bác bỏgiả thuyết H0 với mức ý nghĩa 5%. Nghĩa là tỷ lệthiết bị bịlỗi
nhỏhơn 0, 05. Như vậy nhà sản xuất có năng lực đảm bảo yêu cầu của khách hàng.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=107 | PAGE_RAW=107 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.5 Kiểm định giả thuyết về tỷ lệ

## [CONTENT]
- Nếu sử dụng phương pháp P-giá trị, thì giả thuyết H0 sẽ bị bác bỏnếu P-giá trịnhỏhơn 0, 05.

- Làm tương tựtrên, ta tính được z0 = −1, 95. Suy ra, P-giá trịlà

P = Φ(−1, 95) = 1 −0, 974412 = 0, 025588 < 0, 05, do đó bác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=108 | PAGE_RAW=108 -->
# [TITLE] 3.2.5 Kiểm định giả thuyết về tỷ lệ

## [METADATA]
- **Section:** 3.2 Kiểm định giả thuyết về tham số của một tổng thể
- **Subsection:** 3.2.5 Kiểm định giả thuyết về tỷ lệ

## [CONTENT]
3.3 KIỂM ĐỊNH GIẢ THUYẾT VỀ THAM SỐ
CỦA HAI TỔNG THỂ

- So sánh hai kỳ vọng

- So sánh hai phương sai

- So sánh hai tỷ lệ

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=109 | PAGE_RAW=109 -->
# [TITLE] NỘI DUNG

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể

## [CONTENT]
1
3.1 Giả thuyết thống kê và quy tắc kiểm định
3.1.1 Giả thuyết thống kê
3.1.2 Quy tắc kiểm định giả thuyết thống kê
3.1.3 Kiểm định một phía và hai phía
3.1.3 Mối liên hệgiữa kiểm định giả thuyết và khoảng tin cậy
3.1.4 Các bước giải bài toán kiểm định giả thuyết thống kê
2
3.2 Kiểm định giả thuyết về tham số của một tổng thể
3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết
3.2.2 Kiểm định giả thuyết về kỳ vọng, mẫu kích thước lớn
3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết
3.2.4 Kiểm định giả thuyết về phương sai
3.2.5 Kiểm định giả thuyết về tỷ lệ
3
3.3 Kiểm định giả thuyết về tham số của hai tổng thể
3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết
3.3.2 So sánh hai kỳ vọng, hai mẫu kích thước lớn
3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết
3.3.4 So sánh hai kỳ vọng, mẫu cặp
3.3.5 So sánh hai phương sai

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=110 | PAGE_RAW=110 -->
# [TITLE] GIỚI THIỆU

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể

## [CONTENT]
- Trong cuộc số ng hàng ngày cũng như trong công tác nghiên cứu ta thường phải làm phép so

sánh: so sánh chất lượng của hai loại sản phẩm, so sánh hai cơ hội đầu tư, so sánh hai phương
pháp họ c tập\dots

- Trong Mục 3.2 ta đã phân tích bài toán kiểm định giả thuyết cho tham số xét trên một tổng thể.

- Trong mục này ta sẽ phân tích bài toán so sánh các tham số của hai tổng thể.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=111 | PAGE_RAW=111 -->
# [TITLE] BÀI TOÁN

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết

## [CONTENT]
- Giả sử X_1 và X_2 là hai biến ngẫu nhiên gốc cùng mô tảvềmột đặc trưng thống kê và được xét

trên hai tổng thể và giả sử X_i ∼N(\mui, \sigma^2

i ), i = 1, 2, trong đó, \mui, i = 1, 2 chưa biết.

- Từ X_1 và X_2, xây dựng hai mẫu ngẫu nhiên tương ứng WX1 = (X_11, X_12, \dots , X1n1) kích thước

n1 và WX2 = (X_21, X_22, \dots , X2n2) kích thước n^2.

- Bài toán đặt ra là cần so sánh hai kỳ vọng \mu1 với \mu2 dựa trên các mẫu quan sát

Wx1 = (x_11, x_12, \dots , x1n1) và Wx2 = (x_21, x_22, \dots , x2n2).

- Tương tựnhư trên, ta cần kiểm định giả thuyết so sánh hai kỳ vọng của hai biến ngẫu nhiên có

phân phối chuẩn ở một trong ba dạng của cặp giả thuyết sau với ∆0 là số cho trước:

### [FORMULA]
1
H0 : \mu1 −\mu2 = ∆0; H1 : \mu1 −\mu2\neq ∆0.

### [FORMULA]
2
H0 : \mu1 −\mu2 = ∆0; H1 : \mu1 −\mu2 > ∆0.

### [FORMULA]
3
H0 : \mu1 −\mu2 = ∆0; H1 : \mu1 −\mu2 < ∆0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=112 | PAGE_RAW=112 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

(2) Chọn tiêu chuẩn kiểm định

Z0 = (X_1 −X_2) −∆0
q

\sigma^2

1
n1 + \sigma^2

2
n^2

.
(28)

### [FORMULA]
Nếu giả thuyết H0 : \mu1 −\mu2 = ∆0 là đúng, thì Z0 ∼N(0; 1).

(3) Miền bác bỏgiả thuyết H0 được xác định phụthuộc vào đối thuyết H1.

H0
H1
W\alpha
\mu1 −\mu2 = ∆0
\mu1 −\mu2\neq ∆0
(−∞; −z\alpha/2) ∪(z\alpha/2; +∞)
\mu1 −\mu2 = ∆0
\mu1 −\mu2 > ∆0
(z\alpha; +∞)
\mu1 −\mu2 = ∆0
\mu1 −\mu2 < ∆0
(−∞; −z\alpha)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=113 | PAGE_RAW=113 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết

## [CONTENT]
(4) Lập hai mẫu cụ thể Wx1 = (x_11, x_12, \dots , x1n1) và Wx2 = (x_21, x_22, \dots , x2n2), tính giá trịquan

sát của tiêu chuẩn kiểm định

z0 = (x_1 −x_2) −∆0
s

\sigma^2

1
n1

+ \sigma^2

2
n^2

.
(29)

(5) Xét xem z0 có thuộc W\alpha hay không để kết luận.

(a) Nếu z0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu z0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=114 | PAGE_RAW=114 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết

## [CONTENT]
Ví dụ24

Một nhà phát triển sản phẩm quan tâm đến việc giảm thời gian khô của sơn lót. Hai công thứ c
của sơn được thửnghiệm. Công thứ c I là công thứ c tiêu chuẩn và Công thứ c II có thành phần làm
khô mới nên giảm thời gian làm khô. Từ kinh nghiệm cho thấy thời gian khô của sơn lót có phân
phối chuẩn với độ lệch chuẩn là 8 phút và nó không bị ảnh hưởng khi bổsung thành phần làm khô
mới. Mười mẫu vật được sơn theo Công thứ c I và 10 mẫu khác được sơn theo Công thứ c II theo
thứ tựngẫu nhiên cho kết quả thời gian khô trung bình của hai mẫu lần lượt là x_1 = 121 phút và
x_2 = 112 phút. Nhà phát triển sản phẩm có thể rút ra kết luận gì về hiệu quả của thành phần mới
với mức ý nghĩa \alpha = 0, 05?

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=115 | PAGE_RAW=115 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết

## [CONTENT]
Lời giải. Gọi X_1, X_2 lần lượt là các biến ngẫu nhiên chỉthời gian làm khô của sơn sản xuất theo Công
thứ c I và II. Ta có X_1 và X_2 độ c lập và X_i ∼N(\mui; \sigma^2

### [FORMULA]
i ), i = 1, 2 với \sigma1 = \sigma^2 = 8.

### [FORMULA]
1
Cặp giả thuyết cần kiểm định là H0 : \mu1 = \mu2, H1 : \mu1 > \mu2.

### [FORMULA]
2
Chọn tiêu chuẩn kiểm định (28) với ∆0 = 0. Nếu giả thuyết H0 : \mu1 = \mu2 là đúng, thì Z0 trong
(28) có phân phối chuẩn tắc N(0; 1).

3
Với \alpha = 0, 05, thì z\alpha = z0,05 = 1, 645 (Bảng 1). Miền bác bỏgiả thuyết H0 là
W\alpha = (1, 645; +∞).

### [FORMULA]
4
Tính giá trịquan sát của tiêu chuẩn kiểm định với n1 = n^2 = 10, x_1 = 121, x_2 = 112 và
\sigma1 = \sigma^2 = 8,

z0 = (x_1 −x_2) −0
q

\sigma^2

1
n1 + \sigma^2

2
n^2

= 121 −112
q

82
10 + 82
10

≈2, 5156.

5
Vì z0 = 2, 5156 ∈W\alpha nên bác bỏgiả thuyết H0. Như vậy, với dữliệu thực nghiệm đã cho, việc
thêm thành phần làm khô mới đã làm giảm thời gian khô của loại sơn lót này với mức ý nghĩa 5%.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=116 | PAGE_RAW=116 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

### [FORMULA]
(2) Chọn tiêu chuẩn kiểm định như trong (28). Nếu giả thuyết H0 : \mu1 −\mu2 = ∆0 là đúng, thì Z0

trong (28) có phân phối chuẩn tắc N(0; 1).

(3) Lập hai mẫu cụ thể Wx1 = (x_11, x_12, \dots , x1n1) và Wx2 = (x_21, x_22, \dots , x2n2), tính giá trịquan

sát z0 của tiêu chuẩn kiểm định theo (29).

(4) P-giá trịđược xác định phụthuộc vào z0 và đối thuyết H1.

H0
H1
P-giá trị
W\alpha
\mu1 −\mu2 = ∆0
\mu1 −\mu2\neq ∆0
2[1 −Φ(|z0|)]
|z0| > z\alpha
\mu1 −\mu2 = ∆0
\mu1 −\mu2 > ∆0
1 −Φ(z0)
z0 > z\alpha
\mu1 −\mu2 = ∆0
\mu1 −\mu2 < ∆0
Φ(z0)
z0 < −z\alpha

(5) Nếu chọn \alpha \geP-giá trịthì kết luận là “bác bỏH0” còn nếu chọn \alpha < P-giá trịthì kết luận là

“chưa có cơ sởđểbác bỏH0”.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=117 | PAGE_RAW=117 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết

## [CONTENT]
- Nếu sử dụng tiếp cận P-giá trịcho Ví dụ24, ta có z0 = 2, 52, do đó P-giá trịlà

P = 1 −Φ(2, 52) = 0, 0059 < 0, 05, nên H0 bị bác bỏ.

- Ta có thể sử dụng khoảng tin cậy để so sánh hai kỳ vọng của hai biến ngẫu nhiên phân phối chuẩn.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=118 | PAGE_RAW=118 -->
# [TITLE] SỬ DỤNG KHOẢNG TIN CẬY

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết

## [CONTENT]
Ví dụ25

Giả sử trọng lượng sản phẩm A (đơn vị: kilôgam, viết tắt là kg) do máy I và máy II sản xuất ra là
các biến ngẫu nhiên có phân phối chuẩn với phương sai đã biết. Các dữliệu được cho như sau:
n1 = 10, x_1 = 87, 6, \sigma1 = 1; n^2 = 12, x_2 = 74, 5, \sigma^2 = 1, 5. Ký hiệu \mu1 và \mu2 là trọng lượng trung
bình của sản phẩm do máy I và II sản xuất thì khoảng tin cậy đối xứng 90% cho \mu1 −\mu2 là

(87, 6 −74, 5) −1, 645 ×

r

12

10 + 1, 52

12
< \mu1 −\mu2 < (87, 6 −74, 5) + 1, 645 ×

r

12

10 + 1, 52

12

hay 12, 22 < \mu1 −\mu2 < 13, 98. Ta thấy khoảng tin cậy không chứa 0, ngụý rằng trọng lượng trung
bình sản phẩm A của máy I vượt quá trọng lượng trung bình sản phẩm A của máy II. Trên thực
tế, ta có thể tin tưởng 90% rằng trọng lượng trung bình sản phẩm A của máy I vượt quá máy II từ
12, 22 đến 13, 98 kg.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=119 | PAGE_RAW=119 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.2 So sánh hai kỳ vọng, hai mẫu kích thước lớn

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

(2) Chọn tiêu chuẩn kiểm định:

Z0 = (X_1 −X_2) −∆0
q

S^2

1
n1 + S^2

2
n^2

.
(30)

### [FORMULA]
Nếu giả thuyết H0 : \mu1 −\mu2 = ∆0 là đúng và nếu n1 \ge30 và n^2 \ge30 thì thống kê Z0 trong (30)
có phân phối xấp xỉphân phối chuẩn tắc.

(3) Miền bác bỏgiả thuyết H0 được xác định cho ba trường hợp như sau.

H0
H1
W\alpha
\mu1 −\mu2 = ∆0
\mu1 −\mu2\neq ∆0
(−∞; −z\alpha/2) ∪(z\alpha/2; +∞)
\mu1 −\mu2 = ∆0
\mu1 −\mu2 > ∆0
(z\alpha; +∞)
\mu1 −\mu2 = ∆0
\mu1 −\mu2 < ∆0
(−∞; −z\alpha)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=120 | PAGE_RAW=120 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.2 So sánh hai kỳ vọng, hai mẫu kích thước lớn

## [CONTENT]
(4) Lập hai mẫu cụ thể Wx1 = (x_11, x_12, \dots , x1n1) và Wx2 = (x_21, x_22, \dots , x2n2), tính giá trịquan

sát của tiêu chuẩn kiểm định

z0 = (x_1 −x_2) −∆0
s

s^2

1
n1

+ s^2

2
n^2

.
(31)

(5) Xét xem z0 có thuộc W\alpha hay không để kết luận.

(a) Nếu z0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu z0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=121 | PAGE_RAW=121 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.2 So sánh hai kỳ vọng, hai mẫu kích thước lớn

## [CONTENT]
Ví dụ26

Hai máy tựđộng dùng để cắt những thanh kim loại do cùng một kỹthuật viên phụtrách và căn
chỉnh. Từ mỗi máy lấy ra 31 thanh kim loại để kiểm tra và thu được kết quả sau: Máy 1 có trung
bình mẫu là 12 centi mét (cm) và độ lệch chuẩn mẫu hiệu chỉnh là 1, 2 cm; Máy 2 có trung bình
mẫu là 12, 3 cm và độ lệch chuẩn mẫu hiệu chỉnh là 1, 4 cm. Với mức ý nghĩa \alpha = 0, 01 có thể cho
rằng chiều dài trung bình của các thanh kim loại do Máy 2 sản xuất khác so với Máy 1 hay không.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=122 | PAGE_RAW=122 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.2 So sánh hai kỳ vọng, hai mẫu kích thước lớn

## [CONTENT]
Lời giải. Gọi X_1, X_2 lần lượt là chiều dài các thanh kim loại do Máy 1 và Máy 2 sản xuất, thì X_1 và X_2
là độ c lập.

### [FORMULA]
1
Cặp giả thuyết cần kiểm định là H0 : \mu1 = \mu2, H1 : \mu1\neq \mu2.

2
Chọn tiêu chuẩn kiểm định Z0 = (X_1−X_2)−∆0
r

S^2

1
n1 +

S^2

2
n^2

. Vì n1 = n^2 = 31 > 30 và nếu giả thuyết

### [FORMULA]
H0 : \mu1 = \mu2 là đúng thì Z0 có phân phối xấp xỉphân phối chuẩn tắc.

3
Với \alpha = 0, 01, thì z\alpha/2 = 2, 575. Miền W\alpha là W\alpha = (−∞; −2, 575) ∪(2, 575; +∞).

4
Ta có n1 = n^2 = 31, x_1 = 12, s1 = 1, 2, x_2 = 12, 3 và s^2 = 1, 4, nên

z0 = (x_1 −x_2) −0
s

s^2

1
n1

+ s^2

2
n^2

=
12 −12, 3
r

1, 44
31
+ 1, 94

31

= −0, 9085.

5
Vì z0 = −0, 9085 /∈W\alpha nên chưa có cơ sởđểbác bỏgiả thuyết H0. Có thể xem chiều dài các
thanh kim loại do hai nhà máy sản xuất là như nhau với mức ý nghĩa 1%.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=123 | PAGE_RAW=123 -->
# [TITLE] GIỚI THIỆU

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết

## [CONTENT]
- Giả sử hai biến ngẫu nhiên gốc X_1 và X_2 độ c lập và X_i ∼N(\mui, \sigma^2

i ), i = 1, 2 với hai phương sai
chưa biết nhưng giả thiết là chúng bằng nhau, \sigma^2

### [FORMULA]
1 = \sigma^2
2 = \sigma^2.

- Thống kê

T = (X_1 −X_2) −(\mu1 −\mu2)

Sp

q

1
n1 +
1
n^2

(32)

có phân phối t với ν = n1 + n^2 −2 bậc tựdo, trong đó,

S^2

p = (n1 −1)S^2

1 + (n^2 −1)S^2
2
n1 + n^2 −2
.

- Từ đó, ta tiến hành bài toán kiểm định theo các bước sau đây theo tiếp cận kiểm định giả thuyết

với mức ý nghĩa cốđịnh.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=124 | PAGE_RAW=124 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

(2) Chọn tiêu chuẩn kiểm định:

T0 = X_1 −X_2 −∆0

Sp

r 1

n1

+ 1

n^2

.
(33)

### [FORMULA]
Nếu giả thuyết H0 : \mu1 −\mu2 = ∆0 là đúng và nếu \sigma^2

### [FORMULA]
1 = \sigma^2
2 thì thống kê T0 trong (33) có phân
phối t với ν = n1 + n^2 −2 bậc tựdo.

(3) Miền bác bỏgiả thuyết H0 được xác định phụthuộc vào đối thuyết H1.

H0
H1
W\alpha
\mu1 −\mu2 = ∆0
\mu1 −\mu2\neq ∆0
(−∞; −t\alpha/2(ν)) ∪(t\alpha/2(ν); +∞)
\mu1 −\mu2 = ∆0
\mu1 −\mu2 > ∆0
(t\alpha(ν); +∞)
\mu1 −\mu2 = ∆0
\mu1 −\mu2 < ∆0
(−∞; −t\alpha(ν))

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=125 | PAGE_RAW=125 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết

## [CONTENT]
(4) Lập hai mẫu cụ thể Wx1 = (x_11, x_12, \dots , x1n1) và Wx2 = (x_21, x_22, \dots , x2n2), tính giá trịquan

sát của tiêu chuẩn kiểm định

t0 = x_1 −x_2 −∆0

sp

r 1

n1

+ 1

n^2

,
(34)

ở đây sp là ước lượng gộp cho độ lệch chuẩn chung \sigma và

sp =

s

(n1 −1)s^2

1 + (n^2 −1)s^2
2
n1 + n^2 −2
.

(5) Xét xem t0 có thuộc W\alpha hay không để kết luận:

(a) Nếu t0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu t0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=126 | PAGE_RAW=126 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết

## [CONTENT]
Ví dụ27

Hai chất xúc tác đang được phân tích để xác định xem chúng ảnh hưởng như thếnào đến năng
suất trung bình của một quá trình sản xuất sản phẩm trong một nhà máy. Chất xúc tác I hiện
đang được sử dụng. Chất xúc tác II được chấp nhận vì nó rẻhơn, miễn là nó không làm thay đổi
năng suất trung bình của quá trình sản xuất sản phẩm. Kết quả thửnghiệm trong nhà máy cho
năng suất khi dùng chất xúc tác tương ứng như sau:

Chất xúc tác I: 91, 50; 94, 18; 92, 18; 95, 39; 91, 79; 89, 07; 94, 72; 89, 21

Chất xúc tác II: 89, 19; 90, 95; 90, 46; 93, 21; 97, 19; 97, 04; 91, 07; 92, 75

Có sựkhác biệt nào giữa năng xuất trung bình của quá trình sản xuất sản phẩm khi sử dụng hai
loại chất xúc tác này không? Sử dụng mức ý nghĩa \alpha = 0, 05 và giả sử năng suất của quá trình sản
xuất có phân phối chuẩn với các phương sai bằng nhau.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=127 | PAGE_RAW=127 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết

## [CONTENT]
Lời giải. Gọi X_1, X_2 tương ứng là năng suất của quá trình sản xuất sản phẩm khi dùng chất xúc tác I
và II. Theo đầu bài, X_1 và X_2 độ c lập và X_i ∼N(\mui; \sigma^2

i , i = 1, 2. Đây là bài toán so sánh hai kỳ vọng
\mu1 và \mu2 của hai biến ngẫu nhiên có phân phối chuẩn trong trường hợp phương sai \sigma^2

1 và \sigma^2
2 chưa biết,
nhưng được giả thiết là bằng nhau. Ta muốn biết liệu \mu1 −\mu2 = 0 hay không.

### [FORMULA]
1
Cặp giả thuyết cần kiểm định H0 : \mu1 = \mu2, H1 : \mu1\neq \mu2.

2
Chọn tiêu chuẩn kiểm định T0 =
X_1−X_2
Sp

q

1
n1 + 1

n^2

∼t(n1 + n^2 −2).

3
Với \alpha = 5%, t0,05;14 = 2, 145 suy ra miền W\alpha là W\alpha = (−∞; −2, 145) ∪(2, 145; +∞).

4
Ta có n1 = n^2 = 8, x_1 = 92, 255, x_2 = 92, 733, s1 = 2, 39 và s^2 = 2, 98, nên

s^2

p = 7 × (2, 39)2 + 7 × (2, 98)2

8 + 8 −2
= 7, 30 và t0 =
x_1 −x_2

sp

q

1
n1 +
1
n^2

= 92, 255 −92, 733

√7, 30

q

1
8 + 1
8
= −0, 35.

5
Vì t0 = −0, 35 /∈W\alpha nên chưa có cơ sởđểbác bỏH0, nghĩa là chưa có đủbằng chứng để khẳng
định sử dụng chất xúc tác II cho năng suất trung bình khác với việc sử dụng chất xúc tác I.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=128 | PAGE_RAW=128 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

### [FORMULA]
(2) Chọn tiêu chuẩn kiểm định như trong (33). Nếu giả thuyết H0 : \mu1 −\mu2 = ∆0 là đúng và nếu

\sigma^2

### [FORMULA]
1 = \sigma^2
2 thì thống kê T0 trong (33) có phân phối t với ν = n1 + n^2 −2 bậc tựdo.

(3) Lập hai mẫu cụ thể Wx1 = (x_11, x_12, \dots , x1n1) và Wx2 = (x_21, x_22, \dots , x2n2), tính giá trịquan

sát của tiêu chuẩn kiểm định t0 như trong (34).

(4) P-giá trịđược xác định phụthuộc vào t0 đối thuyết H1.

H0
H1
P-giá trị
W\alpha
\mu1 −\mu2 = ∆0
\mu1 −\mu2\neq ∆0
2P(T|t0|)
|t0| > t\alpha/2(ν)
\mu1 −\mu2 = ∆0
\mu1 −\mu2 > ∆0
P(T > t0)
t0 > t\alpha(ν)
\mu1 −\mu2 = ∆0
\mu1 −\mu2 < ∆0
P(T < t0)
t0 < −t\alpha(ν)

(5) Nếu chọn \alpha \geP-giá trịthì kết luận là “bác bỏH0” còn nếu chọn \alpha < P-giá trịthì kết luận là

“chưa có cơ sởđểbác bỏH0”.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=129 | PAGE_RAW=129 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết

## [CONTENT]
Ví dụ28

Sử dụng tiếp cận P-giá trịcho Ví dụ27, ta thấy do 0, 258 < 0, 35 < 0, 692 nên
0, 5 < P-giá trị< 0, 8. Vậy giả thuyết H0 không bị bác bỏ.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=130 | PAGE_RAW=130 -->
# [TITLE] BÀI TOÁN

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.4 So sánh hai kỳ vọng, mẫu cặp

## [CONTENT]
- Một trường hợp đặc biệt của bài toán kiểm định giả thuyết về sựkhác nhau giữa hai kỳ vọng xảy

ra khi các quan sát trên hai tổng thể quan tâm được thu thập theo cặp.

- Quan sát đồng thời về cặp hai biến ngẫu nhiên gốc (X_1, X_2) ta có một mẫu ngẫu nhiên kích

thước n là W(X_1,X_2) =

(X_11, X_21), (X_12, X_22), \dots , (X1n, X2n)

.

- Bài toán so sánh hai kỳ vọng của hai biến ngẫu nhiên gốc X_1, X_2 được đưa về bài toán kiểm định

giả thuyết về kỳ vọng đối với biến ngẫu nhiên gốc Z = X_1 −X_2.

- Do đó, từ cặp giả thuyết so sánh hai kỳ vọng ban đầu

### [FORMULA]
1
H0 : \mu1 −\mu2 = ∆0, H1 : \mu1 −\mu2\neq ∆0;

### [FORMULA]
2
H0 : \mu1 −\mu2 = ∆0, H1 : \mu1 −\mu2 > ∆0;

### [FORMULA]
3
H0 : \mu1 −\mu2 = ∆0, H1 : \mu1 −\mu2 < ∆0;
ta chuyển về cặp giả thuyết một mẫu về kỳ vọng của biến ngẫu nhiên Z tương ứng,

### [FORMULA]
1
H0 : \muZ = ∆0, H1 : \muZ\neq ∆0;

### [FORMULA]
2
H0 : \muZ = ∆0, H1 : \muZ > ∆0;

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=131 | PAGE_RAW=131 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.4 So sánh hai kỳ vọng, mẫu cặp

## [CONTENT]
- Chọn tiêu chuẩn kiểm định:

T0 = Z −∆0

SZ/√n .
(35)

### [FORMULA]
Nếu giả thuyết H0 : \muZ = ∆0 là đúng thì T0 có phân phối t với n −1 bậc tựdo.

- Miền bác bỏgiả thuyết H0 được xác định như sau:

H0
H1
W\alpha
\muZ = ∆0
\muZ\neq ∆0
(−∞; −t\alpha/2(n −1)) ∪(t\alpha/2(n −1); +∞)
\muZ = ∆0
\muZ > ∆0
(t\alpha(n −1); +∞)
\muZ = ∆0
\muZ < ∆0
(−∞; −t\alpha(n −1))

- Lập mẫu cụ thể W(x_1,x_2) = {(x_11, x_21), (x_12, x_22), \dots , (x1n, x2n)}, từ zi = x1i −x2i,

i = 1, 2, \dots , n ta nhận được mẫu mới Wz = (z1, z2, \dots , zn). Từ đó, tính được giá trịquan sát
của tiêu chuẩn kiểm định.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=132 | PAGE_RAW=132 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.4 So sánh hai kỳ vọng, mẫu cặp

## [CONTENT]
Ví dụ29

Để so sánh hai chiếc cân A và B mới được đưa vào sử dụng, người ta dùng hai cân này cân trong
lượng (đơn vị: gam) của 8 lọhóa chất và thu được dữliệu sau:

Lọ
1
2
3
4
5
6
7
8
Cân A
5
20
16
22
24
14
18
20
Cân B
15
22
14
25
29
16
20
24

Đánh giá xem hai cân có giống nhau không với mức ý nghĩa 1%. Giả sử sựkhác biệt về trọng
lượng có phân phối xấp xỉphân phối chuẩn.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=133 | PAGE_RAW=133 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.4 So sánh hai kỳ vọng, mẫu cặp

## [CONTENT]
### [FORMULA]
Lời giải. Gọi X_1, X_2 lần lượt là trọng lượng của các lọhóa chất được cân bằng cân A và B. Đây là bài
toán so sánh hai kỳ vọng của hai biến ngẫu nhiên với mẫu cặp. Sử dụng phương pháp so sánh cặp, ta
thiết lập biến ngẫu nhiên Z = X_1 −X_2 và ký hiệu E(Z) = \muZ. Bài toán kiểm định được tiến hành
theo các bước sau.

### [FORMULA]
1
Cặp giả thuyết cần kiểm định H0 : \muZ = \mu1 −\mu2 = 0, H1 : \muZ = \mu1 −\mu2\neq 0.

2
Chọn tiêu chuẩn kiểm định T0 =
Z−0
SZ/√n. Nếu giả thuyết H0 là đúng, thì T0 ∼t(7).

3
Với \alpha = 0, 01, thì W\alpha = (−∞; −3, 499) ∪(3, 499; +∞).

4
Lập hiệu zi = x_i −y_i, i = 1, 2, \dots , 8.
Lọ
1
2
3
4
5
6
7
8
zi
−10
−2
2
−3
−5
−2
−2
−4
Tính

được z = −2, 625 và sz = 3, 4770, suy ra giá trịquan sát của tiêu chuẩn kiểm định

t0 = z −0

sz/√n = −2, 625

3, 4770

√

8 ≈−2, 1354.

5
Vì t0 = −2, 1354 /∈W\alpha nên chưa có cơ sởđểbác bỏgiả thuyết không H0, hay có thể xem hai
cân cho kết quả như nhau với mức ý nghĩa 1%.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=134 | PAGE_RAW=134 -->
# [TITLE] BÀI TOÁN

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.5 So sánh hai phương sai

## [CONTENT]
Xét hai biến ngẫu nhiên gốc X_i của hai tổng thể có phân phối chuẩn N(\mui, \sigma^2

### [FORMULA]
i ), i = 1, 2, trong đó
V (X_i) = \sigma^2

i , i = 1, 2 chưa biết. Bài toán đặt ra là hãy so sánh \sigma^2

1 và \sigma^2
2. Khi đó, tùy theo yêu cầu của
bài toán ta có các cặp giả thuyết cần kiểm định như sau:

### [FORMULA]
1
H0 : \sigma^2

### [FORMULA]
1 = \sigma^2
2; H1 : \sigma^2
1\neq \sigma^2
2.

### [FORMULA]
2
H0 : \sigma^2

### [FORMULA]
1 = \sigma^2
2; H1 : \sigma^2
1 > \sigma^2
2.

### [FORMULA]
3
H0 : \sigma^2

### [FORMULA]
1 = \sigma^2
2; H1 : \sigma^2
1 < \sigma^2
2.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=135 | PAGE_RAW=135 -->
# [TITLE] PHÂN PHỐI MẪU

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.5 So sánh hai phương sai

## [CONTENT]
Từ hai biến ngẫu nhiên gốc X_1 và X_2, ta lập hai mẫu ngẫu nhiên độ c lập WX1 = (X_11, X_12, \dots , X1n1)
kích thước n1 và WX2 = (X_21, X_22, \dots , X2n2) kích thước n^2. Khi đó, theo Định lý ??, thống kê

F = S^2

1/\sigma^2
1
S^2

2/\sigma^2
2

### [FORMULA]
có phân phối F với ν1 = n1 −1 và ν2 = n^2 −1 bậc tựdo. Phân phối mẫu này là cơ sởcho việc kiểm
định giả thuyết không H0 : \sigma^2

### [FORMULA]
1 = \sigma^2
2.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=136 | PAGE_RAW=136 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.5 So sánh hai phương sai

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

(2) Chọn tiêu chuẩn kiểm định

F0 = S^2

1
S^2

2
.
(36)

### [FORMULA]
Nếu giả thuyết H0 : \sigma^2

### [FORMULA]
1 = \sigma^2
2 là đúng thì thống kê F0 có phân phối F với ν1 = n1 −1 và
ν2 = n^2 −1 bậc tựdo.

(3) Miền bác bỏgiả thuyết H0 được xác định phụthuộc vào đối thuyết H1 như sau:

H0
H1
W\alpha
\sigma^2

### [FORMULA]
1 = \sigma^2
2
\sigma^2

1\neq \sigma^2
2
(−∞; f1−\alpha/2(ν1, ν2) ∪(f\alpha/2(ν1, ν2), +∞)
\sigma^2

### [FORMULA]
1 = \sigma^2
2
\sigma^2

1 > \sigma^2
2
(f\alpha(ν1, ν2), +∞)
\sigma^2

### [FORMULA]
1 = \sigma^2
2
\sigma^2

1 < \sigma^2
2
(−∞, f1−\alpha(ν1, ν2))

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=137 | PAGE_RAW=137 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.5 So sánh hai phương sai

## [CONTENT]
(4) Lập các mẫu cụ thể Wx1 = (x_11, x_12, \dots , x1n1) và Wx2 = (x_21, x_22, \dots , x2n2), tính giá trịquan

sát của tiêu chuẩn kiểm định

f0 = s^2

1
s^2

2
.

(5) Xét xem f0 có thuộc W\alpha hay không để kết luận.

(a) Nếu f0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu f0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

Quy tắc kiểm định trên được sử dụng cho trường hợp các mẫu có kích thước nhỏvà các biến ngẫu
nhiên gốc X_1 và X_2 có phân phối chuẩn.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=138 | PAGE_RAW=138 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.5 So sánh hai phương sai

## [CONTENT]
Ví dụ30

Thửnghiệm hai mẫu đạn của hai công ty khác nhau, người ta đo tốc độ xuất phát của đạn X_1, X_2
khi súng phát hỏa. Số liệu thửnghiệm của mẫu thứ nhất là n1 = 10, x_1 = 1210, s^2

1 = 2500 và của
mẫu thứ hai là n^2 = 10, x_2 = 1175, s^2

2 = 3600. Với mức ý nghĩa 5% có thể kết luận gì về chất
lượng giống nhau của hai mẫu đạn. Biết rằng tốc độ xuất phát của đạn của hai công ty là các biến
ngẫu nhiên có phân phối chuẩn.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=139 | PAGE_RAW=139 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.5 So sánh hai phương sai

## [CONTENT]
### [FORMULA]
Lời giải. Gọi \mu1 và \mu2 chỉtốc độ xuất phát trung bình của hai mẫu đạn tương ứng. Đây là bài toán so
sánh hai giá trịtrung bình của hai tổng thể phân phối chuẩn trường hợp hai phương sai V (X_1) = \sigma^2

### [FORMULA]
1
và V (X_2) = \sigma^2

2 chưa biết, mẫu kích thước n1 = 10 và n^2 = 10 nhỏhơn 30. Trước hết ta kiểm tra xem
X_1 và X_2 có cùng phương sai hay không.

### [FORMULA]
1
Cặp giả thuyết được đưa ra là H0 : \sigma^2

### [FORMULA]
1 = \sigma^2
2, H1 : \sigma^2
1 < \sigma^2
2.

### [FORMULA]
2
Chọn tiêu chuẩn kiểm định (36). Nếu giả thuyết H0 : \sigma^2

### [FORMULA]
1 = \sigma^2
2 là đúng thì thống kê F0 trong (36)
có phân phối F với ν1 = 9 và ν2 = 10 bậc tựdo.

3
Với \alpha = 5%, thì f0,025(9; 9) = 3, 18, suy ra W\alpha = (3, 18; +∞).

4
Ta có s^2

1 = 2500; s^2
2 = 3600; n1 = n^2 = 10, nên f0 = s^2
2
s^2

1
= 3600

2500 ≈1, 41.

### [FORMULA]
5
Vì f0 /∈W\alpha nên chưa có cơ sởbác bỏH0 : \sigma^2

### [FORMULA]
1 = \sigma^2
2, tức là giả thuyết về hai phương sai bằng
nhau chấp nhận được.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=140 | PAGE_RAW=140 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.5 So sánh hai phương sai

## [CONTENT]
Bây giờta so sánh hai giá trịtrung bình của hai tổng thể phân phối chuẩn, hai phương sai chưa biết,
nhưng chúng bằng nhau.

### [FORMULA]
1
Cặp giả thuyết cần kiểm định H0 : \mu1 = \mu2, H1 : \mu1\neq \mu2.

### [FORMULA]
2
Chọn tiêu chuẩn kiểm định (33). Nếu giả thuyết H0 : \mu1 = \mu2 là đúng, thì thống kê T0 trong (33)
có phân phối t với ν = n1 + n^2 −2 = 18 bậc tựdo.

3
Với \alpha = 0, 05, thì t0,025(18) = 2, 101 suy ra miền bác bỏgiả thuyết H0 là

W\alpha = (−∞; −2, 101) ∪(2, 101; +∞).

4
Tính giá trịquan sát của tiêu chuẩn kiểm định

t0 =
1210 −1175
r

9 × 2550 + 9 × 3600
10 + 10 −2

 1

10 + 1
10

 ≈1, 42.

5
Vì t0 /∈W\alpha nên chấp nhận giả thuyết H0, nghĩa là chất lượng của hai mẫu đạn là giống nhau với
mức ý nghĩa 5%.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=141 | PAGE_RAW=141 -->
# [TITLE] BÀI TOÁN

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.6 So sánh hai tỷ lệ

## [CONTENT]
Ta xét hai tổng thể độ c lập mà mỗi cá thể của từ ng tổng thể có hoặc không có dấu hiệu A. Gọi p1 và
p2 là tỷ lệcá thể có dấu hiệu A trong hai tổng thể tương ứng. Hai tỷ lệnày chưa biết. Bài toán đặt ra
là hãy so sánh p1 với p2. Tương tựnhư các mục trước, ta có các cặp giả thuyết cần kiểm định cho bài
toán này như sau:

### [FORMULA]
1
H0 : p1 = p2; H1 : p1\neq p2.

### [FORMULA]
2
H0 : p1 = p2; H1 : p1 > p2.

### [FORMULA]
3
H0 : p1 = p2; H1 : p1 < p2.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=142 | PAGE_RAW=142 -->
# [TITLE] PHÂN PHỐI MẪU

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.6 So sánh hai tỷ lệ

## [CONTENT]
Từ hai tổng thể, lập hai mẫu ngẫu nhiên độ c lập có kích thước n1 và n^2 và gọi Y_1 và Y_2 lần lượt là số
cá thể có dấu hiệu A trong mẫu thứ nhất và mẫu thứ hai. Giả sử rằng các điều kiện để xấp xỉphân
phối chuẩn cho phân phối nhịthức được thỏa mãn cho mỗi tổng thể. Khi đó, các thống kê \widehat{P}1 = Y_1/n1
và \widehat{P}2 = Y_2/n^2 xấp xỉphân phối chuẩn N(p1, p1(1 −p1)/n1) và N(p2, p2(1 −p2)/n^2) tương ứng. Suy
ra \widehat{P}1 −\widehat{P}2 xấp xỉphân phối chuẩn với kỳ vọng \mu b
P1−b
P2 = p1 −p2 và phương sai

\sigma^2

b
P1−b
P2 = p1(1−p1)

n1
+ p2(1−p2)

n^2
và thống kê Z =
( b
P1−b
P2)−(p1−p2)
√

p1(1−p1)/n1+p2(1−p2)/n^2 xấp xỉphân phối chuẩn tắc

### [FORMULA]
N(0; 1). Nếu giả thuyết không H0 : p1 = p2 là đúng và sử dụng điều kiện p1 = p2 = p, thì thống kê

Z =

\widehat{P}1 −\widehat{P}2
r

p(1 −p)

 1

n1

+ 1

n^2

xấp xỉphân phối chuẩn tắc N(0; 1). Một ước lượng gộp của tham số chung p là b P = Y_1+Y_2

n1+n^2 .

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=143 | PAGE_RAW=143 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.6 So sánh hai tỷ lệ

## [CONTENT]
(1) Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

(2) Chọn tiêu chuẩn kiểm định:

Z0 =

\widehat{P}1 −\widehat{P}2
r

b P(1 −b P)

 1

n1

+ 1

n^2

(37)

### [FORMULA]
Nếu giả thuyết H0 : p1 = p2 là đúng và nếu n1\hat{p}1 \ge5, n1(1 −\hat{p}1) \ge5, n^2\hat{p}2 \ge5 và
n^2(1 −\hat{p}2) \ge5 thì Z0 có phân phối xấp xỉphân phối chuẩn tắc N(0; 1).

(3) Miền bác bỏgiả thuyết H0 được xác định phụthuộc vào đối thuyết H1 như sau:

H0
H1
W\alpha
p1 = p2
p1\neq p2
(−∞, −z\alpha/2) ∪(z\alpha/2, +∞)
p1 = p2
p1 > p2
(z\alpha, +∞)
p1 = p2
p1 < p2
(−∞, −z\alpha)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=144 | PAGE_RAW=144 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.6 So sánh hai tỷ lệ

## [CONTENT]
(4) Lập mẫu cụ thể và tính giá trịquan sát của tiêu chuẩn kiểm định theo công thứ c:

z0 =
\hat{p}1 −\hat{p}2
r

\hat{p}(1 −\hat{p})

1
n1 +
1
n^2

(38)

trong đó, \hat{p}1 = y_1/n1, \hat{p}2 = y_2/n^2 và \hat{p} = (y_1 + y_2)/(n1 + n^2).

(5) Xét xem z0 có thuộc W\alpha hay không để kết luận.

(a) Nếu z0 ∈W\alpha thì bác bỏgiả thuyết H0.
(b) Nếu z0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=145 | PAGE_RAW=145 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.6 So sánh hai tỷ lệ

## [CONTENT]
Ví dụ31

Từ kho đồhộp thứ nhất lấy ngẫu nhiên 1000 hộp để kiểm tra thấy có 20 hộp bị hỏng. Từ kho đồ
hộp thứ hai lấy ngẫu nhiên 900 hộp kiểm tra thấy 30 hộp bị hỏng. Hỏi chất lượng bảo quả n của
hai kho có thực sựgiống nhau hay không với mức ý nghĩa 5%.

Lời giải. Gọi p1, p2 lần lượt là tỷ lệhộp hỏng ở kho đồhộp thứ nhất và thứ hai. Kiểm tra điều kiện
n1\hat{p}1 = 20 > 5, n1(1−\hat{p}1) = 980 > 5, n^2\hat{p}2 = 30 > 5 và n^2(1−\hat{p}2) = 870 > 5. Đây là bài toán so sánh
hai tỷ lệcủa hai tổng thể trong trường hợp hai mẫu có kích thước lớn. Các bước tiến hành như sau:

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=146 | PAGE_RAW=146 -->
# [TITLE] TIẾP CẬN CỔĐIỂN VỚI MỨC Ý NGHĨA CỐĐỊNH

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.6 So sánh hai tỷ lệ

## [CONTENT]
### [FORMULA]
1
Cặp giả thuyết cần kiểm định H0 : p1 = p2, H1 : p1\neq p2.

2
Chọn tiêu chuẩn kiểm định Z0 =

b
P1−b
P2
s

b
P (1−b
P )

1
n1 + 1

n^2

### [FORMULA]
. Nếu giả thuyết không H0 : p1 = p2 là đúng

thì thống kê Z0 xấp xỉphân phối chuẩn tắc N(0; 1).

3
Với \alpha = 0, 05, thì W\alpha = (−∞; −1, 96) ∪(1, 96; +∞).

4

z0 =
r

1
1000 +
1
900

 ≈−1, 8129.

5
Vì z0 = −1, 8129 /∈W\alpha nên chưa có cơ sởđểbác bỏgiả thuyết không H0, nghĩa là có thể xem
chất lượng bảo quả n của hai kho hàng là như nhau với mức ý nghĩa 5%.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=147 | PAGE_RAW=147 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.6 So sánh hai tỷ lệ

## [CONTENT]
1
Xác định dạng cụ thể của cặp giả thuyết cần kiểm định {H0, H1}.

### [FORMULA]
2
Chọn tiêu chuẩn kiểm định Z0 như trong (37). Nếu giả thuyết H0 : p1 = p2 là đúng và nếu
n1\hat{p}1 \ge5, n1(1 −\hat{p}1) \ge5, n^2\hat{p}2 \ge5 và n^2(1 −\hat{p}2) \ge5 thì Z0 xấp xỉphân phối chuẩn tắc.

3
Lập mẫu cụ thể và tính giá trịquan sát của tiêu chuẩn kiểm định theo công thứ c:

z0 =
\hat{p}1 −\hat{p}2
r

\hat{p}(1 −\hat{p})

1
n1 +
1
n^2

(39)

trong đó, \hat{p}1 = y_1/n1, \hat{p}2 = y_2/n^2 và \hat{p} = (y_1 + y_2)/(n1 + n^2).

4
P-giá trịđược xác định phụthuộc vào đối thuyết H1:

H0
H1
P-giá trị
p1 = p2
p1\neq p2
2[1 −Φ(|z0|)]
p1 = p2
p1 > p2
1 −Φ(z0)
p1 = p2
p1 < p2
Φ(z0)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=148 | PAGE_RAW=148 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.6 So sánh hai tỷ lệ

## [CONTENT]
Ví dụ32

Một nhà máy có hai phân xưởng sản xuất sản phẩm cùng loại. Kiểm tra ngẫu nhiên 100 sản phẩm
do máy I sản xuất thấy có 27 sản phẩm lỗi; kiểm tra ngẫu nhiên 100 sản phẩm do máy I sản xuất
thấy có 19 sản phẩm lỗi. Hỏi tỷ lệsản phẩm lỗi do hai máy sản xuất có như nhau không với mức ý
nghĩa 5%.

Lời giải. Đây là bài toán so sánh hai tỷ lệcủa hai tổng thể trường hợp mẫu có kích thước lớn. Các bước
tiến hành như sau:

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=149 | PAGE_RAW=149 -->
# [TITLE] TIẾP CẬN P-GIÁ TRỊ

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.6 So sánh hai tỷ lệ

## [CONTENT]
1
Tham số quan tâm trong bài toán này là p1 và p2 chỉtỷ lệphếphẩm do máy I và II sản xuất
tương ứng.

### [FORMULA]
2
Cặp giả thuyết cần kiểm định H0 : p1 = p2, H1 : p1\neq p2.

3
Tiêu chuẩn kiểm định Z0 =

b
P1−b
P2
s

b
P (1−b
P )

1
n1 + 1

n^2

### [FORMULA]
. Nếu giả thuyết H0 : p1 = p2 là đúng thì thống kê

Z0 xấp xỉphân phối chuẩn tắc N(0; 1).

4
nên

z0 =
r

1
100 +
1
100
 ≈1, 3442.

### [FORMULA]
5
Vì z0 = 1, 3442 nên P-giá trịlà P = 2[1 −Φ(1, 34)] = 2(1 −0, 909877) = 0, 180246. Do đó, chưa
có cơ sởbác bỏgiả thuyết không H0 : p1 = p2.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=150 | PAGE_RAW=150 -->
# [TITLE] PHƯƠNG PHÁP KHOẢNG TIN CẬY

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.6 So sánh hai tỷ lệ

## [CONTENT]
- Ta cũng có thể đưa ra kết luận tương tự, khi xấp xỉkhoảng tin cậy đối xứng 95% cho p1 −p2.

- Tính

z\alpha/2

s

\hat{p}1(1 −\hat{p}1)

n1

+ \hat{p}2(1 −\hat{p}2)

n^2

= 1, 96 ×

r

0, 27 × 0, 73
100
+ 0, 19 × 0, 81

100
≈0, 1161,

- Suy ra khoảng tin cậy đối xứng 95% cho sựkhác nhau về tỷ lệsản phẩm lỗi của hai máy là

(0, 27−0, 19)−0, 1161 < p1 −p2 < (0, 27−0, 19)+0, 1161 hay −0, 03612 < p1 −p2 < 0, 19612.

- Vì khoảng tin cậy chứa giá trị0 nên không có lý do gì để tin rằng tỷ lệsản phẩm lỗi do hai máy

sản xuất ra là khác nhau.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=151 | PAGE_RAW=151 -->
# [TITLE] 3.4 PHÂN TÍCH PHƯƠNG SAI

## [METADATA]
- **Section:** 3.3 Kiểm định giả thuyết về tham số của hai tổng thể
- **Subsection:** 3.3.6 So sánh hai tỷ lệ

## [CONTENT]
- Ví dụmởđầu
- Phân tích phương sai một nhân tố

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=152 | PAGE_RAW=152 -->
# [TITLE] NỘI DUNG

## [METADATA]
- **Section:** 3.4 Phân tích phương sai

## [CONTENT]
1
3.1 Giả thuyết thống kê và quy tắc kiểm định
3.1.1 Giả thuyết thống kê
3.1.2 Quy tắc kiểm định giả thuyết thống kê
3.1.3 Kiểm định một phía và hai phía
3.1.3 Mối liên hệgiữa kiểm định giả thuyết và khoảng tin cậy
3.1.4 Các bước giải bài toán kiểm định giả thuyết thống kê
2
3.2 Kiểm định giả thuyết về tham số của một tổng thể
3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết
3.2.2 Kiểm định giả thuyết về kỳ vọng, mẫu kích thước lớn
3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết
3.2.4 Kiểm định giả thuyết về phương sai
3.2.5 Kiểm định giả thuyết về tỷ lệ
3
3.3 Kiểm định giả thuyết về tham số của hai tổng thể
3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết
3.3.2 So sánh hai kỳ vọng, hai mẫu kích thước lớn
3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết
3.3.4 So sánh hai kỳ vọng, mẫu cặp
3.3.5 So sánh hai phương sai

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=153 | PAGE_RAW=153 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.1 Ví dụmởđầu

## [CONTENT]
Ví dụ33

Giả sử có năm giả ng viên A, B, C, D, E dạy môn Suy luận thống kê năm thứ hai ở Đại họ c Bách
khoa Hà Nội với số lượng sinh viên lớn. Đại họ c Bách khoa Hà Nội quan tâm xem điểm thi trung
bình của các sinh viên theo các giả ng viên này có khác nhau hay không? Gọi A, B, C, D, E tương
ứng là các tổng thể bao gồm điểm thi của tất cả các sinh viên theo họ c các giả ng viên
A, B, C, D, E và \muA, \muB, \muC, \muD, \muE tương ứng là giá trịtrung bình của các tổng thể A, B, C, D, E
hay là điểm thi trung bình của các sinh viên theo họ c các giả ng viên A, B, C, D, E. Đại họ c Bách
khoa Hà Nội cần kiểm định giả thuyết tất cả các giá trịtrung bình này bằng nhau

### [FORMULA]
H0 : \muA = \muB = \muC = \muD = \muE.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=154 | PAGE_RAW=154 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.1 Ví dụmởđầu

## [CONTENT]
Ví dụ33 (tiếp theo)

- Ta có thể áp dụng việc so sánh giá trịtrung bình của hai tổng thể bằng cách tiến hành một loạt

các kiểm định từ ng đôi

H(1)

### [FORMULA]
0
: \muA = \muB;
H(2)

### [FORMULA]
0
: \muA = \muC; \dots ; H(10)

### [FORMULA]
0
: \muD = \muE.

- Nếu ta không bác bỏ10 giả thuyết H(j)

0 , j = 1, 2, \dots , 10 này thì ta chấp nhận giả thuyết H0.
Nếu ít nhất một giả thuyết H(j)

0 , j = 1, 2, \dots , 10 bị bác bỏthì giả thuyết H0 cũng bị bác bỏ.

- Cách này phức tạp vì ta phải tiến hành nhiều kiểm định từ ng đôi.

- Trong mục này ta sẽ trình bày một cách khác để so sánh giá trịtrung bình của nhiều tổng thể và

gọi là Phân tích phương sai một nhân tố, viết tắt là ANOVA (Annalysis of Variance).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=155 | PAGE_RAW=155 -->
# [TITLE] BÀI TOÁN

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
- Cho k tổng thể X_j, j = 1, 2, \dots , k, có giá trịtrung bình và phương sai tương ứng là \muj và \sigma^2

j ,
j = 1, 2, \dots , k.

- Bài toán đặt ra là liệu k giá trịtrung bình này có bằng nhau hay không, tức là cần kiểm tra

cặp giả thuyết

### [FORMULA]
H0 : \mu1 = \mu2 = \dots = \muk;
H1 : tồn tại j1 và j2 sao cho \muj1\neq \muj2.
(40)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=156 | PAGE_RAW=156 -->
# [TITLE] NHẬN XÉT

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
- Bài toán so sánh nhiều giá trịtrung bình của nhiều tổng thể được áp dụng để đánh giá sựảnh

hưởng của một nhân tốtới một biến định lượng X.

- Giả sử ta quan tâm nghiên cứu đến mức độ ảnh hưởng của nhân tố A đến biến X. Ta xem xét

nhân tố A ở k mức khác nhau A1, \dots , Ak. Gọi \muj là giá trịtrung bình của biến X khi chịu tác
độ ng của nhân tố A ở mức Ai.

### [FORMULA]
- Giả thuyết H0 : \mu1 = \mu2 = \dots = \muk bị bác bỏcó nghĩa là nhân tố A có ảnh hưởng tới biến X.

- Chẳng hạn ta muốn nghiên cứu ảnh hưởng của phương pháp giả ng dạy tới điểm thi hết môn của

### [FORMULA]
sinh viên cho môn Suy luận thống kê. Biến định lượng X ở đây là điểm thi của sinh viên. Nhân tố
A ở đây là phương pháp. Ta xét k phương pháp giả ng dạy khác nhau A1, \dots , Ak. Gọi \muj là điểm
thi trung bình của các sinh viên theo họ c phương pháp Aj. Giả thuyết H0 : \mu1 = \mu2 = \dots = \muk
bị bác bỏcó nghĩa là phương pháp giả ng dạy có ảnh hưởng tới điểm thi.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=157 | PAGE_RAW=157 -->
# [TITLE] GIẢ THIẾT

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
- Giả sử với mỗi j = 1, 2, \dots , k, ta có mẫu ngẫu nhiên W (j)

X
= (X1j, X2j, \dots , Xnjj) kích thước nj
lấy ra từ tổng thể X_j.

- Các mẫu này được giả thiết là lấy độ c lập với nhau.

- Giả sử mỗi tổng thể X_j có phân phối chuẩn và phương sai của k tổng thể này (dù chưa biết)

nhưng bằng nhau,

\sigma^2

### [FORMULA]
1 = \sigma^2
2 = \dots = \sigma^2
k
(41)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=158 | PAGE_RAW=158 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
1 Chọn tiêu chuẩn kiểm định:

F0 =

 Pk

j=1 nj

X_j −X

2

/(k −1)
 Pk

j=1

 Pnj

i=1

Xij −X_j

2

/(n −k)

(42)

Với giả thiết các biến X_j có phân phối chuẩn, có cùng phương sai và nếu giả thuyết H0 đúng thì
F0 có phân phối F với k −1 và n −k bậc tựdo.

2 Miền bác bỏgiả thuyết H0 là
W\alpha = (f\alpha;k−1;n−k; +∞),

trong đó, f\alpha;k−1;n−k là giá trịtới hạn mức \alpha của phân phối F với bậc tựdo là k −1 và n −k.

3 Từ mẫu thu thập W (j)
x
= (x1j, x2j, \dots , xnjj), ta tính giá trịquan sát của tiêu chuẩn kiểm định
theo các bước sau.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=159 | PAGE_RAW=159 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
(1) Tính tổng

tj =

nj
X

i=1

xij, j = 1, 2, \dots , k; n =

k
X

j=1

nj;
t =

k
X

j=1

tj.

(2) Tính trung bình mẫu x_j của nhân tốthứj và trung bình chung x:

x_j = tj

nj

;
x = t

n.

(3) Tính tổng bình phương chung (sum of squar\tilde{s} total) SST theo công thứ c

SST =

k
X

j=1

nj
X

i=1

(xij −x)2 =

k
X

j=1

nj
X

i=1

x_2

ij −t2

n .

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=160 | PAGE_RAW=160 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
(4) Tính tổng bình phương do nhân tố(sum of squar\tilde{s} factors) SSF theo công thứ c

SSF =

k
X

j=1

nj(x_j −x)2 =

k
X

j=1

(njx2

j −2njx x_j + njx2) =

k
X

j=1

t2

j
nj

−2 t

n

k
X

j=1

tj + t2

n^2

k
X

j=1

nj

=

k
X

j=1

t2

j
nj

−t2

n .

(5) Tính tổng bình phương do sai số(sum of squar\tilde{s} error) SSE, theo công thứ c sau:

SSE =

k
X

j=1

h nj
X

i=1

xij −x_j

2i

=

k
X

j=1

 nj
X

i=1

x_2

ij −t2

j
nj

=

k
X

nj
X

x_2

ij −

k
X

t2

j
nj

= SST −SSF .

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=161 | PAGE_RAW=161 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
(6) Tính các trung bình bình phương

- Trung bình bình phương do nhân tốMSF

MSF = SSF

k −1,
k −1 là số bậc tựdo của SSF .

- Trung bình bình phương do sai số MSE

MSE = SSE

n −k ,
n −k là số bậc tựdo của SSE.

(7) Tính giá trịquan sát của tiêu chuẩn kiểm định

f0 = MSF

MSE

(43)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=162 | PAGE_RAW=162 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
Tổng hợp kết quả trong bảng sau, gọi là Bảng phân tích phương sai (Bảng ANOVA)

Nguồn
Tổng bình phương
Bậc tựdo
Phương sai
F
Nhân tố
SSF
k −1
MSF
Sai số
SSE
n −k
MSE
Tổng
SST
n −1
MSF /MSE

4 Xét xem f0 có thuộc W\alpha hay không để kết luận.

1
Nếu f0 ∈W\alpha thì bác bỏgiả thuyết H0.

2
Nếu f0 /∈W\alpha thì chưa có cơ sởđểbác bỏgiả thuyết H0.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=163 | PAGE_RAW=163 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
### [REMARK] Chú ý 1

Ta cũng có thể tính giá trịquan sát của tiêu chuẩn kiểm định (42) theo các bước sau:

(a) Tính trung bình mẫu x_j của nhân tốthứj và trung bình chung x:

x_j = 1

nj

nj
X

i=1

xij;
x = 1

n

k
X

j=1

xjnj,
n =

k
X

j=1

nj.

(2) Tính tổng bình phương do sai số SSE:

SSE =

k
X

j=1

h nj
X

i=1

xij −x_j

2i

.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=164 | PAGE_RAW=164 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
### [REMARK] Chú ý 1 (tiếp theo)

(4) Tính phương sai do nhân tốMSF

MSF = SSF

k −1.

Tính phương sai do sai số MSE

MSE = SSE

n −k .

(5) Tính f0

f0 = MSF

MSE

.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=165 | PAGE_RAW=165 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
Ví dụ34

Ban chấp hành liên chi đoàn SAMI muốn nghiên cứu ảnh hưởng của việc đi làm thêm đối với kết
quả họ c tập của sinh viên Đại họ c Bách khoa Hà Nội, họ đã thu thập ngẫu nhiên 3 nhóm sinh viên
về kết quả họ c tập và thời gian làm thêm trong tuần. Nhóm I gồm 7 sinh viên làm thêm ít hơn 6
giờ/tuần, Nhóm II gồm 7 sinh viên làm thêm từ6 đến 12 giờ/tuần; Nhóm III gồm 8 sinh viên làm
thêm nhiều hơn 12 giờ/tuần. Điểm trung bình họ c tập của các sinh viên được cho trong bảng sau:

Nhóm

I
6,3
7,0
6,5
6,6
7,2
6,9
6,4
II
7,2
6,6
6,1
5,8
6,8
7,1
5,9
III
6,3
5,8
6,0
5,5
5,2
6,5
5,3
6,2

Với kết quả trên, hãy cho biết thời gian đi làm thêm của sinh viên có ảnh hưởng đến kết quả họ c
tập của họ hay không, kết luận với mức ý nghĩa 5%. Giả thiết rằng kết quả họ c tập của sinh viên
mỗi nhóm có phân phối chuẩn và có cùng phương sai.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=166 | PAGE_RAW=166 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
### [FORMULA]
Lời giải Ví dụ34
Gọi X_1, X_2, X_3 là kết quả họ c tập của sinh viên nhóm I, II, III tương ứng với E(X_1) = \mu1,
E(X_2) = \mu2, E(X_3) = \mu3 là điểm trung bình họ c tập chưa biết.
Cặp giả thuyết cần kiểm định là

### [FORMULA]
- H0 : \mu1 = \mu2 = \mu3, nghĩa là thời gian đi làm thêm của sinh viên không ảnh hưởng đến kết quả

họ c tập của họ;

### [FORMULA]
- H1 : tồn tại j1 và j2 sao cho \muj1\neq \muj2, j1, j2 = 1, 2, 3, nghĩa là thời gian đi làm thêm có ảnh

hưởng đến kết quả họ c tập của sinh viên.

Ta tiến hành theo các bước sau.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=167 | PAGE_RAW=167 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
Lời giải Ví dụ34 (tiếp theo)

1 Chọn tiêu chuẩn kiểm định theo (42). Với giả thuyết H0 đúng thì F ∼F(2; 19).

2 Với \alpha = 0, 05, f0,05;2;19 = 3, 52, suy ra miền bác bỏgiả thuyết H0 là W\alpha = (3, 52; +∞).

3 Từ đầu bài ta tính giá trịquan sát của tiêu chuẩn kiểm định theo các bước sau:

(1) Tính giá trịtrung bình cho từ ng nhóm x_j và giá trịtrung bình chung cho cả ba nhóm x:

x_1 = 46, 9

7
= 6, 7;
x_2 = 45, 5

7
= 6, 5;
x_3 = 46, 8

8
= 5, 85;

x = 46, 9 + 45, 5 + 46, 8

7 + 7 + 8
= 6, 3273.

(2) Tính tổng bình phương sai số SSE (sựbiến thiên nội bộ nhóm):

SSE =

k
X

nj
X

(xij −x_j)2 = 0, 68 + 1, 96 + 1, 62 = 4, 26.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=168 | PAGE_RAW=168 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
Lời giải Ví dụ34 (tiếp theo)

(3) Tính tổng bình phương độ lệch giữa các nhóm SSF (sựbiến thiên gây ra bởi sựkhác nhau giữa

các nhóm):

SSF =

k
X

j=1

nj(x_j −x)2

= (6, 7 −6, 3273)2(7) + (6, 5 −6, 3273)2(7) + (5, 85 −6, 3273)2(8) = 3, 004.

(4) Tính phương sai do nhân tốMSF = SSF

k −1 = 3, 004

3 −1 = 1, 502.

Tính phương sai do sai số MSE = SSE

n −k = 4, 260

22 −3 = 0, 2242.

(5) Tính f0

f0 = MSF

MSE

= 1, 502

0, 2242 = 6, 6994.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=169 | PAGE_RAW=169 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
Lời giải Ví dụ34 (tiếp theo)

Bảng phân tích phương sai (Bảng ANOVA)

Nguồn
Tổng bình phương
Bậc tựdo
Phương sai
f0
Nhân tố
SSF = 3, 004
2
1, 502
Sai số
SSE = 4, 2602
19
0, 2242
Tổng
SST = 7, 264
21
6, 6994

4 Vì f0 = 6, 6994 ∈W\alpha nên bác bỏgiả thuyết H0. Tức là việc làm thêm có ảnh hưởng đến kết quả
họ c tập của sinh viên.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=170 | PAGE_RAW=170 -->
# [TITLE] KIỂM ĐỊNH PHI THAM SỐ

## [METADATA]
- **Section:** 3.4 Phân tích phương sai
- **Subsection:** 3.4.2 Phân tích phương sai một nhân tố

## [CONTENT]
- Kiểm định về phân phối xác suất
- Kiểm định về tính độ c lập

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=171 | PAGE_RAW=171 -->
# [TITLE] NỘI DUNG

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số

## [CONTENT]
1
3.1 Giả thuyết thống kê và quy tắc kiểm định
3.1.1 Giả thuyết thống kê
3.1.2 Quy tắc kiểm định giả thuyết thống kê
3.1.3 Kiểm định một phía và hai phía
3.1.3 Mối liên hệgiữa kiểm định giả thuyết và khoảng tin cậy
3.1.4 Các bước giải bài toán kiểm định giả thuyết thống kê
2
3.2 Kiểm định giả thuyết về tham số của một tổng thể
3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết
3.2.2 Kiểm định giả thuyết về kỳ vọng, mẫu kích thước lớn
3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết
3.2.4 Kiểm định giả thuyết về phương sai
3.2.5 Kiểm định giả thuyết về tỷ lệ
3
3.3 Kiểm định giả thuyết về tham số của hai tổng thể
3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết
3.3.2 So sánh hai kỳ vọng, hai mẫu kích thước lớn
3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết
3.3.4 So sánh hai kỳ vọng, mẫu cặp
3.3.5 So sánh hai phương sai

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=172 | PAGE_RAW=172 -->
# [TITLE] GIỚI THIỆU

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số

## [CONTENT]
- Trong các mục trước ta xét thủtục kiểm định giả thuyết liên quan đến tham số đặc trưng của

biến ngẫu nhiên (kỳ vọng, phương sai, tỷ lệ) gọi tắt là kiểm định tham số.

- Trong mục này ta nghiên cứu phương pháp kiểm định các giả thuyết về dạng phân phối xác suất

và tính độ c lập của các biến ngẫu nhiên (các giả thuyết phi tham số).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=173 | PAGE_RAW=173 -->
# [TITLE] BÀI TOÁN VÀ PHƯƠNG PHÁP

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.1 Kiểm định giả thuyết về phân phối của biến ngẫu nhiên

## [CONTENT]
- Trong nhiều bài toán thống kê, ta thường hay có giả thiết biến ngẫu nhiên gốc X có phân phối

chuẩn, hay phân phối Bernoulli\dots

- Trên thực tếta thường không biết phân phối xác suất của X, do đó, dẫn đến bài toán kiểm định

tính đúng đắn của những giả thuyết về phân phối xác suất.

- Cách giải quyết bài toán này giống như bài toán kiểm định tham số. Đầu tiên ta xác định giả

thuyết H0, chẳng hạn X có phân phối chuẩn và đối thuyết H1 là X không có phân phối đó.

- Sau đó, dựa trên một tiêu chuẩn kiểm định và tính toán trên tập mẫu đã có để đưa ra quyết định.

Loại tiêu chuẩn ở đây gọi là tiêu chuẩn phù hợp.

- Có nhiều loại tiêu chuẩn phù hợp khác nhau, ở đây ta dùng tiêu chuẩn khá thông dụng của K.

Pearson và sử dụng phân phối Chi-bình phương

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=174 | PAGE_RAW=174 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.1 Kiểm định giả thuyết về phân phối của biến ngẫu nhiên

## [CONTENT]
1 Giả sử chưa biết chính xác hàm phân phối xác suất FX(x) của biến ngẫu nhiên X. Nhưng có cơ
sởđểnêu lên giả thuyết hàm này là F0(x). Cặp giả thuyết đưa ra là

### [FORMULA]
H0 : FX(x) = F0(x);
H1 : FX(x)\neq F0(x).

Nếu giả thuyết H0 đúng ta có thể tính được

- Pi = P(X = x_i), i = 1, \dots , k nếu X là biến ngẫu nhiên rời rạc;

- Pi = P(ai \leX \leai+1), i = 1, 2, \dots , k nếu X là biến ngẫu nhiên liên tục.

2 Thực hiện n phép thửđộc lập đối với biến ngẫu nhiên X. Tần số lý thuyết của sựkiện (X = x_i)
là nPi, trong khi tần số thực nghiệm là ni. Rõ ràng hiệu số(ni −nPi)2 có thể dùng làm cơ sởđể
xét xem hàm phân phối xác suất của X có phải là F0(x) hay không. K. Pearson đã đưa ra tiêu
chuẩn kiểm định

\chi^2 =

k
X

i=1

(ni −nPi)2

niPi

(44)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=175 | PAGE_RAW=175 -->
# [TITLE] CÁC BƯỚC TIẾN HÀNH

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.1 Kiểm định giả thuyết về phân phối của biến ngẫu nhiên

## [CONTENT]
- Với n khá lớn, có thể coi \chi^2 có phân phối Chi-bình phương với (k −r −1) bậc tựdo, trong đó r số

tham số chưa biết của F0(x) cần phải ước lượng (chẳng hạn bằng phương pháp hợp lý cực đại).

3 Miền bác bỏgiả thuyết H0 với mức ý nghĩa \alpha là

W\alpha = (\chi^2

\alpha;k−r−1; +∞).

4 Với một mẫu cụ thể ta tính được giá trịcụ thể của \chi^2, ký hiệu là \chi^2
0 và xét xem \chi^2
0 có thuộc W\alpha
hay không để kết luận.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=176 | PAGE_RAW=176 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.1 Kiểm định giả thuyết về phân phối của biến ngẫu nhiên

## [CONTENT]
Ví dụ35

Số từ gọi (X) đến một trạm điện thoại trong một phút được cho trong bảng sau:

Số từ gọi (X)
0
1
2
3
4
5
6
Số phút tương ứng (ni)
17
22
26
20
11
2
2

Với mức ý nghĩa 1% có thể xem biến ngẫu nhiên X có phân phối Poisson không?

Lời giải Ví dụ35 Đây là bài toán kiểm định về phân phối xác suất của biến ngẫu nhiên gốc X.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=177 | PAGE_RAW=177 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.1 Kiểm định giả thuyết về phân phối của biến ngẫu nhiên

## [CONTENT]
Lời giải Ví dụ35 (tiếp theo)

### [FORMULA]
- Giả thuyết H0 : X có phân phối Poison; đối thuyết H1 : X không có phân phối Poisson.

### [FORMULA]
Tham số\lambda của phân phối Poisson chưa biết. Từ mẫu trên ta tính được x = 2, đây là ước lượng
của E(X) = \lambda.

- Để tính giá trịquan sát \chi^2

0 ta lập bảng tính toán như sau:

x_i
ni
pi = 2xi

x_i! e−2
npi
ni −npi

(ni−npi)2

npi
0
17
0,1353
13,53
3,47
0,89
1
22
0,2707
27,07
−5, 07
0,95
2
26
0,2707
27,07
−1, 07
0,04
3
20
0,1804
18,04
1, 96
0,21
4
11
0,0902
9,02
1, 98
0,43
5
2
0,0361
3,61
−1, 61
0,72
\ge6
2
0,0166
1,66
0, 34
0,07
Tổng
n = 100
P = 1, 000
\chi^2

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=178 | PAGE_RAW=178 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.1 Kiểm định giả thuyết về phân phối của biến ngẫu nhiên

## [CONTENT]
Lời giải Ví dụ35 (tiếp theo)

- Với mức ý nghĩa \alpha = 0, 01, k = 7, r = 1 (tham số chưa biết), miền bác bỏgiả thuyết H0 là

W\alpha = (\chi^2

0,10;7−1−1; +∞) = (15; +∞).

- Vì \chi^2

0 = 3, 31 /∈W\alpha nên chưa có cơ sởđểbác bỏH0, hay có thể xem X có phân phối Poisson với
tham số\lambda = 2.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=179 | PAGE_RAW=179 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.1 Kiểm định giả thuyết về phân phối của biến ngẫu nhiên

## [CONTENT]
Ví dụ36

Điều tra năng suất của một loại cây trồng X trên 200 mảnh đất ta thu được số liệu sau

Năng suất
(4; 6]
(6; 8]
(8; 10]
(10; 12]
(12; 14]
(14; 16]
(16; 18]
(18; 20]
(20; 22]
Số mảnh đất
15
26
25
30
26
21
24
20
13

Với mức ý nghĩa 5% có thể coi năng suất cây trồng có phân phối chuẩn không?

Lời giải Ví dụ36 Đây là bài toán kiểm định về phân phối xác suất của biến ngẫu nhiên X.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=180 | PAGE_RAW=180 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.1 Kiểm định giả thuyết về phân phối của biến ngẫu nhiên

## [CONTENT]
Lời giải Ví dụ36 (tiếp theo)

### [FORMULA]
- Giả thuyết H0 : X có phân phối chuẩn; đối thuyết H1 : X không có phân phối chuẩn.

### [FORMULA]
Hai tham số đặc trưng của phân phối chuẩn là E(X) = \mu và V (X) = \sigma^2 chưa biết. Từ mẫu trên
ta tính được x = 12, 63 và s^2 = 22, 04. Đây là hai ước lượng của E(X) = \mu và V (X) = \sigma^2 trong
phân phối chuẩn, suy ra s = 4, 695.

- Để tính các xác suất Pi = P(x_i \leX \lexi+1) ta áp dụng công thứ c

P(x_i \leX \lexi+1) = Φ

x_i+1 −\mu

\sigma

−Φ

x_i −\mu

\sigma

≃Φ

x_i+1 −x

s

−Φ

(x_i - \bar{x})

s

.

Đối với khoảng thứ nhất ta có thể mởrộng thành (−∞; 6) và khoảng cuối cùng thành (20; +∞)
để hợp của 9 khoảng này tạo thành toàn bộ trục số.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=181 | PAGE_RAW=181 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.1 Kiểm định giả thuyết về phân phối của biến ngẫu nhiên

## [CONTENT]
Lời giải Ví dụ36 (tiếp theo)

- Để tính giá trịquan sát \chi^2

0 ta lập bảng tính toán như sau:

(x_i; x_i+1)
Ui = (x_i - \bar{x})

s
Ui+1 = x_i+1−x

s
Φ(Ui)
Φ(Ui+1)
Pi
nPi
(−∞; 6)
−∞
−1, 41
−0, 5
−0, 4207
0,0793
15,86
(6; 8]
−1, 41
−0, 99
−0, 4027
−0, 3389
0,0818
16,36
(8; 10]
−0, 99
−0, 156
−0, 3389
−0, 2123
0,1266
25,32
(10; 12]
−0, 516
−0, 13
−0, 2123
−0, 0517
0,1606
32,12
(12; 14]
−0, 13
0, 29
−0, 0517
0, 1141
0,1658
33,16
(14; 16]
0, 29
0, 72
0, 1141
0, 2642
0,1501
30,02
(16; 18]
0, 72
1, 14
0, 2642
0, 3729
0,0197
21,71
(18; 20]
1, 14
1, 57
0, 3729
0, 4418
0,0689
13,78
(20; +∞)
1, 57
+∞
0, 4418
0, 5
0,0582
11,64
P pi = 1
P = 200

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=182 | PAGE_RAW=182 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.1 Kiểm định giả thuyết về phân phối của biến ngẫu nhiên

## [CONTENT]
Lời giải Ví dụ36 (tiếp theo)

- Giá trị\chi^2

0 = Pk
i=1

(ni −nPi)2

nPi

= 13, 32.

- Với mức ý nghĩa \alpha = 0, 05, k = 9, r = 2 (tham số chưa biết là \mu và \sigma^2), miền bác bỏgiả thuyết

H0 là

W\alpha = (\chi^2

0,05;9−2−1; +∞) = (12, 6; +∞).

- Vì \chi^2

0 = 13, 32 ∈W\alpha nên bác bỏH0, không thể xem X có phân phối chuẩn.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=183 | PAGE_RAW=183 -->
# [TITLE] BÀI TOÁN VÀ PHƯƠNG PHÁP

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.2 Kiểm định giả thuyết về tính độ c lập giữa hai dấu hiệu định tính

## [CONTENT]
- Giả sử quan sát đồng thời hai đặc tính A và B trên cùng một phần tử.

- Đặc tính A có h thuộc tính A1, A2, \dots , Ah, đặc tính B có k thuộc tính B1, B2, \dots , Bk.

### [FORMULA]
- Để kiểm định giả thuyết H0 : A và B độ c lập với giả thuyết đối H1 : A và B không độ c lập, ta

lập mẫu kích thước n phần tửvà trình bày kết quả thu được ở bảng dưới đây:

HHHHH
A

B
B1
\dots
Bj
\dots
Bk
Tổng số ni

A1
n11
\dots
n1j
\dots
n1h
n1
...
...
...
...
...
...
...
Ai
ni1
\dots
nij
\dots
nih
ni
...
...
...
...
...
...
...
Ah
nh1
\dots
nhj
\dots
nhk
nh
Tổng số mj
m1
\dots
mj
\dots
mk

P = n

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=184 | PAGE_RAW=184 -->
# [TITLE] BÀI TOÁN VÀ PHƯƠNG PHÁP

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.2 Kiểm định giả thuyết về tính độ c lập giữa hai dấu hiệu định tính

## [CONTENT]
- Trong đó, n là kích thước mẫu, ni tổng số phần tửmang thuộc tính Ai, mj tổng số phần tử

mang thuộc tính Bj, nij số phần tửđồng thời mang thuộc tính Ai và Bj. Khi n khá lớn, theo
định nghĩa thống kê về xác suất

P(AiBj) ≃nij

n ;
P(Ai) ≃ni

n ;
P(Bj) ≃mj

n .

- Nếu giả thuyết H0 đúng, tức là A và B độ c lập, thì các thuộc tính thành phần Ai và Bj cũng

độ c lập. Do đó P(AiBj) = P(Ai)P(Bj). Tức là

nij

n ≃ni

n × mj

n ,
i = 1, \dots , h; j = 1, \dots , k.

- Lập tổng

\chi^2 = n

h
X

k
X

nij

n −ni

n

mj

n

2

ni

n

mj

n

= n

h
X

k
X

n^2

ij
nimj

−1

.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=185 | PAGE_RAW=185 -->
# [TITLE] BÀI TOÁN VÀ PHƯƠNG PHÁP

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.2 Kiểm định giả thuyết về tính độ c lập giữa hai dấu hiệu định tính

## [CONTENT]
- Người ta chứng minh được rằng khi n khá lớn và nếu giả thuyết H0 đúng thì

\chi^2 = n

h
X

i=1

k
X

j=1

n^2

ij
nimj

−1

(45)

có phân phối Khi-bình phương với (k −1)(h −1) bậc tựdo.

- Vì vậy, với mức ý nghĩa \alpha miền bác bỏgiả thuyết H0 là

W\alpha = (\chi^2

\alpha;(k−1)(h−1); +∞).

- Tính giá trịquan sát của \chi^2, ký hiệu là \chi^2

0 và xét xem \chi^2
0 có thuộc W\alpha hay không để kết luận.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=186 | PAGE_RAW=186 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.2 Kiểm định giả thuyết về tính độ c lập giữa hai dấu hiệu định tính

## [CONTENT]
Ví dụ37

Để nghiên cứu tính chất “di truyền xã hội” ở hai thếhệ“cha mẹ” và “con cái” người ta quan sát
ngẫu nhiên 1000 gia đình và thu được kết quả sau:

HHHHH
A

B
Tri thứ c
Công nhân
Nông dân
ni

Tri thứ c
80
15
5
100
Công nhân
50
300
50
400
Nông dân
20
185
295
500
mj
150
500
350
1000

Trong đó A là nhóm xã hội của cha mẹ, B là nhóm xã hội của con. Với mức ý nghĩa 5% có thể
xem nhóm xã hội của bốmẹvà nhóm xã hội của con độ c lập hay không?

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=187 | PAGE_RAW=187 -->
# [TITLE] VÍ DỤ

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.2 Kiểm định giả thuyết về tính độ c lập giữa hai dấu hiệu định tính

## [CONTENT]
Lời giải Ví dụ37 Đây là bài toán kiểm tra tính độ c lập của hai dấu hiệu định tính.

### [FORMULA]
- Giả thuyết H0 : A và B độ c lập; đối thuyết H1 : A và B không độ c lập.

- Với mức ý nghĩa 5%, \chi^2

\alpha;(k−1)(h−1) = \chi^2

0,05;4 = 9, 5 nên

W\alpha = (9, 5; +∞).

- Từ bảng số liệu trên tính toán được \chi^2

0 = 588, 7.

- Vì \chi^2

0 ∈W\alpha nên bác bỏgiả thuyết H0 nghĩa là nhóm xã hội của bốmẹvà con cái có mối phụ
thuộc chặt chẽ.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=188 | PAGE_RAW=188 -->
# [TITLE] PHỤLỤC

## [METADATA]
- **Section:** 3.5 Kiểm định phi tham số
- **Subsection:** 3.5.2 Kiểm định giả thuyết về tính độ c lập giữa hai dấu hiệu định tính

## [CONTENT]
- Bảng giá trịhàm phân phối chuẩn tắc

- Bảng giá trịtới hạn phân phối khi-bình

phương

- Bảng giá trịtới hạn phân phối t

- Bảng giá trịtới hạn phân phối F

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=189 | PAGE_RAW=189 -->
# [TITLE] NỘI DUNG

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
1
3.1 Giả thuyết thống kê và quy tắc kiểm định
3.1.1 Giả thuyết thống kê
3.1.2 Quy tắc kiểm định giả thuyết thống kê
3.1.3 Kiểm định một phía và hai phía
3.1.3 Mối liên hệgiữa kiểm định giả thuyết và khoảng tin cậy
3.1.4 Các bước giải bài toán kiểm định giả thuyết thống kê
2
3.2 Kiểm định giả thuyết về tham số của một tổng thể
3.2.1 Kiểm định giả thuyết về kỳ vọng, phương sai đã biết
3.2.2 Kiểm định giả thuyết về kỳ vọng, mẫu kích thước lớn
3.2.3 Kiểm định giả thuyết về kỳ vọng, phương sai chưa biết
3.2.4 Kiểm định giả thuyết về phương sai
3.2.5 Kiểm định giả thuyết về tỷ lệ
3
3.3 Kiểm định giả thuyết về tham số của hai tổng thể
3.3.1 So sánh hai kỳ vọng, hai phương sai đã biết
3.3.2 So sánh hai kỳ vọng, hai mẫu kích thước lớn
3.3.3 So sánh hai kỳ vọng, hai phương sai chưa biết
3.3.4 So sánh hai kỳ vọng, mẫu cặp
3.3.5 So sánh hai phương sai

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=190 | PAGE_RAW=190 -->
# [TITLE] BẢNG GIÁ TRỊHÀM PHÂN PHỐI CHUẨN TẮC

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
Phụlục Bảng 1

Φ(z) = P(Z < z) =
1
√

2π

z
Z

−∞

z
0
.
Φ(z)

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=191 | PAGE_RAW=191 -->
# [TITLE] BẢNG GIÁ TRỊHÀM PHÂN PHỐI CHUẨN TẮC

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
z
0, 00
0, 01
0, 02
0, 03
0, 04
0, 05
0, 06
0, 07
0, 08
0, 09

0, 0
0, 500000
0, 503989
0, 507978
0, 511967
0, 515953
0, 519939
0, 532922
0, 527903
0, 531881
0, 535856
0, 1
0, 539828
0, 543795
0, 547758
0, 551717
0, 555760
0, 559618
0, 563559
0, 567495
0, 571424
0, 575345
0, 2
0, 579260
0, 583166
0, 587064
0, 590954
0, 594835
0, 598706
0, 602568
0, 606420
0, 610261
0, 614092
0, 3
0, 617911
0, 621719
0, 625516
0, 629300
0, 633072
0, 636831
0, 640576
0, 644309
0, 648027
0, 651732
0, 4
0, 655422
0, 659097
0, 662757
0, 666402
0, 670031
0, 673645
0, 677242
0, 680822
0, 684386
0, 687933

0, 5
0, 691462
0, 694974
0, 698468
0, 701944
0, 705401
0, 708840
0, 712260
0, 715661
0, 719043
0, 722405
0, 6
0, 725747
0, 729069
0, 732371
0, 735653
0, 738914
0, 742154
0, 745373
0, 748571
0, 751748
0, 754903
0, 7
0, 758036
0, 761148
0, 764238
0, 767305
0, 770350
0, 773373
0, 776373
0, 779350
0, 782305
0, 785236
0, 8
0, 788145
0, 791030
0, 793892
0, 796731
0, 799546
0, 802338
0, 805106
0, 807850
0, 810570
0, 813267
0, 9
0, 815940
0, 818589
0, 821214
0, 823815
0, 826391
0, 828944
0, 831472
0, 833977
0, 836457
0, 838913

1, 0
0, 841345
0, 843752
0, 846136
0, 848495
0, 850830
0, 853141
0, 855428
0, 857690
0, 859929
0, 862143
1, 1
0, 864334
0, 866500
0, 868643
0, 870762
0, 872857
0, 874928
0, 876976
0, 878999
0, 881000
0, 882977
1, 2
0, 884930
0, 886860
0, 888767
0, 890651
0, 892512
0, 894350
0, 896165
0, 897958
0, 899727
0, 901475
1, 3
0, 903199
0, 904902
0, 906582
0, 908241
0, 909877
0, 911492
0, 913085
0, 914657
0, 916207
0, 917736
1, 4
0, 919243
0, 920730
0, 922196
0, 923641
0, 925066
0, 926471
0, 927855
0, 929219
0, 930563
0, 931888

1, 5
0, 933193
0, 934478
0, 935744
0, 936992
0, 938220
0, 939429
0, 940620
0, 941792
0, 942947
0, 944083
1, 6
0, 945201
0, 946301
0, 947384
0, 948449
0, 949497
0, 950529
0, 951543
0, 952540
0, 953521
0, 954486
1, 7
0, 955435
0, 956367
0, 957284
0, 958185
0, 959071
0, 959941
0, 960796
0, 961636
0, 962462
0, 963273
1, 8
0, 964070
0, 964852
0, 965621
0, 966375
0, 967116
0, 967843
0, 968557
0, 969258
0, 969946
0, 970621
1, 9
0, 971283
0, 971933
0, 972571
0, 973197
0, 973810
0, 974412
0, 975002
0, 975581
0, 976148
0, 976705

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=192 | PAGE_RAW=192 -->
# [TITLE] BẢNG GIÁ TRỊHÀM PHÂN PHỐI CHUẨN TẮC

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
z
0, 00
0, 01
0, 02
0, 03
0, 04
0, 05
0, 06
0, 07
0, 08
0, 09

2, 0
0, 977250
0, 977784
0, 978308
0, 978822
0, 979325
0, 979818
0, 980301
0, 980774
0, 981237
0, 981691
2, 1
0, 982136
0, 982571
0, 982997
0, 983414
0, 983823
0, 984222
0, 984614
0, 984997
0, 985371
0, 985738
2, 2
0, 986097
0, 986447
0, 986791
0, 987126
0, 987455
0, 987776
0, 988089
0, 988396
0, 988696
0, 988989
2, 3
0, 989276
0, 989556
0, 989830
0, 990097
0, 990358
0, 990613
0, 990863
0, 991106
0, 991344
0, 991576
2, 4
0, 991802
0, 992024
0, 992240
0, 992451
0, 992656
0, 992857
0, 993053
0, 993244
0, 993431
0, 993613

2, 5
0, 993790
0, 993963
0, 994132
0, 994297
0, 994457
0, 994614
0, 994766
0, 994915
0, 995060
0, 995201
2, 6
0, 995339
0, 995473
0, 995604
0, 995731
0, 995855
0, 995975
0, 996093
0, 996207
0, 996319
0, 996427
2, 7
0, 996533
0, 996636
0, 996736
0, 996833
0, 996928
0, 997020
0, 997110
0, 997197
0, 997282
0, 997365
2, 8
0, 997445
0, 997523
0, 997599
0, 997673
0, 997744
0, 997814
0, 997882
0, 997948
0, 998012
0, 998074
2, 9
0, 998134
0, 998193
0, 998250
0, 998305
0, 998359
0, 998411
0, 998462
0, 998511
0, 998559
0, 998605

3, 0
0, 998650
0, 998694
0, 998736
0, 998777
0, 998817
0, 998856
0, 998893
0, 998930
0, 998965
0, 998999
3, 1
0, 999032
0, 999065
0, 999096
0, 999126
0, 999155
0, 999184
0, 999211
0, 999238
0, 999264
0, 999289
3, 2
0, 999313
0, 999336
0, 999359
0, 999381
0, 999402
0, 999423
0, 999443
0, 999462
0, 999481
0, 999499
3, 3
0, 999517
0, 999533
0, 999550
0, 999566
0, 999581
0, 999596
0, 999610
0, 999624
0, 999638
0, 999650
3, 4
0, 999663
0, 999675
0, 999687
0, 999698
0, 999709
0, 999720
0, 999730
0, 999740
0, 999749
0, 999758

3, 5
0, 999767
0, 999776
0, 999784
0, 999792
0, 999800
0, 999807
0, 999815
0, 999821
0, 999828
0, 999835
3, 6
0, 999841
0, 999847
0, 999853
0, 999858
0, 999864
0, 999869
0, 999874
0, 999879
0, 999883
0, 999888
3, 7
0, 999892
0, 999896
0, 999900
0, 999904
0, 999908
0, 999912
0, 999915
0, 999918
0, 999922
0, 999925
3, 8
0, 999928
0, 999931
0, 999933
0, 999936
0, 999938
0, 999941
0, 999943
0, 999946
0, 999948
0, 999950
3, 9
0, 999952
0, 999954
0, 999956
0, 999958
0, 999959
0, 999961
0, 999963
0, 999964
0, 999966
0, 999967

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=193 | PAGE_RAW=193 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI KHI-BÌNH PHƯƠNG

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
Phụlục Bảng 2

P[X > \chi^2

\alpha(ν)] =

∞
Z

\chi^2\alpha(ν)

f X(x)dx = \alpha X ∼\chi^2(ν).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=194 | PAGE_RAW=194 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI KHI-BÌNH PHƯƠNG

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
PPPPP
ν

\alpha
0, 995
0, 990
0, 975
0, 95
0, 050
0, 025
0, 010
0,005

1
0,0000393
0,000157
0,000982
0,000393
3,841
5,024
6,635
7,879
2
0,0100
0,0201
0,0506
0,103
5,991
7,378
9,210
10,597
3
0,0717
0,115
0,216
0,352
7,815
9,348
11,345
12,838
4
0,207
0,297
0,484
0,711
9,488
11,143
13,277
14,860
5
0,412
0,554
0,831
1,145
11,071
12,833
15,086
16,749
6
0,676
0,872
1,237
1,635
12,592
14,449
16,812
18,548
7
0,989
1,239
1,690
2,167
14,067
16,013
18,475
20,278
8
1,344
1,646
2,180
2,733
15,507
17,535
20,090
21,955
9
1,735
2,088
2,700
3,325
16,919
19,023
21,666
23,590
10
2,156
2,558
3,247
3,940
18,307
20,483
23,209
25,188

11
2,603
3,053
3,816
4,575
19,675
21,920
24,725
26,758
12
3,074
3,571
4,404
5,226
21,026
23,337
26,217
28,299
13
3,565
4,107
5,009
5,982
22,362
24,736
27,688
29,820
14
4,075
4,660
5,629
6,571
23,685
26,119
29,142
31,320
15
4,601
5,229
6,262
7,261
24,996
27,499
30,578
32,801
16
5,142
5,812
6,908
7,962
26,296
28,845
32,000
34,268
17
5,697
6,408
7,564
8,672
27,587
30,191
33,409
35,717
18
6,265
7,015
8,231
9,390
28,869
31,526
34,805
37,156
19
6,844
7,633
8,907
10,117
30,144
32,853
36,191
38,581
20
7,434
8,260
9,591
10,851
31,410
34,170
37,566
39,997

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=195 | PAGE_RAW=195 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI KHI-BÌNH PHƯƠNG

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
PPPP
P
ν

\alpha
0, 995
0, 990
0, 975
0, 95
0, 050
0, 025
0, 010
0,005

21
8,034
8,897
10,283
11,591
32,671
35,479
38,932
41,400
22
8,643
9,542
10,982
12,388
33,926
36,781
40,289
42,796
23
9,260
10,196
11,689
13,091
35,172
38,075
41,638
44,184
24
9,886
10,856
12,401
13,848
36,415
39,364
42,980
45,559
25
10,520
11,524
13,120
14,611
37,652
40,646
44,314
46,930
26
11,160
12,198
13,844
15,379
38,885
41,924
45,643
48,290
27
11,808
12,879
14,573
16,151
40,113
43,195
46,963
49,647
28
12,461
13,565
15,308
16,928
41,337
44,461
48,278
50,994
29
13,121
14,256
16,047
17,708
42,557
45,722
49,588
52,338
30
13,787
14,953
16,791
18,493
43,773
46,979
50,892
53,673

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=196 | PAGE_RAW=196 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI t

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
Phụlục Bảng 3

P[T > t\alpha(ν)] = \alpha, T ∼t(ν).

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=197 | PAGE_RAW=197 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI t

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
```````
`
Bậc tựdo

1 −\alpha
0, 90
0, 95
0, 975
0, 99
0, 995
0, 998
0,9995

1
3,078
6,314
12,706
31,821
63,526
318,309
363,6
2
1,886
2,920
4,303
6,965
9,925
22,327
31,600
3
1,638
2,353
3,128
4,541
5,841
10,215
12,922
4
1,533
2,132
2,776
3,747
4,604
7,173
8,610
5
1,476
2,015
2,571
3,365
4,032
5,893
6,869
6
1,440
1,943
2,447
3,143
3,707
5,208
5,959
7
1,415
1,895
2,365
2,998
3,499
4,705
5,408
8
1,397
1,860
2,306
2,896
3,355
4,501
5,041
9
1,383
1,833
2,262
2,821
3,250
4,297
4,781
10
1,372
1,812
2,228
2,764
3,169
4,144
4,587

11
1,363
1,796
2,201
2,718
3,106
4,025
4,437
12
1,356
1,782
2,179
2,681
3,055
3,930
4,318
13
1,350
1,771
2,160
2,650
3,012
3,852
4,221
14
1,345
1,761
2,145
2,624
2,977
3,787
4,140
15
1,341
1,753
2,131
2,606
2,947
3,733
4,073
16
1,337
1,746
2,120
2,583
2,921
3,686
4,015
17
1,333
1,740
2,110
2,567
2,898
3,646
3,965
18
1,330
1,734
2,101
2,552
2,878
3,610
3,922
19
1,328
1,729
2,093
2,539
2,861
3,579
3,883
20
1,325
1,725
2,086
2,528
2,845
3,552
3,850

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=198 | PAGE_RAW=198 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI t

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
```````
`
Bậc tựdo

1 −\alpha
0, 90
0, 95
0, 975
0, 99
0, 995
0, 998
0,9995

21
1,323
1,721
2,080
2,518
2,831
3,527
3,819
22
1,321
1,717
2,074
2,508
2,819
3,505
3,792
23
1,319
1,714
2,069
2,500
2,807
3,485
3,767
24
1,318
1,711
2,064
2,492
2,797
3,467
3,745
25
1,316
1,708
2,060
2,485
2,787
3,450
3,725
26
1,315
1,796
2,056
2,479
2,779
3,435
3,707
27
1,314
1,703
2,052
2,473
2,771
3,421
3,690
28
1,313
1,701
2,048
2,467
2,763
3,408
3,674
29
1,311
1,699
2,045
2,462
2,756
3,396
3,659
+∞
1,282
1,645
1,960
2,326
2,576
3,090
3,291

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=199 | PAGE_RAW=199 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI F

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
Phụlục Bảng 4

Ký hiệu f\alpha(ν1, ν2) là giá trịtới hạn phân phối F ứng với bậc tựdo ν1 và ν2 mà ở đó ta tìm được
diện tích của miền phẳng được giới hạn bởi đường cong f X(x), trục hoành và bên phải của
f\alpha(ν1, ν2) bằng \alpha.

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=200 | PAGE_RAW=200 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI F, \alpha = 0, 05

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
PPPPP
ν2

ν1
1
2
3
4
5
6
7
8
9

1
161.45
199.50
215.71
224.58
230.16
233.99
236.77
238.88
240.54
2
18.51
19.00
19.16
19.25
19.30
19.33
19.35
19.37
19.38
3
10.13
9.55
9.28
9.12
9.01
8.94
8.89
8.85
8.81
4
7.71
6.94
6.59
6.39
6.26
6.16
6.09
6.04
6.00
5
6.61
5.79
5.41
5.19
5.05
4.95
4.88
4.82
4.77
6
5.99
5.14
4.76
4.53
4.39
4.28
4.21
4.15
4.10
7
5.59
4.74
4.35
4.12
3.97
3.87
3.79
3.73
3.68
8
5.32
4.46
4.07
3.84
3.69
3.58
3.50
3.44
3.39
9
5.12
4.26
3.86
3.63
3.48
3.37
3.29
3.23
3.18
10
4.96
4.10
3.71
3.48
3.33
3.22
3.14
3.07
3.02

11
4.84
3.98
3.59
3.36
3.20
3.09
3.01
2.95
2.90
12
4.75
3.89
3.49
3.26
3.11
3.00
2.91
2.85
2.80
13
4.67
3.81
3.41
3.18
3.03
2.92
2.83
2.77
2.71
14
4.60
3.74
3.34
3.11
2.96
2.85
2.76
2.70
2.65
15
4.54
3.68
3.29
3.06
2.90
2.79
2.71
2.64
2.59
16
4.49
3.63
3.24
3.01
2.85
2.74
2.66
2.59
2.54
17
4.45
3.59
3.20
2.96
2.81
2.70
2.61
2.55
2.49
18
4.41
3.55
3.16
2.93
2.77
2.66
2.58
2.51
2.46
19
4.38
3.52
3.13
2.90
2.74
2.63
2.54
2.48
2.42
20
4.35
3.49
3.10
2.87
2.71
2.60
2.51
2.45
2.39

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=201 | PAGE_RAW=201 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI F, \alpha = 0, 05

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
PPPPP
ν2

ν1
1
2
3
4
5
6
7
8
9

21
4.32
3.47
3.07
2.84
2.68
2.57
2.49
2.42
2.37
22
4.30
3.44
3.05
2.82
2.66
2.55
2.46
2.40
2.34
23
4.28
3.42
3.03
2.80
2.64
2.53
2.44
2.37
2.32
24
4.26
3.40
3.01
2.78
2.62
2.51
2.42
2.36
2.30
25
4.24
3.39
2.99
2.76
2.60
2.49
2.40
2.34
2.28
26
4.23
3.37
2.98
2.74
2.59
2.47
2.39
2.32
2.27
27
4.21
3.35
2.96
2.73
2.57
2.46
2.37
2.31
2.25
28
4.20
3.34
2.95
2.71
2.56
2.45
2.36
2.29
2.24
29
4.18
3.33
2.93
2.70
2.55
2.43
2.35
2.28
2.22
30
4.17
3.32
2.92
2.69
2.53
2.42
2.33
2.27
2.21

40
4.08
3.23
2.84
2.61
2.45
2.34
2.25
2.18
2.12

60
4.00
3.15
2.76
2.53
2.37
2.25
2.17
2.10
2.04

120
3.92
3.07
2.68
2.45
2.29
2.18
2.09
2.02
1.96

∞
3.84
3.00
2.60
2.37
2.21
2.10
2.01
1.94
1.88

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=202 | PAGE_RAW=202 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI F, \alpha = 0, 05

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
PPPPP
ν2

ν1
10
12
15
20
24
30
40
60
120
∞

1
241,88
243,91
245,95
248,01
249,05
250,10
251,14
252,20
253,25
254,31
2
19,40
19,41
19,43
19,45
19,45
19,46
19,47
19,48
19,49
19,50
3
8,79
8,74
8,70
8,66
8,64
8,62
8,59
8,57
8,55
8,53
4
5,96
5,91
5,86
5,80
5,77
5,75
5,72
5,69
5,66
5,63
5
4,74
4,68
4,62
4,56
4,53
4,50
4,46
4,43
4,40
4,36
6
4,06
4,00
3,94
3,87
3,84
3,81
3,77
3,74
3,70
3,67
7
3,64
3,57
3,51
3,44
3,41
3,38
3,34
3,30
3,27
3,23
8
3,35
3,28
3,22
3,15
3,12
3,08
3,04
3,01
2,97
2,93
9
3,14
3,07
3,01
2,94
2,90
2,86
2,83
2,79
2,75
2,71
10
2,98
2,91
2,85
2,77
2,74
2,70
2,66
2,62
2,58
2,54

11
2,85
2,79
2,72
2,65
2,61
2,57
2,53
2,49
2,45
2,40
12
2,75
2,69
2,62
2,54
2,51
2,47
2,43
2,38
2,34
2,30
13
2,67
2,60
2,53
2,46
2,42
2,38
2,34
2,30
2,25
2,21
14
2,60
2,53
2,46
2,39
2,35
2,31
2,27
2,22
2,18
2,13
15
2,54
2,48
2,40
2,33
2,29
2,25
2,20
2,16
2,11
2,07
16
2,49
2,42
2,35
2,28
2,24
2,19
2,15
2,11
2,06
2,01
17
2,45
2,38
2,31
2,23
2,19
2,15
2,10
2,06
2,01
1,96
18
2,41
2,34
2,27
2,19
2,15
2,11
2,06
2,02
1,97
1,92
19
2,38
2,31
2,23
2,16
2,11
2,07
2,03
1,98
1,93
1,88
20
2,35
2,28
2,20
2,12
2,08
2,04
1,99
1,95
1,90
1,84

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=203 | PAGE_RAW=203 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI F, \alpha = 0, 05

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
PPPPP
ν2

ν1
10
12
15
20
24
30
40
60
120
∞

21
2,32
2,25
2,18
2,10
2,05
2,01
1,96
1,92
1,87
1,81
22
2,30
2,23
2,15
2,07
2,03
1,98
1,94
1,89
1,84
1,78
23
2,27
2,20
2,13
2,05
2,01
1,96
1,91
1,86
1,81
1,76
24
2,25
2,18
2,11
2,03
1,98
1,94
1,89
1,84
1,79
1,73
25
2,24
2,16
2,09
2,01
1,96
1,92
1,87
1,82
1,77
1,71
26
2,22
2,15
2,07
1,99
1,95
1,90
1,85
1,80
1,75
1,69
27
2,20
2,13
2,06
1,97
1,93
1,88
1,84
1,79
1,73
1,67
28
2,19
2,12
2,04
1,96
1,91
1,87
1,82
1,77
1,71
1,65
29
2,18
2,10
2,03
1,94
1,90
1,85
1,81
1,75
1,70
1,64
30
2,16
2,09
2,01
1,93
1,89
1,84
1,79
1,74
1,68
1,62

40
2,08
2,00
1,92
1,84
1,79
1,74
1,69
1,64
1,58
1,51

60
1,99
1,92
1,84
1,75
1,70
1,65
1,59
1,53
1,47
1,39

120
1,91
1,83
1,75
1,66
1,61
1,55
1,50
1,43
1,35
1,25

∞
1,83
1,75
1,67
1,57
1,52
1,46
1,39
1,32
1,22
1,00

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=204 | PAGE_RAW=204 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI F, \alpha = 0, 01

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
PPPPP
ν2

ν1
1
2
3
4
5
6
7
8
9

1
4052.18
4999.50
5403.35
5624.58
5763.65
5858.99
5928.36
5981.07
6022.47
2
98.50
99.00
99.17
99.25
99.30
99.33
99.36
99.37
99.39
3
34.12
30.82
29.46
28.71
28.24
27.91
27.67
27.49
27.35
4
21.20
18.00
16.69
15.98
15.52
15.21
14.98
14.80
14.66
5
16.26
13.27
12.06
11.39
10.97
10.67
10.46
10.29
10.16
6
13.75
10.92
9.78
9.15
8.75
8.47
8.26
8.10
7.98
7
12.25
9.55
8.45
7.85
7.46
7.19
6.99
6.84
6.72
8
11.26
8.65
7.59
7.01
6.63
6.37
6.18
6.03
5.91
9
10.56
8.02
6.99
6.42
6.06
5.80
5.61
5.47
5.35
10
10.04
7.56
6.55
5.99
5.64
5.39
5.20
5.06
4.94

11
9.65
7.21
6.22
5.67
5.32
5.07
4.89
4.74
4.63
12
9.33
6.93
5.95
5.41
5.06
4.82
4.64
4.50
4.39
13
9.07
6.70
5.74
5.21
4.86
4.62
4.44
4.30
4.19
14
8.86
6.51
5.56
5.04
4.69
4.46
4.28
4.14
4.03
15
8.68
6.36
5.42
4.89
4.56
4.32
4.1
4 4.00
3.89
16
8.53
6.23
5.29
4.77
4.44
4.20
4.03
3.89
3.78
17
8.40
6.11
5.18
4.67
4.34
4.10
3.93
3.79
3.68
18
8.29
6.01
5.09
4.58
4.25
4.01
3.84
3.71
3.60
19
8.18
5.93
5.01
4.50
4.17
3.94
3.77
3.63
3.52
20
8.10
5.85
4.94
4.43
4.10
3.87
3.70
3.56
3.46

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=205 | PAGE_RAW=205 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI F, \alpha = 0, 01

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
PPPPP
ν2

ν1
1
2
3
4
5
6
7
8
9

21
8.02
5.78
4.87
4.37
4.04
3.81
3.64
3.51
3.40
22
7.95
5.72
4.82
4.31
3.99
3.76
3.59
3.45
3.35
23
7.88
5.66
4.76
4.26
3.94
3.71
3.54
3.41
3.30
24
7.82
5.61
4.72
4.22
3.90
3.67
3.50
3.36
3.26
25
7.77
5.57
4.68
4.18
3.85
3.63
3.46
3.32
3.22
26
7.72
5.53
4.64
4.14
3.82
3.59
3.42
3.29
3.18
27
7.68
5.49
4.60
4.11
3.78
3.56
3.39
3.26
3.15
28
7.64
5.45
4.57
4.07
3.75
3.53
3.36
3.23
3.12
29
7.60
5.42
4.54
4.04
3.73
3.50
3.33
3.20
3.09
30
7.56
5.39
4.51
4.02
3.70
3.47
3.30
3.17
3.07

40
7.31
5.18
4.31
3.83
3.51
3.29
3.12
2.99
2.89

60
7.08
4.98
4.13
3.65
3.34
3.12
2.95
2.82
2.72

120
6.85
4.79
3.95
3.48
3.17
2.96
2.79
2.66
2.56

∞
6.63
4.61
3.78
3.32
3.02
2.80
2.64
2.51
2.41

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=206 | PAGE_RAW=206 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI F, \alpha = 0, 01

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
PPPPP
ν2

ν1
10
12
15
20
24
30
40
60
120
∞

1
6055.85
6106.32
6157.28
6208.73
6234.63
6260.65
6286.78
6313.03
6339.39
6365.86
2
99.40
99.42
99.43
99.45
99.46
99.47
99.47
99.48
99.49
99.50
3
27.23
27.05
26.87
26.69
26.60
26.50
26.41
26.32
26.22
26.13
4
14.55
14.37
14.20
14.02
13.93
13.84
13.75
13.65
13.56
13.46
5
10.05
9.89
9.72
9.55
9.47
9.38
9.29
9.20
9.11
9.02
6
7.87
7.72
7.56
7.40
7.31
7.23
7.14
7.06
6.97
6.88
7
6.62
6.47
6.31
6.16
6.07
5.99
5.91
5.82
5.74
5.65
8
5.81
5.67
5.52
5.36
5.28
5.20
5.12
5.03
4.95
4.86
9
5.26
5.11
4.96
4.81
4.73
4.65
4.57
4.48
4.40
4.31
10
4.85
4.71
4.56
4.41
4.33
4.25
4.17
4.08
4.00
3.91

11
4.54
4.40
4.25
4.10
4.02
3.94
3.86
3.78
3.69
3.60
12
4.30
4.16
4.01
3.86
3.78
3.70
3.62
3.54
3.45
3.36
13
4.10
3.96
3.82
3.66
3.59
3.51
3.43
3.34
3.25
3.17
14
3.94
3.80
3.66
3.51
3.43
3.35
3.27
3.18
3.09
3.00
15
3.80
3.67
3.52
3.37
3.29
3.21
3.13
3.05
2.96
2.87
16
3.69
3.55
3.41
3.26
3.18
3.10
3.02
2.93
2.84
2.75
17
3.59
3.46
3.31
3.16
3.08
3.00
2.92
2.83
2.75
2.65
18
3.51
3.37
3.23
3.08
3.00
2.92
2.84
2.75
2.66
2.57
19
3.43
3.30
3.15
3.00
2.92
2.84
2.76
2.67
2.58
2.49
20
3.37
3.23
3.09
2.94
2.86
2.78
2.69
2.61
2.52
2.42

<!-- SLIDE_END -->
---

<!-- SLIDE_START: ID=207 | PAGE_RAW=207 -->
# [TITLE] BẢNG GIÁ TRỊTỚI HẠN PHÂN PHỐI F, \alpha = 0, 01

## [METADATA]
- **Section:** Phụlục

## [CONTENT]
PPPPP
ν2

ν1
10
12
15
20
24
30
40
60
120
∞

21
3.31
3.17
3.03
2.88
2.80
2.72
2.64
2.55
2.46
2.36
22
3.26
3.12
2.98
2.83
2.75
2.67
2.58
2.50
2.40
2.31
23
3.21
3.07
2.93
2.78
2.70
2.62
2.54
2.45
2.35
2.26
24
3.17
3.03
2.89
2.74
2.66
2.58
2.49
2.40
2.31
2.21
25
3.13
2.99
2.85
2.70
2.62
2.54
2.45
2.36
2.27
2.17
26
3.09
2.96
2.81
2.66
2.58
2.50
2.42
2.33
2.23
2.13
27
3.06
2.93
2.78
2.63
2.55
2.47
2.38
2.29
2.20
2.10
28
3.03
2.90
2.75
2.60
2.52
2.44
2.35
2.26
2.17
2.06
29
3.00
2.87
2.73
2.57
2.49
2.41
2.33
2.23
2.14
2.03
30
2.98
2.84
2.70
2.55
2.47
2.39
2.30
2.21
2.11
2.01

40
2.80
2.66
2.52
2.37
2.29
2.20
2.11
2.02
1.92
1.80

60
2.63
2.50
2.35
2.20
2.12
2.03
1.94
1.84
1.73
1.60

120
2.47
2.34
2.19
2.03
1.95
1.86
1.76
1.66
1.53
1.38

∞7
2.32
2.18
2.04
1.88
1.79
1.70
1.59
1.47
1.32
1.00

<!-- SLIDE_END -->
---
