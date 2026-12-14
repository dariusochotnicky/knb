const STORAGE_KEY = "jozef_game_save_v10";
const STORY_TIMED_LIMIT = 15;
const EXAM_TIME_LIMIT = 60;

const modes = {
    balanced: { wisdom: 10, faith: 10, rule: 10, timed: false },
    wise:     { wisdom: 20, faith: 10, rule: 12, timed: false },
    hard:     { wisdom: 5,  faith: 5,  rule: 5,  timed: false },
    timed:    { wisdom: 10, faith: 10, rule: 10, timed: true  }
};

const MAP_LOCATIONS = [
    {
        id: "home",
        x: 52,
        y: 40,
        color: "#e6b85c",
        title: { sk: "Jakubov domov v Kanaáne", en: "Jacob's Home in Canaan" },
        desc: {
            sk: "Rodinný tábor a stany Jakuba. Tu otec daroval Jozefovi pestrý plášť, tu Jozef rozprával svoje sny a neskôr sem prišla správa o údajnej smrti syna aj správa, že v Egypte je obilie.",
            en: "Jacob's family camp and tents. Here Jacob gave Joseph his ornate coat, Joseph shared his dreams, and later word arrived of his supposed death and of grain in Egypt."
        },
        charNotes: {
            joseph: { sk: "Jozef tu vyrastal v otcovej priazni a sníval o budúcich zmenách.", en: "Joseph grew up here in his father's favor and dreamed of what lay ahead." },
            jacob: { sk: "Jakub tu mal Jozefa najradšej a dlho smútil nad jeho stratou.", en: "Jacob cherished Joseph most here and grieved deeply over his loss." },
            brothers: { sk: "Bratia tu cítili rastúcu žiarlivosť a neskôr sa odtiaľ vydali po obilie.", en: "The brothers felt growing jealousy here and later set out from here for grain." }
        },
        miniEvents: [
            {
                id: "home_1",
                badge: { sk: "Minievent • Kanaán", en: "Mini-Event • Canaan" },
                title: { sk: "Rozhovor o snoch pri rodinnom ohni", en: "Talking Over Dreams by the Campfire" },
                story: {
                    sk: "Pred odchodom za bratmi sa ťa otec pýta, ako upokojiť napätie doma po tvojich snoch.",
                    en: "Before you head out to your brothers, your father asks how to ease tension at home after your dreams."
                },
                choices: [
                    {
                        text: { sk: "Povedať, že sny necháš na Boží čas a neurýchľuješ spory.", en: "Say you leave dreams to God's timing and won't force arguments." },
                        outcome: { sk: "Otec prikyvuje a napätie v tábore aspoň na chvíľu poľaví.", en: "Your father nods and tension in camp eases for the moment." }
                    },
                    {
                        text: { sk: "Trvať na tom, že bratia musia uznať význam tvojich snov hneď.", en: "Insist your brothers must acknowledge your dreams right now." },
                        outcome: { sk: "Starší bratia sa stiahnu ešte chladnejšie bokom.", en: "Your older brothers pull back even more coldly." }
                    }
                ]
            },
            {
                id: "home_2",
                badge: { sk: "Minievent • Kanaán", en: "Mini-Event • Canaan" },
                title: { sk: "Rozhodnutie o druhej ceste do Egypta", en: "Deciding on the Second Journey to Egypt" },
                story: {
                    sk: "Zásoby obilia doma klesajú, no egyptský správca žiada, aby s bratmi prišiel aj najmladší Benjamín.",
                    en: "Grain stores at home are running low, yet Egypt's governor demands youngest brother Benjamin accompany them."
                },
                choices: [
                    {
                        text: { sk: "Júda sa zaručí vlastným životom za Benjamínov bezpečný návrat.", en: "Judah pledges his own life for Benjamin's safe return." },
                        outcome: { sk: "Jakub napokon súhlasí a požehná synom na cestu s darmi.", en: "Jacob finally agrees and blesses his sons for the trip with gifts." }
                    },
                    {
                        text: { sk: "Odkladať cestu, kým sa neminú posledné zrná v stanoch.", en: "Delay the trip until the very last grain in the tents runs out." },
                        outcome: { sk: "Odklad len zväčšuje hlad a rodina aj tak musí vyraziť.", en: "Delay only deepens hunger, and the family must set out anyway." }
                    }
                ]
            }
        ]
    },
    {
        id: "dothan",
        x: 118,
        y: 36,
        color: "#d97b54",
        title: { sk: "Pastviny pri Dótane (Jama)", en: "Pastures at Dothan (The Pit)" },
        desc: {
            sk: "Miesto, kde bratia pásli stáda a kam otec poslal Jozefa. Bratia sa proti nemu vzbúrili, hodili ho do prázdnej jamy a predali obchodníkom smerujúcim do Egypta.",
            en: "Where the brothers herded flocks and Jacob sent Joseph. The brothers turned on him, threw him into a pit, and sold him to merchants bound for Egypt."
        },
        charNotes: {
            joseph: { sk: "Kľúčový pád do jamy a začiatok cesty do egyptského otroctva.", en: "The pivotal drop into the pit and the start of the road to Egypt." },
            jacob: { sk: "Jakub sa o tom dozvedel len cez zakrvavený Jozefov plášť.", en: "Jacob learned of it only through Joseph's blood-stained coat." },
            brothers: { sk: "Bratia tu vykonali zradu, ktorú si neskôr vyčítali v Egypte.", en: "The brothers committed the betrayal here that weighed on them later in Egypt." }
        },
        miniEvents: [
            {
                id: "dothan_1",
                badge: { sk: "Minievent • Dótan", en: "Mini-Event • Dothan" },
                title: { sk: "Karavána na ceste do Egypta", en: "Caravan on the Road to Egypt" },
                story: {
                    sk: "Na obzore sa objavia obchodníci a ty stojíš pred rozhodnutím, ako prijať zmenu osudu.",
                    en: "Merchants appear on the horizon as you face a sudden shift in your path."
                },
                choices: [
                    {
                        text: { sk: "Zachovať pokoj a dôveru, že ťa Boh neopustí ani v cudzine.", en: "Keep composure and trust that God will not leave you abroad." },
                        outcome: { sk: "Aj na ťažkej ceste si udržíš jasnú myseľ.", en: "Even on a hard road you keep a clear mind." }
                    },
                    {
                        text: { sk: "Zatvrdnúť voči každému, koho na ceste stretneš.", en: "Harden yourself against everyone you meet along the way." },
                        outcome: { sk: "Zatrpknutosť ti sťažuje nadviazať spoľahlivé vzťahy.", en: "Bitterness makes it harder to build trust." }
                    }
                ]
            },
            {
                id: "dothan_2",
                badge: { sk: "Minievent • Dótan", en: "Mini-Event • Dothan" },
                title: { sk: "Rúbenov návrh pri prázdnej cisterne", en: "Reuben's Proposal at the Empty Cistern" },
                story: {
                    sk: "Niektorí bratia chcú Jozefa zabiť, no Rúben navrhne hodiť ho bez preliatia krvi do prázdnej jamy.",
                    en: "Some brothers want to kill Joseph, while Reuben urges throwing him into an empty cistern without shedding blood."
                },
                choices: [
                    {
                        text: { sk: "Zastaviť krviprelievanie a hľadať cestu, ako ho neskôr vyslobodiť.", en: "Halt bloodshed and look for a way to rescue him later." },
                        outcome: { sk: "Jozef ostáva nažive, hoci ho neskôr predajú karaváne.", en: "Joseph survives, though he is soon sold to the passing caravan." }
                    },
                    {
                        text: { sk: "Nechávať rozhodnutie len na najprudkejších z bratov.", en: "Leave the decision solely to the fiercest among the brothers." },
                        outcome: { sk: "Hnev by viedol k nenapraviteľnému činu.", en: "Anger would have led to an irreversible tragedy." }
                    }
                ]
            }
        ]
    },
    {
        id: "potiphar",
        x: 192,
        y: 84,
        color: "#74d680",
        title: { sk: "Putifarov dom v Egypte", en: "Potiphar's House in Egypt" },
        desc: {
            sk: "Dom vysokého faraónovho hodnostára Putifara. Jozefovi sa darilo, stal sa správcom celého domu, no po odmietnutí Putifarovej ženy bol krivo obvinený a uväznený.",
            en: "The estate of Pharaoh's high official Potiphar. Joseph prospered and managed the household, but after refusing Potiphar's wife he was falsely accused and imprisoned."
        },
        charNotes: {
            joseph: { sk: "Jozef tu preukázal spoľahlivosť aj vernosť svedomiu tvárou v tvár pokušeniu.", en: "Joseph showed both dependability and loyalty to conscience amid temptation." },
            jacob: { sk: "Jakub vtedy veril, že Jozef je už dávno mŕtvy.", en: "Jacob believed at this time that Joseph was already dead." },
            brothers: { sk: "Bratia zatiaľ netušili, že Jozef žije v egyptskej domácnosti.", en: "The brothers had no idea Joseph was alive in an Egyptian household." }
        },
        miniEvents: [
            {
                id: "potiphar_1",
                badge: { sk: "Minievent • Putifarov dom", en: "Mini-Event • Potiphar's House" },
                title: { sk: "Skúška dôvery pri správe domu", en: "Test of Trust in Household Stewardship" },
                story: {
                    sk: "Putifar ti zveril kľúče a zásoby domu. Ako nastavíš pravidlá pre služobníctvo?",
                    en: "Potiphar entrusts keys and household stores to you. How do you set rules for the staff?"
                },
                choices: [
                    {
                        text: { sk: "Jasné záznamy, spravodlivosť a žiadne skratky na úkor domu.", en: "Clear records, fairness, and no shortcuts at the house's expense." },
                        outcome: { sk: "Dom prosperuje a tvoja spoľahlivosť je neprehliadnuteľná.", en: "The household thrives and your reliability stands out." }
                    },
                    {
                        text: { sk: "Prílišná prísnosť bez vysvetlenia dôvodov.", en: "Strictness without explaining why rules matter." },
                        outcome: { sk: "Poriadok funguje, ale ľudia pracujú len zo strachu.", en: "Order holds, though people work only out of fear." }
                    }
                ]
            },
            {
                id: "potiphar_2",
                badge: { sk: "Minievent • Putifarov dom", en: "Mini-Event • Potiphar's House" },
                title: { sk: "Verné svedomie pred krivým obvinením", en: "Clear Conscience Before False Accusation" },
                story: {
                    sk: "Aj keď vieš, že odmietnutie prinesie pomstu a väzenie, ostávaš verný svojmu pánovi a Bohu.",
                    en: "Even knowing refusal will bring retaliation and prison, you stay faithful to your master and God."
                },
                choices: [
                    {
                        text: { sk: "Zachovať čisté svedomie bez ohľadu na stratu postavenia.", en: "Keep a clean conscience regardless of losing your post." },
                        outcome: { sk: "Končíš vo väzení, no aj tam si získaš rešpekt veliteľa.", en: "You end up in prison, yet even there you earn the warden's trust." }
                    },
                    {
                        text: { sk: "Hľadať výhovorky, ktoré by zakryli pravdu.", en: "Look for excuses that blur the truth." },
                        outcome: { sk: "Kompromis so svedomím by oslabil tvoju vnútornú silu.", en: "Compromising conscience would weaken your inner strength." }
                    }
                ]
            }
        ]
    },
    {
        id: "prison_court",
        x: 256,
        y: 54,
        color: "#ffd37a",
        title: { sk: "Väzenie a faraónov dvor", en: "Royal Prison & Pharaoh's Court" },
        desc: {
            sk: "Vo väzení Jozef správne vyložil sny čašníka a pekára. Po dvoch rokoch predviedli Jozefa pred faraóna, vyložil jeho sny o kravách a klasoch a stal sa správcom celého Egypta.",
            en: "In prison Joseph interpreted the cupbearer's and baker's dreams. Two years later he stood before Pharaoh, interpreted the dreams of cows and grain, and became ruler over Egypt."
        },
        charNotes: {
            joseph: { sk: "Najvýraznejší obrat Jozefovho života – z väzenia priamo k moci v Egypte.", en: "The sharpest turn in Joseph's life – from prison straight to authority in Egypt." },
            jacob: { sk: "Jakub neskôr prišiel do Egypta a opäť objal Jozefa.", en: "Jacob later traveled to Egypt and embraced Joseph once more." },
            brothers: { sk: "Bratia sa neskôr poklonili pred týmto mocným správcom Egypta.", en: "The brothers later bowed down before this powerful ruler of Egypt." }
        },
        miniEvents: [
            {
                id: "prison_1",
                badge: { sk: "Minievent • Faraónov dvor", en: "Mini-Event • Pharaoh's Court" },
                title: { sk: "Pred faraónom po dvoch rokoch čakania", en: "Before Pharaoh After Two Years of Waiting" },
                story: {
                    sk: "Faraón sa pýta, či naozaj dokážeš vyložiť jeho sny o siedmich kravách a klasoch.",
                    en: "Pharaoh asks whether you can truly interpret his dreams of seven cows and grain heads."
                },
                choices: [
                    {
                        text: { sk: "Priznáš, že pravý výklad dáva Boh, a ponúkneš jasný význam.", en: "Credit God with true interpretation and give a clear meaning." },
                        outcome: { sk: "Faraón ocení tvoju úprimnosť aj rozvahu.", en: "Pharaoh values both your candor and composure." }
                    },
                    {
                        text: { sk: "Pripíšeš úspech len vlastnému talentu a skúsenostiam.", en: "Credit only your own skill and experience." },
                        outcome: { sk: "Výklad je presný, no chýba mu pokora pred panovníkom.", en: "The interpretation is sound, yet lacks humility before the king." }
                    }
                ]
            },
            {
                id: "prison_2",
                badge: { sk: "Minievent • Kráľovské väzenie", en: "Mini-Event • Royal Prison" },
                title: { sk: "Všímavosť voči smutným spoluväzňom", en: "Noticing Troubled Fellow Prisoners" },
                story: {
                    sk: "Ráno si všimneš, že faraónov čašník a pekár sú skľúčení po nočných snoch.",
                    en: "In the morning you notice Pharaoh's cupbearer and baker looking downcast after nightly dreams."
                },
                choices: [
                    {
                        text: { sk: "Prihovoriť sa im, vypočuť ich a poctivo vyložiť oba sny.", en: "Speak kindly to them, listen, and honestly interpret both dreams." },
                        outcome: { sk: "Práve tento krok ti o dva roky otvorí dvere k faraónovi.", en: "This very step opens Pharaoh's doors to you two years later." }
                    },
                    {
                        text: { sk: "Starať sa len o seba a nezaoberať sa cudzími starosťami.", en: "Focus only on yourself and ignore others' troubles." },
                        outcome: { sk: "Nikto na dvore by sa o tvojom dare nedozvedel.", en: "No one at court would ever learn of your gift." }
                    }
                ]
            }
        ]
    },
    {
        id: "granaries",
        x: 242,
        y: 132,
        color: "#8ab6ff",
        title: { sk: "Sýpky a cesta hladomoru", en: "Granaries & The Famine Route" },
        desc: {
            sk: "Sýpky plné obilia zo siedmich úrodných rokov, ktoré zachránili ľudí počas siedmich rokov hladomoru. Sem prišli bratia po obilie a prebehla skúška so strieborným pohárom a Júdovou obetou.",
            en: "Granaries stocked during seven plenty years that sustained people through seven famine years. The brothers came here for grain, leading to the silver cup test and Judah's plea."
        },
        charNotes: {
            joseph: { sk: "Jozef tu spravoval zásoby, preveril bratov a napokon im odpustil.", en: "Joseph managed grain reserves here, tested his brothers, and forgave them." },
            jacob: { sk: "Jakub poslal synov po obilie a napokon sa presťahoval do Egypta.", en: "Jacob sent his sons for grain and eventually moved his household to Egypt." },
            brothers: { sk: "Bratia tu zažili stretnutie so správcom, Júda ponúkol seba a nastalo zmierenie.", en: "The brothers faced the governor here, Judah offered himself, and reconciliation followed." }
        },
        miniEvents: [
            {
                id: "granaries_1",
                badge: { sk: "Minievent • Sýpky", en: "Mini-Event • Granaries" },
                title: { sk: "Rozdeľovanie zásob v čase hladomoru", en: "Distributing Grain During Famine" },
                story: {
                    sk: "Pred sýpkami stoja ľudia z rôznych krajín, ktorí prosia o obilie pre svoje rodiny.",
                    en: "People from nearby lands stand before the granaries seeking grain for their families."
                },
                choices: [
                    {
                        text: { sk: "Rozdeľovať obilie spravodlivo a s dohľadom nad dlhodobými zásobami.", en: "Distribute grain fairly while guarding long-term reserves." },
                        outcome: { sk: "Zásoby vydržia dlhšie a pomoc sa dostane ku kľúčovým rodinám.", en: "Reserves last longer and relief reaches families in need." }
                    },
                    {
                        text: { sk: "Vydať obilie bez evidencie všetkým naraz.", en: "Hand out grain without tracking to everyone at once." },
                        outcome: { sk: "Okamžitá úľava, ale zásoby by sa minuli príliš rýchlo.", en: "Immediate relief, yet reserves would run low too fast." }
                    }
                ]
            },
            {
                id: "granaries_2",
                badge: { sk: "Minievent • Sýpky", en: "Mini-Event • Granaries" },
                title: { sk: "Skúška so strieborným pohárom a zmierenie", en: "The Silver Cup Test and Reconciliation" },
                story: {
                    sk: "Bratia sa vrátili so strieborným pohárom nájdeným u Benjamína a Júda prosí za starého otca.",
                    en: "The brothers return after the silver cup is found with Benjamin, and Judah pleads for their aging father."
                },
                choices: [
                    {
                        text: { sk: "Ukončiť skúšku, dať sa bratom poznať a objať ich s odpustením.", en: "End the test, reveal yourself, and embrace them with forgiveness." },
                        outcome: { sk: "Slzy zmierenia spoja rozdelenú rodinu do nového začiatku.", en: "Tears of reconciliation unite the divided family for a new start." }
                    },
                    {
                        text: { sk: "Ponechať si masku prísneho cudzinca ešte dlhší čas.", en: "Keep the mask of a stern stranger even longer." },
                        outcome: { sk: "Zbytočný strach by len predĺžil bolesť otca Jakuba.", en: "Needless fear would only prolong father Jacob's sorrow." }
                    }
                ]
            }
        ]
    }
];

