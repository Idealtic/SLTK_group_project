# -*- coding: utf-8 -*-
"""
ĐỒ ÁN CUỐI KỲ MÔN SUY LUẬN THỐNG KÊ (MI3031) - NHÓM 5
Đề tài: Phân tích mối quan hệ giữa tỷ lệ mỡ cơ thể và các chỉ số nhân trắc học
Phương pháp: Hồi quy tuyến tính bội (tự cài đặt thủ công theo lý thuyết Chương 4)

Cấu trúc file:
  - Section 1: Nạp dữ liệu, kiểm tra lỗi, làm sạch, thống kê mô tả & ma trận tương quan
  - Section 2: Đại số tuyến tính cơ bản & Hàm hồi quy tuyến tính bội (LSE, ANOVA, t-test)
  - Section 3: Phần mở rộng M1 (VIF, Nested F-test) & M2 (KTC beta_j, KTC trung bình, Khoảng dự báo)
  - Section 4: Thực thi các mô hình (Đơn, Đầy đủ k=13, Backward Elimination, Rút gọn & Dự báo)
  - Section 5: Kiểm chứng chéo với NumPy & Xuất results.json, summary_tables.txt
  - Section 6: Xuất 6 biểu đồ độ phân giải cao (dpi=300) dùng chung cho Báo cáo và Slide
"""

from pathlib import Path
import json
import math
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

ALPHA = 0.05
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "bodyfat.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
FIGURES_DIR = OUTPUT_DIR / "figures"

TARGET_COL = "BodyFat"
FEATURES_13 = [
    "Age", "Weight", "Height", "Neck", "Chest", "Abdomen", "Hip",
    "Thigh", "Knee", "Ankle", "Biceps", "Forearm", "Wrist",
]


# ==============================================================================
# SECTION 1: DATA LOADER, CLEANING, DESCRIPTIVE STATS & CORRELATION
# ==============================================================================
def load_and_clean_data(csv_path: Path):
    """Đọc dữ liệu, kiểm tra thiếu/trùng, phát hiện và loại bỏ 5 quan sát lỗi."""
    df_raw = pd.read_csv(csv_path)
    n_raw = len(df_raw)
    missing_count = int(df_raw.isna().sum().sum())
    duplicate_count = int(df_raw.duplicated().sum())

    records_raw = df_raw.to_dict(orient="records")
    removed_rows = []
    clean_rows = []

    for idx, row in enumerate(records_raw):
        density = float(row["Density"])
        bodyfat = float(row["BodyFat"])
        height = float(row["Height"])
        bf_siri = 495.0 / density - 450.0
        siri_diff = abs(bodyfat - bf_siri)

        reasons = []
        if siri_diff > 3.0:
            reasons.append(f"|BodyFat - Siri| = {siri_diff:.2f}% > 3%")
        if height < 50.0:
            reasons.append(f"Height = {height:.2f} inch (< 50 inch, lỗi nhập liệu)")

        if reasons:
            removed_rows.append({
                "index": idx,
                "csv_line": idx + 2,
                "Density": density,
                "BodyFat": bodyfat,
                "BodyFat_Siri": round(bf_siri, 4),
                "siri_diff": round(siri_diff, 4),
                "Age": int(row["Age"]),
                "Weight": float(row["Weight"]),
                "Height": height,
                "Abdomen": float(row["Abdomen"]),
                "reason": "; ".join(reasons),
            })
        else:
            clean_row = {k: float(v) for k, v in row.items()}
            clean_row["_orig_index"] = idx
            clean_row["_siri_diff"] = siri_diff
            clean_rows.append(clean_row)

    summary = {
        "n_raw": n_raw,
        "n_cols": int(df_raw.shape[1]),
        "missing_count": missing_count,
        "duplicate_count": duplicate_count,
        "n_removed": len(removed_rows),
        "n_clean": len(clean_rows),
        "removed_rows": removed_rows,
    }
    return records_raw, clean_rows, summary


def manual_mean(vals):
    return sum(vals) / len(vals)


def manual_std(vals):
    m = manual_mean(vals)
    return math.sqrt(sum((v - m) ** 2 for v in vals) / (len(vals) - 1))


