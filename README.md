![AZWORX SCIENCE — aerospace repository header](https://raw.githubusercontent.com/AZWORXSCIENCE/.github/8484d5889581d0a60b0e62708364656e65051f30/branding/repositories/aerospace/header.svg)

# aerospace
Ilmu penerbangan dan antariksa

**Draft-active · Applied & Advanced Sciences** — Civil aerospace education and astronomy-related models. Core [1.2.0](https://github.com/AZWORXSCIENCE/core/tree/538f9dc36969837593076d0c4921b22f181a10e8) pinned. Founder provided Gemini research; ChatGPT performed engineering integration. All content is an educational draft, L0 / NOASSERTION. No scientific certification, release, blanket license grant or hazardous real-world procedures. Human scientific and rights reviews remain pending.

## Mission 08 — six concept packages

- [atmosphere](concepts/atmosphere/theory.md) · `aerospace.fundamentals.atmosphere` · [Bahasa Indonesia](concepts/atmosphere/learn.id.md)
- [aerodynamics](concepts/aerodynamics/theory.md) · `aerospace.fundamentals.aerodynamics` · [Bahasa Indonesia](concepts/aerodynamics/learn.id.md)
- [flight forces](concepts/flight-forces/theory.md) · `aerospace.fundamentals.flight-forces` · [Bahasa Indonesia](concepts/flight-forces/learn.id.md)
- [flight stability](concepts/flight-stability/theory.md) · `aerospace.fundamentals.flight-stability` · [Bahasa Indonesia](concepts/flight-stability/learn.id.md)
- [orbital mechanics](concepts/orbital-mechanics/theory.md) · `aerospace.fundamentals.orbital-mechanics` · [Bahasa Indonesia](concepts/orbital-mechanics/learn.id.md)
- [satellite motion](concepts/satellite-motion/theory.md) · `aerospace.fundamentals.satellite-motion` · [Bahasa Indonesia](concepts/satellite-motion/learn.id.md)

## Reproduce engineering checks

With Core checked out at the pinned revision:

```sh
python path/to/core/validator.py concepts/*/concept.json
python -I -B tests/run_cases.py .
```

[Mission plan](MISSION_08_PLAN.md) · [Research summary](RESEARCH_SUMMARY.md) · [Integration evidence](evidence/mission-08-integration.json) · [Source registry](SOURCE_REGISTRY.json) · [Contributing](CONTRIBUTING.md) · [Agent instructions](AGENTS.md).

[Organization registry](https://github.com/AZWORXSCIENCE/science/blob/main/registry/repositories.json) · [Governance V2.1](https://github.com/AZWORXSCIENCE/science/blob/main/decisions/0002-governance-v2.1.md) · [Multi-license policy](https://github.com/AZWORXSCIENCE/science/blob/main/LICENSING.md). Existing Atlas branding preserved.
