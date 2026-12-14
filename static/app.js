const extraState = {
  lives: 3,
  survivalMode: false,
  artifactsFound: new Set(),
  storyLog: [],
  unlockedEndings: new Set(),
};

const MAP_ARTIFACTS = [
  { id: "coat", name: "Pestrý plášť", hint: "Spomienka na otcov dom v Kanaáne" },
  { id: "dream", name: "Zvitok snov", hint: "Snopy obilia a hviezdy" },
  { id: "keys", name: "Kľúče správcu", hint: "Dôvera v Potifarovej domácnosti" },
  { id: "cup", name: "Strieborný pohár", hint: "Skúška bratov v Egypte" },
  { id: "grain", name: "Pečať sýpok", hint: "Záchrana pred hladomorom" },
];

function setStageAtmosphere(stageKey) {
  document.body.classList.remove("stage-canaan", "stage-prison", "stage-egypt");
  if (stageKey) {
    document.body.classList.add(`stage-${stageKey}`);
  }
}

function showStatDelta(cardEl, delta) {
  if (!cardEl || !delta) return;
  const badge = document.createElement("span");
  badge.className = `stat-float ${delta > 0 ? "pos" : "neg"}`;
  badge.textContent = delta > 0 ? `+${delta}` : `${delta}`;
  cardEl.appendChild(badge);

  cardEl.classList.remove("delta-up", "delta-down");
  cardEl.classList.add(delta > 0 ? "delta-up" : "delta-down");

  setTimeout(() => {
    cardEl.classList.remove("delta-up", "delta-down");
    badge.remove();
  }, 1100);
}

function recordStoryChoice(sceneTitle, choiceText) {
  extraState.storyLog.push({ sceneTitle, choiceText });
}

function buildStoryDiaryHtml() {
  if (!extraState.storyLog.length) {
    return "<p>Zatiaľ bez zaznamenaných krokov v denníku.</p>";
  }
  const items = extraState.storyLog
    .map((entry) => `<li><strong>${entry.sceneTitle}:</strong> ${entry.choiceText}</li>`)
    .join("");
  return `<div class="story-diary"><h4>Príbehový denník</h4><ul>${items}</ul></div>`;
}

function collectMapArtifact(artifactId) {
  const found = MAP_ARTIFACTS.find((a) => a.id === artifactId);
  if (!found) return null;
  extraState.artifactsFound.add(artifactId);
  return {
    ...found,
    totalFound: extraState.artifactsFound.size,
    totalCount: MAP_ARTIFACTS.length,
  };
}
const grainGame = {
  score: 0,
  timeLeft: 25,
  lives: 3,
  currentYear: 1,
  timerId: null,
  active: false,
};

function pickNextYear() {
  grainGame.currentYear = Math.floor(Math.random() * 14) + 1;
  const cardEl = document.getElementById("grain-card");
  if (cardEl) {
    cardEl.textContent = `Rok ${grainGame.currentYear} — Prichádza zásielka obilia`;
  }
}

function updateGrainHud() {
  const scoreEl = document.getElementById("grain-score");
  const timeEl = document.getElementById("grain-time");
  const livesEl = document.getElementById("grain-lives");
  if (scoreEl) scoreEl.textContent = String(grainGame.score);
  if (timeEl) timeEl.textContent = String(grainGame.timeLeft);
  if (livesEl) livesEl.textContent = String(grainGame.lives);
}

function endGrainGame(message) {
  grainGame.active = false;
  clearInterval(grainGame.timerId);
  grainGame.timerId = null;
  const statusEl = document.getElementById("grain-status");
  if (statusEl) {
    statusEl.textContent = `${message} Finálne skóre: ${grainGame.score}.`;
  }
}

function startGrainMinigame() {
  clearInterval(grainGame.timerId);
  grainGame.score = 0;
  grainGame.timeLeft = 25;
  grainGame.lives = 3;
  grainGame.active = true;
  pickNextYear();
  updateGrainHud();

  const statusEl = document.getElementById("grain-status");
  if (statusEl) statusEl.textContent = "Minihra beží! Tried rýchlo a presne.";

  grainGame.timerId = setInterval(() => {
    if (!grainGame.active) return;
    grainGame.timeLeft -= 1;
    updateGrainHud();
    if (grainGame.timeLeft <= 0) {
      endGrainGame("Čas vypršal!");
    }
  }, 1000);
}

function handleGrainChoice(chosenAbundance) {
  if (!grainGame.active) return;
  const isAbundanceYear = grainGame.currentYear <= 7;
  const correct = chosenAbundance === isAbundanceYear;

  if (correct) {
    grainGame.score += 10;
    const statusEl = document.getElementById("grain-status");
    if (statusEl) statusEl.textContent = `Správne! Rok ${grainGame.currentYear} uložený (+10 bodov).`;
  } else {
    grainGame.lives -= 1;
    const statusEl = document.getElementById("grain-status");
    if (statusEl) statusEl.textContent = `Chybná sýpka pre rok ${grainGame.currentYear}! (-1 život)`;
  }

  updateGrainHud();

  if (grainGame.lives <= 0) {
    endGrainGame("Prišiel si o všetky životy!");
    return;
  }
  pickNextYear();
}

document.getElementById("btn-sort-abundance")?.addEventListener("click", () => handleGrainChoice(true));
document.getElementById("btn-sort-famine")?.addEventListener("click", () => handleGrainChoice(false));
document.getElementById("btn-restart-grain")?.addEventListener("click", startGrainMinigame);