def manual_quantile(sorted_vals, q):
    n = len(sorted_vals)
    pos = q * (n - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return sorted_vals[lo]
    return sorted_vals[lo] + (pos - lo) * (sorted_vals[hi] - sorted_vals[lo])


def compute_descriptive_stats(rows, cols):
    """Tính thống kê mô tả thủ công cho danh sách biến."""
    stats_list = []
    for col in cols:
        vals = [r[col] for r in rows]
        s_vals = sorted(vals)
        stats_list.append({
            "variable": col,
            "n": len(vals),
            "mean": manual_mean(vals),
            "std": manual_std(vals),
            "min": s_vals[0],
            "q1": manual_quantile(s_vals, 0.25),
            "median": manual_quantile(s_vals, 0.50),
            "q3": manual_quantile(s_vals, 0.75),
            "max": s_vals[-1],
        })
    return stats_list


def compute_correlation_matrix(rows, cols):
    """Tính ma trận hệ số tương quan mẫu r thủ công theo công thức S_xy / sqrt(S_xx * S_yy)."""
    n = len(rows)
    means = {c: manual_mean([r[c] for r in rows]) for c in cols}
    s_diag = {}
    for c in cols:
        mc = means[c]
        s_diag[c] = sum((r[c] - mc) ** 2 for r in rows)

    matrix = []
    for c1 in cols:
        row_corr = []
        m1 = means[c1]
        for c2 in cols:
            if c1 == c2:
                row_corr.append(1.0)
            else:
                m2 = means[c2]
                s12 = sum((r[c1] - m1) * (r[c2] - m2) for r in rows)
                row_corr.append(s12 / math.sqrt(s_diag[c1] * s_diag[c2]))
        matrix.append(row_corr)
    return matrix


# ==============================================================================
# SECTION 2: MANUAL LINEAR ALGEBRA & MULTIPLE OLS ENGINE
# ==============================================================================
def transpose(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def matmul(A, B):
    m = len(A)
    inner = len(A[0])
    cols = len(B[0])
    out = [[0.0] * cols for _ in range(m)]
    for i in range(m):
        Ai = A[i]
        for t in range(inner):
            a_it = Ai[t]
            Bt = B[t]
            for j in range(cols):
                out[i][j] += a_it * Bt[j]
    return out


def matvec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def dot(u, v):
    return sum(ui * vi for ui, vi in zip(u, v))


def invert_matrix_gauss_jordan(A):
    """Nghịch đảo ma trận vuông bằng khử Gauss-Jordan có chọn phần tử trụ."""
    size = len(A)
    aug = [
        [float(A[i][j]) for j in range(size)] + [1.0 if i == j else 0.0 for j in range(size)]
        for i in range(size)
    ]
    for col in range(size):
        pivot_row = max(range(col, size), key=lambda r: abs(aug[r][col]))
        if abs(aug[pivot_row][col]) < 1e-14:
            raise ValueError("Ma trận (X^T X) suy biến, không tồn tại nghịch đảo.")
        if pivot_row != col:
            aug[col], aug[pivot_row] = aug[pivot_row], aug[col]

        pivot_val = aug[col][col]
        aug[col] = [val / pivot_val for val in aug[col]]

        for r in range(size):
            if r != col and aug[r][col] != 0.0:
                factor = aug[r][col]
                aug[r] = [aug[r][c] - factor * aug[col][c] for c in range(2 * size)]

    return [row[size:] for row in aug]


def fit_ols(rows, feature_names, target_col=TARGET_COL, alpha=ALPHA):
    """Ước lượng LSE, ANOVA, R^2, R^2_adj, kiểm định t từng phần và KTC beta_j."""
    n = len(rows)
    k = len(feature_names)
    p = k + 1

    X = [[1.0] + [r[f] for f in feature_names] for r in rows]
    y = [r[target_col] for r in rows]

    Xt = transpose(X)
    XtX = matmul(Xt, X)
    C = invert_matrix_gauss_jordan(XtX)
    Xty = matvec(Xt, y)
    beta = matvec(C, Xty)

    y_hat = matvec(X, beta)
    residuals = [yi - yhi for yi, yhi in zip(y, y_hat)]

    y_bar = manual_mean(y)
    SST = sum((yi - y_bar) ** 2 for yi in y)
    SSE = sum(ei ** 2 for ei in residuals)
    SSR = SST - SSE

    # Kiểm tra đồng nhất thức ma trận: SSE = y^T y - beta^T X^T y (theo sai số tương đối IEEE 754)
    y_norm2 = dot(y, y)
    SSE_matrix = y_norm2 - dot(beta, Xty)
    assert abs(SSE - SSE_matrix) <= 1e-9 * max(1.0, y_norm2), (
        f"Chênh lệch SSE: {abs(SSE - SSE_matrix)}"
    )

    df_reg = k
    df_err = n - p
    df_tot = n - 1

    MSR = SSR / df_reg
    MSE = SSE / df_err
    s = math.sqrt(MSE)

    F0 = MSR / MSE
    F_crit = float(stats.f.ppf(1.0 - alpha, df_reg, df_err))
    p_value_F = float(stats.f.sf(F0, df_reg, df_err))

    R2 = SSR / SST
    R_mult = math.sqrt(R2)
    R2_adj = 1.0 - (SSE / df_err) / (SST / df_tot)

    t_crit = float(stats.t.ppf(1.0 - alpha / 2.0, df_err))
    param_names = ["Intercept"] + list(feature_names)
    coef_table = []
    for j, name in enumerate(param_names):
        c_jj = C[j][j]
        se_j = math.sqrt(MSE * c_jj)
        t0_j = beta[j] / se_j
        p_t_j = float(2.0 * stats.t.sf(abs(t0_j), df_err))
        ci_low = beta[j] - t_crit * se_j
        ci_high = beta[j] + t_crit * se_j
        coef_table.append({
            "name": name,
            "beta_hat": beta[j],
            "C_jj": c_jj,
            "se": se_j,
            "t0": t0_j,
            "p_value": p_t_j,
            "significant": abs(t0_j) > t_crit,
            "ci_95_low": ci_low,
            "ci_95_high": ci_high,
        })

    std_residuals = [ei / s for ei in residuals]
    outliers_2s = []
    for idx_clean, r in enumerate(rows):
        if abs(std_residuals[idx_clean]) > 2.0:
            outliers_2s.append({
                "clean_pos": idx_clean,
                "orig_index": r.get("_orig_index", idx_clean),
                "y_actual": y[idx_clean],
                "y_hat": y_hat[idx_clean],
                "residual": residuals[idx_clean],
                "std_residual": std_residuals[idx_clean],
                "Abdomen": r.get("Abdomen"),
                "Weight": r.get("Weight"),
            })

    within_2s = sum(1 for d in std_residuals if abs(d) <= 2.0)

    return {
        "n": n,
        "k": k,
        "p": p,
        "alpha": alpha,
        "features": list(feature_names),
        "X": X,
        "y": y,
        "C": C,
        "beta": beta,
        "y_hat": y_hat,
        "residuals": residuals,
        "std_residuals": std_residuals,
        "within_2s_count": within_2s,
        "within_2s_pct": 100.0 * within_2s / n,
        "outliers_2s": outliers_2s,
        "SST": SST,
        "SSR": SSR,
        "SSE": SSE,
        "df_reg": df_reg,
        "df_err": df_err,
        "df_tot": df_tot,
        "MSR": MSR,
        "MSE": MSE,
        "s": s,
        "F0": F0,
        "F_crit": F_crit,
        "p_value_F": p_value_F,
        "t_crit": t_crit,
        "R2": R2,
        "R_mult": R_mult,
        "R2_adj": R2_adj,
        "coef_table": coef_table,
    }


# ==============================================================================
# SECTION 3: EXTENSIONS M1 (VIF, NESTED F-TEST) & M2 (CI & PREDICTION INTERVAL)
# ==============================================================================
def compute_vif(rows, feature_names):
    """M1: Tính hệ số phóng đại phương sai VIF_j = 1 / (1 - R_j^2) bằng chính hàm fit_ols."""
    if len(feature_names) <= 1:
        return {f: 1.0 for f in feature_names}
    vifs = {}
    for target_f in feature_names:
        others = [f for f in feature_names if f != target_f]
        aux_model = fit_ols(rows, others, target_col=target_f)
        r2_j = aux_model["R2"]
        vifs[target_f] = 1.0 / (1.0 - r2_j)
    return vifs


def nested_f_test(full_model, reduced_model, alpha=ALPHA):
    """M1: Kiểm định F từng phần (Extra Sum of Squares) cho tập biến bị loại."""
    dropped = [f for f in full_model["features"] if f not in reduced_model["features"]]
    q = full_model["k"] - reduced_model["k"]
    df_full_err = full_model["df_err"]

    sse_diff = reduced_model["SSE"] - full_model["SSE"]
    f_partial = (sse_diff / q) / full_model["MSE"]
    f_crit = float(stats.f.ppf(1.0 - alpha, q, df_full_err))
    p_value = float(stats.f.sf(f_partial, q, df_full_err))

    return {
        "dropped_features": dropped,
        "q": q,
        "df_err_full": df_full_err,
        "SSE_reduced": reduced_model["SSE"],
        "SSE_full": full_model["SSE"],
        "SSE_diff": sse_diff,
        "MSE_full": full_model["MSE"],
        "F_partial": f_partial,
        "F_crit": f_crit,
        "p_value": p_value,
        "reject_H0": f_partial > f_crit,
    }


def predict_intervals(model, x_dict, alpha=ALPHA):
    """M2: Tính dự báo điểm, KTC trung bình E(Y|x_0) và Khoảng dự báo cá nhân y_0."""
    x0 = [1.0] + [float(x_dict[f]) for f in model["features"]]
    y0_hat = dot(x0, model["beta"])
    Cx0 = matvec(model["C"], x0)
    leverage_x0 = dot(x0, Cx0)

    mse = model["MSE"]
    t_crit = float(stats.t.ppf(1.0 - alpha / 2.0, model["df_err"]))

    se_mean = math.sqrt(mse * leverage_x0)
    se_pred = math.sqrt(mse * (1.0 + leverage_x0))

    return {
        "y0_hat": y0_hat,
        "leverage_x0": leverage_x0,
        "se_mean": se_mean,
        "ci_mean_low": y0_hat - t_crit * se_mean,
        "ci_mean_high": y0_hat + t_crit * se_mean,
        "se_pred": se_pred,
        "pi_obs_low": y0_hat - t_crit * se_pred,
        "pi_obs_high": y0_hat + t_crit * se_pred,
    }


# ==============================================================================
# SECTION 4: BACKWARD ELIMINATION & REPRESENTATIVE FORECAST CASES
# ==============================================================================
def backward_elimination(rows, initial_features, alpha=ALPHA):
    """Loại dần từng biến có p-value > alpha lớn nhất cho tới khi mọi biến đều có ý nghĩa."""
    current = list(initial_features)
    history = []
    step_num = 0

    while True:
        model = fit_ols(rows, current, alpha=alpha)
        var_coefs = [c for c in model["coef_table"] if c["name"] != "Intercept"]
        worst = max(var_coefs, key=lambda c: c["p_value"])

        if step_num == 0:
            history.append({
                "step": 0,
                "action": "Mô hình đầy đủ ban đầu",
                "removed_var": None,
                "t0_removed": None,
                "p_removed": None,
                "k": model["k"],
                "SSE": model["SSE"],
                "MSE": model["MSE"],
                "s": model["s"],
                "R2": model["R2"],
                "R2_adj": model["R2_adj"],
            })

        if worst["p_value"] <= alpha or len(current) <= 1:
            break

        step_num += 1
        current.remove(worst["name"])
        next_model = fit_ols(rows, current, alpha=alpha)
        history.append({
            "step": step_num,
            "action": f"Loại {worst['name']}",
            "removed_var": worst["name"],
            "t0_removed": worst["t0"],
            "p_removed": worst["p_value"],
            "k": next_model["k"],
            "SSE": next_model["SSE"],
            "MSE": next_model["MSE"],
            "s": next_model["s"],
            "R2": next_model["R2"],
            "R2_adj": next_model["R2_adj"],
        })

    return current, history


def select_representative_cases(rows, reduced_model):
    """Chọn 3 hồ sơ đại diện thực tế (phân vị 15%, 50%, 85% của BodyFat) để minh họa dự báo."""
    indexed = sorted(enumerate(rows), key=lambda item: item[1][TARGET_COL])
    n = len(indexed)
    picks = [
        ("Mức thấp (P15)", indexed[int(0.15 * n)]),
        ("Mức trung bình (P50)", indexed[int(0.50 * n)]),
        ("Mức cao (P85)", indexed[int(0.85 * n)]),
    ]
    cases = []
    for label, (_, row) in picks:
        pred = predict_intervals(reduced_model, row)
        cases.append({
            "label": label,
            "orig_index": int(row["_orig_index"]),
            "inputs": {f: row[f] for f in reduced_model["features"]},
            "y_actual": row[TARGET_COL],
            "error": row[TARGET_COL] - pred["y0_hat"],
            **pred,
        })
    return cases


# ==============================================================================
# SECTION 5: CROSS-CHECK AGAINST NUMPY & EXPORT RESULTS
# ==============================================================================
def verify_against_numpy(model, label):
    """Kiểm chứng tính chính xác của bộ giải LSE tự cài đặt so với numpy.linalg.lstsq."""
    X_np = np.array(model["X"], dtype=float)
    y_np = np.array(model["y"], dtype=float)
    beta_np, _, _, _ = np.linalg.lstsq(X_np, y_np, rcond=None)
    max_diff_beta = float(np.max(np.abs(np.array(model["beta"]) - beta_np)))
    assert max_diff_beta < 1e-8, f"[{label}] Sai lệch beta vượt ngưỡng: {max_diff_beta}"
    return max_diff_beta


def diagnose_assumptions(rows, model, feature_names, vif_dict):
    """Tổng hợp các chỉ số kiểm tra Giả thiết 1 & 2 theo đúng giáo trình MI3031."""
    n = model["n"]
    k = model["k"]
    residuals = model["residuals"]
    std_res = model["std_residuals"]

    # GT 2(4): không có biến hằng và tồn tại (X^T X)^{-1} (đã kiểm tra trong fit_ols)
    min_feature_std = min(manual_std([r[f] for r in rows]) for f in feature_names)
    max_vif = max(vif_dict.values()) if vif_dict else 1.0

    # GT 1(2) & 2(2): trung bình phần dư xấp xỉ 0
    mean_residual = manual_mean(residuals)

    # GT 1(3): tỷ lệ phần dư chuẩn hóa |d_i| <= 2 và max |d_i|
    max_abs_d = max(abs(d) for d in std_res)

    return {
        "n": n,
        "k": k,
        "min_feature_std": min_feature_std,
        "max_vif": max_vif,
        "mean_residual": mean_residual,
        "within_2s_count": model["within_2s_count"],
        "within_2s_pct": model["within_2s_pct"],
        "max_abs_std_residual": max_abs_d,
    }


def strip_heavy_arrays(model):
    return {
        "n": model["n"],
        "k": model["k"],
        "p": model["p"],
        "alpha": model["alpha"],
        "features": model["features"],
        "SST": model["SST"],
        "SSR": model["SSR"],
        "SSE": model["SSE"],
        "df_reg": model["df_reg"],
        "df_err": model["df_err"],
        "df_tot": model["df_tot"],
        "MSR": model["MSR"],
        "MSE": model["MSE"],
        "s": model["s"],
        "F0": model["F0"],
        "F_crit": model["F_crit"],
        "p_value_F": model["p_value_F"],
        "t_crit": model["t_crit"],
        "R2": model["R2"],
        "R_mult": model["R_mult"],
        "R2_adj": model["R2_adj"],
        "within_2s_count": model["within_2s_count"],
        "within_2s_pct": model["within_2s_pct"],
        "outliers_2s": model["outliers_2s"],
        "coef_table": model["coef_table"],
    }


def write_summary_text(path: Path, results: dict):
    lines = []
    cs = results["cleaning_summary"]
    lines.append(f"MẪU DỮ LIỆU: n_raw={cs['n_raw']}, thiếu={cs['missing_count']}, trùng={cs['duplicate_count']}, loại={cs['n_removed']}, n_clean={cs['n_clean']}")
    for rr in cs["removed_rows"]:
        lines.append(f"  Loại idx={rr['index']} (dòng CSV {rr['csv_line']}): BodyFat={rr['BodyFat']}, Siri={rr['BodyFat_Siri']}, Height={rr['Height']} | {rr['reason']}")

    lines.append("\nSO SÁNH CÁC MÔ HÌNH:")
    for name, m in [("Đơn (Abdomen)", results["simple_model"]), ("Đầy đủ (k=13)", results["full_model"]), ("Rút gọn tối ưu", results["reduced_model"])]:
        lines.append(f"  {name:18s} | k={m['k']:2d} | R2={m['R2']:.6f} | R2_adj={m['R2_adj']:.6f} | MSE={m['MSE']:.4f} | s={m['s']:.4f} | F0={m['F0']:.4f} (F_crit={m['F_crit']:.4f})")

    lines.append("\nMÔ HÌNH ĐẦY ĐỦ (k=13) - HỆ SỐ, T-TEST, KTC 95%, VIF:")
    vifs_full = results["vif_full"]
    for c in results["full_model"]["coef_table"]:
        vif_str = f"{vifs_full[c['name']]:.3f}" if c["name"] in vifs_full else "-"
        lines.append(f"  {c['name']:10s} | beta={c['beta_hat']:10.6f} | se={c['se']:8.4f} | t0={c['t0']:8.4f} | p={c['p_value']:.4f} | VIF={vif_str:>7s} | sig={c['significant']}")

    lines.append("\nLỘ TRÌNH BACKWARD ELIMINATION:")
    for h in results["backward_history"]:
        lines.append(f"  Bước {h['step']:2d}: {h['action']:18s} | k={h['k']:2d} | R2={h['R2']:.6f} | R2_adj={h['R2_adj']:.6f} | MSE={h['MSE']:.4f}")

    nf = results["nested_f_test"]
    lines.append(f"\nNESTED F-TEST: loại {nf['q']} biến ({', '.join(nf['dropped_features'])})")
    lines.append(f"  F_partial={nf['F_partial']:.4f}, F_crit={nf['F_crit']:.4f}, p={nf['p_value']:.4f}, reject_H0={nf['reject_H0']}")

    lines.append("\nMÔ HÌNH RÚT GỌN TỐI ƯU:")
    vifs_red = results["vif_reduced"]
    for c in results["reduced_model"]["coef_table"]:
        vif_str = f"{vifs_red[c['name']]:.3f}" if c["name"] in vifs_red else "-"
        lines.append(f"  {c['name']:10s} | beta={c['beta_hat']:10.6f} | se={c['se']:8.4f} | t0={c['t0']:8.4f} | p={c['p_value']:.6f} | KTC=[{c['ci_95_low']:.4f}; {c['ci_95_high']:.4f}] | VIF={vif_str:>6s}")

    lines.append("\nKIỂM TRA GIẢ THIẾT SAU HỒI QUY (GIẢ THIẾT 1 & 2):")
    for label, diag in [("Đầy đủ (k=13)", results["assumptions_full"]), ("Rút gọn (k=4)", results["assumptions_reduced"])]:
        lines.append(
            f"  {label:14s} | mean_e={diag['mean_residual']: .2e} | "
            f"|d_i|<=2: {diag['within_2s_count']}/{diag['n']} ({diag['within_2s_pct']:.2f}%), max|d|={diag['max_abs_std_residual']:.4f} | "
            f"min_std={diag['min_feature_std']:.4f} | VIF_max={diag['max_vif']:.3f}"
        )

    lines.append("\nDỰ BÁO MINH HỌA (3 HỒ SƠ):")
    for p in results["forecast_cases"]:
        lines.append(f"  {p['label']} (idx={p['orig_index']}): y_thực={p['y_actual']:.2f}%, y_hat={p['y0_hat']:.2f}%, CI_mean=[{p['ci_mean_low']:.2f}; {p['ci_mean_high']:.2f}], PI_obs=[{p['pi_obs_low']:.2f}; {p['pi_obs_high']:.2f}]")

    path.write_text("\n".join(lines), encoding="utf-8")


# ==============================================================================
# SECTION 6: VISUALIZER (6 BIỂU ĐỒ DPI=300 CHO REPORT & SLIDE)
# ==============================================================================
def setup_plot_style():
    plt.rcParams.update({
        "font.sans-serif": ["Arial", "DejaVu Sans"],
        "axes.unicode_minus": False,
        "font.size": 10.5,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.labelsize": 10.5,
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "axes.edgecolor": "#CCCCCC",
        "axes.linewidth": 0.8,
    })


def generate_figures(records_raw, clean_rows, corr_cols, corr_matrix, full_model, vif_full, backward_history, reduced_model, fig_dir: Path):
    setup_plot_style()
    FAMI_BLUE = "#0269AB"
    FAMI_CYAN = "#54C4D0"
    HUST_RED = "#CE1628"
    AMBER = "#D97706"

    # Fig 01: Làm sạch dữ liệu theo công thức Siri & phát hiện lỗi Height
    fig, ax = plt.subplots(figsize=(6.4, 4.5))

    bf_raw = [float(r["BodyFat"]) for r in records_raw]
    siri_raw = [495.0 / float(r["Density"]) - 450.0 for r in records_raw]
    siri_err_idx = {47, 75, 95, 181}
    height_err_idx = {41}

    normal_x = [siri_raw[i] for i in range(len(records_raw)) if i not in siri_err_idx and i not in height_err_idx]
    normal_y = [bf_raw[i] for i in range(len(records_raw)) if i not in siri_err_idx and i not in height_err_idx]
    ax.scatter(normal_x, normal_y, s=26, color=FAMI_BLUE, alpha=0.65, label="Hợp lệ (n = 247)")
    ax.scatter([siri_raw[i] for i in siri_err_idx], [bf_raw[i] for i in siri_err_idx], s=65, color=HUST_RED, marker="X", zorder=5, label="Lỗi Siri > 3% (4 dòng)")
    ax.scatter([siri_raw[41]], [bf_raw[41]], s=65, color=AMBER, marker="^", zorder=5, label="Lỗi Height = 29.5 in (idx 41)")

    lim_min, lim_max = -6, 50
    ax.plot([lim_min, lim_max], [lim_min, lim_max], "k--", lw=1.2, label="Đường chuẩn y = x")
    ax.set_xlim(lim_min, lim_max)
    ax.set_ylim(-2, lim_max)
    ax.set_xlabel("BodyFat theo công thức Siri (%)")
    ax.set_ylabel("BodyFat ghi nhận (%)")
    ax.set_title("Đối chiếu BodyFat với công thức Siri và 5 quan sát lỗi")
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend(fontsize=8.5, frameon=True)

    plt.tight_layout()
    fig.savefig(fig_dir / "fig01_bodyfat_cleaning.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    # Fig 02: Heatmap ma trận tương quan 14 biến
    fig, ax = plt.subplots(figsize=(9.5, 7.8))
    cmat = np.array(corr_matrix)
    im = ax.imshow(cmat, cmap="RdBu_r", vmin=-1.0, vmax=1.0)
    ax.set_xticks(range(len(corr_cols)))
    ax.set_yticks(range(len(corr_cols)))
    ax.set_xticklabels(corr_cols, rotation=45, ha="right", fontsize=9)
    ax.set_yticklabels(corr_cols, fontsize=9)
    for i in range(len(corr_cols)):
        for j in range(len(corr_cols)):
            val = cmat[i, j]
            txt_color = "white" if abs(val) > 0.58 else "#1F2937"
            ax.text(j, i, f"{val:.2f}", ha="center", va="center", fontsize=7.5, color=txt_color)
    cbar = fig.colorbar(im, ax=ax, fraction=0.042, pad=0.03)
    cbar.set_label("Hệ số tương quan mẫu r")
    ax.set_title("Ma trận tương quan mẫu giữa 14 biến (n = 247)")
    plt.tight_layout()
    fig.savefig(fig_dir / "fig02_corr_heatmap.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    # Fig 03: |t0| và VIF của mô hình đầy đủ (k=13)
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.2))
    var_coefs = [c for c in full_model["coef_table"] if c["name"] != "Intercept"]
    var_coefs_sorted = sorted(var_coefs, key=lambda c: abs(c["t0"]))
    names_t = [c["name"] for c in var_coefs_sorted]
    abs_t = [abs(c["t0"]) for c in var_coefs_sorted]
    colors_t = [FAMI_BLUE if c["significant"] else "#94A3B8" for c in var_coefs_sorted]

    axes[0].barh(names_t, abs_t, color=colors_t, height=0.68)
    axes[0].axvline(full_model["t_crit"], color=HUST_RED, linestyle="--", lw=1.6, zorder=3, label=f"t_crit = {full_model['t_crit']:.4f}")
    for i, v in enumerate(abs_t):
        axes[0].text(v + 0.12, i, f"{v:.2f}", va="center", fontsize=8.5, zorder=5,
                     bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=0.6))
    axes[0].set_xlim(0, max(abs_t) * 1.18)
    axes[0].set_xlabel("Giá trị tuyệt đối thống kê |t0|")
    axes[0].set_title("(a) Kiểm định t từng phần (k = 13)")
    axes[0].grid(True, axis="x", linestyle="--", alpha=0.35)
    axes[0].legend(fontsize=9, loc="lower right")

    vif_sorted = sorted(vif_full.items(), key=lambda kv: kv[1])
    names_v = [kv[0] for kv in vif_sorted]
    vals_v = [kv[1] for kv in vif_sorted]
    colors_v = [HUST_RED if v >= 10 else (AMBER if v >= 5 else FAMI_BLUE) for v in vals_v]

    axes[1].barh(names_v, vals_v, color=colors_v, height=0.68)
    axes[1].axvline(5.0, color=AMBER, linestyle=":", lw=1.4, zorder=3, label="Ngưỡng VIF = 5")
    axes[1].axvline(10.0, color=HUST_RED, linestyle="--", lw=1.6, zorder=3, label="Ngưỡng VIF = 10")
    for i, v in enumerate(vals_v):
        axes[1].text(v + 0.55, i, f"{v:.2f}", va="center", fontsize=8.5, zorder=5,
                     bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=0.6))
    axes[1].set_xlim(0, max(vals_v) * 1.18)
    axes[1].set_xlabel("Hệ số phóng đại phương sai (VIF)")
    axes[1].set_title("(b) Chẩn đoán đa cộng tuyến (VIF)")
    axes[1].grid(True, axis="x", linestyle="--", alpha=0.35)
    axes[1].legend(fontsize=9, loc="lower right")

    plt.tight_layout()
    fig.savefig(fig_dir / "fig03_full_model_tstats_vif.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    # Fig 04: Biến thiên R^2, R^2_adj và MSE qua các bước Backward Elimination
    fig, ax1 = plt.subplots(figsize=(9.5, 4.6))
    steps_k = [h["k"] for h in backward_history]
    r2_vals = [h["R2"] for h in backward_history]
    r2_adj_vals = [h["R2_adj"] for h in backward_history]
    mse_vals = [h["MSE"] for h in backward_history]
    x_pos = list(range(len(backward_history)))

    l1 = ax1.plot(x_pos, r2_vals, "o--", color="#64748B", lw=1.6, label="R²")
    l2 = ax1.plot(x_pos, r2_adj_vals, "s-", color=FAMI_BLUE, lw=2.2, label="R² hiệu chỉnh")
    ax1.set_xticks(x_pos)
    ax1.set_xticklabels([f"k = {k}" for k in steps_k], fontsize=9)
    ax1.set_xlabel("Số biến độc lập còn lại qua từng bước loại biến")
    ax1.set_ylabel("R² và R² hiệu chỉnh", color=FAMI_BLUE)
    ax1.tick_params(axis="y", labelcolor=FAMI_BLUE)
    ax1.grid(True, linestyle="--", alpha=0.35)

    best_idx = max(range(len(r2_adj_vals)), key=lambda idx: r2_adj_vals[idx])
    ax1.scatter([best_idx], [r2_adj_vals[best_idx]], s=90, color=HUST_RED, zorder=6)

    ax2 = ax1.twinx()
    l3 = ax2.plot(x_pos, mse_vals, "^-", color=HUST_RED, lw=1.8, label="MSE (s²)")
    ax2.set_ylabel("Sai số bình phương trung bình MSE", color=HUST_RED)
    ax2.tick_params(axis="y", labelcolor=HUST_RED)

    lines_all = l1 + l2 + l3
    labels_all = [l.get_label() for l in lines_all]
    ax1.legend(lines_all, labels_all, loc="lower center", bbox_to_anchor=(0.5, 1.02),
               ncol=3, frameon=True, fontsize=9)
    ax1.set_title("Quá trình loại biến (Backward Elimination): R², R² hiệu chỉnh và MSE", pad=30)
    plt.tight_layout()
    fig.savefig(fig_dir / "fig04_backward_selection.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    # Fig 05: Chẩn đoán phần dư (Q-Q Plot & Residuals vs Fitted)
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.4))
    res = reduced_model["residuals"]
    y_hat = reduced_model["y_hat"]
    std_res = reduced_model["std_residuals"]

    (osm, osr), (slope, intercept, _) = stats.probplot(std_res, dist="norm")
    axes[0].scatter(osm, osr, s=24, color=FAMI_BLUE, alpha=0.72, label="Phần dư chuẩn hóa")
    axes[0].plot(osm, slope * np.array(osm) + intercept, color=HUST_RED, lw=1.6, label="Đường chuẩn lý thuyết")
    axes[0].set_xlabel("Phân vị lý thuyết N(0, 1)")
    axes[0].set_ylabel("Phần dư chuẩn hóa d_i = e_i / s")
    axes[0].set_title("(a) Biểu đồ Q-Q kiểm tra tính chuẩn")
    axes[0].grid(True, linestyle="--", alpha=0.35)
    axes[0].legend(fontsize=9)

    axes[1].scatter(y_hat, std_res, s=24, color=FAMI_BLUE, alpha=0.72, label="Quan sát")
    axes[1].axhline(0.0, color="black", linestyle="--", lw=1.2)
    axes[1].axhline(2.0, color=HUST_RED, linestyle=":", lw=1.3, label="Ngưỡng ±2s")
    axes[1].axhline(-2.0, color=HUST_RED, linestyle=":", lw=1.3)
    axes[1].set_xlabel("Giá trị dự báo ŷ_i (%)")
    axes[1].set_ylabel("Phần dư chuẩn hóa d_i")
    axes[1].set_title("(b) Phần dư chuẩn hóa theo giá trị dự báo")
    axes[1].grid(True, linestyle="--", alpha=0.35)
    axes[1].legend(fontsize=9)

    plt.tight_layout()
    fig.savefig(fig_dir / "fig05_residual_diagnostics.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    # Fig 06: Giá trị thực tế vs. Giá trị dự báo của mô hình rút gọn
    fig, ax = plt.subplots(figsize=(6.8, 5.2))
    y_actual = reduced_model["y"]
    ax.scatter(y_actual, y_hat, s=28, color=FAMI_BLUE, alpha=0.72, label=f"Quan sát (n = {reduced_model['n']})")
    min_v = min(min(y_actual), min(y_hat)) - 1.5
    max_v = max(max(y_actual), max(y_hat)) + 1.5
    ax.plot([min_v, max_v], [min_v, max_v], color=HUST_RED, linestyle="--", lw=1.6, label="Đường khớp lý tưởng y = ŷ")
    ax.set_xlim(min_v, max_v)
    ax.set_ylim(min_v, max_v)
    ax.set_xlabel("BodyFat thực tế y_i (%)")
    ax.set_ylabel("BodyFat dự báo ŷ_i (%)")
    ax.set_title(f"So sánh giá trị thực tế và dự báo (R² = {reduced_model['R2']:.4f})")
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend(fontsize=9.5, frameon=True)
    plt.tight_layout()
    fig.savefig(fig_dir / "fig06_actual_vs_predicted.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


# ==============================================================================
# MAIN PIPELINE
# ==============================================================================
def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    records_raw, clean_rows, cleaning_summary = load_and_clean_data(CSV_PATH)
    analysis_cols = [TARGET_COL] + FEATURES_13
    desc_stats = compute_descriptive_stats(clean_rows, analysis_cols)
    corr_matrix = compute_correlation_matrix(clean_rows, analysis_cols)

    # Hồi quy đơn đối chứng: BodyFat ~ Abdomen
    simple_model = fit_ols(clean_rows, ["Abdomen"], alpha=ALPHA)

    # Mô hình hồi quy bội đầy đủ (k=13) + VIF
    full_model = fit_ols(clean_rows, FEATURES_13, alpha=ALPHA)
    vif_full = compute_vif(clean_rows, FEATURES_13)

    # Rút gọn mô hình bằng Backward Elimination
    selected_features, backward_history = backward_elimination(clean_rows, FEATURES_13, alpha=ALPHA)
    reduced_model = fit_ols(clean_rows, selected_features, alpha=ALPHA)
    vif_reduced = compute_vif(clean_rows, selected_features)

    # Kiểm định F từng phần (Nested F-test) giữa mô hình đầy đủ và rút gọn
    nested_f = nested_f_test(full_model, reduced_model, alpha=ALPHA)

    # Kiểm tra các chỉ số Giả thiết 1 & 2 trên cả mô hình đầy đủ và rút gọn
    assumptions_full = diagnose_assumptions(clean_rows, full_model, FEATURES_13, vif_full)
    assumptions_reduced = diagnose_assumptions(clean_rows, reduced_model, selected_features, vif_reduced)

    # Dự báo minh họa kèm KTC trung bình 95% và Khoảng dự báo 95%
    forecast_cases = select_representative_cases(clean_rows, reduced_model)

    # Kiểm chứng chéo sai số với NumPy
    diff_simple = verify_against_numpy(simple_model, "Simple")
    diff_full = verify_against_numpy(full_model, "Full")
    diff_reduced = verify_against_numpy(reduced_model, "Reduced")

    # Vẽ 6 biểu đồ độ phân giải cao
    generate_figures(
        records_raw, clean_rows, analysis_cols, corr_matrix,
        full_model, vif_full, backward_history, reduced_model, FIGURES_DIR
    )

    results = {
        "cleaning_summary": cleaning_summary,
        "descriptive_stats": desc_stats,
        "correlation_cols": analysis_cols,
        "correlation_matrix": corr_matrix,
        "simple_model": strip_heavy_arrays(simple_model),
        "full_model": strip_heavy_arrays(full_model),
        "vif_full": vif_full,
        "backward_history": backward_history,
        "reduced_model": strip_heavy_arrays(reduced_model),
        "vif_reduced": vif_reduced,
        "nested_f_test": nested_f,
        "assumptions_full": assumptions_full,
        "assumptions_reduced": assumptions_reduced,
        "forecast_cases": forecast_cases,
        "verification": {
            "max_diff_simple": diff_simple,
            "max_diff_full": diff_full,
            "max_diff_reduced": diff_reduced,
        },
    }

    (OUTPUT_DIR / "results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    write_summary_text(OUTPUT_DIR / "summary_tables.txt", results)

    print("-> Thực thi hoàn tất!")
    print(f"-> Mẫu làm sạch: {cleaning_summary['n_raw']} -> {cleaning_summary['n_clean']} (loại {cleaning_summary['n_removed']} dòng)")
    print(f"-> Biến được giữ lại ({reduced_model['k']} biến): {selected_features}")
    print(f"-> Sai lệch tối đa so với numpy.linalg.lstsq: Simple={diff_simple:.2e}, Full={diff_full:.2e}, Reduced={diff_reduced:.2e}")


if __name__ == "__main__":
    main()
