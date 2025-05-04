/**
 * Pollution Charts JavaScript
 * Handles visualization of pollution data for water, soil, noise, light, and plastic pollution
 */

/**
 * Display Water Quality Index with color coding
 * @param {number} waterQuality - Water quality index value (0-100)
 */
function displayWaterQualityGauge(waterQuality) {
    if (!waterQuality) return;
    
    const waterQualityGauge = document.getElementById('waterQualityGauge');
    const waterQualityValue = document.getElementById('waterQualityValue');
    const waterQualityCategory = document.getElementById('waterQualityCategory');
    
    let category, color, icon;
    
    if (waterQuality >= 80) {
        category = 'Excellent';
        color = 'success';
        icon = 'check-circle';
    } else if (waterQuality >= 60) {
        category = 'Good';
        color = 'info';
        icon = 'info-circle';
    } else if (waterQuality >= 40) {
        category = 'Fair';
        color = 'warning';
        icon = 'exclamation-circle';
    } else if (waterQuality >= 20) {
        category = 'Poor';
        color = 'danger';
        icon = 'times-circle';
    } else {
        category = 'Very Poor';
        color = 'dark';
        icon = 'skull';
    }
    
    // Update the value element color
    if (waterQualityValue) {
        waterQualityValue.className = `display-4 text-${color}`;
    }
    
    // Update the category element
    if (waterQualityCategory) {
        waterQualityCategory.innerHTML = `
            <span class="badge text-bg-${color}"><i class="fas fa-${icon}"></i> ${category}</span>
            <span class="badge text-bg-primary">Water Quality Index</span>
        `;
    }
    
    // Update the gauge color
    if (waterQualityGauge) {
        // Remove any existing color classes
        waterQualityGauge.classList.remove('bg-success', 'bg-info', 'bg-warning', 'bg-danger', 'bg-dark');
        // Add the new color class
        waterQualityGauge.classList.add(`bg-${color}`);
    }
}

/**
 * Initialize the water quality chart (if data available)
 * @param {number} waterQuality - Water quality index
 */
function initializeWaterQualityChart(waterQuality) {
    if (!waterQuality) return;
    
    // First update the gauge
    displayWaterQualityGauge(waterQuality);
    
    // If there's a canvas for the chart, initialize it
    const chartElement = document.getElementById('waterQualityChart');
    if (!chartElement) return;
    
    const ctx = chartElement.getContext('2d');
    
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Good', 'Poor'],
            datasets: [{
                data: [waterQuality, 100 - waterQuality],
                backgroundColor: [
                    'rgba(75, 192, 192, 0.7)',
                    'rgba(201, 203, 207, 0.3)'
                ],
                borderColor: [
                    'rgba(75, 192, 192, 1)',
                    'rgba(201, 203, 207, 0.5)'
                ],
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: 'bottom'
                },
                title: {
                    display: true,
                    text: 'Water Quality Index'
                }
            }
        }
    });
}

/**
 * Display noise level with color coding
 * @param {number} noiseLevel - Noise level in decibels
 */
function displayNoiseLevelGauge(noiseLevel) {
    if (!noiseLevel) return;
    
    const noiseLevelGauge = document.getElementById('noiseLevelGauge');
    const noiseLevelDisplay = document.getElementById('noiseLevelDisplay');
    
    let category, color, icon;
    
    if (noiseLevel <= 40) {
        category = 'Quiet';
        color = 'success';
        icon = 'volume-down';
    } else if (noiseLevel <= 55) {
        category = 'Moderate';
        color = 'info';
        icon = 'volume';
    } else if (noiseLevel <= 70) {
        category = 'Noisy';
        color = 'warning';
        icon = 'volume-up';
    } else if (noiseLevel <= 85) {
        category = 'Very Noisy';
        color = 'danger';
        icon = 'exclamation-circle';
    } else {
        category = 'Harmful';
        color = 'dark';
        icon = 'skull';
    }
    
    // Update the value element color
    if (noiseLevelDisplay) {
        noiseLevelDisplay.className = `display-4 text-${color}`;
    }
    
    // Update the gauge color
    if (noiseLevelGauge) {
        // Remove any existing color classes
        noiseLevelGauge.classList.remove('bg-success', 'bg-info', 'bg-warning', 'bg-danger', 'bg-dark');
        // Add the new color class
        noiseLevelGauge.classList.add(`bg-${color}`);
    }
}

/**
 * Initialize the noise level chart (if data available)
 * @param {number} noiseLevel - Noise level in decibels
 */
