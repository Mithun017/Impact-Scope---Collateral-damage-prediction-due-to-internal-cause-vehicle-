// --- CHART.JS GLOBAL CONFIG FOR DARK THEME ---
Chart.defaults.color = '#94a3b8';
Chart.defaults.font.family = "'Outfit', sans-serif";
Chart.defaults.scale.grid.color = 'rgba(255, 255, 255, 0.05)';

// --- INITIALIZE CHARTS ---
const accidentCtx = document.getElementById('accidentTrendChart').getContext('2d');
let accidentChart = new Chart(accidentCtx, {
    type: 'line',
    data: {
        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
        datasets: [{
            label: 'Predicted Collateral Damage Incidents',
            data: [12, 19, 15, 12, 18, 14],
            borderColor: '#00f2fe',
            backgroundColor: 'rgba(0, 242, 254, 0.1)',
            borderWidth: 2,
            tension: 0.4,
            fill: true
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } }
    }
});

const speedCtx = document.getElementById('impactSpeedChart').getContext('2d');
let speedChart = new Chart(speedCtx, {
    type: 'bar',
    data: {
        labels: ['T-5s', 'T-4s', 'T-3s', 'T-2s', 'T-1s', 'Impact'],
        datasets: [{
            label: 'Speed (km/h)',
            data: [85, 82, 75, 60, 45, 0],
            backgroundColor: '#4facfe',
            borderRadius: 4
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } }
    }
});

// --- CORE SIMULATION LOGIC ---
let totalIncidents = 0;

function generateTelemetry() {
    // 1. ENGINE TEMP LOGIC (From wokwi hardware sim: limit 50.7)
    // We simulate normal functioning and occasional spikes above threshold
    const tempSpike = Math.random() > 0.85; 
    let temp = tempSpike ? (Math.random() * 30 + 51).toFixed(1) : (Math.random() * 20 + 30).toFixed(1);
    
    const tempBox = document.getElementById('box-temp');
    document.getElementById('val-temp').textContent = `${temp}°C`;
    
    if (temp > 50.7) {
        tempBox.classList.add('state-critical');
        addAlert(`CRITICAL: Engine overheat detected (${temp}°C)`, true);
    } else {
        tempBox.classList.remove('state-critical');
    }

    // 2. FUEL & BATTERY
    let fuel = Math.floor(Math.random() * 40 + 60);
    document.getElementById('val-fuel').textContent = `${fuel}%`;
    
    let battery = Math.floor(Math.random() * 20 + 80);
    document.getElementById('val-battery').textContent = `${battery}%`;

    // 3. RISK TRACKER
    const riskScore = Math.random();
    const riskCircle = document.getElementById('risk-circle');
    const riskText = document.getElementById('risk-text');

    if (riskScore > 0.8) {
        riskText.textContent = "HIGH";
        riskCircle.style.borderColor = "var(--alert-red)";
        riskCircle.style.boxShadow = "0 0 30px rgba(255, 42, 95, 0.4)";
        riskText.style.color = "var(--alert-red)";
        if(Math.random() > 0.5) {
            totalIncidents++;
            document.getElementById('incident-text').textContent = `${totalIncidents} total incidents recorded (30d)`;
            addAlert(`High collision risk predicted by AI model on sector 7.`, true);
        }
    } else if (riskScore > 0.4) {
        riskText.textContent = "MODERATE";
        riskCircle.style.borderColor = "var(--warn-yellow)";
        riskCircle.style.boxShadow = "0 0 30px rgba(251, 191, 36, 0.4)";
        riskText.style.color = "var(--warn-yellow)";
    } else {
        riskText.textContent = "LOW";
        riskCircle.style.borderColor = "var(--success-green)";
        riskCircle.style.boxShadow = "0 0 30px rgba(52, 211, 153, 0.2)";
        riskText.style.color = "var(--success-green)";
    }

    // 4. CHART UPDATES
    // Update line chart
    const dataObj = accidentChart.data.datasets[0].data;
    dataObj.shift();
    dataObj.push(Math.floor(Math.random() * 10 + 10));
    accidentChart.update();

    // Update bar chart (simulate a braking event speed progression)
    const baseSpeed = Math.floor(Math.random() * 40 + 60);
    speedChart.data.datasets[0].data = [
        baseSpeed, 
        baseSpeed - Math.random() * 5, 
        baseSpeed - Math.random() * 15, 
        baseSpeed - Math.random() * 30, 
        baseSpeed - Math.random() * 45, 
        0
    ].map(v => Math.max(0, v.toFixed(0)));
    speedChart.update();
}

