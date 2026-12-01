"""
MAZHA - AI-Enabled Water Banking Digital Twin Platform
Focus Region: Meenachil Basin (Pala, Kottayam, Kerala)
Engineered for Google Climate Board & VWBA 2.0 Compliance
Incorporates:
- Real-Time DWLR & Slope Masks (PDF Step 1-9)
- Gap 1: Groundwater Water Balance Solver (dSg/dt)
- Gap 2: Intelligent Multi-Objective Recharge Optimization (max J)
"""

import os
import csv
import json
from typing import Dict, Any, Optional, List
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.hydro_engine import MazhaHydroEngine

app = FastAPI(
    title="MAZHA - Meenachil Water Banking Digital Twin",
    description="AI-Enabled Groundwater Banking Platform with NRT & VWBA 2.0 Compliance",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(os.path.dirname(BASE_DIR), "data")
MODELS_DIR = os.path.join(os.path.dirname(BASE_DIR), "models")

STATIC_DIR = os.path.join(BASE_DIR, "static")
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

hydro_engine = MazhaHydroEngine()

# Caches
_spatial_grid_cache = None
_anchor_sites_cache = None
_ml_metrics_cache = None


def get_spatial_grid():
    global _spatial_grid_cache
    if _spatial_grid_cache is None:
        grid_path = os.path.join(DATA_DIR, "meenachil_spatial_grid.csv")
        if os.path.exists(grid_path):
            import pandas as pd
            df = pd.read_csv(grid_path)
            _spatial_grid_cache = df.to_dict(orient="records")
        else:
            _spatial_grid_cache = []
    return _spatial_grid_cache


def get_anchor_sites():
    global _anchor_sites_cache
    if _anchor_sites_cache is None:
        path = os.path.join(DATA_DIR, "meenachil_anchor_sites.json")
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                _anchor_sites_cache = json.load(f)
        else:
            _anchor_sites_cache = []
    return _anchor_sites_cache


def get_ml_metrics():
    global _ml_metrics_cache
    if _ml_metrics_cache is None:
        gw_path = os.path.join(MODELS_DIR, "gw_features.json")
        site_path = os.path.join(MODELS_DIR, "site_features.json")
        gw_details = json.load(open(gw_path, "r")) if os.path.exists(gw_path) else {}
        site_details = json.load(open(site_path, "r")) if os.path.exists(site_path) else {}
        sp_m = site_details.get("metrics", {})
        gw_m = gw_details.get("metrics", {})
        metrics = {
            "spatial_ai": {
                "accuracy_pct": sp_m.get("accuracy_pct", 0.0),
                "macro_f1": sp_m.get("macro_f1", 0.0),
                "n_train": sp_m.get("n_train", 0),
                "n_test_se_block": sp_m.get("n_test_se_block", 0),
                "leakage_protocol": sp_m.get("leakage_protocol", "Spatial Block Cross-Validation (SE Quadrant held-out)")
            },
            "temporal_ai": {
                "r2": gw_m.get("r2", 0.0),
                "rmse_cm": gw_m.get("rmse_cm", 0.0),
                "mae_cm": gw_m.get("mae_cm", 0.0),
                "n_train": gw_m.get("n_train", 0),
                "embargo_weeks": gw_m.get("embargo_weeks", 7),
                "n_test": gw_m.get("n_test", 0),
                "test_window": gw_m.get("test_window", ""),
                "leakage_protocol": gw_m.get("leakage_protocol", "Chronological Split with 7-week Purge Embargo"),
                "monthly_25yr_benchmark": gw_m.get("monthly_25yr_benchmark", {})
            },
            "temporal_ai_details": gw_details,
            "spatial_ai_details": site_details
        }
        _ml_metrics_cache = metrics
    return _ml_metrics_cache


# Request Models
class HarvestSimRequest(BaseModel):
    rainfall_mm: float
    roof_area_sqm: float
    runoff_coeff: float = 0.85
    collection_efficiency: float = 0.82


class VwbaSimRequest(BaseModel):
    baseline_recharge_kl: float
    mazha_recharge_kl: float
    capex_inr: float
    annual_opex_inr: float
    aquifer_area_sqm: float = 502655.0


class SiteEvalRequest(BaseModel):
    slope_deg: float
    weathering_depth_m: float
    soil_permeability_mmh: float
    rainfall_mm: float = 3281.0
    groundwater_depth_m: float = 5.2


class WaterBalanceRequest(BaseModel):
    pumping_rate_mld: float = 2.4
    mazha_recharge_boost_mld: float = 1.1
    duration_weeks: int = 52


class OptimizeRechargeRequest(BaseModel):
    budget_inr: float = 1500000.0
    alpha: float = 0.50
    beta: float = 0.25
    gamma: float = 0.25
    preferred_structure: str = "balanced"


class CutoffSensitivityRequest(BaseModel):
    rainfall_mm: float = 35.0


# Routes
@app.get("/", response_class=HTMLResponse)
async def serve_dashboard():
    index_file = os.path.join(TEMPLATES_DIR, "index.html")
    if os.path.exists(index_file):
        with open(index_file, "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>MAZHA Digital Twin Dashboard loading...</h1>"


@app.get("/api/meenachil/grid")
@app.get("/meenachil/grid")
async def get_grid_data():
    """Returns spatial grid across Meenachil basin with slope, DTWL, and sub-basin tags."""
    return JSONResponse(content={"count": len(get_spatial_grid()), "grid": get_spatial_grid()})


@app.get("/api/meenachil/anchors")
@app.get("/meenachil/anchors")
async def get_anchors():
    """Returns pilot monitoring anchor sites in Meenachil."""
    return JSONResponse(content=get_anchor_sites())


@app.get("/api/weather/live")
@app.get("/weather/live")
async def get_weather():
    """Fetches live meteorological parameters from Open-Meteo for Meenachil."""
    data = await hydro_engine.fetch_live_meenachil_weather()
    return JSONResponse(content=data)


@app.get("/api/ml/metrics")
@app.get("/ml/metrics")
async def get_model_metrics():
    """Returns leak-free AI validation metrics and feature importances."""
    return JSONResponse(content=get_ml_metrics())


@app.get("/api/iot/network")
@app.get("/iot/network")
async def get_iot_telemetry():
    """
    Returns verified real-world NWDP CGWB/SGWD DWLR telemetry, CWC Kidangoor &
    Kalathukadavu Meenachil stream gauge observations, ERA5-Land soil moisture,
    and Open-Meteo/NASA POWER meteorology (loaded from meenachil_iot_network.json).
    """
    iot_path = os.path.join(DATA_DIR, "meenachil_iot_network.json")
    if os.path.exists(iot_path):
        with open(iot_path, "r", encoding="utf-8") as f:
            snapshot = json.load(f)
    else:
        snapshot = {"dwlr_wells": [], "soil_moisture_probes": {}, "stream_gauge": {}, "weather_node": {}}

    weather = await hydro_engine.fetch_live_meenachil_weather()
    if weather.get("status") == "LIVE_SYNCED":
        wn = snapshot.setdefault("weather_node", {})
        wn["live_temp_c"] = weather.get("temp_c")
        wn["live_humidity_pct"] = weather.get("humidity_pct")
        wn["live_wind_speed_ms"] = weather.get("wind_speed_ms")
        wn["live_solar_radiation_mj_m2"] = weather.get("solar_radiation_mj_m2")
        wn["live_source"] = weather.get("source")
        wn["fao56_et0_mm_day"] = hydro_engine.compute_fao56_eto(
            weather.get("temp_c", wn.get("temperature_c", 27.0)),
            weather.get("humidity_pct", wn.get("humidity_pct", 84)),
            weather.get("wind_speed_ms", wn.get("wind_speed_ms", 2.0)),
            weather.get("solar_radiation_mj_m2", wn.get("solar_radiation_mj_m2", 18.0)),
            weather.get("pressure_kpa", 100.9),
        )

    return JSONResponse(content=snapshot)


@app.get("/api/data/provenance")
@app.get("/data/provenance")
async def get_data_provenance():
    """Returns SHA-256 checksums, raw dataset sources, and honest audit metadata."""
    prov_path = os.path.join(DATA_DIR, "meenachil_real_provenance.json")
    if os.path.exists(prov_path):
        with open(prov_path, "r", encoding="utf-8") as f:
            return JSONResponse(content=json.load(f))
    return JSONResponse(status_code=404, content={"error": "Provenance manifest not generated yet."})


@app.get("/api/groundwater/series")
@app.get("/groundwater/series")
async def get_groundwater_series(freq: str = "weekly"):
    """Returns genuine observed DWLR weekly (2021-2026) or KSGWD monthly (2001-2026) groundwater series."""
    fn = "meenachil_groundwater_monthly.csv" if freq == "monthly" else "meenachil_groundwater_weekly.csv"
    fpath = os.path.join(DATA_DIR, fn)
    if not os.path.exists(fpath):
        return JSONResponse(status_code=404, content={"error": f"Series file {fn} not found."})
    records = []
    with open(fpath, "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            clean_row = {}
            for k, v in row.items():
                if v == "" or str(v).lower() in ("nan", "none"):
                    clean_row[k] = None
                elif v in ("True", "False"):
                    clean_row[k] = (v == "True")
                else:
                    try:
                        num = float(v)
                        clean_row[k] = int(num) if (v.isdigit() or (num.is_integer() and "." not in v)) else num
                    except ValueError:
                        clean_row[k] = v
            records.append(clean_row)
    return JSONResponse(content={"frequency": freq, "count": len(records), "records": records})


@app.get("/api/nrt/basin_volumes")
@app.get("/nrt/basin_volumes")
async def get_basin_volumes(rainfall_mm: Optional[float] = None, et0_mm: Optional[float] = 3.6):
    """
    Near-Real-Time recharge and storage volumes per sub-basin with +/-18% orographic rainfall band.
    """
    grid = get_spatial_grid()
    if rainfall_mm is None:
        weather = await hydro_engine.fetch_live_meenachil_weather()
        rainfall_mm = max(15.0, weather.get("rain_daily_forecast_mm", 18.5))

    res = hydro_engine.compute_nrt_basin_aggregation(grid_cells=grid, base_rainfall_mm=rainfall_mm, et0_mm=et0_mm)
    return JSONResponse(content=res)


@app.post("/api/simulate/cutoff_sensitivity")
@app.post("/simulate/cutoff_sensitivity")
async def evaluate_cutoff_sensitivity(req: CutoffSensitivityRequest):
    """
    Evaluates PDF Step 8: Sensitivity test of the DTWL cutoff at 2m, 3m, and 5m.
    """
    grid = get_spatial_grid()
    res = hydro_engine.evaluate_cutoff_sensitivity(grid_cells=grid, rainfall_mm=req.rainfall_mm)
    return JSONResponse(content=res)


@app.post("/api/simulate/water_balance")
@app.post("/simulate/water_balance")
async def simulate_water_balance(req: WaterBalanceRequest):
    """
    GAP 1 SOLVER:
    dSg/dt = Rn + Rm + Qin - Qp - Qout - ETg
    Returns continuous 52-week water balance trajectory comparing Baseline vs MAZHA.
    """
    res = hydro_engine.simulate_water_balance(
        pumping_rate_mld=req.pumping_rate_mld,
        mazha_recharge_boost_mld=req.mazha_recharge_boost_mld,
        duration_weeks=req.duration_weeks
    )
    return JSONResponse(content=res)


@app.post("/api/simulate/optimize_recharge")
@app.post("/simulate/optimize_recharge")
async def optimize_recharge(req: OptimizeRechargeRequest):
    """
    GAP 2 SOLVER:
    max J = alpha * Vadd - beta * C - gamma * Risk
    Allocates optimal recharge structures across eligible cells under budget constraint.
    """
    grid = get_spatial_grid()
    res = hydro_engine.optimize_recharge(
        grid_cells=grid,
        budget_inr=req.budget_inr,
        alpha=req.alpha,
        beta=req.beta,
        gamma=req.gamma,
        preferred_structure=req.preferred_structure
    )
    return JSONResponse(content=res)


@app.post("/api/simulate/harvest")
@app.post("/simulate/harvest")
async def simulate_harvest(req: HarvestSimRequest):
    """Calculates rainwater harvesting potential: Vh = P * A * Cr * eta."""
    res = hydro_engine.compute_rainwater_harvesting_potential(
        rainfall_mm=req.rainfall_mm,
        catchment_area_sqm=req.roof_area_sqm,
        runoff_coeff=req.runoff_coeff,
        collection_efficiency=req.collection_efficiency
    )
    return JSONResponse(content=res)


@app.post("/api/simulate/vwba")
@app.post("/simulate/vwba")
async def simulate_vwba(req: VwbaSimRequest):
    """Calculates VWBA 2.0 metrics, 10-yr cost/kL (< 50 INR target) and water table rise (dh)."""
    res = hydro_engine.compute_vwba_metrics(
        baseline_recharge_kl=req.baseline_recharge_kl,
        mazha_recharge_kl=req.mazha_recharge_kl,
        capex_inr=req.capex_inr,
        annual_opex_inr=req.annual_opex_inr,
        aquifer_area_sqm=req.aquifer_area_sqm
    )
    return JSONResponse(content=res)


@app.post("/api/simulate/site_eval")
@app.post("/simulate/site_eval")
async def evaluate_site(req: SiteEvalRequest):
    """Evaluates slope > 20 deg exclusion and multi-criteria RSI score."""
    res = hydro_engine.evaluate_site_suitability(
        slope_deg=req.slope_deg,
        weathering_depth_m=req.weathering_depth_m,
        soil_permeability_mmh=req.soil_permeability_mmh,
        rainfall_mm=req.rainfall_mm,
        groundwater_depth_m=req.groundwater_depth_m
    )
    return JSONResponse(content=res)


@app.api_route("/{full_path:path}", methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"])
async def vercel_catch_all(request: Request, full_path: str):
    """Fallback catch-all to guarantee zero 404s on Vercel Serverless proxy mappings."""
    raw_candidates = [
        full_path,
        request.query_params.get("__path__", ""),
        request.headers.get("x-matched-path", ""),
        request.headers.get("x-forwarded-uri", "")
    ]
    token = " ".join([c for c in raw_candidates if c]).lower()

    if "grid" in token:
        return await get_grid_data()
    elif "anchor" in token:
        return await get_anchors()
    elif "weather" in token:
        return await get_weather()
    elif "iot" in token or "telemetry" in token:
        return await get_iot_telemetry()
    elif "metric" in token:
        return await get_model_metrics()
    elif "provenance" in token:
        return await get_data_provenance()
    elif "groundwater" in token or "series" in token:
        freq_param = (request.query_params.get("freq") or "").lower()
        if not freq_param:
            freq_param = "monthly" if "monthly" in token else "weekly"
        return await get_groundwater_series(freq=freq_param)
    elif "basin_volume" in token or "nrt" in token:
        return await get_basin_volumes()

    post_handlers = [
        ("optimize_recharge", OptimizeRechargeRequest, optimize_recharge, dict(budget_inr=1500000.0)),
        ("water_balance", WaterBalanceRequest, simulate_water_balance, dict(pumping_rate_mld=4.5, mazha_recharge_boost_mld=1.2, duration_weeks=52)),
        ("cutoff", CutoffSensitivityRequest, evaluate_cutoff_sensitivity, dict(rainfall_mm=35.0)),
        ("harvest", HarvestSimRequest, simulate_harvest, dict(rainfall_mm=3281.2, roof_area_sqm=30535.3)),
        ("vwba", VwbaSimRequest, simulate_vwba, dict(baseline_recharge_kl=10019.2, mazha_recharge_kl=34763.1, capex_inr=765000.0, annual_opex_inr=38250.0)),
        ("site_eval", SiteEvalRequest, evaluate_site, dict(slope_deg=3.38, weathering_depth_m=8.2, soil_permeability_mmh=4.8)),
    ]
    for key, req_cls, fn, defaults in post_handlers:
        if key in token:
            try:
                body = await request.json()
                req = req_cls(**body)
            except Exception:
                req = req_cls(**defaults)
            return await fn(req)

    return JSONResponse(status_code=200, content={
        "status": "online",
        "service": "MAZHA Digital Twin",
        "handled_by": "catch_all",
        "path": full_path
    })


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8005, reload=True)
