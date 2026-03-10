/**
 * GPD Legal Firm - Client-side Logic
 * Handles animations (AOS.js) and carrousels (Swiper.js)
 */

document.addEventListener('DOMContentLoaded', () => {
    // 1. Swiper Hero: Slow crossfade, non-interactive
    const heroSwiper = new Swiper('.heroSwiper', {
        effect: 'fade',
        fadeEffect: {
            crossFade: false
        },
        loop: true,
        speed: 3000,
        autoplay: {
            delay: 4000,
            disableOnInteraction: false,
        },
        allowTouchMove: false,
        pointerEventsNone: true,
    });

    // 2. Testimonios Swiper
    const testimoniosSwiper = new Swiper('.testimoniosSwiper', {
        slidesPerView: 'auto',
        spaceBetween: 32,
        loop: true,
        autoplay: {
            delay: 4000,
            disableOnInteraction: false,
        },
        navigation: {
            nextEl: '.swiper-button-next',
            prevEl: '.swiper-button-prev',
        },
    });

    // 3. Medios Swiper – Carrusel horizontal de videos de prensa
    const mediosSwiper = new Swiper('.mediosSwiper', {
        slidesPerView: 1,
        spaceBetween: 16,
        centeredSlides: false,
        loop: false,
        navigation: {
            nextEl: '.medios-next',
            prevEl: '.medios-prev',
        },
        breakpoints: {
            640: {
                slidesPerView: 2,
                spaceBetween: 20,
            },
            1024: {
                slidesPerView: 3,
                spaceBetween: 24,
            },
        },
    });

    // Partner Dossier: Static Grid (Swiper removed)


    // 3. AOS: Scroll animations (Fade only as per request)
    AOS.init({
        duration: 1200,
        once: true,
        offset: 100,
        easing: 'ease-out',
    });

    // 4. Burger/Menu interaction placeholder
    const menuBtn = document.querySelector('header button');
    if (menuBtn) {
        menuBtn.addEventListener('click', () => {
            console.log('Menu interaction triggered. (Brutalist mode: Minimal feedback).');
        });
    }
});
// --- Mobile Menu Toggle ---
document.addEventListener('DOMContentLoaded', () => {
    const menuToggle = document.getElementById('mobile-menu-toggle');
    const menuClose = document.getElementById('mobile-menu-close');
    const mobileMenu = document.getElementById('mobile-menu');

    if (menuToggle && mobileMenu) {
        menuToggle.addEventListener('click', () => {
            mobileMenu.classList.remove('translate-x-full');
        });
    }

    if (menuClose && mobileMenu) {
        menuClose.addEventListener('click', () => {
            mobileMenu.classList.add('translate-x-full');
        });
    }
});
