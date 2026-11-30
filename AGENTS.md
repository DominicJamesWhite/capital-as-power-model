# Agent Guidelines

## Adding or Renaming Modules

- Every module registered in `registry.py` (`MODULES` or `REPLACEMENTS`) must have light and dark workbench images in `workbench/static/module_images/` (`<key>.png` and `<key>-dark.png`).
- After adding or renaming a module in `registry.py`, generate its images from the repository root:
  ```sh
  python workbench/make_images.py <key>
  ```
  Running `python workbench/make_images.py` with no arguments generates images for every registered module that does not have both files yet.
- Add the module's short label to `SHORT` and one-sentence summary to `LINE` in `workbench/static/app.js`, describe the module in `modules.md`, and verify with `python checks.py`.
