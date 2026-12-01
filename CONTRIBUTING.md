# Contributing

We want your skills, prompts and renders.

## Add a skill

1. Create `skills/<kebab-name>/SKILL.md` from [`templates/SKILL.template.md`](templates/SKILL.template.md).
2. Frontmatter needs `name` and a one-line `description` starting with **"Use when …"** – agents use it to decide when to load the skill.
3. Write **rules, not stories**: an imperative rule plus the reason. "Print the fit coupon first – a 3-hour print is a slow way to learn the slot is 0.4 mm tight." Not "On Tuesday the print failed…".
4. Put long reference material (dimension tables, datasheet notes) in `skills/<name>/references/`.
5. No secrets, tokens, personal paths or private URLs.

## Add a prompt

Copy [`templates/PROMPT.template.md`](templates/PROMPT.template.md) to `prompts/NN-short-name.md`. Include: when to use it, the prompt with `{{placeholders}}`, what a good answer contains, and the follow-ups you usually need.

## Add a script or example

- Scripts declare their dependencies in the docstring as a `uv run --with …` line.
- Anything that writes an STL must reload it and check it's one watertight solid.
- Add a render of the output to `examples/` if it's a showcase part.

## PR checklist

- [ ] Ran the scripts you touched
- [ ] No secrets / personal data
- [ ] Unverified physical claims are labelled as unverified
