/**
 * MindGuard - Chart Visualization Functions
 * Professional Mental Health Analytics Dashboard
 */

// Chart.js default configurations
Chart.defaults.responsive = true;
Chart.defaults.maintainAspectRatio = false;
Chart.defaults.font.family = 'Segoe UI, Tahoma, Geneva, Verdana, sans-serif';
Chart.defaults.font.size = 12;
Chart.defaults.color = '#6c757d';

// Color palette for consistent theming
const CHART_COLORS = {
    primary: '#2c5aa0',
    primaryLight: '#e8f0ff',
    accent: '#4CAF50',
    success: '#28a745',
    info: '#17a2b8',
    warning: '#ffc107',
    danger: '#dc3545',
    secondary: '#6c757d',
    light: '#f8f9fa',
    dark: '#343a40'
};

// Emotion-specific colors
const EMOTION_COLORS = {
    joy: '#ffc107',
    sadness: '#6f42c1',
    anger: '#dc3545',
    fear: '#fd7e14',
    disgust: '#6c757d',
    surprise: '#20c997',
    neutral: '#e9ecef'
};

// Risk level colors
const RISK_COLORS = {
    minimal: '#28a745',
    low: '#28a745',
    moderate: '#17a2b8',
    high: '#ffc107',
    crisis: '#dc3545'
};

/**
 * Initialize all charts on page load
 */
document.addEventListener('DOMContentLoaded', function() {
    initializeAllCharts();
});

/**
 * Initialize all charts based on available canvas elements
 */
function initializeAllCharts() {
    // Dashboard charts
    if (document.getElementById('riskDistributionChart')) {
        initializeRiskDistributionChart();
    }
    
    if (document.getElementById('emotionChart')) {
        initializeEmotionChart();
    }
    
    if (document.getElementById('emotionDistributionChart')) {
        initializeEmotionDistributionChart();
    }
    
    if (document.getElementById('weeklyTrendChart')) {
        initializeWeeklyTrendChart();
    }
    
    // Analysis-specific charts
    if (document.getElementById('analysisEmotionChart')) {
        initializeAnalysisEmotionChart();
    }
    
    if (document.getElementById('depressionScoreChart')) {
        initializeDepressionScoreChart();
    }
    
    console.log('Charts initialized');
}

/**
 * Risk Distribution Pie/Doughnut Chart
 */
function initializeRiskDistributionChart() {
    const ctx = document.getElementById('riskDistributionChart').getContext('2d');
    
    // Get data from page or use default
    const riskData = getRiskDistributionData();
    
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: riskData.labels,
            datasets: [{
                data: riskData.data,
                backgroundColor: riskData.labels.map(label => 
                    RISK_COLORS[label.toLowerCase()] || CHART_COLORS.secondary
                ),
                borderWidth: 2,
                borderColor: '#ffffff',
                hoverBorderWidth: 3,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 20,
                        usePointStyle: true,
                        font: {
                            size: 13
                        }
                    }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const label = context.label || '';
                            const value = context.parsed;
                            const total = context.dataset.data.reduce((a, b) => a + b, 0);
                            const percentage = total > 0 ? ((value / total) * 100).toFixed(1) : 0;
                            return `${label}: ${value} (${percentage}%)`;
                        }
                    }
                }
            },
            cutout: '60%',
            animation: {
                animateScale: true,
                animateRotate: true
            }
        }
    });
}

/**
 * Emotion Distribution Bar Chart
 */
function initializeEmotionChart() {
    const ctx = document.getElementById('emotionChart').getContext('2d');
    
    // Get data from page or use default
    const emotionData = getEmotionDistributionData();
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: emotionData.labels,
            datasets: [{
                label: 'Count',
                data: emotionData.data,
                backgroundColor: emotionData.labels.map(label => 
                    EMOTION_COLORS[label.toLowerCase()] || CHART_COLORS.secondary
                ),
                borderColor: emotionData.labels.map(label => 
                    EMOTION_COLORS[label.toLowerCase()] || CHART_COLORS.secondary
                ),
                borderWidth: 1,
                borderRadius: 4,
                borderSkipped: false,
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        title: function(context) {
                            return context[0].label + ' Emotion';
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    },
                    grid: {
                        color: 'rgba(0,0,0,0.1)'
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            },
            animation: {
                duration: 1000,
                easing: 'easeOutQuart'
            }
        }
    });
}

/**
 * Emotion Distribution for Reports Page
 */
