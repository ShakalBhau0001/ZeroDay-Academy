(() => {
  const $ = (id) => document.getElementById(id);
  const runBtn = $("run-btn"), status = $("run-status"), out = $("output"), code = $("code"), banner = $("result-banner");
  let solved = ALREADY_COMPLETED, buffer = "";
  const say = (text, cls) => {
    status.textContent = text;
    status.className = "run-status " + (cls || "");
  };
  const esc = (s) => s.replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" })[c]);
  const engine = loadPyodide({
    indexURL: "https://cdn.jsdelivr.net/pyodide/v0.28.3/full/",
  })
    .then((p) => {
      p.setStdout({
        batched: (m) => {
          buffer += m + "\n";
        },
      });
      p.setStderr({
        batched: (m) => {
          buffer += m + "\n";
        },
      });
      runBtn.disabled = false;
      runBtn.textContent = "> EXECUTE";
      say("sandbox ready");
      return p;
    })
    .catch((e) => {
      say("python engine failed to load, check your connection", "bad");
      throw e;
    });

  code.addEventListener("keydown", (e) => {
    if (e.key === "Tab") {
      e.preventDefault();
      code.setRangeText("    ", code.selectionStart, code.selectionEnd, "end");
    }
  });

  function beep() {
    try {
      const a = new AudioContext();
      [660, 880, 1320].forEach((f, i) => {
        const o = a.createOscillator(), g = a.createGain();
        o.type = "square";
        o.frequency.value = f;
        g.gain.value = 0.04;
        o.connect(g);
        g.connect(a.destination);
        o.start(a.currentTime + i * 0.09);
        o.stop(a.currentTime + i * 0.09 + 0.08);
      });
    } catch (e) {}
  }

  function bitRain() {
    for (let i = 0; i < 40; i++) {
      const b = document.createElement("span");
      b.className = "bit";
      b.textContent = Math.random() > 0.5 ? "1" : "0";
      b.style.left = Math.random() * 100 + "vw";
      b.style.animationDuration = 1.5 + Math.random() * 1.5 + "s";
      document.body.appendChild(b);
      setTimeout(() => b.remove(), 3200);
    }
  }

  async function save() {
    if (!IS_LOGGED_IN) {
      say("solved! log in to save your XP", "ok");
      return;
    }
    try {
      const r = await fetch("/api/complete", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": CSRF_TOKEN,
        },
        body: JSON.stringify({ slug: LESSON_SLUG }),
      });
      const d = await r.json();
      if (d.ok) {
        $("hud-level").textContent = d.level;
        $("hud-xp").textContent = d.total_xp;
        $("hud-streak").textContent = d.streak;
      }
    } catch (e) {}
  }

  runBtn.addEventListener("click", async () => {
    runBtn.disabled = true;
    say("executing...");
    const py = await engine;
    buffer = "";
    let err = "";
    const scope = py.toPy({ __name__: "__main__" });
    try {
      if (/^\s*(import|from)\s+sqlite3/m.test(code.value)) {
        say("loading sqlite3 (first time only)...");
        await py.loadPackage("sqlite3");
        say("executing...");
      }
      py.runPython(code.value, { globals: scope });
    } catch (e) {
      const lines = String(e.message).trim().split("\n");
      err = lines[lines.length - 1];
    }
    scope.destroy();
    out.innerHTML =
      esc(buffer) + (err ? '<span class="err">' + esc(err) + "</span>" : "") ||
      "> (no output, did you forget print()?)";
    const m = buffer.match(new RegExp(CHECK_PATTERN));
    if (!err && m && m[1] && !solved) {
      solved = true;
      banner.classList.add("show");
      $("result-text").textContent = SUCCESS_MESSAGE + " +" + XP_REWARD + " XP";
      bitRain();
      beep();
      say("mission complete", "ok");
      await save();
      if (IS_FINAL_LESSON)
        setTimeout(() => {
          location.href = "/";
        }, 2200);
    } else if (err) say("runtime error, read the red line", "bad");
    else if (solved) say("mission already cleared", "ok");
    else say("output does not match the objective yet", "bad");
    runBtn.disabled = false;
  });
})();
