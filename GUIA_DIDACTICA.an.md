# Guía didáutica · Piracy Sentinel (andaluh)

## 1. Presentación

Ehta guía acompaña a la herramienta **Piracy Sentinel / Centinela de
Piratería**, un auditor **defensivo** que detecta índisio de piratería de
software y de descarga de material protejío por loh derecho de autor.

Ehtá pensá pa:

- **Maestro** de informática, teunolohía, étnica o ciudanía dijitá.
- **Familia** que quieran revisá loh equipo de la casa.
- **Adminsitradore de sistema** de pyme, centro educativo y biblioteca.
- **Reponsable de cumplimiento** que nesesiten un primer inventario.

**Duración orientativa:** 4 sesione de 50 minuto (adaptable de 2 a 6).

## 2. Objetivo de aprendizaje

Al final, er alumnado será capaz de:

1. Distinguí **propiedá intelectual**, **licencia** y **piratería**.
2. Reconocé loh índisio técnico que deja er software sin licencia.
3. Ejecutá una auditoría local y leé loh informe (texto, JSON, CSV).
4. Interpretá falso positivo y justificá decisión con criterio.
5. Actuá de forma étnica: informá, no humillá y repetà la privasidá.

## 3. Concepto clave

| Concepto | Idea clave |
|---|---|
| **Derecho de autor** | Proteje la obra y regula su uso, copia y distribución. |
| **Licencia** | Permiso con condicione: libre, propietaria, educativa… |
| **Piratería** | Uso o distribución sin autorisá de una obra protejía. |
| **Release / escena** | Publicacione no oficiale con nombre y grupo carauterístico. |
| **P2P** | Rede entre iguale: torrent, magnet, eDonkey… |
| **Descarga direta** | Servidore que ofresen fichero sin autorisación. |
| **Índisio** | Señá que orienta una revisión; **no** e una prueba. |
| **Falso positivo** | Coincidencia técnica que no implica infración. |

## 4. Preparación del maestro

1. Descarga o clona er repositorio.
2. Ejecuta `python3 piracy_sentinel.py self-test` y comprueba que to pasa.
3. Prepara una carpeta de práctica **con dato fictisio** (no use material
   real protejío ni dato personale del alumnado).
4. Revisa la base `data/indicators.json` y ajústala a tu contexto.
5. Lee er aviso legá y er apartao de privasidá del README.

> **Regla de oro:** la herramienta se ejecuta siempre en equipo propio o con
> autorisación escrita. Nunca en dispositivo ajeno sin permiso.

## 5. Sesione

### Sesión 1 — Étnica y derecho de autor (50 min)

- Lluvia de idea: «¿Qué e grati en Internet?».
- Esplicación del derecho de autor, la licencia y er dominio público.
- Debate: copiá un programa, una película o un libro no e lo mihmo que copiá
  una idea.
- Actividad: clasificá 8 caso en «legal / dudoso / ilegal».

### Sesión 2 — Cómo funciona la deteción (50 min)

- Mostrá la tabla de categoría del README.
- Esplicá nombre, estensión, texto y dominio como fuente de índisio.
- Demostración en vivo con la carpeta fictisia.
- Actividad: cada grupo predise qué va a encontrá y por qué.

### Sesión 3 — Tallé de auditoría (50 min)

```bash
python3 piracy_sentinel.py scan carpeta_practica
python3 piracy_sentinel.py --format json --output informe.json scan carpeta_practica
python3 piracy_sentinel.py --format csv  --output informe.csv  scan carpeta_practica
```

- Analisá er informe y separá **índisio claro** de **falso positivo**.
- Discutí er concepto de severidá y er umbral `--min-severity`.
- Actividad: redactá un informe corto con recomendacione.

### Sesión 4 — Privasidá, legalidá y cierre (50 min)

- ¿Qué dato contiene un historial de navegación? ¿Quién lo pue leé?
- Cómo minimisá dato y cómo borrá un informe.
- Debate final: ¿detectá e lo mihmo que castigá?
- Evaluación y autoevaluación.

## 6. Actividade

### Actividad A — Clasifica loh caso

| Caso | Legal / dudoso / ilegal |
|---|---|
| Instalá una distribución GNU/Linux | |
| Usá una licencia educativa caducá | |
| Descargá una película de un sitio warez | |
| Copiá un fragmento con cita acadénica | |
| Compartí un keygen con la clase | |
| Usá software libre en el aula | |
| Bajá un libro de una biblioteca dijitá | |
| Instalá una versión «portable» sin licencia | |

### Actividad B — Informe de auditoría

En grupo de 3, redactá un informe de una página con:

1. Objetivo y arcanse.
2. Metodolohía y herramienta usá.
3. Hallasgo (con severidá y evidencia).
4. Falso positivo y cómo se descartaron.
5. Recomendacione y reponsable.
6. Midía de protección de dato.

### Actividad C — Mejora la base de indicadore

Añadí tre indicadore propio justificando su utilidá y su riesgo de falso
positivo. Probadlo con `--indicators`.

## 7. Evaluación

| Criterio | Peso | Indicador |
|---|---|---|
| Comprensión conceptual | 25 % | Distingue licencia, piratería e índisio |
| Uso correcto de la herramienta | 20 % | Ejecuta y esporta informe |
| Análisis crítico | 25 % | Identifica falso positivo |
| Étnica y privasidá | 20 % | Repeta dato y persona |
| Comunicación | 10 % | Informe claro y rigoroso |

## 8. Pregunta frecuente

**¿La herramienta demuestra un delito?**
No. Detecta índisio. La calificación jurídica nesesita análisis profesional.

**¿Puedo usala en er móvil?**
Er motor e Python y se pue ejecutá donde haya Python; loh binario se publican
pa escritorio. Er historial móvil no ehtá soportao de serie.

**¿Borra loh fichero?**
No. Solo informa. Er borrao o er bloqueo lo deside la persona reponsable.

**¿Manda dato a Internet?**
No. To er análisis e local.

**¿Qué hago si encuentro un hallasgo real?**
Documenta, informa por loh cauce previsto y suhtituye er software por
alternativa legale o libre. No espongas públicamente a nadie.

## 9. Recurso

- Licencia de software libre: <https://opensource.org/licenses>
- Creative Commons: <https://creativecommons.org/licenses/>
- Oficina de Propiedá Intelectuá de la UE: <https://euipo.europa.eu/>
- OMPI: <https://www.wipo.int/>

## 10. Nota final

Detectá no e lo mihmo que jurgá. Er objetivo de ehta guía e formá persona
capase de **usá la teunolohía con criterio, legalidá y repeto**.
