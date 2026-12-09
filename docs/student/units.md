# Engineering units and conversions

Write the quantity and unit before writing code. Use SI internally by default and label any practical units such as mm, MPa or rpm explicitly. Python stores numbers; it does not know that a variable ending in `_mm` is a length.

| Conversion | Calculation | Check |
|---|---|---|
| mm to m | Divide by 1000 | 250 mm = 0.25 m |
| kN to N | Multiply by 1000 | 2.5 kN = 2500 N |
| mm² to m² | Multiply by 10⁻⁶ | 100 mm² = 0.0001 m² |
| mm³ to m³ | Multiply by 10⁻⁹ | 1000 mm³ = 0.000001 m³ |
| MPa to Pa | Multiply by 10⁶ | 100 MPa = 100,000,000 Pa |
| rpm to rad/s | Multiply by 2π/60 | 60 rpm = 2π rad/s |
| Celsius to kelvin | Add 273.15 | 0 °C = 273.15 K |

A temperature difference of 10 °C has the same magnitude as 10 K; do not add 273.15 to a temperature difference. Area and volume conversions square or cube the length factor.

Example: 10,000 N / 100 mm² = 100 N/mm² = 100 MPa. In SI, 10,000 / 0.0001 = 100,000,000 Pa. Both represent the same stress. Strain ΔL/L is dimensionless when both lengths use the same unit. These examples assume a simple uniform axial model and are teaching checks, not design approval.

Before accepting a result ask: Are units consistent? Is its order of magnitude plausible? Does a zero or doubled input behave as the model predicts? What input values would make the model invalid?
