/* -----------------------------------------------------------------
   HERO REVEAL – organic blob mask (identical to earlier implementation)
   ----------------------------------------------------------------- */
(() => {
    const hero = document.getElementById('hero');
    const canvas = document.getElementById('maskCanvas');
    const ctx = canvas.getContext('2d');

    const RADIUS = 180;
    const POINTS = 12;
    const NOISE_AMPLITUDE = 30;
    const SMOOTHING = 0.15;
    const FEATHER = 30;

    const resize = () => {
        canvas.width = hero.clientWidth;
        canvas.height = hero.clientHeight;
    };
    resize();
    window.addEventListener('resize', resize);

    let target = { x: -9999, y: -9999 };
    let current = { x: -9999, y: -9999 };
    const baseAngles = Array.from({ length: POINTS }, (_, i) => (i / POINTS) * Math.PI * 2);

    const draw = () => {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        if (target.x < 0) return;

        ctx.save();
        ctx.globalCompositeOperation = 'source-over';
        ctx.fillStyle = '#000';
        ctx.beginPath();
        baseAngles.forEach((a, i) => {
            const angle = a + (Math.random() - 0.5) * 0.4;
            const rad = RADIUS + (Math.random() - 0.5) * NOISE_AMPLITUDE;
            const x = current.x + Math.cos(angle) * rad;
            const y = current.y + Math.sin(angle) * rad;
            i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
        });
        ctx.closePath();
        ctx.fill();

        ctx.filter = `blur(${FEATHER}px)`;
        ctx.globalCompositeOperation = 'destination-in';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        ctx.restore();
    };

    const animate = () => {
        current.x += (target.x - current.x) * SMOOTHING;
        current.y += (target.y - current.y) * SMOOTHING;
        if (target.x >= 0) draw();

        const masked = hero.querySelector('.hero-masked');
        const dataUrl = canvas.toDataURL();
        masked.style.maskImage = `url(${dataUrl})`;
        masked.style.WebkitMaskImage = `url(${dataUrl})`;

        requestAnimationFrame(animate);
    };
    animate();

    const setTarget = (x, y) => {
        const rect = hero.getBoundingClientRect();
        target.x = x - rect.left;
        target.y = y - rect.top;
    };
    hero.addEventListener('mousemove', (e) => setTarget(e.clientX, e.clientY));
    hero.addEventListener('mouseleave', () => {
        target.x = -9999; target.y = -9999;
    });
    hero.addEventListener('touchmove', (e) => {
        const t = e.touches[0];
        setTarget(t.clientX, t.clientY);
    });
    hero.addEventListener('touchend', () => {
        target.x = -9999; target.y = -9999;
    });
})();
