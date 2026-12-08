# Guía didáctica · Piracy Sentinel

## 1. Presentación

Esta guía acompaña a la herramienta **Piracy Sentinel / Centinela de
Piratería**, un auditor **defensivo** que detecta indicios de piratería de
software y de descarga de material protegido por derechos de autor.

Está pensada para:

- **Docentes** de informática, tecnología, ética o ciudadanía digital.
- **Familias** que quieran revisar los equipos de casa.
- **Administradores de sistemas** de pymes, centros educativos y bibliotecas.
- **Responsables de cumplimiento** que necesiten un primer inventario.

**Duración orientativa:** 4 sesiones de 50 minutos (adaptable de 2 a 6).

## 2. Objetivos de aprendizaje

Al terminar, el alumnado será capaz de:

1. Distinguir **propiedad intelectual**, **licencia** y **piratería**.
2. Reconocer los indicios técnicos que deja el software sin licencia.
3. Ejecutar una auditoría local y leer sus informes (texto, JSON, CSV).
4. Interpretar falsos positivos y justificar decisiones con criterio.
5. Actuar de forma ética: informar, no humillar, y respetar la privacidad.

## 3. Conceptos clave

| Concepto | Idea clave |
|---|---|
| **Derecho de autor** | Protege la obra y regula su uso, copia y distribución. |
| **Licencia** | Permiso con condiciones: libre, propietaria, educativa, etc. |
| **Piratería** | Uso o distribución no autorizados de una obra protegida. |
| **Release / escena** | Publicaciones no oficiales con nombres y grupos característicos. |
| **P2P** | Redes entre iguales: torrent, magnet, eDonkey… |
| **Descarga directa** | Servidores que ofrecen ficheros sin autorización. |
| **Indicio** | Señal que orienta una revisión; **no** es una prueba. |
| **Falso positivo** | Coincidencia técnica que no implica infracción. |

## 4. Preparación del docente

1. Descargue o clone el repositorio.
2. Ejecute `python3 piracy_sentinel.py self-test` y compruebe que todo pasa.
3. Prepare una carpeta de práctica **con datos ficticios** (no use material
   real protegido ni datos personales del alumnado).
4. Revise la base `data/indicators.json` y ajústela a su contexto.
5. Lea el aviso legal y el apartado de privacidad del README.

> **Regla de oro:** la herramienta se ejecuta siempre sobre equipos propios o
> con autorización escrita. Nunca sobre dispositivos ajenos sin permiso.

## 5. Sesiones

### Sesión 1 — Ética y derechos de autor (50 min)

- Lluvia de ideas: «¿Qué es gratis en Internet?».
- Explicación de derecho de autor, licencias y dominio público.
- Debate: copiar un programa, una película o un libro no es lo mismo que
  copiar una idea.
- Actividad: clasificar 8 casos en «legal / dudoso / ilegal».

### Sesión 2 — Cómo funciona la detección (50 min)

- Mostrar la tabla de categorías del README.
- Explicar nombre, extensión, texto y dominio como fuentes de indicios.
- Demostración en vivo con la carpeta ficticia.
- Actividad: cada grupo predice qué encontrará y por qué.

### Sesión 3 — Taller de auditoría (50 min)

```bash
python3 piracy_sentinel.py scan carpeta_practica
python3 piracy_sentinel.py --format json --output informe.json scan carpeta_practica
python3 piracy_sentinel.py --format csv  --output informe.csv  scan carpeta_practica
```

- Analizar el informe y separar **indicios claros** de **falsos positivos**.
- Discutir el concepto de severidad y el umbral `--min-severity`.
- Actividad: redactar un informe breve con recomendaciones.

### Sesión 4 — Privacidad, legalidad y cierre (50 min)

- ¿Qué datos contiene un historial de navegación? ¿Quién puede leerlo?
- Cómo minimizar datos y cómo eliminar un informe.
- Debate final: ¿detectar es lo mismo que castigar?
- Evaluación y autoevaluación.

## 6. Actividades

### Actividad A — Clasifica los casos

| Caso | Legal / dudoso / ilegal |
|---|---|
| Instalar una distribución GNU/Linux | |
| Usar una licencia educativa caducada | |
| Descargar una película de un sitio warez | |
| Copiar un fragmento con cita académica | |
| Compartir un keygen con la clase | |
| Usar software libre en el aula | |
| Bajar un libro de una biblioteca digital | |
| Instalar una versión «portable» sin licencia | |

### Actividad B — Informe de auditoría

En grupos de 3, redactad un informe de una página con:

1. Objetivo y alcance.
2. Metodología y herramienta usada.
3. Hallazgos (con severidad y evidencia).
4. Falsos positivos y cómo se descartaron.
5. Recomendaciones y responsables.
6. Medidas de protección de datos.

### Actividad C — Mejora la base de indicadores

Añadid tres indicadores propios justificando su utilidad y su riesgo de falso
positivo. Probadlos con `--indicators`.

## 7. Evaluación

| Criterio | Peso | Indicador |
|---|---|---|
| Comprensión conceptual | 25 % | Distingue licencia, piratería e indicio |
| Uso correcto de la herramienta | 20 % | Ejecuta y exporta informes |
| Análisis crítico | 25 % | Identifica falsos positivos |
| Ética y privacidad | 20 % | Respeta datos y personas |
| Comunicación | 10 % | Informe claro y riguroso |

## 8. Preguntas frecuentes

**¿La herramienta demuestra un delito?**
No. Detecta indicios. La calificación jurídica requiere análisis profesional.

**¿Puedo usarla en el móvil?**
El motor es Python y puede ejecutarse donde haya Python; los binarios se
publican para escritorio. El historial móvil no está soportado de serie.

**¿Borra los ficheros?**
No. Sólo informa. El borrado o el bloqueo los decide la persona responsable.

**¿Envía datos a Internet?**
No. Todo el análisis es local.

**¿Qué hago si encuentro un hallazgo real?**
Documente, informe por los cauces previstos y sustituya el software por
alternativas legales o libres. No exponga públicamente a nadie.

## 9. Recursos

- Licencias de software libre: <https://opensource.org/licenses>
- Creative Commons: <https://creativecommons.org/licenses/>
- Oficina de Propiedad Intelectual de la UE: <https://euipo.europa.eu/>
- OMPI: <https://www.wipo.int/>

## 10. Nota final

Detectar no es lo mismo que juzgar. El objetivo de esta guía es formar personas
capaces de **usar tecnología con criterio, legalidad y respeto**.
