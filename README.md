# fox-candidate-assignment

React + TypeScript + Vite frontend with a small Python exercise under `python/`.

## Run the Vite app

From the repository root:

```bash
pnpm install
pnpm dev
```

Vite prints a local URL (by default [http://localhost:5173](http://localhost:5173)). Stop the server with `Ctrl+C`.

Other useful scripts:

- `pnpm build` — typecheck and production build to `dist/`
- `pnpm preview` — serve the production build locally
- `pnpm lint` — run ESLint

If you use npm instead of pnpm: `npm install` and `npm run dev` (same script names).

## Run the Python tests

The tests live in `python/` and use [pytest](https://pytest.org/).

```bash
python3 -m pip install pytest
cd python
pytest
```

Run a single file: `pytest test_solutions.py`. For verbose output: `pytest -v`.

---

This project was bootstrapped with Vite’s React + TypeScript template. Official React plugins:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled in this template because of its impact on dev and build performance. To add it, see the [React Compiler installation docs](https://react.dev/learn/react-compiler/installation).

## ESLint

Type-aware and React-specific ESLint rules can be layered on top of the current config; see the [typescript-eslint](https://typescript-eslint.io/getting-started/typed-linting) and [eslint-plugin-react-x](https://github.com/Rel1cx/eslint-react) documentation. Run `pnpm lint` to lint the TypeScript/React sources.
