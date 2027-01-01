# Network Forensics and Cybercrime

**Second expanded edition, January 2027. Olga Torstensson.**

An open textbook in network forensics at master’s level, with a lab manual, practice files and the records behind its experiments. The book teaches readers to interpret packets, reconstruct incidents and report digital evidence, and to keep apart what was observed and what was concluded.

DOI: [10.5281/zenodo.25867341](https://doi.org/10.5281/zenodo.25867341)

## Contents

| Folder | What it holds |
| --- | --- |
| `book` | The textbook as PDF, Word and Markdown. 15 chapters with quizzes and answers, five appendices, glossary and references |
| `lab-manual` | 24 labs and a capstone case, as PDF, Word and Markdown |
| `practice-files` | Synthetic packet captures, logs, tables and a harmless training program for the labs |
| `experiments` | Source code, raw records and results for the experiments in Chapters 6 and 10 |

Start with [the book](book/Network_Forensics_and_Cybercrime.pdf) or [the lab manual](lab-manual/Network_Forensics_Lab_Manual.pdf).

**Students:** the folder `experiments` contains results that Labs 6.1 to 6.3 and 10.1 ask you to find. Do the labs first.

**Teachers:** a teacher’s guide with answers exists but is not published, so that the labs can be used in teaching.

## Before you run anything

- All practice data is synthetic. The people, companies and domains do not exist.
- CourseSim, in `practice-files/06_malware` and `experiments/coursesim`, is harmless. It writes only in the folder `sim_out` and contacts only the computer it runs on. One version is packed with UPX, and antivirus programs may flag it. Use it inside a laboratory machine.
- Check the files with `sha256sum -c SHA256SUMS.txt` in `practice-files` and in `experiments`.
- The Snort rules and the parts marked *With equipment* have not been tested by running them.
- The legal sections describe the law on 1 January 2027. They are teaching material and not legal advice.

## Funding

This material was developed with support from the project AI-Driven Cybersecurity: Opportunities and Challenges, 00285/2025, funded by the Swedish Institute.

## Use of AI tools

ChatGPT, Claude and Gemini (several versions, including GPT-6.3 Astra, Claude Opus 5.6 and Gemini Helium) were used to help draft and revise text, create illustrations, find references and build the simulator used in the practical work. The author reviewed all materials and takes full responsibility for the content.

## Licence

Text, figures and data: [Creative Commons Attribution 4.0 International](LICENSE). Program code, also where it is printed in the book: [MIT](LICENSE-CODE). Quotations, standards and trademarks belong to their owners.

## How to cite

Torstensson, O. (2027). *Network forensics and cybercrime* (2nd expanded ed.). Zenodo. https://doi.org/10.5281/zenodo.25867341
