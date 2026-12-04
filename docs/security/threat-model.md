# Threat model: alioth device tree

## System

Build configuration and data. The only code that runs on the phone is `libinit/` and `health/`; the Python scripts run on the builder's PC.

## Assets

- Correct heat, brightness and charging limits
- Integrity of the closed files after patching
- The list of repositories that a build downloads

## Entry points and attacker-controlled input

- Files from a stock ROM that a builder extracts
- Repositories named in `synkaeon.dependencies`
- Boot properties that `libinit/` reads to choose the phone's name and model

## Trust boundaries

1. Stock files to the build (checked by exact version)
2. Other repositories to the build
3. Vendor services to hardware nodes (`sepolicy/vendor`)

## Assumptions that the code cannot show

The closed files in `vendor/xiaomi` cannot be reviewed as source.
