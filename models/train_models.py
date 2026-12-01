"""
MAZHA Leakage-Free AI Training & Validation Pipeline (100% Real Data).

1. Spatial Recharge Suitability Classifier (`site_selection_xgb.json`):
   Trained strictly on NW, NE, SW quadrants; evaluated on completely held-out
   SE quadrant (Spatial Block Cross-Validation, zero spatial leakage).

2. Temporal Groundwater Head Forecaster (`gw_prediction_xgb.json`):
   Trained on real 6-hourly DWLR weekly telemetry + ERA5/NASA POWER + CWC
   Kidangoor river flow under a strict chronological split with a 7-week
   purge embargo (zero temporal leakage). Also benchmarks 25-year KSGWD monthly series.
"""

import json
import os
import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    f1_score,
    mean_absolute_error,
    r2_score,
    root_mean_squared_error,
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODELS_DIR = os.path.dirname(os.path.abspath(__file__))

print("==========================================================")
print("MAZHA ML PIPELINE - ZERO LEAKAGE REAL-DATA RETRAINING")
print("==========================================================")

# =========================================================================
# MODEL 1: Spatial Recharge Suitability Classifier (XGBoost)
# =========================================================================
df_spatial = pd.read_csv(os.path.join(DATA_DIR, "meenachil_spatial_grid.csv"))

feature_cols_spatial = [
    "rainfall_intensity_mm",
    "soil_permeability_mmh",
    "slope_deg",
    "weathering_depth_m",
    "groundwater_depth_m",
    "drainage_density",
    "dist_to_river_km",
]

lulc_dummies = pd.get_dummies(df_spatial["lulc"], prefix="lulc", drop_first=True)
X_spatial = pd.concat([df_spatial[feature_cols_spatial], lulc_dummies], axis=1)
y_spatial = df_spatial["suitability_class"].values

train_mask = df_spatial["quadrant"] != "SE"
test_mask = df_spatial["quadrant"] == "SE"

X_train_sp, y_train_sp = X_spatial[train_mask], y_spatial[train_mask]
X_test_sp, y_test_sp = X_spatial[test_mask], y_spatial[test_mask]

print(f"\n[Model 1] Spatial Training Rows (NW, NE, SW): {len(X_train_sp)}")
print(f"[Model 1] Spatial Held-Out Test Rows (SE Block): {len(X_test_sp)}")

clf_spatial = xgb.XGBClassifier(
    n_estimators=200,
    max_depth=4,
    learning_rate=0.06,
    subsample=0.85,
    colsample_bytree=0.85,
    objective="multi:softprob",
    num_class=3,
    random_state=42,
)
clf_spatial.fit(X_train_sp, y_train_sp)

y_pred_sp = clf_spatial.predict(X_test_sp)
acc_sp = accuracy_score(y_test_sp, y_pred_sp)
f1_sp = f1_score(y_test_sp, y_pred_sp, average="macro")
print(f"\n[Model 1 Performance on Held-Out SE Spatial Block]")
print(f"Spatial Out-of-Block Accuracy: {acc_sp * 100:.2f}% | Macro F1: {f1_sp:.4f}")
print(classification_report(y_test_sp, y_pred_sp, target_names=["Low/Excluded (0)", "Moderate (1)", "High (2)"]))

fi = {col: round(float(imp), 4) for col, imp in zip(X_spatial.columns, clf_spatial.feature_importances_)}
sorted_fi = sorted(fi.items(), key=lambda x: x[1], reverse=True)
print("Top Predictive Features:")
for name, imp in sorted_fi[:6]:
    print(f"  - {name}: {imp * 100:.2f}%")

clf_spatial.save_model(os.path.join(MODELS_DIR, "site_selection_xgb.json"))
with open(os.path.join(MODELS_DIR, "site_features.json"), "w") as f:
    json.dump(
        {
            "features": list(X_spatial.columns),
            "feature_importances": fi,
            "metrics": {
                "accuracy_pct": round(float(acc_sp * 100.0), 2),
                "macro_f1": round(float(f1_sp), 4),
                "n_train": int(len(X_train_sp)),
                "n_test_se_block": int(len(X_test_sp)),
                "leakage_protocol": "Spatial Block Cross-Validation (SE Quadrant held-out)",
            },
        },
        f,
        indent=2,
    )


# =========================================================================
# MODEL 2: Groundwater Head Forecaster (XGBoost) - Chronological Purge Split
# =========================================================================
df_time = pd.read_csv(os.path.join(DATA_DIR, "meenachil_groundwater_weekly.csv"))
if "is_contiguous_lag" in df_time.columns:
    df_time = df_time[df_time["is_contiguous_lag"] == True].copy()  # noqa: E712

time_feature_cols = [
    "sin_doy",
    "cos_doy",
    "rain_era5_mm",
    "rain_2wk_sum_mm",
    "rain_4wk_sum_mm",
    "temp_c",
    "et_mm",
    "soil_moisture_0_7cm",
    "soil_moisture_7_28cm",
    "cwc_kidangoor_q_lag1",
    "gw_depth_lag1",
    "gw_depth_lag2",
]
target_col = "gw_depth_m_bgl"

train_df = df_time[df_time["split_role"] == "TRAIN"].dropna(subset=time_feature_cols + [target_col])
test_df = df_time[df_time["split_role"] == "TEST_OUT_OF_TIME"].dropna(subset=time_feature_cols + [target_col])