function initializeNoiseLevelChart(noiseLevel) {
    if (!noiseLevel) return;
    
    // First update the gauge
    displayNoiseLevelGauge(noiseLevel);
    
    // If there's a canvas element, create the chart
    const chartElement = document.getElementById('noiseLevelChart');
    if (!chartElement) return;
    
    const ctx = chartElement.getContext('2d');
    
    const data = {
        labels: ['Very Low', 'Low', 'Moderate', 'High', 'Very High'],
        datasets: [{
            label: 'Noise Threshold',
            data: [30, 50, 70, 85, 100],
            borderColor: 'rgba(54, 162, 235, 0.2)',
            backgroundColor: 'rgba(54, 162, 235, 0.2)',
            pointBackgroundColor: 'rgba(54, 162, 235, 1)',
            pointBorderColor: '#fff',
            pointHoverBackgroundColor: '#fff',
            pointHoverBorderColor: 'rgba(54, 162, 235, 1)',
            fill: false,
            tension: 0.4
        }, {
            label: 'Current Level',
            data: [null, null, null, null, null],
            borderColor: 'rgba(255, 99, 132, 1)',
            backgroundColor: 'rgba(255, 99, 132, 0.2)',
            pointBackgroundColor: 'rgba(255, 99, 132, 1)',
            pointBorderColor: '#fff',
            pointHoverBackgroundColor: '#fff',
            pointHoverBorderColor: 'rgba(255, 99, 132, 1)',
            fill: false,
            tension: 0
        }]
    };
    
    // Add the current noise level at the appropriate position
    if (noiseLevel <= 30) {
        data.datasets[1].data[0] = noiseLevel;
    } else if (noiseLevel <= 50) {
        data.datasets[1].data[1] = noiseLevel;
    } else if (noiseLevel <= 70) {
        data.datasets[1].data[2] = noiseLevel;
    } else if (noiseLevel <= 85) {
        data.datasets[1].data[3] = noiseLevel;
    } else {
        data.datasets[1].data[4] = noiseLevel;
    }
    
    new Chart(ctx, {
        type: 'line',
        data: data,
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true,
                    max: 120,
                    title: {
                        display: true,
                        text: 'Decibels (dB)'
                    }
                }
            },
            plugins: {
                legend: {
                    position: 'bottom'
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const label = context.dataset.label || '';
                            if (context.raw === null) {
                                return null;
                            }
                            return `${label}: ${context.raw} dB`;
                        }
                    }
                }
            }
        }
    });
}

/**
 * Initialize soil pollution radar chart
 */
function initializeSoilPollutionChart(soilData) {
    const ctx = document.getElementById('soilPollutantsChart');
    if (!ctx) return;
    
    new Chart(ctx.getContext('2d'), {
        type: 'radar',
        data: {
            labels: ['Contamination', 'Heavy Metals', 'Pesticides', 'pH Balance'],
            datasets: [{
                label: 'Soil Quality Parameters',
                data: [
                    soilData.soil_contamination || 0,
                    soilData.heavy_metals || 0,
                    soilData.pesticides || 0,
                    soilData.soil_ph || 0
                ],
                backgroundColor: 'rgba(153, 102, 51, 0.2)',
                borderColor: 'rgba(153, 102, 51, 1)',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            scales: {
                r: {
                    beginAtZero: true,
                    max: 10
                }
            }
        }
    });
}

/**
 * Initialize light pollution bar chart
 */
function initializeLightPollutionChart(lightData) {
    const ctx = document.getElementById('lightPollutionChart');
    if (!ctx) return;
    
    new Chart(ctx.getContext('2d'), {
        type: 'bar',
        data: {
            labels: ['Light Pollution Index', 'Sky Glow', 'Artificial Brightness'],
            datasets: [{
                label: 'Light Pollution Parameters',
                data: [
                    lightData.light_pollution || 0,
                    lightData.sky_glow || 0,
                    lightData.artificial_brightness || 0
                ],
                backgroundColor: [
                    'rgba(255, 206, 86, 0.5)',
                    'rgba(255, 159, 64, 0.5)',
                    'rgba(255, 99, 132, 0.5)'
                ],
                borderColor: [
                    'rgba(255, 206, 86, 1)',
                    'rgba(255, 159, 64, 1)',
                    'rgba(255, 99, 132, 1)'
                ],
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}

/**
 * Initialize plastic pollution pie chart
 */
function initializePlasticPollutionChart(plasticData) {
    const ctx = document.getElementById('plasticPollutionChart');
    if (!ctx) return;
    
    new Chart(ctx.getContext('2d'), {
        type: 'pie',
        data: {
            labels: ['Plastic Pollution Index', 'Plastic Waste', 'Microplastics'],
            datasets: [{
                data: [
                    plasticData.plastic_pollution || 0,
                    plasticData.plastic_waste || 0,
                    (plasticData.microplastics || 0) * 10 // Scale up for better visualization
                ],
                backgroundColor: [
                    'rgba(54, 162, 235, 0.5)',
                    'rgba(75, 192, 192, 0.5)',
                    'rgba(153, 102, 255, 0.5)'
                ],
                borderColor: [
                    'rgba(54, 162, 235, 1)',
                    'rgba(75, 192, 192, 1)',
                    'rgba(153, 102, 255, 1)'
                ],
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
        }
    });
}
