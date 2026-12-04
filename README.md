# Tefter sajt

https://tefter.edvinkovacevic.com — Astro, objava preko GitHub Actions na GitHub Pages pri svakom push-u na `main`.

- `npm run dev` lokalno, `npm run build` (`astro check` + build u `dist/`).
- Tekstovi su u `src/i18n/strings.ts` (`en`, `sr`), adresa i mejl u `src/consts.ts`.
- `/` i `/sr/` početna, `/mera/` i `/sr/mera/` Mera sa podrškom, `/mera/privacy/` politika privatnosti (en + sr).
- Bez kolačića, analitike, spoljnih fontova i skripti.