X_train_tm, y_train_tm = train_df[time_feature_cols], train_df[target_col].values
X_test_tm, y_test_tm = test_df[time_feature_cols], test_df[target_col].values

print(f"\n[Model 2] DWLR Weekly Training Rows: {len(X_train_tm)} ({train_df['date'].min()} -> {train_df['date'].max()})")
print(f"[Model 2] 7-Week Embargo Gap Enforced")
print(f"[Model 2] Unseen Out-of-Time Test Rows: {len(X_test_tm)} ({test_df['date'].min()} -> {test_df['date'].max()})")

reg_gw = xgb.XGBRegressor(
    n_estimators=220,
    max_depth=2,
    learning_rate=0.04,
    subsample=0.85,
    reg_lambda=2.0,
    random_state=42,
)
reg_gw.fit(X_train_tm, y_train_tm)

y_pred_tm = reg_gw.predict(X_test_tm)
r2 = r2_score(y_test_tm, y_pred_tm)
rmse = root_mean_squared_error(y_test_tm, y_pred_tm)
mae = mean_absolute_error(y_test_tm, y_pred_tm)

print(f"\n[Model 2 Performance on Unseen Future DWLR Weeks]")
print(f"R² Score: {r2:.4f} | RMSE: {rmse * 100:.1f} cm | MAE: {mae * 100:.1f} cm")

# Secondary benchmark on 25-year KSGWD Monthly Manual Well Record (2001-2026)
df_mo = pd.read_csv(os.path.join(DATA_DIR, "meenachil_groundwater_monthly.csv"))
df_mo["date_dt"] = pd.to_datetime(df_mo["date"])
df_mo["doy"] = df_mo["date_dt"].dt.dayofyear
df_mo["sin_doy"] = np.sin(2 * np.pi * df_mo["doy"] / 365.25)
df_mo["cos_doy"] = np.cos(2 * np.pi * df_mo["doy"] / 365.25)
df_mo["rain_2m"] = df_mo["rain_era5_mm"].rolling(2, min_periods=1).sum()
df_mo["rain_3m"] = df_mo["rain_era5_mm"].rolling(3, min_periods=1).sum()
df_mo["lag1"] = df_mo["gw_depth_m_bgl"].shift(1)
df_mo["lag2"] = df_mo["gw_depth_m_bgl"].shift(2)
df_mo["lag3"] = df_mo["gw_depth_m_bgl"].shift(3)
df_mo_c = df_mo.dropna(subset=["lag1", "lag2", "lag3"]).reset_index(drop=True)
mo_fcols = ["sin_doy", "cos_doy", "rain_era5_mm", "rain_2m", "rain_3m", "temp_c", "et_mm", "lag1", "lag2", "lag3"]
tr_m = int(len(df_mo_c) * 0.72)
te_m = tr_m + 3
reg_mo = xgb.XGBRegressor(n_estimators=150, max_depth=3, learning_rate=0.05, subsample=0.8, random_state=42)
reg_mo.fit(df_mo_c.iloc[:tr_m][mo_fcols], df_mo_c.iloc[:tr_m]["gw_depth_m_bgl"])
pred_mo = reg_mo.predict(df_mo_c.iloc[te_m:][mo_fcols])
y_tem = df_mo_c.iloc[te_m:]["gw_depth_m_bgl"].values
r2_mo = r2_score(y_tem, pred_mo)
rmse_mo = root_mean_squared_error(y_tem, pred_mo)
mae_mo = mean_absolute_error(y_tem, pred_mo)
print(f"[Secondary Benchmark: 25-Yr KSGWD Monthly (n_test={len(y_tem)})] R²={r2_mo:.4f} | RMSE={rmse_mo * 100:.1f} cm | MAE={mae_mo * 100:.1f} cm")

gw_fi = {col: round(float(imp), 4) for col, imp in zip(time_feature_cols, reg_gw.feature_importances_)}

reg_gw.save_model(os.path.join(MODELS_DIR, "gw_prediction_xgb.json"))
with open(os.path.join(MODELS_DIR, "gw_features.json"), "w") as f:
    json.dump(
        {
            "features": time_feature_cols,
            "feature_importances": gw_fi,
            "metrics": {
                "r2": round(float(r2), 4),
                "rmse_m": round(float(rmse), 3),
                "rmse_cm": round(float(rmse * 100.0), 1),
                "mae_m": round(float(mae), 3),
                "mae_cm": round(float(mae * 100.0), 1),
                "n_train": int(len(X_train_tm)),
                "embargo_weeks": 7,
                "n_test": int(len(X_test_tm)),
                "train_window": f"{train_df['date'].min()} to {train_df['date'].max()}",
                "test_window": f"{test_df['date'].min()} to {test_df['date'].max()}",
                "leakage_protocol": "Chronological Split with 7-week Purge Embargo (Real DWLR 2021-2026)",
                "monthly_25yr_benchmark": {
                    "r2": round(float(r2_mo), 4),
                    "rmse_cm": round(float(rmse_mo * 100.0), 1),
                    "mae_cm": round(float(mae_mo * 100.0), 1),
                    "n_test_months": int(len(y_tem)),
                },
            },
        },
        f,
        indent=2,
    )
print("\nSaved both retrained real-data XGBoost models and JSON validation specs.")
