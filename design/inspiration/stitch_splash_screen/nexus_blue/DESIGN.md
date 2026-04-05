# Design System Document

## 1. Overview & Creative North Star: "The Digital Concierge"

This design system is built to transform a utilitarian contact management tool into a high-end editorial experience. Our Creative North Star is **"The Digital Concierge"**—an interface that feels authoritative yet invisible, technical yet tactile. 

We break the "generic SaaS" mold by rejecting rigid grids in favor of **intentional asymmetry** and **tonal depth**. The interface should feel like a series of high-end stationery sheets layered on a technical workbench. By utilizing the wide contrast between the technical precision of *Space Grotesk* and the approachable clarity of *Inter*, we create a visual rhythm that guides the user’s eye through complex relationship data with ease.

---

## 2. Colors & Surface Philosophy

Our palette is rooted in a "Technical Blue" foundation, expanded through Material Design 3 tonal logic to ensure depth and accessibility.

### Color Tokens
- **Primary:** `#005387` (The core of trust)
- **Primary Container:** `#1B6CA8` (For secondary actions and prominent headers)
- **Secondary:** `#006876` (Teal - used for active states and high-priority CTAs)
- **Secondary Container:** `#58E6FF` (Subtle highlights and selection backgrounds)
- **Surface:** `#F9F9F9` (The base sheet)
- **Surface Container Lowest:** `#FFFFFF` (Elevated cards)
- **Error:** `#BA1A1A` (Missed calls and alerts)

### The "No-Line" Rule
**Explicit Instruction:** Do not use 1px solid borders to define sections. Layout boundaries must be achieved through background shifts. Use `surface-container-low` for secondary content areas sitting on a `surface` background. This creates a modern, "seamless" look that feels integrated rather than boxed-in.

### Signature Textures & Glassmorphism
To elevate the experience, floating elements (like the Draggable Overlay Cards) should utilize **Glassmorphism**. Use a semi-transparent `surface` color with a `backdrop-blur` of 12px–20px. 
*   **The Gradient Rule:** For main CTAs and Hero backgrounds, apply a subtle linear gradient from `primary` to `primary-container` at a 135° angle. This adds "visual soul" and prevents the interface from feeling medically sterile.

---

## 3. Typography: Editorial Authority

The typography system leverages a high-contrast scale to separate technical data from human relationships.

- **Display & Headlines (Space Grotesk):** This typeface provides a technical, "engineered" feel. Use `headline-lg` (2rem) for screen titles and `display-sm` (2.25rem) for data visualizations.
- **Titles & Body (Inter):** For relationship notes and contact names, *Inter* offers maximum legibility. 
- **The "Technical Label":** Use `label-sm` (0.6875rem) in all-caps with 0.05em letter spacing for metadata (e.g., timestamps, call durations) to mimic the look of professional architectural blueprints.

---

## 4. Elevation & Depth: Tonal Layering

Traditional drop shadows are often a crutch for poor layout. In this system, we prioritize **Tonal Layering**.

- **The Layering Principle:** Place a `surface-container-lowest` (#FFFFFF) card on a `surface-container-low` (#F3F3F3) section to create a soft, natural lift.
- **Ambient Shadows:** When a "floating" effect is required (e.g., for Draggable Handles), use an extra-diffused shadow: `box-shadow: 0 8px 32px rgba(0, 83, 135, 0.06)`. Note the use of a tinted shadow (Primary Blue) rather than grey to maintain tonal harmony.
- **The "Ghost Border":** If a border is required for accessibility, use the `outline-variant` token at 15% opacity. Never use 100% opaque lines.

---

## 5. Components

### Contact Avatars
Avatars are circular with an `outline-variant` "Ghost Border." For contacts without photos, use a hash-based background color system using 8 curated tonal shifts from our `tertiary` and `secondary` ranges. Use `title-md` for initials.

### Lined Notepad Editor
For the note-taking experience, the background of the text area should feature a subtle horizontal rule:
- **Line Color:** `outline-variant` at 10% opacity.
- **Spacing:** 2rem (matching our `8` spacing token) to allow the typography to "sit" on the lines, providing a tactile, analog feel.

### Floating Overlay Cards
- **Structure:** `surface-container-lowest` with 20px backdrop-blur.
- **Handle:** A centered, 32px wide pill using `outline-variant`. 
- **Interaction:** Cards should utilize the `xl` (0.75rem) roundedness scale to feel approachable and soft to the touch.

### Navigation Bars
- **Bottom Nav:** A solid `surface-container-lowest` bar. Active states use a `secondary-container` pill behind the icon.
- **Tab Nav:** Eschew the bottom-bar indicator. Use a "Chip" style for tabs where the active tab is `primary` with `on-primary` text, and inactive tabs are transparent with `on-surface-variant` text.

### Buttons & Inputs
- **Primary Button:** Gradient (`primary` to `primary-container`) with `lg` (0.5rem) corner radius.
- **Input Fields:** Forbid the 4-sided box. Use a "Material-Minimal" approach: a `surface-container-high` background with a 2px `primary` bottom-border that animates from the center on focus.

---

## 6. Do's and Don'ts

### Do
- **Do** use white space (Spacing `8` and `10`) as a structural element.
- **Do** overlap elements (e.g., an avatar partially overlapping a header) to create a sense of bespoke, editorial layout.
- **Do** use `secondary` (Teal) sparingly to draw the eye to the most important "Next Action."

### Don't
- **Don't** use dividers or lines to separate list items. Use a 12px vertical gap or a slight background tint shift.
- **Don't** use pure black (#000000) for text. Always use `on-surface` (#1A1C1C) to maintain the premium, "ink-on-paper" feel.
- **Don't** use standard "drop shadows." If it doesn't feel like ambient light, it's too heavy.