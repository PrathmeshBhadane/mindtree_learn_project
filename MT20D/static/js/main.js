/**
 * MindGuard - Main JavaScript Functionality
 * Professional Mental Health Application
 */

// Global variables
let currentSession = null;
let analysisInProgress = false;

// Initialize application when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

/**
 * Initialize the application
 */
function initializeApp() {
    console.log('MindGuard Application Initializing...');
    
    // Initialize components
    initializeNavigation();
    initializeAlerts();
    initializeModals();
    initializeFormValidation();
    initializeAccessibility();
    
    // Initialize page-specific functionality
    const currentPage = getCurrentPage();
    switch(currentPage) {
        case 'index':
            initializeHomePage();
            break;
        case 'dashboard':
            initializeDashboard();
            break;
        case 'analyze':
            initializeAnalysisPage();
            break;
        case 'reports':
            initializeReportsPage();
            break;
        case 'crisis':
            initializeCrisisPage();
            break;
    }
    
    console.log('MindGuard Application Initialized');
}

/**
 * Get current page identifier
 */
function getCurrentPage() {
    const path = window.location.pathname;
    if (path === '/' || path === '/index') return 'index';
    if (path.includes('/dashboard')) return 'dashboard';
    if (path.includes('/analyze')) return 'analyze';
    if (path.includes('/reports')) return 'reports';
    if (path.includes('/crisis')) return 'crisis';
    return 'unknown';
}

/**
 * Initialize navigation functionality
 */
