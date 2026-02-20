/**
 * AI Career Guidance System
 * Main JavaScript File
 */

$(document).ready(function() {
    // Initialize tooltips and popovers
    initializeBootstrapComponents();
    
    // Smooth scrolling
    initializeSmoothScrolling();
    
    // Navbar scroll effect
    handleNavbarScroll();
    
    // Animate on scroll
    initializeScrollAnimations();
    
    // Form enhancements
    enhanceForms();
    
    // Initialize counter animations
    initializeCounters();
});

/**
 * Initialize Bootstrap components
 */
function initializeBootstrapComponents() {
    // Tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
}

/**
 * Smooth scrolling for anchor links
 */
function initializeSmoothScrolling() {
    $('a[href^="#"]').on('click', function(e) {
        var target = $(this.getAttribute('href'));
        
        if (target.length) {
            e.preventDefault();
            $('html, body').stop().animate({
                scrollTop: target.offset().top - 80
            }, 1000, 'easeInOutExpo');
        }
    });
}

/**
 * Handle navbar scroll effects
 */
function handleNavbarScroll() {
    $(window).on('scroll', function() {
        if ($(this).scrollTop() > 50) {
            $('.navbar').addClass('navbar-scrolled');
        } else {
            $('.navbar').removeClass('navbar-scrolled');
        }
    });
}

/**
 * Initialize scroll animations
 */
function initializeScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -100px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('animated');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    // Observe elements
    document.querySelectorAll('.animate-on-scroll').forEach(function(element) {
        observer.observe(element);
    });
}

/**
 * Form enhancements
 */
function enhanceForms() {
    // Character counter for textareas
    $('textarea').each(function() {
        const maxLength = $(this).attr('maxlength');
        if (maxLength) {
            const $counter = $('<small class="form-text text-muted char-counter"></small>');
            $(this).after($counter);
            
            $(this).on('input', function() {
                const currentLength = $(this).val().length;
                $counter.text(`${currentLength} / ${maxLength} characters`);
            });
        }
    });
    
    // Auto-resize textareas
    $('textarea').on('input', function() {
        this.style.height = 'auto';
        this.style.height = (this.scrollHeight) + 'px';
    });
    
    // Form validation feedback
    $('form').on('submit', function(e) {
        if (!this.checkValidity()) {
            e.preventDefault();
            e.stopPropagation();
        }
        $(this).addClass('was-validated');
    });
}

/**
 * Initialize animated counters
 */
function initializeCounters() {
    $('.counter').each(function() {
        const $this = $(this);
        const countTo = $this.attr('data-count');
        
        $({ countNum: 0 }).animate({
            countNum: countTo
        }, {
            duration: 2000,
            easing: 'swing',
            step: function() {
                $this.text(Math.floor(this.countNum));
            },
            complete: function() {
                $this.text(this.countNum);
            }
        });
    });
}

/**
 * Show toast notification
 */
function showToast(message, type = 'info') {
    const toast = `
        <div class="toast align-items-center text-white bg-${type} border-0" role="alert" aria-live="assertive" aria-atomic="true">
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        </div>
    `;
    
    const $toastContainer = $('#toastContainer');
    if ($toastContainer.length === 0) {
        $('body').append('<div id="toastContainer" class="toast-container position-fixed top-0 end-0 p-3"></div>');
    }
    
    const $toast = $(toast);
    $('#toastContainer').append($toast);
    
    const bsToast = new bootstrap.Toast($toast[0]);
    bsToast.show();
    
    $toast.on('hidden.bs.toast', function() {
        $(this).remove();
    });
}

/**
 * Loading overlay
 */
const LoadingOverlay = {
    show: function(message = 'Loading...') {
        const overlay = `
            <div id="loadingOverlay" class="position-fixed top-0 start-0 w-100 h-100 d-flex align-items-center justify-content-center" style="background: rgba(0,0,0,0.7); z-index: 9999;">
                <div class="text-center text-white">
                    <div class="spinner-border mb-3" role="status" style="width: 3rem; height: 3rem;">
                        <span class="visually-hidden">Loading...</span>
                    </div>
                    <p class="h5">${message}</p>
                </div>
            </div>
        `;
        
        if ($('#loadingOverlay').length === 0) {
            $('body').append(overlay);
        }
    },
    
    hide: function() {
        $('#loadingOverlay').fadeOut(300, function() {
            $(this).remove();
        });
    }
};

/**
 * Copy to clipboard
 */
function copyToClipboard(text) {
    const $temp = $('<textarea>');
    $('body').append($temp);
    $temp.val(text).select();
    document.execCommand('copy');
    $temp.remove();
    
    showToast('Copied to clipboard!', 'success');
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
 * Export functions to global scope
 */
window.showToast = showToast;
window.LoadingOverlay = LoadingOverlay;
window.copyToClipboard = copyToClipboard;
window.formatNumber = formatNumber;
window.debounce = debounce;