// --- ALERTS SYSTEM ---
function addAlert(message, isCritical = false) {
    const list = document.getElementById('ai-alerts');
    const li = document.createElement('li');
    if (isCritical) li.classList.add('critical');
    
    const timeInfo = new Date().toLocaleTimeString();
    li.innerHTML = `<span class="time">${timeInfo}</span> ${message}`;
    
    // Add to top
    list.prepend(li);
    
    // Keep only last 10 alerts
    if (list.children.length > 20) {
        list.removeChild(list.lastChild);
    }
}

// Add some routine alerts intermittently
setInterval(() => {
    const routineEvents = [
        "Optimal fuel efficiency maintained across fleet.",
        "Routine diagnostic check passed on Vehicle #402.",
        "Tire pressure normalization successful.",
        "Routing telemetry synced securely."
    ];
    if(Math.random() > 0.6) {
        addAlert(routineEvents[Math.floor(Math.random() * routineEvents.length)]);
    }
}, 4000);

// Run main telemetry sync loop
setInterval(generateTelemetry, 2500);
generateTelemetry(); // initial run

// --- NEW MODULES LOGIC ---

// 1. Acoustic Visualizer
const eqContainer = document.getElementById('audio-eq');
const NUM_BARS = 20;
let bars = [];
for(let i=0; i<NUM_BARS; i++) {
    let bar = document.createElement('div');
    bar.className = 'audio-bar';
    bar.style.height = '10%';
    eqContainer.appendChild(bar);
    bars.push(bar);
}

setInterval(() => {
    // Determine overall acoustic risk (simulating bad engine sounds)
    const riskScore = document.getElementById('risk-text').textContent;
    const isBadAudio = (riskScore === 'HIGH' || Math.random() > 0.9);
    
    if(isBadAudio) {
        document.getElementById('acoustic-status').textContent = "⚠️ Anomaly Deteced in Harmonic Frequencies!";
        document.getElementById('acoustic-status').style.color = "var(--alert-red)";
    } else {
        document.getElementById('acoustic-status').textContent = "Monitoring engine harmonics...";
        document.getElementById('acoustic-status').style.color = "var(--text-muted)";
    }

    bars.forEach(bar => {
        let h = isBadAudio ? Math.random() * 80 + 20 : Math.random() * 40 + 10;
        bar.style.height = `${h}%`;
        if (h > 60) bar.classList.add('danger');
        else bar.classList.remove('danger');
    });
}, 150);

// 2. Digital Twin Radar
const radarCtx = document.getElementById('digitalTwinChart').getContext('2d');
let radarChart = new Chart(radarCtx, {
    type: 'radar',
    data: {
        labels: ['Front Bumper', 'Engine Block', 'Chassis', 'Suspension', 'Driver Cabin'],
        datasets: [{
            label: 'Structural Stress %',
            data: [20, 10, 5, 15, 2],
            backgroundColor: 'rgba(0, 242, 254, 0.2)',
            borderColor: '#00f2fe',
            pointBackgroundColor: '#fff',
        }]
    },
    options: {
        responsive: true, maintainAspectRatio: false,
        scales: { r: { angleLines: { color: 'rgba(255,255,255,0.1)' }, grid: { color: 'rgba(255,255,255,0.1)' }, ticks: { display: false } } },
        plugins: { legend: { display:false } }
    }
});

setInterval(() => {
    // Randomize twin stress
    radarChart.data.datasets[0].data = radarChart.data.datasets[0].data.map(v => {
        return Math.max(0, Math.min(100, v + (Math.random() * 10 - 5)));
    });
    radarChart.update();
}, 2000);

// 3. Financial tracker
setInterval(() => {
    const riskTxt = document.getElementById('risk-text').textContent;
    let downtime = 0, cost = 25000, savings = 12000;
    
    if(riskTxt === 'HIGH') {
        downtime = Math.floor(Math.random() * 48 + 24);
        cost = Math.floor(Math.random() * 50000 + 40000);
        savings = Math.floor(Math.random() * 20000 + 10000);
    } else if (riskTxt === 'MODERATE') {
        downtime = Math.floor(Math.random() * 12 + 6);
        cost = Math.floor(Math.random() * 20000 + 15000);
        savings = Math.floor(Math.random() * 50000 + 30000);
    } else {
        downtime = 0;
        cost = 0;
        savings = Math.floor(Math.random() * 10000 + 80000); // Massive savings when healthy
    }
    
    document.getElementById('fin-downtime').textContent = downtime + " Hrs";
    document.getElementById('fin-cost').textContent = "₹ " + cost.toLocaleString();
    document.getElementById('fin-savings').textContent = "₹ " + savings.toLocaleString();
}, 2500);