function initializeNavigation() {
    // Highlight active navigation items
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.navbar-nav .nav-link');
    
    navLinks.forEach(link => {
        const href = link.getAttribute('href');
        if (href && currentPath.includes(href) && href !== '/') {
            link.classList.add('active');
        }
    });
    
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

/**
 * Initialize alert functionality
 */
function initializeAlerts() {
    // Auto-dismiss success alerts after 5 seconds
    document.querySelectorAll('.alert-success').forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
    
    // Add animation to alerts
    document.querySelectorAll('.alert').forEach(alert => {
        alert.classList.add('fade-in');
    });
}

/**
 * Initialize modal functionality
 */
function initializeModals() {
    // Handle modal events
    document.querySelectorAll('.modal').forEach(modal => {
        modal.addEventListener('show.bs.modal', function (event) {
            // Focus management for accessibility
            setTimeout(() => {
                const firstInput = modal.querySelector('input, textarea, select, button');
                if (firstInput) {
                    firstInput.focus();
                }
            }, 150);
        });
        
        modal.addEventListener('hidden.bs.modal', function (event) {
            // Clear modal content when closed
            const modalBody = modal.querySelector('.modal-body');
            if (modalBody && modalBody.id.includes('Dynamic')) {
                modalBody.innerHTML = '';
            }
        });
    });
}

/**
 * Initialize form validation
 */
function initializeFormValidation() {
    // Custom form validation
    const forms = document.querySelectorAll('.needs-validation');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
    
    // Real-time validation for text inputs
    document.querySelectorAll('input[type="text"], textarea').forEach(input => {
        input.addEventListener('blur', function() {
            validateInput(this);
        });
    });
}

/**
 * Validate individual input
 */
function validateInput(input) {
    const value = input.value.trim();
    const minLength = input.getAttribute('minlength') || 0;
    const maxLength = input.getAttribute('maxlength') || Infinity;
    
    // Remove existing validation classes
    input.classList.remove('is-valid', 'is-invalid');
    
    if (input.hasAttribute('required') && !value) {
        input.classList.add('is-invalid');
        showInputError(input, 'This field is required');
        return false;
    }
    
    if (value.length < minLength) {
        input.classList.add('is-invalid');
        showInputError(input, `Minimum ${minLength} characters required`);
        return false;
    }
    
    if (value.length > maxLength) {
        input.classList.add('is-invalid');
        showInputError(input, `Maximum ${maxLength} characters allowed`);
        return false;
    }
    
    input.classList.add('is-valid');
    hideInputError(input);
    return true;
}

/**
 * Show input error message
 */
function showInputError(input, message) {
    let errorDiv = input.parentNode.querySelector('.invalid-feedback');
    if (!errorDiv) {
        errorDiv = document.createElement('div');
        errorDiv.className = 'invalid-feedback';
        input.parentNode.appendChild(errorDiv);
    }
    errorDiv.textContent = message;
}

/**
 * Hide input error message
 */
function hideInputError(input) {
    const errorDiv = input.parentNode.querySelector('.invalid-feedback');
    if (errorDiv) {
        errorDiv.textContent = '';
    }
}

/**
 * Initialize accessibility features
 */
function initializeAccessibility() {
    // Add skip link
    if (!document.querySelector('.skip-link')) {
        const skipLink = document.createElement('a');
        skipLink.href = '#main-content';
        skipLink.className = 'skip-link';
        skipLink.textContent = 'Skip to main content';
        document.body.insertBefore(skipLink, document.body.firstChild);
    }
    
    // Add ARIA labels to buttons without text
    document.querySelectorAll('button').forEach(button => {
        if (!button.textContent.trim() && !button.getAttribute('aria-label')) {
            const icon = button.querySelector('i');
            if (icon) {
                const iconClass = icon.className;
                let label = 'Button';
                
                if (iconClass.includes('fa-eye')) label = 'View details';
                else if (iconClass.includes('fa-edit')) label = 'Edit';
                else if (iconClass.includes('fa-trash')) label = 'Delete';
                else if (iconClass.includes('fa-download')) label = 'Download';
                else if (iconClass.includes('fa-close')) label = 'Close';
                
                button.setAttribute('aria-label', label);
            }
        }
    });
    
    // Enhance table accessibility
    document.querySelectorAll('table').forEach(table => {
        if (!table.getAttribute('role')) {
            table.setAttribute('role', 'table');
        }
        
        const caption = table.querySelector('caption');
        if (!caption) {
            const newCaption = document.createElement('caption');
            newCaption.className = 'visually-hidden';
            newCaption.textContent = 'Data table';
            table.insertBefore(newCaption, table.firstChild);
        }
    });
}

/**
 * Initialize home page functionality
 */
function initializeHomePage() {
    console.log('Initializing home page...');
    
    // Animate statistics
    animateCounters();
    
    // Initialize hero animations
    initializeHeroAnimations();
}

/**
 * Animate counter elements
 */
function animateCounters() {
    const counters = document.querySelectorAll('[data-count]');
    
    counters.forEach(counter => {
        const target = parseInt(counter.getAttribute('data-count'));
        const duration = 2000;
        const step = target / (duration / 16);
        let current = 0;
        
        const timer = setInterval(() => {
            current += step;
            if (current >= target) {
                current = target;
                clearInterval(timer);
            }
            counter.textContent = Math.floor(current).toLocaleString();
        }, 16);
    });
}

/**
 * Initialize hero section animations
 */
function initializeHeroAnimations() {
    const heroElements = document.querySelectorAll('.hero-section .fade-in');
    
    heroElements.forEach((element, index) => {
        setTimeout(() => {
            element.style.opacity = '1';
            element.style.transform = 'translateY(0)';
        }, index * 200);
    });
}

/**
 * Initialize dashboard functionality
 */
function initializeDashboard() {
    console.log('Initializing dashboard...');
    
    // Auto-refresh dashboard data
    setInterval(refreshDashboardData, 300000); // 5 minutes
    
    // Initialize real-time updates
    initializeRealTimeUpdates();
}

/**
 * Refresh dashboard data
 */
function refreshDashboardData() {
    console.log('Refreshing dashboard data...');
    
    fetch('/api/dashboard-stats')
        .then(response => response.json())
        .then(data => {
            updateDashboardStats(data);
        })
        .catch(error => {
            console.error('Error refreshing dashboard:', error);
        });
}

/**
 * Update dashboard statistics
 */
function updateDashboardStats(data) {
    // Update metric cards
    const totalAnalyses = document.querySelector('[data-metric="total-analyses"]');
    if (totalAnalyses && data.total_analyses !== undefined) {
        totalAnalyses.textContent = data.total_analyses.toLocaleString();
    }
    
    const highRisk = document.querySelector('[data-metric="high-risk"]');
    if (highRisk && data.risk_distribution) {
        const highRiskCount = (data.risk_distribution.high || 0) + (data.risk_distribution.crisis || 0);
        highRisk.textContent = highRiskCount.toLocaleString();
    }
    
    // Update last updated timestamp
    const lastUpdated = document.getElementById('last-updated');
    if (lastUpdated) {
        lastUpdated.textContent = new Date().toLocaleString();
    }
}

/**
 * Initialize real-time updates
 */
function initializeRealTimeUpdates() {
    // Placeholder for WebSocket or Server-Sent Events implementation
    console.log('Real-time updates initialized');
}

/**
 * Initialize analysis page functionality
 */
function initializeAnalysisPage() {
    console.log('Initializing analysis page...');
    
    const textArea = document.getElementById('text');
    const charCount = document.getElementById('charCount');
    const analyzeBtn = document.getElementById('analyzeBtn');
    
    if (textArea) {
        // Character counter
        textArea.addEventListener('input', function() {
            const count = this.value.length;
            if (charCount) {
                charCount.textContent = count;
                
                // Update styling based on character count
                if (count > 5000) {
                    charCount.className = 'fw-bold text-danger';
                    this.value = this.value.substring(0, 5000);
                    charCount.textContent = 5000;
                } else if (count > 4000) {
                    charCount.className = 'fw-bold text-warning';
                } else {
                    charCount.className = 'fw-bold text-primary';
                }
            }
            
            // Enable/disable analyze button
            if (analyzeBtn) {
                analyzeBtn.disabled = count < 10;
                if (count >= 10) {
                    analyzeBtn.classList.remove('btn-secondary');
                    analyzeBtn.classList.add('btn-primary');
                } else {
                    analyzeBtn.classList.remove('btn-primary');
                    analyzeBtn.classList.add('btn-secondary');
                }
            }
        });
        
        // Auto-save draft
        let saveTimeout;
        textArea.addEventListener('input', function() {
            clearTimeout(saveTimeout);
            saveTimeout = setTimeout(() => {
                saveDraft(this.value);
            }, 1000);
        });
        
        // Load saved draft
        loadDraft();
    }
    
    // Initialize form submission handling
    const analysisForm = document.getElementById('analysisForm');
    if (analysisForm) {
        analysisForm.addEventListener('submit', handleAnalysisSubmission);
    }
}

/**
 * Handle analysis form submission
 */
function handleAnalysisSubmission(event) {
    const submitBtn = event.target.querySelector('button[type="submit"]');
    
    if (submitBtn) {
        // Update button state
        const originalText = submitBtn.innerHTML;
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Analyzing...';
        submitBtn.disabled = true;
        
        analysisInProgress = true;
        
        // Show progress indicator
        showAnalysisProgress();
        
        // The form will submit normally, but we provide user feedback
        setTimeout(() => {
            if (analysisInProgress) {
                submitBtn.innerHTML = originalText;
                submitBtn.disabled = false;
                analysisInProgress = false;
            }
        }, 30000); // Timeout after 30 seconds
    }
}

/**
 * Show analysis progress
 */
function showAnalysisProgress() {
    const progressDiv = document.createElement('div');
    progressDiv.id = 'analysis-progress';
    progressDiv.className = 'alert alert-info mt-3';
    progressDiv.innerHTML = `
        <div class="d-flex align-items-center">
            <div class="spinner-border spinner-border-sm me-3" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
            <div>
                <strong>Analyzing your text...</strong><br>
                <small>This may take a few moments for comprehensive analysis.</small>
            </div>
        </div>
    `;
    
    const form = document.getElementById('analysisForm');
    if (form) {
        form.parentNode.insertBefore(progressDiv, form.nextSibling);
    }
}

/**
 * Save draft to localStorage
 */
function saveDraft(text) {
    try {
        localStorage.setItem('mindguard_draft', text);
        console.log('Draft saved');
    } catch (error) {
        console.warn('Could not save draft:', error);
    }
}

/**
 * Load draft from localStorage
 */
function loadDraft() {
    try {
        const draft = localStorage.getItem('mindguard_draft');
        if (draft) {
            const textArea = document.getElementById('text');
            if (textArea && !textArea.value) {
                textArea.value = draft;
                textArea.dispatchEvent(new Event('input'));
                
                // Show draft loaded message
                showNotification('Draft loaded', 'info', 3000);
            }
        }
    } catch (error) {
        console.warn('Could not load draft:', error);
    }
}

/**
 * Initialize reports page functionality
 */
function initializeReportsPage() {
    console.log('Initializing reports page...');
    
    // Initialize data tables
    initializeDataTables();
    
    // Initialize export functionality
    initializeExportFeatures();
}

/**
 * Initialize data tables
 */
function initializeDataTables() {
    // Add sorting functionality to tables
    const tables = document.querySelectorAll('table.sortable');
    
    tables.forEach(table => {
        const headers = table.querySelectorAll('th[data-sort]');
        
        headers.forEach(header => {
            header.style.cursor = 'pointer';
            header.addEventListener('click', function() {
                sortTable(table, this.dataset.sort);
            });
        });
    });
}

/**
 * Sort table by column
 */
function sortTable(table, column) {
    // Simple table sorting implementation
    const tbody = table.querySelector('tbody');
    const rows = Array.from(tbody.querySelectorAll('tr'));
    const columnIndex = Array.from(table.querySelectorAll('th')).findIndex(th => th.dataset.sort === column);
    
    if (columnIndex === -1) return;
    
    const sorted = rows.sort((a, b) => {
        const aValue = a.cells[columnIndex].textContent.trim();
        const bValue = b.cells[columnIndex].textContent.trim();
        
        // Try to parse as numbers
        const aNum = parseFloat(aValue);
        const bNum = parseFloat(bValue);
        
        if (!isNaN(aNum) && !isNaN(bNum)) {
            return aNum - bNum;
        }
        
        return aValue.localeCompare(bValue);
    });
    
    sorted.forEach(row => tbody.appendChild(row));
}

/**
 * Initialize export features
 */
function initializeExportFeatures() {
    const exportBtn = document.querySelector('[data-action="export"]');
    
    if (exportBtn) {
        exportBtn.addEventListener('click', handleExport);
    }
}

/**
 * Handle data export
 */
function handleExport() {
    showNotification('Export feature would generate CSV/PDF reports', 'info', 5000);
}

/**
 * Initialize crisis page functionality
 */
function initializeCrisisPage() {
    console.log('Initializing crisis page...');
    
    // Prevent accidental navigation away
    window.addEventListener('beforeunload', function(e) {
        const confirmationMessage = 'Are you sure you want to leave this crisis support page?';
        e.returnValue = confirmationMessage;
        return confirmationMessage;
    });
    
    // Track emergency contact usage
    trackEmergencyContacts();
    
    // Auto-scroll to top
    window.scrollTo(0, 0);
}

/**
 * Track emergency contact clicks
 */
function trackEmergencyContacts() {
    const emergencyLinks = document.querySelectorAll('a[href^="tel:"], a[href^="sms:"]');
    
    emergencyLinks.forEach(link => {
        link.addEventListener('click', function() {
            console.log('Emergency contact used:', this.href);
            
            // In a real implementation, you might send this to analytics
            // or update a database to track crisis intervention usage
        });
    });
}

/**
 * Utility Functions
 */

/**
 * Show notification toast
 */
function showNotification(message, type = 'info', duration = 5000) {
    const toast = document.createElement('div');
    toast.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    toast.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    toast.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(toast);
    
    // Auto-remove after duration
    setTimeout(() => {
        if (toast.parentNode) {
            const bsAlert = new bootstrap.Alert(toast);
            bsAlert.close();
        }
    }, duration);
}

/**
 * Format number with commas
 */
function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ',');
}

