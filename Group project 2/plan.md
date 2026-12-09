# PLAN: Group Project 2 — Hồi quy tuyến tính đơn `BodyFat ~ Abdomen` (Jupyter Notebook)

> File này là hướng dẫn thực thi cho AI agent. Làm **đúng thứ tự cell**, đúng phong cách, không thêm phần ngoài plan.

---

## 0. Thông tin chung

- **Output:** `Group project 2/Group_Project_2_Suy_Luan_Thong_Ke.ipynb`
- **Dữ liệu:** `Group project 2/bodyfat.csv` (đọc bằng đường dẫn tương đối `bodyfat.csv`, notebook đặt cùng thư mục)
- **Môi trường (BẮT BUỘC):** toàn bộ tính toán, chạy notebook, kiểm tra kết quả đều dùng **Anaconda env `sltk_project`** (không dùng Python hệ thống/PATH mặc định). Ví dụ: `conda run -n sltk_project python ...` hoặc `conda activate sltk_project` rồi chạy `jupyter`. Kernel của notebook phải là `sltk_project`.
- **Thư viện:** `pandas`, `numpy`, `math`, `scipy.stats`, `matplotlib` (nếu thiếu thì cài vào đúng env `sltk_project`).
- **Lý thuyết bám sát:** `docs/mi3031-chap4-hoi_quy._tuong_quan_1.7m.md` (mục 4.1 hồi quy tuyến tính đơn, 4.1.4 kiểm định, 4.1.5 khoảng tin cậy, 4.1.6 hệ số xác định, 4.2 tương quan)
- **Mẫu cấu trúc/phong cách code:** `Group project 1/Group_Project_1_Suy_Luan_Thong_Ke.ipynb` (header markdown → code cell có comment tiếng Việt → in kết quả `print(f"-> ...")`)
- **Ngôn ngữ notebook:** tiếng Việt, ký hiệu toán dùng LaTeX (`$...$`).

### Quy tắc trình bày (BẮT BUỘC)
- **Ngắn gọn, súc tích, đi thẳng vào công thức.** Mỗi markdown cell chỉ gồm bullet ngắn (mỗi bullet ≤ 1–2 dòng). **Cấm** đoạn văn dài, cấm giải thích lan man.
- Mỗi bước: **markdown (công thức) → code (tính tay) → in kết quả → 1–2 bullet nhận xét**.
- Không icon/emoji. Không phần "giới thiệu lý thuyết" ngoài công thức cần dùng.

### Quy tắc tính toán (BẮT BUỘC)
- **Không** dùng hàm có sẵn để tính hồi quy/thống kê: cấm `np.polyfit`, `np.corrcoef`, `scipy.stats.linregress`, `statsmodels`, `sklearn`, `df.corr()`, `np.mean/np.var/np.std`, `df.describe()` cho phần tính toán chính.
- Chỉ dùng: vòng lặp / `sum()` / phép toán số học / `math.sqrt`.
- `pandas` chỉ để đọc CSV và lấy cột ra list. `matplotlib` chỉ để vẽ.
- `scipy.stats` **chỉ để tra bảng phân vị**: `t.ppf`, `f.ppf` (giống Project 1 chỉ dùng `ppf`).
- Kết quả in ra làm tròn 4–6 chữ số thập phân.

### Tên biến thống nhất trong code
`x` (Abdomen), `y` (BodyFat), `n`, `sum_x`, `sum_y`, `sum_x2`, `sum_y2`, `sum_xy`, `x_bar`, `y_bar`, `Sxx`, `Sxy`, `SST`, `beta1`, `beta0`, `SSR`, `SSE`, `MSE`, `s`, `se_beta1`, `t0`, `t_crit`, `F0`, `F_crit`, `ci_low`, `ci_high`, `R2`, `r`, `alpha = 0.05`.

---

## 1. Cấu trúc notebook (thứ tự cell)