const CHARACTERS = {
    joseph: {
        id: "joseph",
        color: "#f2ebd9",
        hairColor: "#4a2c18",
        skinColor: "#e6b38a",
        legColor: "#2d3a4b",
        hasCoat: true,
        startX: 56,
        startY: 44,
        name: { sk: "Jozef", en: "Joseph" },
        momentTitle: { sk: "Najvýznamnejší moment", en: "Defining Moment" },
        momentText: {
            sk: "Výklad faraónových snov a odpustenie bratom v Egypte – keď z väzenia vystúpil na správcu a zmenil rodinnú zradu na záchranu.",
            en: "Interpreting Pharaoh's dreams and forgiving his brothers in Egypt – rising from prison to governor and turning family betrayal into survival."
        }
    },
    jacob: {
        id: "jacob",
        color: "#9e7b56",
        hairColor: "#cfc7ba",
        skinColor: "#dfb088",
        legColor: "#3b3229",
        hasCoat: false,
        startX: 48,
        startY: 48,
        name: { sk: "Jakub", en: "Jacob" },
        momentTitle: { sk: "Najvýznamnejší moment", en: "Defining Moment" },
        momentText: {
            sk: "Keď v starobe zistil, že jeho milovaný Jozef žije a je správcom Egypta, a znova ho objal pred odchodom rodiny do Egypta.",
            en: "Discovering in his old age that beloved Joseph was alive and ruling Egypt, and embracing him again before the family settled in Egypt."
        }
    },
    brothers: {
        id: "brothers",
        color: "#b85d3b",
        hairColor: "#3b2314",
        skinColor: "#dda87e",
        legColor: "#2c2824",
        hasCoat: false,
        startX: 112,
        startY: 44,
        name: { sk: "Bratia", en: "The Brothers" },
        momentTitle: { sk: "Najvýznamnejší moment", en: "Defining Moment" },
        momentText: {
            sk: "Júdova obeta namiesto Benjamína v Egypte – keď bratia ukázali úprimnú zmenu a starosť o otca namiesto niekdajšej žiarlivosti.",
            en: "Judah offering himself in Benjamin's place in Egypt – showing genuine change and care for their father instead of past jealousy."
        }
    }
};

