# Product Sense: Design a Computer Keyboard

*Source: IGotAnOffer (Blog)*

## Question
Design a computer keyboard.

## Structure
Clarify > Mission/Goal > User Segments > Pain Points > Solutions > Prioritize > Metrics > Risks

---

## Clarify

- What is the business objective? Maximize profits? Focus on an underserved niche?
- Do we already have a target user in mind?
- Keyboards are often paired with a mouse. Just the keyboard, or the mouse too?

**Interviewer says**: Design a keyboard for gamers. Business objective is to maximize revenues. Just the keyboard.

---

## Mission and Goal

**Goal**: Maximize revenue by building a keyboard that helps gamers perform better.

**Market insight**: The gaming peripherals market is large and growing. Gamers are willing to pay premium prices for equipment that gives them a competitive edge.

---

## User Segments

Two main segments:
- **Casual gamers**: Larger market, play for fun, moderate spending
- **Professional/competitive gamers**: Smaller market, play seriously, high spending but niche

**Pick: Casual gamers.** Much bigger market, which aligns with "maximize revenues." Professional gamers are high-value but too niche to maximize total revenue.

---

## Pain Points

Seven problems casual gamers face with standard keyboards:

1. **Keys are slow to respond**, collect dust underneath, and are not easy to replace -- hurts in-game performance
2. **Cannot easily create personalized shortcuts** -- customization software is rudimentary
3. **Frequently used keys wear out or break** (space, shift, WASD) -- forces replacement
4. **Noisy keys** distract during gameplay
5. **Cannot easily adjust game volume** from the keyboard
6. **Cannot see keys when playing in the dark**
7. **Wrists and hands hurt** from long sessions -- ergonomics are poor

**Prioritize problems 1 and 2.** Most gamers' primary objective is to win. These two problems directly impact performance. Solving them gives the user a tangible competitive advantage.

---

## Solutions

### For Problem 1: Keys are slow and collect dust

| Solution | Simplicity (1-3) | Value (1-3) | Total |
|---|---|---|---|
| **Keys that register input with less force/depth** | 3 | 3 | **6** |
| Alternative key tech (magnetic, mechanical) for faster response | 1 | 3 | 4 |
| Removable keys / dust-resistant design | 2 | 2 | 4 |

**Winner: Sensitive keys.** Simple to implement, directly helps performance.

**Trade-off**: Keys that are too sensitive could cause accidental presses. Need to balance sensitivity and control.

### For Problem 2: Cannot create personalized shortcuts

| Solution | Simplicity (1-3) | Value (1-3) | Total |
|---|---|---|---|
| Software for game-specific shortcut profiles | 2 | 3 | 5 |
| AI-suggested shortcuts based on popular player configs | 1 | 2 | 3 |
| Software to adjust key press depth/sensitivity per key | 1 | 3 | 4 |
| **Additional macro buttons for combo keystrokes** | 3 | 3 | **6** |

**Winner: Macro buttons.** Easy to implement, high value for casual gamers who want quick combos without complex software setup.

**Trade-off**: Balancing customization and complexity. Casual gamers want customization but not a 30-minute setup process. Keep it simple.

---

## Recommendation

Build a keyboard for casual gamers with three core features:
1. **More sensitive keys** that register input faster than standard keyboards
2. **Customization software** that lets users create game-specific shortcut profiles
3. **Dedicated macro buttons** for one-press combo shortcuts

These features directly improve gaming performance (the #1 thing gamers care about) while remaining simple enough for casual users. Premium pricing justified by performance benefits.

---

## Success Metrics

- **Revenue**: Units sold x ASP (average selling price); target premium pricing ($80-150 range)
- **Adoption**: Market share within casual gaming keyboard segment
- **Satisfaction**: NPS from buyers; return rate (low = good fit)
- **Engagement with features**: % of users who create custom profiles; macro button usage rate
- **Guardrails**: Accidental keypress complaint rate (sensitivity trade-off); customer support tickets