function initializeEmotionDistributionChart() {
    const ctx = document.getElementById('emotionDistributionChart').getContext('2d');
    
    // Get data from page or use default
    const emotionData = getEmotionDistributionData();
    
    new Chart(ctx, {
        type: 'horizontalBar',
        data: {
            labels: emotionData.labels,
            datasets: [{
                label: 'Occurrences',
                data: emotionData.data,
                backgroundColor: emotionData.labels.map(label => 
                    EMOTION_COLORS[label.toLowerCase()] + '80'
                ),
                borderColor: emotionData.labels.map(label => 
                    EMOTION_COLORS[label.toLowerCase()]
                ),
                borderWidth: 2
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                x: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    }
                }
            }
        }
    });
}

/**
 * Weekly Trend Line Chart
 */
function initializeWeeklyTrendChart() {
    const ctx = document.getElementById('weeklyTrendChart').getContext('2d');
    
    // Get data from page or use default
    const trendData = getWeeklyTrendData();
    
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: trendData.labels,
            datasets: [{
                label: 'Daily Analyses',
                data: trendData.data,
                borderColor: CHART_COLORS.primary,
                backgroundColor: CHART_COLORS.primary + '20',
                borderWidth: 3,
                fill: true,
                tension: 0.4,
                pointBackgroundColor: CHART_COLORS.primary,
                pointBorderColor: '#ffffff',
                pointBorderWidth: 2,
                pointRadius: 5,
                pointHoverRadius: 7
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    mode: 'index',
                    intersect: false,
                    callbacks: {
                        title: function(context) {
                            return 'Date: ' + context[0].label;
                        },
                        label: function(context) {
                            return 'Analyses: ' + context.parsed.y;
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    },
                    grid: {
                        color: 'rgba(0,0,0,0.1)'
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            },
            interaction: {
                mode: 'nearest',
                axis: 'x',
                intersect: false
            },
            animation: {
                duration: 1500,
                easing: 'easeInOutQuart'
            }
        }
    });
}

/**
 * Analysis Emotion Radar Chart
 */
function initializeAnalysisEmotionChart() {
    const ctx = document.getElementById('analysisEmotionChart').getContext('2d');
    
    // Get emotion data for specific analysis
    const emotionScores = getAnalysisEmotionData();
    
    new Chart(ctx, {
        type: 'radar',
        data: {
            labels: Object.keys(emotionScores),
            datasets: [{
                label: 'Emotion Scores',
                data: Object.values(emotionScores),
                backgroundColor: CHART_COLORS.primary + '30',
                borderColor: CHART_COLORS.primary,
                borderWidth: 2,
                pointBackgroundColor: CHART_COLORS.primary,
                pointBorderColor: '#ffffff',
                pointBorderWidth: 2,
                pointRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                r: {
                    beginAtZero: true,
                    max: 1,
                    ticks: {
                        stepSize: 0.2,
                        callback: function(value) {
                            return (value * 100).toFixed(0) + '%';
                        }
                    },
                    grid: {
                        color: 'rgba(0,0,0,0.1)'
                    },
                    angleLines: {
                        color: 'rgba(0,0,0,0.1)'
                    }
                }
            }
        }
    });
}

/**
 * Depression Score Gauge Chart
 */
function initializeDepressionScoreChart() {
    const ctx = document.getElementById('depressionScoreChart').getContext('2d');
    
    // Get depression score
    const score = getDepressionScore();
    const percentage = score * 100;
    
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            datasets: [{
                data: [percentage, 100 - percentage],
                backgroundColor: [
                    getScoreColor(score),
                    '#e9ecef'
                ],
                borderWidth: 0,
                cutout: '75%'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    enabled: false
                }
            },
            rotation: -90,
            circumference: 180
        },
        plugins: [{
            id: 'gaugeText',
            beforeDraw: function(chart) {
                const ctx = chart.ctx;
                const centerX = chart.width / 2;
                const centerY = chart.height / 2;
                
                ctx.save();
                ctx.textAlign = 'center';
                ctx.textBaseline = 'middle';
                ctx.font = 'bold 24px Arial';
                ctx.fillStyle = getScoreColor(score);
                ctx.fillText(percentage.toFixed(1) + '%', centerX, centerY - 10);
                
                ctx.font = '14px Arial';
                ctx.fillStyle = '#6c757d';
                ctx.fillText('Depression Score', centerX, centerY + 15);
                ctx.restore();
            }
        }]
    });
}

/**
 * Data Retrieval Functions
 */

/**
 * Get risk distribution data from page or default
 */
function getRiskDistributionData() {
    const dataElement = document.querySelector('[data-risk-distribution]');
    
    if (dataElement) {
        try {
            const data = JSON.parse(dataElement.dataset.riskDistribution);
            return {
                labels: Object.keys(data).map(key => key.charAt(0).toUpperCase() + key.slice(1)),
                data: Object.values(data)
            };
        } catch (error) {
            console.warn('Error parsing risk distribution data:', error);
        }
    }
    
    // Default data
    return {
        labels: ['Low', 'Moderate', 'High', 'Crisis'],
        data: [5, 3, 1, 0]
    };
}