const i18n = {
    sk: {
        topRef: "Genezis 37 • 39–50",
        title: "Jozef: Cesta z jamy na trón",
        lead: "Vitaj v lobby. Prejdi 10 obmenených situácií z kapitol o Jozefovi, preskúmaj pixelovanú mapu vo Free Play, prečítaj si skrátené kapitoly alebo si otestuj prehľad v skúšobnej písomke.",
        tabLobby: "Lobby",
        tabFreeplay: "Free Play (Mapa)",
        tabChapters: "Prečítať skrátené kapitoly",
        tabExam: "Skúšobná písomka",
        tabMinigame: "Minihra zvitky",
        playerNameLabel: "Meno / prezývka:",
        playerNamePlaceholder: "Napr. Jozef alebo nechaj prázdne",
        playerPrefix: "Hráč",
        defaultPlayerName: "Anonym",
        fpCharPrefix: "Postava",
        fpExploredFormat: (done, total) => `Preskúmané udalosti: ${done} / ${total}`,
        fpEventCounterFormat: (cur, total) => `Udalosť ${cur} / ${total}`,
        fpMoveHint: "Pohyb: Šípky / WASD alebo klik na miesto na mape",
        btnExploreLoc: "Preskúmať miesto",
        btnNextEvent: "Ďalší minievent",
        btnReadLoc: "Vypočuť miesto",
        btnListenChapter: "Vypočuť kapitolu",
        btnStopChapter: "Zastaviť",
        btnPlayAll: "Prehrať celý príbeh",
        btnStopAll: "Zastaviť čítanie",
        btnStartFromChapters: "Prejsť na hru",
        serverBoardTitle: "Posledné výsledky na serveri",
        filterAll: "Všetko",
        filterStory: "Príbeh",
        filterExam: "Písomka",
        badgeStory: "Príbeh",
        badgeExam: "Písomka",
        serverBoardEmpty: "Zatiaľ nie sú uložené žiadne výsledky pre tento filter.",
        serverBoardItem: (item) => {
            const isExam = item.ending_code === "exam_result" || String(item.mode || "").includes("exam");
            const scoreLabel = isExam ? `${item.total_score}% (${item.wisdom}/${item.faith})` : `${item.total_score} b.`;
            return `${item.player_name || "Anonym"} — ${item.ending_title} — ${scoreLabel}`;
        },
        examInfoTitle: "Skúšobná písomka z kapitol o Jozefovi (12 otázok • 60 s na otázku)",
        examInfoDesc: "Rozšírená testová písomka z kapitol Genezis 37 a 39–50. Na každú otázku máš 60 sekúnd, poradie otázok aj odpovedí sa vždy premieša a na konci si môžeš jedným klikom zopakovať len nesprávne otázky.",
        btnStartExam: "Spustiť skúšobnú písomku",
        btnRetryWrong: "Precvičiť len nesprávne otázky",
        examModeLabel: "Písomka Jozef (60 s / otázka)",
        examRetryModeLabel: "Oprava nesprávnych otázok",
        examEndTop: "Výsledok skúšobnej písomky",
        examScoreSummary: (pct, correctCount, totalCount) => `Správne odpovede: ${correctCount}/${totalCount} (${pct}%)`,
        examAccuracyLabel: (pct, correctCount, totalCount) => `Úspešnosť: ${pct}% (${correctCount}/${totalCount} správne)`,
        weakHeading: "Otázky na zopakovanie",
        recommendedChoicePrefix: "Správna odpoveď",
        correctBadge: "Správne",
        incorrectBadge: "Nesprávne",
        examGrades: [
            { minPct: 85, grade: "Výborný (1)", title: "Výborný prehľad v kapitolách o Jozefovi", desc: "S istotou si odpovedal na väčšinu otázok z Genezis 37 a 39–50." },
            { minPct: 65, grade: "Chválitebný (2)", title: "Dobrá znalosť Jozefovho príbehu", desc: "Väčšinu otázok si zvládol správne; pozri si otázky na zopakovanie." },
            { minPct: 45, grade: "Dobrý (3)", title: "Pevný základ, priestor na zlepšenie", desc: "Hlavné udalosti poznáš, oplatí sa ešte prejsť detaily z kapitol." },
            { minPct: 0, grade: "Potrebuje zopakovanie", title: "Oplatí sa zopakovať kapitoly o Jozefovi", desc: "Prečítaj si skrátené kapitoly alebo zopakuj hlavné body a vyskúšaj písomku znova." }
        ],
        guideWTitle: "Múdrosť",
        guideWDesc: "Rozvaha, výklad snov, obozretnosť a cit pre situáciu.",
        guideFTitle: "Viera",
        guideFDesc: "Dôvera, vernosť svedomiu a schopnosť odpustiť.",
        guideRTitle: "Správa Egypta",
        guideRDesc: "Poriadok v dome a štáte, zásoby na hladomor a autorita.",
        unlockedBadge: "Odomknuté",
        lockedBadge: "Neodomknuté",
        audioTitle: "Pred hraním si vypočuj text",
        btnListen: "Vypočuť text",
        btnStop: "Zastaviť",
        summaryText: "Bratia žiarlia na Jozefa pre otcovu priazeň a sny, hodia ho do jamy a predajú do Egypta. Tam ho neprávom uväznia, no on vyloží sny spoluväzňom aj faraónovi. Faraón ho urobí správcom Egypta, kde počas hladomoru preverí prichádzajúcich bratov a napokon im odpustí, aby zachránil celú rodinu.",
        audioIdle: "Klikni na „Vypočuť text“ pri úvode, mieste alebo pri ktorejkoľvek kapitole.",
        audioSpeaking: "Čítam text...",
        audioChapterSpeaking: (title) => `Čítam: ${title}...`,
        audioAllChaptersDone: "Celý príbeh kapitol bol prečítaný.",
        audioDone: "Čítanie dokončené.",
        audioStopped: "Čítanie zastavené.",
        audioUnsupported: "Tvoj prehliadač nepodporuje hlasové čítanie – prečítaj si text vyššie.",
        audioError: "Nepodarilo sa spustiť hlasové čítanie.",
        modeBalancedTitle: "Zlatý stred",
        modeBalancedDesc: "Štandardný štart (Múdrosť 10, Viera 10, Správa 10).",
        modeWiseTitle: "Radca faraóna",
        modeWiseDesc: "Vyššia múdrosť na štarte (Múdrosť 20, Viera 10, Správa 12).",
        modeHardTitle: "Tvrdá skúška",
        modeHardDesc: "Náročnejší začiatok (Múdrosť 5, Viera 5, Správa 5).",
        modeTimedTitle: "Rýchly dvor faraóna",
        modeTimedDesc: "15 sekúnd na každú otázku – rozhoduj sa pod tlakom času.",
        btnStart: "Vstúpiť do príbehu",
        stepFormat: (cur, total) => `Otázka ${cur} / ${total}`,
        lblWisdom: "Múdrosť",
        lblFaith: "Viera",
        lblRule: "Správa Egypta",
        noChangeLabel: "Bez zmeny",
        btnNext: "Pokračovať",
        btnFinish: "Zobraziť výsledok",
        btnLobby: "Späť do lobby",
        shortcutHint: "Klávesy: 1–3 odpoveď • Enter pokračovať",
        endTop: "Záver príbehu",
        modePrefix: "Režim",
        totalScorePrefix: "Celkové skóre",
        summaryHeading: "Prehľad tvojich odpovedí",
        btnCopy: "Skopírovať výsledok",
        copiedMsg: "Výsledok bol skopírovaný do schránky.",
        copyFallbackMsg: "Nepodarilo sa automaticky skopírovať výsledok.",
        btnRestart: "Hrať znova",
        btnLobbyEnd: "Späť do lobby",
        soundOn: "Zvuk: ON",
        soundOff: "Zvuk: OFF",
        saveFormat: (bestScore, bestExamPct, unlockedCount, totalEndings) =>
            `Najlepšie skóre príbehu: ${bestScore} b. • Najlepšia písomka: ${bestExamPct}% • Konce: ${unlockedCount} / ${totalEndings}`,
        btnResetSave: "Vymazať uložený postup",
        timeoutChoiceText: "Vypršal čas – nestihol si odpovedať v časovom limite.",
        timeoutRef: "Časový limit",
        timeoutNote: "Čas na túto otázku vypršal predtým, než si zvolil odpoveď.",
        speechLang: "sk-SK",
        shortChapters: [
            {
                pill: "Kapitola 37",
                title: "Genezis 37: Zrada v rodine a cesta do otroctva",
                paragraphs: [
                    "Jakub má Jozefa zo všetkých synov najradšej, keďže sa mu narodil v starobe, a daruje mu vzácny pestrý plášť. Starší bratia preto cítia rastúcu žiarlivosť a nevraživosť, ktorú ešte prehĺbia Jozefove sny o tom, že sa mu raz poklonia jeho snopy aj hviezdy.",
                    "Keď Jozef príde za bratmi na pastviny pri Dótane, bratia sa proti nemu spoja, strhnú z neho plášť, hodia ho do prázdnej jamy a napokon ho predajú prechádzajúcim obchodníkom smerujúcim do Egypta. Otcovi Jakubovi potom namočia Jozefov plášť do kozlej krvi a dajú mu uveriť, že ho zožrala divá zver."
                ]
            },
            {
                pill: "Kapitoly 39–40",
                title: "Genezis 39–40: Skúšky v Egypte a snové veštenie vo väzení",
                paragraphs: [
                    "V Egypte Jozefa kúpil Putifar, vysoký faraónov hodnostár, a pretože Jozefovi sa darilo v každej úlohe, zveril mu správu celého domu. Keď ho však Putifarova manželka neúspešne zvádza a on odmietne, falošne ho obviní a Jozef končí v kráľovskom väzení.",
                    "Ani za mrežami sa však nevzdáva, získa si dôveru veliteľa väznice a pomáha spoluväzňom – faraónovmu čašníkovi a pekárovi – keď im správne vyloží ich znepokojujúce sny. Čašník sa po prepustení vráti na dvor, no na Jozefa na celé dva roky zabudne."
                ]
            },
            {
                pill: "Kapitola 41",
                title: "Genezis 41: Faraónove sny a vzostup na správcu Egypta",
                paragraphs: [
                    "Po dvoch rokoch má samotný faraón dva záhadné sny o siedmich tučných kravách, ktoré pohltí sedem vychudnutých kráv, a o siedmich plných klasoch, ktoré spáli suchý východný vietor. Keď si čašník konečne spomenie na Jozefa, predvedú ho pred faraóna a Jozef vysvetlí, že múdrosť pochádza od Boha: Egypt čaká sedem rokov mimoriadnej úrody, po ktorých príde sedem rokov ťažkého hladomoru.",
                    "Zároveň faraónovi poradí, aby vymenoval múdreho správcu na ukladanie zásob obilia do sýpok. Faraón ohromený jeho rozvahou a prehľadom ustanoví Jozefa za druhého najmocnejšieho muža v celom Egypte."
                ]
            },
            {
                pill: "Kapitoly 42–44",
                title: "Genezis 42–44: Hladomor, návrat bratov a náročná skúška",
                paragraphs: [
                    "Keď hladomor zasiahne Egypt aj okolité krajiny vrátane Kanaánu, otec Jakub pošle svojich synov nakúpiť obilie do Egypta. Bratia predstúpia pred mocného egyptského správcu, nespoznajú v ňom Jozefa a poklonia sa mu až po zem, čím sa naplnia jeho dávne sny.",
                    "Jozef sa rozhodne preveriť, či sa bratia zmenili a či im naozaj záleží na rodine: správa sa prísne, žiada, aby priviedli najmladšieho brata Benjamína, a pri druhom príchode dá do Benjamínovho vreca ukryť svoj strieborný pohár, aby otestoval ich reakciu."
                ]
            },
            {
                pill: "Kapitoly 45–50",
                title: "Genezis 45–50: Obeta Júdu, odpustenie a záchrana celého rodu",
                paragraphs: [
                    "Keď sa strieborný pohár nájde pri Benjamínovi a hrozí mu otroctvo, Júda predstúpi a ponúkne sa ako otrok namiesto neho, aby smrť chlapca nezlomila srdce ich zostarnutému otcovi. Vtedy Jozef vidí úprimné pokánie a obetu svojich bratov, neudrží emócie a odhalí im svoju pravú totožnosť.",
                    "Upokojuje ich, že ich niekdajšie zlé úmysly sa napokon obrátili na záchranu mnohých životov, pozve celú rodinu do bezpečia v Egypte a aj po Jakubovej smrti zostáva bratom oporou a odpúšťajúcim zmieriteľom."
                ]
            }
        ],
        questions: [
            {
                chapter: "Genezis 37 • Otázka 1",
                question: "Po tom, čo si vyrozprával sny o snopoch a nebeských telesách, bratia ťa podozrievajú z túžby vládnuť. Ako na to zareaguješ?",
                story: "V dome v Kanaáne cítiš, že bratia sa na teba pozerajú s čoraz väčšou nedôverou a otec si všíma ich napätie.",
                choices: [
                    { text: "Dodáš, že kým sa sny nenaplnia, nech ťa berú ako najmladšieho člena rodiny, nie ako panovníka.", wisdom: 9, faith: 6, rule: 0, ref: "Genezis 37, 5–11", note: "Uznanie súčasného postavenia v rodine zmierňuje okamžitý výbuch, hoci napätie pretrváva." },
                    { text: "Zopakuješ sny ešte dôraznejšie, aby si dokázal, že majú pravdu.", wisdom: -5, faith: 2, rule: 0, ref: "Genezis 37, 8–10", note: "Ďalšie zdôrazňovanie snov iba prehlbuje odpor starších bratov." },
                    { text: "Odídeš bokom a necháš otca, nech to v dome posúdi sám.", wisdom: 6, faith: 7, rule: 0, ref: "Genezis 37, 10–11", note: "Snažíš sa nezasahovať do hádky a nechať veci dozrieť." }
                ]
            },
            {
                chapter: "Genezis 37 • Otázka 2",
                question: "Bratia ti strhli pestrý plášť a spúšťajú ťa do prázdnej cisterny. Aký bude tvoj prvý vnútorný krok?",
                story: "Na pastvinách pri Dótane zmizla otcova ochrana a nad hlavou máš len otvor do jamy.",
                choices: [
                    { text: "Spoľahneš sa na Boha, že ťa v tejto tme nenechá napospas osudu.", wisdom: 6, faith: 13, rule: 0, ref: "Genezis 37, 23–28", note: "Dôvera v pomoc zhora ti dáva vnútornú oporu aj v bezvýchodiskovej situácii." },
                    { text: "Snažíš sa zapamätať si tváre a hlasy všetkých, kto sa na tom podieľal, kvôli budúcemu účtovaniu.", wisdom: 3, faith: -6, rule: 0, ref: "Genezis 37, 24–28", note: "Pamäť na krivdu ti ostane, no živenie zášti ťa vnútorne zaťažuje." },
                    { text: "Hľadáš v jame oporu pre nohy a sleduješ, kam mieria karavány na obzore.", wisdom: 9, faith: 5, rule: 2, ref: "Genezis 37, 25–28", note: "Praktická pozornosť ti pomáha lepšie vnímať, čo sa deje v okolí." }
                ]
            },
            {
                chapter: "Genezis 39 • Otázka 3",
                question: "Putifar ti zveril správu celého svojho domu. Ako nastavíš chod domácnosti a majetku?",
                story: "Všetko, čo robíš v Putifarovej domácnosti, napreduje a pán ti necháva voľnú ruku pri riadení chodu domu.",
                choices: [
                    { text: "Zavedieš prehľadný poriadok, spoľahlivú evidenciu a poctivú prácu bez podvádzania.", wisdom: 11, faith: 9, rule: 11, ref: "Genezis 39, 4–6", note: "Poriadok a poctivosť upevňujú tvoje postavenie správcu." },
                    { text: "Budeš prísny len navonok a hlavne sa postaráš o vlastné zásoby.", wisdom: 3, faith: -4, rule: 6, ref: "Genezis 39, 4–6", note: "Majetok pod správou funguje, ale chýba mu úprimná vernosť." },
                    { text: "Necháš veci plynúť samy, aby si na seba príliš neupozorňoval.", wisdom: -4, faith: 0, rule: -5, ref: "Genezis 39, 2–6", note: "Nedbalosť by oslabila dôveru, ktorú ti Putifar preukázal." }
                ]
            },
            {
                chapter: "Genezis 39 • Otázka 4",
                question: "Putifarova žena ťa opakovane pokúša a chytí ťa za plášť. Ako sa zachováš v rozhodujúcej chvíli?",
                story: "Si v dome sám a tlak na teba vrcholí; ak ustúpiš, stratíš vernosť Bohu aj svojmu pánovi.",
                choices: [
                    { text: "Okamžite odmietneš a vybehneš von, hoci ti v ruke ostane plášť.", wisdom: 9, faith: 15, rule: 2, ref: "Genezis 39, 11–13", note: "Rozhodný útek chráni tvoje svedomie, aj keď to vedie ku krivému obvineniu." },
                    { text: "Skúsiš ju presvedčiť dlhým rozhovorom v izbe, aby nevznikol rozruch.", wisdom: 2, faith: -5, rule: -2, ref: "Genezis 39, 10–12", note: "Zdržiavanie sa v nebezpečnej blízkosti zvyšuje riziko pasce." },
                    { text: "Ustúpiš, aby si si udržal pokojný život v dome.", wisdom: -10, faith: -12, rule: -6, ref: "Genezis 39, 7–10", note: "Zradil si zverenú dôveru a stratil vnútornú celistvosť." }
                ]
            },
            {
                chapter: "Genezis 40 • Otázka 5",
                question: "Vo väzení ti čašník a pekár vyrozprávajú svoje sny. Po výklade prosíš čašníka, aby si na teba spomenul.",
                story: "Obaja majú sny, ktoré súvisia s ich osudom na faraónovom dvore, a ty im ich vysvetlíš podľa Božieho vedenia.",
                choices: [
                    { text: "Vyložíš sny jasne a poctivo a požiadaš čašníka o prihovorenie, keď sa vráti do služby.", wisdom: 10, faith: 11, rule: 5, ref: "Genezis 40, 8–15", note: "Urobil si, čo bolo v tvojich silách; čašník však na sľub načas zabudne." },
                    { text: "Povíš len čašníkovi dobrú správu a pekárovi zatajíš zmysel jeho sna.", wisdom: -3, faith: -4, rule: 0, ref: "Genezis 40, 16–19", note: "Zatajovanie pravdy narúša úprimnosť, s ktorou si pristupoval k výkladu." },
                    { text: "Odmietneš vykladať sny, kým ťa neprepustia z väzenia.", wisdom: -5, faith: -5, rule: -2, ref: "Genezis 40, 6–8", note: "Podmieňovanie pomoci by ťa pripravilo o dôležitú príležitosť." }
                ]
            },
            {
                chapter: "Genezis 41 • Otázka 6",
                question: "Faraón mal dva sny o kravách a klasoch a nikto v Egypte ich nevie vyložiť. Ako podáš ich význam?",
                story: "Predvolali ťa priamo z väzenia pred panovníka, ktorého sny trápia celú krajinu.",
                choices: [
                    { text: "Spojíš oba sny do jedného výkladu: príde 7 rokov hojnosti a po nich 7 rokov hladomoru.", wisdom: 13, faith: 13, rule: 11, ref: "Genezis 41, 25–32", note: "Jasne ukážeš, že oba sny majú ten istý zmysel a vyžadujú včasnú prípravu." },
                    { text: "Vyložíš len sny o kravách a sny o klasoch necháš bez vysvetlenia.", wisdom: 2, faith: 2, rule: 2, ref: "Genezis 41, 25–27", note: "Čiastočný výklad by neodpovedal na celú vážnosť faraónovho varovania." },
                    { text: "Povieš faraónovi, že sny netreba riešiť, kým sa neprešetrí tvoje uväznenie.", wisdom: -5, faith: -3, rule: -5, ref: "Genezis 41, 14–16", note: "Odklon od podstaty faraónových snov by oslabil tvoje postavenie." }
                ]
            },
            {
                chapter: "Genezis 41 • Otázka 7",
                question: "Ako správca Egypta organizuješ zber a uskladnenie obilia počas siedmich úrodných rokov?",
                story: "Faraón ti zveril správu krajiny a čaká, ako pripravíš Egypt na nadchádzajúci hladomor.",
                choices: [
                    { text: "Vybuduješ mestské sýpky a sústredíš do nich obilie z úrodných rokov pre čas núdze.", wisdom: 14, faith: 8, rule: 16, ref: "Genezis 41, 46–49", note: "Systematické ukladanie obilia zachráni Egypt aj okolité krajiny pred hladom." },
                    { text: "Rozdáš všetku úrodu hneď počas dobrých rokov, aby bol ľud spokojný dnes.", wisdom: -12, faith: -4, rule: -14, ref: "Genezis 41, 47–57", note: "Bez zásob by krajina v rokoch hladomoru čelila ťažkému nedostatku." },
                    { text: "Sústredíš obilie len do hlavného mesta a na ostatné oblasti nebudeš brať ohľad.", wisdom: 3, faith: -4, rule: 6, ref: "Genezis 41, 48", note: "Nerovnomerná príprava by zhoršila situáciu v ďalších častiach krajiny." }
                ]
            },
            {
                chapter: "Genezis 42–43 • Otázka 8",
                question: "Bratia prišli do Egypta po obilie, no chýba najmladší Benjamín. Ako ich preveríš?",
                story: "Poklonili sa ti ako egyptskému správcovi a ty chceš vedieť, ako sa správajú k rodine a k najmladšiemu bratovi.",
                choices: [
                    { text: "Požiadaš, aby nabudúce priviedli Benjamína, a zatiaľ si preveríš ich pravdivosť a zásoby.", wisdom: 11, faith: 7, rule: 10, ref: "Genezis 42, 15–20", note: "Skúška ukáže, či bratia dodržia slovo a či ochránia Benjamína." },
                    { text: "Hneď im dáš obilie a bez akýchkoľvek otázok ich pošleš domov.", wisdom: 1, faith: 8, rule: 2, ref: "Genezis 42, 7–14", note: "Rýchle vybavenie pomôže s obilím, ale neoverí zmenu ich prístupu." },
                    { text: "Odmietneš im predať akékoľvek obilie pre dávnu zradu v Dótane.", wisdom: -8, faith: -9, rule: -6, ref: "Genezis 42, 21–24", note: "Odmietnutie pomoci by ublížilo aj nevinným ľuďom a otcovi doma." }
                ]
            },
            {
                chapter: "Genezis 44 • Otázka 9",
                question: "Strieborný pohár sa našiel v Benjamínovom vreci a Júda prosí za otca a chlapca. Čo urobíš?",
                story: "Júda pred tebou otvorene hovorí o tom, ako by strata Benjamína zničila vášho otca.",
                choices: [
                    { text: "Odpustíš skúšku, prepustíš bratov zo zovretia a odhalíš im, že si Jozef.", wisdom: 12, faith: 15, rule: 8, ref: "Genezis 44, 33–34; 45, 1–4", note: "Júdova obeta pre otca je kľúčovým dôkazom zmeny – nastáva odhalenie a zmierenie." },
                    { text: "Ponecháš Benjamína v službe a ostatných bratov pošleš preč.", wisdom: -4, faith: -6, rule: 3, ref: "Genezis 44, 17", note: "Oddelenie Benjamína by prinieslo presne tú bolesť, ktorej chcel Júda zabrániť." },
                    { text: "Predĺžiš skúšku o ďalší rok, kým opäť neprídu.", wisdom: -3, faith: -4, rule: 2, ref: "Genezis 44, 16–34", note: "Zbytočné naťahovanie skúšky by len predĺžilo napätie v rodine." }
                ]
            },
            {
                chapter: "Genezis 45–50 • Otázka 10",
                question: "Po príchode rodiny do Egypta a neskôr po Jakubovej smrti bratia prosia o odpustenie. Aké je tvoje slovo?",
                story: "Celý rod našiel útočisko v Egypte, no bratia stále cítia tiahu minulosti.",
                choices: [
                    { text: "Potvrdíš im odpustenie a ukážeš, že Boh dokáže obrátiť aj zlé plány na záchranu.", wisdom: 14, faith: 16, rule: 12, ref: "Genezis 45, 5–8; 50, 19–21", note: "Úprimné odpustenie a pokojné slovo prinášajú rodine istotu a zmierenie." },
                    { text: "Prijmeš ich do krajiny, ale pripomenieš im, že o všetkom rozhoduješ len ty.", wisdom: 4, faith: 2, rule: 9, ref: "Genezis 50, 18–20", note: "Moc ostáva v tvojich rukách, no chýba hlbšie zmierenie srdca." },
                    { text: "Odmietneš odpustiť a vyčítaš im všetko, čím si prešiel od mladosti.", wisdom: -10, faith: -10, rule: -6, ref: "Genezis 50, 17–20", note: "Nevypustené krivdy bránia skutočnému uzdraveniu rodinných vzťahov." }
                ]
            }
        ],
        bibleExamQuestions: [
            {
                chapter: "Genezis 37 • Pestrý plášť a jama",
                question: "Čím namočili bratia Jozefov plášť, aby presvedčili otca Jakuba, že Jozefa zožrala divá zver?",
                story: "Bratia chceli zakryť predaj Jozefa a vytvoriť falošný dôkaz v Kanaáne.",
                choices: [
                    { text: "Do krvi zabitého kozľaťa.", correct: true, ref: "Genezis 37, 31–32", note: "Správne – plášť namočili do krvi kozľaťa." },
                    { text: "Do vody z rieky Jordán.", correct: false, ref: "Genezis 37, 31–32", note: "Nie – použili krv zabitého kozľaťa." },
                    { text: "Do šťavy z granátových jabĺk.", correct: false, ref: "Genezis 37, 31–32", note: "Nie – išlo o krv kozľaťa." }
                ]
            },
            {
                chapter: "Genezis 37 • Dótan",
                question: "Kde našiel Jozef svojich bratov, keď ho otec Jakub poslal zistiť, ako sa im darí?",
                story: "Jozef najprv hľadal bratov pri Sicheme a napokon ich našiel inde.",
                choices: [
                    { text: "V Dótane.", correct: true, ref: "Genezis 37, 17", note: "Správne – bratia boli v Dótane." },
                    { text: "V Beteli.", correct: false, ref: "Genezis 37, 17", note: "Nie – bratia sa presunuli do Dótanu." },
                    { text: "V Hebrone.", correct: false, ref: "Genezis 37, 17", note: "Nie – odpoveď je Dótan." }
                ]
            },
            {
                chapter: "Genezis 37 • Predaj Jozefa",
                question: "Za koľko strieborných predali bratia Jozefa prechádzajúcim Izmaelitom / Madiáncom?",
                story: "Bratia vytiahli Jozefa z jamy, keď okolo prechádzala karavána smerujúca do Egypta.",
                choices: [
                    { text: "Za dvadsať strieborných.", correct: true, ref: "Genezis 37, 28", note: "Správne – Jozefa predali za dvadsať strieborných." },
                    { text: "Za tridsať zlatých mincí.", correct: false, ref: "Genezis 37, 28", note: "Nie – išlo o dvadsať strieborných." },
                    { text: "Za desať strieborných.", correct: false, ref: "Genezis 37, 28", note: "Nie – správna suma je dvadsať strieborných." }
                ]
            },
            {
                chapter: "Genezis 39 • Putifarov dom",
                question: "Kto kúpil Jozefa v Egypte a zveril mu správu svojho domu?",
                story: "Jozef sa po príchode do Egypta dostal do domácnosti vysokého úradníka.",
                choices: [
                    { text: "Putifar, faraónov dvoran a veliteľ telesnej stráže.", correct: true, ref: "Genezis 39, 1–4", note: "Správne – Jozefa kúpil Putifar." },
                    { text: "Najvyšší kňaz v On (Heliopole).", correct: false, ref: "Genezis 39, 1–4", note: "Nie – kúpil ho Putifar." },
                    { text: "Hlavný pekár kráľovského dvora.", correct: false, ref: "Genezis 39, 1–4", note: "Nie – išlo o Putifara." }
                ]
            },
            {
                chapter: "Genezis 40 • Sny vo väzení",
                question: "Ktorí dvaja faraónovi úradníci mali sny vo väzení, ktoré im Jozef vyložil?",
                story: "Obaja sa dostali do väzenia a znepokojili ich sny, ktoré sa o tri dni naplnili.",
                choices: [
                    { text: "Hlavný čašník a hlavný pekár.", correct: true, ref: "Genezis 40, 1–5; 12–19", note: "Správne – išlo o hlavného čašníka a hlavného pekára." },
                    { text: "Hlavný pisár a veliteľ vojska.", correct: false, ref: "Genezis 40, 1–5", note: "Nie – boli to hlavný čašník a hlavný pekár." },
                    { text: "Správca sýpok a kráľovský lekár.", correct: false, ref: "Genezis 40, 1–5", note: "Nie – správna odpoveď je hlavný čašník a hlavný pekár." }
                ]
            },
            {
                chapter: "Genezis 40–41 • Čakanie vo väzení",
                question: "Koľko celých rokov uplynulo odvtedy, čo bol čašník prepustený, kým si spomenul na Jozefa pred faraónom?",
                story: "Čašník sa vrátil do svojej služby na dvore, no na prosbu Jozefa zabudol.",
                choices: [
                    { text: "Dva roky.", correct: true, ref: "Genezis 41, 1", note: "Správne – po dvoch rokoch mal faraón svoje sny a čašník si spomenul na Jozefa." },
                    { text: "Sedem rokov.", correct: false, ref: "Genezis 41, 1", note: "Nie – išlo o dva roky." },
                    { text: "Šesť mesiacov.", correct: false, ref: "Genezis 41, 1", note: "Nie – trvalo to celé dva roky." }
                ]
            },
            {
                chapter: "Genezis 41 • Faraónove sny",
                question: "Aké dva sny mal faraón, ktoré Jozef vyložil ako sedem rokov hojnosti a sedem rokov hladomoru?",
                story: "Faraón mal dva sny s rovnakým významom o budúcnosti Egypta.",
                choices: [
                    { text: "O siedmich tučných a siedmich vychudnutých kravách a o siedmich plných a siedmich tenkých klasoch.", correct: true, ref: "Genezis 41, 1–7; 25–30", note: "Správne – sny o kravách a klasoch." },
                    { text: "O siedmich hviezdach a siedmich horiacich kríkoch.", correct: false, ref: "Genezis 41, 1–7", note: "Nie – sny hovorili o kravách a klasoch." },
                    { text: "O siedmich zlatých sochách a siedmich riekach.", correct: false, ref: "Genezis 41, 1–7", note: "Nie – išlo o kravy a klasy." }
                ]
            },
            {
                chapter: "Genezis 41 • Správca Egypta",
                question: "Aké postavenie dostal Jozef po tom, čo vyložil faraónove sny?",
                story: "Faraón uznal Jozefovu rozvahu a múdrosť pri riadení krajiny.",
                choices: [
                    { text: "Stal sa správcom celého Egypta – druhým po faraónovi.", correct: true, ref: "Genezis 41, 40–43", note: "Správne – Jozef bol ustanovený za správcu celého Egypta." },
                    { text: "Stal sa veliteľom hraničnej pevnosti pri rieke.", correct: false, ref: "Genezis 41, 40–43", note: "Nie – zverili mu správu celého Egypta." },
                    { text: "Vrátil sa okamžite domov do Kanaánu s darom obilia.", correct: false, ref: "Genezis 41, 40–43", note: "Nie – zostal spravovať Egypt." }
                ]
            },
            {
                chapter: "Genezis 41 • Sýpky a zásoby",
                question: "Akú časť úrody počas siedmich úrodných rokov poradil Jozef ukladať do sýpok?",
                story: "Vďaka pravidelnému odkladaniu časti úrody mal Egypt zásoby na sedem rokov hladu.",
                choices: [
                    { text: "Pätinu úrody (jednu pätinu).", correct: true, ref: "Genezis 41, 34", note: "Správne – Jozef navrhol ukladať pätinu úrody." },
                    { text: "Polovicu všetkej úrody.", correct: false, ref: "Genezis 41, 34", note: "Nie – išlo o pätinu úrody." },
                    { text: "Jednu desatinu úrody.", correct: false, ref: "Genezis 41, 34", note: "Nie – správna odpoveď je pätina úrody." }
                ]
            },
            {
                chapter: "Genezis 42–44 • Benjamín a strieborný pohár",
                question: "Ktorý predmet dal Jozef ukryť do vreca najmladšieho brata Benjamína pri skúške bratov?",
                story: "Po nájdení tohto predmetu sa bratia vrátili pred správcu a Júda prosil za Benjamína.",
                choices: [
                    { text: "Svoj strieborný pohár.", correct: true, ref: "Genezis 44, 1–2; 12", note: "Správne – do vreca dali Jozefov strieborný pohár." },
                    { text: "Zlatý pečaťný prsteň.", correct: false, ref: "Genezis 44, 1–2", note: "Nie – išlo o strieborný pohár." },
                    { text: "Bronzový meč egyptskej stráže.", correct: false, ref: "Genezis 44, 1–2", note: "Nie – bol to strieborný pohár." }
                ]
            },
            {
                chapter: "Genezis 45–50 • Záchrana rodu",
                question: "Kto z bratov vystúpil pred Jozefom a ponúkol sa namiesto Benjamína, aby uchránil otca Jakuba?",
                story: "Tento príhovor zlomil Jozefovo zdržanlivé vystupovanie a viedol k odhaleniu pravdy.",
                choices: [
                    { text: "Júda.", correct: true, ref: "Genezis 44, 18; 33–34", note: "Správne – pred Jozefom prehovoril a ponúkol sa Júda." },
                    { text: "Rúben.", correct: false, ref: "Genezis 44, 18", note: "Nie – vtedy sa ponúkol Júda." },
                    { text: "Lévi.", correct: false, ref: "Genezis 44, 18", note: "Nie – správna odpoveď je Júda." }
                ]
            },
            {
                chapter: "Genezis 45–47 • Krajina v Egypte",
                question: "V ktorej úrodnej časti Egypta sa usadil Jakub so svojimi synmi a stádami?",
                story: "Faraón aj Jozef vyhradili rodine najlepšiu pastvinovú oblasť v krajine.",
                choices: [
                    { text: "V krajine Gesen (Góšen).", correct: true, ref: "Genezis 45, 10; 47, 1–6", note: "Správne – rodina sa usadila v krajine Gesen (Góšen)." },
                    { text: "Na Sinajskom polostrove.", correct: false, ref: "Genezis 45, 10", note: "Nie – usadili sa v krajine Gesen (Góšen)." },
                    { text: "V horných Tébách.", correct: false, ref: "Genezis 45, 10", note: "Nie – správna odpoveď je krajina Gesen (Góšen)." }
                ]
            }
        ],
        endings: {
            savior: { code: "savior", shortName: "Zjednotiteľ", pathHint: "Vysoké skóre, silná viera a úprimné odpustenie na záver.", badge: "Koniec 1 / 5 • Zjednotiteľ", title: "Múdry záchranca Egypta a zjednotiteľ rodiny", desc: "Prešiel si jamou, otroctvom aj väzením bez toho, aby ťa zlomila zatrpknutosť. Zachránil si Egypt pred hladomorom a odpustil bratom tak, že z ťažkých čias vznikla nová nádej pre celý rod." },
            faithful: { code: "faithful", shortName: "Svedok viery", pathHint: "Dôraz na vieru, svedomie a dôveru v ťažkých skúškach.", badge: "Koniec 2 / 5 • Svedok viery", title: "Muž neochvejnej viery a vytrvalosti", desc: "V skúškach si sa opieral predovšetkým o dôveru a vnútornú vernosť. Aj keď cesta nebola jednoduchá, tvoja viera ti pomohla ustáť krivdy a udržať nádej." },
            governor: { code: "governor", shortName: "Hospodár", pathHint: "Silná správa Egypta, sýpky a štátny poriadok.", badge: "Koniec 3 / 5 • Hospodár", title: "Mocný hospodár a organizátor Egypta", desc: "Vynikol si v správe sýpok, plánovaní a štátnom poriadku. Egypt pod tebou prežil hladomor, no vzťahy v rodine zostali vecnejšie a menej vrelé." },
            strict: { code: "strict", shortName: "Prísny vládca", pathHint: "Slušné skóre, no bez plného odpustenia na konci.", badge: "Koniec 4 / 5 • Prísny vládca", title: "Prísny miestodržiteľ bez ľahkého odpustenia", desc: "Ovládol si situáciu a udržal moc v rukách, no staré krivdy a prísne podmienky zanechali odstup medzi tebou a tvojimi blízkymi." },
            desert: { code: "desert", shortName: "Púštna cesta", pathHint: "Nižšie body alebo riskantné rozhodnutia počas cesty.", badge: "Koniec 5 / 5 • Púštna cesta", title: "Ťažká cesta cez púšť", desc: "Skúšky, zlé odhady alebo tvrdosť zanechali na tvojej ceste výrazné stopy. Príbeh ukazuje, aké náročné je prejsť od jamy až k zmiereniu." }
        }
    },
    en: {
        topRef: "Genesis 37 • 39–50",
        title: "Joseph: From the Pit to the Throne",
        lead: "Welcome to the lobby. Walk through 10 refreshed moments from the chapters on Joseph, explore the pixel map in Free Play, read shortened chapters, or test your knowledge in a practice exam.",
        tabLobby: "Lobby",
        tabFreeplay: "Free Play (Map)",
        tabChapters: "Read Shortened Chapters",
        tabExam: "Practice Test",
        tabMinigame: "Scrolls Mini-Game",
        playerNameLabel: "Name / nickname:",
        playerNamePlaceholder: "E.g. Joseph or leave blank",
        playerPrefix: "Player",
        defaultPlayerName: "Anonymous",
        fpCharPrefix: "Character",
        fpExploredFormat: (done, total) => `Explored events: ${done} / ${total}`,
        fpEventCounterFormat: (cur, total) => `Event ${cur} / ${total}`,
        fpMoveHint: "Move: Arrow keys / WASD or click a spot on the map",
        btnExploreLoc: "Explore place",
        btnNextEvent: "Next mini-event",
        btnReadLoc: "Listen to place",
        btnListenChapter: "Listen to chapter",
        btnStopChapter: "Stop",
        btnPlayAll: "Play full story",
        btnStopAll: "Stop reading",
        btnStartFromChapters: "Go to Game",
        serverBoardTitle: "Recent Server Results",
        filterAll: "All",
        filterStory: "Story",
        filterExam: "Test",
        badgeStory: "Story",
        badgeExam: "Test",
        serverBoardEmpty: "No server results recorded for this filter yet.",
        serverBoardItem: (item) => {
            const isExam = item.ending_code === "exam_result" || String(item.mode || "").includes("exam");
            const scoreLabel = isExam ? `${item.total_score}% (${item.wisdom}/${item.faith})` : `${item.total_score} pts`;
            return `${item.player_name || "Anonymous"} — ${item.ending_title} — ${scoreLabel}`;
        },
        examInfoTitle: "Joseph Chapters Practice Test (12 questions • 60s per question)",
        examInfoDesc: "An expanded test from Genesis 37 and 39–50. Each question gives you 60 seconds, questions and choices are shuffled on every run, and at the end you can retry only missed questions in one click.",
        btnStartExam: "Start Practice Test",
        btnRetryWrong: "Retry Missed Questions Only",
        examModeLabel: "Joseph Test (60s / question)",
        examRetryModeLabel: "Missed Questions Review",
        examEndTop: "Practice Test Result",
        examScoreSummary: (pct, correctCount, totalCount) => `Correct answers: ${correctCount}/${totalCount} (${pct}%)`,
        examAccuracyLabel: (pct, correctCount, totalCount) => `Accuracy: ${pct}% (${correctCount}/${totalCount} correct)`,
        weakHeading: "Questions to Review",
        recommendedChoicePrefix: "Correct answer",
        correctBadge: "Correct",
        incorrectBadge: "Incorrect",
        examGrades: [
            { minPct: 85, grade: "A (Excellent)", title: "Strong Command of the Joseph Chapters", desc: "You answered most questions accurately across Genesis 37 and 39–50." },
            { minPct: 65, grade: "B (Good)", title: "Solid Grasp of Joseph's Story", desc: "Most answers hit the mark; check the questions listed for review." },
            { minPct: 45, grade: "C (Fair)", title: "Working Foundation, Room to Grow", desc: "You know the main events – reviewing chapter details will raise your score." },
            { minPct: 0, grade: "Review Needed", title: "Worth Another Read Through the Chapters", desc: "Review the shortened chapters or key events and try the test again." }
        ],
        guideWTitle: "Wisdom",
        guideWDesc: "Discernment, dream interpretation, caution, and reading the moment.",
        guideFTitle: "Faith",
        guideFDesc: "Trust, loyalty to conscience, and willingness to forgive.",
        guideRTitle: "Rule of Egypt",
        guideRDesc: "Order in household and state, famine reserves, and authority.",
        unlockedBadge: "Unlocked",
        lockedBadge: "Locked",
        audioTitle: "Listen to the summary before playing",
        btnListen: "Listen to text",
        btnStop: "Stop",
        summaryText: "Jealous of his father's favor and Joseph's dreams, his brothers throw him into a pit and sell him into Egypt. Falsely accused and imprisoned there, he interprets dreams for fellow prisoners and Pharaoh, becomes ruler over Egypt, tests his brothers during the famine, and forgives them to save the family.",
        audioIdle: "Click “Listen to text” on the summary, a place, or any chapter.",
        audioSpeaking: "Reading text...",
        audioChapterSpeaking: (title) => `Reading: ${title}...`,
        audioAllChaptersDone: "All chapters have been read.",
        audioDone: "Reading finished.",
        audioStopped: "Reading stopped.",
        audioUnsupported: "Your browser does not support speech synthesis – read the text above.",
        audioError: "Could not start speech synthesis.",
        modeBalancedTitle: "Golden Balance",
        modeBalancedDesc: "Standard start (Wisdom 10, Faith 10, Rule 10).",
        modeWiseTitle: "Pharaoh's Advisor",
        modeWiseDesc: "Higher starting wisdom (Wisdom 20, Faith 10, Rule 12).",
        modeHardTitle: "Harsh Trial",
        modeHardDesc: "Tougher start (Wisdom 5, Faith 5, Rule 5).",
        modeTimedTitle: "Pharaoh's Swift Court",
        modeTimedDesc: "15 seconds per question – decide under time pressure.",
        btnStart: "Enter the Story",
        stepFormat: (cur, total) => `Question ${cur} / ${total}`,
        lblWisdom: "Wisdom",
        lblFaith: "Faith",
        lblRule: "Rule of Egypt",
        noChangeLabel: "No change",
        btnNext: "Continue",
        btnFinish: "Show Result",
        btnLobby: "Back to lobby",
        shortcutHint: "Keys: 1–3 answer • Enter continue",
        endTop: "End of the Story",
        modePrefix: "Mode",
        totalScorePrefix: "Total score",
        summaryHeading: "Summary of Your Answers",
        btnCopy: "Copy Result",
        copiedMsg: "Result copied to clipboard.",
        copyFallbackMsg: "Could not copy result automatically.",
        btnRestart: "Play Again",
        btnLobbyEnd: "Back to lobby",
        soundOn: "Sound: ON",
        soundOff: "Sound: OFF",
        saveFormat: (bestScore, bestExamPct, unlockedCount, totalEndings) =>
            `Best story score: ${bestScore} pts • Best test: ${bestExamPct}% • Endings: ${unlockedCount} / ${totalEndings}`,
        btnResetSave: "Reset saved progress",
        timeoutChoiceText: "Time ran out – no answer selected before the timer expired.",
        timeoutRef: "Time Limit",
        timeoutNote: "The timer ran out before a choice was recorded.",
        speechLang: "en-US",
        shortChapters: [
            {
                pill: "Chapter 37",
                title: "Genesis 37: Family Betrayal and the Road to Slavery",
                paragraphs: [
                    "Jacob loves Joseph more than all his other sons because Joseph was born to him in his old age, and gives him a prized ornate coat. His older brothers grow fiercely resentful, a tension deepened when Joseph shares dreams of sheaves and stars bowing down to him.",
                    "When Joseph goes out to check on his brothers near Dothan, they turn on him, strip off his coat, throw him into an empty pit, and sell him to passing traders bound for Egypt. Afterward, they dip Joseph's coat in goat's blood and convince Jacob that a wild beast killed him."
                ]
            },
            {
                pill: "Chapters 39–40",
                title: "Genesis 39–40: Trials in Egypt and Dreams in Prison",
                paragraphs: [
                    "In Egypt Joseph is bought by Potiphar, a high official of Pharaoh, and because success follows his hands, he is placed in charge of the entire household. When Potiphar's wife tries to seduce him and Joseph refuses, she falsely accuses him and he is cast into the royal prison.",
                    "Even behind bars he remains steadfast, earns the warden's trust, and accurately interprets the troubling dreams of Pharaoh's cupbearer and baker. Once restored to court, however, the cupbearer forgets Joseph for two full years."
                ]
            },
            {
                pill: "Chapter 41",
                title: "Genesis 41: Pharaoh's Dreams and Rise to Ruler of Egypt",
                paragraphs: [
                    "Two years later, Pharaoh himself is troubled by vivid dreams of seven fat cows swallowed by seven gaunt cows, and seven healthy heads of grain scorched by a dry east wind. When the cupbearer finally remembers Joseph, Joseph is brought before Pharaoh and declares that God will reveal the meaning: Egypt will see seven years of great abundance followed by seven years of severe famine.",
                    "He advises Pharaoh to appoint a wise overseer to store grain in the plenty years, and Pharaoh places Joseph in charge of all Egypt as second only to the throne."
                ]
            },
            {
                pill: "Chapters 42–44",
                title: "Genesis 42–44: Famine, the Brothers' Return, and a Crucial Test",
                paragraphs: [
                    "When famine spreads across Egypt and surrounding lands including Canaan, Jacob sends his sons to Egypt to buy grain. The brothers bow low before Egypt's powerful governor without recognizing Joseph, fulfilling his youthful dreams.",
                    "Determined to see whether his brothers have changed and care for their family, Joseph speaks sternly, demands they bring youngest brother Benjamin, and on their second visit hides his silver cup in Benjamin's sack to test their loyalty."
                ]
            },
            {
                pill: "Chapters 45–50",
                title: "Genesis 45–50: Judah's Plea, Forgiveness, and Saving the Clan",
                paragraphs: [
                    "When the silver cup is discovered with Benjamin and slavery threatens him, Judah steps forward and offers himself as a slave in Benjamin's place so the boy's loss will not break their aging father's heart. Seeing genuine repentance and sacrifice in his brothers, Joseph reveals his true identity with deep emotion.",
                    "He reassures them that what they intended for harm was turned toward preserving life, settles the whole family safely in Egypt, and remains a forgiving protector even after Jacob's death."
                ]
            }
        ],
        questions: [
            {
                chapter: "Genesis 37 • Question 1",
                question: "After you share dreams of sheaves and celestial bodies, your brothers suspect you of wanting rule. How do you respond?",
                story: "At home in Canaan, you sense growing distrust from your brothers and notice your father watching the tension.",
                choices: [
                    { text: "Add that until dreams are fulfilled, they should treat you as a younger brother, not a ruler.", wisdom: 9, faith: 6, rule: 0, ref: "Genesis 37:5–11", note: "Acknowledging your place in the family eases immediate friction, though tension remains." },
                    { text: "Repeat the dreams even more forcefully to prove they are right.", wisdom: -5, faith: 2, rule: 0, ref: "Genesis 37:8–10", note: "Pressing the dreams further deepens your older brothers' resentment." },
                    { text: "Step aside and let your father weigh the matter at home.", wisdom: 6, faith: 7, rule: 0, ref: "Genesis 37:10–11", note: "You try not to fuel an argument and let things settle." }
                ]
            },
            {
                chapter: "Genesis 37 • Question 2",
                question: "Your brothers strip off your ornate coat and lower you into an empty pit. What is your first inner step?",
                story: "Out on the pastures at Dothan, your father's protection is gone and only the pit opening is above you.",
                choices: [
                    { text: "Trust God that you will not be abandoned to fate in the dark.", wisdom: 6, faith: 13, rule: 0, ref: "Genesis 37:23–28", note: "Trust in help from above gives you inner steadiness even in a tight spot." },
                    { text: "Memorize every face and voice involved so you can settle scores later.", wisdom: 3, faith: -6, rule: 0, ref: "Genesis 37:24–28", note: "You remember the wrong, yet holding onto resentment weighs you down inside." },
                    { text: "Find footing in the pit and watch which caravans appear on the horizon.", wisdom: 9, faith: 5, rule: 2, ref: "Genesis 37:25–28", note: "Practical awareness helps you track what unfolds around you." }
                ]
            },
            {
                chapter: "Genesis 39 • Question 3",
                question: "Potiphar puts you in charge of his whole household. How do you run the house and estate?",
                story: "Everything you touch in Potiphar's household prospers, and your master leaves wide responsibility in your hands.",
                choices: [
                    { text: "Set up clear order, reliable tracking, and honest work without shortcuts.", wisdom: 11, faith: 9, rule: 11, ref: "Genesis 39:4–6", note: "Order and honesty strengthen your standing as steward." },
                    { text: "Appear strict on the surface while quietly securing your own reserves.", wisdom: 3, faith: -4, rule: 6, ref: "Genesis 39:4–6", note: "The household runs, but genuine faithfulness is missing." },
                    { text: "Let things drift so you draw as little attention to yourself as possible.", wisdom: -4, faith: 0, rule: -5, ref: "Genesis 39:2–6", note: "Carelessness would weaken the trust Potiphar placed in you." }
                ]
            },
            {
                chapter: "Genesis 39 • Question 4",
                question: "Potiphar's wife presses you repeatedly and grabs your garment. How do you act in that moment?",
                story: "You are alone in the house under mounting pressure; giving in betrays God and your master.",
                choices: [
                    { text: "Refuse immediately and run outside, even leaving your garment behind.", wisdom: 9, faith: 15, rule: 2, ref: "Genesis 39:11–13", note: "A decisive escape protects your conscience, even when false blame follows." },
                    { text: "Try to talk her down at length inside the room to avoid a scene.", wisdom: 2, faith: -5, rule: -2, ref: "Genesis 39:10–12", note: "Lingering in a risky spot raises the chance of a trap." },
                    { text: "Give in to keep an easy life inside the household.", wisdom: -10, faith: -12, rule: -6, ref: "Genesis 39:7–10", note: "You betray entrusted responsibility and lose inner integrity." }
                ]
            },
            {
                chapter: "Genesis 40 • Question 5",
                question: "In prison, the cupbearer and baker share their dreams. After interpreting them, you ask the cupbearer to remember you.",
                story: "Both men have dreams tied to their fate at court, and you explain them through God's guidance.",
                choices: [
                    { text: "Give a clear, honest interpretation and ask the cupbearer to mention you when restored.", wisdom: 10, faith: 11, rule: 5, ref: "Genesis 40:8–15", note: "You do what you can; the cupbearer, however, forgets his promise for a time." },
                    { text: "Tell only the cupbearer good news and withhold the baker's dream meaning.", wisdom: -3, faith: -4, rule: 0, ref: "Genesis 40:16–19", note: "Withholding part of the truth goes against straightforward honesty." },
                    { text: "Refuse to interpret dreams unless you are released from prison first.", wisdom: -5, faith: -5, rule: -2, ref: "Genesis 40:6–8", note: "Making help conditional would close an important door." }
                ]
            },
            {
                chapter: "Genesis 41 • Question 6",
                question: "Pharaoh had two dreams of cows and grain heads that no one in Egypt can interpret. How do you present their meaning?",
                story: "Brought straight from prison before the king, you face a ruler troubled over his land's future.",
                choices: [
                    { text: "Connect both dreams into one meaning: 7 years of plenty followed by 7 years of famine.", wisdom: 13, faith: 13, rule: 11, ref: "Genesis 41:25–32", note: "You show clearly that both dreams share one urgent message requiring preparation." },
                    { text: "Interpret only the cows and leave the grain heads unexplained.", wisdom: 2, faith: 2, rule: 2, ref: "Genesis 41:25–27", note: "A partial answer would miss the full weight of Pharaoh's warning." },
                    { text: "Tell Pharaoh not to address the dreams until your imprisonment is reviewed.", wisdom: -5, faith: -3, rule: -5, ref: "Genesis 41:14–16", note: "Sidestepping Pharaoh's dreams would weaken your standing." }
                ]
            },
            {
                chapter: "Genesis 41 • Question 7",
                question: "As ruler over Egypt, how do you organize grain collection and storage during the seven abundant years?",
                story: "Pharaoh placed Egypt's administration in your hands and looks to how you prepare for famine.",
                choices: [
                    { text: "Build city granaries and store grain from plenty years for times of scarcity.", wisdom: 14, faith: 8, rule: 16, ref: "Genesis 41:46–49", note: "Systematic grain storage sustains Egypt and neighboring lands through famine." },
                    { text: "Distribute all harvest right away in good years so people stay happy today.", wisdom: -12, faith: -4, rule: -14, ref: "Genesis 41:47–57", note: "Without reserves, the land faces severe shortage when famine arrives." },
                    { text: "Concentrate grain only in the capital without regard for other districts.", wisdom: 3, faith: -4, rule: 6, ref: "Genesis 41:48", note: "Uneven preparation would worsen hardship elsewhere in the land." }
                ]
            },
            {
                chapter: "Genesis 42–43 • Question 8",
                question: "Your brothers come to Egypt for grain, but youngest brother Benjamin is missing. How do you test them?",
                story: "They bow before you as Egypt's governor while you look to see how they treat family and Benjamin.",
                choices: [
                    { text: "Require them to bring Benjamin next time while testing their truthfulness and grain need.", wisdom: 11, faith: 7, rule: 10, ref: "Genesis 42:15–20", note: "The test shows whether they keep their word and protect Benjamin." },
                    { text: "Give them grain right away and send them home with no questions asked.", wisdom: 1, faith: 8, rule: 2, ref: "Genesis 42:7–14", note: "Quick grain helps them return, without testing whether their mindset shifted." },
                    { text: "Refuse any grain sale because of the old betrayal at Dothan.", wisdom: -8, faith: -9, rule: -6, ref: "Genesis 42:21–24", note: "Refusing help would harm innocent people and your father back home." }
                ]
            },
            {
                chapter: "Genesis 44 • Question 9",
                question: "The silver cup is found in Benjamin's sack, and Judah pleads for your father and the boy. What do you do?",
                story: "Judah speaks openly before you about how losing Benjamin would break your father's heart.",
                choices: [
                    { text: "End the test, release the brothers' tension, and reveal that you are Joseph.", wisdom: 12, faith: 15, rule: 8, ref: "Genesis 44:33–34; 45:1–4", note: "Judah's plea for your father proves real change – bringing recognition and reunion." },
                    { text: "Keep Benjamin in service and send the other brothers away.", wisdom: -4, faith: -6, rule: 3, ref: "Genesis 44:17", note: "Holding Benjamin would inflict the exact grief Judah sought to prevent." },
                    { text: "Extend the test for another year until they return again.", wisdom: -3, faith: -4, rule: 2, ref: "Genesis 44:16–34", note: "Prolonging the test unnecessarily would keep family anxiety alive." }
                ]
            },
            {
                chapter: "Genesis 45–50 • Question 10",
                question: "After the family settles in Egypt and later after Jacob's death, your brothers ask forgiveness. What is your word?",
                story: "The whole clan has refuge in Egypt, yet your brothers still feel the weight of the past.",
                choices: [
                    { text: "Affirm forgiveness and show that God can turn harmful plans toward preserving life.", wisdom: 14, faith: 16, rule: 12, ref: "Genesis 45:5–8; 50:19–21", note: "Wholehearted forgiveness and steady words bring reassurance and peace to the family." },
                    { text: "Welcome them in the land while reminding them that all authority rests with you.", wisdom: 4, faith: 2, rule: 9, ref: "Genesis 50:18–20", note: "Authority stays firmly yours, though deeper heart reconciliation is missing." },
                    { text: "Refuse to forgive and recount everything you endured since youth.", wisdom: -10, faith: -10, rule: -6, ref: "Genesis 50:17–20", note: "Unforgiven grievances keep family wounds from truly healing." }
                ]
            }
        ],
        bibleExamQuestions: [
            {
                chapter: "Genesis 37 • Ornate Coat and Pit",
                question: "What did the brothers dip Joseph's coat into to convince Jacob that a wild beast devoured him?",
                story: "The brothers wanted to hide selling Joseph and create false evidence back in Canaan.",
                choices: [
                    { text: "The blood of a slaughtered goat.", correct: true, ref: "Genesis 37:31–32", note: "Correct – they dipped the coat in goat's blood." },
                    { text: "Water from the Jordan River.", correct: false, ref: "Genesis 37:31–32", note: "No – they used the blood of a slaughtered goat." },
                    { text: "Juice from crushed pomegranates.", correct: false, ref: "Genesis 37:31–32", note: "No – it was goat's blood." }
                ]
            },
            {
                chapter: "Genesis 37 • Dothan",
                question: "Where did Joseph find his brothers after Jacob sent him to check on their welfare?",
                story: "Joseph first looked near Shechem and then found them elsewhere.",
                choices: [
                    { text: "At Dothan.", correct: true, ref: "Genesis 37:17", note: "Correct – the brothers were at Dothan." },
                    { text: "At Bethel.", correct: false, ref: "Genesis 37:17", note: "No – the brothers had moved to Dothan." },
                    { text: "At Hebron.", correct: false, ref: "Genesis 37:17", note: "No – the answer is Dothan." }
                ]
            },
            {
                chapter: "Genesis 37 • Selling Joseph",
                question: "For how many pieces of silver did the brothers sell Joseph to the passing caravan?",
                story: "The brothers pulled Joseph up from the pit when traders passed toward Egypt.",
                choices: [
                    { text: "Twenty shekels of silver.", correct: true, ref: "Genesis 37:28", note: "Correct – Joseph was sold for twenty pieces of silver." },
                    { text: "Thirty gold coins.", correct: false, ref: "Genesis 37:28", note: "No – it was twenty pieces of silver." },
                    { text: "Ten pieces of silver.", correct: false, ref: "Genesis 37:28", note: "No – the amount was twenty pieces of silver." }
                ]
            },
            {
                chapter: "Genesis 39 • Potiphar's House",
                question: "Who bought Joseph in Egypt and placed him in charge of his household?",
                story: "After arriving in Egypt, Joseph entered the home of a high official.",
                choices: [
                    { text: "Potiphar, an officer of Pharaoh and captain of the guard.", correct: true, ref: "Genesis 39:1–4", note: "Correct – Potiphar bought Joseph." },
                    { text: "The high priest of On (Heliopolis).", correct: false, ref: "Genesis 39:1–4", note: "No – Potiphar bought him." },
                    { text: "The chief baker of the royal court.", correct: false, ref: "Genesis 39:1–4", note: "No – it was Potiphar." }
                ]
            },
            {
                chapter: "Genesis 40 • Dreams in Prison",
                question: "Which two royal officials had dreams in prison that Joseph interpreted?",
                story: "Both were held in prison and troubled by dreams fulfilled three days later.",
                choices: [
                    { text: "The chief cupbearer and the chief baker.", correct: true, ref: "Genesis 40:1–5; 12–19", note: "Correct – the chief cupbearer and chief baker." },
                    { text: "The chief scribe and army commander.", correct: false, ref: "Genesis 40:1–5", note: "No – they were the chief cupbearer and chief baker." },
                    { text: "The granary overseer and royal physician.", correct: false, ref: "Genesis 40:1–5", note: "No – the answer is the chief cupbearer and chief baker." }
                ]
            },
            {
                chapter: "Genesis 40–41 • Waiting in Prison",
                question: "How many full years passed after the cupbearer's release before he remembered Joseph before Pharaoh?",
                story: "The cupbearer returned to his post at court yet forgot Joseph's plea.",
                choices: [
                    { text: "Two full years.", correct: true, ref: "Genesis 41:1", note: "Correct – after two years Pharaoh dreamed and the cupbearer remembered Joseph." },
                    { text: "Seven years.", correct: false, ref: "Genesis 41:1", note: "No – it was two full years." },
                    { text: "Six months.", correct: false, ref: "Genesis 41:1", note: "No – two full years passed." }
                ]
            },
            {
                chapter: "Genesis 41 • Pharaoh's Dreams",
                question: "Which two dreams did Pharaoh have that Joseph interpreted as seven plenty years and seven famine years?",
                story: "Pharaoh had two dreams carrying the same message about Egypt's future.",
                choices: [
                    { text: "Seven fat and seven gaunt cows, and seven full and seven thin heads of grain.", correct: true, ref: "Genesis 41:1–7; 25–30", note: "Correct – dreams of cows and grain heads." },
                    { text: "Seven stars and seven burning bushes.", correct: false, ref: "Genesis 41:1–7", note: "No – the dreams were about cows and grain heads." },
                    { text: "Seven golden statues and seven rivers.", correct: false, ref: "Genesis 41:1–7", note: "No – they were about cows and grain heads." }
                ]
            },
            {
                chapter: "Genesis 41 • Ruler of Egypt",
                question: "What position did Joseph receive after interpreting Pharaoh's dreams?",
                story: "Pharaoh recognized Joseph's discernment and wisdom for governing the land.",
                choices: [
                    { text: "He became ruler over all Egypt – second only to Pharaoh.", correct: true, ref: "Genesis 41:40–43", note: "Correct – Joseph was made ruler over all Egypt." },
                    { text: "He became commander of a river border outpost.", correct: false, ref: "Genesis 41:40–43", note: "No – he was placed over all Egypt." },
                    { text: "He returned home to Canaan right away with a load of grain.", correct: false, ref: "Genesis 41:40–43", note: "No – he remained to govern Egypt." }
                ]
            },
            {
                chapter: "Genesis 41 • Granary Reserves",
                question: "What fraction of the harvest did Joseph advise storing during the seven abundant years?",
                story: "Setting aside a steady share of each harvest built reserves for seven famine years.",
                choices: [
                    { text: "One-fifth of the harvest.", correct: true, ref: "Genesis 41:34", note: "Correct – Joseph proposed storing one-fifth of the produce." },
                    { text: "Half of all produce.", correct: false, ref: "Genesis 41:34", note: "No – it was one-fifth." },
                    { text: "One-tenth of the harvest.", correct: false, ref: "Genesis 41:34", note: "No – the answer is one-fifth." }
                ]
            },
            {
                chapter: "Genesis 42–44 • Benjamin and the Silver Cup",
                question: "Which item did Joseph have placed inside youngest brother Benjamin's sack during the test?",
                story: "After it was found, the brothers came back before the governor and Judah pleaded for Benjamin.",
                choices: [
                    { text: "His silver cup.", correct: true, ref: "Genesis 44:1–2; 12", note: "Correct – Joseph's silver cup was placed in the sack." },
                    { text: "A gold signet ring.", correct: false, ref: "Genesis 44:1–2", note: "No – it was a silver cup." },
                    { text: "A bronze sword of the guard.", correct: false, ref: "Genesis 44:1–2", note: "No – it was a silver cup." }
                ]
            },
            {
                chapter: "Genesis 45–50 • Saving the Family",
                question: "Which brother stepped forward before Joseph and offered himself in Benjamin's place to spare father Jacob?",
                story: "That plea broke Joseph's restraint and led to revealing his identity.",
                choices: [
                    { text: "Judah.", correct: true, ref: "Genesis 44:18; 33–34", note: "Correct – Judah stepped forward and offered himself." },
                    { text: "Reuben.", correct: false, ref: "Genesis 44:18", note: "No – Judah made that plea." },
                    { text: "Levi.", correct: false, ref: "Genesis 44:18", note: "No – the answer is Judah." }
                ]
            },
            {
                chapter: "Genesis 45–47 • Land in Egypt",
                question: "In which fertile region of Egypt did Jacob settle with his sons and flocks?",
                story: "Pharaoh and Joseph assigned the family prime pastureland in Egypt.",
                choices: [
                    { text: "The land of Goshen.", correct: true, ref: "Genesis 45:10; 47:1–6", note: "Correct – the family settled in the land of Goshen." },
                    { text: "The Sinai peninsula.", correct: false, ref: "Genesis 45:10", note: "No – they settled in Goshen." },
                    { text: "Upper Thebes.", correct: false, ref: "Genesis 45:10", note: "No – the answer is the land of Goshen." }
                ]
            }
        ],
        endings: {
            savior: { code: "savior", shortName: "Uniter", pathHint: "High score, strong faith, and wholehearted forgiveness at the end.", badge: "Ending 1 / 5 • Uniter", title: "Wise Savior of Egypt and Uniter of the Family", desc: "You moved through pit, slavery, and prison without letting bitterness break you. You saved Egypt from famine and forgave your brothers so new hope could grow for the entire family." },
            faithful: { code: "faithful", shortName: "Witness of Faith", pathHint: "Focus on faith, conscience, and trust through hardship.", badge: "Ending 2 / 5 • Witness of Faith", title: "Man of Unshakable Faith and Endurance", desc: "Through trials you leaned on trust and inner faithfulness. Even when the road was steep, your faith carried you through injustice and kept hope alive." },
            governor: { code: "governor", shortName: "Steward", pathHint: "Strong administration of Egypt, granaries, and state order.", badge: "Ending 3 / 5 • Steward", title: "Mighty Steward and Organizer of Egypt", desc: "You excelled in granaries, planning, and state order. Egypt endured the famine under your hand, while family bonds stayed more formal and guarded." },
            strict: { code: "strict", shortName: "Stern Ruler", pathHint: "Solid score, yet without full forgiveness at the close.", badge: "Ending 4 / 5 • Stern Ruler", title: "Stern Governor Without Easy Forgiveness", desc: "You kept control and authority firmly in hand, yet old grievances and strict terms left distance between you and your kin." },
            desert: { code: "desert", shortName: "Desert Road", pathHint: "Lower totals or risky choices along the journey.", badge: "Ending 5 / 5 • Desert Road", title: "A Hard Road Across the Desert", desc: "Trials, missteps, or harshness left deep marks along the way. The story shows how demanding it is to journey from the pit to reconciliation." }
        }
    }
};

