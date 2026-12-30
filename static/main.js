// Main JavaScript for Grandma's Bakery
// Smooth page transitions and utilities

document.addEventListener('DOMContentLoaded', () => {
    // Check if GSAP is available and respect motion preferences
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const gsapAvailable = typeof gsap !== 'undefined';
    
    // Smooth page transitions
    if (gsapAvailable && !prefersReducedMotion) {
        // Fade in page content
        gsap.from('body', {
            opacity: 0,
            duration: 0.5,
            ease: 'power2.out'
        });
        
        // Handle link clicks for smooth transitions
        const links = document.querySelectorAll('a[href^="/"], a[href^="./"], a[href^="../"]');
        
        links.forEach(link => {
            link.addEventListener('click', (e) => {
                // Don't prevent default for external links or if meta key is pressed
                if (e.metaKey || e.ctrlKey || link.target === '_blank') {
                    return;
                }
                
                const href = link.getAttribute('href');
                
                // Skip if it's just a hash link
                if (href.startsWith('#')) {
                    return;
                }
                
                e.preventDefault();
                
                // Fade out current page
                gsap.to('body', {
                    opacity: 0,
                    duration: 0.3,
                    ease: 'power2.in',
                    onComplete: () => {
                        window.location.href = href;
                    }
                });
            });
        });
    }
    
    // Add keyboard navigation hints
    document.querySelectorAll('.btn, .nav-link, .cookie-card').forEach(element => {
        if (!element.hasAttribute('tabindex')) {
            element.setAttribute('tabindex', '0');
        }
        
        // Allow Enter key to activate buttons and links
        element.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && element.tagName !== 'A') {
                element.click();
            }
        });
    });
    
    // Console Easter egg
    console.log('%c🍪 Welcome to Grandma\'s Bakery! 🍪', 'font-size: 20px; font-weight: bold; color: #D2691E;');
    console.log('%cLooking for secrets? Try checking our robots.txt...', 'font-size: 14px; color: #DB7093;');
});

// Utility function to check if element is in viewport
function isInViewport(element) {
    const rect = element.getBoundingClientRect();
    return (
        rect.top >= 0 &&
        rect.left >= 0 &&
        rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
        rect.right <= (window.innerWidth || document.documentElement.clientWidth)
    );
}

// Add scroll-based reveals for browsers without GSAP
if (typeof gsap === 'undefined' || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    window.addEventListener('scroll', () => {
        document.querySelectorAll('.cookie-card, .about-section').forEach(element => {
            if (isInViewport(element)) {
                element.style.opacity = '1';
                element.style.transform = 'translateY(0)';
            }
        });
    });
}
