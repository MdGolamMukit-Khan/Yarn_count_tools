# Yarn Count Tools

A yarn count **converter** and **calculator** for textile engineers and students.
Available as Python program and as a mobile-friendly web page.

**Live demo:** https://mdgolammukit-khan.github.io/Yarn_count_tools

## Features

- **Converter:** convert a count between direct and indirect systems
- **Calculator:** give any two of count, length and weight, and get the third
- **Units:**
  - Length: mm, inch, m, yd, km
  - Weight: mg, grain, g, oz, lb, kg
- Web page works offline in any browser, no installation needed

## Supported count systems

| Type | System | Definition | Tex |
|---|---|---|---|
| Direct | Tex | g per 1,000 m | count |
| Direct | Denier (Den) | g per 9,000 m | Den / 9 |
| Direct | Jute | lb per 14,400 yd | 34.45 x count |
| Direct | Mic | µg per inch | Mic / 25.4 |
| Indirect | English cotton count (Ne) | 840 yd hanks per lb | 590.54 / Ne |
| Indirect | Metric count (Nm) | km per kg | 1000 / Nm |
| Indirect | Worsted count (Nw) | 560 yd hanks per lb | 885.81 / Nw |
| Indirect | Woolen count (Yorkshire) | 256 yd skeins per lb | 1937.7 / count |

## How it works

Every count is first converted to **Tex**, then from Tex to the target system.
For the calculator, `Tex = weight (g) / length (km)`.

## Usage

### Web version
Open `index.html` in a browser, or use the live demo link above.

### Python version
Requires Python 3.

```
python yarn_count_converter.py
python yarn_count_calculator.py
```

## Examples

| Input | Result |
|---|---|
| 30 Ne | 19.685 Tex, 177.16 Den, 50.80 Nm, 45 Nw |
| 2 g of yarn, 100 m long | 20 Tex, 29.53 Ne |
| 30 Ne, 100 m | 1.968 g |
