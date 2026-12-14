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
