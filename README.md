# Advanced Calculator

A powerful command-line calculator with extensive mathematical functions, unit conversions, and statistical analysis capabilities.

## Features

- **Basic Operations**: +, -, *, /, //, %, **
- **Mathematical Functions**: sin, cos, tan, sqrt, log, exp, factorial, fibonacci, prime numbers, and more (60+ functions)
- **Unit Conversions**: length, mass, temperature, volume, area, speed, time, pressure, energy, power, data
- **Base Conversions**: binary, octal, decimal, hexadecimal
- **Statistical Analysis**: mean, median, mode, standard deviation, variance, quartiles, correlation, regression
- **Variable Support**: store and use variables
- **History**: persistent calculation history

## Installation

```bash
git clone <repository-url>
cd calculator
```

## Usage

```bash
python3 main.py
```

### Examples

```
calc> 2 + 2
= 4

calc> sin(30, deg=True)
= 0.5

calc> !set x=10
Set x = 10

calc> x ** 2
= 100

calc> !conv 100 km m
100.0 km = 100000.0 m

calc> !base ff 16 10
ff (base 16) = 255 (base 10)

calc> !stat 1 2 3 4 5
Statistics:
  count: 5
  mean: 3.000000
  ...
```

## Commands

| Command | Description |
|---------|-------------|
| `!help` | Show help |
| `!history` | Show calculation history |
| `!vars` | List variables |
| `!set name=value` | Set variable |
| `!del name` | Delete variable |
| `!conv value unit1 unit2` | Unit conversion |
| `!base num from_base [to_base]` | Base conversion |
| `!stat data...` | Statistics |
| `!exit` | Exit |

## Requirements

- Python 3.7+

## License

MIT
