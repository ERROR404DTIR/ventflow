# ventflow

Convert room volume and air-change target into a ventilation airflow requirement.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![MIT](https://img.shields.io/badge/license-MIT-green) ![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

<p align="center"><img src="assets/activity.svg" alt="ventilation airflow planner" width="520"></p>

## Quick start

```bash
python3 main.py
```

Example with explicit inputs:

```bash
python3 main.py --length 5 --width 4 --height 2.7 --ach 5
```

The program prints structured JSON and validates inputs. No API key, network connection, or third-party package is needed.

## Self-test

```bash
python3 main.py --self-test
```

## Notes

This is an estimate based on a simplified model. Confirm relevant standards, material specifications and site conditions before using results in real projects.

## Contributing

Issues and focused pull requests are welcome. Keep the tool dependency-free and add a reproducible self-test for behavior changes.
