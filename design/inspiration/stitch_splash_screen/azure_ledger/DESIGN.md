# Design System Document

## 1. Overview & Creative North Star: The Digital Curator
This design system moves beyond the utility of a standard note-taking app into the realm of a high-end editorial experience. Our Creative North Star is **"The Digital Curator"**—a philosophy that treats every note, interaction, and data point as a curated artifact. 

We break the "template" look by eschewing rigid, boxy grids in favor of **intentional asymmetry and tonal depth**. The UI is not a flat canvas; it is an organized desk of premium stationery. By utilizing high-contrast typography scales and overlapping surface layers, we create a "Digital Concierge" feel that is authoritative yet inviting. 

---

## 2. Colors & Surface Philosophy
The palette is rooted in deep, professional blues and teals, balanced by a sophisticated range of neutral surfaces that mimic the tactile quality of fine paper.

### Palette Highlights
- **Primary Highlights:** Use `primary` (#005387) for brand authority and `secondary` (#006876) for secondary actions.
- **Tonal Depth:** Leverage `primary_container` (#1B6CA8) for high-impact areas where text needs to pop against a brand-colored background.

### The "No-Line" Rule
**Explicit Instruction:** Designers are prohibited from using 1px solid borders to define sections. Layout boundaries must be achieved through background color shifts or subtle tonal transitions. For example, a sidebar should be defined by `surface_container_low` sitting against a `surface` background, never by a stroke.

### Surface Hierarchy & Nesting
Treat the UI as a series of physical layers. Use the following hierarchy to define importance:
- **Base:** `surface` (#f9f9f9)
- **De-emphasized/Background:** `surface_container_low` (#f3f3f3)
- **High-Priority Containers:** `surface_container_highest` (#e2e2e2)
- **Elevated Floating Elements:** `surface_container_lowest` (#ffffff)

### The "Glass & Gradient" Rule
To elevate CTAs, use subtle linear gradients transitioning from `primary` to `primary_container`. For floating action buttons or temporary overlays, apply **Glassmorphism**: use semi-transparent surface colors with a `backdrop-blur` effect to let the underlying content peek through, softening the overall aesthetic.

---

## 3. Typography: Editorial Authority
We use a high-contrast pairing to distinguish between "Brand/Editorial" and "Functional/Utility."

- **The Voice (Display & Headlines):** **Space Grotesk** is used for all `display` and `headline` tokens. Its geometric but open nature provides a futuristic, professional edge. Use `headline-lg` (2rem) to create clear entry points in the layout.
- **The Engine (Title & Body):** **Inter** is our workhorse. It provides maximum legibility for the actual note content.
- **Visual Scale:** Maintain a generous scale. Use `display-lg` (3.5rem) sparingly for "Digital Concierge" moments—like welcoming a user back—to establish an editorial hierarchy.

---

## 4. Elevation & Depth
Hierarchy is achieved through **Tonal Layering**, not structural lines.

- **The Layering Principle:** Place a `surface_container_lowest` (Pure White) card on a `surface_container_low` section. This creates a soft, natural "lift" that feels premium and intentional.
- **Ambient Shadows:** Shadows are reserved for floating elements (menus, modals). They must be extra-diffused: 
  - *Blur:* 16px - 32px
  - *Opacity:* 4% - 8% 
  - *Color:* Use a tinted version of `on_surface` (e.g., a very dark blue-grey) rather than pure black to mimic natural light.
- **The "Ghost Border" Fallback:** If a border is required for accessibility, use `outline_variant` at **20% opacity**. Never use 100% opaque strokes.

---

## 5. Components

### The Note Editor (Signature Component)
- **Lined Notepad Aesthetic:** The main editor uses `surface_container_lowest` as a background with subtle 1px horizontal lines using `outline_variant` at 10% opacity, spaced according to the `spacing-6` (2rem) token.
- **Editorial Margin:** A vertical "accent" line using the `secondary` color (2px width, 10% opacity) should sit on the left-hand side to mimic classic legal pads.

### Buttons
- **Primary:** Gradient from `primary` to `primary_container`, `rounded-md` (0.375rem). No shadow unless hovered.
- **Tertiary:** Text-only in `primary` with no container. High vertical padding (`spacing-2`).

### Cards & Lists
- **Forbid Divider Lines:** Use `spacing-4` (1.4rem) or `spacing-5` (1.7rem) of vertical white space to separate list items. 
- **Active State:** Instead of a border, an active list item should shift to `surface_container_high` with a 4px `primary` left-border accent.

### Input Fields
- **Style:** Underline-only or subtle "ghost" background (`surface_container_highest`). 
- **Interaction:** On focus, the background transitions to `surface_container_lowest` with a subtle glow using the `primary_fixed` color.

### Avatars
- Use the defined avatar color array for user initials. All avatars must be `rounded-full` with a 2px "white space" gap (`surface`) if overlapping in a group.

---

## 6. Do’s and Don’ts

### Do:
- **Do** use `spacing-8` and `spacing-10` for "Editorial Breathing Room" between major sections.
- **Do** overlap elements (e.g., a card slightly hanging off a container) to break the grid.
- **Do** use `Text Secondary` (#757575) for meta-information to keep the visual focus on the content.

### Don’t:
- **Don't** use 1px solid borders for any container—rely on background color shifts.
- **Don't** use standard "drop shadows" with high opacity.
- **Don't** crowd the interface. If it feels "functional," add more white space until it feels "editorial."
- **Don't** use pure black for text. Always use `on_surface` (#1a1c1c) for a softer, more premium read.