### Cell 1 — Markdown: Tiêu đề
- `# BÀI TẬP NHÓM SUY LUẬN THỐNG KÊ (MI3031)`
- `## ĐỀ TÀI: HỒI QUY TUYẾN TÍNH ĐƠN GIỮA TỶ LỆ MỠ CƠ THỂ (BodyFat) VÀ VÒNG BỤNG (Abdomen)`
- Bullet: môi trường Python `sltk_project`; dữ liệu `bodyfat.csv`.

---

### PHẦN 1. MÔ TẢ BỘ DỮ LIỆU

**Cell 2 — Markdown: Giới thiệu dữ liệu** (chỉ bullet, nêu, không phân tích)
- **Nguồn:** Kaggle — *Body Fat Prediction Dataset* (https://www.kaggle.com/datasets/fedesoriano/body-fat-prediction-dataset).
- **Nội dung:** số đo cơ thể của **252 nam giới**, gồm tỷ lệ mỡ cơ thể và các chu vi/kích thước cơ thể.
- **Ý nghĩa:** dự đoán tỷ lệ mỡ cơ thể (đo chính xác bằng cân dưới nước, tốn kém) từ các số đo đơn giản (thước dây, cân).
- **Biến phụ thuộc $Y$:** `BodyFat` — tỷ lệ mỡ cơ thể (%).
- **Biến độc lập (13 biến):** bảng ngắn (cột: Biến | Ý nghĩa | Đơn vị):

| Biến | Ý nghĩa | Đơn vị |
|---|---|---|
| `Density` | Tỷ trọng cơ thể (cân dưới nước) | g/cm³ |
| `Age` | Tuổi | năm |
| `Weight` | Cân nặng | lbs |
| `Height` | Chiều cao | inch |
| `Neck`, `Chest`, `Abdomen`, `Hip`, `Thigh`, `Knee`, `Ankle`, `Biceps`, `Forearm`, `Wrist` | Chu vi cổ, ngực, bụng, hông, đùi, đầu gối, cổ chân, bắp tay, cẳng tay, cổ tay | cm |

- Lưu ý ngắn: `Density` không dùng làm biến độc lập vì `BodyFat` được tính trực tiếp từ nó (công thức Siri: $\text{BodyFat} = 495/\text{Density} - 450$).

**Cell 3 — Code: Khởi tạo & nạp dữ liệu**
- Import: `pandas as pd`, `math`, `matplotlib.pyplot as plt`, `from scipy import stats`.
- `df_raw = pd.read_csv('bodyfat.csv')`; in `shape`, `display(df_raw.head())`.

**Cell 4 — Markdown: Lý do chọn cặp biến**
- Chọn `BodyFat ~ Abdomen`: vòng bụng có tương quan tuyến tính mạnh nhất với `BodyFat` (trong các biến đo cơ thể), dễ đo, ý nghĩa thực tế rõ.
- $X$ = `Abdomen` (cm) — biến độc lập; $Y$ = `BodyFat` (%) — biến phụ thuộc.

**Cell 4b — Markdown: Vì sao phát hiện được sai lệch & cần làm sạch (đặt ngay trước Cell 5; 4–5 bullet ngắn)**
- `BodyFat` được tính từ `Density` bằng công thức Siri: $\text{BodyFat}_{Siri} = \dfrac{495}{\text{Density}} - 450$ → hai cột cùng đo trên **một người** nên phải khớp nhau.
- Sai số hợp lệ chỉ do làm tròn (`Density` 4 chữ số, `BodyFat` 1 chữ số) → độ lệch cỡ vài phần trăm của 1% (thực tế 247/252 dòng lệch ≤ 0.5%).
- Dòng lệch $> 3\%$ là mâu thuẫn nội tại của dữ liệu (không thể do làm tròn) → nhiều khả năng lỗi đo/nhập liệu. Ví dụ: Density = 1.0991 ứng với ≈ 0.4% nhưng ghi 17.4%; `BodyFat = 0` (vô lý với cơ thể người).
- Ngưỡng 3% chọn thận trọng: chỉ loại các điểm sai lệch rõ rệt (4 dòng: 3.61%, 4.41%, 8.54%, 17.03%), giữ lại dòng lệch nhẹ (vd. 1.95%).
- Cần loại vì `BodyFat` là biến phụ thuộc $Y$: giá trị sai sẽ làm lệch $\hat\beta_0, \hat\beta_1$, $SSE$ và các kiểm định (ảnh hưởng nhỏ, nhưng nên xử lý để mô hình chặt chẽ).

**Cell 5 — Code: Làm sạch dữ liệu tối thiểu + lấy mẫu $(x_i, y_i)$**
- Kiểm tra kỹ thuật trước: `df_raw.isna().sum()` và `df_raw.duplicated().sum()` (kỳ vọng đều = 0).
- Phát hiện dòng sai lệch: `bf_siri = 495/Density - 450`; dòng có `|BodyFat - bf_siri| > 3` là lỗi nhập liệu (kỳ vọng **4 dòng**: chỉ số hàng pandas 47, 75, 95, 181 — tức dòng 49, 77, 97, 183 trong file CSV).
- Loại 4 dòng đó → `df` còn **n = 248**.
- `x = df['Abdomen'].tolist()`, `y = df['BodyFat'].tolist()`, `n = len(x)`.
- In: số dòng bị loại, n còn lại.

**Cell 6 — Markdown: Lý giải làm sạch (3 bullet)**
- Cùng 1 người đo, `BodyFat` phải khớp `Density` theo công thức Siri; 4 dòng lệch > 3% là lỗi nhập liệu (vd. dòng 97: Density = 1.0991 ứng với ~0.4% nhưng ghi 17.4%).
- Giữ nguyên các điểm cực trị hợp lệ (vd. `Abdomen = 148.1`) — là dữ liệu thật, không phải lỗi.
- Không xử lý thêm (các biến khác không dùng trong phân tích này).

---

### PHẦN 2. HỒI QUY TUYẾN TÍNH ĐƠN

**Cell 7 — Markdown: Mô hình**
- $Y_i = \beta_0 + \beta_1 x_i + \varepsilon_i$, $\varepsilon_i \sim N(0,\sigma^2)$ độc lập (Giả thiết 1, chương 4).
- Đường hồi quy thực nghiệm: $\hat{y} = \hat{\beta}_0 + \hat{\beta}_1 x$.

#### 2.1. Biểu đồ phân tán

**Cell 8 — Markdown**
- Mục đích: quan sát các điểm $(x_i, y_i)$ có rải quanh một đường thẳng không → nếu có, mô hình tuyến tính phù hợp.

**Cell 9 — Code**
- `plt.scatter(x, y, alpha=0.6)`; nhãn trục `Abdomen (cm)`, `BodyFat (%)`; tiêu đề; lưới.
- (Chưa vẽ đường hồi quy ở bước này.)

**Cell 10 — Markdown: Nhận xét (2 bullet)**
- Điểm rải quanh một đường thẳng dốc lên → xu hướng tuyến tính dương, phù hợp thiết lập mô hình hồi quy tuyến tính.

#### 2.2. Các đại lượng mẫu & ước lượng điểm

**Cell 11 — Markdown: Công thức**
- Tổng: $\sum x_i,\ \sum y_i,\ \sum x_i^2,\ \sum y_i^2,\ \sum x_i y_i$
- Trung bình: $\bar{x} = \frac{1}{n}\sum x_i,\quad \bar{y} = \frac{1}{n}\sum y_i$
- $S_{xx} = \sum x_i^2 - \frac{(\sum x_i)^2}{n} = \sum (x_i-\bar{x})^2$
- $S_{xy} = \sum x_i y_i - \frac{(\sum x_i)(\sum y_i)}{n} = \sum (x_i-\bar{x})(y_i-\bar{y})$
- $SST = \sum y_i^2 - \frac{(\sum y_i)^2}{n} = \sum (y_i-\bar{y})^2$
- Bình phương cực tiểu (LSE): $\hat{\beta}_1 = \dfrac{S_{xy}}{S_{xx}},\quad \hat{\beta}_0 = \bar{y} - \hat{\beta}_1\bar{x}$
- $SSR = \hat{\beta}_1 S_{xy},\quad SSE = SST - SSR$ (kiểm tra thêm $SSE = \sum (y_i-\hat{y}_i)^2$)
- $\hat{\sigma}^2 = MSE = s^2 = \dfrac{SSE}{n-2}$

**Cell 12 — Code**
- Tính **bằng vòng lặp/`sum()`** theo đúng thứ tự công thức ở trên.
- Tính $S_{xx}, S_{xy}, SST$ **theo cả hai dạng** (dạng rút gọn và dạng $\sum(x_i-\bar{x})^2$) → in cả hai, `assert`/in chênh lệch ≈ 0.
- Tính `SSE_direct = sum((yi - (beta0 + beta1*xi))**2)` và so với `SST - beta1*Sxy`.
- In bảng/dòng kết quả: `n, sum_x, sum_y, sum_x2, sum_y2, sum_xy, x_bar, y_bar, Sxx, Sxy, SST, beta1, beta0, SSR, SSE, MSE, s`.
- In đường hồi quy: `ŷ = beta0 + beta1·x`.

**Cell 13 — Code: Vẽ lại scatter + đường hồi quy**
- Scatter + đường thẳng $\hat{y}$ (hai đầu mút tại `min(x)`, `max(x)`), chú thích phương trình trong legend.

**Cell 14 — Markdown: Diễn giải hệ số (2 bullet)**
- $\hat{\beta}_1$: vòng bụng tăng 1 cm → tỷ lệ mỡ cơ thể tăng trung bình $\approx \hat{\beta}_1$ (%).
- $\hat{\beta}_0$: xem mục 2.4.

**Giá trị tham chiếu để đối chiếu (n = 248, sau làm sạch):**

| Đại lượng | Giá trị |
|---|---|
| $\sum x$ / $\sum y$ | 22994.20 / 4784.50 |
| $\sum x^2$ / $\sum y^2$ / $\sum xy$ | 2160300.76 / 109324.35 / 461415.04 |
| $S_{xx}$ | 28311.9147 |
| $S_{xy}$ | 17803.1452 |
| $SST$ | 17020.1554 |
| $\hat{\beta}_1$ | 0.628822 |
| $\hat{\beta}_0$ | −39.011093 |
| $SSR$ / $SSE$ | 11195.0034 / 5825.1521 |
| $MSE$ / $s$ | 23.679480 / 4.866157 |
| $se(\hat\beta_1)$ | 0.028920 |
| $t_0$ | 21.7433 |
| $F_0$ | 472.7724 ($= t_0^2$) |
| $R^2$ / $r$ | 0.657750 / 0.811018 |

> Nếu kết quả lệch đáng kể so với bảng trên → kiểm tra lại bước làm sạch (n phải = 248).

---

#### 2.3. Kiểm định ý nghĩa hồi quy: $H_0: \beta_1 = 0$ vs $H_1: \beta_1 \ne 0$ ($\alpha = 0.05$)

**Cell 15 — Markdown: Giả thuyết & ý nghĩa**
- $H_0: \beta_1 = 0$ (x không giải thích Y); $H_1: \beta_1 \neq 0$.
- Làm 3 cách; cả 3 phải cho cùng kết luận.

**Cell 16 — Markdown: Cách 1 — Kiểm định $t$**
- $se(\hat\beta_1) = \dfrac{s}{\sqrt{S_{xx}}}$
- $T_0 = \dfrac{\hat\beta_1 - 0}{s/\sqrt{S_{xx}}} \sim t(n-2)$ nếu $H_0$ đúng.
- Miền bác bỏ: $W_\alpha = \{t_0 : |t_0| > t_{\alpha/2,\,n-2}\}$.

**Cell 17 — Code**
- Tính `se_beta1`, `t0`, `t_crit = stats.t.ppf(1 - alpha/2, df=n-2)`.
- In: `t0`, `t_crit`, miền bác bỏ, kết luận (`|t0| > t_crit` → bác bỏ $H_0$).

**Cell 18 — Markdown: Cách 2 — Kiểm định $F$ (ANOVA)**
- $SST = SSR + SSE$; $SSR = \hat\beta_1 S_{xy}$; $F_0 = \dfrac{SSR/1}{SSE/(n-2)} = \dfrac{MSR}{MSE} \sim F(1, n-2)$ nếu $H_0$ đúng.
- Miền bác bỏ: $W_\alpha = \{f_0 : f_0 > f_{\alpha,1,n-2}\}$.
- Bảng ANOVA: Nguồn | SS | df | MS | $f_0$ (Hồi quy: $SSR$, 1, $MSR$; Sai số: $SSE$, $n-2$, $MSE$; Tổng: $SST$, $n-1$).

**Cell 19 — Code**
- Tính `MSR = SSR/1`, `MSE`, `F0 = MSR/MSE`, `F_crit = stats.f.ppf(1 - alpha, 1, n-2)`.
- In **bảng ANOVA** (dùng `pd.DataFrame` chỉ để hiển thị) + `F0`, `F_crit`, kết luận.
- In kiểm tra: `F0` vs `t0**2` (phải bằng nhau).

**Cell 20 — Markdown: Cách 3 — Khoảng tin cậy cho $\beta_1$**
- KTC $100(1-\alpha)\%$: $\hat\beta_1 \pm t_{\alpha/2,\,n-2}\sqrt{\dfrac{s^2}{S_{xx}}}$
- Quy tắc: $0 \notin$ KTC → bác bỏ $H_0$.

**Cell 21 — Code**
- `margin = t_crit * se_beta1`; `ci_low`, `ci_high`.
- In KTC 95%, kiểm tra `0` có thuộc KTC không, kết luận.

**Cell 22 — Markdown: Kết luận kiểm định (2–3 bullet)**
- Cả 3 cách đều bác bỏ $H_0$ ở mức ý nghĩa 5% → $\beta_1 \neq 0$: vòng bụng có ảnh hưởng tuyến tính có ý nghĩa thống kê tới tỷ lệ mỡ cơ thể.
- KTC 95% của $\beta_1$ nằm hoàn toàn bên phải 0 (tham chiếu ≈ $[0.5719;\ 0.6858]$) → quan hệ **thuận**.

---

#### 2.4. Hệ số chặn $\beta_0$

**Cell 23 — Markdown (chỉ bullet, **không** có code kiểm định)**
- $\hat\beta_0 \approx -39.01$: là giá trị $\hat{y}$ khi $x = 0$.
- Vòng bụng người **không thể bằng 0** (dữ liệu chỉ từ ~69 đến ~148 cm) → $x=0$ nằm ngoài miền quan sát, $\hat\beta_0$ chỉ là tham số hiệu chỉnh vị trí đường thẳng, **không có ý nghĩa thực tế** ( BodyFat âm là vô lý).
- Vì vậy **không kiểm định** $H_0: \beta_0 = 0$ (kết quả không có ý nghĩa diễn giải).

---

### PHẦN 3. ĐÁNH GIÁ MỨC ĐỘ PHÙ HỢP & TƯƠNG QUAN

**Cell 24 — Markdown: Công thức**
- Hệ số xác định: $R^2 = \dfrac{SSR}{SST} = 1 - \dfrac{SSE}{SST}$ — tỷ lệ biến thiên của $Y$ được giải thích bởi $x$.
- Hệ số tương quan mẫu: $r = \dfrac{S_{xy}}{\sqrt{S_{xx}\,SST}}$ (dấu của $r$ trùng dấu $\hat\beta_1$).
- Quan hệ: $R^2 = r^2$.

**Cell 25 — Code**
- Tính `R2 = SSR/SST`, `r = Sxy / math.sqrt(Sxx*SST)`.
- In `R2`, `r`, và kiểm tra `r**2 ≈ R2`.

**Cell 26 — Markdown: Diễn giải (2–3 bullet)**
- $R^2 \approx 0.658$: vòng bụng giải thích khoảng 65.8% biến thiên của `BodyFat`; ~34.2% do yếu tố khác.
- $r \approx 0.811 > 0$: tương quan tuyến tính **thuận, mạnh**.

---

### PHẦN 4. KẾT LUẬN CHUNG

**Cell 27 — Markdown: Bảng tổng hợp + kết luận**
- Bảng: Nội dung | Kết quả (đường hồi quy; $\hat\beta_1$ và KTC 95%; $t_0$ vs $t_{crit}$; $F_0$ vs $F_{crit}$; $R^2$; $r$). Điền số **thực tế từ code** (4–6 chữ số).
- Kết luận (3 bullet):
  - Đường hồi quy: $\widehat{\text{BodyFat}} = \hat\beta_0 + \hat\beta_1 \cdot \text{Abdomen}$.
  - Vòng bụng ảnh hưởng thuận, có ý nghĩa thống kê (mức 5%) tới tỷ lệ mỡ cơ thể; mô hình giải thích ≈ 65.8% biến thiên.
  - Hạn chế (1 bullet): mô hình đơn biến, $R^2$ chưa cao; chỉ áp dụng trong miền $x \in [\min, \max]$; chưa kiểm tra đầy đủ giả thiết phần dư.

---

## 2. Quy trình thực thi cho agent

1. Tạo notebook bằng script (`nbformat`) theo đúng thứ tự cell ở trên; markdown ngắn, code có comment tiếng Việt ngắn.
2. Chạy toàn bộ trong env `sltk_project`, thư mục `Group project 2`: `conda run -n sltk_project jupyter nbconvert --to notebook --execute --inplace Group_Project_2_Suy_Luan_Thong_Ke.ipynb --ExecutePreprocessor.kernel_name=python3` (đảm bảo kernel chạy là của `sltk_project`; nếu cần, đăng ký bằng `python -m ipykernel install --user --name sltk_project`).
3. Đối chiếu kết quả với **bảng giá trị tham chiếu** (sai khác < 1e-4). Kiểm tra: $F_0 = t_0^2$, $R^2 = r^2$, `SSE` hai cách bằng nhau.
4. Soát lại: không còn hàm thống kê dựng sẵn ngoài `stats.t.ppf` / `stats.f.ppf`; markdown không có đoạn văn dài; tất cả cell chạy không lỗi; notebook lưu kèm output.

## 3. Checklist hoàn thành
- [ ] Mọi tính toán/chạy notebook dùng env `sltk_project`.
- [ ] Phần 1: nguồn Kaggle, nội dung, ý nghĩa, biến phụ thuộc & toàn bộ biến độc lập (nêu, không phân tích).
- [ ] Giải thích chọn cặp `BodyFat ~ Abdomen`; làm sạch 4 dòng, n = 248.
- [ ] Scatter plot trước, kèm nhận xét tuyến tính.
- [ ] Các tổng, trung bình, $S_{xx}, S_{xy}, SST$, $\hat\beta_1, \hat\beta_0$, đường hồi quy, $MSE$ — tính tay.
- [ ] Kiểm định $\beta_1 = 0$ bằng 3 cách (t, F/ANOVA, KTC) — cùng kết luận.
- [ ] Giải thích $\beta_0$ không có ý nghĩa (Abdomen ≠ 0), không kiểm định.
- [ ] $R^2$, $r$ + kết luận cuối cùng (có bảng tổng hợp).
- [ ] Toàn bộ markdown ngắn gọn, dạng bullet.