/**
 * Debounce function
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Throttle function
 */
function throttle(func, limit) {
    let inThrottle;
    return function() {
        const args = arguments;
        const context = this;
        if (!inThrottle) {
            func.apply(context, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

/**
 * Check if element is in viewport
 */
function isInViewport(element) {
    const rect = element.getBoundingClientRect();
    return (
        rect.top >= 0 &&
        rect.left >= 0 &&
        rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
        rect.right <= (window.innerWidth || document.documentElement.clientWidth)
    );
}

/**
 * Smooth scroll to element
 */
function scrollToElement(element, offset = 0) {
    const targetPosition = element.offsetTop - offset;
    
    window.scrollTo({
        top: targetPosition,
        behavior: 'smooth'
    });
}

/**
 * Copy text to clipboard
 */
async function copyToClipboard(text) {
    try {
        await navigator.clipboard.writeText(text);
        showNotification('Copied to clipboard', 'success', 2000);
    } catch (error) {
        console.error('Could not copy to clipboard:', error);
        showNotification('Could not copy to clipboard', 'error', 3000);
    }
}

/**
 * Global error handler
 */
window.addEventListener('error', function(event) {
    console.error('Global error:', event.error);
    
    // In a production environment, you might want to send this to a logging service
    // For now, we'll just log it and optionally show a user-friendly message
    
    if (event.error.name === 'ChunkLoadError') {
        showNotification('There was an issue loading resources. Please refresh the page.', 'warning', 10000);
    }
});

/**
 * Handle unhandled promise rejections
 */
window.addEventListener('unhandledrejection', function(event) {
    console.error('Unhandled promise rejection:', event.reason);
    
    // Prevent the default browser behavior
    event.preventDefault();
});

/**
 * Service Worker registration (for potential PWA features)
 */
if ('serviceWorker' in navigator) {
    window.addEventListener('load', function() {
        // Uncomment when implementing service worker
        // navigator.serviceWorker.register('/sw.js')
        //     .then(function(registration) {
        //         console.log('SW registered: ', registration);
        //     })
        //     .catch(function(registrationError) {
        //         console.log('SW registration failed: ', registrationError);
        //     });
    });
}

// Export functions for testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        formatNumber,
        debounce,
        throttle,
        isInViewport,
        copyToClipboard
    };
}
