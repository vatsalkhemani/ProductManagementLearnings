# How should Google respond to the Claude desktop app?

## The answer in one breath

This is a "respond to a threat" question, so I'll start by being fair to the rival. Claude's desktop app is an AI that works with your files, folders and the apps you already use, on Mac and Windows, through open connectors that Anthropic created and the whole industry adopted, and it's trusted by people doing serious, long work like writing, analysis and coding. Google's weak spot is that its AI is spread across many surfaces and has no real home on the desktop, but its strength is that most work already happens in a browser, and Google owns the browser. So I wouldn't build a desktop clone: I'd make Gemini in Chrome an agent that works across your tabs, Drive and one local folder you choose, include it in every paid Workspace plan, and measure weekly completed multi-step tasks, while Cloud keeps selling Anthropic the TPUs it runs on.

---

## 1. Clarifying questions

- **What exactly is the threat?** I'll assume it's the desktop agent pattern: Claude working directly on your computer, reading and writing files, connecting to apps, and finishing multi-step jobs, not just chatting.
- **Which users?** Knowledge workers, where Google gets paid through Workspace. Developers are a separate fight (Claude Code versus Gemini CLI and Google's coding tools), and I'll mention it but not center on it.
- **What's the goal?** Protect Workspace's value and Chrome's role as where tasks start. **Not** to hurt Anthropic as a company: Anthropic is a major Google Cloud TPU customer, and Google is a significant investor. Google wins some money either way; the question is who owns the user.

---

## 2. What Claude desktop actually is (the fair version)

- **A native app on Mac and Windows** that can work with local files and folders you grant it, including longer, multi-step tasks in a folder (Anthropic's Cowork mode).
- **Connectors through MCP**, the open protocol Anthropic introduced in late 2024 and that OpenAI, Google and Microsoft now support. Claude can reach Slack, Notion, GitHub, Google Drive, Microsoft 365 and hundreds more through the same standard.
- **Claude in Chrome**, a browser extension that lets it act on web pages.
- **Why people like it:** strong at long, careful work (writing, analysis, coding); **neutral** across ecosystems, so it works the same whether your company runs on Google or Microsoft; and one place for everything instead of an assistant inside each app.

That last point is the real threat. Claude's edge isn't just the model. It's being **one agent above all your apps**, which no app-bound assistant can be.

---

## 3. What's at risk for Google

| Google asset | How the desktop agent pattern erodes it | Severity |
|---|---|---|
| **Workspace** | If people do the thinking in Claude and only store the result in Docs or Sheets, Workspace becomes a filing cabinet. Filing cabinets get cheaper every renewal. | **High** |
| **Chrome** | If tasks start in a desktop agent instead of the address bar, fewer searches and fewer journeys start with Google. | Medium to high |
| **Gemini's brand with professionals** | The people who set opinions about AI at work (developers, analysts, writers) form habits with Claude. | Medium |
| **Google Cloud** | Positive: Anthropic runs heavily on TPUs. Cloud grew 103% to $30.7B in Q3 2026 with a $561B backlog. | Upside |

---

## 4. The rival's edge and Google's weak spot

**Anthropic's edge:** trust with professionals, quality on long agentic work, ecosystem neutrality, and a protocol (MCP) that made it the hub other apps plug into.

**Google's weak spot, honestly:**

- **Too many front doors.** The Gemini app, Gemini in Chrome, Gemini in Workspace, AI Mode in Search, Gemini Notebook. A user can't tell where to go to "just get this done."
- **No desktop home.** On Mac and Windows, Google's presence is a browser tab.
- **Enterprise share.** In large companies, Microsoft 365 is ahead of Workspace. A neutral agent that works great on Microsoft files reaches customers Google doesn't.

**Google's strengths:** Chrome (about 70% of browser use in 2026, open all day on work laptops), Workspace (billions of users, millions of paying businesses), Gemini (1B app users, Gemini 4 Argon released October 2026), Android and ChromeOS, Drive for desktop already syncing local folders, and the cheapest inference in the industry because of its own TPUs.

---

## 5. Options

| Option | Impact | Complexity | Verdict |
|---|---|---|---|
| A. Build a standalone Gemini desktop app for Mac and Windows to match Claude | Medium | Medium | A me-too app in Anthropic's home ground. A thin one is fine later, not the strategy. |
| B. **Make Chrome the agent's home: tabs, Drive and a local folder, bundled in Workspace** | High | Medium to high | **Pick.** |
| C. Only add agents inside each Workspace app | Medium | Low | Doesn't answer "one agent above all my apps." It's the thing being disrupted. |
| D. Undercut on price | Low | Low | Google already includes Gemini in Workspace plans; price alone doesn't win professionals. |
| E. Partner: offer Claude inside Workspace | Medium | Low | Claude is already on Google Cloud's Vertex AI. Good for Cloud, but it hands over the user relationship. |

---

## 6. The pick: Gemini as an agent in Chrome

Most work software is already in the browser: Gmail, Docs, Salesforce, Figma, Notion, Jira, even Microsoft 365 on the web. Chrome is the one place on a work laptop where nearly all of a person's work tools are already open and signed in. That's Google's natural home for an agent, and Claude has to reach it through an extension.

**What it does:**

1. **Works across tabs.** "Take the open RFP in this tab, pull pricing from our Sheet, check last quarter's emails with this client, and draft the response in a Doc."
2. **Works with local files, through a folder you grant.** Drive for desktop already syncs local folders. The agent gets access to one folder the user chooses, which also covers the files that live on the laptop, not just in the cloud.
3. **Plugs into everything through MCP.** Google supports the open standard rather than fighting it. That neutralizes Claude's "works with everything" edge.
4. **Asks before it acts.** Anything that sends, deletes, shares outside the company or pays needs a human tap.
5. **Admins are in control.** Workspace admins set which sites and folders agents can touch. That's the enterprise trust story Anthropic has to build tenant by tenant.

**Pricing:** included in every paid Workspace plan. That's the distribution weapon Anthropic doesn't have.

---

## 7. Moonshot: the agent that keeps working when your laptop is closed

A desktop app has a physical limit: close the lid and the agent stops. Google can run Chrome in its own data centers. Project Mariner already ran web tasks in cloud browsers. So: hand Gemini a long job at 6pm ("reconcile these 40 invoices against the PO sheet and flag mismatches"), close your laptop, and a cloud copy of your Chrome session, with your permissions, keeps working overnight on Google's servers. In the morning there's a summary in Gmail and a finished Sheet, with every step logged.

This plays to what Google has and Anthropic rents: the browser, the data centers, and cheap inference. What I'd ship first: **scheduled agent tasks for Workspace data only** (Gmail, Drive, Sheets), where Google already holds the data and permissions, before letting cloud sessions touch third-party sites.

---

## 8. Metrics

| Metric | Formula | Why |
|---|---|---|
| **North star: weekly multi-step tasks completed per active Workspace user** | Tasks with 3+ steps across 2+ apps, tabs or files, where the user kept the output (not undone or deleted within 24 hours) / weekly active paid Workspace users | Measures real work done by the agent, not chats. |
| Agent adoption | Workspace users who completed 1+ agent task this week / weekly active Workspace users | Whether the bundle is actually being used. |
| Reach beyond Google | Share of tasks touching a non-Google app or local file | Whether we've become the "one agent above everything," not just a Workspace helper. |
| Task success rate | Tasks completed / tasks started | Quality. |
| **Guardrails** | | |
| Security incidents | Prompt-injection or data-leak events, by severity | The scariest risk. |
| Admin disable rate | Organizations turning the agent off / organizations with it on | Enterprise trust. |
| Searches per Chrome user | Trend versus baseline | The agent shouldn't eat Search without replacing that value. |
| Anthropic Cloud revenue | Trend | Competing at the app layer must not damage the supplier relationship. |

---

## 9. Risks and launch

**Risks:**

- **Prompt injection.** An agent that reads web pages and local files can be tricked by a web page into sending those files somewhere. Mitigation: treat page content as data, never instructions; local file contents can't be sent to a new destination without a human confirm; admins set allowed domains.
- **Quality gap.** If Claude is simply better at the task, bundling won't save Google. Teams beat Slack in large companies partly because it was "good enough" and already paid for. Gemini has to be good enough on long tasks, and the evals have to prove it before launch.
- **Antitrust.** An agent built into the dominant browser will draw scrutiny. Keep it open: MCP, user choice of model where admins want it, nothing that blocks Claude in Chrome.
- **Brand confusion.** This only works if Google collapses its many Gemini entry points into one clear "where work gets done."

**Launch:**

- **Phase 1:** Workspace Business and Enterprise, admin opt-in, three jobs: inbox to document, research to spreadsheet, file cleanup.
- **Phase 2:** all paid Workspace plans, MCP connectors, local folder access.
- **Phase 3:** cloud-run overnight tasks; consumer Chrome with Google One AI plans.

---

## 10. My recommendation

**Within two quarters, ship Gemini as an agent in Chrome to every paid Workspace seat at no extra cost: it works across your tabs, your Drive and one local folder you choose, connects to any app through MCP, and asks before it sends, deletes or pays.** Don't fight Claude on the desktop it owns; meet professionals in the browser they already live in, and let Cloud keep profiting from Anthropic's growth.

---

## Likely follow-ups

- **"Isn't this just Teams versus Slack?"** Partly, and that's a warning as well as a model. Bundling wins distribution, but only when the bundled product is good enough. So bundling is the go-to-market, and quality on long tasks is the precondition.
- **"Why not a native desktop app?"** Chrome is already open all day on most work laptops and already signed into every work app. A thin desktop shell can come later; starting there means competing on Anthropic's turf with no advantage.
- **"Google invests in and sells chips to Anthropic. Isn't this awkward?"** It's normal. Microsoft competes with OpenAI products while hosting OpenAI. Google wins at the infrastructure layer either way; it just shouldn't give away the user relationship at the app layer.

---

## Connect to my shipped work

On Partner AI at Microsoft, I refused to ground the assistant on internal documents, even though it would have saved weeks, because prompt injection can pull anything out of whatever the model can see. That's the same reason I'd scope local access to one folder the user grants, not the whole drive. And on Seller AI, adoption went from under 10% to 65% with an "assist, don't decide" design, which is the principle behind the confirm-before-acting rule here.