/**
 * Get emotion distribution data from page or default
 */
function getEmotionDistributionData() {
    const dataElement = document.querySelector('[data-emotion-distribution]');
    
    if (dataElement) {
        try {
            const data = JSON.parse(dataElement.dataset.emotionDistribution);
            return {
                labels: Object.keys(data).map(key => key.charAt(0).toUpperCase() + key.slice(1)),
                data: Object.values(data)
            };
        } catch (error) {
            console.warn('Error parsing emotion distribution data:', error);
        }
    }
    
    // Default data
    return {
        labels: ['Joy', 'Sadness', 'Anger', 'Fear', 'Disgust', 'Surprise'],
        data: [3, 2, 1, 1, 0, 1]
    };
}

/**
 * Get weekly trend data from page or default
 */
function getWeeklyTrendData() {
    const dataElement = document.querySelector('[data-weekly-trend]');
    
    if (dataElement) {
        try {
            const data = JSON.parse(dataElement.dataset.weeklyTrend);
            return {
                labels: Object.keys(data),
                data: Object.values(data)
            };
        } catch (error) {
            console.warn('Error parsing weekly trend data:', error);
        }
    }
    
    // Default data - last 7 days
    const labels = [];
    const data = [];
    for (let i = 6; i >= 0; i--) {
        const date = new Date();
        date.setDate(date.getDate() - i);
        labels.push(date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' }));
        data.push(Math.floor(Math.random() * 5));
    }
    
    return { labels, data };
}

/**
 * Get analysis emotion data
 */
function getAnalysisEmotionData() {
    const dataElement = document.querySelector('[data-analysis-emotions]');
    
    if (dataElement) {
        try {
            return JSON.parse(dataElement.dataset.analysisEmotions);
        } catch (error) {
            console.warn('Error parsing analysis emotion data:', error);
        }
    }
    
    // Default data
    return {
        joy: 0.1,
        sadness: 0.6,
        anger: 0.2,
        fear: 0.3,
        disgust: 0.1,
        surprise: 0.1
    };
}

/**
 * Get depression score
 */
function getDepressionScore() {
    const dataElement = document.querySelector('[data-depression-score]');
    
    if (dataElement) {
        const score = parseFloat(dataElement.dataset.depressionScore);
        return isNaN(score) ? 0 : score;
    }
    
    return 0.45; // Default score
}

/**
 * Utility Functions
 */

/**
 * Get color based on depression score
 */
function getScoreColor(score) {
    if (score >= 0.8) return CHART_COLORS.danger;
    if (score >= 0.6) return CHART_COLORS.warning;
    if (score >= 0.4) return CHART_COLORS.info;
    return CHART_COLORS.success;
}

/**
 * Create gradient for charts
 */
function createGradient(ctx, color1, color2) {
    const gradient = ctx.createLinearGradient(0, 0, 0, 400);
    gradient.addColorStop(0, color1);
    gradient.addColorStop(1, color2);
    return gradient;
}

/**
 * Format chart tooltips
 */
function formatTooltip(tooltipItem) {
    const label = tooltipItem.label || '';
    const value = tooltipItem.parsed.y !== undefined ? tooltipItem.parsed.y : tooltipItem.parsed;
    
    if (typeof value === 'number') {
        if (value < 1) {
            return `${label}: ${(value * 100).toFixed(1)}%`;
        }
        return `${label}: ${value.toLocaleString()}`;
    }
    
    return `${label}: ${value}`;
}

/**
 * Resize all charts when window resizes
 */
window.addEventListener('resize', function() {
    Chart.helpers.each(Chart.instances, function(instance) {
        instance.resize();
    });
});

/**
 * Update chart data dynamically
 */
function updateChartData(chartId, newData) {
    const chart = Chart.getChart(chartId);
    
    if (chart) {
        if (newData.labels) {
            chart.data.labels = newData.labels;
        }
        
        if (newData.datasets) {
            chart.data.datasets = newData.datasets;
        } else if (newData.data) {
            chart.data.datasets[0].data = newData.data;
        }
        
        chart.update('active');
    }
}

/**
 * Destroy chart by ID
 */
function destroyChart(chartId) {
    const chart = Chart.getChart(chartId);
    if (chart) {
        chart.destroy();
    }
}

/**
 * Export chart as image
 */
function exportChart(chartId, filename = 'chart.png') {
    const chart = Chart.getChart(chartId);
    
    if (chart) {
        const url = chart.toBase64Image();
        const link = document.createElement('a');
        link.download = filename;
        link.href = url;
        link.click();
    }
}

// Global chart utilities
window.MindGuardCharts = {
    updateChartData,
    destroyChart,
    exportChart,
    CHART_COLORS,
    EMOTION_COLORS,
    RISK_COLORS
};
