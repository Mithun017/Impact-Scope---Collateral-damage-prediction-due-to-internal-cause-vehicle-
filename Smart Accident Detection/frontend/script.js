// Leaflet Map Initialization
const map = L.map('map').setView([13.0827, 80.2707], 15);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: 'ImpactScope AI',
    className: 'map-tiles'
}).addTo(map);

// Add a car marker
const carIcon = L.divIcon({
    className: 'custom-div-icon',
    html: "<div style='background-color:#66fcf1;width:15px;height:15px;border-radius:50%;box-shadow:0 0 10px #66fcf1;'></div>",
    iconSize: [15, 15],
    iconAnchor: [7, 7]
});
let carMarker = L.marker([13.0827, 80.2707], {icon: carIcon}).addTo(map);

// DOM Elements
const eSpeed = document.getElementById('speed-val');
const eTemp = document.getElementById('temp-val');
const eGx = document.getElementById('gx-val');
const eGy = document.getElementById('gy-val');
const eCoord = document.getElementById('coord-display');

const eRiskContainer = document.getElementById('risk-container');
const eRiskScore = document.getElementById('risk-score');
const eSevereContainer = document.getElementById('severe-container');
const eSevereScore = document.getElementById('severe-score');

const eStatus = document.getElementById('status-label');
const eSOSOverlay = document.getElementById('sos-overlay');
const eCountdown = document.getElementById('countdown');
const btnCancel = document.getElementById('cancel-sos-btn');

let countdownInterval = null;
let currentCountdown = 10;

// Connect to Backend WebSocket
const wsUrl = `ws://${window.location.host}/ws/telemetry`;
// If running from file:// for whatever reason, default to localhost
const actualWsUrl = window.location.protocol === 'file:' ? 'ws://127.0.0.1:8000/ws/telemetry' : wsUrl;

const ws = new WebSocket(actualWsUrl);

ws.onopen = () => {
    console.log("WebSocket Connected");
    eStatus.textContent = "UPLINK ESTABLISHED";
};

ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    
    // Update Telemetry
    if(data.telemetry) {
        let t = data.telemetry;
        eSpeed.textContent = t.speed.toFixed(1) + " km/h";
        eTemp.textContent = t.temp.toFixed(1) + " °C";
        eGx.textContent = t.gx.toFixed(2) + " G";
        eGy.textContent = t.gy.toFixed(2) + " G";
        
        eCoord.textContent = `LAT: ${t.lat.toFixed(6)} | LON: ${t.lon.toFixed(6)}`;
        
        // Update Map Marker gracefully
        const newLatLng = new L.LatLng(t.lat, t.lon);
        carMarker.setLatLng(newLatLng);
        map.panTo(newLatLng, {animate: true});
    }
    
    // Update AI Engines
    if(data.risk) {
        updateScoreCard(eRiskScore, data.risk);
    }
    if(data.severity) {
        updateScoreCard(eSevereScore, data.severity);
    }
    
    // Emergency Protocol
    if(data.status === "EMERGENCY_TRIGGERED") {
        initiateEmergency();
    } else if (data.status === "SOS_CANCELED") {
        cancelLocalEmergency();
    } else if (data.status === "SOS_DISPATCHED") {
        finalizeDispatch();
    }
};

function updateScoreCard(element, value) {
    element.textContent = value;
    element.className = '';
    if(value === "LOW" || value === "SAFE") element.classList.add('text-low');
    else if(value === "MODERATE") element.classList.add('text-mod');
    else element.classList.add('text-high');
}

function initiateEmergency() {
    eSOSOverlay.classList.remove('hidden');
    eStatus.textContent = "CRITICAL FAILURE - SOS INITIATED";
    eStatus.className = 'status-danger';
    
    currentCountdown = 10;
    eCountdown.textContent = currentCountdown;
    
    if(countdownInterval) clearInterval(countdownInterval);
    countdownInterval = setInterval(() => {
        currentCountdown--;
        if(currentCountdown >= 0) {
            eCountdown.textContent = currentCountdown;
        } else {
            clearInterval(countdownInterval);
        }
    }, 1000);
}

function finalizeDispatch() {
    clearInterval(countdownInterval);
    eCountdown.textContent = "SENT";
    btnCancel.style.display = 'none'; // Can't cancel anymore
}

function cancelLocalEmergency() {
    clearInterval(countdownInterval);
    eSOSOverlay.classList.add('hidden');
    eStatus.textContent = "SOS CANCELED - SYSTEM NORMAL";
    eStatus.className = 'status-normal';
    btnCancel.style.display = 'inline-block';
}

btnCancel.addEventListener('click', async () => {
    // Send HTTP request to backend to cancel asyncio task
    const baseUrl = window.location.protocol === 'file:' ? 'http://127.0.0.1:8000' : '';
    await fetch(`${baseUrl}/api/cancel_sos`, {
        method: 'POST'
    });
});

// Map styling hack for dark mode
document.head.insertAdjacentHTML("beforeend", `<style>
.map-tiles { filter: brightness(0.6) invert(1) contrast(3) hue-rotate(200deg) saturate(0.3) brightness(0.7); }
</style>`)