let lang = "sk";
let activeLobbyTab = "lobby";
let selectedMode = "balanced";
let sessionType = "story";
let isRetryWrongSession = false;
let activeQuestions = [];
let lastWrongExamQuestions = [];
let stats = { wisdom: 10, faith: 10, rule: 10 };
let examCorrectCount = 0;
let currentIndex = 0;
let history = [];
let pendingNextIndex = null;
let soundEnabled = true;
let audioCtx = null;
let timerInterval = null;
let timeLeft = STORY_TIMED_LIMIT;
let lastResolvedEnding = null;
let readingChapterIndex = null;
let readingAllChapters = false;
let speechQueue = [];
let serverRecentRuns = [];
let serverBoardFilter = "all";

let selectedCharacterId = "joseph";
let playerPos = { x: CHARACTERS.joseph.startX, y: CHARACTERS.joseph.startY };
let targetPos = { x: CHARACTERS.joseph.startX, y: CHARACTERS.joseph.startY };
let walkAnimTime = 0;
let isMoving = false;
let mapAnimFrameId = null;
let lastMapTick = 0;
let currentLocationId = "home";
let locationEventIndexMap = {};

let saveData = loadSaveData();

function loadSaveData() {
    try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (!raw) return { bestScore: 0, bestExamPct: 0, unlockedEndings: [], exploredEvents: [], playerName: "" };
        const parsed = JSON.parse(raw);
        return {
            bestScore: typeof parsed.bestScore === "number" ? parsed.bestScore : 0,
            bestExamPct: typeof parsed.bestExamPct === "number" ? parsed.bestExamPct : 0,
            unlockedEndings: Array.isArray(parsed.unlockedEndings) ? parsed.unlockedEndings : [],
            exploredEvents: Array.isArray(parsed.exploredEvents) ? parsed.exploredEvents : [],
            playerName: typeof parsed.playerName === "string" ? parsed.playerName : ""
        };
    } catch (e) {
        return { bestScore: 0, bestExamPct: 0, unlockedEndings: [], exploredEvents: [], playerName: "" };
    }
}

