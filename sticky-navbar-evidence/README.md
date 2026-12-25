# Sticky navigation validation
Related to hotosm/fAIr#326, first suggestion only.

Screenshots use the actual local frontend, with external network requests blocked (API replies stubbed with empty JSON). No production changes. Captured at 700px scroll on /about, before and after CSS change, on desktop (1440×900) and mobile (390×844). JPEG conversions preserve the original views.

| Viewport | Before top | After top |
| --- | ---: | ---: |
| desktop | -700px | 0px |
| mobile | -700px | 0px |

Commands from the frontend directory:
- pnpm install --frozen-lockfile
- pnpm test --run src/components/layouts/navbar (35 passed)
- pnpm test --run (1209 passed, 1 skipped, 144 test files)
- pnpm build (passed; standard large-chunk warning)
- pnpm exec oxfmt --check [three changed TSX files]
- git diff --check

Backend and deployed-environment integration were not tested because no backend code changes.
