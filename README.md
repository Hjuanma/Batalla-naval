# Proyecto: Juego de Batalla Naval en Terminal

## Historia de Usuario Principal

**Título:** Juego de Batalla Naval en terminal  

**Como** jugador de Batalla Naval  
**quiero** jugar en un tablero visualizado en la terminal mediante texto  
**para** ubicar mis barcos, atacar al oponente y seguir el progreso de la partida hasta que uno gane.  

---

## Historia de Usuario de Accesibilidad

**Título:** Representación clara de elementos en tablero  

**Como** jugador que visualiza el juego en una terminal  
**quiero** que cada celda del tablero tenga un símbolo claro y consistente  
**para** evitar confusiones y seguir fácilmente el progreso del juego.  

---

## Criterios de Aceptación

1. **Tablero en terminal**  
   - Se muestra en formato de texto con filas y columnas numeradas.  
   - Cada celda se representa con un símbolo claro:  
     - `~` (agua sin disparar aún).  
     - Letras (`A`, `S`, `D`) para barcos.  
     - `X` para impactos.  
     - `O` para agua disparada.  

2. **Flota de cada jugador**  
   - Cada jugador tiene:  
     - 1 Acorazado (`A`) de tamaño 4.  
     - 1 Submarino (`S`) de tamaño 3.  
     - 1 Destructor (`D`) de tamaño 2.  
   - Los barcos se colocan en coordenadas dentro de los límites del tablero (10x10).  
   - No se permite superposición.  

3. **Juego por turnos**  
   - Los jugadores alternan turnos.  
   - El jugador ingresa coordenadas por teclado.  
   - El sistema imprime el resultado en terminal (`agua`, `impacto`, `hundimiento`).  
   - El tablero se actualiza después de cada jugada.  

4. **Condiciones de victoria**  
   - El juego termina cuando un jugador pierde toda su flota.  
   - El sistema imprime un mensaje en terminal declarando al ganador.  

---

## Escenarios en Gherkin

### Feature: Juego de Batalla Naval en terminal  

**Scenario: Configuración inicial del juego**  
```
Given un tablero de 10x10 posiciones vacío mostrado en terminal
And cada jugador cuenta con 1 Acorazado (tamaño 4), 1 Submarino (tamaño 3) y 1 Destructor (tamaño 2)
When los jugadores colocan sus barcos mediante coordenadas ingresadas por teclado
Then los barcos deben aparecer representados con un carácter en el tablero mostrado en terminal
And ningún barco puede salirse de los límites o superponerse
```

---

**Scenario: Turnos de ataque**  
```
Given ambos jugadores tienen sus barcos colocados en el tablero
When un jugador ingresa por teclado la coordenada de ataque
Then el sistema imprime en terminal si el disparo fue agua, impacto o hundimiento
And el tablero en terminal se actualiza con "X" en caso de impacto y "O" en caso de agua
```

---

**Scenario: Hundimiento de la flota**  
```
Given un jugador pierde todos sus barcos
When el último barco es hundido
Then el sistema imprime en terminal un mensaje declarando al otro jugador como ganador
And el juego finaliza inmediatamente
```

---

## Ejemplo Visual del Tablero

### Tablero en blanco (10x10)  
```
    0 1 2 3 4 5 6 7 8 9
  ---------------------
0 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
1 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
2 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
3 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
4 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
5 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
6 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
7 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
8 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
9 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
  ---------------------
```

---

### Tablero con barcos colocados  
```
    0 1 2 3 4 5 6 7 8 9
  ---------------------
0 | A A A A ~ ~ ~ ~ ~ ~ |
1 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
2 | ~ ~ ~ S S S ~ ~ ~ ~ |
3 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
4 | ~ ~ ~ ~ D D ~ ~ ~ ~ |
5 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
6 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
7 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
8 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
9 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
  ---------------------
```

---

### Tablero durante la partida  
```
    0 1 2 3 4 5 6 7 8 9
  ---------------------
0 | X A A A ~ ~ ~ ~ ~ ~ |
1 | O ~ ~ ~ ~ ~ ~ ~ ~ ~ |
2 | ~ ~ ~ S X S ~ ~ ~ ~ |
3 | ~ ~ ~ ~ O ~ ~ ~ ~ ~ |
4 | ~ ~ ~ ~ D X ~ ~ ~ ~ |
5 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
6 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
7 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
8 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
9 | ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |
  ---------------------
```

---

## Glosario de símbolos  

- `~` → Agua sin disparar (espacio vacío inicial).  
- `A` → Acorazado (tamaño 4).  
- `S` → Submarino (tamaño 3).  
- `D` → Destructor (tamaño 2).  
- `X` → Impacto en un barco.  
- `O` → Disparo fallido (agua).  

---

## Notas Técnicas
- El juego será jugado únicamente en terminal.  
- No requiere interfaz gráfica.  
- Toda la interacción se realizará mediante entradas y salidas de texto.  
