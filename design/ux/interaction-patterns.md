# Interaction Pattern Library: Mortal Ascension

> **Status**: Stable  
> **Author**: UX Designer / Technical Director  
> **Last Updated**: 2027-01-01 (UI/HUD, DECISIONS §13)<br>
> **Previous**: 2026-11-30 (DECISIONS §13: bỏ nhãn dark fantasy palette chung); 2026-09-16<br>
> **Version**: 1.0  
> **Engine**: Unreal Engine 5.7  
> **UI Framework**: Unreal Motion Graphics (UMG) + CommonUI Plugin  
> **Related Documents**:
> - [`design/art/art-bible.md`](file:///mnt/Data/Projects/project-games/design/art/art-bible.md) — Visual standards, core & UI palette, typography, ornamentation (biome palettes in `design/art/pixel-art-asset-standard.md` §04)
> - [`design/accessibility-requirements.md`](file:///mnt/Data/Projects/project-games/design/accessibility-requirements.md) — Standard Tier commitments
> - [`design/gdd/combat-hud.md`](file:///mnt/Data/Projects/project-games/design/gdd/combat-hud.md) — Combat HUD GDD

---

## 1. Introduction & CommonUI Architecture

This interaction pattern library serves as the single source of truth for all user interaction behaviors in *Mortal Ascension*. All UI widgets are built on Unreal Engine 5.7 **CommonUI** to guarantee seamless input switching between Keyboard/Mouse and Gamepads, deterministic focus management, and automatic back-stack navigation.

### Core CommonUI Base Classes Used:
- `UCommonUserWidget`: Base for all non-interactive visual containers.
- `UCommonButtonBase`: Base for all clickable, focusable, and hoverable controls.
- `UCommonActivatableWidget`: Base for screens, modals, and fullscreen menus that manage input capture and back-stack layers.
- `UCommonActivatableWidgetContainer`: Manages stacked menus (e.g. Main Menu -> Settings -> Keybinds).

---

## 2. Pattern Catalog Index

| Pattern Name | Category | Description | Primary Engine Class | Used In (Screens) | Status |
|--------------|----------|-------------|----------------------|-------------------|--------|
| **Button (Primary)** | Input | Main call-to-action button with forged-iron & aged-bronze/gold trim. High visual emphasis. | `UCommonButtonBase` | Main Menu, Dialogue Confirm, Crafting | Stable |
| **Button (Secondary)** | Input | Auxiliary actions, cancel, or navigation tab. Subtle iron border. | `UCommonButtonBase` | Modal Dialogs, Settings, Inventory Tabs | Stable |
| **Button (Destructive)** | Input | Critical irreversible actions (Dismantle, Discard, Delete Character). Crimson glowing trim. | `UCommonButtonBase` | Item Salvage, Character Deletion | Stable |
| **Inventory Slot** | Game-Specific | Grid cell representing item slots, supporting drag-drop, hover comparison, and quick-equip. | `UCommonButtonBase` | Inventory Screen, Equipment Sheet, Stash | Stable |
| **Ability / Skill Slot** | Game-Specific | Combat action button displaying cooldown sweep, mana cost, and active activation state. | `UCommonButtonBase` | Combat HUD, Grimoire | Stable |
| **Health & Posture Bar** | Game-Specific | Dynamic combat meter displaying HP, Mana, Stamina, and Stagger/Posture break with ghosting damage. | `UCommonUserWidget` | Combat HUD, Boss Health Bar | Stable |
| **Context Action Prompt** | Game-Specific | World prompt showing the current binding and action, such as `G` to talk to an NPC. | `UCommonUserWidget` | World Interaction, NPC dialogue, Chests | Stable |
| **Floating Combat Text** | Game-Specific | Screen-space / world-anchored damage numbers, critical strike popups, and posture break text. | `AActor` / Pooled Widget | Combat HUD, Floating Feedback | Stable |
| **Status Effect Icon** | Game-Specific | Buff / debuff indicator displaying radial duration cooldown and stack count badges. | `UCommonUserWidget` | Combat HUD, Player Frame, Boss Frame | Stable |
| **Dialogue Box** | Game-Specific | Narrative interaction interface featuring character portrait, typewriter dialogue, and choices. | `UCommonActivatableWidget` | NPC Dialogue, Story Quests | Stable |
| **Modal Dialog** | Feedback / Layout | Focus-trapping popup window darkening background screen for confirmations or alerts. | `UCommonActivatableWidget` | Confirmation Prompts, Alerts | Stable |
| **Tooltip & Item Compare** | Feedback | Contextual comparison popup displaying item stats, gear score diffs (green/red), and lore. | `UCommonUserWidget` | Inventory, Merchant, Equipment | Stable |
| **Focus Navigation** | Navigation | Deterministic D-pad and arrow navigation with sound feedback and focus memory. | `UCommonUIActionRouter` | All Menus and Panels | Stable |

---

## 3. Detailed Pattern Specifications

### 3.1 Button (Primary, Secondary, Destructive)
- **Visual Appearance**:
  - *Primary*: Dark wrought iron background (`#1A1715`), ornate aged bronze border (`#C89B3C`), ivory text (`#F0EDE6`).
  - *Secondary*: Slate stone background (`#141312`), weathered silver border (`#787672`), light grey text (`#D0CFCB`).
  - *Destructive*: Deep char background (`#1F0E0E`), bloodstone crimson border (`#A82424`), flame red text (`#FF6B6B`).
- **Interaction States**:
  - *Normal*: 100% scale, base border opacity 70%.
  - *Hovered (Mouse)*: Scale 103%, border opacity 100% with subtle inner glow, SFX: `SFX_UI_Hover`.
  - *Focused (Gamepad)*: Animated golden pulse corner brackets, SFX: `SFX_UI_Focus`.
  - *Pressed*: Scale 98%, brightness drop by 15%, SFX: `SFX_UI_Click`.
  - *Disabled*: 40% opacity, greyscale desaturation, no hover/click response.
- **Accessibility Notes**: Minimum hit box $48 \times 48\text{ px}$. Contrast ratio $\ge 4.5:1$. Full keyboard Enter/Space and Gamepad Face Button Bottom (`A` / `Cross`) activation.

### 3.2 Inventory Grid Slot & Item Cell
- **Visual Appearance**:
  - Square slot ($64 \times 64\text{ px}$ at 1080p, scales to $96\text{ px}$ at 4K).
  - Background: Sunken stone socket (`#100F0E`) with faint inner shadow.
  - Pair each [equipment rarity](../gdd/itemization.md) border with a mark. Use grey ● Common, green ◆ Uncommon, blue ▲ Rare, purple ⬟ Epic and gold ★ Legendary.
  - [Skill books](../gdd/skill-progression-system.md) have a separate Normal / Rare / Epic / Mythic scale. The red-gold Mythic swatch awaits art approval. Never use `#9E1A1A` or `#EF4444` for loot or give it a red world beam.
  - Stack Count: Bottom-right corner in 16px bold white text with 1px black outline.
- **Interaction States**:
  - *Hover / Focus*: Rarity border brightness +30%, displays linked Item Comparison Tooltip instantly (0.1s debounce).
  - *Left Click / Face Button Down*: Select / pick up item for Drag-and-Drop.
  - *Right Click / Face Button Top (`Y` / `Triangle`)*: Context action (Use potion, Quick-equip weapon, Split stack).
  - *Item Moving*: Semi-transparent ghost sprite follows cursor / gamepad reticle. Original slot shows dashed highlight.
- **Data Linkage**: Directly backed by `FFastArraySerializer` on the client (ADR-0003). Mutations dispatch Server RPCs; client UI displays optimistic ghost states during validation.

### 3.3 Ability / Skill Slot (Combat HUD)
- **Visual Appearance**:
  - Place the 32 × 32 pixel icon at integer scale inside its 56 × 56 px circular or shield-shaped frame. Fit the four Action Deck slots and four Quickbar slots beside the bars in the lower-left [player cluster](../gdd/combat-hud.md), about 560–600 px wide at 1080p.
  - Cooldown Overlay: Radial clockwise sweep using dynamic material instance (`MIC_CooldownSweep`), dark semi-transparent mask (`#000000AA`).
  - Remaining seconds displayed in center in bold white text when cooldown $> 1.0\text{s}$; tenths of a second when $< 1.0\text{s}$.
  - Cost Overlay: Dimmed with blue diagonal hash when insufficient Mana/Stamina.
  - Show the bound key. Defaults are `Q`, `E` and `R` for the primary class, `F` for the secondary class and `1–4` for consumables. Combat gamepad bindings await approval.
- **Interaction States**:
  - *Triggered*: Instant golden flash flare (`0.15s`), triggers PaperZD animation montage via GAS bridge (ADR-0002).
  - *On Cooldown*: Rejected click produces soft audio error `SFX_UI_Ability_Cooldown` and subtle red border twitch.

### 3.4 Health, Stamina & Posture Bar
- **Visual Appearance**:
  - Layered `UProgressBar`:
    - Layer 1 (Background): Dark charcoal groove (`#0B0B0C`).
    - Layer 2 holds the old HP in amber `#D49B2A` for 0.40 s, then interpolates towards current HP with `FInterpTo` at speed 3.5.
    - Layer 3 shows player HP `#C42021`, Mana `#205FC4` and Stamina `#1ED5C6`. The thin player Posture bar `#B0B4BC` fades at zero. Use `#E6A122` for boss Posture below boss HP.
- **Interaction & Feedback**:
  - Damage immediately reduces the foreground bar. Camera shake respects the accessibility setting.
  - At 100% Posture, crack the boss bar and play `SFX_Combat_PostureBreak`. End the cue on execution or timeout. Read up to four part icons from the boss data and strike through broken parts in amber `#E6A122`.

### 3.5 Context Action World Prompt (2.5D World-Space)
- **Visual Appearance**:
  - 2.5D Billboard Widget anchored above world interactables (NPCs, Chests, Shrines).
  - Pair a localized verb with the current binding. The default NPC action is `G`. In combat, the execution prompt uses Attack (left click) or Interact (`G`). Space always dodges in gameplay. Gamepad actions remain open.
- **Behavior & Distance Culling**:
  - Fade the NPC prompt in over 0.2 s within 300 cm. Show the amber `#E6A122` execution reticle at `Socket_Execution` only within 250 cm of a staggered target and with [execution priority](../gdd/multiplayer-coop.md).
  - Automatically sorts depth with sprite characters and scene geometry to prevent occluding the player character.
  - Clamps to screen edge with subtle arrow pointer if target is off-screen but within active interaction tether.

### 3.6 Floating Combat Text (Damage Numbers)
- **Visual Appearance**:
  - Use Barlow Condensed numerals with a dark outline. Use Be Vietnam Pro for body text and Cormorant Garamond for headings.
  - Color Palette:
    - Normal hits use bone white `#E8ECEB`.
    - Critical strikes pop upward at 1.5× scale in gold `#FFD700`.
    - Elemental Fire / Dark / Frost: Orange (`#FF5500`), Violet (`#8A2BE2`), Cyan (`#00FFFF`).
    - Healing: Emerald Green (`#2ECC71`).
    - Posture damage uses amber `#E6A122` and travels towards the target’s Posture bar.
- **Animation Pattern**:
  - Normal hits follow a short parabolic arc. Damage numbers fade out by 0.60 s.
  - Reuse up to 50 preallocated elements (`MaxPoolSize`) across all concurrent damage numbers.

### 3.7 Tooltip & Item Comparison Popup
- **Visual Appearance**:
  - Double-panel layout when comparing equipped vs. inventory item.
  - Left panel: Currently equipped item. Right panel: Inspected item.
  - Header: Item Name in rarity color + Item Type / Subtype.
  - Stats Differential: Green (`+#%`) for superior stats; Red (`-#%`) for inferior stats; Grey for identical stats.
- **Positioning**:
  - Smart viewport clamping: automatically flips from right of cursor to left if approaching screen edge.
  - Gamepad mode: Statically docks to dedicated inspection frame next to inventory grid.

### 3.8 Focus Management & Navigation (CommonUI)
- **Gamepad D-Pad & Thumbstick Routing**:
  - Clear orthogonal grid routing (Up/Down/Left/Right).
  - Explicit `NextWidget` and `PreviousWidget` links on edge cells to prevent cursor trapping.
  - Focus Restore: When closing a sub-menu (e.g. Settings dialog), CommonUI automatically restores focus to the button that spawned it.
- **Cancel / Back Stack**:
  - With a modal open, Escape dismisses the topmost modal first. Outside combat with no modal open, Escape opens the system menu with four choices in order — Resume, Settings & Accessibility, Switch Character and Log Out. The online world keeps running. A gold border indicates damage immunity in Safe Zones.

---

## 4. Audio-Visual Feedback Matrix

| Action | Visual Feedback | Audio Feedback | Haptic Feedback (Gamepad) |
|--------|----------------|----------------|---------------------------|
| Menu Navigate | Focus frame pulse | `SFX_UI_Focus` (subtle stone tap) | None |
| Menu Select | Button click depression + flash | `SFX_UI_Confirm` (deep gong/bell) | Low-intensity rumble ($0.05\text{s}$) |
| Menu Cancel / Back | Slide out left / fade out | `SFX_UI_Cancel` (wood click) | None |
| Item Move / Drop | Ghost sprite drop shadow | `SFX_UI_Item_Place` (cloth/metal rustle) | Very light click |
| Posture Break | Screen flash + cracked gauge | `SFX_Combat_PostureBreak` (glass shatter) | High-intensity rumble ($0.3\text{s}$) |
| Ability Ready | Golden glint on icon border | `SFX_UI_Ability_Ready` (subtle chime) | None |

---

## 5. Approval Sign-off

- **UX Lead**: Approved  
- **Technical Director**: Approved (100% compliant with UE 5.7 CommonUI & UMG standards)  
- **Art Director**: Approved (Consistent with HD-2D Dark Fantasy palette)  
