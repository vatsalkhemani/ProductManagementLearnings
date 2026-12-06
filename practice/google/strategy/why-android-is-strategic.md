# Why is Android strategic for Google?

## The answer in one breath

This is a "why did Google do X" question: why would a search company buy a phone operating system and then give it away for free? My thesis is that Android is Google's insurance policy that no single company can stand between Google and the mobile internet. It's the same job Chrome did against Microsoft on the desktop, done against Apple on the phone. Today that insurance covers about 3B active devices that ship with Search, Chrome, Play, Maps and now Gemini, and it's the only place where Google controls the whole stack an AI assistant needs. My one recommendation is to use it for the next big land grab: make Gemini on a $100 Android phone the first AI the next billion people use, in their own language.

---

## 1. Clarifying the question

- **What does "strategic" mean here?** I'll define it as: what would Google lose if Android didn't exist? That's the cleanest test, because Android itself is free to phone makers, so its value has to show up somewhere else.
- **Then or now?** Both. The original 2005 bet, and what Android is worth in 2026 when the interface is shifting from apps to AI.

---

## 2. The original bet

Google bought Android in 2005 for a reported ~$50M, formed the Open Handset Alliance in 2007, and shipped the first phone (the T-Mobile G1) in 2008.

The fear behind it was simple. Phones were going to become the main way people got online, and in 2005 to 2007 the likely owners of that world were Microsoft (Windows Mobile), Nokia and BlackBerry, then Apple with a closed iPhone. Whoever owned the phone OS would own the defaults: which search box, which maps, which browser, which store. Google would be renting access to every mobile user.

So Google did something a software company normally wouldn't: it gave the OS away. Phone makers got a modern, free operating system, which let them compete with the iPhone without building their own. Google got its services preinstalled on most of the world's phones. Microsoft charged for Windows Mobile and lost; free won.

**The proof that the fear was right came in 2012.** Apple dropped Google Maps as the default on the iPhone and replaced it with Apple Maps, and pulled the built-in YouTube app. On the platform Google didn't own, Google's products could be removed with one software update. On Android, they couldn't.

---

## 3. The five jobs Android does for Google today