function persistSaveData() {
    try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(saveData));
    } catch (e) {}
}

function handlePlayerNameChange(val) {
    saveData.playerName = val.slice(0, 32);
    persistSaveData();
}

function getEffectivePlayerName() {
    const trimmed = (saveData.playerName || "").trim();
    return trimmed || t().defaultPlayerName;
}

function resetSavedProgress() {
    saveData = {
        bestScore: 0,
        bestExamPct: 0,
        unlockedEndings: [],
        exploredEvents: [],
        playerName: saveData.playerName || ""
    };
    persistSaveData();
    updateSaveBanner();
    renderEndingsGuide();
    updateExploredBadge();
    playTone(300, 0.08);
}

function updateSaveBanner() {
    const tr = t();
    const totalEndings = Object.keys(tr.endings).length;
    const el = document.getElementById("save-summary-text");
    if (el) {
        el.innerText = tr.saveFormat(saveData.bestScore, saveData.bestExamPct, saveData.unlockedEndings.length, totalEndings);
    }
}

function getTotalMiniEventsCount() {
    return MAP_LOCATIONS.reduce((sum, loc) => sum + (loc.miniEvents ? loc.miniEvents.length : 0), 0);
}

function updateExploredBadge() {
    const el = document.getElementById("fp-explored-badge");
    if (!el) return;
    el.innerText = t().fpExploredFormat(saveData.exploredEvents.length, getTotalMiniEventsCount());
}

