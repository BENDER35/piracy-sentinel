# Guía didáutica · Piracy Sentinel (asturianu / bable)

## 1. Presentación

Esta guía acompaña a la ferramienta **Piracy Sentinel / Centinela de
Piratería**, un auditor **defensivu** que detecta indicios de piratería de
software y de descarga de material protexíu polos derechos d'autor.

Ta pensada pa:

- **Docentes** d'informática, teunoloxía, ética o ciudadanía dixital.
- **Families** que quieran revisar los equipos de casa.
- **Alministradores de sistemes** de pymes, centros educativos y biblioteques.
- **Responsables de cumplimientu** que necesiten un primer inventariu.

**Duración orientativa:** 4 sesiones de 50 minutos (adaptable de 2 a 6).

## 2. Oxetivos d'aprendizaxe

Al final, l'alumnáu sedrá capaz de:

1. Distinguir **propiedá intelectual**, **llicencia** y **piratería**.
2. Reconocer los indicios téunicos que dexa el software ensin llicencia.
3. Executar una auditoría local y lleer los sos informes (testu, JSON, CSV).
4. Interpretar falsos positivos y xustificar decisiones con criteriou.
5. Actuar de forma ética: informar, nun humildar y respetar la privacidá.

## 3. Conceutos clave

| Conceutu | Idea clave |
|---|---|
| **Derechu d'autor** | Protexe la obra y regula'l so usu, copia y distribución. |
| **Llicencia** | Permisu con condiciones: llibre, propietaria, educativa… |
| **Piratería** | Usu o distribución ensin autorizar d'una obra protexida. |
| **Release / escena** | Publicaciones non oficiales con nomes y grupos carauterísticos. |
| **P2P** | Redes ente iguales: torrent, magnet, eDonkey… |
| **Descarga direuta** | Servidores qu'ufierten ficheros ensin autorización. |
| **Indiciu** | Señal qu'orienta una revisión; **nun** ye una prueba. |
| **Falsu positivu** | Coincidencia téunica que nun implica infracción. |

## 4. Preparación del docente

1. Descarga o clona'l repositoriu.
2. Executa `python3 piracy_sentinel.py self-test` y comprueba que too pasa.
3. Prepara una carpeta de práctica **con datos ficticios** (nun uses material
   real protexíu nin datos personales del alumnáu).
4. Revisa la base `data/indicators.json` y axústala al to contestu.
5. Llee l'avisu llegal y l'apartáu de privacidá del README.

> **Regla d'oru:** la ferramienta s'executa siempre n'equipos propios o con
> autorización escrita. Nunca en dispositivos ayenos ensin permisu.

## 5. Sesiones

### Sesión 1 — Ética y derechos d'autor (50 min)

- Lluvia d'idees: «¿Qué ye gratis n'Internet?».
- Esplicación del derechu d'autor, les llicencies y el dominiu públicu.
- Debate: copiar un programa, una película o un llibru nun ye lo mesmo que
  copiar una idea.
- Actividá: clasificar 8 casos en «llegal / dudosu / illegal».

### Sesión 2 — Cómo funciona la detección (50 min)

- Amosar la tabla de categoríes del README.
- Esplicar nome, estensión, testu y dominiu como fontes d'indicios.
- Demostración en direutu cola carpeta ficticia.
- Actividá: cada grupu prediz qué va atopar y por qué.

### Sesión 3 — Taller d'auditoría (50 min)

```bash
python3 piracy_sentinel.py scan carpeta_practica
python3 piracy_sentinel.py --format json --output informe.json scan carpeta_practica
python3 piracy_sentinel.py --format csv  --output informe.csv  scan carpeta_practica
```

- Analizar l'informe y separtar **indicios claros** de **falsos positivos**.
- Aldericar el conceutu de severidá y el umbral `--min-severity`.
- Actividá: redactar un informe curtiu con recomendaciones.

### Sesión 4 — Privacidá, llegalidá y zarru (50 min)

- ¿Qué datos contién un historial de navegación? ¿Quién pue lleelo?
- Cómo minimizar datos y cómo desaniciar un informe.
- Debate final: ¿detectar ye lo mesmo que castigar?
- Evaluación y autoevaluación.

## 6. Actividaes

### Actividá A — Clasifica los casos

| Casu | Llegal / dudosu / illegal |
|---|---|
| Instalar una distribución GNU/Linux | |
| Usar una llicencia educativa caducada | |
| Descargar una película d'un sitiu warez | |
| Copiar un fragmentu con cita académica | |
| Compartir un keygen cola clase | |
| Usar software llibre nel aula | |
| Baxar un llibru d'una biblioteca dixital | |
| Instalar una versión «portable» ensin llicencia | |

### Actividá B — Informe d'auditoría

En grupos de 3, redactái un informe d'una páxina con:

1. Oxetivu y algame.
2. Metodoloxía y ferramienta usada.
3. Hallazgos (con severidá y evidencia).
4. Falsos positivos y cómo se descartaron.
5. Recomendaciones y responsables.
6. Midíes de protección de datos.

### Actividá C — Meyora la base d'indicadores

Amestái tres indicadores propios xustificando la so utilidá y el so riesgu de
falsu positivu. Probáilos con `--indicators`.

## 7. Evaluación

| Critoriu | Pesu | Indicador |
|---|---|---|
| Comprensión conceptual | 25 % | Distingue llicencia, piratería ya indiciu |
| Usu correutu de la ferramienta | 20 % | Executa y esporta informes |
| Analís críticu | 25 % | Identifica falsos positivos |
| Ética y privacidá | 20 % | Respeta datos y persones |
| Comunicación | 10 % | Informe claro y rigorosu |

## 8. Entrugues frecuentes

**¿La ferramienta demuestra un delitu?**
Non. Detecta indicios. La calificación xurídica rique analís profesional.

**¿Puedo usala nel móvil?**
El motor ye Python y pue executase onde haya Python; los binarios publicar pa
escritoriu. El historial móvil nun ta soportáu de serie.

**¿Borra los ficheros?**
Non. Solo informa. El borráu o'l bloquéu decídelos la persona responsable.

**¿Unvia datos a Internet?**
Non. Tol analís ye local.

**¿Qué fago si atopo un hallazgo real?**
Documenta, informa polos cauces previstos y sustituyi el software por
alternatives llegales o llibres. Nun espongas públicamente a naide.

## 9. Recursos

- Llicencies de software llibre: <https://opensource.org/licenses>
- Creative Commons: <https://creativecommons.org/licenses/>
- Oficina de Propiedá Intelectual de la UE: <https://euipo.europa.eu/>
- OMPI: <https://www.wipo.int/>

## 10. Nota final

Detectar nun ye lo mesmo que xulgar. L'oxetivu d'esta guía ye formar persones
capaces de **usar teunoloxía con criteriou, llegalidá y respetu**.
