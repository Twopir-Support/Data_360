# Salesforce Data Cloud Expert Guide

Self-study course, implementation guide and interview handbook for Salesforce Data 360 (formerly Data Cloud), built around the **Asset Management 360** case study.

- `guide/src/*.html`: one chapter per file (Levels 1–12, SQL exercises, labs, mock interview, roadmap, assessment, references)
- `guide/data/*.json`: interview question bank (165 questions) and 25 scenarios
- `guide/SPEC.md`: authoring spec, verified platform facts and the canonical project data
- `guide/template.html`: page shell (layout, styles, navigation, search, interactive tools)

Build the single-page guide:

```bash
python3 guide/build.py && python3 guide/check.py
```

The output is `guide/dist/index.html`.
