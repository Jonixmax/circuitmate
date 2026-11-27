# Límites y advertencias de seguridad

- **LED estándar (3–5 mm)**: máximo 20 mA continuos; recomendado 10 mA.
- **Resistencias comunes**: 1/4 W (0.25 W). Mantén la disipación por debajo del 50 % del valor nominal.
- **Pines de microcontrolador**: típicamente ≤ 20 mA por pin (Arduino UNO: 40 mA absoluto máximo). Para cargas mayores usa transistor o driver.
- **Divisor de voltaje**: no sirve para alimentar cargas con corriente significativa; es solo para señales.
- **Baterías LiPo/Li-ion**: nunca cortocircuitar, no descargar por debajo de 3.0 V/celda, no cargar sin cargador adecuado.
- **Motores**: añadir diodo de protección (flyback) y alimentar aparte del microcontrolador.
- **Red eléctrica (110/220 V AC)**: fuera del alcance de esta skill; recomendar supervisión de un profesional.
