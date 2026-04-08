# 🚗 Collateral Damage Prediction — Project Walkthrough

## Problem Statement

A transportation company wants to **enhance fleet efficiency and reduce operational costs** using AI for **predictive maintenance**. The goal is to analyze time-series vehicle data (engine performance, mileage, fuel consumption, maintenance history) to **predict potential maintenance issues before they occur**, minimizing unexpected breakdowns and maximizing vehicle uptime.

---

## Project Architecture

```mermaid
graph TD
    A["📊 Data Collection"] --> B["🔬 Data Analysis & ML"]
    B --> C["🤖 AI Predictive Models"]
    C --> D["🌐 Web Dashboards"]
    C --> E["🔧 Hardware IoT Simulation"]
    C --> F["🚘 Digital Twin 3D Models"]
    A --> G["📈 BI Visualization Tools"]
    
    style A fill:#2D3142,color:#fff
    style B fill:#4F5D75,color:#fff
    style C fill:#00A8E8,color:#fff
    style D fill:#27ae60,color:#fff
    style E fill:#e74c3c,color:#fff
    style F fill:#f39c12,color:#fff
    style G fill:#8e44ad,color:#fff
```

---

## Components Breakdown

### 1. 📊 Data Analysis & ML Notebooks

| Notebook | Purpose | Size |
|----------|---------|------|
| [1.CarAccidents.ipynb](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/1.CarAccidents.ipynb) | Car accident data analysis & prediction | ~616 KB |
| [2.Analysis.ipynb](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/2.Analysis.ipynb) | Comprehensive data analysis (engine performance, correlations) | ~1.4 MB |
| [3.Audio.ipynb](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/3.Audio.ipynb) | Audio-based engine fault detection | ~64 KB |

> [!NOTE]
> The ML pipeline follows the outlined approach: **ARIMA** for time-series, **LSTM** for sequential dependencies, and **Random Forest/Gradient Boosting** for feature importance.

---

### 2. 📂 Datasets

| Dataset | Description |
|---------|-------------|
| `car crach Dataset.csv` (~5.7 MB) | Large car crash dataset for accident analysis |
| `engine_data.csv` (~1.3 MB) | Engine performance time-series data |
| `auto-mpg.csv` (~10 KB) | Auto fuel efficiency dataset |
| `accidents_data.csv` | India road accidents summary (2015–2019) |
| `Dataset AUDIO FILE/` | Audio samples categorized as **"Bad Engine Audio"** and **"Somewhat ok"** for audio-based fault detection |

**India Road Accidents Summary (from `accidents_data.csv`):**

| Year | Total Accidents | Persons Killed |
|------|-----------------|----------------|
| 2015 | 501,423 | 146,133 |
| 2016 | 480,652 | 150,785 |
| 2017 | 464,910 | 147,913 |
| 2018 | 467,044 | 151,417 |
| 2019 | 449,002 | 151,113 |

---

### 3. 🔧 Hardware IoT Simulation (Wokwi)

A **Raspberry Pi Pico + DHT22 sensor** simulation that mimics real-time engine temperature monitoring:

- **Platform:** [Wokwi](https://wokwi.com/projects/414425947118848001) (online embedded simulator)
- **MCU:** Raspberry Pi Pico (MicroPython)
- **Sensor:** DHT22 (temperature & humidity)
- **Logic:** Reads temperature every 5 seconds; warns if engine temperature exceeds **50.7°C**
- **Files:** [main.py](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/Hardware%20sim/main.py), [diagram.json](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/Hardware%20sim/diagram.json)

> [!TIP]
> There's also a [logo.py](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/Hardware%20sim/logo.py) that draws a Python logo using the `turtle` graphics library — likely for presentation purposes.

---

### 4. 🚘 Digital Twin 3D Models

High-fidelity `.obj` 3D vehicle models for collision/damage simulation:

| Model | Size |
|-------|------|
| `25-Mustang.obj` | ~106 MB |
| `bugatti Chiron.obj` | ~80 MB |
| `Agera 3d model.obj` | ~3.3 MB |
| `simple Motorcycle.obj` | ~781 KB |

> [!IMPORTANT]
> These are raw 3D meshes. They would typically be loaded into a physics/simulation engine (e.g., Unity, Unreal, or a custom Python simulator) for **digital twin crash/damage prediction**.

---

### 5. 🌐 Web Dashboards

Five standalone HTML dashboards with **Chart.js** for real-time data visualization:

| Page | Description |
|------|-------------|
| [Dashboard.html](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/Webpage/Dashboard.html) | Generic vehicle dashboard (engine temp, fuel, battery) with real-time updates every 5s |
| [Accident.html](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/Webpage/Accident.html) | **"VehicleSafe™"** — accident analysis dashboard with incident charts, speed tracking, collision risk alerts |
| [Fleetmaintaince.html](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/Webpage/Fleetmaintaince.html) | **Fleet Predictive Maintenance Dashboard** — engine temp, battery, fuel, oil life monitoring with maintenance history chart |
| [Vehicle DashboardFleet.html](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/Webpage/Vehicle%20DashboardFleet.html) | **"FleetManager Pro"** — vehicle management with line charts, toast-style alert system |
| [€.html](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/Webpage/€.html) | Additional page (likely a variant/template) |

All dashboards use **simulated data** with `setInterval()` for real-time updates and Chart.js for visualization.

---

### 6. 📈 BI Visualization & Analysis

| Tool | File |
|------|------|
| **Tableau** | `Analysis Accidents in India Dashboard.twbx` |
| **Power BI** | `Road Accidents Dashboard.pbix` (~12 MB) |
| **Excel** | `Road_Accident_Project.xlsx` (~11 MB) |

These contain pre-built dashboards for **India road accident analysis** with interactive visualizations.

---

### 7. 📝 Project Documentation

- [Outline.txt](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/Outline.txt) — Project methodology outline (data collection → preprocessing → model selection → deployment)
- [Block diagram.drawio](file:///c:/Users/MITHUN/Desktop/STUDIES/PROJECT/3.Colateral%20damage%20prediction/Block%20diagram.drawio) — System block diagram
- `Project Proposal/` — Contains the formal project proposal document
- `Project cover/` — Project template document (`.docx`)

---

## Current State Summary

| Component | Status |
|-----------|--------|
| Data collection & datasets | ✅ Complete |
| Jupyter notebook analysis (Accidents, Engine, Audio) | ✅ Complete |
| Hardware IoT simulation (Wokwi) | ✅ Complete |
| Digital Twin 3D models | ✅ Models present, integration unclear |
| Web dashboards (5 pages) | ⚠️ Functional but use **simulated data** only |
| BI dashboards (Tableau, Power BI) | ✅ Complete |
| Project documentation | ✅ Complete |
| End-to-end ML pipeline integration | ⚠️ Not connected to dashboards |

> [!WARNING]
> The web dashboards currently use **random simulated data** (`Math.random()`) rather than being connected to actual ML model predictions or the hardware IoT sensor data. The digital twin 3D models exist but there's no visible simulation engine integration.