function renderEndingsGuide() {
    const tr = t();
    const grid = document.getElementById("endings-guide-grid");
    if (!grid) return;
    grid.innerHTML = "";

    Object.values(tr.endings).forEach(endObj => {
        const unlocked = saveData.unlockedEndings.includes(endObj.code);
        const card = document.createElement("div");
        card.className = `ending-guide-card ${unlocked ? "unlocked" : ""}`;
        card.innerHTML = `
            <div class="ending-guide-top">
                <span class="ending-guide-name">${endObj.shortName}</span>
                <span class="ending-guide-status">${unlocked ? tr.unlockedBadge : tr.lockedBadge}</span>
            </div>
            <p class="ending-guide-path">${endObj.pathHint}</p>
        `;
        grid.appendChild(card);
    });
}

function setServerFilter(filterKey) {
    playTone(500, 0.05);
    serverBoardFilter = filterKey;
    document.getElementById("filter-all")?.classList.toggle("active", filterKey === "all");
    document.getElementById("filter-story")?.classList.toggle("active", filterKey === "story");
    document.getElementById("filter-exam")?.classList.toggle("active", filterKey === "exam");
    renderServerRuns();
}

function renderServerRuns() {
    const tr = t();
    const list = document.getElementById("server-runs-list");
    if (!list) return;
    list.innerHTML = "";

    const filtered = serverRecentRuns.slice().reverse().filter(item => {
        const isExam = item.ending_code === "exam_result" || String(item.mode || "").includes("exam");
        if (serverBoardFilter === "exam") return isExam;
        if (serverBoardFilter === "story") return !isExam;
        return true;
    });

    if (!filtered.length) {
        const li = document.createElement("li");
        li.innerText = tr.serverBoardEmpty;
        list.appendChild(li);
        return;
    }

    filtered.slice(0, 6).forEach(item => {
        const isExam = item.ending_code === "exam_result" || String(item.mode || "").includes("exam");
        const li = document.createElement("li");
        const badgeText = isExam ? tr.badgeExam : tr.badgeStory;
        const badgeClass = isExam ? "server-run-badge exam" : "server-run-badge";
        li.innerHTML = `<span class="${badgeClass}">${badgeText}</span>${tr.serverBoardItem(item)}`;
        list.appendChild(li);
    });
}

async function fetchServerRuns() {
    try {
        const res = await fetch("/api/scores");
        if (res.ok) {
            const data = await res.json();
            if (Array.isArray(data.recent_runs)) {
                serverRecentRuns = data.recent_runs;
                renderServerRuns();
            }
        }
    } catch (e) {}
}

function renderCharacterPicker() {
    const tr = t();
    const grid = document.getElementById("char-picker-grid");
    if (!grid) return;
    grid.innerHTML = "";

    Object.values(CHARACTERS).forEach(ch => {
        const isActive = selectedCharacterId === ch.id;
        const card = document.createElement("button");
        card.type = "button";
        card.className = `char-card ${isActive ? "active" : ""}`;
        card.onclick = () => selectCharacter(ch.id);
        card.innerHTML = `
            <div class="char-name">${ch.name[lang]}</div>
            <div class="char-moment-label">${ch.momentTitle[lang]}</div>
            <p class="char-moment-text">${ch.momentText[lang]}</p>
        `;
        grid.appendChild(card);
    });

    const activeChar = CHARACTERS[selectedCharacterId];
    const badge = document.getElementById("fp-active-char-badge");
    if (badge) badge.innerText = `${tr.fpCharPrefix}: ${activeChar.name[lang]}`;
    const hint = document.getElementById("fp-move-hint");
    if (hint) hint.innerText = tr.fpMoveHint;
    const btnExplore = document.getElementById("ui-btn-explore-loc");
    if (btnExplore) btnExplore.innerText = tr.btnExploreLoc;
    const btnNext = document.getElementById("ui-btn-next-event");
    if (btnNext) btnNext.innerText = tr.btnNextEvent;
    const btnRead = document.getElementById("ui-btn-read-loc");
    if (btnRead) btnRead.innerText = tr.btnReadLoc;
    updateExploredBadge();
}

function selectCharacter(charId) {
    const ch = CHARACTERS[charId];
    if (!ch) return;
    playTone(560, 0.07);
    selectedCharacterId = charId;
    playerPos = { x: ch.startX, y: ch.startY };
    targetPos = { x: ch.startX, y: ch.startY };
    isMoving = false;
    document.getElementById("location-event-box")?.classList.add("hidden");
    renderCharacterPicker();
    updateNearestLocation();
    drawPixelMap();
}

function updateNearestLocation() {
    let nearest = MAP_LOCATIONS[0];
    let bestDist = Infinity;

    MAP_LOCATIONS.forEach(loc => {
        const dx = loc.x - targetPos.x;
        const dy = loc.y - targetPos.y;
        const dist = Math.hypot(dx, dy);
        if (dist < bestDist) {
            bestDist = dist;
            nearest = loc;
        }
    });

    const changed = currentLocationId !== nearest.id;
    currentLocationId = nearest.id;
    if (changed) {
        playTone(640, 0.06);
        document.getElementById("location-event-box")?.classList.add("hidden");
    }

    const titleEl = document.getElementById("fp-loc-title");
    const descEl = document.getElementById("fp-loc-desc");
    const noteEl = document.getElementById("fp-loc-char-note");
    if (titleEl) titleEl.innerText = nearest.title[lang];
    if (descEl) descEl.innerText = nearest.desc[lang];
    if (noteEl) noteEl.innerText = nearest.charNotes[selectedCharacterId][lang];
}

function openLocationMiniEvent(cycleNext = false) {
    const loc = MAP_LOCATIONS.find(l => l.id === currentLocationId) || MAP_LOCATIONS[0];
    const events = loc.miniEvents || [];
    if (!events.length) return;

    let idx = locationEventIndexMap[loc.id] || 0;
    if (cycleNext) {
        idx = (idx + 1) % events.length;
    }
    locationEventIndexMap[loc.id] = idx;

    const ev = events[idx];
    playTone(620, 0.07);

    if (ev.id && !saveData.exploredEvents.includes(ev.id)) {
        saveData.exploredEvents.push(ev.id);
        persistSaveData();
        updateExploredBadge();
    }

    const box = document.getElementById("location-event-box");
    box?.classList.remove("hidden");
    const badgeEl = document.getElementById("fp-event-badge");
    const counterEl = document.getElementById("fp-event-counter");
    const titleEl = document.getElementById("fp-event-title");
    const storyEl = document.getElementById("fp-event-story");
    if (badgeEl) badgeEl.innerText = ev.badge[lang];
    if (counterEl) counterEl.innerText = t().fpEventCounterFormat(idx + 1, events.length);
    if (titleEl) titleEl.innerText = ev.title[lang];
    if (storyEl) storyEl.innerText = ev.story[lang];

    const resultEl = document.getElementById("fp-event-result");
    if (resultEl) {
        resultEl.classList.add("hidden");
        resultEl.innerText = "";
    }

    const choicesEl = document.getElementById("fp-event-choices");
    if (!choicesEl) return;
    choicesEl.innerHTML = "";
    ev.choices.forEach((c, cIdx) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "choice-btn";
        btn.innerHTML = `<span class="choice-key">${cIdx + 1}</span><span>${c.text[lang]}</span>`;
        btn.onclick = () => {
            playTone(680, 0.07);
            if (resultEl) {
                resultEl.classList.remove("hidden");
                resultEl.innerText = c.outcome[lang];
            }
        };
        choicesEl.appendChild(btn);
    });
}

function setMoveTarget(nx, ny) {
    const canvas = document.getElementById("pixel-map");
    if (!canvas) return;
    targetPos = {
        x: Math.max(16, Math.min(canvas.width - 16, nx)),
        y: Math.max(18, Math.min(canvas.height - 16, ny))
    };
    isMoving = true;
    updateNearestLocation();
    ensureMapLoop();
}

function stepPlayer(dx, dy) {
    const stepSize = 12;
    setMoveTarget(targetPos.x + dx * stepSize, targetPos.y + dy * stepSize);
}

function handleCanvasClick(event) {
    const canvas = document.getElementById("pixel-map");
    if (!canvas) return;
    const rect = canvas.getBoundingClientRect();
    if (!rect.width || !rect.height) return;
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;
    const clickX = (event.clientX - rect.left) * scaleX;
    const clickY = (event.clientY - rect.top) * scaleY;

    let closestLoc = null;
    let minDist = 26;
    MAP_LOCATIONS.forEach(loc => {
        const d = Math.hypot(loc.x - clickX, loc.y - clickY);
        if (d < minDist) {
            minDist = d;
            closestLoc = loc;
        }
    });

    if (closestLoc) {
        setMoveTarget(closestLoc.x, closestLoc.y);
    } else {
        setMoveTarget(Math.round(clickX / 4) * 4, Math.round(clickY / 4) * 4);
    }
}

function updatePlayerMotion(dt) {
    const dx = targetPos.x - playerPos.x;
    const dy = targetPos.y - playerPos.y;
    const dist = Math.hypot(dx, dy);
    const speed = 78;

    if (dist > 0.6) {
        const step = Math.min(dist, speed * dt);
        playerPos.x += (dx / dist) * step;
        playerPos.y += (dy / dist) * step;
        walkAnimTime += dt * 13;
        isMoving = true;
    } else {
        playerPos.x = targetPos.x;
        playerPos.y = targetPos.y;
        isMoving = false;
    }
}

function ensureMapLoop() {
    if (mapAnimFrameId) return;
    lastMapTick = performance.now();
    const tick = (now) => {
        const dt = Math.min(0.05, (now - lastMapTick) / 1000);
        lastMapTick = now;
        updatePlayerMotion(dt);
        drawPixelMap();

        const tabOpen =
            !document.getElementById("lobby-shell")?.classList.contains("hidden") &&
            activeLobbyTab === "freeplay";

        if (tabOpen && (isMoving || Math.hypot(targetPos.x - playerPos.x, targetPos.y - playerPos.y) > 0.1)) {
            mapAnimFrameId = requestAnimationFrame(tick);
        } else {
            mapAnimFrameId = null;
            drawPixelMap();
        }
    };
    mapAnimFrameId = requestAnimationFrame(tick);
}

function readCurrentLocation() {
    const loc = MAP_LOCATIONS.find(l => l.id === currentLocationId) || MAP_LOCATIONS[0];
    const note = loc.charNotes[selectedCharacterId][lang];
    const fullText = `${loc.title[lang]}. ${loc.desc[lang]} ${note}`;
    stopSpeech(false);
    speechQueue = [{ text: fullText, startLabel: t().audioSpeaking, chapterIdx: null }];
    runSpeechQueue();
}

function drawDetailedCharacterSprite(ctx, cx, cy, ch, walking) {
    const bobOffset = walking ? Math.round(Math.abs(Math.sin(walkAnimTime)) * -2) : 0;
    const legSwing = walking ? Math.round(Math.sin(walkAnimTime) * 2) : 0;

    const px = Math.round(cx - 7);
    const py = Math.round(cy - 10 + bobOffset);

    ctx.fillStyle = "rgba(0, 0, 0, 0.45)";
    ctx.fillRect(Math.round(cx - 5), Math.round(cy + 7), 10, 2);

    if (ch.hasCoat) {
        ctx.fillStyle = "#b85d3b";
        ctx.fillRect(px + 1, py + 6, 12, 8);
        ctx.fillStyle = "#e6b85c";
        ctx.fillRect(px + 2, py + 7, 10, 2);
        ctx.fillStyle = "#3b7ea1";
        ctx.fillRect(px + 2, py + 9, 10, 2);
        ctx.fillStyle = "#569c5e";
        ctx.fillRect(px + 2, py + 11, 10, 2);
    }

    const leftLegY = py + 12 + (legSwing > 0 ? -1 : 0);
    const rightLegY = py + 12 + (legSwing < 0 ? -1 : 0);
    ctx.fillStyle = ch.legColor;
    ctx.fillRect(px + 4, leftLegY, 2, 4);
    ctx.fillRect(px + 8, rightLegY, 2, 4);

    ctx.fillStyle = "#5c3a21";
    ctx.fillRect(px + 4, leftLegY + 4, 2, 1);
    ctx.fillRect(px + 8, rightLegY + 4, 2, 1);

    ctx.fillStyle = ch.color;
    ctx.fillRect(px + 4, py + 7, 6, 5);
    if (ch.hasCoat) {
        ctx.fillStyle = "#ffd37a";
        ctx.fillRect(px + 4, py + 8, 6, 1);
        ctx.fillStyle = "#c94a38";
        ctx.fillRect(px + 4, py + 10, 6, 1);
    }

    ctx.fillStyle = ch.hasCoat ? "#e6b85c" : ch.color;
    ctx.fillRect(px + 2, py + 7, 2, 4);
    ctx.fillRect(px + 10, py + 7, 2, 4);
    ctx.fillStyle = ch.skinColor;
    ctx.fillRect(px + 2, py + 11, 2, 2);
    ctx.fillRect(px + 10, py + 11, 2, 2);

    ctx.fillStyle = ch.skinColor;
    ctx.fillRect(px + 4, py + 2, 6, 5);
    ctx.fillStyle = ch.hairColor;
    ctx.fillRect(px + 4, py + 1, 6, 2);
    ctx.fillRect(px + 3, py + 2, 1, 3);
    ctx.fillRect(px + 10, py + 2, 1, 2);

    ctx.fillStyle = "#120e08";
    ctx.fillRect(px + 5, py + 4, 1, 1);
    ctx.fillRect(px + 8, py + 4, 1, 1);
}

function drawPixelTree(ctx, tx, ty, isPalm = false) {
    ctx.fillStyle = "#5e3c20";
    ctx.fillRect(tx, ty + 4, 4, 8);
    if (isPalm) {
        ctx.fillStyle = "#488f46";
        ctx.fillRect(tx - 4, ty, 4, 4);
        ctx.fillRect(tx + 4, ty, 4, 4);
        ctx.fillRect(tx, ty - 2, 4, 4);
        ctx.fillStyle = "#76bd5c";
        ctx.fillRect(tx, ty + 1, 4, 2);
    } else {
        ctx.fillStyle = "#3f6e34";
        ctx.fillRect(tx - 4, ty - 2, 12, 6);
        ctx.fillStyle = "#629446";
        ctx.fillRect(tx - 2, ty - 4, 8, 4);
    }
}

