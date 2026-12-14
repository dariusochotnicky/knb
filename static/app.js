/* NOVA MINIHRA NA KONCI: STRAZCA ZVITKOV A SNOV */
const DREAM_PROMPTS = [
    { label: "Zlatý zvitok (ĽAVO)", side: "left", trap: false },
    { label: "Zlatý zvitok (VPRAVO)", side: "right", trap: false },
    { label: "Červená pasca — uhni na ĽAVO!", side: "left", trap: true },
    { label: "Červená pasca — uhni na VPRAVO!", side: "right", trap: true }
];

const dreamGame = {
    score: 0,
    combo: 0,
    timeLeft: 20,
    lives: 3,
    current: null,
    timerId: null,
    active: false
};

function nextDreamRound() {
    const idx = Math.floor(Math.random() * DREAM_PROMPTS.length);
    dreamGame.current = DREAM_PROMPTS[idx];
    const card = document.getElementById("dream-card");
    if (card) {
        card.textContent = dreamGame.current.label;
        card.style.borderColor = dreamGame.current.trap ? "#e74c3c" : "#e6b85c";
    }
}

function updateDreamHud() {
    const s = document.getElementById("dream-score");
    const c = document.getElementById("dream-combo");
    const tEl = document.getElementById("dream-time");
    const l = document.getElementById("dream-lives");
    if (s) s.textContent = String(dreamGame.score);
    if (c) c.textContent = `${dreamGame.combo}x`;
    if (tEl) tEl.textContent = String(dreamGame.timeLeft);
    if (l) l.textContent = String(dreamGame.lives);
}

function finishDreamGame(msg) {
    dreamGame.active = false;
    clearInterval(dreamGame.timerId);
    dreamGame.timerId = null;
    const status = document.getElementById("dream-status");
    if (status) {
        status.textContent = `${msg} Výsledné skóre: ${dreamGame.score} bodov.`;
    }
}

function startDreamMinigame() {
    clearInterval(dreamGame.timerId);
    playTone(660, 0.08);
    dreamGame.score = 0;
    dreamGame.combo = 0;
    dreamGame.timeLeft = 20;
    dreamGame.lives = 3;
    dreamGame.active = true;
    nextDreamRound();
    updateDreamHud();

    const status = document.getElementById("dream-status");
    if (status) status.textContent = "Rýchlo reaguj! Kombo násobí body.";

    dreamGame.timerId = setInterval(() => {
        if (!dreamGame.active) return;
        dreamGame.timeLeft -= 1;
        updateDreamHud();
        if (dreamGame.timeLeft <= 0) {
            finishDreamGame("Čas vypršal!");
        }
    }, 1000);
}

function answerDreamRound(chosenSide) {
    if (!dreamGame.active) {
        startDreamMinigame();
    }
    if (!dreamGame.current) return;

    const ok = chosenSide === dreamGame.current.side;
    const status = document.getElementById("dream-status");

    if (ok) {
        dreamGame.combo += 1;
        const gained = 10 + Math.min(dreamGame.combo * 2, 10);
        dreamGame.score += gained;
        playTone(740, 0.06);
        if (status) status.textContent = `Presne! +${gained} bodov (kombo ${dreamGame.combo}x).`;
    } else {
        dreamGame.combo = 0;
        dreamGame.lives -= 1;
        playTone(240, 0.12);
        if (status) status.textContent = "Zlá strana! Strácaš 1 život.";
    }

    updateDreamHud();

    if (dreamGame.lives <= 0) {
        finishDreamGame("Koniec — došli životy!");
        return;
    }
    nextDreamRound();
}

document.addEventListener("keydown", (e) => {
    const minigameOpen =
        !document.getElementById("lobby-shell")?.classList.contains("hidden") &&
        activeLobbyTab === "minigame";
    if (!minigameOpen) return;

    if (e.key === "ArrowLeft" || e.key === "a" || e.key === "A") {
        e.preventDefault();
        answerDreamRound("left");
    } else if (e.key === "ArrowRight" || e.key === "d" || e.key === "D") {
        e.preventDefault();
        answerDreamRound("right");
    }
});
