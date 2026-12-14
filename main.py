from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

HTML_CONTENT = """
<!DOCTYPE html>
<html lang="sk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jozef: Cesta z jamy na trón</title>
    <style>
        :root {
            --bg-dark: #0c0b09;
            --bg-card: #161410;
            --bg-elevated: #211d16;
            --gold: #e6b85c;
            --gold-bright: #ffd37a;
            --sand: #c9ad7c;
            --terracotta: #b85d3b;
            --text: #f3ede2;
            --text-muted: #b3a792;
            --border: rgba(230, 184, 92, 0.22);
        }

        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            min-height: 100vh;
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            background:
                radial-gradient(circle at top, rgba(230, 184, 92, 0.14), transparent 45%),
                radial-gradient(circle at bottom right, rgba(184, 93, 59, 0.12), transparent 45%),
                var(--bg-dark);
            color: var(--text);
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 24px;
        }

        .container {
            width: 100%;
            max-width: 780px;
            background: linear-gradient(180deg, rgba(28, 25, 19, 0.96), rgba(16, 14, 10, 0.98));
            border: 1px solid var(--border);
            border-radius: 18px;
            padding: 32px;
            box-shadow: 0 24px 60px rgba(0, 0, 0, 0.75);
            animation: fadeIn 0.35s ease;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(8px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .subtitle-top {
            text-align: center;
            text-transform: uppercase;
            letter-spacing: 3px;
            font-size: 0.78rem;
            color: var(--gold);
            margin-bottom: 8px;
        }

        h1 {
            margin: 0 0 12px;
            text-align: center;
            font-size: 2rem;
            color: var(--gold-bright);
            letter-spacing: 0.5px;
        }

        .lead {
            text-align: center;
            color: var(--text-muted);
            line-height: 1.6;
            margin: 0 auto 22px;
            max-width: 620px;
        }

        .audio-panel {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 18px;
            margin-bottom: 24px;
        }

        .audio-header {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 10px;
            margin-bottom: 10px;
        }

        .audio-title {
            font-weight: 700;
            color: var(--gold-bright);
            font-size: 1rem;
        }

        .audio-controls {
            display: flex;
            gap: 8px;
        }

        .btn-audio {
            background: rgba(230, 184, 92, 0.16);
            color: var(--gold-bright);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 7px 13px;
            font-size: 0.88rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .btn-audio:hover {
            background: var(--gold);
            color: #120e08;
        }

        .brief-text {
            margin: 0;
            font-size: 0.94rem;
            line-height: 1.6;
            color: var(--sand);
        }

        .audio-status {
            margin-top: 8px;
            font-size: 0.8rem;
            color: var(--text-muted);
        }

        .mode-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 14px;
            margin-bottom: 26px;
        }

        .mode-card {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 16px;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .mode-card:hover {
            border-color: var(--gold);
            transform: translateY(-2px);
        }

        .mode-card.active {
            border-color: var(--gold-bright);
            background: rgba(230, 184, 92, 0.14);
            box-shadow: 0 0 0 1px var(--gold-bright);
        }

        .mode-title {
            font-weight: 700;
            color: var(--gold-bright);
            margin-bottom: 6px;
            font-size: 1rem;
        }

        .mode-desc {
            font-size: 0.88rem;
            color: var(--text-muted);
            line-height: 1.45;
        }

        .btn-primary {
            width: 100%;
            padding: 15px 20px;
            border: none;
            border-radius: 10px;
            background: linear-gradient(135deg, var(--gold), var(--terracotta));
            color: #120e08;
            font-weight: 800;
            font-size: 1.05rem;
            letter-spacing: 0.4px;
            cursor: pointer;
            transition: transform 0.15s ease, filter 0.15s ease;
        }

        .btn-primary:hover {
            filter: brightness(1.08);
            transform: translateY(-1px);
        }

        .hud-top {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            margin-bottom: 14px;
        }

        .chapter-tag {
            background: rgba(230, 184, 92, 0.15);
            border: 1px solid var(--border);
            color: var(--gold-bright);
            padding: 6px 12px;
            border-radius: 999px;
            font-size: 0.82rem;
            font-weight: 700;
        }

        .step-counter {
            font-size: 0.88rem;
            color: var(--text-muted);
            font-weight: 600;
        }

        .progress-track {
            width: 100%;
            height: 7px;
            background: var(--bg-elevated);
            border-radius: 999px;
            overflow: hidden;
            margin-bottom: 20px;
        }

        .progress-fill {
            height: 100%;
            width: 10%;
            background: linear-gradient(90deg, var(--gold), var(--gold-bright));
            transition: width 0.3s ease;
        }

        .stats-bar {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 12px;
            margin-bottom: 24px;
        }

        .stat-box {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 12px;
            text-align: center;
        }

        .stat-label {
            font-size: 0.78rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.8px;
        }

        .stat-number {
            margin-top: 4px;
            font-size: 1.25rem;
            font-weight: 800;
            color: var(--gold-bright);
        }

        .question-title {
            font-size: 1.05rem;
            color: var(--gold);
            font-weight: 700;
            margin-bottom: 10px;
        }

        .story-box {
            font-size: 1.08rem;
            line-height: 1.7;
            color: var(--text);
            background: rgba(255, 255, 255, 0.02);
            border-left: 3px solid var(--gold);
            padding: 14px 18px;
            border-radius: 0 10px 10px 0;
            margin-bottom: 22px;
        }

        .choices-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .choice-btn {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 11px;
            padding: 15px 18px;
            color: var(--text);
            font-size: 0.98rem;
            line-height: 1.45;
            text-align: left;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .choice-btn:hover {
            border-color: var(--gold-bright);
            background: rgba(230, 184, 92, 0.12);
            transform: translateX(4px);
        }

        .secondary-row {
            margin-top: 18px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .link-btn {
            background: none;
            border: none;
            color: var(--text-muted);
            font-size: 0.9rem;
            cursor: pointer;
            text-decoration: underline;
            padding: 4px 0;
        }

        .link-btn:hover {
            color: var(--gold-bright);
        }

        .ending-card {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 22px;
            margin-bottom: 22px;
        }

        .ending-title {
            font-size: 1.45rem;
            color: var(--gold-bright);
            margin: 0 0 10px;
        }

        .ending-text {
            line-height: 1.65;
            color: var(--text);
            margin: 0;
        }

        .hidden {
            display: none;
        }
    </style>
</head>
<body>

<div class="container">
    <!-- LOBBY -->
    <div id="lobby-screen">
        <div class="subtitle-top">Genezis 37 &bull; 39–50</div>
        <h1>Jozef: Cesta z jamy na trón</h1>
        <p class="lead">
            Vitaj v lobby. Prejdi 10 kľúčových situácií zo života Jozefa – od žiarlivosti bratov v Kanaáne, cez väzenie v Egypte a výklad snov až po odpustenie rodine.
        </p>

        <div class="audio-panel">
            <div class="audio-header">
                <div class="audio-title">Pred hraním si vypočuj text</div>
                <div class="audio-controls">
                    <button type="button" class="btn-audio" onclick="playSummarySpeech()">Vypočuť text</button>
                    <button type="button" class="btn-audio" onclick="stopSpeech()">Zastaviť</button>
                </div>
            </div>
            <p id="summary-text" class="brief-text">
                Bratia žiarlia na Jozefa pre otcovu priazeň a sny, hodia ho do jamy a predajú do Egypta. Tam ho neprávom uväznia, no on vyloží sny spoluväzňom aj faraónovi. Faraón ho urobí správcom Egypta, kde počas hladomoru preverí prichádzajúcich bratov a napokon im odpustí, aby zachránil celú rodinu.
            </p>
            <div id="audio-status" class="audio-status">Klikni na „Vypočuť text“ pre hlasové načítanie zhrnutia.</div>
        </div>

        <div class="mode-grid">
            <div class="mode-card active" data-mode="balanced" onclick="selectMode('balanced', this)">
                <div class="mode-title">Zlatý stred</div>
                <div class="mode-desc">Štandardný štart (Múdrosť 10, Viera 10, Správa 10). Ideálne na prvé prejdenie.</div>
            </div>
            <div class="mode-card" data-mode="wise" onclick="selectMode('wise', this)">
                <div class="mode-title">Radca faraóna</div>
                <div class="mode-desc">Vyššia múdrosť na štarte (Múdrosť 20, Viera 10, Správa 12).</div>
            </div>
            <div class="mode-card" data-mode="hard" onclick="selectMode('hard', this)">
                <div class="mode-title">Tvrdá skúška</div>
                <div class="mode-desc">Náročnejší začiatok (Múdrosť 5, Viera 5, Správa 5) pre lovcov ťažších koncov.</div>
            </div>
        </div>

        <button class="btn-primary" onclick="startGame()">Vstúpiť do príbehu</button>
    </div>

    <!-- HRA -->
    <div id="game-screen" class="hidden">
        <div class="hud-top">
            <span id="chapter-badge" class="chapter-tag">Kapitola</span>
            <span id="step-text" class="step-counter">Otázka 1 / 10</span>
        </div>

        <div class="progress-track">
            <div id="progress-bar" class="progress-fill"></div>
        </div>

        <div class="stats-bar">
            <div class="stat-box">
                <div class="stat-label">Múdrosť</div>
                <div id="stat-wisdom" class="stat-number">10</div>
            </div>
            <div class="stat-box">
                <div class="stat-label">Viera</div>
                <div id="stat-faith" class="stat-number">10</div>
            </div>
            <div class="stat-box">
                <div class="stat-label">Správa Egypta</div>
                <div id="stat-rule" class="stat-number">10</div>
            </div>
        </div>

        <div id="question-heading" class="question-title">Otázka</div>
        <div id="story-text" class="story-box"></div>
        <div id="choices-box" class="choices-list"></div>

        <div class="secondary-row">
            <button class="link-btn" onclick="backToLobby()">Späť do lobby</button>
        </div>
    </div>

    <!-- KONIEC -->
    <div id="end-screen" class="hidden">
        <div class="subtitle-top">Záver príbehu</div>
        <div class="ending-card">
            <h2 id="ending-title" class="ending-title"></h2>
            <p id="ending-desc" class="ending-text"></p>
        </div>

        <div class="stats-bar">
            <div class="stat-box">
                <div class="stat-label">Múdrosť</div>
                <div id="end-wisdom" class="stat-number">0</div>
            </div>
            <div class="stat-box">
                <div class="stat-label">Viera</div>
                <div id="end-faith" class="stat-number">0</div>
            </div>
            <div class="stat-box">
                <div class="stat-label">Správa Egypta</div>
                <div id="end-rule" class="stat-number">0</div>
            </div>
        </div>

        <button class="btn-primary" onclick="startGame()">Hrať znova</button>
        <div class="secondary-row">
            <button class="link-btn" onclick="backToLobby()">Zmeniť režim v lobby</button>
        </div>
    </div>
</div>

<script>
    const modes = {
        balanced: { wisdom: 10, faith: 10, rule: 10 },
        wise:     { wisdom: 20, faith: 10, rule: 12 },
        hard:     { wisdom: 5,  faith: 5,  rule: 5 }
    };

    let selectedMode = "balanced";
    let stats = { wisdom: 10, faith: 10, rule: 10 };
    let currentIndex = 0;

    const questions = [
        {
            chapter: "Genezis 37 • Otázka 1",
            question: "Otec Jakub ti dáva pestrý plášť a bratia ťa znenávidia. Ako zareaguješ na ich pohľady?",
            story: "Jakub ťa uprednostňuje pred staršími bratmi a ty si im práve vyrozprával sny o snopoch a hviezdach, ktoré sa ti klaňajú. Bratia na teba žiarlia.",
            choices: [
                { text: "Zoberieš plášť s vďakou, no nabudúce budeš rozprávať opatrnejšie.", wisdom: 8, faith: 5, rule: 0 },
                { text: "Oblečieš si ho hrdo pred nimi, nech vidia, že ťa má otec najradšej.", wisdom: -4, faith: 2, rule: 0 },
                { text: "Odmietneš plášť, aby si nerozdúchaval napätie v rodine.", wisdom: 6, faith: 6, rule: 0 }
            ]
        },
        {
            chapter: "Genezis 37 • Otázka 2",
            question: "Bratia ťa chytia pri Dótane a hodia do prázdnej jamy. Čo urobíš?",
            story: "Namiesto toho, aby ťa vypočuli, strhnú z teba plášť a hodia ťa do jamy. Z diaľky sa blížia obchodníci na ceste do Egypta.",
            choices: [
                { text: "Modlíš sa a prosíš Boha o ochranu, hoci nevieš, čo bude ďalej.", wisdom: 4, faith: 12, rule: 0 },
                { text: "Zúfalo kričíš na bratov a preklínaš ich za zradu.", wisdom: -5, faith: -4, rule: 0 },
                { text: "Snažíš sa zachovať pokoj a všímaš si, kto prichádza.", wisdom: 8, faith: 6, rule: 0 }
            ]
        },
        {
            chapter: "Genezis 39 • Otázka 3",
            question: "Predali ťa do Egypta do domu hodnostára Putifara. Ako pristúpiš k novej práci?",
            story: "Si v cudzej krajine bez rodiny, no darí sa ti v každej úlohe. Putifar ti postupne zveruje správu celého svojho domu.",
            choices: [
                { text: "Pracuješ poctivo a svedomito, akoby si slúžil pre vyšší cieľ.", wisdom: 10, faith: 10, rule: 8 },
                { text: "Robíš len to najnutnejšie – veď si predsa len otrok.", wisdom: -5, faith: -3, rule: -4 },
                { text: "Využiješ dôveru pána na to, aby si si potichu zabezpečil lepší život.", wisdom: 4, faith: -5, rule: 5 }
            ]
        },
        {
            chapter: "Genezis 39 • Otázka 4",
            question: "Putifarova žena na teba nalieha a pokúša ťa. Ako sa rozhodneš?",
            story: "Je to nebezpečná situácia – ak odmietneš, môže ťa ohovoriť; ak ustúpiš, zradíš dôveru aj svoje svedomie.",
            choices: [
                { text: "Rázne odmietneš a utečieš preč, nech to stojí čokoľvek.", wisdom: 8, faith: 14, rule: 2 },
                { text: "Snažíš sa s ňou vyjednávať, aby si ju neurazil a zároveň neodovzdal.", wisdom: 4, faith: -4, rule: 0 },
                { text: "Podľahneš nátlaku zo strachu z jej vplyvu.", wisdom: -10, faith: -12, rule: -5 }
            ]
        },
        {
            chapter: "Genezis 40 • Otázka 5",
            question: "Si neprávom vo väzení. Faraónov čašník a pekár majú zvláštne sny. Ako reaguješ?",
            story: "Obaja sú znepokojení zo svojich snov a nemajú nikoho, kto by im ich vyložil. Ty si vo väzení získal rešpekt dozorcu.",
            choices: [
                { text: "Pomôžeš im a povieš, že výklad patrí Bohu – požiadaš čašníka, aby si na teba spomenul.", wisdom: 10, faith: 12, rule: 4 },
                { text: "Odmietneš im pomôcť, pretože tebe nikto nepomohol dostať sa von.", wisdom: -6, faith: -6, rule: -3 },
                { text: "Vyložíš im sny, ale čašníkovi nič nehovoríš a čakáš, čo bude.", wisdom: 6, faith: 5, rule: 0 }
            ]
        },
        {
            chapter: "Genezis 41 • Otázka 6",
            question: "Čašník na teba dva roky zabudol, no teraz ťa naraz volajú pred faraóna. Čo povieš?",
            story: "Faraón mal dva sny o siedmich tučných a siedmich chudých kravách a o siedmich klasoch. Očakáva od teba odpoveď.",
            choices: [
                { text: "Povieš, že múdrosť nie je tvoja, ale Boh dá faraónovi pokojnú odpoveď.", wisdom: 12, faith: 14, rule: 10 },
                { text: "Predstavíš sa ako najlepší vykladač snov v celom Egypte.", wisdom: 2, faith: -6, rule: 6 },
                { text: "Najprv pripomenieš faraónovi, že si vo väzení sedel neprávom.", wisdom: -4, faith: -2, rule: -4 }
            ]
        },
        {
            chapter: "Genezis 41 • Otázka 7",
            question: "Faraón ťa ustanoví za správcu Egypta. Ako nastavíš sedem rokov hojnosti?",
            story: "Predpovedal si sedem úrodných rokov a po nich sedem rokov hladomoru. Celá krajina teraz čaká na tvoje rozhodnutie.",
            choices: [
                { text: "Zavedieš prísne, ale spravodlivé skladovanie piatiny úrody do štátnych sýpok.", wisdom: 14, faith: 8, rule: 16 },
                { text: "Rozdáš všetku úrodu hneď, aby boli ľudia v prvých rokoch spokojní.", wisdom: -10, faith: 0, rule: -12 },
                { text: "Spravíš zo zásob prísny štátny monopol s vysokými cenami.", wisdom: 6, faith: -6, rule: 10 }
            ]
        },
        {
            chapter: "Genezis 42 • Otázka 8",
            question: "Hladomor dolieha na celý svet a prichádzajú tvoji bratia. Nespoznajú ťa. Ako sa zachováš?",
            story: "Stoja pred tebou muži, ktorí ťa kedysi hodili do jamy. Poklonia sa ti – presne ako v tvojich snoch z mladosti.",
            choices: [
                { text: "Ovládneš emócie, hovoríš prísne a preveríš, či sú úprimní a hovoria pravdu.", wisdom: 12, faith: 6, rule: 10 },
                { text: "Hneď im prezradíš, kto si, a objímeš ich bez akéhokoľvek overovania.", wisdom: -2, faith: 10, rule: 2 },
                { text: "Obviníš ich zo špionáže a hneď uväzníš všetkých okrem jedného, aby priniesli Benjamína.", wisdom: 5, faith: -4, rule: 6 }
            ]
        },
        {
            chapter: "Genezis 44 • Otázka 9",
            question: "Strieborný pohár sa nájde u najmladšieho Benjamína. Júda sa ponúkne do otroctva namiesto neho.",
            story: "Júda prosí, aby mohol zostať v otroctve namiesto Benjamína, pretože smrť chlapca by zlomila srdce vášmu otcovi Jakubovi.",
            choices: [
                { text: "Vidíš úprimnú zmenu srdca a obetu – rozhodneš sa odhaliť pravdu.", wisdom: 12, faith: 14, rule: 8 },
                { text: "Prijmeš Júdu ako otroka a Benjamína pošleš preč, aby si otestoval ich odvahu ešte viac.", wisdom: -4, faith: -6, rule: 4 },
                { text: "Povieš, že potrestáš len vinníka, u ktorého sa pohár našiel.", wisdom: 2, faith: -4, rule: 6 }
            ]
        },
        {
            chapter: "Genezis 45–50 • Otázka 10",
            question: "Otec Jakub zomrel a bratia sa boja pomsty. Ako uzavrieš príbeh svojej rodiny?",
            story: "Bratia ti posielajú odkaz s prosbou o odpustenie a sami prichádzajú s obavou, že im teraz vrátiš všetko zlé.",
            choices: [
                { text: "Odpustíš im z celého srdca: čo vy ste zamýšľali na zlé, Boh obrátil na dobré.", wisdom: 14, faith: 16, rule: 12 },
                { text: "Odpustíš im, no ponecháš si nad nimi prísny dohľad do konca života.", wisdom: 6, faith: 4, rule: 8 },
                { text: "Pripomenieš im každú krivdu z minulosti, nech nikdy nezabudnú.", wisdom: -10, faith: -10, rule: -6 }
            ]
        }
    ];

    function playSummarySpeech() {
        const statusEl = document.getElementById("audio-status");
        const text = document.getElementById("summary-text").innerText;

        if (!("speechSynthesis" in window)) {
            statusEl.innerText = "Tvoj prehliadač nepodporuje hlasové čítanie – prečítaj si text vyššie.";
            return;
        }

        window.speechSynthesis.cancel();
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = "sk-SK";
        utterance.rate = 0.98;

        utterance.onstart = () => {
            statusEl.innerText = "Čítam text...";
        };
        utterance.onend = () => {
            statusEl.innerText = "Čítanie dokončené.";
        };
        utterance.onerror = () => {
            statusEl.innerText = "Nepodarilo sa spustiť hlasové čítanie.";
        };

        window.speechSynthesis.speak(utterance);
    }

    function stopSpeech() {
        if ("speechSynthesis" in window) {
            window.speechSynthesis.cancel();
        }
        const statusEl = document.getElementById("audio-status");
        if (statusEl) {
            statusEl.innerText = "Čítanie zastavené.";
        }
    }

    function selectMode(modeKey, element) {
        selectedMode = modeKey;
        document.querySelectorAll(".mode-card").forEach(card => card.classList.remove("active"));
        element.classList.add("active");
    }

    function startGame() {
        stopSpeech();
        stats = { ...modes[selectedMode] };
        currentIndex = 0;

        document.getElementById("lobby-screen").classList.add("hidden");
        document.getElementById("end-screen").classList.add("hidden");
        document.getElementById("game-screen").classList.remove("hidden");

        updateStatsUI();
        renderQuestion();
    }

    function backToLobby() {
        stopSpeech();
        document.getElementById("game-screen").classList.add("hidden");
        document.getElementById("end-screen").classList.add("hidden");
        document.getElementById("lobby-screen").classList.remove("hidden");
    }

    function updateStatsUI() {
        document.getElementById("stat-wisdom").innerText = stats.wisdom;
        document.getElementById("stat-faith").innerText = stats.faith;
        document.getElementById("stat-rule").innerText = stats.rule;
    }

    function renderQuestion() {
        if (currentIndex >= questions.length) {
            showEnding();
            return;
        }

        const q = questions[currentIndex];
        document.getElementById("chapter-badge").innerText = q.chapter;
        document.getElementById("step-text").innerText = `Otázka ${currentIndex + 1} / ${questions.length}`;
        document.getElementById("progress-bar").style.width = `${((currentIndex + 1) / questions.length) * 100}%`;
        document.getElementById("question-heading").innerText = q.question;
        document.getElementById("story-text").innerText = q.story;

        const choicesBox = document.getElementById("choices-box");
        choicesBox.innerHTML = "";

        q.choices.forEach(choice => {
            const btn = document.createElement("button");
            btn.className = "choice-btn";
            btn.innerText = choice.text;
            btn.onclick = () => {
                stats.wisdom += choice.wisdom;
                stats.faith += choice.faith;
                stats.rule += choice.rule;
                updateStatsUI();
                currentIndex++;
                renderQuestion();
            };
            choicesBox.appendChild(btn);
        });
    }

    function showEnding() {
        document.getElementById("game-screen").classList.add("hidden");
        document.getElementById("end-screen").classList.remove("hidden");

        document.getElementById("end-wisdom").innerText = stats.wisdom;
        document.getElementById("end-faith").innerText = stats.faith;
        document.getElementById("end-rule").innerText = stats.rule;

        const total = stats.wisdom + stats.faith + stats.rule;
        let title = "";
        let desc = "";

        if (total >= 135 && stats.faith >= 55) {
            title = "Múdry záchranca Egypta a zjednotiteľ rodiny";
            desc = "Prešiel si jamou, otroctvom aj väzením bez toho, aby ťa zlomila zatrpknutosť. Zachránil si Egypt pred hladomorom a odpustil bratom tak, že z ťažkých čias vznikla nová nádej pre celý rod.";
        } else if (total >= 75) {
            title = "Prísny, ale schopný miestodržiteľ";
            desc = "Egypt pod tvojím vedením prežil hladomor a tvoje rozhodnutia mali váhu. Niektoré rany z minulosti však ostali citlivé a vzťahy v rodine si musel vybojovať krok za krokom.";
        } else {
            title = "Ťažká cesta cez púšť";
            desc = "Skúšky a krivdy zanechali na tvojej ceste výrazné stopy. Príbeh ukazuje, aké ťažké je udržať si dôveru, múdrosť a pokoj, keď okolnosti idú proti tebe.";
        }

        document.getElementById("ending-title").innerText = title;
        document.getElementById("ending-desc").innerText = desc;
    }
</script>

</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def serve_game():
    return HTML_CONTENT