function drawPixelMap() {
    const canvas = document.getElementById("pixel-map");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    const w = canvas.width;
    const h = canvas.height;
    ctx.imageSmoothingEnabled = false;

    const tile = 8;
    for (let py = 0; py < h; py += tile) {
        for (let px = 0; px < w; px += tile) {
            const isEgypt = px >= 168;
            const hash = ((px * 13 + py * 29) % 11);

            if (isEgypt) {
                const duneWave = Math.sin((px + py * 0.5) * 0.08);
                if (duneWave > 0.45) {
                    ctx.fillStyle = "#cfa252";
                } else if (hash === 0 || hash === 1) {
                    ctx.fillStyle = "#b98e46";
                } else if (hash === 2) {
                    ctx.fillStyle = "#916b2d";
                } else {
                    ctx.fillStyle = "#a77d38";
                }
            } else {
                const hillWave = Math.cos((px * 0.07) - (py * 0.06));
                if (hillWave > 0.45) {
                    ctx.fillStyle = "#6d7d43";
                } else if (hash === 0 || hash === 1) {
                    ctx.fillStyle = "#5a6938";
                } else if (hash === 2) {
                    ctx.fillStyle = "#3b4723";
                } else {
                    ctx.fillStyle = "#4b592e";
                }
            }
            ctx.fillRect(px, py, tile, tile);
        }
    }

    for (let py = 0; py < h; py += 8) {
        ctx.fillStyle = "#7a5b32";
        ctx.fillRect(168, py, 4, 4);
    }

    for (let py = 0; py < h; py += 4) {
        const riverX = 216 + Math.round(Math.sin(py * 0.06) * 8);
        ctx.fillStyle = "#c4964b";
        ctx.fillRect(riverX - 4, py, 4, 4);
        ctx.fillRect(riverX + 12, py, 4, 4);

        ctx.fillStyle = "#266399";
        ctx.fillRect(riverX, py, 12, 4);
        ctx.fillStyle = "#5aa6e0";
        ctx.fillRect(riverX + 4, py, 4, 4);
    }

    drawPixelTree(ctx, 24, 68, false);
    drawPixelTree(ctx, 84, 20, false);
    drawPixelTree(ctx, 144, 118, false);
    drawPixelTree(ctx, 186, 36, true);
    drawPixelTree(ctx, 286, 108, true);

    ctx.fillStyle = "#f2cf7e";
    const pathPoints = [
        [52, 40], [118, 36], [192, 84], [256, 54], [242, 132]
    ];
    for (let i = 0; i < pathPoints.length - 1; i++) {
        const [x1, y1] = pathPoints[i];
        const [x2, y2] = pathPoints[i + 1];
        const steps = 18;
        for (let s = 0; s <= steps; s++) {
            const px = Math.round((x1 + ((x2 - x1) * s) / steps) / 4) * 4;
            const py = Math.round((y1 + ((y2 - y1) * s) / steps) / 4) * 4;
            ctx.fillRect(px, py, 4, 4);
        }
    }

    MAP_LOCATIONS.forEach(loc => {
        const isSelected = loc.id === currentLocationId;
        if (isSelected) {
            ctx.fillStyle = "rgba(255, 243, 194, 0.35)";
            ctx.fillRect(loc.x - 9, loc.y - 9, 18, 18);
        }
        ctx.fillStyle = isSelected ? "#ffffff" : loc.color;
        ctx.fillRect(loc.x - 6, loc.y - 6, 12, 12);
        ctx.fillStyle = "#120e08";
        ctx.fillRect(loc.x - 3, loc.y - 3, 6, 6);

        ctx.font = "bold 7px monospace";
        ctx.fillStyle = isSelected ? "#ffd37a" : "#fff7e0";
        const shortLabel = loc.title[lang].split(" ")[0];
        ctx.fillText(shortLabel, Math.max(4, Math.min(w - 42, loc.x - 14)), loc.y + 14);
    });

    drawDetailedCharacterSprite(ctx, playerPos.x, playerPos.y, CHARACTERS[selectedCharacterId], isMoving);
}

function renderShortChapters() {
    const tr = t();
    const list = document.getElementById("chapters-list");
    if (!list) return;
    list.innerHTML = "";

    tr.shortChapters.forEach((ch, idx) => {
        const isReadingThis = readingChapterIndex === idx;
        const card = document.createElement("div");
        card.className = `chapter-card ${isReadingThis ? "reading" : ""}`;

        const parasHtml = ch.paragraphs
            .map(p => `<p class="chapter-card-body" style="margin-top:8px;">${p}</p>`)
            .join("");

        const btnLabel = isReadingThis ? tr.btnStopChapter : tr.btnListenChapter;
        const btnHandler = isReadingThis ? "stopSpeech()" : `playChapterSpeech(${idx})`;

        card.innerHTML = `
            <div class="chapter-card-header">
                <h3 class="chapter-card-title">${ch.title}</h3>
                <div class="audio-controls">
                    <button type="button" class="btn-audio ${isReadingThis ? "playing" : ""}" onclick="${btnHandler}">${btnLabel}</button>
                    <span class="chapter-tag">${ch.pill}</span>
                </div>
            </div>
            <div>${parasHtml}</div>
        `;
        list.appendChild(card);
    });
}

function switchLobbyTab(tabName) {
    stopSpeech(false);
    playTone(500, 0.06);
    activeLobbyTab = tabName;

    ["lobby", "freeplay", "chapters", "exam", "minigame"].forEach(key => {
        document.getElementById(`tab-${key}`)?.classList.toggle("active", key === tabName);
    });

    const viewMap = {
        lobby: document.getElementById("lobby-main-view"),
        freeplay: document.getElementById("lobby-freeplay-view"),
        chapters: document.getElementById("lobby-chapters-view"),
        exam: document.getElementById("lobby-exam-view"),
        minigame: document.getElementById("lobby-minigame-view")
    };

    Object.entries(viewMap).forEach(([key, el]) => {
        if (el) el.classList.toggle("hidden", key !== tabName);
    });

    if (tabName === "lobby") {
        fetchServerRuns();
    } else if (tabName === "freeplay") {
        renderCharacterPicker();
        updateNearestLocation();
        drawPixelMap();
    }
}

function playTone(freq = 520, duration = 0.07) {
    if (!soundEnabled) return;
    try {
        if (!audioCtx) {
            const Ctx = window.AudioContext || window.webkitAudioContext;
            if (Ctx) audioCtx = new Ctx();
        }
        if (!audioCtx) return;
        if (audioCtx.state === "suspended") {
            audioCtx.resume();
        }
        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();
        osc.type = "triangle";
        osc.frequency.value = freq;
        gain.gain.setValueAtTime(0.04, audioCtx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.0001, audioCtx.currentTime + duration);
        osc.connect(gain);
        gain.connect(audioCtx.destination);
        osc.start();
        osc.stop(audioCtx.currentTime + duration);
    } catch (e) {}
}

function toggleSound() {
    soundEnabled = !soundEnabled;
    const btn = document.getElementById("btn-sound");
    if (btn) {
        btn.classList.toggle("active", soundEnabled);
        btn.innerText = soundEnabled ? t().soundOn : t().soundOff;
    }
    if (soundEnabled) playTone(620, 0.07);
}

function clearTimer() {
    if (timerInterval) {
        clearInterval(timerInterval);
        timerInterval = null;
    }
}

function getActiveTimeLimit() {
    if (sessionType === "exam") return EXAM_TIME_LIMIT;
    if (modes[selectedMode].timed) return STORY_TIMED_LIMIT;
    return null;
}

function startQuestionTimer() {
    clearTimer();
    const badge = document.getElementById("timer-badge");
    const limit = getActiveTimeLimit();
    if (!badge) return;
    if (!limit) {
        badge.classList.add("hidden");
        return;
    }
    timeLeft = limit;
    badge.classList.remove("hidden");
    badge.innerText = `${timeLeft}s`;

    timerInterval = setInterval(() => {
        timeLeft--;
        badge.innerText = `${Math.max(timeLeft, 0)}s`;
        const urgentThreshold = sessionType === "exam" ? 12 : 5;
        if (timeLeft <= urgentThreshold) {
            playTone(380, 0.05);
        }
        if (timeLeft <= 0) {
            clearTimer();
            handleTimeout();
        }
    }, 1000);
}

function renderDeltasBadges(deltasObj, isExamCorrect = null) {
    const tr = t();
    const container = document.getElementById("feedback-deltas");
    if (!container) return;

    if (sessionType === "exam") {
        container.innerText = isExamCorrect ? tr.correctBadge : tr.incorrectBadge;
        return;
    }

    const parts = [
        formatDelta(tr.lblWisdom, deltasObj.wisdom),
        formatDelta(tr.lblFaith, deltasObj.faith),
        formatDelta(tr.lblRule, deltasObj.rule)
    ].filter(Boolean);

    container.innerText = parts.length ? parts.join(" • ") : tr.noChangeLabel;
}

function getCorrectExamChoice(q) {
    if (!q || !q.choices) return null;
    return q.choices.find(c => Boolean(c.correct)) || q.choices[0] || null;
}

function handleTimeout() {
    const tr = t();
    const q = activeQuestions[currentIndex];

    if (sessionType === "exam") {
        playTone(220, 0.16);
        history.push({
            qIdx: currentIndex,
            chosenText: tr.timeoutChoiceText,
            chosenObj: null,
            isCorrect: false,
            wisdom: 0,
            faith: 0,
            rule: 0
        });

        document.getElementById("choices-box")?.classList.add("hidden");
        const feedbackPanel = document.getElementById("feedback-panel");
        feedbackPanel?.classList.remove("hidden");

        document.getElementById("feedback-ref").innerText = `${q.chapter} • ${tr.timeoutRef}`;
        renderDeltasBadges({ wisdom: 0, faith: 0, rule: 0 }, false);
        document.getElementById("feedback-note").innerText = tr.timeoutNote;
    } else {
        const penalty = { wisdom: -4, faith: -4, rule: -4 };
        stats.wisdom += penalty.wisdom;
        stats.faith += penalty.faith;
        stats.rule += penalty.rule;
        updateStatsUI();
        playTone(220, 0.16);

        history.push({
            qIdx: currentIndex,
            chosenText: tr.timeoutChoiceText,
            chosenObj: null,
            isCorrect: false,
            wisdom: penalty.wisdom,
            faith: penalty.faith,
            rule: penalty.rule
        });

        document.getElementById("choices-box")?.classList.add("hidden");
        const feedbackPanel = document.getElementById("feedback-panel");
        feedbackPanel?.classList.remove("hidden");

        document.getElementById("feedback-ref").innerText = `${q.chapter} • ${tr.timeoutRef}`;
        renderDeltasBadges(penalty, null);
        document.getElementById("feedback-note").innerText = tr.timeoutNote;
    }

    const isLast = currentIndex + 1 >= activeQuestions.length;
    document.getElementById("ui-btn-next").innerText = isLast ? tr.btnFinish : tr.btnNext;
    pendingNextIndex = currentIndex + 1;
}

function t() {
    return i18n[lang];
}

function getSelectedModeTitle() {
    if (sessionType === "exam") {
        return isRetryWrongSession ? t().examRetryModeLabel : t().examModeLabel;
    }
    const tr = t();
    const map = {
        balanced: tr.modeBalancedTitle,
        wise: tr.modeWiseTitle,
        hard: tr.modeHardTitle,
        timed: tr.modeTimedTitle
    };
    return map[selectedMode] || tr.modeBalancedTitle;
}

function formatDelta(label, delta) {
    if (delta === 0) return null;
    const sign = delta > 0 ? `+${delta}` : `${delta}`;
    return `${sign} ${label}`;
}

function setLanguage(newLang) {
    if (lang === newLang) return;
    stopSpeech(false);
    playTone(540, 0.06);
    lang = newLang;
    document.documentElement.lang = newLang;

    document.getElementById("lang-sk")?.classList.toggle("active", newLang === "sk");
    document.getElementById("lang-en")?.classList.toggle("active", newLang === "en");

    applyStaticTranslations();

    if (!document.getElementById("game-screen")?.classList.contains("hidden")) {
        renderQuestion();
    } else if (!document.getElementById("end-screen")?.classList.contains("hidden")) {
        showEnding();
    }
}

function applyStaticTranslations() {
    const tr = t();
    const setText = (id, val, isHtml = false) => {
        const el = document.getElementById(id);
        if (!el) return;
        if (isHtml) el.innerHTML = val;
        else el.innerText = val;
    };

    setText("ui-top-ref", tr.topRef, true);
    setText("btn-sound", soundEnabled ? tr.soundOn : tr.soundOff);
    setText("ui-title", tr.title);
    setText("ui-lead", tr.lead);
    setText("tab-lobby", tr.tabLobby);
    setText("tab-freeplay", tr.tabFreeplay);
    setText("tab-chapters", tr.tabChapters);
    setText("tab-exam", tr.tabExam);
    setText("tab-minigame", tr.tabMinigame);

    setText("ui-player-name-label", tr.playerNameLabel);
    const nameInput = document.getElementById("player-name-input");
    if (nameInput) {
        nameInput.placeholder = tr.playerNamePlaceholder;
        if (nameInput.value !== saveData.playerName) {
            nameInput.value = saveData.playerName || "";
        }
    }

    setText("ui-btn-play-all", tr.btnPlayAll);
    setText("ui-btn-stop-all", tr.btnStopAll);
    setText("ui-btn-start-from-chapters", tr.btnStartFromChapters);
    setText("ui-server-board-title", tr.serverBoardTitle);
    setText("filter-all", tr.filterAll);
    setText("filter-story", tr.filterStory);
    setText("filter-exam", tr.filterExam);
    setText("exam-info-title", tr.examInfoTitle);
    setText("exam-info-desc", tr.examInfoDesc);
    setText("ui-btn-start-exam", tr.btnStartExam);
    setText("ui-btn-retry-wrong", tr.btnRetryWrong);
    setText("ui-weak-heading", tr.weakHeading);

    setText("guide-w-title", tr.guideWTitle);
    setText("guide-w-desc", tr.guideWDesc);
    setText("guide-f-title", tr.guideFTitle);
    setText("guide-f-desc", tr.guideFDesc);
    setText("guide-r-title", tr.guideRTitle);
    setText("guide-r-desc", tr.guideRDesc);

    setText("btn-reset-save", tr.btnResetSave);
    updateSaveBanner();
    renderEndingsGuide();
    renderServerRuns();
    renderCharacterPicker();
    updateNearestLocation();
    drawPixelMap();
    renderShortChapters();

    setText("ui-audio-title", tr.audioTitle);
    setText("ui-btn-listen", tr.btnListen);
    setText("ui-btn-stop", tr.btnStop);
    setText("summary-text", tr.summaryText);
    setText("audio-status", tr.audioIdle);
    setText("chapters-read-status", tr.audioIdle);

    setText("mode-balanced-title", tr.modeBalancedTitle);
    setText("mode-balanced-desc", tr.modeBalancedDesc);
    setText("mode-wise-title", tr.modeWiseTitle);
    setText("mode-wise-desc", tr.modeWiseDesc);
    setText("mode-hard-title", tr.modeHardTitle);
    setText("mode-hard-desc", tr.modeHardDesc);
    setText("mode-timed-title", tr.modeTimedTitle);
    setText("mode-timed-desc", tr.modeTimedDesc);

    setText("ui-btn-start", tr.btnStart);
    setText("lbl-wisdom", tr.lblWisdom);
    setText("lbl-faith", tr.lblFaith);
    setText("lbl-rule", tr.lblRule);
    setText("ui-btn-lobby", tr.btnLobby);
    setText("ui-shortcut-hint", tr.shortcutHint);

    setText("end-lbl-wisdom", tr.lblWisdom);
    setText("end-lbl-faith", tr.lblFaith);
    setText("end-lbl-rule", tr.lblRule);
    setText("ui-summary-heading", tr.summaryHeading);
    setText("ui-btn-copy", tr.btnCopy);
    setText("ui-btn-restart", tr.btnRestart);
    setText("ui-btn-lobby-end", tr.btnLobbyEnd);
}

function updateReadingStatus(msg) {
    const s1 = document.getElementById("audio-status");
    const s2 = document.getElementById("chapters-read-status");
    if (s1) s1.innerText = msg;
    if (s2) s2.innerText = msg;
}

function speakSingleUtterance(item, onCompleteItem) {
    const tr = t();
    if (!("speechSynthesis" in window)) {
        updateReadingStatus(tr.audioUnsupported);
        readingChapterIndex = null;
        readingAllChapters = false;
        speechQueue = [];
        renderShortChapters();
        return;
    }

    const utterance = new SpeechSynthesisUtterance(item.text);
    utterance.lang = tr.speechLang;
    utterance.rate = 0.98;

    utterance.onstart = () => {
        updateReadingStatus(item.startLabel || tr.audioSpeaking);
    };
    utterance.onend = () => {
        if (onCompleteItem) onCompleteItem();
    };
    utterance.onerror = () => {
        updateReadingStatus(tr.audioError);
        readingChapterIndex = null;
        readingAllChapters = false;
        speechQueue = [];
        renderShortChapters();
    };

    window.speechSynthesis.speak(utterance);
}

function runSpeechQueue() {
    const tr = t();
    if (!speechQueue.length) {
        const wasAll = readingAllChapters;
        readingChapterIndex = null;
        readingAllChapters = false;
        renderShortChapters();
        updateReadingStatus(wasAll ? tr.audioAllChaptersDone : tr.audioDone);
        return;
    }

    const current = speechQueue.shift();
    readingChapterIndex = typeof current.chapterIdx === "number" ? current.chapterIdx : null;
    renderShortChapters();

    speakSingleUtterance(current, () => {
        runSpeechQueue();
    });
}

function playSummarySpeech() {
    stopSpeech(false);
    const text = document.getElementById("summary-text")?.innerText || "";
    speechQueue = [{ text, startLabel: t().audioSpeaking, chapterIdx: null }];
    runSpeechQueue();
}

function playChapterSpeech(chapterIdx) {
    playTone(560, 0.06);
    const tr = t();
    const ch = tr.shortChapters[chapterIdx];
    if (!ch) return;
    stopSpeech(false);
    readingAllChapters = false;
    speechQueue = [{
        text: `${ch.title}. ${ch.paragraphs.join(" ")}`,
        startLabel: tr.audioChapterSpeaking(ch.pill),
        chapterIdx
    }];
    runSpeechQueue();
}

