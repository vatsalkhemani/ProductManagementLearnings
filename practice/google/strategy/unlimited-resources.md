# If you had unlimited resources at Google, what would you build?

## The answer in one breath

I would build a doctor for every person on earth. At least half the world's people cannot fully get essential health care, and the WHO expects a shortfall of about 11 million health workers by 2030, so the gap is not medical knowledge, it is a trained person at the moment someone needs care. Unlimited resources do not remove the hard parts (safety, regulation, trust), so I would start where AI makes the biggest difference with the least risk: a Gemini clinical copilot for the roughly one million community health workers in India, then extend to every phone and watch as a personal health companion. The north star is correct, acted-on care decisions per month, and the line I would never cross is unsafe advice reaching a patient.

---

## 1. Clarifying Questions

- **Does "unlimited resources" mean money, people and compute, or also no regulation?** I will assume money, talent and compute are unlimited, but laws, physics and human trust still apply. That keeps the answer honest.
- **Does it have to make money?** Not at first, but I will show a sustainable model, because something this important should not depend on one budget cycle.
- **Does it have to fit Google's mission?** I will assume yes. Health is the most important information people ever look for, and about 7% of Google searches are health related, by Google's own 2019 figure.
- **Time horizon?** 10 years, with a first product in under 2.

---

## 2. Picking the Problem

I would pick the problem before the product, using three tests: is it enormous, does Google have an unfair advantage, and does unlimited money actually change the outcome?

| Candidate | Size | Google's edge | Does money unlock it? |
|---|---|---|---|
| Personal tutor for every child | 250M+ children out of school | Strong (Gemini, YouTube, LearnLM work) | Partly. Devices and connectivity are the bottleneck. |
| Clean energy grid planning | Planet-scale | Medium (DeepMind, Cloud) | Mostly physics and permitting |
| **Primary care for everyone** | **Billions lack access, about 260,000 women die in pregnancy or childbirth each year, mostly preventably** | **Strongest: Gemini, medical AI research, Android, Fitbit and Pixel Watch, Search** | **Yes. Training, validation, devices and deployment are expensive, and that is exactly what money buys.** |
| Universal real-time translation | Huge | Strong | Largely already shipping |

**Why Google in particular:** Google Research and DeepMind have spent years on medical AI. Med-PaLM 2 reached expert-level scores on medical exam questions, AMIE showed conversational diagnosis quality that compared well with doctors in studies, and HeAR learned to screen for tuberculosis from cough sounds, piloted with a partner in India. Android puts a computer in about 3B hands, and Pixel Watch has FDA-cleared health features. No one else holds the model, the devices and the distribution together.

---

## 3. Persona

**Sunita, 34, an ASHA (community health worker) in a village in Bihar.** She is responsible for about 1,000 people, has a few weeks of formal training, a basic Android phone, a paper register and a blood pressure cuff. The nearest district hospital is 40 km away by a road that floods in monsoon.

**The moment it breaks:** a 22-year-old woman, 34 weeks pregnant, tells Sunita she has a bad headache and her feet are swollen. Sunita knows this could be nothing, or it could be preeclampsia, which can kill within days. Sending her to the district hospital costs the family a day's wages and a hired auto-rickshaw. Sunita has nobody to ask. She tells her to rest and come back if it gets worse.

**The need underneath:** confidence. Sunita cares deeply and knows a lot. What she lacks is a second opinion in the moment, and the authority to say "you must go today" and be believed.

---

## 4. Pain Points

| Stage | Pain point |
|---|---|
| **Spot the risk** | Danger signs are subtle and training is short |
| **Decide** | No one to consult, so the default is wait and see |
| **Refer** | Families resist a costly trip without a clear reason |
| **Follow up** | Paper registers, so missed visits and lost patients |
| **Learn** | No feedback on whether her call was right |

**Priority:** decide. That moment turns a symptom into either a life saved or a death no one saw coming.

---

## 5. Solutions

| # | Solution | How it works |
|---|---|---|
| 1 | **Gemini clinical copilot for health workers** | Sunita describes the case by voice in Hindi or Maithili. The copilot asks the right follow-up questions, prompts her to take a blood pressure reading, applies national clinical protocols, and gives a clear triage call: "Blood pressure 152 over 100 with headache at 34 weeks. Refer to the district hospital today." It books the referral, alerts the hospital, and adds the case to a follow-up list. Works offline on-device with a small Gemini model, syncing when there is signal. |
| 2 | **Personal health companion on every phone and watch** | For everyone else: a Gemini health assistant that knows your history (with consent), reads your Fitbit or Pixel Watch data, explains lab results, prepares you for appointments, and knows when to say "this needs a doctor today." |
| 3 | **Moonshot: the body's early warning system** | Your phone, watch and earbuds already hear your cough, your voice, your breathing at night, and feel your heart rhythm and your walk. On-device models, built on the HeAR work, would learn your personal baseline and catch drift years early: a cough pattern consistent with TB, a voice change linked to Parkinson's, a gait slowdown before a fall, an irregular rhythm before a stroke. Nothing leaves the device unless something needs a doctor. It turns health from something you check when sick into something that watches over you continuously. |

