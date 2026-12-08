# Guia didàctica · Piracy Sentinel (català)

## 1. Presentació

Aquesta guia acompanya l'eina **Piracy Sentinel / Centinela de Pirateria**, un
auditor **defensiu** que detecta indicis de pirateria de programari i de
descàrrega de material protegit pels drets d'autor.

Està pensada per a:

- **Docents** d'informàtica, tecnologia, ètica o ciutadania digital.
- **Famílies** que vulguin revisar els equips de casa.
- **Administradors de sistemes** de pimes, centres educatius i biblioteques.
- **Responsables de compliment** que necessitin un primer inventari.

**Durada orientativa:** 4 sessions de 50 minuts (adaptable de 2 a 6).

## 2. Objectius d'aprenentatge

En acabar, l'alumnat serà capaç de:

1. Distingir **propietat intel·lectual**, **llicència** i **pirateria**.
2. Reconèixer els indicis tècnics que deixa el programari sense llicència.
3. Executar una auditoria local i llegir-ne els informes (text, JSON, CSV).
4. Interpretar falsos positius i justificar decisions amb criteri.
5. Actuar èticament: informar, no humiliar i respectar la privacitat.

## 3. Conceptes clau

| Concepte | Idea clau |
|---|---|
| **Dret d'autor** | Protegeix l'obra i regula l'ús, la còpia i la distribució. |
| **Llicència** | Permís amb condicions: lliure, propietària, educativa… |
| **Pirateria** | Ús o distribució no autoritzats d'una obra protegida. |
| **Release / escena** | Publicacions no oficials amb noms i grups característics. |
| **P2P** | Xarxes entre iguals: torrent, magnet, eDonkey… |
| **Descàrrega directa** | Servidors que ofereixen fitxers sense autorització. |
| **Indici** | Senyal que orienta una revisió; **no** és una prova. |
| **Fals positiu** | Coincidència tècnica que no implica infracció. |

## 4. Preparació del docent

1. Descarregueu o cloneu el repositori.
2. Executeu `python3 piracy_sentinel.py self-test` i comproveu que tot passa.
3. Prepareu una carpeta de pràctica **amb dades fictícies** (no feu servir
   material real protegit ni dades personals de l'alumnat).
4. Reviseu `data/indicators.json` i ajusteu-lo al vostre context.
5. Llegiu l'avís legal i l'apartat de privacitat del README.

> **Regla d'or:** l'eina s'executa sempre en equips propis o amb autorització
> escrita. Mai en dispositius aliens sense permís.

## 5. Sessions

### Sessió 1 — Ètica i drets d'autor (50 min)

- Pluja d'idees: «Què és gratis a Internet?».
- Explicació del dret d'autor, les llicències i el domini públic.
- Debat: copiar un programa, una pel·lícula o un llibre no és el mateix que
  copiar una idea.
- Activitat: classificar 8 casos en «legal / dubtós / il·legal».

### Sessió 2 — Com funciona la detecció (50 min)

- Mostrar la taula de categories del README.
- Explicar nom, extensió, text i domini com a fonts d'indicis.
- Demostració en directe amb la carpeta fictícia.
- Activitat: cada grup prediu què trobarà i per què.

### Sessió 3 — Taller d'auditoria (50 min)

```bash
python3 piracy_sentinel.py scan carpeta_practica
python3 piracy_sentinel.py --format json --output informe.json scan carpeta_practica
python3 piracy_sentinel.py --format csv  --output informe.csv  scan carpeta_practica
```

- Analitzar l'informe i separar **indicis clars** de **falsos positius**.
- Debatre el concepte de severitat i el llindar `--min-severity`.
- Activitat: redactar un informe breu amb recomanacions.

### Sessió 4 — Privacitat, legalitat i tancament (50 min)

- Quines dades conté un historial de navegació? Qui el pot llegir?
- Com minimitzar dades i com eliminar un informe.
- Debat final: detectar és el mateix que castigar?
- Avaluació i autoavaluació.

## 6. Activitats

### Activitat A — Classifica els casos

| Cas | Legal / dubtós / il·legal |
|---|---|
| Instal·lar una distribució GNU/Linux | |
| Fer servir una llicència educativa caducada | |
| Descarregar una pel·lícula d'un lloc warez | |
| Copiar un fragment amb cita acadèmica | |
| Compartir un keygen amb la classe | |
| Fer servir programari lliure a l'aula | |
| Agafar un llibre d'una biblioteca digital | |
| Instal·lar una versió «portable» sense llicència | |

### Activitat B — Informe d'auditoria

En grups de 3, redacteu un informe d'una pàgina amb:

1. Objectiu i abast.
2. Metodologia i eina utilitzada.
3. Troballes (amb severitat i evidència).
4. Falsos positius i com es van descartar.
5. Recomanacions i responsables.
6. Mesures de protecció de dades.

### Activitat C — Millora la base d'indicadors

Afegiu tres indicadors propis justificant-ne la utilitat i el risc de fals
positiu. Proveu-los amb `--indicators`.

## 7. Avaluació

| Criteri | Pes | Indicador |
|---|---|---|
| Comprensió conceptual | 25 % | Distingeix llicència, pirateria i indici |
| Ús correcte de l'eina | 20 % | Executa i exporta informes |
| Anàlisi crítica | 25 % | Identifica falsos positius |
| Ètica i privacitat | 20 % | Respecta dades i persones |
| Comunicació | 10 % | Informe clar i rigorós |

## 8. Preguntes freqüents

**L'eina demostra un delicte?**
No. Detecta indicis. La qualificació jurídica requereix anàlisi professional.

**Puc fer-la servir al mòbil?**
El motor és Python i es pot executar on hi hagi Python; els binaris es
publiquen per a escriptori. L'historial mòbil no s'admet de sèrie.

**Esborra els fitxers?**
No. Només informa. L'esborrat o el bloqueig els decideix la persona
responsable.

**Envia dades a Internet?**
No. Tot l'anàlisi és local.

**Què faig si trobo una troballa real?**
Documenteu-la, informeu pels canals previstos i substituïu el programari per
alternatives legals o lliures. No exposeu ningú públicament.

## 9. Recursos

- Llicències de programari lliure: <https://opensource.org/licenses>
- Creative Commons: <https://creativecommons.org/licenses/>
- Oficina de Propietat Intel·lectual de la UE: <https://euipo.europa.eu/>
- OMPI: <https://www.wipo.int/>

## 10. Nota final

Detectar no és el mateix que jutjar. L'objectiu d'aquesta guia és formar
persones capaces d'**usar la tecnologia amb criteri, legalitat i respecte**.