function playAllChapters() {
    playTone(600, 0.07);
    const tr = t();
    stopSpeech(false);
    readingAllChapters = true;
    speechQueue = tr.shortChapters.map((ch, idx) => ({
        text: `${ch.title}. ${ch.paragraphs.join(" ")}`,
        startLabel: tr.audioChapterSpeaking(ch.pill),
        chapterIdx: idx
    }));
    runSpeechQueue();
}

function stopSpeech(showStoppedStatus = true) {
    speechQueue = [];
    readingChapterIndex = null;
    readingAllChapters = false;
    if ("speechSynthesis" in window) {
        window.speechSynthesis.cancel();
    }
    renderShortChapters();
    if (showStoppedStatus) {
        updateReadingStatus(t().audioStopped);
    }
}

function selectMode(modeKey, element) {
    playTone(480, 0.06);
    selectedMode = modeKey;
    document.querySelectorAll(".mode-card").forEach(card => card.classList.remove("active"));
    element?.classList.add("active");
}

function shuffleArray(arr) {
    const copy = arr.slice();
    for (let i = copy.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
}

function buildSessionQuestions(tr, type, customSubset = null) {
    if (type === "exam") {
        const baseList = Array.isArray(customSubset) && customSubset.length
            ? customSubset
            : tr.bibleExamQuestions;
        return shuffleArray(baseList).map(q => ({
            chapter: q.chapter,
            question: q.question,
            story: q.story,
            choices: shuffleArray(q.choices)
        }));
    }
    return tr.questions.map(q => ({
        chapter: q.chapter,
        question: q.question,
        story: q.story,
        choices: q.choices.slice()
    }));
}

function startGame(type = "story", customSubset = null) {
    stopSpeech(false);
    clearTimer();
    playTone(660, 0.09);

    const tr = t();
    sessionType = type;
    isRetryWrongSession = Boolean(type === "exam" && Array.isArray(customSubset) && customSubset.length);
    activeQuestions = buildSessionQuestions(tr, type, customSubset);

    const m = modes[selectedMode];
    stats = { wisdom: m.wisdom, faith: m.faith, rule: m.rule };
    examCorrectCount = 0;
    currentIndex = 0;
    history = [];
    pendingNextIndex = null;
    lastResolvedEnding = null;

    document.getElementById("stats-bar-game")?.classList.toggle("hidden", type === "exam");
    document.getElementById("stats-bar-end")?.classList.toggle("hidden", type === "exam");

    document.getElementById("lobby-shell")?.classList.add("hidden");
    document.getElementById("end-screen")?.classList.add("hidden");
    document.getElementById("game-screen")?.classList.remove("hidden");
    document.getElementById("feedback-panel")?.classList.add("hidden");
    document.getElementById("choices-box")?.classList.remove("hidden");

    updateStatsUI();
    renderQuestion();
}

function retryWrongExamQuestions() {
    if (!lastWrongExamQuestions.length) return;
    startGame("exam", lastWrongExamQuestions);
}

function restartCurrentSession() {
    startGame(sessionType);
}

function backToLobby() {
    stopSpeech(false);
    clearTimer();
    playTone(420, 0.06);
    updateSaveBanner();
    renderEndingsGuide();
    document.getElementById("game-screen")?.classList.add("hidden");
    document.getElementById("end-screen")?.classList.add("hidden");
    document.getElementById("lobby-shell")?.classList.remove("hidden");
    switchLobbyTab(activeLobbyTab);
}

function updateStatsUI() {
    const w = document.getElementById("stat-wisdom");
    const f = document.getElementById("stat-faith");
    const r = document.getElementById("stat-rule");
    if (w) w.innerText = stats.wisdom;
    if (f) f.innerText = stats.faith;
    if (r) r.innerText = stats.rule;
}

function renderQuestion() {
    if (currentIndex >= activeQuestions.length) {
        showEnding();
        return;
    }

    const q = activeQuestions[currentIndex];
    document.getElementById("chapter-badge").innerText = q.chapter;
    document.getElementById("step-text").innerText = t().stepFormat(currentIndex + 1, activeQuestions.length);
    document.getElementById("progress-bar").style.width = `${((currentIndex + 1) / activeQuestions.length) * 100}%`;
    document.getElementById("question-heading").innerText = q.question;
    document.getElementById("story-text").innerText = q.story;

    document.getElementById("feedback-panel")?.classList.add("hidden");
    const choicesBox = document.getElementById("choices-box");
    choicesBox.classList.remove("hidden");
    choicesBox.innerHTML = "";

    q.choices.forEach((choice, cIdx) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "choice-btn";
        btn.innerHTML = `<span class="choice-key">${cIdx + 1}</span><span>${choice.text}</span>`;
        btn.onclick = () => handleChoice(currentIndex, cIdx);
        choicesBox.appendChild(btn);
    });

    startQuestionTimer();
}

function handleChoice(qIdx, cIdx) {
    clearTimer();
    playTone(580, 0.07);

    const tr = t();
    const q = activeQuestions[qIdx];
    const choice = q.choices[cIdx];

    if (sessionType === "exam") {
        const isCorrect = Boolean(choice.correct);
        if (isCorrect) examCorrectCount++;

        history.push({
            qIdx,
            chosenText: choice.text,
            chosenObj: choice,
            isCorrect,
            wisdom: 0,
            faith: 0,
            rule: 0
        });

        document.getElementById("choices-box")?.classList.add("hidden");
        const feedbackPanel = document.getElementById("feedback-panel");
        feedbackPanel?.classList.remove("hidden");

        document.getElementById("feedback-ref").innerText = choice.ref;
        renderDeltasBadges({ wisdom: 0, faith: 0, rule: 0 }, isCorrect);
        document.getElementById("feedback-note").innerText = choice.note;
    } else {
        stats.wisdom += choice.wisdom;
        stats.faith += choice.faith;
        stats.rule += choice.rule;
        updateStatsUI();

        history.push({
            qIdx,
            chosenText: choice.text,
            chosenObj: choice,
            isCorrect: null,
            wisdom: choice.wisdom,
            faith: choice.faith,
            rule: choice.rule
        });

        document.getElementById("choices-box")?.classList.add("hidden");
        const feedbackPanel = document.getElementById("feedback-panel");
        feedbackPanel?.classList.remove("hidden");

        document.getElementById("feedback-ref").innerText = choice.ref;
        renderDeltasBadges(choice, null);
        document.getElementById("feedback-note").innerText = choice.note;
    }

    const isLast = qIdx + 1 >= activeQuestions.length;
    document.getElementById("ui-btn-next").innerText = isLast ? tr.btnFinish : tr.btnNext;
    pendingNextIndex = qIdx + 1;
}

function advanceFromFeedback() {
    playTone(620, 0.06);
    currentIndex = pendingNextIndex ?? (currentIndex + 1);
    pendingNextIndex = null;
    renderQuestion();
}

function resolveEnding(tr) {
    const total = stats.wisdom + stats.faith + stats.rule;
    const lastEntry = history[history.length - 1];
    const forgaveAtEnd = Boolean(lastEntry && lastEntry.chosenObj && lastEntry.chosenObj.faith >= 14);

    if (total >= 125 && stats.faith >= 50 && forgaveAtEnd) {
        return tr.endings.savior;
    }
    if (stats.faith >= stats.wisdom && stats.faith >= stats.rule && stats.faith >= 40) {
        return tr.endings.faithful;
    }
    if (stats.rule >= stats.faith && stats.rule >= 40 && total >= 70) {
        return tr.endings.governor;
    }
    if (total >= 65 && !forgaveAtEnd) {
        return tr.endings.strict;
    }
    return tr.endings.desert;
}

function resolveExamResult(tr) {
    const totalQuestions = activeQuestions.length;
    const weakItems = [];
    const wrongSourceQuestions = [];

    history.forEach(entry => {
        const q = activeQuestions[entry.qIdx];
        if (!q) return;
        if (!entry.isCorrect) {
            const correctChoice = getCorrectExamChoice(q);
            weakItems.push({
                chapter: q.chapter,
                question: q.question,
                correctText: correctChoice ? correctChoice.text : ""
            });
            wrongSourceQuestions.push({
                chapter: q.chapter,
                question: q.question,
                story: q.story,
                choices: q.choices.slice()
            });
        }
    });

    lastWrongExamQuestions = wrongSourceQuestions;

    const pct = Math.round((examCorrectCount / Math.max(totalQuestions, 1)) * 100);
    const gradeObj = tr.examGrades.find(g => pct >= g.minPct) || tr.examGrades[tr.examGrades.length - 1];

    return {
        pct,
        correctCount: examCorrectCount,
        totalQuestions,
        weakItems,
        badge: gradeObj.grade,
        title: gradeObj.title,
        desc: `${gradeObj.desc} (${tr.examAccuracyLabel(pct, examCorrectCount, totalQuestions)})`
    };
}

function renderWeakSpots(tr, weakItems) {
    const box = document.getElementById("weak-spots-box");
    const list = document.getElementById("weak-spots-list");
    const retryBtn = document.getElementById("ui-btn-retry-wrong");
    if (!box || !list || !retryBtn) return;
    list.innerHTML = "";

    if (sessionType !== "exam" || !weakItems || !weakItems.length) {
        box.classList.add("hidden");
        retryBtn.classList.add("hidden");
        return;
    }

    box.classList.remove("hidden");
    retryBtn.classList.remove("hidden");
    weakItems.forEach(item => {
        const li = document.createElement("li");
        li.className = "history-item";
        li.innerHTML = `<strong>${item.chapter}:</strong> ${item.question} — <span style="color: var(--positive);">${tr.recommendedChoicePrefix}: ${item.correctText}</span>`;
        list.appendChild(li);
    });
}

async function syncScoreToBackend(payload) {
    try {
        const res = await fetch("/api/scores", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });
        if (res.ok) {
            const data = await res.json();
            if (Array.isArray(data.recent_runs)) {
                serverRecentRuns = data.recent_runs;
                renderServerRuns();
            }
        }
    } catch (e) {}
}

function showEnding() {
    clearTimer();
    playTone(740, 0.14);

    const tr = t();
    const playerName = getEffectivePlayerName();
    document.getElementById("game-screen")?.classList.add("hidden");
    const endScreen = document.getElementById("end-screen");
    endScreen?.classList.remove("hidden");
    document.getElementById("copy-status").innerText = "";

    document.getElementById("end-player-label").innerText = `${tr.playerPrefix}: ${playerName}`;
    document.getElementById("end-mode-label").innerText = `${tr.modePrefix}: ${getSelectedModeTitle()}`;

    if (sessionType === "exam") {
        const examRes = resolveExamResult(tr);
        lastResolvedEnding = examRes;
        document.getElementById("end-total-score").innerText =
            tr.examScoreSummary(examRes.pct, examRes.correctCount, examRes.totalQuestions);
        document.getElementById("ui-end-top").innerText = tr.examEndTop;
        document.getElementById("ending-badge").innerText = examRes.badge;
        document.getElementById("ending-title").innerText = examRes.title;
        document.getElementById("ending-desc").innerText = examRes.desc;
        renderWeakSpots(tr, examRes.weakItems);

        if (!isRetryWrongSession && examRes.pct > saveData.bestExamPct) {
            saveData.bestExamPct = examRes.pct;
            persistSaveData();
            updateSaveBanner();
        }

        if (!isRetryWrongSession) {
            syncScoreToBackend({
                player_name: playerName,
                mode: "joseph_exam_60s",
                ending_code: "exam_result",
                ending_title: examRes.title,
                wisdom: examRes.correctCount,
                faith: examRes.totalQuestions,
                rule: examRes.pct,
                total_score: examRes.pct,
                language: lang
            });
        }
    } else {
        lastWrongExamQuestions = [];
        const totalScore = stats.wisdom + stats.faith + stats.rule;
        document.getElementById("end-total-score").innerText = `${tr.totalScorePrefix}: ${totalScore}`;
        document.getElementById("end-wisdom").innerText = stats.wisdom;
        document.getElementById("end-faith").innerText = stats.faith;
        document.getElementById("end-rule").innerText = stats.rule;

        const ending = resolveEnding(tr);
        lastResolvedEnding = ending;
        document.getElementById("ui-end-top").innerText = tr.endTop;
        document.getElementById("ending-badge").innerText = ending.badge;
        document.getElementById("ending-title").innerText = ending.title;
        document.getElementById("ending-desc").innerText = ending.desc;
        renderWeakSpots(tr, []);

        if (totalScore > saveData.bestScore) {
            saveData.bestScore = totalScore;
        }
        if (!saveData.unlockedEndings.includes(ending.code)) {
            saveData.unlockedEndings.push(ending.code);
        }
        persistSaveData();
        updateSaveBanner();
        renderEndingsGuide();

        syncScoreToBackend({
            player_name: playerName,
            mode: selectedMode,
            ending_code: ending.code,
            ending_title: ending.title,
            wisdom: stats.wisdom,
            faith: stats.faith,
            rule: stats.rule,
            total_score: totalScore,
            language: lang
        });
    }

    const listEl = document.getElementById("history-list");
    if (!listEl) return;
    listEl.innerHTML = "";

    history.forEach((entry, idx) => {
        const q = activeQuestions[entry.qIdx];
        const choiceText = entry.chosenText || "";

        const li = document.createElement("li");
        li.className = "history-item";

        if (sessionType === "exam") {
            const statusLabel = entry.isCorrect ? tr.correctBadge : tr.incorrectBadge;
            const statusColor = entry.isCorrect ? "var(--positive)" : "#ff8b87";
            li.innerHTML = `<strong>${idx + 1}. ${q.chapter}:</strong> ${choiceText} <span style="color: ${statusColor};">(${statusLabel})</span>`;
        } else {
            const deltas = [
                formatDelta(tr.lblWisdom, entry.wisdom),
                formatDelta(tr.lblFaith, entry.faith),
                formatDelta(tr.lblRule, entry.rule)
            ].filter(Boolean).join(", ");

            li.innerHTML = `<strong>${idx + 1}. ${q.chapter}:</strong> ${choiceText} <span style="color: var(--gold);">(${deltas || tr.noChangeLabel})</span>`;
        }

        listEl.appendChild(li);
    });
}

function copyResultSummary() {
    const tr = t();
    const playerName = getEffectivePlayerName();
    const endingTitle = lastResolvedEnding ? lastResolvedEnding.title : document.getElementById("ending-title")?.innerText || "";
    const modeTitle = getSelectedModeTitle();
    let text = "";

    if (sessionType === "exam" && lastResolvedEnding) {
        text = `${tr.title} — ${playerName} — ${tr.examEndTop}: ${endingTitle} (${lastResolvedEnding.pct}%, ${lastResolvedEnding.correctCount}/${lastResolvedEnding.totalQuestions}) [${tr.modePrefix}: ${modeTitle}]`;
    } else {
        const total = stats.wisdom + stats.faith + stats.rule;
        text = `${tr.title} — ${playerName} — ${endingTitle} [${tr.modePrefix}: ${modeTitle}] | ${tr.lblWisdom}: ${stats.wisdom}, ${tr.lblFaith}: ${stats.faith}, ${tr.lblRule}: ${stats.rule} | ${tr.totalScorePrefix}: ${total}`;
    }

    if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(() => {
            playTone(680, 0.07);
            document.getElementById("copy-status").innerText = tr.copiedMsg;
        }).catch(() => {
            document.getElementById("copy-status").innerText = tr.copyFallbackMsg;
        });
    } else {
        document.getElementById("copy-status").innerText = tr.copyFallbackMsg;
    }
}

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
    const activeTag = document.activeElement && document.activeElement.tagName;
    if (activeTag === "INPUT" || activeTag === "TEXTAREA") return;

    const lobbyVisible = !document.getElementById("lobby-shell")?.classList.contains("hidden");
    if (lobbyVisible && activeLobbyTab === "minigame") {
        if (e.key === "ArrowLeft" || e.key === "a" || e.key === "A") {
            e.preventDefault();
            answerDreamRound("left");
            return;
        }
        if (e.key === "ArrowRight" || e.key === "d" || e.key === "D") {
            e.preventDefault();
            answerDreamRound("right");
            return;
        }
    }

    const freeplayVisible = lobbyVisible && activeLobbyTab === "freeplay";
    if (freeplayVisible) {
        if (e.key === "ArrowUp" || e.key === "w" || e.key === "W") {
            e.preventDefault();
            stepPlayer(0, -1);
            return;
        }
        if (e.key === "ArrowDown" || e.key === "s" || e.key === "S") {
            e.preventDefault();
            stepPlayer(0, 1);
            return;
        }
        if (e.key === "ArrowLeft" || e.key === "a" || e.key === "A") {
            e.preventDefault();
            stepPlayer(-1, 0);
            return;
        }
        if (e.key === "ArrowRight" || e.key === "d" || e.key === "D") {
            e.preventDefault();
            stepPlayer(1, 0);
            return;
        }
    }

    const gameVisible = !document.getElementById("game-screen")?.classList.contains("hidden");
    if (!gameVisible) return;

    const choicesVisible = !document.getElementById("choices-box")?.classList.contains("hidden");
    const feedbackVisible = !document.getElementById("feedback-panel")?.classList.contains("hidden");

    if (choicesVisible && ["1", "2", "3"].includes(e.key)) {
        const idx = parseInt(e.key, 10) - 1;
        const q = activeQuestions[currentIndex];
        if (q && q.choices[idx]) {
            e.preventDefault();
            handleChoice(currentIndex, idx);
        }
    } else if (feedbackVisible && (e.key === "Enter" || e.key === " ")) {
        e.preventDefault();
        advanceFromFeedback();
    }
});

applyStaticTranslations();
fetchServerRuns();
