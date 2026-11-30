---
version: alpha
name: MyTheme — Derivation Blackboard (video / frame layer)
description: >
  A math-explainer look: one idea drawn, transformed and connected on a pure black ground.
  The only voice is a LaTeX-style serif; colour is meaning — every concept owns one hue and
  keeps it in every formula and every diagram. Thin white axes, solid arrows, no shadow,
  no glow, no chrome. Motion is a continuous derivation paced by the narration: strokes are
  written, formulas morph term by term, 3D is shown by a slow camera orbit.
unit: the frame — 1920×1080 primary; 9:16 and 1:1 allowed
principle: colour is meaning · one idea per beat · the derivation never cuts
source: >
  Grammar sampled from a screenshot of a math-explainer video plus the genre's known conventions.
  Hex values marked "est." are estimates; re-measure against the reference with
  `npx hyperframes snapshot --at <t> --against ref.mp4` before treating them as final.

colors:
  ground: "#000000"
  ink: "#ECE6E2" # formulas, labels, neutral terms
  axis: "#FFFFFF" # axes and tick marks, drawn thin
  neutral: "#9A9A9A" # est. — terms with no assigned meaning (grey vectors)
  concept-1: "#F0C419" # est. — gold-yellow (e.g. the first named concept)
  concept-2: "#2E9E5B" # est. — deep green
  concept-3: "#58C4DD" # blue
  concept-4: "#FC6255" # red
  relation: "#F28B82" # est. — soft red for difference / relation lines between concepts
  highlight: "#FFFF00" # rare: a single term the narration is pointing at

typography:
  # One family for everything. Latin Modern Roman / CMU Serif need @font-face (not bundled);
  # EB Garamond is the bundled fallback.
  equation:
    {
      fontFamily: "Latin Modern Roman",
      cqw: 2.6,
      weight: 400,
      style: "upright",
      note: "headline formula, top-centred",
    }
  vector-label:
    {
      fontFamily: "Latin Modern Roman",
      cqw: 1.6,
      weight: 400,
      style: "italic",
      note: "label sits at the arrow tip, same colour as the arrow",
    }
  small-label:
    {
      fontFamily: "Latin Modern Roman",
      cqw: 1.0,
      weight: 400,
      style: "upright",
      note: "secondary labels, grey or concept colour",
    }
  title: { fontFamily: "Latin Modern Roman", cqw: 4.0, weight: 400, note: "chapter titles only" }
  cjk-body:
    { fontFamily: "Noto Serif TC", cqw: 1.6, weight: 400, note: "Chinese text; needs @font-face" }

spacing:
  pad-top: "6cqh" # formula baseline band
  pad-x: "8cqw"
  gap-formula-diagram: "8cqh"

components:
  equation-line:
    placement: "top, horizontally centred, ≤ 70cqw wide"
    description: "Each term coloured by its concept; operators and brackets in {colors.ink}."
  axes-3d:
    stroke: "0.08cqw {colors.axis}"
    ticks: "short ticks at even spacing, no numbers, no grid"
    description: "Perspective axes drawn as thin lines; depth comes only from projection."
  vector:
    stroke: "0.18cqw"
    head: "solid filled triangle"
    color: "{colors.concept-*} or {colors.neutral}"
    description: "Solid arrow from origin; label at tip in the same colour."
  relation-line:
    stroke: "0.1cqw {colors.relation}"
    description: "Thin line or arrow joining two vector tips to show a difference / analogy."
---

# MyTheme — Derivation Blackboard

## Overview

A frame is a blackboard mid-derivation. The viewer watches an idea get **written, transformed
and connected**, never a slide that appears. The screen holds only mathematical objects:
formulas, axes, vectors, points. Nothing decorates.

**Key characteristics:**

- **Pure black ground.** Flat `#000000`, no gradient, texture, vignette or glow.
- **One typeface.** A LaTeX Computer Modern–style serif; upright for formulas, italic for vector labels.
- **Colour is meaning.** Each concept owns one colour for the whole film and keeps it in the formula _and_ the diagram, so the viewer links them without reading. Operators and neutral terms stay ink or grey.
- **Thin geometry.** Axes are hairline white with ticks, no grid. Vectors are solid arrows 2–3× the axis weight.
- **Big silence.** Formula top-centre, diagram in the lower-middle, 50–60% of the frame empty. No corner labels, logos, frames or HUD.

### Frame Craft Bar

- **Colour audit:** every coloured term in a formula has a same-coloured object in the diagram (and vice versa). Uncoloured = neutral.
- **One idea per beat:** at most one new object or one transformation per narration sentence.
- **Hero size:** the diagram fills ≥ 40% of the frame height; never a small figure floating in the middle.
- **Failure looks like:** a dark-mode slide deck — glowing cards, gradient titles, icons, bullet lists.

## Colors

- Ground is always `{colors.ground}`. Ink is warm off-white, not pure white; pure white is reserved for axes.
- Assign `concept-1…4` in order of first appearance and never reassign them within a film.
- `{colors.relation}` is only for lines that express a relation between two concepts (difference, analogy).
- `{colors.highlight}` is used at most once per scene, on the term the narration is pointing at.
- Concept colours at full saturation; nothing below 60% opacity except a term being faded out.

## Typography

- Formulas are typeset as math (render LaTeX with a vendored KaTeX/MathJax build or pre-rendered SVG; never fetch it at render time).
- Labels sit at the arrow tip, slightly offset outward, in the arrow's colour.
- Chinese text uses `{typography.cjk-body}` and stays short; the formula carries the idea.
- Legibility floor: 2.6% of the frame's short side for anything that must be read.

## Motion

- **Write-on:** text and lines appear by stroke drawing (outline traced, then fill), 0.8–1.5 s; a formula writes left to right.
- **Morph, don't swap:** going from one formula to the next, matching terms travel to their new positions; only new terms write in and dropped terms fade out. Never cut between formulas.
- **Ease:** symmetric smooth S-curve for almost everything (`power2.inOut`, `--ease-standard`); 1–2 s per action. No bounce, no overshoot, no springs.
- **Growing objects:** vectors grow from the origin to their tip; relation lines draw from one tip to the other.
- **3D:** the objects hold still; the camera orbits slowly (3–5° per second) to reveal depth.
- **Pacing:** follow the narration. One action per sentence, then hold still until the next sentence. A landed formula never drifts or pulses.
- **Clearing:** a scene ends by fading or moving its objects away; the next idea grows from empty black. Hard cuts only between chapters.

## Sound

- Narration-led, calm pace. Music is soft and sparse, mostly at chapter boundaries.

## BANNED

- Gradients, glow, bloom, particles, glass cards, drop shadows, rounded containers.
- Any second typeface; sans-serif display type; bold weights.
- Re-colouring a concept mid-film; using a concept colour for decoration.
- Icons, emoji, stock imagery, bullet lists, corner labels.
- Elements that fade-and-slide-up; idle breathing or floating; bounce.
