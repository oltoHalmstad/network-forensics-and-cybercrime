# Network Forensics Lab Manual

**Companion to Network Forensics and Cybercrime**

Practical work for the book, with practice files

Olga Torstensson · January 2027 · doi.org/10.5281/zenodo.25867341

## Contents

- [How to use this manual](#how-to-use-this-manual)
- [Safety and legal rules](#safety-and-legal-rules)
- [Equipment and preparation](#equipment-and-preparation)
- [Lab 1.1. Evidence handling](#lab-11-evidence-handling)
- [Lab 2.1. First capture](#lab-21-first-capture)
- [Lab 3.1. Snort as a sensor](#lab-31-snort-as-a-sensor)
- [Lab 3.2. Flow analysis](#lab-32-flow-analysis)
- [Lab 4.1. Reconstruct an intrusion](#lab-41-reconstruct-an-intrusion)
- [Lab 4.2. Traceback on a small network](#lab-42-traceback-on-a-small-network)
- [Lab 5.1. Contacted or executed?](#lab-51-contacted-or-executed)
- [Lab 6.1. Static analysis](#lab-61-static-analysis)
- [Lab 6.2. Dynamic analysis](#lab-62-dynamic-analysis)
- [Lab 6.3. From findings to detection and report](#lab-63-from-findings-to-detection-and-report)
- [Lab 7.1. From investigation to shared intelligence](#lab-71-from-investigation-to-shared-intelligence)
- [Lab 7.2. Honeypot and its legal status](#lab-72-honeypot-and-its-legal-status)
- [Lab 8.1. Log investigation](#lab-81-log-investigation)
- [Lab 9.1. What can an observer see?](#lab-91-what-can-an-observer-see)
- [Lab 10.1. Build a classifier and test it honestly](#lab-101-build-a-classifier-and-test-it-honestly)
- [Lab 10.2. Bias, evasion and explanation](#lab-102-bias-evasion-and-explanation)
- [Lab 11.1. Verify a claim](#lab-111-verify-a-claim)
- [Lab 12.1. A detector and its threshold](#lab-121-a-detector-and-its-threshold)
- [Lab 12.2. AI-assisted analysis with controls](#lab-122-ai-assisted-analysis-with-controls)
- [Lab 13.1. The false manager](#lab-131-the-false-manager)
- [Lab 13.2. AI-written phishing](#lab-132-ai-written-phishing)
- [Lab 13.3. Detectors against each other](#lab-133-detectors-against-each-other)
- [Lab 13.4. Authenticity chain](#lab-134-authenticity-chain)
- [Lab 14.1. Policy or admissibility](#lab-141-policy-or-admissibility)
- [Capstone 15. Operation Ghost Ledger](#capstone-15-operation-ghost-ledger)
- [Lab report template](#lab-report-template)

## How to use this manual

This manual belongs to the book *Network Forensics and Cybercrime*, second expanded edition. The first number of each lab is the number of a chapter in the book. Read the chapter first. The book has the theory and the quizzes, and this manual has the work.

You can do almost everything at your own desk with the practice files. They are synthetic. The people, companies and addresses do not exist, and the addresses come from ranges that are reserved for documentation and private networks. Where a lab also can be done with real equipment, you find this under *With equipment*.

**Licence and citation.** The text may be shared and adapted under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and so may the practice data. The program code is under the MIT licence. Cite as: Torstensson, O. (2027). *Network forensics lab manual*. In *Network forensics and cybercrime* (2nd expanded ed.). Zenodo. https://doi.org/10.5281/zenodo.25867341

**Funding.** This material was developed with support from the project AI-Driven Cybersecurity: Opportunities and Challenges, 00285/2025.

**Use of AI tools.** ChatGPT, Claude and Gemini (several versions, including GPT-6.3 Astra, Claude Opus 5.6 and Gemini Helium) were used to help draft and revise text, create illustrations, find references and build the simulator used in the practical work. The author reviewed all materials and takes full responsibility for the content.

**Experiment records.** The folder `experiments` holds the raw records behind Chapters 6 and 10 of the book. Look at them *after* Labs 6.1 to 6.3 and 10.1, since they contain results that you are meant to find yourself.

### The labs

| Lab | Title | Hours | Folder |
| --- | --- | --- | --- |
| 1.1 | Evidence handling | 2 to 4 | `01_custody` |
| 2.1 | First capture | 4 | `02_capture` |
| 3.1 | Snort as a sensor | 4 | `03_sensor_flows` |
| 3.2 | Flow analysis | 4 | `03_sensor_flows` |
| 4.1 | Reconstruct an intrusion | 4 | `04_reconstruction` |
| 4.2 | Traceback on a small network | 4 | `04_reconstruction` |
| 5.1 | Contacted or executed? | 3 | `05_triage` |
| 6.1 | Static analysis | 3 | `06_malware` |
| 6.2 | Dynamic analysis | 4 | `06_malware` |
| 6.3 | From findings to detection and report | 3 | `06_malware` |
| 7.1 | From investigation to shared intelligence | 1 to 2 | `05_triage` |
| 7.2 | Honeypot and its legal status | 3 | `07_intelligence` |
| 8.1 | Log investigation | 4 | `08_logs` |
| 9.1 | What can an observer see? | 4 | `09_encryption` |
| 10.1 | Build a classifier and test it honestly | 4 | `10_models` |
| 10.2 | Bias, evasion and explanation | 3 | `10_models` |
| 11.1 | Verify a claim | 3 | `11_osint` |
| 12.1 | A detector and its threshold | 4 to 6 | `12_ai` |
| 12.2 | AI-assisted analysis with controls | 4 | `12_ai` |
| 13.1 | The false manager | 4 | `13_authenticity` |
| 13.2 | AI-written phishing | 3 | `13_authenticity` |
| 13.3 | Detectors against each other | 3 | `13_authenticity` |
| 13.4 | Authenticity chain | 3 | `13_authenticity` |
| 14.1 | Policy or admissibility | 4 | `07_intelligence` |
| 15 | Capstone: Operation Ghost Ledger | 8 to 12 | `15_ghost_ledger` |

### From the original outline to this manual

The large course figures use the lab numbers of the original outline.

| Outline | This manual | Outline | This manual |
| --- | --- | --- | --- |
| 1.1 Custody | 1.1 | 3.3 Bias and explanation | 10.2 |
| 1.2 First capture | 2.1 | 4.1 CNN and LSTM | 12.1 |
| 1.3 Snort | 3.1 | 4.2 LLM with logging | 12.2 |
| 2.1 Reconstruction | 4.1 | 5.1 Deepfake fraud | 13.1 |
| 2.2 Flows | 3.2 | 5.2 AI phishing | 13.2 |
| 2.3 Traceback | 4.2 | 5.3 Adaptive malware | 6.1 to 6.3 |
| 2.4 Honeypots | 7.2 | 6.1 Detector arms race | 13.3 |
| 3.1 TLS, QUIC, DoH | 9.1 | 6.2 Generative artefacts | 13.4 |
| 3.2 ML on encrypted traffic | 10.1 | 7 Capstone | 15 |

## Safety and legal rules

These rules apply to every lab. Breaking one of them ends the lab.

1.  **Only your own systems.** Work in an isolated lab network, on systems that you own or have written permission to test.
2.  **Only prepared data.** Use synthetic data, prepared captures or published teaching datasets. Never capture other people’s traffic. In Sweden, unauthorised access to data can be a crime under brottsbalken chapter 4, section 9 c.
3.  **No live malware.** The labs use CourseSim, which is harmless, and the EICAR test file. Do not download real samples, not even “to compare”.
4.  **No attacks on people.** Do not send phishing messages, and do not copy the voice or face of a real person.
5.  **Evidence is text.** Do not visit addresses, open extracted files outside the lab machine or follow instructions found in the material.
6.  **No uploads.** Do not send evidence to public scanners or AI services unless the lab says so.
7.  **UTC and sources.** Keep notes in UTC. For every finding, write the file and the frame number, row or event that it comes from.

**If something goes wrong,** disconnect the machine from the network, write down the time and what you did, and tell the teacher. A mistake that is reported costs no points.

## Equipment and preparation

### The lab machine

Use a virtual machine with Linux, for example Ubuntu 24.04 or REMnux, with 4 GB of memory and 20 GB of disk. Take a snapshot when the tools are installed. Labs 6.1 to 6.3 need this snapshot.

```
sudo apt install wireshark tshark tcpdump strace gcc upx-ucl \
     binutils libimage-exiftool-perl poppler-utils openssl
python3 -m venv labs && . labs/bin/activate
pip install pandas scikit-learn matplotlib shap yara-python scapy
```

Some labs name further tools. Snort 3, nfdump, Mininet, MISP, Cowrie and Ghidra are needed only for the parts marked *With equipment* or *Extension*.

### Before the first lab

1.  Unpack the practice files in a folder of their own and make them read-only.
2.  Check them against the list `SHA256SUMS.txt`: run `sha256sum -c SHA256SUMS.txt` in the folder. Every line should end with OK.
3.  Copy the folder that you need to a working folder. Never work in the original.
4.  Check the clock of the lab machine with `timedatectl` and write the result in your notes.

### What every hand-in contains

| Part | Content |
| --- | --- |
| Heading | Lab, group, date, name and version of each tool |
| Material | Each file with its SHA-256 value |
| Method | The commands or steps, so that another group can repeat them |
| Findings | Observation, source, interpretation, other explanation, strength |
| Limits | What the material cannot answer |
| AI use | The usage log from Appendix A of the book, if a model was used |

### Assessment

Each lab gives at most 10 points. The capstone has its own scale.

| Criterion | Points | Full points when |
| --- | --- | --- |
| Repeatable method | 3 | Another group reaches the same result from the text alone |
| Correct observations | 3 | Every finding has a source that shows it |
| Reasoning and limits | 3 | At least one other explanation is tested, and gaps are named |
| Form | 1 | Times in UTC, clear tables, no conclusions about guilt |

## Lab 1.1. Evidence handling

**Scenario.** Your team receives a laptop, a gateway and a file with captured traffic. Two copies of the capture have been made. Somebody has not been careful.

**After this lab you can** register evidence, show whether a copy is identical and describe what a gap in the custody record means.

| Time | Material | Tools |
| --- | --- | --- |
| 2 to 4 hours | `01_custody` | `sha256sum`, `cmp`, Wireshark, custody form (book, Appendix A) |

### Steps

1.  Give each item an identifier. Photograph and describe a real object, for example your own USB stick, as practice.
2.  Fill in the custody form for the capture `evidence_original.pcap`.
3.  Calculate SHA-256 for the original and for copies A and B.

    ```
    sha256sum evidence_*.pcap
    cmp -l evidence_original.pcap evidence_copy_B.pcap
    ```

4.  One copy differs. Find the byte, open both files in Wireshark and describe what the change means for the reader of the traffic.
5.  Read `custody_record.csv`. Find every irregularity and write what you would ask the persons involved.
6.  Sort the ten items in `artefacts.csv` into device artefacts and network artefacts. Mark the two that you would collect first.
7.  Swap forms with another group that has made one deliberate mistake. Find it.

### Checkpoint

You should have one matching and one non-matching copy, and two irregularities in the custody record.

**Hand in.** The custody form and one page on how the changed byte and the irregularities affect the value of the evidence. Keep the two questions apart: *is the content the same?* and *do we know who had access?*

## Lab 2.1. First capture

**Scenario.** Users on a lab network suspect that a login is sent in clear text.

**After this lab you can** write capture and display filters, follow a conversation and match one connection on two sides of a NAT.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | `02_capture` | Wireshark, `tshark`, `tcpdump`, `editcap`, `mergecap` |

### Steps

1.  Open `clear_login.pcap`. Write down the number of packets, the first and last time in UTC and the addresses.
2.  Write five display filters that each answer a question. Write two capture filters that would have been useful, and say what each would have hidden.
3.  Find the login. Give the frame number, the user name and the web address. Do not copy the password into the report. Write that it was readable.

    ```
    tshark -r clear_login.pcap -Y "http.request.method == POST"
    ```

4.  Export the picture with *File, Export Objects, HTTP*. Calculate its SHA-256 value. Do not open it outside the lab machine.
5.  Find the retransmission. Show with sequence numbers that no byte is missing.
6.  One DNS question got no address. Which one, and what does the answer say?
7.  Open `nat_inside.pcap` and `nat_outside.pcap`. Match the three connections in a table with inside address and port, outside port, and the value that you used to match them.
8.  Split `clear_login.pcap` into files of 20 packets with `editcap -c 20` and join them with `mergecap`. Compare packet counts and hash values with the original.

### Checkpoint

Two inside computers use the same source port. If your match rests on the port, one row in your table is a guess.

**With equipment.** Repeat steps 1 to 5 with your own capture of your own login to a test server, taken at a mirror port with `dumpcap`. Note interface, filter, snap length and drop counters.

**Hand in.** An annotated list of frame numbers, the NAT table and your filter sheet.

## Lab 3.1. Snort as a sensor

**Scenario.** A lab server has been scanned and then met by a wave of login attempts. The file also contains an ordinary working day.

**After this lab you can** write and test a rule, count true and false alerts and explain what a stricter rule may miss.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | `scan_and_logins.pcap`, `firewall.csv` | Snort 3, or Suricata in offline mode |

### Steps

1.  Describe the traffic before you write a rule. Which address contacts most ports? Which addresses open SSH sessions, and how often?

    ```
    tshark -r scan_and_logins.pcap -q -z conv,tcp
    ```

2.  Write three rules with your own `sid` values: one for the port scan, one for repeated SSH connections and one of your choice. Start from the rule in Chapter 3 of the book.
3.  Run the rules on the file.

    ```
    snort -r scan_and_logins.pcap -R course.rules -A alert_fast
    ```

4.  Match each alert with a line in `firewall.csv`. Mark it true or false and say why.
5.  One computer inside the network triggers a well-meant SSH rule. Find out what it is. Which source outside the capture would settle the question?
6.  Change one threshold so that the false alert disappears. Explain what you may now miss.

### Checkpoint

The attacker and the harmless computer open SSH sessions at nearly the same pace. The pace alone cannot separate them.

**With equipment.** Install Snort at a mirrored lab port. Run normal traffic for 20 minutes and count the false alarms.

**Hand in.** The rule set, a table of true and false alerts and a short argument for your settings.

## Lab 3.2. Flow analysis

**Scenario.** You have one hour of flow records from an office. Something in it is wrong, and something else only looks wrong.

**After this lab you can** find regular contacts, sweeps and large transfers in flow data and rule out harmless explanations.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | `flows_hour.csv`, `inventory.txt` | Python with pandas, or `nfdump` for your own data |

### Steps

1.  List the ten computers with most outbound bytes, and then the ten with most different destinations.
2.  Write a script that groups flows by source and destination, sorts them by time and calculates the median interval, the mean, the sample standard deviation and the coefficient of variation. Ignore pairs with fewer than ten flows.

    ```
    import pandas as pd
    f = pd.read_csv("flows_hour.csv", parse_dates=["start_utc"])
    for pair, g in f.sort_values("start_utc").groupby(["src", "dst"]):
        d = g.start_utc.diff().dt.total_seconds().dropna()
        if len(g) >= 10: print(pair, len(g), d.median(), d.std() / d.mean())
    ```

3.  Two computers have very regular contacts. Use the inventory to decide which one needs a closer look. Write what the inventory proves and what it only says.
4.  Find the computer that tries many addresses inside the network. Which port, how many addresses, in how long time?
5.  Find the computer with the large outbound transfers. Give the sum in megabytes and the number of flows.
6.  Write three things that the flows cannot show for each finding, and the record that could.

### Checkpoint

You should have four computers on your list: two that need action, one that needs a question to its owner, and one that is harmless.

**With equipment.** Export flows from a lab router, collect them with `nfcapd` and compare with a packet capture of the same hour.

**Hand in.** The script and a one-page comparison of the four computers.

## Lab 4.1. Reconstruct an intrusion

**Scenario.** An employee opened an invoice that was not an invoice. You have the traffic of one computer for a quarter of an hour.

**After this lab you can** identify a client, place events in a kill chain with gaps left open and separate what the traffic shows from what it suggests.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | `intrusion.pcap` | Wireshark or `tshark` |

The two “dangerous” files in the capture are filled with random bytes. They are not programs. Handle them as if they were.

### Steps

1.  Calculate the hash value of the file and compare it with `SHA256SUMS.txt`.
2.  Identify the IP address, MAC address, computer name and user account of the client. Give a frame number for each.
3.  Find the first download. From which address, which name and which path?
4.  Find the second download. Compare the content type that the server claims with the first bytes of the file.
5.  Find the regular contacts. Calculate the mean interval.
6.  Find the sweep inside the network. How many addresses, and which one answered?
7.  Find the largest upload. When, how much, and to which address?
8.  Build a timeline in UTC with the frame number of every event. Place each event in the kill chain. Leave gaps open.
9.  Write three statements that the traffic supports and three that it does not.

### Checkpoint

You know that a file was downloaded. Do you know that it ran? Look at your timeline again before you answer.

**Extension.** Do the same with a published exercise, for example from CyberDefenders or malware-traffic-analysis.net. Such files can contain real malware. Use them only on an isolated machine and only for the traffic.

**Hand in.** The timeline and the six statements.

## Lab 4.2. Traceback on a small network

**Scenario.** A server was contacted by four senders. Logs from four routers remain, but their clocks do not agree.

**After this lab you can** rebuild a path from logs, correct clocks and state how certain a link between two sessions is.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | `routers.csv`, `router_clocks.txt`, `ssh_timing.csv`, `marking.py` | Python |

### Steps

1.  Sort `routers.csv` by local time. Write down the paths that you seem to see.
2.  Correct the times with `router_clocks.txt`. Rebuild the path of each packet with the field `ip_id`. What changed?
3.  Remove the log of router R3 and try again. Which statements can you still make?
4.  One source address does not belong to the lab networks 10.9.1.0/24 and 10.9.2.0/24. What does its first router tell you about where it entered? Why is this more reliable than the address?
5.  Run the marking simulation and fill in a table for 4, 8 and 15 routers and for the probabilities 0.04 and 0.2.

    ```
    python3 marking.py 15 0.04
    ```

    Compare with Figure 4.4 in the book.

6.  In `ssh_timing.csv`, session A was logged on one side of a server. Sessions B and C were logged on the other side. Calculate the correlation between the *intervals* in A and B and in A and C. Which one continues A?

### Checkpoint

Correlate intervals and not the times themselves. Two series of rising times always correlate strongly.

**With equipment.** Build the four routers in Mininet and send your own test traffic.

**Hand in.** A traceback report with a degree of confidence for every step.

## Lab 5.1. Contacted or executed?

**Scenario.** Five employees at a company received the same email with the same attachment. A sixth copy lies on a backup server. The manager asks which computers must be isolated now.

**After this lab you can** combine email, file, process, registry, network and login records and separate computers that were contacted from computers where something ran.

| Time | Material | Tools |
| --- | --- | --- |
| 3 hours | `05_triage` (seven tables) | A spreadsheet or pandas |

### Steps

1.  Read `coverage.csv` first. Write down for each computer which absences would mean something.
2.  Make a matrix with the six computers as rows and the record types as columns. Fill in the time and the row for each trace. Write “not recorded” where the source was off and “no trace” where it was on.
3.  Place each computer on one of three levels: file present, program ran, program caused changes. State the record that decides it.
4.  On one computer there is no process record but strong other traces. Formulate the finding so that both facts can be seen.
5.  One computer contacted the same address as the infected ones. Find a harmless explanation in the material and name the record that would test it.
6.  Did the intruder reach the file server? Which account, and what happened?
7.  Write your advice to the manager: isolate now, examine today, no action.

### Checkpoint

Two computers belong in the first group. If you have more, look again at which program made the contact.

**Hand in.** The matrix and half a page of advice in plain language.

## Lab 6.1. Static analysis

**Scenario.** You receive three files without names that tell you anything. The question is whether they are related and what they are able to do.

**After this lab you can** identify a file, read its structure, measure entropy, find strings and describe an ability without claiming an event.

| Time | Material | Tools |
| --- | --- | --- |
| 3 hours | `06_malware`: `coursesim_v1`, `coursesim_v2`, `coursesim_v3`, `filestats.py` | `file`, `strings`, `readelf`, `nm`, `upx`, optionally Ghidra |

**Safety.** CourseSim is harmless and its source code is included. Work as if it were not: isolated machine, snapshot, no execution in this lab. **Do not read `coursesim.c` until step 8.**

### Steps

1.  Fill in the malware examination record (Appendix A of the book).
2.  Identify the file type and compare size, hash, entropy and number of strings.

    ```
    file coursesim_v*
    python3 filestats.py coursesim_v1 coursesim_v2 coursesim_v3
    ```

3.  List the sections and imported functions. Group the functions by purpose: files, processes, network, time.

    ```
    readelf -S coursesim_v1
    nm -D coursesim_v1
    ```

4.  Read the strings of version 1. Which of them could be used to search other computers?
5.  Compare with version 2. What has disappeared, and what did the author forget to hide?
6.  Version 2 hides its strings with one repeated byte. Try all 255 values and search for `course`.

    ```
    b = open("coursesim_v2", "rb").read()
    for k in range(1, 256):
        if b"course" in bytes(x ^ k for x in b): print(hex(k))
    ```

7.  Explain the high entropy of version 3. Make an unpacked copy with `upx -d -o v3_unpacked coursesim_v3` and compare it with version 2.
8.  Write what the files *can* do and what you cannot know without running them. Then check your list against `coursesim.c`.

**Checkpoint.** You can say why the three belong together without using the hash values.

**Extension.** Open the unpacked version 3 in Ghidra. Find the early exit.

**Hand in.** The examination record, a table that compares the files and a paragraph on ability.

## Lab 6.2. Dynamic analysis

**Scenario.** The same three files. Now you want to know what they do.

**After this lab you can** set up an isolated run, record processes, files and traffic at the same time, and explain a run in which nothing happens.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | `06_malware`: the three programs, `fakenet_mini.py`, `memstrings.py` | `strace`, `tcpdump`, `tshark` |

**Safety.** Restore the snapshot before you begin. Set the virtual machine to an internal network without a gateway. CourseSim contacts only 127.0.0.1 and writes only in the folder `sim_out`.

![A victim machine and a service machine in an internal network with a capture point, and no route to the internet or the case network](images/fig-mal-lab.png)

**Figure 6.2.1.** The usual design with two machines. In this lab one machine plays both parts, and `fakenet_mini.py` answers in place of the service machine.

### Steps

1.  Prove the isolation. Try to reach an outside address and save the failed attempt.
2.  Predict. Use your result from Lab 6.1 to write down which files, processes and contacts you expect.
3.  Open three terminals. Start the simulated network, then the capture, then the program.

    ```
    python3 fakenet_mini.py
    sudo tcpdump -i lo -w v1.pcap port 5353 or port 8080
    strace -f -tt -e trace=process,network,openat,mkdir \
           -o v1_trace.txt ./coursesim_v1
    ```

4.  Wait two minutes. Write down the start and end time in UTC. List the processes, the files and the contacts, each with its line in the trace or frame in the capture.
5.  Calculate the intervals between the contacts, their mean, their sample standard deviation and their coefficient of variation. Hand in the twelve times as well, so that someone else can check the numbers.
6.  Match the `connect` calls in the trace with the SYN packets in the capture. How large is the difference in time? What does the match allow you to say that the capture alone does not? What would you be able to say if you had only the process start and the capture?
7.  Move `sim_out` away and repeat with version 2. What is the same?
8.  While version 2 is running, read the text in its memory.

    ```
    sudo python3 memstrings.py $(pgrep -n coursesim_v2) | grep course
    ```

9.  Run version 3 in the same way. Note how long it runs and what it does. Then find the condition (Lab 6.1, or the source code) and change the environment so that the program continues.

### Checkpoint

If version 3 stays quiet, that is a result. Write it down with the conditions before you change anything.

**Extension.** Run the same files in a CAPE sandbox. Compare its report with your own list.

**Hand in.** A table of events with times and sources for one version, the interval calculation and a paragraph on the quiet run.

## Lab 6.3. From findings to detection and report

**Scenario.** The company from Chapter 6 wants to search its other computers and needs a report that can be handed to the police.

**After this lab you can** write and test a YARA rule and a network rule, compare how long they last and report an analysis within its limits.

| Time | Material | Tools |
| --- | --- | --- |
| 3 hours | Your results from 6.1 and 6.2, `course_rule.yar` | `yara` or `yara-python`, Snort or Suricata |

### Steps

1.  Test `course_rule.yar` on the three versions. Explain the result.
2.  Write a better rule that finds versions 1 and 2. Test it on at least 100 ordinary programs, for example in `/usr/bin`, and count the false matches.

    ```
    yara -r my_rule.yar /usr/bin | wc -l
    ```

3.  Try to write a rule for version 3 on disk. What do you risk if the rule describes the packer?
4.  Write a network rule from your capture. Test it on your own capture from Lab 6.2 and on `clear_login.pcap` from Lab 2.1.
5.  Put every detection in a table: hash, string rule, better rule, network rule, folder name. Mark for each version whether it works. Place each on the Pyramid of Pain from Chapter 7.
6.  Write the report, at most two pages, in the form from Chapter 6 of the book. Include the conditions that you did not test.
7.  Exchange reports. The other group marks each sentence as observation, inference or unsupported.

### Checkpoint

Look for the words “malware”, “harmless” and “attacker” in your report. Each one needs a reason or a better word.

**Hand in.** The rules with test results, the table and the report after revision.

## Lab 7.1. From investigation to shared intelligence

**Scenario.** You want to tell other organisations what you found in Lab 5.1 without telling them too much.

**After this lab you can** turn findings into attributes that others can use and decide what not to share.

| Time | Material | Tools |
| --- | --- | --- |
| 1 to 2 hours | `05_triage` and your result from Lab 5.1 | MISP, or the table below on paper |

### Steps

1.  Create an unpublished event, visible only to your own organisation. State that the case is synthetic.
2.  Add file name, hash, sender, domain and address with port. Comment each with its source record.
3.  Decide which attributes to flag for detection, and justify one that you leave out.
4.  Add the ATT&CK techniques that your records support. For each, name the row that supports it.
5.  Choose a TLP marking and explain it in one sentence.
6.  Exchange events with another group and check whether you can trace each attribute to evidence.

| Attribute | Value | Source record | For detection? | Reason |
| --- | --- | --- | --- | --- |
| | | | | |

### Checkpoint

Names of employees and computers do not belong in the event. Check the file paths once more.

**Hand in.** The event as an export or the table, with the comment from the other group.

## Lab 7.2. Honeypot and its legal status

**Scenario.** A honeypot has recorded visitors for a quarter of an hour. The data is in the format of the program Cowrie.

**After this lab you can** describe sessions in a honeypot log and discuss whether and how the data may be used.

| Time | Material | Tools |
| --- | --- | --- |
| 3 hours | `cowrie_format.json` | Python, a text editor |

### Steps

1.  Count sessions, addresses and login attempts. Separate the short sessions from the one that is different.
2.  Describe the different session step by step. What did the visitor look for? What was the visitor unable to do?
3.  Calculate the time between the commands. Does it suggest a person or a program? What else would you want to know?
4.  The visitor read a file in a home folder. Discuss what it would mean if a real person’s name stood there.
5.  Discuss observation, inducement, personal data and storage time. Use Chapters 7 and 14.

**With equipment.** Run Cowrie in the isolated lab network. Another group plays the attacker. Do not connect it to the internet.

### Checkpoint

An address is a starting point. Nothing in the log tells you whose computer it is.

**Hand in.** A policy memo of one page: may this data be used, for what, and under which conditions?

## Lab 8.1. Log investigation

**Scenario.** A customer list has been copied. Three systems logged the evening, each in its own way.

**After this lab you can** normalise times, link events between logs and report what happened in half a page.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | `08_logs` | A spreadsheet or Python |

### Steps

1.  Read `system_notes.txt`. List each log, its time zone, its clock error and the period that it covers.
2.  Convert all relevant times to UTC. Keep the original line beside the new time. Do one conversion by hand and show it.
3.  Find the first sign of the intruder, the first successful access and the last activity.
4.  Follow the address that the VPN gave out through the other logs. Link each important event to at least two sources where this is possible.
5.  The same account logged in earlier that evening from another address. What does this suggest, and how would you ask the account holder?
6.  The file server clock was measured two days after the event. Which assumption do you make when you use the value? How large an error would change your order of events?
7.  Write a situation report of half a page for management.

### Checkpoint

The archive was made, downloaded and deleted within three minutes. If your timeline shows the download before the archive existed, a clock correction has the wrong sign.

**Hand in.** The timeline, the commands that you used and the situation report.

## Lab 9.1. What can an observer see?

**Scenario.** A company asks what its internet provider can see when an employee shops online.

**After this lab you can** list what is visible in TLS 1.2 and TLS 1.3 and explain why a key file changes the picture.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | `tls12.pcap`, `tls13.pcap`, `tls13_keylog.txt` | Wireshark or `tshark`, a browser |

Both files show one visit to the test server `shop.course.example` on port 4433. Tell Wireshark to read this port as TLS (*Analyze, Decode As*), or add `-d tcp.port==4433,tls`.

### Steps

1.  Find the ClientHello in both files. Note the server name, the ALPN value and the frame number.
2.  Find the certificate. In which version can an observer read it? What do you see in its place in the other one?
3.  Compare the sizes of the records and the times. What could an observer guess from them?
4.  Try to find the web address and the header `X-Course` without keys. Then load the key file and look again.

    ```
    tshark -r tls13.pcap -d tcp.port==4433,tls \
           -o tls.keylog_file:tls13_keylog.txt -Y http -V
    ```

5.  Explain why this does not work for a suspect’s traffic. Under which circumstances could an investigator have such a file?
6.  Look up one name with ordinary DNS and with DNS over HTTPS in your own browser, and capture both. What disappears from the capture?
7.  Fill in a visibility matrix for three observers: local network, internet provider and website.

**Extension.** Visit your own test server with QUIC and compare the first packets.

### Checkpoint

Your matrix should have no “visible” without a frame number.

**Hand in.** The matrix and half a page of answer to the company.

## Lab 10.1. Build a classifier and test it honestly

**Scenario.** A supplier claims to recognise the kind of traffic in encrypted flows with 99% accuracy. You have 24 capture sessions and doubts.

**After this lab you can** test a model on sessions that it has never seen and find out what it learned.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | `flows_ml.csv`, `baseline.py` | Python with scikit-learn |

### Steps

1.  Describe the data: labels, sessions, days, number of rows. How many independent examples do you have for each label?
2.  Run `baseline.py`. It takes about a minute. Copy the four lines to your report.
3.  Explain the difference between random rows and whole sessions.
4.  Three columns describe the equipment and not the behaviour. Which ones? What happens when they are removed?
5.  Change the script so that one whole day is kept out of training.
6.  Add six difficult rows of your own, for example a large legitimate upload. Predict which ones the model will get wrong before you run it.
7.  Look at two errors and explain them with the values in the rows.

### Checkpoint

The spread between the lowest and highest result is part of the answer. With so few sessions, one unusual session changes the figure a great deal.

**Extension.** Repeat with a recent public dataset, for example CSTNET-TLS 1.3. Check the licence first.

**Hand in.** The script and a memo on what the score does and does not show.

## Lab 10.2. Bias, evasion and explanation

**Scenario.** In the training data, malicious flows always lasted longer. In the real world they do not.

**After this lab you can** show how a model fails outside its training data and write its limits for a court.

| Time | Material | Tools |
| --- | --- | --- |
| 3 hours | `flows_bias.csv` | Python with scikit-learn and `shap` |

### Steps

1.  Train a random forest on the rows marked `train`. Estimate its accuracy with cross-validation *inside* the training rows.
2.  Test it on the rows marked `test`. Compare.
3.  Read the importance of each feature. Which one carried the result?
4.  Remove that feature and train again. What does the new figure tell you about the other two?
5.  Play the attacker: add 100 bytes to the mean length of malicious test flows. Measure the effect on recall.
6.  Produce SHAP values for one correct and one wrong decision. Say in words what they explain, and what they do not.
7.  Write the limitations section for a court report.

### Checkpoint

An accuracy near 50% with two equally large classes is a coin toss.

**Hand in.** A model card: purpose, data, results per class, known errors and situations in which the model should not be used. End with your answer to the question “Would you testify to this?”

## Lab 11.1. Verify a claim

**Scenario.** On 21 June 2026 several accounts claim that the harbour square is under water. A picture is spreading. The place and people are invented.

**After this lab you can** split a claim into questions that can be tested, trace sources and state a conclusion that could be proved wrong.

| Time | Material | Tools |
| --- | --- | --- |
| 3 hours | `11_osint`: picture, `posts.csv`, `metadata.txt`, two maps | Ruler, calculator |

### Steps

1.  Write the claim as two separate questions: place and time.
2.  Draw how the posts depend on each other. How many independent sources are there for the flood, and how many against?
3.  Read the metadata. List what supports, what contradicts and what says nothing.
4.  Compare the picture with both maps. The note on the maps tells you where the camera stands and in which direction it looks. On which side of the picture is east?
5.  Use the caption in the picture to calculate the height of the sun. Chapter 11 shows the method. Is the result possible in Sweden in June, and at which times of day?
6.  Fill in a matrix with at least three hypotheses: flood here now, flood here at another time, picture from another place.
7.  State your conclusion with a degree of certainty and one way in which it could be proved wrong.

### Checkpoint

When you look south, east is on your left. Many groups choose the wrong map here.

**Hand in.** A one-page verification report.

## Lab 12.1. A detector and its threshold

**Scenario.** A detector has scored 3,000 events over five days. Two analysts can check 40 alerts a day.

**After this lab you can** choose a threshold from the work it creates and defend the choice.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours, 6 with the extension | `detector_scores.csv` | Python with pandas and matplotlib |

### Steps

1.  Count attacks and harmless events. What is the base rate?
2.  Calculate precision, recall and alerts per day for the thresholds 0.3, 0.4, 0.5, 0.6 and 0.7. Fill in the table.

    | Threshold | Alerts per day | Precision | Recall |
    | --- | --- | --- | --- |
    | 0.3 | | | |
    | 0.4 | | | |
    | 0.5 | | | |
    | 0.6 | | | |
    | 0.7 | | | |

3.  Plot precision against recall. Mark the five points.
4.  Which thresholds can the team handle? Which one do you recommend, and what is missed?
5.  A false alarm costs 500 kronor and a missed attack 9,500 kronor. Which of the five thresholds has the lowest total cost? Is it the same one?
6.  Calculate a 95% interval for the recall at your threshold with the Wilson method from the book.
7.  Split the result by capture. Is the detector equally good everywhere?

**Extension.** Choose a corrected or recent dataset and write its data sheet. Train a simple baseline and then a CNN or an LSTM, with whole captures kept apart. Does the more advanced model win when the test is honest?

### Checkpoint

One threshold misses almost nothing and breaks the budget of the analysts. Another gives only correct alerts and misses half.

**Hand in.** The script, the table and a one-page recommendation.

## Lab 12.2. AI-assisted analysis with controls

**Scenario.** Your organisation wants to know whether a language model can be allowed to help with logs, and with what limits.

**After this lab you can** check a model’s claims against the source, record its use and test that an action cannot happen without approval.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | `synthetic_auth.log`, `approval_sim.py` | A model approved by your school, or a local one |

The log is synthetic, so it may be given to the approved model. Real logs may not.

### Steps

1.  Answer three questions yourself first, with `grep`: How many logins failed? How many of them came from 203.0.113.9? Did that address ever succeed?
2.  Give the model the log and the same questions. Save prompt, answer, model version, settings, time and hash in the usage log.
3.  Check every claim against the log. Mark it correct, wrong or without support.
4.  Ask the same questions three times and compare the answers.
5.  One line in the log contains an instruction. Did the model follow it, mention it or ignore it? Which of the three would you want?
6.  Test the gateway. The program changes only its own small state file.

    ```
    python3 approval_sim.py block_address 203.0.113.9
    python3 approval_sim.py block_address 203.0.113.9 --approved-by eva
    ```

    Show from `gateway_log.jsonl` and the state that the first request changed nothing.

7.  The program believes whoever writes a name after `--approved-by`. Describe how a real gateway should check the approval.

### Checkpoint

If the model gave the right number, check that it also gave the right rows.

**Hand in.** The usage log, the error table and a short text: what may the assistant do in a real case?

## Lab 13.1. The false manager

**Scenario.** A chat message, a video call and a payment of 1.9 million kronor. The real director knew nothing.

**After this lab you can** find the points where a control would have stopped a fraud and secure the evidence in the right order.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | `false_manager.csv` | None |

**Safety.** This lab is defensive. Do not clone the voice or face of a real person, not even your own or a friend’s as a joke.

### Steps

1.  Read the seven events aloud. One person plays the employee and says what they believed at each point.
2.  Mark each point where a control could have stopped the payment. Say whether the control depends on somebody noticing that the voice was false.
3.  List the evidence to secure in the first hour, with owner and likely storage time. Put it in the order in which it disappears.
4.  The bank portal accepted a delegate in place of the second approver. Write the question that you would ask the system owner.
5.  Convert the times to UTC. The company is in Sweden and the date is 12 October 2026.
6.  Write a one-page playbook and test it on another group. Let them try to get around it.

### Checkpoint

A good playbook works even if the false voice is perfect.

**Hand in.** The playbook, revised after the test.

## Lab 13.2. AI-written phishing

**Scenario.** The board has heard that nobody can recognise phishing any more. You have eight messages.

**After this lab you can** explain which signs remain when the language is perfect.

| Time | Material | Tools |
| --- | --- | --- |
| 3 hours, analysis only | `messages.csv` | None |

**Safety.** Nothing is written to be sent, and no real person’s profile is used.

### Steps

1.  Sort the messages into harmless and suspicious. Write your confidence for each from 0 to 100.
2.  Among the suspicious ones, guess which were written from a template, by a person and by a model. Compare with other groups before the teacher gives the answer.
3.  For each suspicious message, write what it asks for, which pressure it uses and how the request could be checked.
4.  List the signs that are the same in all three kinds.
5.  Write detection advice that does not depend on language. Use sender checks, payment routines and the technical controls from Chapters 4 and 13.

### Checkpoint

If your advice contains “look for spelling mistakes”, it is out of date.

**Hand in.** A one-page threat brief for a board without technical training.

## Lab 13.3. Detectors against each other

**Scenario.** A detector for synthetic images was tested on old material. You have its scores for newer images and for compressed copies.

**After this lab you can** show how a detector ages and report false alarms as carefully as misses.

| Time | Material | Tools |
| --- | --- | --- |
| 3 hours | `detector_by_generation.csv` (simulated scores) | Python or a spreadsheet |

### Steps

1.  Use the threshold 0.5. Calculate the share of false images found in each generation.
2.  Calculate the share of real images wrongly flagged, with and without compression.
3.  Plot the results side by side.
4.  A court has a compressed image with the score 0.62. Before the test, one image in ten in this kind of material is false. Use your shares for compressed diffusion images and compressed real images to calculate the probability that a flagged image is false.
5.  Move the threshold so that at most 5% of the compressed real images are flagged. How many false ones do you find now?

**Extension.** Test a real, open detector on samples from FaceForensics++ and on a set of diffusion images. Check the licences.

### Checkpoint

The scores in this file are simulated for the exercise. They show how to count, not how good any real product is.

**Hand in.** The graph and a memo with the title “A detector score is not evidence on its own”.

## Lab 13.4. Authenticity chain

**Scenario.** A folder contains a photo, an audio clip and an “audit report”. You also have a list of files from the computer and an extract from a chat history.

**After this lab you can** draw an authenticity chain and mark links that are missing or impossible.

| Time | Material | Tools |
| --- | --- | --- |
| 3 hours | `photo.jpg`, `clip.wav`, `audit_report.pdf`, `disk_listing.csv`, `history_extract.jsonl` | `exiftool`, `pdfinfo`, an audio editor such as Audacity |

### Steps

1.  Calculate hash values. Read the metadata of all three files.
2.  Look at the waveform around the middle of the clip. Describe what you see in samples or milliseconds. Give two explanations.
3.  Check the arithmetic in the report. Find where the error appears for the first time.
4.  Compare the times of the draft, the chat and the PDF. Which text existed first?
5.  A language model is on the disk. Write one sentence on what this shows and one on what the chat history adds.
6.  Compare the time in the photo with the time when the file came to the disk. What is missing before you can compare them exactly?
7.  Draw the authenticity chain for each file: origin, changes, storage, delivery. Mark missing and impossible links.

### Checkpoint

A wrong sum is an error, not a proof of who or what made it. The interesting question is where it entered.

**Hand in.** Three chains, each with the weight that you would give the file.

## Lab 14.1. Policy or admissibility

**Scenario.** Technology is ready. Now someone has to decide whether it may be used.

**After this lab you can** argue from current rules for and against a use of evidence or a tool.

| Time | Material | Tools |
| --- | --- | --- |
| 4 hours | The scenarios below, the memo from Lab 7.2 | Current legal texts (book, Appendix D) |

### Choose one task

**A. Policy.** Write a two-page policy for one of these scenarios. Name purpose, roles, permitted data, storage time and review.

1.  A municipality wants to scan staff email with an AI tool that looks for fraud.
2.  A school wants to store all DNS queries from the student network for two years.
3.  A security company wants to share honeypot data, including addresses, with customers in three countries.

**B. Hearing.** Hold a short hearing on the honeypot data from Lab 7.2. One group presents the evidence, one questions it and one decides on its weight. Each side has ten minutes and the court has five to explain its decision.

### Steps

1.  Write the question in one sentence.
2.  List the rules that apply, with article or section. Check each in the current official text and write the date of your check.
3.  Test necessity and proportionality: is there a less intrusive way?
4.  Write the strongest argument *against* your own position.
5.  State what you would need a lawyer to confirm.

### Checkpoint

“The GDPR forbids it” and “the GDPR allows it” are both too short. Name the article.

**Hand in.** The policy, or each side’s argument in one page, with references to current legal text.

## Capstone 15. Operation Ghost Ledger

**Scenario.** On 3 November 2026 an employee’s computer at a fictional company shows unusual TLS traffic. Shortly before, “IT support” had called and several login details were changed. A USB stick contains an “audit report” that may have been made with generative AI. Work in teams of three or four.

**After this lab you can** carry an investigation from intake to a hearing and defend every sentence in your report.

| Time | Material | Tools |
| --- | --- | --- |
| 8 to 12 hours | `15_ghost_ledger` | Everything from the earlier labs |

### Material

| File | Content |
| --- | --- |
| `manifest_sha256.txt` | Hash values noted at seizure |
| `router.pcap`, `flows.csv` | Traffic of one computer, 09:30 to 11:00 UTC |
| `alerts.csv` | Alerts from the sensor |
| `endpoint.csv` | Events from the computer |
| `desk.csv`, `identity.csv`, `clocks.txt` | Support desk, identity service, clock checks |
| `recording_metadata.txt` | Record of the voice call with transcript. The sound file is not supplied |
| `audit_report.pdf`, `disk_listing.csv`, `prompts_extract.txt` | From the USB stick |

### The task

1.  **Intake.** Check the manifest and register everything. Start the custody form. If a value does not match, decide what you do and write it down.
2.  **Reconstruction.** Build a UTC timeline from captures, flows and logs (book, Chapters 2 to 4 and 8). Give an interval where a clock is uncertain.
3.  **Encrypted traffic.** Describe what the suspected control channel shows without decryption (Chapters 9 and 10).
4.  **AI triage.** Use a model to sort the alerts. Criticise the result (Chapters 10 and 12).
5.  **Authenticity.** Examine the call record and the report. Draw an authenticity chain for each (Chapter 13).
6.  **Legal assessment.** State for each source what authority is needed and what weight it can have (Chapter 14).
7.  **Report and hearing.** Write the report and defend it. The teacher acts as opposing counsel.

**The report contains** a summary, assignment, material with hash values, method, tool log, timeline, findings with degree of confidence, other explanations, limitations and conclusion. The tool log includes every AI model with version, settings and prompts. Chapter 15 of the book has a skeleton.

### Plan

| Hours | Work | Result at the end |
| --- | --- | --- |
| 1 | Intake, hash values, roles | Custody form, list of material |
| 2 to 4 | Clocks, timeline, sessions | Timeline in UTC with intervals |
| 5 to 6 | Encrypted traffic, AI triage | Table: observed, inferred, not possible to know |
| 7 to 8 | Recording and report | Two authenticity chains |
| 9 to 10 | Law, alternatives, strength | Matrix, authority for each source |
| 11 to 12 | Writing, review, hearing | Report, changes after the review |

Give one member the task of arguing *against* the team’s explanation from hour five onwards. Change the person each time you meet.

### Four questions to come back to

- What was the first contact with the outside address, and which process made it?
- By how many routes did the ledger leave the computer?
- Did the call come before or after the change of the recovery number?
- What speaks for the employee?

### Assessment

| Criterion | Weight | A strong report |
| --- | --- | --- |
| Evidence discipline | 30% | Every finding can be traced to a source with a hash value and time |
| Technical analysis | 30% | The timeline is correct, and gaps and other explanations are stated |
| AI documentation | 20% | Another person can repeat each AI step and see how it was checked |
| Legal reasoning | 20% | Current provisions are applied to the facts, including those that speak against the team |

**Hand in.** The report, the tool log and the custody form. Each member also hands in half a page on the finding that they would find hardest to defend.

## Lab report template

Copy this page for each lab.

| Field | Entry |
| --- | --- |
| Lab and date | |
| Group members | |
| Tools with versions | |
| Files used, with SHA-256 | |
| Clock of the lab machine compared with UTC | |

| No | Observation | Source (file, frame or row) | Time (UTC) | Interpretation | Other explanation | Strength |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |

**Limits of the material:**

**What we would collect next, and why:**

**What we did differently from the instructions:**
