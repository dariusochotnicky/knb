from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

HTML_CONTENT = """
<!DOCTYPE html>
<html lang="sk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jozef: Endgame (Genesis x Marvel)</title>
    <style>
        :root {
            --bg: #0d0f14;
            --card: #171b24;
            --gold: #f5b942;
            --red: #e62429;
            --purple: #7b2cbf;
            --text: #e2e8f0;
        }
        body {
            background-color: var(--bg);
            color: var(--text);
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            padding: 20px;
        }
        .game-container {
            background-color: var(--card);
            border: 2px solid #2d3748;
            border-radius: 12px;
            max-width: 700px;
            width: 100%;
            padding: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.7);
        }
        h1 {
            color: var(--gold);
            text-align: center;
            margin-top: 0;
            text-transform: uppercase;
            letter-spacing: 2px;
        }
        .stats {
            display: flex;
            justify-content: space-around;
            background: #0d0f14;
            padding: 12px;
            border-radius: 8px;
            margin-bottom: 25px;
            border: 1px solid #2d3748;
            font-weight: bold;
        }
        .stat-val { color: var(--gold); }
        .chapter-badge {
            background: var(--red);
            color: white;
            padding: 4px 10px;
            border-radius: 4px;
            font-size: 0.85em;
            font-weight: bold;
            text-transform: uppercase;
        }
        .story-text {
            font-size: 1.15em;
            line-height: 1.6;
            margin: 20px 0;
        }
        .quote-box {
            border-left: 4px solid var(--purple);
            background: rgba(123, 44, 191, 0.15);
            padding: 12px 15px;
            font-style: italic;
            margin-bottom: 25px;
            color: #d8b4fe;
        }
        .choices {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }
        button {
            background: #232936;
            color: white;
            border: 1px solid #4a5568;
            padding: 15px;
            border-radius: 8px;
            font-size: 1em;
            cursor: pointer;
            text-align: left;
            transition: all 0.2s;
        }
        button:hover {
            background: var(--gold);
            color: #0d0f14;
            font-weight: bold;
            border-color: var(--gold);
        }
        .restart-btn {
            background: var(--red);
            text-align: center;
            font-weight: bold;
            margin-top: 20px;
        }
    </style>
</head>
<body>

<div class="game-container">
    <h1>Jozef: Endgame</h1>
    
    <div class="stats">
        <div>Múdrosť: <span id="wisdom" class="stat-val">10</span></div>
        <div>Viera: <span id="faith" class="stat-val">10</span></div>
        <div>Marvel Karma: <span id="karma" class="stat-val">0</span></div>
    </div>

    <div id="game-area">
        <span id="chapter" class="chapter-badge">Genezis 37</span>
        <p id="story" class="story-text"></p>
        <div id="quote" class="quote-box"></div>
        <div id="choices" class="choices"></div>
    </div>
</div>

<script>
    let stats = { wisdom: 10, faith: 10, karma: 0 };
    let currentScene = 0;

    const scenes = [
        {
            chapter: "Genezis 37: Zrada",
            story: "Otec Jakub ti daroval pestrý plášť a ty si mal sen, že sa ti bratia poklonia. Bratia na teba žiarlia, prepadnú ťa pri studni a chcú ťa predať do otroctva do Egypta.",
            quote: "Bratia si myslia, že zbaviť sa ťa je „malá cena za spásu“ ich pokoja.",
            choices: [
                { text: "Prijmeš svoj osud s pokorou a dôveruješ, že to má vyšší zmysel.", wisdom: 5, faith: 10, karma: 10, next: 1 },
                { text: "Nadávaš im a sľubuješ im krutú pomstu, keď sa raz vrátiš.", wisdom: -5, faith: -5, karma: -10, next: 1 }
            ]
        },
        {
            chapter: "Genezis 39–40: Skúška v Egypte",
            story: "V Egypte slúžiš u Putifara. Jeho žena ťa falošne obviní a končíš v temnom väzení. Spoluväzni (čašník a pekár) majú zvláštne sny a prosia ťa o pomoc.",
            quote: "Za mrežami ti ostáva len tiché odhodlanie: „Toto dokážem robiť celý deň.“",
            choices: [
                { text: "Vyložíš im sny pravdivo a poprosíš čašníka, aby si na teba spomenul.", wisdom: 10, faith: 10, karma: 10, next: 2 },
                { text: "Odmietneš im pomôcť, pretože si zatrpknutý z nespravodlivosti.", wisdom: -10, faith: -10, karma: -5, next: 2 }
            ]
        },
        {
            chapter: "Genezis 41: Vzostup k moci",
            story: "Po dvoch rokoch má faraón desivý sen o 7 tučných a 7 chudých kravách. Privedú ťa pred neho. Faraón hľadá niekoho, kto zachráni Egypt pred hladomorom.",
            quote: "Uvedomuješ si, že „s veľkou mocou prichádza veľká zodpovednosť.“",
            choices: [
                { text: "Navrhneš plán šetrenia obilia a staneš sa správcom celého Egypta.", wisdom: 15, faith: 10, karma: 15, next: 3 },
                { text: "Využiješ moc na to, aby si zbohatol na úkor chudobných.", wisdom: 0, faith: -15, karma: -20, next: 3 }
            ]
        },
        {
            chapter: "Genezis 42–44: Návrat bratov",
            story: "Udrel hladomor. Do Egypta prichádzajú tvoji bratia kúpiť obilie. Nespoznajú ťa a poklonia sa ti až po zem. Máš ich v hrsti.",
            quote: "Môžu sa toho „báť, utekať pred tým, osud aj tak dorazí.“",
            choices: [
                { text: "Podrobíš ich skúške so strieborným pohárom, aby si zistil, či sa zmenili.", wisdom: 15, faith: 5, karma: 10, next: 4 },
                { text: "Okamžite ich dáš uväzniť na doživotie ako odplatu za studňu.", wisdom: -10, faith: -10, karma: -25, next: 4 }
            ]
        },
        {
            chapter: "Genezis 45–50: Endgame",
            story: "Brat Júda sa obetavo ponúkne do otroctva namiesto najmladšieho Benjamína. Vidíš, že tvoji bratia oľutovali svoje činy.",
            quote: "Teraz sa ukáže, že „hrdinov nerobia schopnosti, ale cesty, ktoré si vyberú.“",
            choices: [
                { text: "Odhalíš im svoju totožnosť, odpustíš im a zachrániš celú rodinu.", wisdom: 20, faith: 20, karma: 25, next: 5 },
                { text: "Necháš ich v strachu a vyženieš ich späť do hladomoru.", wisdom: -15, faith: -20, karma: -30, next: 5 }
            ]
        }
    ];

    function renderScene() {
        if (currentScene >= scenes.length) {
            showEnding();
            return;
        }
        const s = scenes[currentScene];
        document.getElementById("chapter").innerText = s.chapter;
        document.getElementById("story").innerText = s.story;
        document.getElementById("quote").innerText = s.quote;

        const choicesDiv = document.getElementById("choices");
        choicesDiv.innerHTML = "";

        s.choices.forEach(c => {
            const btn = document.createElement("button");
            btn.innerText = c.text;
            btn.onclick = () => {
                stats.wisdom += c.wisdom;
                stats.faith += c.faith;
                stats.karma += c.karma;
                updateStats();
                currentScene = c.next;
                renderScene();
            };
            choicesDiv.appendChild(btn);
        });
    }

    function updateStats() {
        document.getElementById("wisdom").innerText = stats.wisdom;
        document.getElementById("faith").innerText = stats.faith;
        document.getElementById("karma").innerText = stats.karma;
    }

    function showEnding() {
        document.getElementById("chapter").innerText = "Koniec príbehu";
        const choicesDiv = document.getElementById("choices");
        choicesDiv.innerHTML = "";

        let endingTitle = "";
        let endingQuote = "";

        if (stats.karma >= 40) {
            endingTitle = "SKUTOČNÝ AVENGER EGYPTA: Odpustil si bratom a zachránil si svoj rod pred hladomorom. Zlo sa premenilo na dobro.";
            endingQuote = "„Dokonale vyvážené, ako by všetko malo byť.“ Milujeme tento príbeh 3000.";
        } else if (stats.karma >= 0) {
            endingTitle = "STRÁŽCA ROVNOVÁHY: Prežil si skúšky, stal si sa mocným vládcom, no tvoje srdce ostalo opatrné.";
            endingQuote = "„Najťažšie voľby si vyžadujú najsilnejšiu vôľu.“";
        } else {
            endingTitle = "TEMNÝ VLÁDCA NÍLU: Moc ťa pohltila. Pomstil si sa, no ostal si na tróne úplne sám.";
            endingQuote = "„Bol som... neodvratný.“";
        }

        document.getElementById("story").innerText = endingTitle;
        document.getElementById("quote").innerText = endingQuote;

        const restartBtn = document.createElement("button");
        restartBtn.innerText = "Hrať znova";
        restartBtn.className = "restart-btn";
        restartBtn.onclick = () => {
            stats = { wisdom: 10, faith: 10, karma: 0 };
            currentScene = 0;
            updateStats();
            renderScene();
        };
        choicesDiv.appendChild(restartBtn);
    }

    renderScene();
</script>

</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def serve_game():
    return HTML_CONTENT
