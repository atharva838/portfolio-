// Small, dependency-free UX touches.
document.addEventListener("DOMContentLoaded", function () {

    // Close the mobile nav after a link is tapped.
    var navToggle = document.getElementById("nav-toggle");
    document.querySelectorAll(".nav-links a").forEach(function (link) {
        link.addEventListener("click", function () {
            if (navToggle) navToggle.checked = false;
        });
    });

    // Auto-dismiss flash messages (e.g. "message sent") after a few seconds.
    document.querySelectorAll(".message").forEach(function (msg, i) {
        setTimeout(function () {
            msg.style.transition = "opacity 0.6s ease";
            msg.style.opacity = "0";
            setTimeout(function () { msg.remove(); }, 600);
        }, 4000 + i * 300);
    });

    // Subtle parallax: floating shapes drift slightly toward the cursor.
    var shapes = document.querySelectorAll(".floating-shape");
    if (shapes.length && window.matchMedia("(pointer: fine)").matches) {
        document.addEventListener("mousemove", function (e) {
            var x = (e.clientX / window.innerWidth - 0.5) * 2;
            var y = (e.clientY / window.innerHeight - 0.5) * 2;
            shapes.forEach(function (shape, i) {
                var depth = (i + 1) * 4;
                shape.style.marginLeft = (x * depth) + "px";
                shape.style.marginTop = (y * depth) + "px";
            });
        });
    }
});

// Small, dependency-free UX touches.
document.addEventListener("DOMContentLoaded", function () {

    // Close the mobile nav after a link is tapped.
    var navToggle = document.getElementById("nav-toggle");

    document.querySelectorAll(".nav-links a").forEach(function (link) {
        link.addEventListener("click", function () {
            if (navToggle) navToggle.checked = false;
        });
    });

    // Auto-dismiss flash messages.
    document.querySelectorAll(".message").forEach(function (msg, i) {
        setTimeout(function () {
            msg.style.transition = "opacity 0.6s ease";
            msg.style.opacity = "0";

            setTimeout(function () {
                msg.remove();
            }, 600);

        }, 4000 + i * 300);
    });

    // Subtle parallax: floating shapes follow cursor movement.
    var shapes = document.querySelectorAll(".floating-shape");

    if (shapes.length && window.matchMedia("(pointer: fine)").matches) {
        document.addEventListener("mousemove", function (e) {

            var x = (e.clientX / window.innerWidth - 0.5) * 2;
            var y = (e.clientY / window.innerHeight - 0.5) * 2;

            shapes.forEach(function (shape, i) {
                var depth = (i + 1) * 4;

                shape.style.marginLeft = (x * depth) + "px";
                shape.style.marginTop = (y * depth) + "px";
            });
        });
    }

    // ==========================================
    // CUSTOM GLOWING CURSOR FOLLOWER
    // ==========================================

    var hasMouse = window.matchMedia(
        "(hover: hover) and (pointer: fine)"
    ).matches;

    if (!hasMouse) return;

    var cursor = document.createElement("div");
    cursor.className = "cursor-follower";

    document.body.appendChild(cursor);

    var mouseX = 0;
    var mouseY = 0;

    var currentX = 0;
    var currentY = 0;

    var initialized = false;

    // Track mouse position.
    document.addEventListener("pointermove", function (e) {

        mouseX = e.clientX;
        mouseY = e.clientY;

        if (!initialized) {
            currentX = mouseX;
            currentY = mouseY;
            initialized = true;
        }

        cursor.classList.add("visible");
    });

    // Hide when mouse leaves the page.
    document.addEventListener("pointerout", function (e) {

        if (!e.relatedTarget) {
            cursor.classList.remove("visible");
        }

    });

    // Show when mouse enters again.
    document.addEventListener("pointerover", function () {
        cursor.classList.add("visible");
    });

    // Expand the circle on interactive elements.
    document.addEventListener("pointerover", function (e) {

        var target = e.target.closest(
            "a, button, input, textarea, select, " +
            ".btn, .project-card, .tilt-card, " +
            ".badge, .nav-links"
        );

        cursor.classList.toggle("hover", !!target);

    });

    // Smooth following animation.
    function animateCursor() {

        currentX += (mouseX - currentX) * 0.14;
        currentY += (mouseY - currentY) * 0.14;

        cursor.style.transform =
            "translate3d(" + currentX + "px, " +
            currentY + "px, 0) translate(-50%, -50%)";

        requestAnimationFrame(animateCursor);
    }

    animateCursor();

});
/* =================================
   SCROLL PROGRESS BAR
================================= */

const progressBar = document.createElement("div");
progressBar.className = "scroll-progress";
document.body.appendChild(progressBar);


/* =================================
   BACK TO TOP BUTTON
================================= */

const topButton = document.createElement("button");

topButton.className = "back-to-top";
topButton.innerHTML = "↑";
topButton.setAttribute("aria-label", "Back to top");

document.body.appendChild(topButton);

topButton.addEventListener("click", () => {
    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });
});


/* =================================
   SCROLL REVEAL ANIMATION
================================= */

const revealElements = document.querySelectorAll(
    "section, article, .card, .project-card"
);

revealElements.forEach(element => {
    element.classList.add("reveal");
});

const revealObserver = new IntersectionObserver(
    (entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add("active");
                observer.unobserve(entry.target);
            }
        });
    },
    {
        threshold: 0.12
    }
);

revealElements.forEach(element => {
    revealObserver.observe(element);
});


/* =================================
   SCROLL EVENTS
================================= */

window.addEventListener("scroll", () => {

    // Progress bar
    const scrollTop = window.scrollY;

    const scrollHeight =
        document.documentElement.scrollHeight -
        window.innerHeight;

    const progress = scrollHeight > 0
        ? (scrollTop / scrollHeight) * 100
        : 0;

    progressBar.style.width = `${progress}%`;


    // Back to top visibility
    if (scrollTop > 300) {
        topButton.classList.add("show");
    } else {
        topButton.classList.remove("show");
    }

}, { passive: true });
/* ===== INTRO ONLY ON FULL PAGE LOAD ===== */

const introScreen = document.getElementById("intro-screen");

if (introScreen) {

    // Check whether intro has already played in this tab
    const introPlayed = sessionStorage.getItem("introPlayed");

    if (introPlayed) {
        introScreen.remove();
    } else {

        sessionStorage.setItem("introPlayed", "true");

        window.addEventListener("load", () => {

            setTimeout(() => {

                introScreen.classList.add("hide-intro");

                setTimeout(() => {
                    introScreen.remove();
                }, 1100);

            }, 2800);

        });

    }
}