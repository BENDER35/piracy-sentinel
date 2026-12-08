# Didactic Guide · Piracy Sentinel

## 1. Introduction

This guide accompanies **Piracy Sentinel**, a **defensive** auditor that detects
signs of software piracy and of downloading copyright-protected material.

It is intended for:

- **Teachers** of computing, technology, ethics or digital citizenship.
- **Families** reviewing their home devices.
- **System administrators** in small companies, schools and libraries.
- **Compliance officers** who need a first inventory.

**Suggested length:** 4 sessions of 50 minutes (adaptable from 2 to 6).

## 2. Learning objectives

By the end, learners will be able to:

1. Distinguish **intellectual property**, **licence** and **piracy**.
2. Recognise the technical signs left by unlicensed software.
3. Run a local audit and read its reports (text, JSON, CSV).
4. Interpret false positives and justify decisions.
5. Act ethically: inform, do not shame, and respect privacy.

## 3. Key concepts

| Concept | Key idea |
|---|---|
| **Copyright** | Protects a work and regulates use, copying and distribution. |
| **Licence** | Permission with conditions: free, proprietary, educational… |
| **Piracy** | Unauthorised use or distribution of a protected work. |
| **Release / scene** | Unofficial publications with characteristic names and groups. |
| **P2P** | Peer-to-peer networks: torrent, magnet, eDonkey… |
| **Direct download** | Servers offering files without authorisation. |
| **Indicator** | A signal that guides a review; **not** proof. |
| **False positive** | A technical match that does not imply infringement. |

## 4. Teacher preparation

1. Download or clone the repository.
2. Run `python3 piracy_sentinel.py self-test` and check that everything passes.
3. Prepare a practice folder **with fictitious data** (never real protected
   material or learners' personal data).
4. Review `data/indicators.json` and adapt it to your context.
5. Read the legal notice and privacy section of the README.

> **Golden rule:** always run the tool on your own devices or with written
> authorisation. Never on someone else's device without permission.

## 5. Sessions

### Session 1 — Ethics and copyright (50 min)

- Brainstorm: “What is free on the Internet?”.
- Explain copyright, licences and the public domain.
- Debate: copying a program, a film or a book is not the same as copying an
  idea.
- Activity: classify 8 cases as “legal / doubtful / illegal”.

### Session 2 — How detection works (50 min)

- Show the category table from the README.
- Explain names, extensions, text and domains as sources of indicators.
- Live demo with the fictitious folder.
- Activity: each group predicts what will be found and why.

### Session 3 — Audit workshop (50 min)

```bash
python3 piracy_sentinel.py scan practice_folder
python3 piracy_sentinel.py --format json --output report.json scan practice_folder
python3 piracy_sentinel.py --format csv  --output report.csv  scan practice_folder
```

- Analyse the report and separate **clear indicators** from **false positives**.
- Discuss severity and the `--min-severity` threshold.
- Activity: write a short report with recommendations.

### Session 4 — Privacy, legality and wrap-up (50 min)

- What data does browsing history hold? Who may read it?
- How to minimise data and delete a report.
- Final debate: is detecting the same as punishing?
- Assessment and self-assessment.

## 6. Activities

### Activity A — Classify the cases

| Case | Legal / doubtful / illegal |
|---|---|
| Installing a GNU/Linux distribution | |
| Using an expired educational licence | |
| Downloading a film from a warez site | |
| Quoting a passage for academic purposes | |
| Sharing a keygen with the class | |
| Using free software in the classroom | |
| Borrowing a book from a digital library | |
| Installing an unlicensed “portable” build | |

### Activity B — Audit report

In groups of 3, write a one-page report with:

1. Objective and scope.
2. Method and tool used.
3. Findings (severity and evidence).
4. False positives and how they were ruled out.
5. Recommendations and owners.
6. Data protection measures.

### Activity C — Improve the indicator set

Add three indicators of your own, justifying their usefulness and their
false-positive risk. Test them with `--indicators`.

## 7. Assessment

| Criterion | Weight | Indicator |
|---|---|---|
| Conceptual understanding | 25 % | Distinguishes licence, piracy and indicator |
| Correct tool use | 20 % | Runs and exports reports |
| Critical analysis | 25 % | Identifies false positives |
| Ethics and privacy | 20 % | Respects data and people |
| Communication | 10 % | Clear, rigorous report |

## 8. FAQ

**Does the tool prove a crime?**
No. It detects signs. Legal qualification requires professional analysis.

**Can I use it on a phone?**
The engine is Python and runs wherever Python does; binaries are published for
desktop. Mobile history is not supported out of the box.

**Does it delete files?**
No. It only reports. Deletion or blocking is decided by the responsible person.

**Does it send data to the Internet?**
No. All analysis is local.

**What if I find a real issue?**
Document it, report it through the proper channels and replace the software
with legal or free alternatives. Do not publicly expose anyone.

## 9. Resources

- Open-source licences: <https://opensource.org/licenses>
- Creative Commons: <https://creativecommons.org/licenses/>
- EU Intellectual Property Office: <https://euipo.europa.eu/>
- WIPO: <https://www.wipo.int/>

## 10. Final note

Detecting is not the same as judging. The goal of this guide is to train people
able to **use technology with judgement, legality and respect**.
