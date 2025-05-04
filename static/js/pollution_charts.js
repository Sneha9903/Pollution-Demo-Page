/**
 * Pollution Charts JavaScript
 * Handles visualization of pollution data
 */

/**
 * Update the AQI category display based on AQI value
 * @param {number} aqi - Air Quality Index value
 */
function updateAQICategory(aqi) {
    const aqiCategoryElement = document.getElementById('aqiCategory');
    let category, color, icon;
    
    if (aqi === null || aqi === undefined) {
        category = 'Unknown';
        color = 'secondary';
        icon = 'question-circle';
    } else if (aqi <= 50) {
        category = 'Good';
        color = 'success';
        icon = 'check-circle';
    } else if (aqi <= 100) {
        category = 'Moderate';
        color = 'info';
        icon = 'info-circle';
    } else if (aqi <= 150) {
        category = 'Unhealthy for Sensitive Groups';
        color = 'warning';
        icon = 'exclamation-circle';
    } else if (aqi <= 200) {
        category = 'Unhealthy';
        color = 'danger';
        icon = 'times-circle';
    } else if (aqi <= 300) {
        category = 'Very Unhealthy';
        color = 'dark';
        icon = 'skull';
    } else {
        category = 'Hazardous';
        color = 'dark';
        icon = 'biohazard';
    }
    
    // Also update the AQI value element color
    const aqiValueElement = document.getElementById('aqiValue');
    if (aqiValueElement) {
        aqiValueElement.className = `display-4 text-${color}`;
    }
    
    // Update the category element
    if (aqiCategoryElement) {
        aqiCategoryElement.innerHTML = `
            <h5 class="text-${color}">
                <i class="fas fa-${icon}"></i> ${category}
            </h5>
        `;
    }
    
    // Update the gauge color
    const aqiGauge = document.getElementById('aqiGauge');
    if (aqiGauge) {
        // Remove any existing color classes
        aqiGauge.classList.remove('bg-success', 'bg-info', 'bg-warning', 'bg-danger', 'bg-dark', 'bg-secondary');
        // Add the new color class
        aqiGauge.classList.add(`bg-${color}`);
    }
}

/**
 * Initialize the pollutants chart
 * @param {Object} data - Pollution data with pollutant values
 */
function initializePollutantsChart(data) {
    const ctx = document.getElementById('pollutantsChart').getContext('2d');
    
    // Filter out null values
    const labels = [];
    const values = [];
    const colors = [];
    
    if (data.pm25) {
        labels.push('PM2.5');
        values.push(data.pm25);
        colors.push('rgba(255, 99, 132, 0.7)');
    }
    
    if (data.pm10) {
        labels.push('PM10');
        values.push(data.pm10);
        colors.push('rgba(54, 162, 235, 0.7)');
    }
    
    if (data.o3) {
        labels.push('O₃');
        values.push(data.o3);
        colors.push('rgba(255, 206, 86, 0.7)');
    }
    
    if (data.no2) {
        labels.push('NO₂');
        values.push(data.no2);
        colors.push('rgba(75, 192, 192, 0.7)');
    }
    
    if (data.so2) {
        labels.push('SO₂');
        values.push(data.so2);
        colors.push('rgba(153, 102, 255, 0.7)');
    }
    
    if (data.co) {
        labels.push('CO');
        values.push(data.co);
        colors.push('rgba(255, 159, 64, 0.7)');
    }
    
    if (labels.length === 0) {
        // No data available
        document.getElementById('pollutantsChart').parentNode.innerHTML = `
            <div class="alert alert-info">
                <i class="fas fa-info-circle"></i> No pollutant data available for this location.
            </div>
        `;
        return;
    }
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Pollutant Levels',
                data: values,
                backgroundColor: colors,
                borderColor: colors.map(color => color.replace('0.7', '1')),
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: 'Concentration'
                    }
                }
            },
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const label = context.dataset.label || '';
                            const value = context.raw;
                            let unit = '';
                            
                            // Assign appropriate units based on pollutant
                            switch (context.label) {
                                case 'PM2.5':
                                case 'PM10':
                                    unit = 'µg/m³';
                                    break;
                                case 'O₃':
                                case 'NO₂':
                                case 'SO₂':
                                    unit = 'ppb';
                                    break;
                                case 'CO':
                                    unit = 'ppm';
                                    break;
                                default:
                                    unit = '';
                            }
                            
                            return `${label}: ${value} ${unit}`;
                        }
                    }
                }
            }
        }
    });
}

/**
 * Initialize the water quality chart (if data available)
 * @param {number} waterQuality - Water quality index
 */
function initializeWaterQualityChart(waterQuality) {
    if (!waterQuality) return;
    
    const ctx = document.getElementById('waterQualityChart').getContext('2d');
    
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
 * Initialize the noise level chart (if data available)
 * @param {number} noiseLevel - Noise level in decibels
 */
function initializeNoiseLevelChart(noiseLevel) {
    if (!noiseLevel) return;
    
    const ctx = document.getElementById('noiseLevelChart').getContext('2d');
    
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
