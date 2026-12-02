# domia-calculator

Owner calculator for Domia Stays Group S.L.: what a Benidorm tourist rental earns after the 10% VAT
(RDL 29/2026, from 1 Dec 2026), platform fees, Domia's 20% of net, running costs, IBI and Spanish
income tax (IRPF / IRNR), for Model A (managed in the owner's name) and Model B (Domia rents and sub-lets).
EN · ES · RO.

## Files
- `src/calculator.src.html` — the source. Edit this one.
- `src/build.py` — embeds the official logos from `src/brand/` and writes:
  - `index.html` — full page (GitHub Pages / website)
  - `dist/artifact.html` — body-only version published as the Claude artifact
- `src/brand/` — official monogram and logo, copied from `domia-website/preview/assets/brand/`.

Build: `python3 src/build.py`

## Putting it on domiastays.es
Replace the `<section class="calc navy">` … `</section>` block of `owner-calculator.html` with everything
between `<main id="main">` and `</main>` from `index.html`, and copy the `<style>` and `<script>` blocks.
The page already uses the website's tokens, fonts, header, footer and phone bar.

## Rates to review when the law changes
All in the `R` object at the top of the engine (`/* ===== ENGINE ===== */`): VAT, commission, IBI rate,
IRNR rates, state and Valencian IRPF scales, imputed-income scale. Platform fees and channel mix are inputs.