---

## 6. Pick

| | Lower complexity | Higher complexity |
|---|---|---|
| **Higher impact** | **Clinical copilot for health workers (pick)** | Body's early warning system |
| **Lower impact** | | Consumer health companion (crowded, lower marginal benefit in rich markets) |

**I would start with the health worker copilot.** Three reasons:
- **A human stays in the loop.** The copilot advises a trained worker, who makes the call. That is the safest way to put AI into care and the fastest regulatory path.
- **The marginal benefit is highest.** An AI second opinion is worth far more to Sunita than to someone with a doctor 10 minutes away.
- **It builds the evidence base.** Millions of cases with outcomes are what validate the model for everything after.

**From the moonshot, I would ship first** TB cough screening through the copilot, because the model exists, India has the world's largest TB burden, and a positive screen has a clear next step.

---

## 7. How It Makes Money (Even With Unlimited Resources)

- **Governments:** India's National Health Mission and other ministries license the copilot per health worker, priced below the cost of the hospital admissions it prevents.
- **Insurers and health systems** in rich markets pay per member for the companion, because early detection is cheaper than late treatment.
- **Consumers:** advanced health features in Google AI Pro and Fitbit, with the core triage free.
- **Cloud:** the same models for hospitals and clinics through Vertex AI.

---

## 8. Metrics

| Metric | Formula | Why |
|---|---|---|
| **Correct, acted-on care decisions per month (North Star)** | Cases where the copilot's call matched a clinician's review and the patient acted on it | Value is a right decision that someone follows, not a chat |
| Danger-sign detection rate | High-risk cases flagged / high-risk cases confirmed later | Sensitivity on the cases that kill |
| Referral completion | Referred patients who reached the facility within 24 hours / patients referred | The last mile of care |
| Health worker weekly active use | Workers using the copilot weekly / workers enrolled | Adoption in the field |
| Maternal and newborn outcomes | Complications and deaths in pilot districts vs matched districts | The outcome that justifies everything |
| **Guardrails** | | |
| Unsafe advice rate | Cases where clinician review finds harmful advice / audited cases | Hard ship-blocker. Any severe case stops expansion. |
| Over-referral | Referrals a clinician judges unneeded / referrals | Protects already-crowded hospitals |
| Agreement with clinicians | Copilot vs expert panel on a monthly audited sample | Keeps the automated scoring honest |

---

## 9. Risks

| Risk | Mitigation |
|---|---|
| **Wrong advice harms someone** | Human in the loop, conservative triage that refers when unsure, clinician audits of a sample every month, and hard stops on severe errors |
| **Regulation** | Start as a decision-support tool under national protocols with the health ministry as partner, then pursue device clearance for each new claim |
| **Trust in a big tech company with health data** | Data stays with the public health system, on-device by default, never used for ads |
| **Overwhelming hospitals with referrals** | Track over-referral and tune thresholds with district doctors |
| **Low connectivity and old phones** | Offline-first, a small on-device model, voice-first in local languages |

---

## 10. Roadmap

- **Year 1:** copilot pilot with 5,000 ASHAs in two Indian states, maternal danger signs and TB cough screening, measured against matched districts.
- **Years 2 to 4:** national rollout with the health ministry, expand to child illness and chronic disease, launch in sub-Saharan Africa with local ministries, and ship the consumer companion on Pixel and Fitbit.
- **Years 5 to 10:** the body's early warning system on every Android phone and watch that opts in, and a primary care layer that reaches every person with a phone.

---

## Wrap-Up

With unlimited resources, I would build a doctor for everyone on earth, because the world is short millions of health workers and Google uniquely holds the models, the devices and the distribution. I would start with a Gemini clinical copilot for India's community health workers, where a second opinion in the moment saves the most lives with a human still making the call. Then the personal companion, then a moonshot that turns phones and watches into an early warning system for the body. The north star is correct, acted-on care decisions, and unsafe advice is a hard stop.

---

## Likely follow-ups

- **"Why not go straight to consumers? That's billions of people."** Because the first serious error with no human in the loop could end the program. Starting with trained health workers builds the safety record and outcome data that a consumer product needs.
- **"How would you know the model is good enough?"** A clinician panel reviews a sample of real cases every month, the automated scoring has to agree with them, and severe errors block expansion regardless of the average.
- **"Isn't this just Google Health again, which Google shut down?"** That was a records product without a clear user. This starts with one person, one moment and one outcome we can measure: did the pregnant woman get to the hospital in time.

## Connect to my shipped work

The safety bar here is the one I set when I launched Record in Copilot to top enterprise customers. Our first evals came back green, but human reviewers said summaries felt wrong, and I found averaging was hiding hallucinations. I rebuilt the bar so accuracy counted double, any hallucination blocked launch, and the AI judge had to agree with human raters at least 85% of the time, then held the launch two weeks to meet it. A health copilot needs that same structure: hard stops on severe errors and automated scoring that matches what clinicians see.
