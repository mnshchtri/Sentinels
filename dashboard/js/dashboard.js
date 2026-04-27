document.addEventListener('DOMContentLoaded', () => {
    // --- Elements ---
    const threatFeed = document.getElementById('threat-feed');
    const alertsTableBody = document.getElementById('alerts-table-body');
    const alertCount = document.getElementById('alert-count');
    const notifCount = document.getElementById('notif-count');
    const packetCount = document.getElementById('packet-count');
    const modal = document.getElementById('incident-modal');
    
    // View Management
    const navLinks = document.querySelectorAll('.nav-links li');
    const views = document.querySelectorAll('.view');
    
    // Buttons
    const btnClearLogs = document.getElementById('btn-clear-logs');
    const btnAcknowledge = document.getElementById('btn-acknowledge');
    const btnIsolate = document.getElementById('btn-isolate');
    const closeModal = document.querySelector('.close-modal');
    const globalSearch = document.getElementById('global-search');
    const mlRange = document.getElementById('ml-range');
    const mlVal = document.getElementById('ml-val');

    // State
    let packets = 1245000;
    let alerts = [];
    let criticalCount = 0;

    // --- View Switching ---
    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            const viewId = link.getAttribute('data-view') + '-view';
            
            // Update UI
            navLinks.forEach(l => l.classList.remove('active'));
            link.classList.add('active');
            
            views.forEach(v => {
                v.classList.remove('active');
                if (v.id === viewId) v.classList.add('active');
            });
        });
    });

    // --- Functional Logic ---

    function createAlert(title, severity, meta, isCritical = false) {
        const timestamp = new Date().toLocaleTimeString();
        const alertObj = { title, severity, meta, timestamp, id: `AL-${Math.floor(Math.random()*1000)}` };
        
        alerts.unshift(alertObj);
        
        // Update Feed
        updateFeedUI();
        // Update Table
        updateTableUI();
        
        if (severity === 'critical') {
            criticalCount++;
            alertCount.textContent = criticalCount;
            notifCount.textContent = parseInt(notifCount.textContent) + 1;
            if (isCritical) triggerIncidentModal(alertObj);
        }
    }

    function updateFeedUI() {
        if (threatFeed.querySelector('.empty-state')) threatFeed.innerHTML = '';
        
        threatFeed.innerHTML = alerts.slice(0, 5).map(a => `
            <div class="feed-item ${a.severity}">
                <div class="header">
                    <span class="title">${a.title}</span>
                    <span class="time">${a.timestamp}</span>
                </div>
                <div class="meta">${a.meta}</div>
            </div>
        `).join('');
    }

    function updateTableUI() {
        const searchTerm = globalSearch.value.toLowerCase();
        const filtered = alerts.filter(a => 
            a.title.toLowerCase().includes(searchTerm) || 
            a.meta.toLowerCase().includes(searchTerm)
        );

        alertsTableBody.innerHTML = filtered.map(a => `
            <tr>
                <td>${a.timestamp}</td>
                <td><span class="severity-badge ${a.severity}">${a.severity}</span></td>
                <td>10.0.92.1</td>
                <td>${a.title}</td>
                <td><span class="tag">T1071</span></td>
                <td><span class="status healthy">Detected</span></td>
            </tr>
        `).join('');
    }

    // Modal Trigger
    function triggerIncidentModal(alert) {
        document.getElementById('modal-narrative').textContent = "Multi-agent correlation confirmed high-confidence intrusion on the SWIFT Gateway.";
        document.getElementById('modal-source').textContent = "WS-SWIFT-092 (10.0.92.1)";
        document.getElementById('modal-details').textContent = JSON.stringify({
            "ja3": "771,4866-4865-4867,43-10-51-13",
            "protocol": "TLS 1.3",
            "db_ops": 400,
            "target": "Customer_PII",
            "risk_score": 98.4
        }, null, 4);
        
        const mitre = document.getElementById('modal-mitre');
        mitre.innerHTML = `
            <span class="tag">T1071.001</span>
            <span class="tag">T1078</span>
            <span class="tag">T1021</span>
        `;
        
        modal.style.display = 'flex';
    }

    // --- Event Handlers ---

    btnClearLogs.addEventListener('click', () => {
        alerts = [];
        criticalCount = 0;
        alertCount.textContent = 0;
        threatFeed.innerHTML = '<div class="empty-state">Logs cleared. Monitoring...</div>';
        updateTableUI();
    });

    btnAcknowledge.addEventListener('click', () => {
        modal.style.display = 'none';
        notifCount.textContent = 0;
    });

    btnIsolate.addEventListener('click', () => {
        btnIsolate.innerHTML = '<i class="fas fa-spinner fa-spin"></i> ISOLATING...';
        btnIsolate.disabled = true;
        
        setTimeout(() => {
            btnIsolate.innerHTML = '<i class="fas fa-check"></i> ISOLATED';
            btnIsolate.style.background = '#00ff88';
            createAlert("QUARANTINE SUCCESS", "warning", "ACL policy deployed to SWIFT Gateway Switch.");
            setTimeout(() => {
                modal.style.display = 'none';
                btnIsolate.innerHTML = 'ISOLATE ENDPOINT';
                btnIsolate.disabled = false;
                btnIsolate.style.background = '';
            }, 1500);
        }, 2000);
    });

    globalSearch.addEventListener('input', updateTableUI);
    
    mlRange.addEventListener('input', () => {
        mlVal.textContent = mlRange.value + '%';
    });

    closeModal.addEventListener('click', () => modal.style.display = 'none');

    // --- Real-time Simulation ---
    
    // Packet counter
    setInterval(() => {
        packets += Math.floor(Math.random() * 50);
        packetCount.textContent = (packets / 1000000).toFixed(2) + 'M';
    }, 1000);

    // Initial Scenario Trigger
    setTimeout(() => {
        createAlert("JA3 C2 Match", "critical", "Cobalt Strike activity on WS-SWIFT-092", true);
        setTimeout(() => {
            createAlert("Database Spike", "critical", "400 queries/min on Customer_PII", false);
        }, 3000);
    }, 4000);

    // Background noise
    setInterval(() => {
        if (Math.random() > 0.85) {
            createAlert("Normal Batch Job", "warning", "ATM reconciliation sync started");
        }
    }, 10000);
});
