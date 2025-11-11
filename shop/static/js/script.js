// Professional JavaScript for ShopEase - Handles client-side interactions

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

// Form validation for login/register/checkout forms
document.addEventListener('DOMContentLoaded', function () {
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function (e) {
            const inputs = form.querySelectorAll('input[required]');
            let isValid = true;
            inputs.forEach(input => {
                if (!input.value.trim()) {
                    isValid = false;
                    input.style.borderColor = 'red';
                    alert(`${input.previousElementSibling.textContent} is required.`);
                } else {
                    input.style.borderColor = '#ced4da';
                }
            });
            if (!isValid) {
                e.preventDefault();
            }
        });
    });
});

// Dynamic cart counter update (client-side demo)
function updateCartCounter(count) {
    const cartLink = document.querySelector('a[href*="cart"]');
    if (cartLink) {
        cartLink.textContent = `Cart (${count})`;
    }
}

// Simulate adding to cart (replace with AJAX for real functionality)
document.addEventListener('click', function (e) {
    if (e.target.matches('.product button')) {
        e.preventDefault();
        alert('Item added to cart! (Simulated)');
        const currentCount = parseInt(document.querySelector('a[href*="cart"]').textContent.match(/\d+/)[0] || 0);
        updateCartCounter(currentCount + 1);
    }
});

// Lazy load images for performance
const images = document.querySelectorAll('img[data-src]');
const imageObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const img = entry.target;
            img.src = img.dataset.src;
            img.classList.remove('lazy');
            observer.unobserve(img);
        }
    });
});
images.forEach(img => imageObserver.observe(img));

// Accessibility: Keyboard navigation support
document.addEventListener('keydown', function (e) {
    if (e.key === 'Tab') {
        document.body.classList.add('keyboard-navigation');
    }
});
document.addEventListener('mousedown', function () {
    document.body.classList.remove('keyboard-navigation');
});