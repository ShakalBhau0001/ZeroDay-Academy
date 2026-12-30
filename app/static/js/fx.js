(() => {
  const cv = document.getElementById("fx");
  if (!cv) return;
  const ctx = cv.getContext("2d"), mode = cv.dataset.fx;
  const chars = (cv.dataset.chars || "01").split("");
  const color = getComputedStyle(cv).getPropertyValue("--a").trim() || "#00ff41";
  let w = 0,h = 0,t = 0;
  const size = () => {
    w = cv.width = cv.clientWidth;
    h = cv.height = cv.clientHeight;
  };
  size();
  addEventListener("resize", size);
  const drops = Array.from({ length: 300 }, () => Math.random() * -40);
  const nodes = Array.from({ length: 30 }, () => ({
    x: Math.random() * 1400,
    y: Math.random() * 400,
    vx: Math.random() - 0.5,
    vy: Math.random() - 0.5,
  }));
  const blips = Array.from({ length: 6 }, () => ({
    a: Math.random() * 6.28,
    r: 0.2 + Math.random() * 0.75,
  }));
  function frame() {
    t++;
    if (mode === "rain") {
      ctx.fillStyle = "rgba(5,8,10,.12)";
      ctx.fillRect(0, 0, w, h);
      ctx.fillStyle = color;
      ctx.font = "14px monospace";
      for (let i = 0; i < Math.ceil(w / 16); i++) {
        ctx.fillText(
          chars[Math.floor(Math.random() * chars.length)],
          i * 16,
          drops[i] * 16,
        );
        if (drops[i] * 16 > h && Math.random() > 0.975) drops[i] = 0;
        drops[i] += 0.5;
      }
    } else {
      ctx.clearRect(0, 0, w, h);
      ctx.strokeStyle = color;
      ctx.fillStyle = color;
      if (mode === "network") {
        nodes.forEach((n) => {
          n.x = (n.x + n.vx + w) % w;
          n.y = (n.y + n.vy + h) % h;
        });
        nodes.forEach((a, i) =>
          nodes.slice(i + 1).forEach((b) => {
            const d = Math.hypot(a.x - b.x, a.y - b.y);
            if (d < 140) {
              ctx.globalAlpha = 1 - d / 140;
              ctx.beginPath();
              ctx.moveTo(a.x, a.y);
              ctx.lineTo(b.x, b.y);
              ctx.stroke();
            }
          }),
        );
        ctx.globalAlpha = 1;
        nodes.forEach((n) => ctx.fillRect(n.x - 2, n.y - 2, 4, 4));
      } else if (mode === "noise") {
        for (let x = 0; x < w; x += 12)
          for (let y = 0; y < h; y += 12)
            if (Math.random() < 0.08) {
              ctx.globalAlpha = Math.random() * 0.7;
              ctx.fillRect(x, y, 10, 10);
            }
        ctx.globalAlpha = 1;
      } else if (mode === "radar") {
        const cx = w * 0.75,
          cy = h / 2,
          r = Math.min(h * 0.46, w * 0.3),
          ang = t * 0.03;
        for (let k = 1; k <= 3; k++) {
          ctx.globalAlpha = 0.4;
          ctx.beginPath();
          ctx.arc(cx, cy, (r * k) / 3, 0, 6.28);
          ctx.stroke();
        }
        for (let k = 0; k < 24; k++) {
          ctx.globalAlpha = 0.5 - k * 0.02;
          ctx.beginPath();
          ctx.moveTo(cx, cy);
          ctx.lineTo(
            cx + Math.cos(ang - k * 0.03) * r,
            cy + Math.sin(ang - k * 0.03) * r,
          );
          ctx.stroke();
        }
        blips.forEach((b) => {
          const diff = (((ang - b.a) % 6.28) + 6.28) % 6.28;
          ctx.globalAlpha = Math.max(0, 1 - diff / 2);
          ctx.fillRect(
            cx + Math.cos(b.a) * r * b.r - 3,
            cy + Math.sin(b.a) * r * b.r - 3,
            6,
            6,
          );
        });
        ctx.globalAlpha = 1;
      } else {
        for (let k = 0; k < 4; k++) {
          const p = (t * 0.01 + k / 4) % 1;
          ctx.globalAlpha = 1 - p;
          ctx.beginPath();
          ctx.arc(w * 0.8, h / 2, p * h, 0, 6.28);
          ctx.stroke();
        }
        ctx.globalAlpha = 0.15 + 0.1 * Math.sin(t * 0.15);
        ctx.fillRect(0, (t * 3) % h, w, 3);
        ctx.globalAlpha = 1;
      }
    }
    requestAnimationFrame(frame);
  }
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) frame();
})();