| # | Job | How it works | What Google would lose without it |
|---|---|---|---|
| 1 | **Distribution** | Search, Chrome, Play, Maps, YouTube, Gmail and Gemini preinstalled on most Android phones outside China. | Every default on mobile would be rented from Apple or someone else. Google already pays Apple about $20B a year (2022 figure from the US trial) for one default on one platform. |
| 2 | **Revenue** | Mobile search ads, plus a cut of app and in-app spending through Play (tens of billions of dollars of consumer spend a year). | The Play business outright, and a large share of mobile search. |
| 3 | **Context** | The phone knows location, what's on screen, notifications, the camera. Maps traffic data, for example, depends on phones reporting speed. | The real-world signals that make Maps, Search and Assistant better than a website could. |
| 4 | **AI delivery** | Gemini is the default assistant on Android, Gemini Nano runs on device, and features like Circle to Search (launched with Samsung in 2024) live at the OS level. | The fastest route to put Gemini in front of a billion people. The Gemini app passed 1B users, and Android is a big reason why. |
| 5 | **New devices** | One platform for watches (Wear OS), cars (Android Auto and Android Automotive, built into cars from Volvo and GM), TVs (Google TV) and headsets and glasses (Android XR, starting with Samsung's Galaxy XR in October 2025). | A seat in every new screen. Each new device category is another front door. |

The point of the table: Android isn't one strategic asset, it's the base layer under five businesses. That's why it's worth giving away.

---

## 4. The honest weak spots

A Google interviewer will expect me to say these out loud.

- **Google doesn't control Android the way Apple controls iOS.** Samsung is the biggest Android phone maker and has real leverage. In China, Android runs without Google at all, and Huawei now ships its own OS. Other phone makers are free to integrate other AI assistants; Motorola, for example, has shipped Perplexity and Copilot integrations.
- **Android has the volume, iPhone has the value.** Globally Android is around 70% of smartphones, but in the US the iPhone is above half, and higher among teens. App Store consumer spending is far above Play's. The richest users are on the platform Google rents.
- **Regulators have made the defaults contestable.** The EU fined Google about €4B in 2018 over how it bundled its apps with Android. In the US, the Epic case is loosening Google's grip on Play, and the September 2025 Search remedies barred exclusive deals for Search, Chrome, Assistant and Gemini. Google can still pay for placement, but rivals can now bid for the same slots.
- **Fragmentation.** Updates depend on phone makers, so new features reach the base slowly. Google's workaround is shipping features through Play services and its own apps rather than OS releases.

Even with all four, the counterfactual is decisive: without Android, Google is a tenant on every phone in the world.

---

## 5. Why it matters more in the AI era, not less

A chatbot in an app only knows what you type into it. An assistant in the OS can see what's on your screen, where you are, what just arrived in your notifications, and can act across apps. That's the difference between a clever website and a real assistant, and Android is the only place Google owns that whole stack.

There's a useful irony here: Apple chose Gemini models to power its next Siri (announced early 2026). That's a win for Google's models and for Cloud. But on the iPhone, Apple decides what Siri can see and do, and Apple owns the relationship. On Android, Google does. Being the model inside someone else's assistant is a supplier business. Being the assistant is a platform business.

---

## 6. My recommendation

**Make Gemini on a $100 Android phone the first AI the next billion people use.**

The next wave of internet users is in India, Indonesia, Nigeria, Brazil and similar markets. They are almost all on Android (India is roughly 95% Android), many are on cheap phones with little storage, and many will never type a search query in English. Their first "search" will be a spoken question in Hindi, Tamil, Yoruba or Bahasa to whatever assistant is on the phone. Whoever answers that question owns their next decade of searching, shopping, paying and learning.

What I'd ship:

- **Gemini as the long-press and power-button assistant on entry-level Android (Android Go)**, voice first, in 20+ Indian and African languages, free.
- **Cloud first, with a tiny on-device model** for the wake word, offline basics and data-saving. A full on-device model won't fit on a phone with 3GB of RAM, so I'd be honest about that and lean on serving cost instead.
- **Distribution with carriers.** In India, Google invested $4.5B in Jio Platforms in 2020 and co-built the JioPhone Next. That relationship is the obvious launch partner.

**Why Google wins this and others don't:** serving a billion low-revenue users is a cost problem, and Google has the cheapest inference in the industry because it builds its own chips (Ironwood is generally available, and the 8th generation includes an inference-focused 8i). OpenAI pays someone else for compute. Meta has WhatsApp but no OS. Apple doesn't sell $100 phones.

- **North star:** weekly active Gemini users on sub-$150 Android phones in launch markets.
- **Inputs:** share of new Android Go activations that try Gemini in week one, questions per user per week, share asked in a local language.
- **Guardrails:** mobile data used per user (people on prepaid plans will abandon anything that eats their data), answer accuracy in each language measured by native-speaker raters, and battery impact.

---

## Likely follow-ups

- **"Why give Android away? Licensing would make money."** Microsoft tried that with Windows Mobile and lost. Free is what got phone makers to standardize on Android, and Google gets paid through the services on top, which is a much bigger business than an OS license.
- **"These users barely make money. Why spend on them?"** Two reasons: at Google's chip costs the serving bill is small per user, and the payoff is lifetime. The user who learns to ask Gemini in Hindi in 2027 is the Search, YouTube and Google Pay user of 2035.
- **"Isn't iOS the more valuable audience? Why not just pay Apple?"** Google does both. But paying Apple is renting, and 2012 showed what renting can cost you overnight. Android is what keeps Google from being only a tenant.

---

## Connect to my shipped work

On M365 Copilot mobile I saw how much of a product's usage comes from OS-level placement rather than from inside the app. When I grew agent usage from 8K to 45K weekly users, part of it came from mobile-only surfaces: home-screen widgets, lock-screen shortcuts, the hardware action button, and the native share sheet, which brought in about 8% of new agent users. Those are exactly the surfaces an app developer has to ask permission for and an OS owner controls. That's the core of why Android matters to Google.
