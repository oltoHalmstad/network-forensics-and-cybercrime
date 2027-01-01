# Network Forensics and Cybercrime

**Second expanded edition**

A practical guide to interpreting packets, reconstructing incidents and reporting digital evidence

Olga Torstensson · January 2027 · doi.org/10.5281/zenodo.25867341

## Contents

- [How to use this book](#how-to-use-this-book)
- [Reading the course map](#reading-the-course-map)
- [Chapter 1. Digital evidence and network forensics fundamentals](#chapter-1-digital-evidence-and-network-forensics-fundamentals)
- [The copy that changed overnight](#the-copy-that-changed-overnight)
- [Chapter 2. Capturing and reading packets](#chapter-2-capturing-and-reading-packets)
- [Chapter 3. Traffic analysis, flows and sensors](#chapter-3-traffic-analysis-flows-and-sensors)
- [The missing 400 bytes](#the-missing-400-bytes)
- [Chapter 4. Attack methods and reconstruction](#chapter-4-attack-methods-and-reconstruction)
- [Chapter 5. Malware on a computer: traces and detection](#chapter-5-malware-on-a-computer-traces-and-detection)
- [Chapter 6. Malware analysis in digital forensics: static and dynamic](#chapter-6-malware-analysis-in-digital-forensics-static-and-dynamic)
- [Chapter 7. Threat intelligence, MISP, ATT&CK and honeypots](#chapter-7-threat-intelligence-misp-attck-and-honeypots)
- [Chapter 8. Incident response and logs](#chapter-8-incident-response-and-logs)
- [Chapter 9. Encryption, Tor and tracing](#chapter-9-encryption-tor-and-tracing)
- [Chapter 10. Machine learning on encrypted traffic](#chapter-10-machine-learning-on-encrypted-traffic)
- [What the model learnt from the room](#what-the-model-learnt-from-the-room)
- [Chapter 11. OSINT and source evaluation](#chapter-11-osint-and-source-evaluation)
- [Chapter 12. AI as detector and analysis assistant](#chapter-12-ai-as-detector-and-analysis-assistant)
- [An assistant invents a successful login](#an-assistant-invents-a-successful-login)
- [Chapter 13. Generative AI, deepfakes and authenticity](#chapter-13-generative-ai-deepfakes-and-authenticity)
- [Two copies of the director’s voice](#two-copies-of-the-directors-voice)
- [Chapter 14. Law, policy and courtroom reporting](#chapter-14-law-policy-and-courtroom-reporting)
- [A request for the entire mailbox](#a-request-for-the-entire-mailbox)
- [Chapter 15. Integrated cases](#chapter-15-integrated-cases)
- [Ghost Ledger at the hearing](#ghost-ledger-at-the-hearing)
- [Appendix A. Templates](#appendix-a-templates)
- [Appendix B. Answers to Check your knowledge](#appendix-b-answers-to-check-your-knowledge)
- [Appendix C. From the teaching modules to this book](#appendix-c-from-the-teaching-modules-to-this-book)
- [Appendix D. Which document answers which question?](#appendix-d-which-document-answers-which-question)
- [Appendix E. Formula sheet](#appendix-e-formula-sheet)
- [Glossary](#glossary)
- [References](#references)

## How to use this book

A service logs a message at 14:06. Forty people share the address in the log. Before you turn the page, decide which record you would ask for next. Would it change your answer if you knew the name of the person who borrowed the device?

The cases in Chapters 1–14 give you a chance to make decisions like this. Try each problem before you read the explanation. Appendix B contains suggested answers. Chapter 15 brings the methods together in two longer investigations.

The examples are fictional unless a source is given. The illustrated case notes can be completed from the text alone. Practical work has its own book, the *Lab manual*, with instructions, safety rules and practice files. The records behind the experiments in Chapters 6 and 10 are published with the book, so that you can check and repeat them. Appendix C connects the original module numbers in the illustrations to the chapters here.

### What each chapter contains

Each chapter starts with a case and a line that says what you will be able to do. The theory comes with worked examples that you can calculate by hand. Reports from authorities and security companies are quoted with their year and with what was counted. Scientific papers are named with author and year in the text and listed under References. Every chapter ends with *Check your knowledge*: four quick questions with one right answer each, and then questions that you answer in your own words. Appendix B explains the answers.

Three appendices are meant for looking things up. Appendix D links questions to standards and laws. Appendix E collects the formulas. The glossary explains the abbreviations.

**For more depth.** Kävrestad et al. (2024) cover digital forensics as a whole, Messier (2017) goes through the practical work with network traffic, and Yar and Steinmetz (2023) treat cybercrime as a social question.

**The state of the law and the standards.** Facts that change were checked in December 2026 and, where this edition was corrected, on 1 January 2027. Where a rule is about to change, the text says so. The legal sections are teaching material and do not replace advice from a lawyer in a real case.

**Licence and citation.** The text and figures may be shared and adapted under the licence [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Program code, also where it is printed in the book, is under the MIT licence. Quotations, standards and trademarks belong to their owners. Cite the book as: Torstensson, O. (2027). *Network forensics and cybercrime* (2nd expanded ed.). Zenodo. https://doi.org/10.5281/zenodo.25867341

**Funding.** This material was developed with support from the project AI-Driven Cybersecurity: Opportunities and Challenges, 00285/2025.

**Use of AI tools.** ChatGPT, Claude and Gemini (several versions, including GPT-6.3 Astra, Claude Opus 5.6 and Gemini Helium) were used to help draft and revise text, create illustrations, find references and build the simulator used in the practical work. The author reviewed all materials and takes full responsibility for the content.

### One habit for every chapter

Before you read an explanation, write four lines about the case:

1.  **Observed.** What does the record say, and when was it made?
2.  **Inferred.** What do you conclude from it?
3.  **Alternative.** What else could explain the same record?
4.  **Next record.** Which source would tell the explanations apart?

A good forensic sentence has the same structure: “The gateway recorded an outbound connection from the tablet at 14:06 UTC. The available records do not establish who was using it.” The first sentence gives source, event and time. The second marks where the evidence ends.

### The chapters

| Chapter | Question |
| --- | --- |
| 1. Fundamentals | What can a digital record prove? |
| 2. Packets | How do I capture traffic and read it? |
| 3. Traffic analysis | How do I find suspicious patterns? |
| 4. Attack methods | How do I reconstruct an intrusion? |
| 5. Malware on a computer | Was the file only present, or did it run? |
| 6. Malware analysis | What can the program do, and what did it do here? |
| 7. Threat intelligence | What do others know, and can I use it? |
| 8. Incident response | What happened, in what order, and what now? |
| 9. Encryption and Tor | What is still visible? |
| 10. Encrypted traffic and ML | Can a model recognise what I cannot read? |
| 11. OSINT | Which public sources can I trust? |
| 12. AI as a tool | How do I use AI and stay responsible? |
| 13. AI-enabled crime | How do I investigate synthetic media? |
| 14. Law and ethics | What am I allowed to do, and what should I do? |
| 15. Integrated cases | How do I present and defend my findings? |

## Reading the course map

![Reading the course map](images/map.png)

*Course figure 1. The seven teaching modules. The section and chapter numbers of the Criminal Code have been corrected in this edition.*

The large course figures, such as the map above, retain the original module and figure numbers. They do not follow in order: course figure 9 is in Chapter 6, and course figure 8 comes before course figure 7, because law is treated before the capstone. All other figures are numbered by chapter, so that Figure 8.3 is the third in Chapter 8. The diagram follows the original seven teaching modules. Start with the question that brought you to the evidence. If someone disputes a timestamp, go to Chapters 2 and 8. If a vendor claims to recognise an encrypted application, use Chapters 9 and 10 before you interpret its score.

**A route through the book.** Follow a single connection from a library tablet. Chapter 1 asks who could have used the tablet. Chapter 2 shows how much of the exchange reached the capture point. Chapter 3 asks whether the same pattern occurred yesterday. Each question needs a different record, even though the connection stays the same.

Keep a spare column in your notes for an observation that would change your mind. When you have answered the questions at the end of a chapter, exchange notes with a partner. Ask them to reproduce one result using only the source and location you wrote down.

## Chapter 1. Digital evidence and network forensics fundamentals

**Case.** A library receives a complaint about a message sent from its public internet address. Forty visitors were online. The complaint names one of them. What would let you make that leap?

**After this chapter you can** explain what kind of claim a network record supports, choose what to collect first, protect it so that others can check it, and place your work in the standards that courts and employers refer to.

### What network forensics is

Network forensics is the collection, preservation and interpretation of network evidence to answer a defined question. Start by naming the unit you can observe. A packet describes a transmission. A lease records which device was given an address. An account log describes a session. A person is a separate matter.

Evidence differs in how close it is to the event. A **digital artefact** is a trace on a device, such as a file, a registry value or browser history. A **network artefact** is a trace of communication, such as a packet, a flow record or a DNS query. The strongest findings connect both kinds.

![Diagram: Each step from address to person needs its own evidence (From address to person · 4 steps)](images/chart-b913196d6798993c.png)

**Figure 1.1.** From an address to a person. Each step needs its own record.

In the library case, the service log gives a time and source port. Several devices can share one public address through network address translation (NAT), so the address alone identifies only the library’s connection. The gateway log may link the port to a tablet at that moment. Check protocol, destination and time as well, because a gateway reuses ports. The loan register shows who borrowed the tablet, but not who held it at 14:06.

**Why the source port matters so much.** Carrier-grade network address translation (CGN) lets many subscribers share one public address at the same time. It was already common ten years ago. Richter et al. (2016) asked network operators in late 2015 and received answers from 75 internet providers. Almost 40% of them used CGN, and another 12% were considering it. In their own measurements, more than 90% of the mobile networks they could test used it. These figures describe the providers that answered and the networks that could be measured, not all providers, and they are not today’s figures.

The consequence does not depend on the exact share. An address and a time may not be enough to identify one subscriber. Ask for the source port, the transport protocol, a precise time with its time zone and, where the operator logs it, the destination. Whether the connection can be traced then depends on whether the operator kept its translation records, and for how long. A web server that logs only address and time has therefore often recorded too little. [RFC 6302](https://www.rfc-editor.org/rfc/rfc6302) recommends that internet-facing servers log the source port and a timestamp in UTC, accurate to the second, from a traceable time source. If you can influence only one setting in your own organisation this year, choose that one.

**Where the field comes from.** Edmond Locard’s idea from the early twentieth century, usually shortened to “every contact leaves a trace”, still guides forensic work. Networks change it in one respect. A shoe print stays where it was left. A packet exists for milliseconds, and it leaves a trace only if some device was set to record it. The first Digital Forensic Research Workshop gave the field its own definition (Palmer, 2001): scientifically proven techniques are used to collect, identify, examine and document evidence from sources that are actively processing and transmitting data. Two words in that definition carry the rest of this book. *Proven* means that a method has been tested. *Actively* means that the source will not wait for you.

There are two basic ways to work. “Catch it as you can” records everything at one point and analyses it later. “Stop, look and listen” inspects traffic as it passes and keeps only a selection. The first needs much storage and raises more privacy questions. The second needs less, but what was not selected can never be examined. Most organisations today mix them: flow records and logs for everything, full packets for a few links or a few days. Khan et al. (2016) review the frameworks that grew from these two ideas, and Sikos (2020) surveys the methods for analysing the packets themselves. Breitinger et al. (2024) review ten years of papers from one of the field’s main conferences and point out where research is missing.

### What a finding can claim: source, activity, offence

Forensic science has a useful way to sort claims, the **hierarchy of propositions** (Taylor et al., 2018). It is best known from work with DNA, fibres and glass, but it fits network evidence well.

| Level | Question | Example from the library | Who can answer |
| --- | --- | --- | --- |
| Source | Where does the trace come from? | The connection came from tablet 7 | The examiner, from logs |
| Activity | What was done, and how? | A person typed and sent the message in the browser at 14:06 | The examiner, with more sources and more reservations |
| Offence | Was it a crime, and by whom? | The visitor committed unlawful threat | The court |

Each step upwards needs information that the step below does not contain. Most mistakes in digital reports are quiet moves from one level to the next. “The connection came from tablet 7” becomes “the visitor sent the message” between two paragraphs, and nobody notices that a new claim has been made.

At each level, formulate at least two propositions that exclude each other, for example “the borrower of tablet 7 sent the message” and “someone else used tablet 7”. Then ask how probable the evidence is under each. Evidence that is equally probable under both does not help you to choose, however technical it looks. Chapter 14 returns to this idea and shows how it is expressed on a scale.

**How certain is a digital trace?** Casey (2020) proposes that examiners grade the strength of digital evidence on a common scale and say what the grade rests on. The principle can be put simply. At the low end is a record from a single source that is easy to alter. In the middle are several records that agree but share a weakness. At the high end are records from independent, protected sources that agree. The scale forces a useful question: could one person, with one password, have changed everything I rely on?

### Passive and active methods

**Passive** methods record traffic or read existing logs without affecting the systems. **Active** methods interact with a system, for example by scanning a port or logging in to read memory. Active methods can change evidence and reveal the investigation, so note what you did and why.

**Logging** stores events for later review. **Monitoring** observes them as they happen. An organisation that only monitors may see an alarm but have nothing to investigate afterwards.

### Volatility: what disappears first

Collect what will be lost soonest, if it is safe and permitted. [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227) describes the principle and gives an order, shown in Figure 1.2.

![Table of seven evidence sources from CPU registers to archive media with their typical life and a practical action](images/fig-volatility.png)

**Figure 1.2.** The order of volatility in RFC 3227, with typical lifetimes and actions added for this book. The lifetimes are rules of thumb. Check your own systems.

The table below turns the principle into priorities for a network case.

| Source | Lost when | Priority |
| --- | --- | --- |
| Live connections, ARP cache, routing table, memory | Power is lost or the system changes | First |
| Short-lived logs, such as NAT translations | The retention time passes, sometimes minutes | First |
| Files, event logs and browser history on disk | They are overwritten or deleted | Next |
| Central log archive, backups | The retention period ends | Later |

Retention matters as much as technology. A log on a safe server that is deleted tonight is more urgent than a disk in a locked room.

**The observer effect.** Collecting volatile data changes the system. A command that lists open connections starts a process, uses memory and may update a log. You cannot avoid this, so make it visible. Run tools from your own trusted media, write down each command with its time, and prefer the least intrusive method that answers the question. RFC 3227 adds three warnings that are easy to forget under stress: do not shut down before you have collected, do not trust the programs on the suspect system, and note how far the system clock differs from UTC.

### Integrity and chain of custody

Two different records protect the evidence, and one cannot replace the other.

- **Chain of custody** shows who handled the item, when, why and how it was protected. It starts at collection.
- **A hash value**, for example SHA-256, shows whether the data is the same as before. It does not say who changed it or how.

Work on a verified copy so that a mistake leaves the original untouched. If two hash values differ, stop, document the difference and check against the original or a second copy.

**What a hash can promise.** A cryptographic hash function turns any amount of data into a short value of fixed length. Three properties matter in court.

| Property | Meaning | Why it matters |
| --- | --- | --- |
| Preimage resistance | From a hash value you cannot find data that produces it | The value can be published without revealing the content |
| Second-preimage resistance | Given one file, you cannot find another with the same value | Nobody can swap the evidence for something else unnoticed |
| Collision resistance | You cannot construct any two files with the same value | Nobody can prepare a harmless and a harmful version in advance |

For SHA-256 the best general attack on collisions needs about 2<sup>128</sup> calculations, which is out of reach. SHA-1 is different. Stevens et al. (2017) produced two PDF files with the same SHA-1 value, and MD5 was broken long before that. NIST has asked for SHA-1 to be phased out by the end of 2030. A collision attack requires that the attacker prepares *both* files, so an old MD5 value on a sealed disk image is not worthless. But you will have to explain that in the witness box, and it is easier to use SHA-256 from the start ([FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)).

**Worked example.** The two words `evidence` and `Evidence` differ in one bit, because a capital letter in ASCII differs from the small letter in one position. Their SHA-256 values have nothing visible in common. This is the *avalanche effect*. It means that a changed hash tells you *that* something changed, never *how much*. One altered timestamp and a completely replaced file look the same. When you need to know how similar two files are, use a similarity digest instead, such as ssdeep, sdhash or TLSH, and present it as a measure of likeness, not of identity. Martín-Pérez et al. (2021) compare such methods and show how several of them can be attacked.

**Timestamping the hash.** A hash value stored beside the file can be replaced together with it. Write the value in the custody form, send it to a second person, or have it signed by a time-stamping service under [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161). Then you can show that the data existed in this form at that time.

### OSCAR: a way to organise the work

1.  **Obtain information.** What happened, which systems are involved, and what are the legal limits?
2.  **Strategize.** Rank the sources by value, volatility and effort.
3.  **Collect.** Document each step and calculate hash values.
4.  **Analyse.** Correlate the sources and build a timeline.
5.  **Report.** Explain what is supported, what is not and why.

OSCAR comes from the textbook by Davidoff and Ham (2012), who use it to organise a network investigation from the first briefing to the report. It is a practical working order and not a standard. Standards describe the same work in more detail. ISO/IEC 27037 covers identification, collection, acquisition and preservation. ISO/IEC 27041 covers assurance that methods are fit for purpose, 27042 covers analysis and interpretation, and 27043 covers the investigation process. [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final) connects forensics with incident response and uses four phases: collection, examination, analysis and reporting. Figure 1.3 places them side by side.

![Matrix that compares the phases of OSCAR, NIST SP 800-86, ISO/IEC 27037 with 27042, and ISO/IEC 27043](images/fig-standards.png)

**Figure 1.3.** Four process models mapped to the same four steps. The mapping is a teaching simplification. The standards define their own terms and boundaries.

### Four tests that the standards share

ISO/IEC 27037 asks that evidence is relevant, reliable and sufficient. It then sets requirements on how you handle it. They are easier to remember as questions from the other side in a hearing.

- **Auditability.** Can someone else see what you did, step by step?
- **Repeatability.** If you do it again with the same tools, do you get the same result?
- **Reproducibility.** If another person does it with other suitable tools, do they get the same result?
- **Justifiability.** Can you explain why you chose this way and not another?

Live network evidence is a special case. You cannot capture the same traffic twice, so the *collection* is not repeatable. The *analysis* of the saved file is. This is why the capture settings deserve the same care as the file: they are the only part of the work that nobody can redo.

ISO/IEC 27037 also separates two roles. The first responder (Digital Evidence First Responder) secures and collects. The specialist (Digital Evidence Specialist) handles more difficult acquisition and analysis. In a small organisation the same person often has both roles. Write down which one you had at each step.

The newer ISO 21043 series describes the whole forensic process for all disciplines, from recovery of items to analysis, interpretation and reporting. It gives digital examiners a common language with colleagues who work with DNA or fingerprints.

### How reliable are the methods, and the people?

NIST reviewed the scientific foundation of digital investigation in [NIST IR 8354](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8354.pdf) (2022). The conclusion was encouraging, with reservations. The techniques rest on established computer science. But a tool may miss data that it was not built to find, recovered material may be incomplete, and the meaning of an artefact can change between versions of the same program. The last point is easy to forget. A rule that was right for last year’s version of a browser may be wrong today.

People vary as well. Sunde and Dror (2021) gave 53 digital forensic examiners the same evidence file. Some also received background information that pointed towards guilt or innocence. The information influenced what the examiners observed, and examiners with the same information still differed from each other. The lesson is practical, not personal. Read the technical material before you read the police theory when you can, write down your observations before your conclusions, and let a colleague repeat the most important step without knowing your answer.

### Common confusions

| Concept | Often confused with | The difference |
| --- | --- | --- |
| Chain of custody | Hash value | One documents handling, the other content |
| Device | Person | A shared or unlocked device has many possible users |
| Volatility | Retention | One is about power and change, the other about deletion rules |
| OSCAR | Cyber Kill Chain | One organises the investigation, the other the attack |

**Which control protects which source?** A write blocker can prevent writes to a seized drive during imaging. A live sensor keeps writing as traffic arrives. For a rotating capture, record the interface, filter, clock offset and drop counters, close the relevant segment safely and hash the closed file. A digest of a file still growing will soon be out of date. See Messier (2017) for the practical steps.

### Check your knowledge

**Choose one answer.**

1.  A NAT log links a public address and source port to a tablet at 14:06. What does it establish on its own?\
    **A.** Which registered borrower was holding the tablet and wrote the message\
    **B.** That the account owner was present\
    **C.** That the tablet was not shared\
    **D.** Which device used the connection at that moment

2.  Which source should normally be collected first?\
    **A.** The table of open connections on a running computer\
    **B.** An archived backup\
    **C.** The hard disk of a server that has already been switched off and sealed\
    **D.** A printed network diagram

3.  Two files have different SHA-256 values. What do you know?\
    **A.** That someone has tampered with one of the two files since it was copied\
    **B.** That they differ in at least half of their bits\
    **C.** That their content differs, but not how much\
    **D.** That they have different names

4.  What does a write blocker protect?\
    **A.** A live packet capture\
    **B.** A drive while it is being copied\
    **C.** The memory of a running computer\
    **D.** A cloud account that several people can sign in to

**Answer in your own words.**

5.  A hash value matches, but the custody form has a gap of two days. What can you say about the content, and what can you not say?
6.  Why can a NAT log be more urgent to collect than a hard disk?
7.  An account called “reception” is shared by five people. Which sources could show who used it?
8.  Place each statement on the source, activity or offence level: (a) “The file was uploaded from address 192.0.2.10.” (b) “The employee stole the customer list.” (c) “A user copied the folder to a USB stick at 17:20.”
9.  A web server logs address and time but not source port. The address belongs to a mobile operator. Why can the operator probably not name a subscriber?
10.  A colleague says: “MD5 is broken, so this ten-year-old disk image is worthless.” What is right and what is wrong in that statement?

## The copy that changed overnight

![The copy that changed overnight](images/5.jpeg)

*Course figure 2 (module 1). From evidence handling to sensor alert.*

At 16:40 on Monday the examiner exports a packet capture and records its SHA-256 digest. On Tuesday a second examiner receives a ZIP file. Its digest differs. Has anyone altered the evidence?

**Compare the same objects.** Monday’s entry describes the capture. Tuesday’s describes the container. Compression and archive metadata change the bytes being measured. Preserve the received archive, record its digest and extract a working copy under the lab’s handling procedure. Compare the digest of the extracted capture with Monday’s entry.

If the digests agree, the comparison supports continuity of those bytes from Monday’s measurement. It says nothing about frames the sensor dropped before export. A matching digest cannot settle a dispute about the capture filter.

**If they differ**, retain both versions. Ask whether the sender exported only displayed packets or converted the file format. Record the discrepancy before making a new export. Replacing the first copy would remove your best chance of explaining the difference.

## Chapter 2. Capturing and reading packets

**Case.** A small company suspects that passwords leak on its flat office network. The IT manager has recorded ten minutes of traffic. The file is 4 GB. Where do you begin?

**After this chapter you can** say what a capture file does and does not contain, follow a TCP conversation by its numbers, recognise when the capture itself is the problem, and state how exact your times are.

### What a capture contains

A PCAP file stores the packets that a sensor saw, with headers and, if they were kept, contents. Three limits decide what is missing:

- **Placement.** The sensor sees only traffic that passes its point.
- **Snap length.** A short snap length cuts each packet. With 68 bytes you keep most headers but lose the content.
- **Load.** A busy sensor drops packets without telling you, unless you check its counters.

Record the interface, filter, snap length, tool version and time source with every capture. Without them, nobody can judge what a missing packet means.

**How a packet reaches your file.** The path is short but has several places where packets can be lost. The network card receives the frame and puts it in a buffer. The operating system makes a copy. A small filter program inside the kernel decides whether the copy is wanted. Only then does `tcpdump` or `dumpcap` receive it and write it to disk. The filter language is called BPF after the Berkeley Packet Filter. The idea is to throw away unwanted packets as early as possible. Its successor, eBPF, does the same with far more general programs (Vieira et al., 2020). That is why a capture filter is so fast, and also why nothing can bring back what it rejected.

If the disk is slower than the network, the kernel buffer fills and packets are dropped. `tcpdump` prints the number when it stops. Write that number in your notes even if it is zero. A capture with an unknown number of drops cannot support the statement “the server never answered”.

Figure 2.1 shows how much of a packet survives a short setting.

![Two packet diagrams, IPv4 and IPv6, with a dashed line at 68 bytes that shows which headers survive](images/fig-snaplen.png)

**Figure 2.1.** Header sizes for a common TCP packet with timestamps. Forensic tools now often use a snap length of 262,144 bytes, which in practice means the whole packet.

**Worked example: how much storage?** A link of 1 Gbit/s is loaded to 40% on average. That is 0.4 × 1,000,000,000 ÷ 8 = 50 MB per second, or 50 × 86,400 = 4,320,000 MB, about 4.3 TB per day. If the same link carries 2,000 new flows per second and each flow record takes 60 bytes, the flow records need about 10 GB per day. The packets take roughly 400 times more space. This simple calculation explains most decisions about what organisations keep.

**PCAP and pcapng.** The older PCAP format has one short file header and then packets. The newer pcapng format can also store the interface name, several interfaces in one file, the number of dropped packets, comments and the name of the capturing computer. Both are widely used, and the IETF is still working on formal specifications for them. For evidence, pcapng is the better choice because the file carries more of its own history. Remember that a comment you add changes the file and therefore its hash value. Add comments to the working copy.

### Layers and what they tell you

| Layer | Example | Forensic value |
| --- | --- | --- |
| Link | MAC address, ARP | Local device on the same network segment |
| Network | IP address | Endpoints of the communication |
| Transport | TCP or UDP port | Which conversation, and often which service |
| Security | TLS handshake | Server name, version and settings |
| Application | HTTP, DNS | Requests, names and content if not encrypted |

TLS runs above TCP and below HTTP. It protects the content but leaves addresses and ports visible. A port number suggests a service but does not prove it.

**Encapsulation** is the principle behind the table. Each layer puts its own header in front of what it receives from the layer above, as an envelope inside an envelope. The Ethernet header is replaced at every router. A MAC address in your capture therefore belongs to the nearest device on your own segment, usually a router, and not to a computer on the other side of the world. The IP header normally survives the whole way, except at a NAT. The TCP header normally survives too, unless a proxy ends one connection and begins another.

**Two addresses that change on purpose.** Phones and laptops often use randomised MAC addresses, and may use a different one for each network ([RFC 9724](https://www.rfc-editor.org/rfc/rfc9724)). In IPv6, a computer can create temporary addresses for outgoing connections. [RFC 8981](https://www.rfc-editor.org/rfc/rfc8981) sets default upper limits: a temporary address is preferred for at most one day and valid for at most two. The actual times are often shorter, because the lifetime of the network prefix also sets a limit and the computer subtracts a random amount. So do not assume that an address was in use for a full day. One laptop can therefore appear under many addresses in a week without anyone hiding anything. Look for records that link the address to the device at the time in question, such as neighbour tables on the router, DHCPv6 logs or the login to the wireless network.

### A TCP conversation in order

1.  Client sends SYN.
2.  Server answers SYN-ACK.
3.  Client sends ACK. The connection is open.
4.  Client sends its request, for example GET /index.html.
5.  Server replies, for example 200 OK.
6.  The sides close the connection with FIN and ACK.

This order helps you interpret failures. Many SYN packets without completed handshakes can be a scan or a SYN flood. A SYN answered with RST usually means a closed port.

TCP numbers every byte. The sender chooses a random starting number, the **initial sequence number**, and the receiver acknowledges by naming the next byte it expects. The flags SYN and FIN each use up one number, although they carry no data. With these rules you can check a conversation as an accountant checks a ledger.

![Ladder diagram of nine TCP segments between client and server with sequence and acknowledgement numbers](images/fig-tcp.png)

**Figure 2.2.** A complete TCP conversation with small invented numbers. Wireshark shows relative numbers that start at 0. The real numbers are in the packet.

**Worked example.** In Figure 2.2 the client’s data segment starts at 1001 and carries 600 bytes, so the server acknowledges 1001 + 600 = 1601. If the acknowledgement had been 1301, the server would be reporting that it had everything in order up to byte 1300. Later bytes may still have arrived out of order and be waiting in a buffer. The number says nothing about them. If it had been 2001, the server would have acknowledged bytes that are absent from your capture. That is a discrepancy to investigate. The sensor may have lost packets, the traffic may have taken another path, a capture filter may have removed them, or they may have been sent before the recording began. The case “The missing 400 bytes” after Chapter 3 uses exactly this reasoning.

**Retransmissions and duplicates.** If an acknowledgement does not arrive in time, the sender transmits the same bytes again. A retransmission need not be a copy of the earlier segment. It may carry only a part of it, or join the data of several segments into one. So compare the *ranges* of sequence numbers, not only the first number, and compare the bytes where two ranges overlap. Only if the same byte position has *different* content do you have conflicting data, and then you should be careful. An attacker can use overlapping segments so that the sensor and the target computer see different messages (Ptacek & Newsham, 1998; Wang et al., 2020). State which of the two versions your tool chose to display.

### Two kinds of filter

A **capture filter** decides what is recorded. What it leaves out is gone. A **display filter** decides what you see and can be changed at any time.

| Goal | Display filter in Wireshark |
| --- | --- |
| All traffic to or from one host | `ip.addr == 10.0.0.5` |
| The same host, only port 443 | `ip.addr == 10.0.0.5 and tcp.port == 443` |
| Connection attempts | `tcp.flags.syn == 1 and tcp.flags.ack == 0` |
| Logins sent with basic authentication | `http.authorization` |
| DNS queries for text records | `dns.qry.type == 16` |

The matching capture filter for the first row is `host 10.0.0.5`. The two languages have different grammar. Use “and” when both conditions must be true. With “or” you get far more than you want.

### Reading content

**Follow TCP Stream** puts the data of one connection together in reading order. This is called reassembly. The tool sorts segments by sequence number, removes repetitions and fills no gaps. If bytes are missing, Wireshark says so in the window. Read those messages before you read the text. If a login form was sent over HTTP, you will see the username and password in clear text. If it was sent over HTTPS, you will see only the encrypted exchange.

**Worked example.** Packet 20 shows `POST /login user=maria&pass=…` to port 80. Observed: a form with a password was sent unencrypted from 10.0.0.12 at 09:41:07 UTC. Inferred: anyone who captured this traffic could read the password. Not shown: that anyone did, or that Maria typed it. Next record: the server log for later logins with the same account.

### Both sides of a NAT

Capture the same connection inside and outside a gateway and compare. The destination, the payload and usually the sequence numbers match, but the source address and often the source port change. The gateway’s translation log is the link between the two captures.

Figure 2.3 puts the two sides next to each other.

![A tablet, a gateway and a service, with the inside and outside view of one connection and the matching line in the translation log](images/fig-nat.png)

**Figure 2.3.** One connection seen from both sides. Only the red values change.

If you lack the translation log, you can still argue for a match. The destination, the payload, the TCP sequence numbers and the small difference in time each make a chance match less likely. Some gateways also change the sequence numbers, so a difference there does not by itself exclude a match. Say which features you compared and how many other connections in the capture would also have fitted. A match that fits one connection out of one is strong. A match that fits one of forty is a lead.

### Time

Packet times come from the clock of the capturing machine. Synchronise it with NTP before the capture. For sub-microsecond comparison between sensors, use PTP with hardware support. If the clock was wrong, keep the original times and document the correction.

**What NTP actually measures.** The protocol ([RFC 5905](https://www.rfc-editor.org/rfc/rfc5905)) uses four times. The client notes when it sends the request (T1) and when it receives the answer (T4). The server notes when it receives the request (T2) and when it answers (T3). The clock offset and the network delay are then

offset = ((T2 − T1) + (T3 − T4)) ÷ 2, and delay = (T4 − T1) − (T3 − T2).

**Worked example.** T1 = 10.000, T2 = 10.120, T3 = 10.125 and T4 = 10.045 seconds. The offset is (0.120 + 0.080) ÷ 2 = 0.100 seconds. The client clock is 100 ms slow. The delay is 0.045 − 0.005 = 0.040 seconds. The calculation assumes that the way there and the way back take equally long. If they do not, the error can be at most half the delay, here 20 ms. So the honest statement is “100 ms slow, with an uncertainty of 20 ms from the network path”, not “100 ms slow”. The limit of half the delay rests on two more assumptions: that the reference clock is right, and that the four times were taken when the packets really left and arrived. A wrong server clock, coarse timestamps and varying delay inside the computers add uncertainty that the formula does not show.

Three different times are often mixed up in reports: when the event happened, when a device recorded it, and when a central system received the record. Chapter 8 shows how to handle them in a timeline.

### When the capture is wrong and the network is right

Beginners often report faults in the network that are in fact effects of how the capture was made. Learn to recognise these before you accuse a system.

| What you see | Likely cause | What to do |
| --- | --- | --- |
| “Checksum incorrect” on all outgoing packets | You captured on the sending computer, and its network card calculates the checksum later | Capture outside the computer, or ignore the warning and say why |
| Packets of 10,000 bytes on a network that allows 1,500 | The operating system hands large blocks to the card, which cuts them up | As above. Do not use packet sizes from such a capture in Chapter 10 |
| Every packet twice, microseconds apart | The mirror port copies both incoming and outgoing traffic | Remove duplicates in a working copy with `editcap -d` and record it |
| Only one direction | The mirror covers one direction, or the answers take another route | Check the switch settings. Do not write “no reply was sent” |
| “TCP ACKed unseen segment” | The sensor dropped packets or started late | Read the drop counters. Describe the gap |

The first two rows come from *offloading*, which lets the network card do work for the processor. They appear only on the computer itself and never at a TAP, which is one of several reasons to prefer an external capture point.

### One connection, three records

A packet trace shows one continuous TCP exchange lasting 125 seconds. The collector stores rows covering 60, 60 and 5 seconds. NetFlow v9 and its standardised successor IPFIX (RFC 7011) use templates to describe the fields in each export. Check the template and the exporter’s active timeout. A device that reports long flows every minute could produce all three rows. Before adding the byte counts, check whether each row reports the interval or a running total.

Figure 2.4 shows how one long connection turns into several records.

![A 125 second connection above three exported flow records of 60, 60 and 5 seconds](images/fig-flowsplit.png)

**Figure 2.4.** How an active timeout of 60 seconds divides one connection.

### When the capture starts too late

The first frame shows a server sending 1,460 bytes to a client. A student labels the server as the initiator because it speaks first. Check the flags before accepting the label. An acknowledgement and application data in the opening frame suggest that the capture began during an established exchange.

The client’s ephemeral port and the server’s familiar service port support a tentative assignment of roles. For stronger evidence, look for a connection-start event at the firewall. Compare both endpoints, both ports, protocol and time. A matching port pair from yesterday could describe a different connection.

In the report, distinguish “first frame available” from “connection began”. The first is a statement about the file. The second requires evidence about what happened before recording started.

### Check your knowledge

**Choose one answer.**

1.  A capture filter excluded UDP. What can a display filter do about it later?\
    **A.** Nothing, because the packets were never saved\
    **B.** Bring the UDP packets back from the file\
    **C.** Show them, provided that the snap length was large enough\
    **D.** Rebuild them from TCP

2.  A client sends SYN with sequence number 1000. Which acknowledgement number does the server return?\
    **A.** 1000\
    **B.** 1001\
    **C.** 2000\
    **D.** It depends on the window size

3.  Which pair of records is best for matching a connection on both sides of a NAT?\
    **A.** Source addresses\
    **B.** The MAC addresses of the client and the gateway\
    **C.** Packet number in the two files\
    **D.** TCP sequence number and time

4.  tcpdump reports “1,200 packets dropped by kernel”. What must the report say?\
    **A.** Nothing, since the file opens without errors and the packets that remain are complete\
    **B.** That an attacker removed the packets\
    **C.** That the capture has gaps, and which questions this affects\
    **D.** That the hash value is wrong

**Answer in your own words.**

5.  You captured with a snap length of 68 bytes. Which questions can you still answer?
6.  You split a capture with `editcap` and join it again with `mergecap`. Why might the hash value differ from the original even if no packet was lost?
7.  A capture shows no traffic from a server. Give three explanations other than that it was silent.
8.  A client sends a segment with sequence number 5001 and 1,200 bytes. Which acknowledgement number do you expect if everything arrived?
9.  A capture made on a laptop shows wrong checksums on everything the laptop sent, and correct checksums on everything it received. Is someone manipulating the traffic?
10.  T1 = 0.000, T2 = 5.030, T3 = 5.031 and T4 = 0.061 seconds. Calculate the clock offset and its largest possible error.

## Chapter 3. Traffic analysis, flows and sensors

**Case.** At midnight a sensor reports a transfer of 800 MB from an office computer. A colleague calls it a leak. The sensor measured only volume. What do you need before you can agree?

**After this chapter you can** choose between packets and flows, put a number on how regular a pattern is, explain why a good detector can still produce mostly false alarms, and place a sensor where it can answer your question.

### Packets and flows

A **packet capture** preserves the bytes the sensor recorded. A **flow record** groups packets by selected fields, often in one direction. The classic five-tuple consists of source and destination addresses, source and destination ports, and transport protocol. Common measurements include start and end times, bytes and packet counts.

| Question | Packet capture | Flow records |
| --- | --- | --- |
| Who talked to whom, when and how much? | Yes | Yes |
| What was sent? | Only if not encrypted | No |
| Can we keep months of data? | Rarely, files are large | Usually |
| Typical weakness | Dropped or cut packets | Sampling, and long sessions split into several records |

**When does a flow end?** A router cannot wait for a connection to finish before it reports. It uses two timers. The *inactive timeout* closes a flow that has been silent for some time, often 15 seconds. The *active timeout* reports a long flow in parts, often every minute or every 30 minutes. Vormayr et al. (2020) compare flow exporters and show why the same packets can give different flows. Two organisations can therefore measure the same traffic and get different numbers of flows. Never compare flow counts from different exporters without comparing their timers. Check the export template before assuming which fields were recorded. [RFC 7011](https://www.rfc-editor.org/rfc/rfc7011) describes how IPFIX exports these records.

**Sampling hides small flows.** Suppose a router selects each packet independently with probability 0.001. A flow with *n* packets is then seen with probability 1 − (1 − 0.001)<sup>n</sup>. A login attempt with 10 packets is seen in about 1% of cases. A transfer of 1,000 packets is seen in 63%, and one of 5,000 packets in 99%. Systematic sampling of every thousandth packet follows a different rule. Sampled flows are good for measuring volume and poor for proving that a small contact did *not* take place.

Ordinary flow summaries retain counts, timing and endpoints even when the application encrypts its messages.

**Worked example.** 800 MB in one hour is 800 × 8 = 6,400 megabits in 3,600 seconds, or about 1.8 Mbit/s on average. The average hides short bursts and says nothing about which files were sent. Compare the destination with approved backup services and look for a job log on the computer.

### Know what is normal

A **baseline** describes ordinary traffic for a host, a time and a service. It shows what deviates. It does not explain why. In absolute numbers a backup server always looks worst, so compare each host with its own history.

**The idea behind anomaly detection.** A computer can learn a profile of normal behaviour for each user or host and report what differs. Denning (1987) described the idea, and almost every product that promises “behaviour analytics” builds on it. Khraisat et al. (2019) review the methods. Apruzzese et al. (2023) discuss why good results in research say little about value in practice, a question that Sommer and Paxson (2010) had raised earlier. The difficulties are easy to name: attacks are rare, normal traffic varies enormously, errors are expensive, and an “unusual” event is not the same as a “malicious” one. Keep the last point in mind. A new employee is an anomaly.

Use the median rather than the mean when you describe what is normal. In the series 12, 14, 13, 15 and 900 MB, the mean is 191 and describes no day at all. The median is 14.

### Patterns worth recognising

| Pattern | What you see | Innocent explanation to test |
| --- | --- | --- |
| Vertical scan | One source, one target, many ports | Approved vulnerability scan |
| Horizontal scan | One source, many targets, one port | Inventory tool |
| Probe | Requests for guessed pages or logins, many 404 or 401 replies | Broken link checker |
| SYN flood | Many SYN packets, few completed handshakes | Sudden popularity, faulty client |
| Beaconing | Small, near-regular connections to one address | Update check, monitoring agent, time synchronisation |
| Fast exfiltration | Large outbound volume to a new address | Backup, video upload |
| Slow exfiltration | Similar small volumes every day, also at weekends | Telemetry |
| DNS tunnelling | Many different long names under one domain | Content network, security product |
| ARP spoofing | The gateway address points to a new MAC address | Gateway replaced or failed over |

![Chart: Both hosts connect six times, but only PC-A keeps a rhythm (Outbound connections in one hour · invented data)](images/chart-b24e7f803cb99585.png)

**Figure 3.1.** Regular and irregular connections.

A count would not separate the two hosts. The spacing does. You can put a number on it with the **coefficient of variation**, which is the standard deviation of the intervals divided by their mean. Regular spacing is still only a clue: compare the process that made the connections, the role of the destination and what similar computers do. Use the sample standard deviation here, dividing the sum of squared deviations by the number of intervals minus one.

| Host | Minutes between connections | Mean | Standard deviation | Coefficient of variation |
| --- | --- | --- | --- | --- |
| PC-A | 10.4, 9.4, 10.5, 9.8, 9.6 | 9.9 | 0.5 | 0.05 |
| PC-B | 3, 13, 3, 19, 17 | 11.0 | 7.6 | 0.69 |

A small coefficient suggests regular timing. A Poisson process with a constant rate has exponentially distributed intervals with a population coefficient of variation of 1. Five observations give only a rough estimate. A scheduled backup and a malicious process can both keep time. Check the process, destination and longer history before deciding which explanation fits.

**DNS as a carrier.** A domain name can take up at most 255 octets in the message, with at most 63 octets in each label ([RFC 1035](https://www.rfc-editor.org/rfc/rfc1035)). The 255 include one length octet before every label and the empty root label at the end, so a name written as text can have at most 253 characters. Suppose that an attacker hides data in the name, that 200 characters are left for data when the attacker’s own domain and the length octets have been counted, and that the encoding carries five bits per character. One name then holds 200 × 5 ÷ 8 = 125 bytes. To steal 10 MB (10,000,000 bytes) through names alone, without repeats or control data, the attacker needs about 80,000 queries. That is why DNS tunnels are so visible in *volume* although each query looks harmless. Count unique names per parent domain and per computer. Compare with content networks, which also create long, random-looking names.

**Entropy** gives a measure of how random a name looks. For the characters in a string, H = −Σ p log<sub>2</sub> p, where p is the share of each character. The word `google` gives 1.9 bits per character. The string `x7k2q9vb4mzt1w8r`, in which no character repeats, gives 4.0. High entropy is a reason to look, not a verdict. Short strings can never reach high values, so compare names of similar length.

### Why a good detector still cries wolf

Suppose a network has one million events per day and 20 of them belong to an attack. A detector finds 90% of attacks and wrongly flags only one harmless event in 1,000. That sounds excellent. Now count.

- Real attacks flagged: 0.9 × 20 = 18.
- Harmless events flagged: 0.001 × 999,980 ≈ 1,000.
- Share of alerts that are real: 18 ÷ 1,018 ≈ 1.8%.

More than 98 of 100 alerts are false, although the detector is “99.9% correct” on harmless traffic. To overlook this is called the **base-rate fallacy**. Axelsson (2000) showed what it means for intrusion detection, and it is one of the pitfalls that Arp et al. (2022) found in published research. When something is rare, the false alarm rate decides almost everything. Alahmadi et al. (2022) interviewed analysts who live with the result. Most of their false alarms came from real but harmless events in the organisation. It is Bayes’ theorem in practice:

P(attack | alert) = P(alert | attack) × P(attack) ÷ P(alert).

Figure 3.2 shows how strongly the result depends on how common attacks are.

![Four curves that show how the share of real alerts rises when attacks become more common and when the false positive rate falls](images/fig-baserate.png)

**Figure 3.2.** The share of real alerts for a detector that finds 90% of attacks. The labels give the false positive rate: how many harmless events in all that are flagged.

There are three ways out, and they are the same in every organisation. Make the rule more specific, so the false alarm rate falls. Apply the rule only where attacks are more common, for example on a server that should never start outgoing connections. Or combine two independent signals and demand both. For your report the lesson is simple: an alert is a reason to look for evidence. Its value depends on how often the same rule fires on harmless traffic in *that* network.

### Where the sensor sits

A sensor sees only the traffic that crosses its observation point. Two hosts on the same VLAN can exchange frames through a switch without ever crossing the perimeter firewall. To detect movement inside the network you need a sensor at the switch. Check the switch configuration and any mirrored ports before treating silence at the firewall as evidence.

Figure 3.3 marks four places where a sensor could be put.

![Network diagram with internet, firewall, core switch and three VLANs, and four numbered observation points](images/fig-sensors.png)

**Figure 3.3.** Four observation points in one network. No single point answers every question.

Four kinds of equipment are often confused:

- A **TAP** is hardware that copies the traffic on one link.
- A **SPAN** or mirror port lets a switch copy selected traffic. It is flexible but can drop packets under load.
- An **intrusion detection system (IDS)** raises alerts. It normally works on a copy and cannot stop anything.
- An **intrusion prevention system (IPS)** sits in the traffic path and can block. A wrong rule can then stop legitimate traffic.

### Reading a Snort rule

```
alert tcp $EXTERNAL_NET any -> $HOME_NET 22 (
  msg:"LAB repeated SSH connection attempts";
  flags:S;
  detection_filter:track by_src, count 20, seconds 60;
  sid:1000001; rev:1;)
```

The first line sets action, protocol, direction and port. `msg` is the text the analyst sees. `detection_filter` requires more than 20 matches from one source in 60 seconds. `sid` identifies the rule and `rev` its version. Record both in your notes, because a rule can change between the event and the trial.

Rules match what someone has already described. **Anomaly detection** compares with normal behaviour and can notice new attacks, at the price of more false alarms. Most organisations need both. Khraisat et al. (2019) give an overview.

**More than alerts.** A signature engine such as Snort or Suricata tells you when a rule matched. [Zeek](https://docs.zeek.org/) takes another path. It describes *all* traffic in structured logs, whether suspicious or not: one line per connection, one per DNS query, one per TLS handshake. In an investigation the second kind is often more useful, because you can go back and ask a question that nobody had thought of when the traffic passed. Many organisations run both and link them with a common flow identifier.

**How sensors are fooled.** Ptacek and Newsham (1998) described two basic tricks. In an *insertion* attack the sensor accepts a packet that the target computer rejects. In an *evasion* attack the sensor rejects a packet that the target accepts. In both cases the sensor and the target read different messages. Some sensors can rebuild fragments and streams according to the kind of system they protect. How close they come depends on the chosen policy, the configuration, the version of the software, lost packets and how the protected system really behaves. Never assume that the sensor’s version of a session is identical to what the endpoint received. Say which policy was set. Wang et al. (2020) let a program search for such differences automatically and found many that worked against the sensors they tested.

### Check your knowledge

**Choose one answer.**

1.  What does a flow record normally lack?\
    **A.** Start time\
    **B.** The content of the packets\
    **C.** Number of bytes\
    **D.** The port numbers used at each end

2.  A detector is right for 99.9% of harmless events. Why can most of its alerts still be false?\
    **A.** Because the figure of 99.9% was measured on data from another year\
    **B.** Because analysts make mistakes\
    **C.** Because the sensor drops packets\
    **D.** Because attacks are rare compared with harmless events

3.  Where must a sensor stand to see one office computer attack another on the same switch?\
    **A.** At the internet connection of the office\
    **B.** In the cloud service\
    **C.** At a mirror port on that switch\
    **D.** At the DNS server

4.  Six contacts have almost identical intervals. Which conclusion holds?\
    **A.** The contacts are consistent with an automatic process\
    **B.** The computer is infected\
    **C.** A person clicked at regular times\
    **D.** The destination is a control server for infected computers

**Answer in your own words.**

5.  A printer contacts the same outside address every night at 02:00. Name one harmless explanation and one record that could confirm it.
6.  A Snort rule was changed from revision 3 to revision 4 during a case. Why must the report say which one raised the alert?
7.  Which columns in a flow record would you use to find slow exfiltration?
8.  Two PCs on the same switch exchange files. Your only sensor is at the internet connection. What will it show?
9.  A sensor selects each packet independently with probability 0.01. A login attempt consists of 12 packets. How likely is it that the sensor sees at least one of them?
10.  A detector finds all attacks and flags 2% of harmless events. One event in 5,000 is an attack. Roughly what share of the alerts are real?
11.  The intervals between six connections are 58, 61, 60, 59 and 62 seconds. Calculate the coefficient of variation. What do you still not know?

## The missing 400 bytes

![The missing 400 bytes](images/1.jpeg)

*Course figure 3 (module 2). Reconstruction, flow data and traceback.*

A client sends a TCP segment with sequence number 1001 and 600 bytes of data. The next visible data segment starts at 2001 and carries 300 bytes. The receiver then acknowledges 2301. Neither segment carries SYN or FIN. All numbers use the same sequence space.

**Work it out.** The first segment accounts for bytes 1001 through 1600. The second covers 2001 through 2300. The gap spans 1601 through 2000, exactly 400 bytes. A cumulative acknowledgement of 2301 indicates that the receiver reports having received the preceding bytes in sequence (RFC 9293, §3.4).

Where did the missing bytes go? They may have crossed a path outside the sensor’s view. The mirror port may also have dropped frames. Even an earlier transmission followed by a retransmission could be missing from this extract.

**Report wording.** “The receiver acknowledged data across a 400-byte gap in our capture. We cannot recover those bytes from the two displayed segments.” A capture at the receiving host would help distinguish path visibility from loss at the first sensor.

## Chapter 4. Attack methods and reconstruction

**Case.** A finance server has hundreds of alerts. The team wants to start there. The first unusual login in the logs, however, comes from a kiosk in the lobby, twelve minutes earlier. Where did the attack begin?

**After this chapter you can** separate the parts of a risk, read industry statistics critically, describe an intrusion with three complementary models, interpret the authentication results of an email, and say how far a traceback reaches.

### Words to keep apart

| Term | Meaning |
| --- | --- |
| Asset | Something of value, such as data, a service or equipment |
| Threat | Something that could cause harm |
| Vulnerability | A weakness that could be used |
| Exploit | A method or program that uses a vulnerability |
| Zero-day | A vulnerability with no patch, because the vendor did not know of it |
| Attack surface | All the points where someone could try to enter |

This book uses a simple formula, R = T × V × I: risk is threat times vulnerability times impact. A system with scores 4, 3 and 2 gets 24, and one with 5, 1 and 4 gets 20. The formula helps you compare. The scores are judgements, so note who set them and why.

**A warning about the arithmetic.** The scores are *ordinal*: 4 is more than 2, but not necessarily twice as much. Multiplying such numbers gives a ranking that can turn around if someone uses a scale of ten instead of five. Use the result to start a discussion, not to end one. ISO/IEC 27005:2022 describes risk assessment in more depth and keeps likelihood and consequence apart. For the severity of a single vulnerability, most organisations use the Common Vulnerability Scoring System (CVSS). A CVSS base score describes the weakness, not the risk in *your* network, where the vulnerable service may be switched off.

The **CIA triad** names what we protect: confidentiality, integrity and availability. The **DAD triad** names the opposite harm: disclosure, alteration and denial. Changing amounts in a payment file is alteration, even if nothing was copied.

### Who attacks, and why

| Actor | Typical motive |
| --- | --- |
| State or state-supported group | Geopolitical advantage |
| Criminal group | Profit |
| Hacktivist | A political or social cause |
| Terrorist group | Ideological violence |
| Thrill-seeker | Satisfaction, status |
| Insider | Discontent, or simple carelessness |

A motive is a hypothesis until evidence supports it. Anyone can claim an attack online.

The offences that reach the police are only a part. In their review of research on policing and cybercrime, Curtis and Oxburgh (2023) note that victims often do not report at once, partly because they doubt that the police can handle the case. Statistics built on reports inherit this gap.

### What the yearly reports say, and what they count

Vendors and authorities publish statistics every year. They are among the best sources we have on how intrusions happen. They also disagree, and the reason is worth more than any of the figures. Look at how the same question was answered for 2025.

| Report | What was counted | Exploited vulnerability | Other findings |
| --- | --- | --- | --- |
| [Verizon DBIR 2026](https://www.verizon.com/about/news/breach-industry-wide-dbir-finds) | More than 22,000 confirmed breaches | 31% as the way in | Stolen credentials 13%. Third party involved in 48%. Ransomware involved in 48% |
| [Mandiant M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026) | Mandiant’s own investigations | 32% where a way in was identified | Voice phishing 11%, earlier compromise 10%, email phishing 6% |
| [ENISA Threat Landscape 2026](https://www.enisa.europa.eu/news/exploring-the-evolution-of-the-cyber-threat-landscape-how-dependencies-weaken-our-digital-resilience) | 8,257 incidents, mostly from open sources | 60% of the unauthorised-access incidents where the vector was known | The vector was known in only about 5% of them. Low-impact denial of service made up 51% of all recorded cases |

All three name exploited vulnerabilities as the main way in. But 60% and 31% are not in conflict, because they are shares of different things. The ENISA figure rests on a small group in which the way in could be identified at all. Mandiant sees organisations that could afford to call Mandiant. Hacktivists announce their attacks, so they are easy to count, while a quiet intrusion may never be known.

Before you quote a statistic in a report or an essay, write one line that answers: a share of what, collected by whom, during which period? If you cannot complete the line, do not use the number.

**Speed matters to the investigator.** M-Trends 2026 also reports that the median time between a first intrusion and the hand-over to a second criminal group fell from more than eight hours in 2022 to 22 seconds in 2025. The two groups may use different tools and addresses. A sudden change of behaviour in your timeline can therefore be a change of *people*, not a change of mind.

### Common methods and the traces they leave

| Method | How it works | Where to look |
| --- | --- | --- |
| Phishing | A false message makes someone click, open or pay | Mail headers, proxy log, browser history |
| Credential stuffing | Leaked username and password pairs are tried elsewhere | Many accounts, few attempts each, many sources |
| Password spraying | A few common passwords are tried on many accounts | The same, but not based on leaked pairs |
| Brute force | Many passwords on one account | Long series of failures |
| Man-in-the-middle | The attacker relays traffic between two parties | ARP tables, certificate warnings |
| Living off the land | Legitimate tools are used for the attack | Process history, command lines |
| Lateral movement | The attacker goes from one system to the next | Internal logins over SMB, RDP or SSH |
| Ransomware | Data is encrypted, and often stolen, for extortion | File changes, deleted backups, notes |
| Denial of service | A resource is exhausted | Gateway load, failed sessions |

In a phishing case, look for the `Authentication-Results` field. SPF checks whether the sending server may send for the domain. DKIM checks a signature on the message. DMARC says whether the visible sender matches and what to do if not.

Figure 4.1 shows a common case in which the checks do not agree.

![A received message with four identities, three checks and their results, where SPF and DKIM pass and DMARC fails](images/fig-email.png)

**Figure 4.1.** A message that passes SPF and DKIM for the sending service but fails DMARC, because neither domain matches the visible sender.

A failure is a warning, not proof of forgery. Ordinary forwarding makes SPF fail, because the message now arrives from another server. A mailing list that adds a footer breaks the DKIM signature. A pass is limited too. It shows that the domain in question took responsibility for the message, not that the message is honest. The offender may own a similar domain or have taken over a real mailbox.

DMARC was updated in May 2026. [RFC 9989](https://www.rfc-editor.org/rfc/rfc9989) replaced RFC 7489 and changed, among other things, how the organisation behind a domain is determined. If an old case depends on a DMARC result, note which version the receiving server followed at the time.

**Reading the Received lines.** Every mail server adds a `Received` line at the top, so the path is read from the bottom up. Only the lines added by servers you trust are reliable. An offender can write false lines before the message leaves their control, and those end up at the bottom. Find the first line written by your own server. The address it recorded for the other side is the earliest fact you can rely on.

### The Cyber Kill Chain

Hutchins et al. (2011) developed the model at Lockheed Martin. Naik et al. (2022) compare it with the two models that follow below.

1.  **Reconnaissance.** Passive, such as reading job adverts, or active, such as scanning.
2.  **Weaponization.** A payload is prepared. The victim seldom sees this.
3.  **Delivery.** The payload reaches the target by email, web or USB.
4.  **Exploitation.** A weakness, or a person, is used to run code.
5.  **Installation.** Something is added so that access lasts.
6.  **Command and control.** The system contacts the attacker.
7.  **Actions on objectives.** Data is stolen, changed or destroyed.

Use the model as a checklist, not as a script. Payment fraud by phone may involve no malware. Leave a stage empty if you have no evidence for it, and never let delivery stand as proof of execution. Defenders gain most by breaking the chain early, for example by removing dangerous attachments at the mail gateway.

Figure 4.2 lists where each stage may leave traces.

![Table with the seven kill chain stages, their network evidence, host evidence and the closest ATT&CK tactic](images/fig-killchain.png)

**Figure 4.2.** Where to look for each stage. An empty cell in your own version is a finding: it shows what you could not see.

### Two companions: the Diamond Model and ATT&CK

The kill chain describes order. It says little about who and with what. The **Diamond Model** (Caltagirone et al., 2013) describes every event with four corners: an *adversary* uses a *capability* over some *infrastructure* against a *victim*. The value lies in the lines. If you know two corners, the line between them suggests the next question. This is called pivoting.

Figure 4.3 places the kiosk case in the model.

![Diamond with adversary, infrastructure, capability and victim, and a question at each side](images/fig-diamond.png)

**Figure 4.3.** The kiosk case in the Diamond Model. The adversary corner stays open, and that is an honest result.

**ATT&CK**, which Chapter 7 presents, is the most detailed of the three. It names the individual techniques.

| Model | Best for | Weakness |
| --- | --- | --- |
| Cyber Kill Chain | Explaining an intrusion to management, finding missing stages | Assumes an outside attacker and an order |
| Diamond Model | Planning the next step and linking cases | Tempts you to link cases that share a common service |
| MITRE ATT&CK | Precise descriptions, comparing with your detection rules | Long lists that hide the main story |

Choose one as the backbone of the report and use the others in your working notes. A reader who meets three models in one report remembers none of them.

### Indicators of compromise and of attack

An **indicator of compromise (IOC)** is a trace that something has happened, such as a known file hash. An **indicator of attack (IOA)** is behaviour that shows intent while it happens, such as an unusual series of commands. IOCs are easy to share and easy for the attacker to change. IOAs last longer but need more context.

### Finding the first foothold

**Worked example.** The finance server logs a connection from laptop R at 10:12. Laptop R had accepted a session from kiosk K at 10:00. The observed path is K, then R, then the server. The many alerts on the server only show where the sensors are. An earlier, unrecorded connection to K could still move the starting point. State the path you observed and the time each log covers.

### Traceback and its limits

An attacker often works through **stepping stones**, computers that were taken over earlier. The timing and size of packets can link two connections even when both are encrypted (Zhang & Paxson, 2000). Clausen et al. (2020) showed the limit of the method: with enough false packets mixed in, the detectors they tested failed. Many legitimate users also log in through several machines. A timing match is therefore a lead.

If the source address is forged, the logs point to the wrong place. Savage et al. (2000) proposed that routers mark packets at random so that a victim can rebuild the path from many packets. Another is that they send separate control messages. Singh et al. (2016) review these schemes. The result is a probability, not a certainty. Few networks use such marking, so in practice traceback depends on logs from each operator and on legal cooperation.

Explain how each source acquired its information. A dashboard and a CSV export may repeat the same firewall event. Count that observation once. An independently timed endpoint record can strengthen the link if the identifiers and clock uncertainty agree.

**Test a competing route.** Suppose a second laptop also contacted the server at 10:12. Compare the server’s source port with the egress records for both laptops, accounting for address translation. If the server retained only a shared address and a time rounded to the minute, keep both candidates in the reconstruction.

**How many packets are enough?** In a simplified model of random marking, a mark from the most distant router must survive the remaining routers. For a path of *d* routers, each marking independently with probability *p*, the chance of receiving this particular mark in one packet is *q* = *p*(1 − *p*)<sup>d−1</sup>. Receiving that mark is only one part of reconstructing a path.

Figure 4.4 uses ln(*d*) / *q* as an estimate of the scale of the collection effort. At *p* = 0.04 it gives about 83 packets for 10 routers and 163 for 20. This estimate gives neither a minimum packet count nor a guarantee that a given sample contains every mark.

For a short capture, ask a narrower question. If the packets are independent, the probability of seeing that distant mark at least once in *n* packets is 1 − (1 − *q*)<sup>n</sup>. Missing even one required mark can leave a gap.

![Three curves on a logarithmic scale that show how the number of packets grows with the length of the path](images/fig-ppm.png)

**Figure 4.4.** Estimated collection effort for three marking probabilities. Fragmenting a mark across several packets increases the effort needed to recover it.

The simplest protection is older and better: networks should not let packets with false source addresses out. This is called ingress filtering and is described in BCP 38 and in the newer [RFC 8704](https://www.rfc-editor.org/rfc/rfc8704). It is still not in use everywhere, which is why denial-of-service attacks with false addresses go on. Remember that a completed TCP handshake is strong evidence that the source address was *reachable* for the sender. A single UDP packet is not.

### From machine to actor: attribution

Technical traceback ends at a machine. **Attribution** asks who was behind it. It is useful to separate three levels: the *tactical and technical* (how did it happen?), the *operational* (what was it, and who had the ability and motive?) and the *strategic* (who is responsible, and what should follow?). The levels need different kinds of knowledge, and the uncertainty changes on the way. Egloff and Smeets (2023) describe what states weigh before they name an attacker in public. A digital forensic examiner normally works on the first level.

Three traps are common.

- **Shared tools.** Many groups use the same free or leaked programs. A tool points to a group only if few others have it.
- **Rented and stolen infrastructure.** An address does not establish where a server stood. A geolocation database gives an *estimate*, which may reflect who registered the address, where the operator has its equipment or how the traffic is routed. Cloud services, proxies, VPNs and addresses that change hands make the estimate worse. Name the database and the date of the lookup, and look for independent evidence, such as records from the hosting company, before you write where a machine was. Europol’s [IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf) describes how criminals use residential proxies, so that the traffic seems to come from an ordinary home.
- **False flags.** Language settings, working hours and comments in the code can be planted.

When you write about attribution, state the level, the evidence and the best competing explanation. “The tool and the server were earlier linked to group X by vendor Y. We have not found independent support” is a complete and useful finding.

### Reconstructing the twelve minutes

Return to the lobby kiosk. In a second version of the case, the successful sign-in was logged at 08:02 and the server alert at 08:14. A new inventory record shows that the kiosk runs a scheduled check at 08:00 using the same account. Does that explain the sign-in?

Check the job history for that morning. A schedule tells you when software should run. An execution record tells you whether it started. If the job ran, compare its destination and session identifier with the session behind the alert. A routine sign-in and an unrelated intrusion can coexist.

Write down one observation that would make you abandon the kiosk theory. For example, the server may identify a session issued before the kiosk started. Giving that observation a place in your timeline helps the next examiner test your reasoning.

### Check your knowledge

**Choose one answer.**

1.  What does a completed TCP handshake support?\
    **A.** That the subscriber behind the address can be identified\
    **B.** That the traffic was harmless\
    **C.** That the source address was reachable for the sender\
    **D.** That the packets followed the same path

2.  The kill chain for a case has no trace of delivery. What do you write?\
    **A.** That delivery is not established, and which sources were searched\
    **B.** The delivery method that is most common in cases of the same kind\
    **C.** That the attack began at the next stage\
    **D.** Nothing, since a gap weakens the report

3.  An email passes SPF. What has been checked?\
    **A.** That the text is true\
    **B.** That the sending server may send for the domain in the envelope\
    **C.** That the name and address shown to the reader belong to the real sender\
    **D.** That the message is encrypted

4.  Which level of attribution does a digital forensic examiner normally work on?\
    **A.** The strategic, where states decide how to respond\
    **B.** The political\
    **C.** The legal\
    **D.** The tactical and technical

**Answer in your own words.**

5.  A MAC address is found in the logs. What can it say about a person?
6.  A signed administration tool was used in the attack. Does the signature show that the use was permitted?
7.  An email passes SPF, DKIM and DMARC. Can it still be fraudulent?
8.  How would you explain to a prosecutor that a traceback result is a probability?
9.  A report says that 60% of attacks begin with a vulnerability. Another says 31%. How can both be right?
10.  A message passes SPF and DKIM but fails DMARC. What do you know about the visible sender?
11.  A capture contains 40 packets that crossed 15 participating routers. Assume independent marking with *p* = 0.04. How likely is it that the most distant router’s mark appears at least once? What does that tell you about the full path?

## Chapter 5. Malware on a computer: traces and detection

**Case.** Three student computers hold the same installer. One of them raised an alert. The school asks whether all three are infected.

**After this chapter you can** separate the presence of a file from its execution, say what static and dynamic analysis can each answer, explain what entropy and a YARA match show, and find the early network traces of a ransomware attack.

### Five claims about one file

| Claim | What supports it | What it does not show |
| --- | --- | --- |
| A suspicious file was present | File system record, hash value | That anyone started it |
| The file was executed | Process record with the same path and hash | What it did afterwards |
| The program behaved in a certain way | Files, registry changes and connections tied to that process | That the behaviour led to harm |
| Damage was done | Altered, lost or disclosed data, or a service that stopped, compared with the state before | Who wanted it |
| A person is responsible | Evidence about the person, such as presence, access and communication | Guilt, which is for the court |

Students often jump from the first row to the last. A file with a bad reputation in a download folder is the first row and nothing more. Behaviour seen in a laboratory is not the third row either. It shows what the program *can* do, until records from the computer in the case show that it did so there.

Each claim needs its own record. On computer A the installer lies in the download folder. On B a process record shows that it started. On C the monitoring service was switched off. B has the strongest evidence of execution. A and C both lack a process record, but on C that absence tells you very little.

**Which records show execution?** Operating systems were not built for investigators. Most traces of execution are side effects of something else, and each has its own weakness.

| Trace | What it shows | Reservation |
| --- | --- | --- |
| Windows Security event 4688 | A process was created, by which account and when | Must be switched on. The command line needs a separate setting |
| Sysmon event 1 | As above, with hash value and parent process | Sysmon is installed separately, and an intruder can stop it |
| Prefetch files | A program was started, how many times and when last | Kept for a limited number of programs, often off on servers |
| Amcache and ShimCache | The system registered the file | Shows presence more safely than execution. The meaning differs between versions |
| Linux audit log (`execve`) | A program was started with these arguments | Needs an audit rule |
| Shell history | Commands typed by a user | Easy to edit, often without times |

The table explains why the question “did it run?” so often needs two sources. It also shows the point made by NIST IR 8354 in Chapter 1: the meaning of a trace depends on the version of the system. Test it on a clean machine with the same version before you rely on it in a report.

**Relevance to the network.** A process record tells you that the program started. The flow record tells you that the computer contacted an address. To link the two you need something that knows both, such as Sysmon event 3 or a firewall on the computer that logs the program. Without this link you can say that both happened at 14:02, not that one caused the other.

### Static and dynamic analysis

**Static analysis** examines a file without running it: hash, type, strings, imported functions, signature. It is quick and safe, but packing can hide the content.

**Dynamic analysis** runs the file in an isolated environment and observes files, processes, registry and network. It shows behaviour, but only what happened in that run. Chapter 6 describes both methods step by step.

A **sandbox** automates dynamic analysis. A quiet report is not a clean bill of health. The program may wait, need a certain language setting or stop when it notices a virtual machine.

### Why no analysis is complete

This is not only a question of better tools. No program can decide correctly, for every possible program, whether it is malicious. Cohen (1987) proved this for viruses. The proof is related to the halting problem in computer science, and the same holds for several other questions in malware analysis (Selçuk et al., 2017). In simple terms: a malicious program could ask the detector for its opinion and then do the opposite. Every detector must therefore make mistakes of some kind. The practical question is *which* mistakes, and how often.

Each method fails in its own way. Aghakhani et al. (2020) showed that detectors built on static features have trouble with packed files, partly because harmless programs are packed as well. Dynamic analysis has the opposite problem. It sees only the path taken in this particular run. If the program checks the date and does nothing before 1 May, a run in April shows nothing. ATT&CK lists such checks as Virtualization/Sandbox Evasion (T1497).

| Question | Static | Dynamic | Memory analysis |
| --- | --- | --- | --- |
| What *could* the program do? | Good | Weak | Partly |
| What *did* it do in this run? | No | Good | Good at the moment of capture |
| Is it packed? | Often visible | Unpacks itself | The unpacked code can be read |
| Risk for the examiner | Low | High, needs isolation | Low |

Write the limits into the finding: “The program did not contact any address during a ten-minute run in a virtual machine on 4 May. We have not examined whether it behaves differently on other systems.”

### Hiding: obfuscation, packing and polymorphism

- **Obfuscation** makes code hard to read, for example with encoded strings.
- **Packing** compresses or encrypts the program and unpacks it in memory. Strings missing on disk may be found in memory.
- **Polymorphic** malware changes its form for each copy while the function stays the same.

The lesson is the same in all three cases: representation changes cheaply, behaviour does not. A registry value or a file path that every variant uses is often a more durable clue than a hash.

### Entropy: a quick test for packing

Chapter 3 used entropy on domain names. The same formula works on the bytes of a file. The result lies between 0 (all bytes the same) and 8 bits per byte (all values equally common). Compressed and encrypted data come close to 8, because any pattern that remained would be a waste of space or a weakness.

Figure 5.1 compares three kinds of content.

![Line chart where plain text lies near 4.6, program code near 5.6 and compressed data near 7.8 bits per byte](images/fig-entropy.png)

**Figure 5.1.** Measured entropy for three kinds of content. The values in short windows are slightly lower than for whole files.

The measure has two weaknesses. An installer that contains compressed files has high entropy for good reasons, and an attacker can lower the value on purpose. Mantovani et al. (2020) examined 50,000 malware samples with *low* entropy and found that more than 30% of them were packed anyway. High entropy in the *code section* of a small program that has very few imported functions is a much better sign than high entropy alone.

### YARA rules

A hash finds one exact file. A YARA rule describes patterns and can find variants.

```
rule Book_Example {
  strings:
    $a = "update_check_v2"
    $b = "C:\\Temp\\stage"
    $c = "restore_files.txt"
  condition:
    2 of them and filesize < 51200
}
```

Read the condition piece by piece. The size is given in bytes. YARA also accepts `50KB`, and there KB means 1,024 bytes, so `50KB` is the same limit: 50 × 1,024 = 51,200 bytes, not 50,000. A file of 51,199 bytes with two strings matches. A file of exactly 51,200 bytes with all three does not, because the limit is “less than”. A match shows that the file has these properties. It does not show intent, and legitimate files can match a careless rule.

**Test a rule as you test a detector.** Run it against a collection of known good files and count the false matches, then against known variants and count the misses. A rule that gives no false matches in 100 office files may still match thousands of files in a company with ten million. This is the base-rate problem from Chapter 3 again. Write the test in the comment field of the rule, with date and author. Then the next examiner can judge what a match is worth.

Choose strings that the author *needs*. The name of a mutex, an unusual spelling in an error message or a special order of commands is often copied from version to version. The name of a common library is not worth a line.

### What programs do, and why

| Observed action | Possible purpose | Innocent alternative |
| --- | --- | --- |
| Adds itself to a start-up key | Persistence | Ordinary installation |
| Deletes shadow copies | Prevents recovery before encryption | Disk maintenance |
| Contacts one server every ten minutes | Command and control | Licence or update check |
| Reads stored browser passwords | Credential theft | Password manager import |
| A word processor starts a script tool | Execution from a document | Approved macro |

When you review start-up programs, combine weak signs. A name that imitates a system file, a location in a user folder and a missing signature are each common. Together they justify a closer look.

### Botnets and ransomware

A **botnet** is a group of infected devices controlled together. Each bot shows only its own part. The control server sees them all, which is why investigators try to reach it with legal authority. Weakly protected cameras and routers are often used for denial-of-service attacks.

**Ransomware** cases usually have four phases that can be days apart: entry, spread, theft and encryption. Look for deleted backups and large outbound transfers before the first encrypted file.

Figure 5.2 divides the attack more finely and shows which sources to examine in each phase.

![Five phases from entry to encryption with the network and log sources to examine for each](images/fig-ransomware.png)

**Figure 5.2.** The phases of a ransomware attack. The order varies, and some groups steal without encrypting.

**What the reports say.** Ransomware was involved in 48% of the confirmed breaches in the Verizon DBIR 2026, up from 44% the year before. Europol counted more than 120 active ransomware brands during 2025 and describes a divided market in which the same people work under several names (IOCTA 2026). In M-Trends 2026, an earlier compromise was the way in for 30% of the ransomware cases where the way in was known, twice the share of the year before. In practice this means that the first intrusion may have been carried out by someone else, weeks earlier, and that it may have left an alert that nobody followed up.

**Two questions that decide what you must report.** First: was data taken before it was encrypted? Look for archives, new storage services and large outbound flows. The criminals’ own claim is evidence of a claim. Second: when did the access begin? Work backwards from the encryption and stop only when your logs end, not when the story feels complete.

### Detectors that learn, and how they are fooled

- **Evasion.** The attacker changes the file so that the score falls while the behaviour stays. This happens when the model is used.
- **Poisoning.** The attacker affects the training data so that the model learns the wrong thing. This happens before the model is used.

Biggio and Roli (2018) describe both, and Ucci et al. (2019) survey how machine learning is used on malware. A lower score is not a lower risk.

**Time is an adversary too.** Pendlebury et al. (2019) showed that many published malware detectors had been tested in a way that let the model learn from the future: for example, programs from 2016 helped it to recognise programs from 2014. When training always came before testing, the results fell clearly. Malware changes, and so does ordinary software. Ask the supplier of a detector for its results month by month after training, not for one figure.

### When traces are missing

**Anti-forensics** means actions that make evidence harder to collect or read, such as wiping logs or changing timestamps. An empty log can also be the result of automatic cleaning. Ask first whether the system normally records the event and whether the record should still exist. Only then does its absence mean something.

### Contacted is not the same as executed

In a case with several computers you combine email, file, process, registry, network and login records. Keep two lists: machines that were **contacted**, and machines with **evidence of execution**. Only the second list justifies immediate isolation on its own. A machine moves from the first list to the second when a record shows that something ran there, not when the list feels too short.

### Check your knowledge

**Choose one answer.**

1.  Which record best shows that a program was executed?\
    **A.** A process creation event with the same path and hash\
    **B.** The file in the download folder\
    **C.** An entry in the browser history for the download of the file\
    **D.** A YARA match on the file

2.  On a computer where process logging was switched off you find no process record. What does this show?\
    **A.** That the program did not run\
    **B.** That the program was started but someone deleted the log afterwards\
    **C.** That the program was only downloaded\
    **D.** Very little, because nothing would have been recorded

3.  A YARA rule has the condition `2 of them and filesize < 51200`. Which file matches?\
    **A.** 51,200 bytes with all three strings\
    **B.** 20 KB with one of the strings\
    **C.** 50,000 bytes with two of the strings\
    **D.** 60 KB with all three strings in the right order

4.  What is poisoning of a detector?\
    **A.** Changing a file so that its score falls\
    **B.** Influencing the training data so that the model learns the wrong thing\
    **C.** Sending the detector so many files that it has no time to examine all of them\
    **D.** Hiding malware in a compressed file

**Answer in your own words.**

5.  A hash value from a threat report matches a file on a backup disk. Which of the three levels of evidence have you reached?
6.  A computer has no process records for the day in question. How do you decide whether that means anything?
7.  Your YARA rule matches 60 ordinary office files. What does that say about the rule, and how can you improve it?
8.  A file has an entropy of 7.9. Name two harmless explanations and one more thing to examine.
9.  Prefetch shows that a program was started on a workstation. The firewall shows a connection from the same computer in the same minute. What is missing before you may write that the program made the connection?
10.  A sandbox report says “no malicious behaviour observed”. Rewrite the sentence for a court report.

## Chapter 6. Malware analysis in digital forensics: static and dynamic

**Case.** A logistics company finds an unknown program on a dispatcher’s computer. The firewall shows that the computer contacted one outside address every ten seconds for almost two minutes. The company asks two questions. Did this program make the contacts? And if the police ask, can we prove it?

**After this chapter you can** take a suspicious file into custody, examine it without running it, plan and record a run in an isolated lab, find code that exists only in memory, and connect what you learn to the records in the case without claiming more than they show.

### Why an examiner analyses malware

Security teams analyse malware to protect their systems. They want indicators, quickly, and they can live with some that turn out to be wrong. An examiner has another task: to answer a question about a past event so that someone else can check the answer. The tools are often the same. The demands on documentation are not.

Four questions come back in almost every case.

| Question from the case | What the analysis can add | What it cannot do alone |
| --- | --- | --- |
| Could this program have caused the traces we found? | A list of its traces, to compare with the case | Show that it ran on this computer |
| Was the user aware of it? | Whether it shows a window, hides or needs a click | Show what a person saw or understood |
| Was data taken? | Which files it looks for and how it sends them | Show which files left, without network or server records |
| Which other computers are affected? | Indicators to search for | Show that a computer without a match is clean |

The third column matters most when a suspect says “it was a virus, not me”. The claim can be true. It can also be tested: look for a program that is able to do what was done, for traces that it ran at the time, and for traces that it leaves every time but that are missing here.

Course figure 9 sets the two main methods side by side. The rest of the chapter follows it from left to right and then downwards, to the part where the results meet.

![Comparison of static and dynamic malware analysis with typical steps, tools, advantages and limitations, joined in a forensic output](images/9.jpeg)

*Course figure 9 (module 5). Static and dynamic analysis. “Lab 5.3” is the number in the original lab outline. The lab manual has it as Labs 6.1 to 6.3. The reference to the Criminal Code, the advice on VirusTotal and some tool names have been corrected in this edition.*

### The work in six steps

Figure 6.1 shows the order of work. It follows the usual forensic model from Chapter 1, with one addition: you often go back. Memory analysis may give you an unpacked program, and then static analysis begins again.

![Six steps from intake to correlation, with a custody record that runs under all of them](images/fig-mal-flow.png)

**Figure 6.1.** Malware analysis as forensic work. The method changes from step to step. The custody record does not stop.

Start with the question, not with the tool. For the logistics company the question is narrow: does this program contact one address about every ten seconds, and does it do so by itself? That can be answered in an afternoon. “Tell us everything about the file” can take weeks and may not help anyone.

### Taking a sample into custody

A malware sample is evidence and a hazard at the same time.

- **Work on a copy.** Calculate the SHA-256 value where the file was found, before you move it. Keep the original in the sealed evidence and note its full path, timestamps and owner. A file name alone is easy to change.
- **Make it hard to run by mistake.** The common habit is a ZIP archive with the password `infected`, with the file extension changed. The password is no secret. It stops double-clicks, mail filters and antivirus programs from touching the file. Record the hash of the archive and of the file inside.
- **Do not let your own protection destroy the evidence.** An antivirus program can delete or “clean” the sample. Exclude the evidence folder on the lab machine, never on an ordinary computer.
- **Save the surroundings.** The mail that carried the file, the browser history, the mark that Windows puts on downloaded files, and the process and network records from the time belong to the same case. Without them you can describe a program but not an event.

**Look up, do not upload.** Services such as VirusTotal let you search for a hash value. This tells the service that someone is interested in this value, but nothing about the content. If you upload the file, other customers may be able to download it. A document may contain personal data or business secrets. A program made for one victim may carry the victim’s name, and an attacker who watches the service learns that the file has been found. In a criminal investigation, an upload can also break confidentiality rules. The decision belongs to the person who leads the investigation, not to the analyst.

### Static analysis: reading a file without running it

**Triage.** The first three commands take a minute.

```
sha256sum sample.bin        # identity
file sample.bin             # real type, whatever the name says
strings -n 6 sample.bin     # readable text of six characters or more
```

Compare the real type with the name. The first bytes are a *signature* of a format, not a verdict. A file called `invoice.pdf` that begins with `4D 5A` (the letters MZ) is not an ordinary PDF. It has the signature of the MZ executable format. That alone does not make it a Windows program. Old DOS programs, libraries (DLL) and drivers begin in the same way, and anyone can write two bytes at the start of a file. Follow the pointer at offset `3C` (hexadecimal) to the signature `PE` and read the headers after it. They show whether the structure is valid, which processor it is for and whether it is a program or a library ([Microsoft, PE format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format)).

The bytes `7F 45 4C 46` identify the format ELF. It is used for programs, shared libraries, object files and memory dumps, and by several operating systems, not only Linux. Check the object type, the architecture and the internal structure with `readelf -h` before you classify the file.

**Structure.** A Windows program in the format PE (Portable Executable) starts with headers that tell the system how to load it. After them come sections. The table shows what an examiner looks at.

| Part | What it tells you | Reservation |
| --- | --- | --- |
| Time of compilation | When the program was built, if it is true | The field can be set to any value, and some build tools write a constant |
| Entry point | Where execution starts | In a packed file it points to the unpacking code |
| Section names and rights | `.text` for code, `.rdata` for constants, `.data` for variables | A section that can be both written and executed is a reason to look closer |
| Import table | Which system functions the program asks for by name | Functions can also be found at run time, without appearing here |
| Resources | Icons, dialogues, version text, sometimes embedded files | Version text is written by the author and proves nothing |
| Digital signature | Who controlled the signing key, and that the signed part is unchanged | Keys are stolen, and a signature says nothing about intent |

ELF files have the same kind of parts under other names. `readelf -h`, `readelf -S` and `nm -D` show headers, sections and imported functions.

**Imports as a hint of ability.** Functions have purposes. `CreateFileA` and `WriteFile` write files. `RegSetValueExA` writes to the registry. `VirtualAllocEx`, `WriteProcessMemory` and `CreateRemoteThread` together make it possible to put code into another process, which ATT&CK lists as Process Injection (T1055). A list of imports shows what a program is *equipped* to do. A kitchen knife is equipped for more than cooking, and debugging tools import the same three functions.

**Entropy, section by section.** Chapter 5 introduced entropy for whole files. It says more about single sections. We compiled a small harmless Windows program and packed a copy with UPX, a free packer that many ordinary programs use. Figure 6.2 shows both.

![Two bars with sections drawn to scale: the original program with code at 6.35 bits per byte, and the packed copy with one block at 7.83](images/fig-mal-pe.png)

**Figure 6.2.** The same program before and after packing. Measured with `pefile` on a program built for this book.

The packed copy has a dense block, a section that is empty on disk but takes 53,248 bytes in memory, and rights to both write and execute. Together these signs point clearly to packing. They do not point to malware. Aghakhani et al. (2020) found that harmless programs are often packed too, and that a classifier trained on static features easily learns to recognise the packer instead of the malice.

**From strings to code.** When strings and imports are not enough, open the program in a disassembler or decompiler such as Ghidra. You need not read everything. Start from what you want to explain. If the network trace shows the path `/check`, search for that text, find the function that uses it and see what decides when it is called. Write down addresses in the program together with the hash of the file, as you write frame numbers for a capture. Yong Wong et al. (2021) interviewed 21 professional analysts and found that their aims and working order differ a great deal. That is a good reason to state yours.

**What static analysis supports.** The file has these properties. The code *can* do this under these conditions. It does not support that the code ran.

### Building a lab that holds

Dynamic analysis runs the program. The lab must answer two demands that pull in different directions. The program must feel at home, or it may do nothing. And nothing may leave.

![A victim machine and a service machine in an internal network with a capture point, and no route to the internet or the case network](images/fig-mal-lab.png)

**Figure 6.3.** A small lab for dynamic analysis. The two crosses are the most important part of the drawing.

- **The victim machine** is a virtual machine with a clean snapshot. Restore the snapshot before every run, so that traces from one sample do not end up in the report on another. Turn off shared folders, shared clipboard and USB forwarding.
- **The service machine** answers as if it were the internet. INetSim and FakeNet-NG imitate DNS, web and mail servers. REMnux is a ready-made Linux system for this work, and FLARE VM turns a Windows machine into an analysis machine.
- **The capture point** records all traffic between them. Start it before the sample and stop it after.
- **No gateway.** An internal virtual network is safer than a firewall rule, because there is nothing to misconfigure. Test it: try to reach an outside address from the victim machine before the first sample enters, and save the failed result as part of your documentation.

**Should a sample ever be allowed to reach the internet?** Sometimes it does nothing without its server. But a live connection tells the operator that the program is running and from which address. It can also take part in attacks on others while you watch. A police authority may have a legal basis and a separate, masked connection for this. A student or a company normally has neither. In the labs of this book the answer is no.

**Check the instrument first.** Horsman (2019) argues that tools in digital forensics are often trusted without documented testing. Run a known harmless program before the sample, and compare what your tools record with what the program is known to do. If the process monitor misses a file that you know was created, you have learned something before it matters.

### Dynamic analysis: watching one run

A run without a plan gives a large log and few answers. Or-Meir et al. (2019) survey the methods. In practice you record at least four kinds of trace.

| Trace | Windows | Linux | Question it answers |
| --- | --- | --- | --- |
| Processes | Procmon, Sysmon event 1 | `strace -f`, audit log | What was started, by whom, with which arguments? |
| Files and registry | Procmon, comparison of snapshots | `strace`, comparison of folders | What stays after the program ends? |
| Network | Wireshark, simulated services | `tcpdump`, simulated services | Whom does it contact, how often, with what? |
| Process and connection together | Sysmon event 3 | `strace -f -e trace=network` | Which program made which connection? |

The last row is the one that the logistics case needs. A capture shows that the *computer* made a connection. Only a record that knows both the process and the connection ties it to the *program*.

**How long should a run be?** Küchler et al. (2021) ran 100,000 samples and measured how much new code appeared over time. Of all the code blocks that they saw, 98% had appeared within the first two minutes. Most samples also ran for less than two minutes or more than ten. A short run is therefore a reasonable first choice for many samples. It is no proof about the one in front of you, which may wait for a date or a command.

**Automatic sandboxes** such as CAPE do the same work without a person at the keyboard. They restore the snapshot, start the sample, record and write a report. Use them for the first pass, and save the raw traces and not only the report. The score in a sandbox report is an opinion by its authors. The list of files and connections is an observation.

### Programs that notice the lab

A program can check whether it is being watched. It may look for the names of virtual hardware, count the processors, wait for mouse movements, read the language of the system or sleep for an hour. ATT&CK collects these methods under Virtualization/Sandbox Evasion (T1497), and Afianian et al. (2019) give a survey. Galloro et al. (2022) examined 45,375 samples from 2010 to 2019 for 92 such techniques. The share of evasive samples grew by 12% over the period. Evasion is common, in other words, but not new and not universal. Some techniques also appear in harmless programs, because games and licence systems do not like to be watched either.

You can answer in three ways. *Change the environment*: give the machine more memory, a browser history, another language, a later date. *Compare environments*: run the sample in two different systems and look at the difference. *Read the code*: static analysis shows the condition that the run did not meet. The third is slow, but it is the only one that explains why.

**Write the condition into the finding.** “The program exited after five milliseconds without creating files or connections. The code compares the language setting with a fixed value before anything else. When we set the language to Swedish, it continued.” This is a much better finding than “inactive”.

### Memory: where the hidden becomes readable

A processor cannot run encrypted code. Sooner or later a packed program must unpack itself, and an encoded string must be decoded, in memory. That is why a memory image can show what the disk hides. Case and Richard (2017) describe how the field developed, and Latzo et al. (2019) sort the methods for acquiring memory by where in the system they work.

Volatility 3 is the usual free tool. Four plugins answer most first questions.

| Plugin (Windows) | Shows | Look for |
| --- | --- | --- |
| `windows.pslist` and `windows.psscan` | Running processes, found in two different ways | A process that only the second one finds |
| `windows.cmdline` | Start command of each process | A system name started from a user folder |
| `windows.netscan` | Connections with the owning process | The address from the firewall log |
| `windows.malware.malfind` | Memory that is private and executable | Code that does not come from a file on disk |

The last plugin gives leads, not verdicts. Browsers and other programs that compile code while they run also create such memory. Read what lies there before you name it.

**Take memory at the right moment.** The image shows one instant. If the program has ended, its memory may already be overwritten. In a live case the order of volatility from Chapter 1 applies: memory first, then the disk. Acquiring memory also changes it, since the tool itself needs space. State this in the report. It does not make the image worthless.

### A worked example: three versions of one program

For this book we wrote CourseSim, a harmless program that leaves the kind of traces that malware leaves. It writes five text files in a folder of its own (`stage.txt`, `autostart.entry`, `account.txt`, `restore_files.txt` and `done.txt`), starts one child process that asks for the account name, asks for the DNS name `update.course.example` and contacts a web server twelve times. It speaks only to its own computer. The source code and the practice files belong to the lab manual. All figures below come from our own runs on 30 December 2026. The raw records are published with the book in the folder `experiments/coursesim`: source code, build environment, file hashes, process traces, packet captures, server logs, memory text, every measured time and a script that calculates the results again.

There are three versions. Version 1 has readable strings. Version 2 does the same but stores its strings encoded. Version 3 is version 2 with a language check, packed with UPX.

**Static result.**

| Measurement | Version 1 | Version 2 | Version 3 |
| --- | --- | --- | --- |
| Size in bytes | 14,472 | 14,472 | 8,104 |
| Entropy, whole file | 2.78 | 2.80 | 7.16 |
| Entropy, constants (`.rodata`) | 4.54 | 5.00 | no sections left |
| Imported functions listed | 22 | 22 | none |
| Text `update.course.example` visible | Yes | No | No |

The second version teaches the most. Its strings are encoded with a single repeated byte, and the entropy hardly changes. Encoding of this kind only gives each character a new name, so the frequencies stay as they were. An examiner who relies on entropy alone would miss it. Some text does remain, such as `GET %s?n=%02d` and the folder name, because the author did not think of hiding it. The empty space where readable text ought to be is the better clue, together with a program that imports `connect` and `sendto` but shows no address.

**Dynamic result.** Version 1 ran for 111 seconds in an isolated network. The table is an extract in time order. The full process trace has 135 lines.

| UTC | Record | Event |
| --- | --- | --- |
| 20:14:01.081 | Process trace | Program starts, process 11807 |
| 20:14:01.084 | Process trace | Creates `sim_out/stage.txt` and `sim_out/autostart.entry` |
| 20:14:01.084 | Process trace | Starts `sh -c "id -un > sim_out/account.txt"` as process 11810 |
| 20:14:01.089 | Process trace | Creates `sim_out/account.txt`, in process 11810 |
| 20:14:01.101 | Process trace | Creates `sim_out/restore_files.txt` |
| 20:14:01.102 | Simulated DNS | Question for `update.course.example` |
| 20:14:01.103 | Simulated web server | `GET /check?n=01`, client port 50010 |
| 20:15:52.473 | Simulated web server | `GET /check?n=12`, client port 53406 |
| 20:15:52.474 | Process trace | Creates `sim_out/done.txt`, program ends |

Figure 6.4 puts the process trace and the packet capture on the same axis.

![Four rows of dots over 112 seconds, where twelve connect calls in the process trace stand exactly above twelve SYN packets in the capture](images/fig-mal-timeline.png)

**Figure 6.4.** Version 1 in one run. Each call to `connect()` was followed by a SYN packet within one millisecond.

Twelve contacts give eleven intervals. Measured between the SYN packets they were 10.525, 10.545, 9.643, 10.429, 9.823, 10.313, 10.607, 9.043, 10.357, 10.193 and 9.893 seconds. Their sum is 111.371 seconds, so the mean is 111.371 ÷ 11 = 10.12 seconds. The sample standard deviation is 0.48 seconds. The coefficient of variation is 0.48 / 10.12 ≈ 0.05. This is the regularity described in Chapter 3, now with a known cause. The program adds up to one second in each direction on purpose, as some real malware does to look less mechanical.

Be careful with what these numbers describe. The random pauses in CourseSim start from a fixed seed, so every run has almost the same eleven intervals. When we repeated the run on 1 January 2027, the mean was 10.12 seconds. That shows that the experiment can be repeated. It does not add new observations, and the standard deviation describes the pauses in this program, not the variation among real malware.

**Memory.** Fourteen seconds into the run we read the readable text in the memory of each process. All the hidden strings were there in clear text, in versions 2 and 3 as well. The program had to decode them in order to use them.

**The first run of version 3** gave nothing: no files, no packets, a normal exit. With the language set to `sv_SE.UTF-8` it behaved like the other two. Figure 6.5 sums up which method found what.

![Grid of seven detection methods and four runs, where hash and string rules fail on later versions while memory and network traces remain](images/fig-mal-versions.png)

**Figure 6.5.** What each method found in our runs. In the last column the program stopped at its language check, so there was no behaviour to observe. (“sv” is a Swedish language setting.)

### From the lab to the case

So far you know what the program does in *your* lab. The case is about what happened on *another* computer. The step between them is the forensic part of the work.

1.  **Predict.** Before you look at the case records, write down what they should contain if this program ran there: files, processes, names, intervals.
2.  **Compare.** Search the records for each prediction. Note matches, misses and records that do not exist.
3.  **Test the other explanation.** Would the same traces appear if the program had been present but never started? Or if another program had made the contacts?
4.  **Weigh.** Traces that many programs leave count for little. A folder with a name found nowhere else counts for more.

For the logistics company the comparison might look like this.

| Predicted from the lab | Found in the case | Weight |
| --- | --- | --- |
| The program file with the same hash | Yes, in the download folder | Shows presence |
| Process start before the contacts | Yes, Sysmon event 1, same hash, two seconds before | Shows execution |
| Contacts about every ten seconds | Yes, firewall log | Moderate, since other programs also have fixed intervals |
| The same process owns the connections | No record. Sysmon event 3 was not switched on | Missing link, state it |
| The folder with five files | Yes, created in the same minute. No record of which process created it (Sysmon event 11 was not switched on) | The names are unusual, which supports the link. The process is still missing |

The conclusion follows from the table: “The process record establishes that a program with this hash was executed on the computer. The folder, its file names and the time and rhythm of the outbound contacts are consistent with the behaviour that we observed in our test. The available records do not identify the process that created the folder or the process that made the connections. We found no other program that would explain them, but we have only examined the start-up programs and the process log for that hour. File and network records at process level would strengthen or weaken the association.”

[Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) can record both links, event 3 for network connections and event 11 for created files, if someone has configured it before the incident.

**Rules for the next computer.** Turn the result into something you can search with. Prefer what the program needs over what is easy to change. Figure 6.5 shows why. In our case a rule for the folder name, or for the web path together with the interval, would survive changes that defeat the hash. For the network, a rule could look like this.

```
alert http any any -> any any (msg:"COURSE CourseSim check-in";
  http_uri; content:"/check?n="; http_header; content:"CourseSim/2.0";
  sid:1000061; rev:1;)
```

Test it on ordinary traffic before you use it, as described in Chapter 3. Write in the comment which sample it comes from.

**Malware families and names.** Two samples that share code may have the same author, or one author may have copied from the other, or both may have bought the same kit. Suppliers also use different names for the same family. Write “similar to samples that supplier X calls Y, based on these functions” and not “this is Y”. From there to a person is a long way, as Chapter 4 explained.

### What the law says about the work

The most relevant offence in Sweden is **dataintrång**, brottsbalken chapter 4, section 9 c. It covers someone who without authority gains access to data, or alters, deletes, blocks or enters data. It also covers someone who seriously disrupts or hinders the use of data by similar means. Under section 10, attempt and preparation are punishable unless the completed offence would have been minor. The Budapest Convention, Article 6, asks states to criminalise certain dealings with programs made for such crimes, but it exempts work without criminal intent, such as authorised testing.

For an examiner this leads to four habits.

- **Have the assignment in writing.** It shows that you have authority to examine the material and for what purpose.
- **Do not use what you find.** A program may contain a password to the attacker’s server. To log in with it is to gain access to someone else’s system. Report it to the investigators.
- **Share samples only with those who need them,** in a protected archive, and record each transfer.
- **Remember personal data.** Samples and memory images can contain messages and passwords from victims. Chapter 14 describes the rules.

NIST SP 800-83 Revision 1 gives advice on malware incidents, and ISO/IEC 27037 on the handling of digital evidence. Neither decides whether evidence is admitted. In Sweden the court evaluates evidence freely.

### How to write it down

A reader should be able to repeat the work from the report alone. Include the hash of every file, the versions of tools, the description of the lab, the start and end time of every run in UTC, the settings that you changed and what you did *not* test.

| Instead of | Write |
| --- | --- |
| The file is malware. | The file creates a start-up entry, reads stored passwords and sends them to 203.0.113.40. We found no function that shows this to the user. |
| The program is harmless. | In two runs of ten minutes on Windows 11 we saw no files, registry changes or connections. |
| The malware stole the customer list. | The program can send files that end in .xlsx. The firewall log shows 14 MB outbound at 02:10. We cannot see the content. |
| VirusTotal says 45 of 70. | On 4 May, 45 of 70 engines in the service marked this hash value. Several engines share signatures, so the results are not independent. |

### Common confusions

- **“It has been analysed, so it ran here.”** The analysis was done in the lab. Whether the program ran on the suspect’s computer needs traces from that computer.
- **“High entropy means malware.”** It means compressed or encrypted data. Your holiday photos have high entropy.
- **“No traffic means no server.”** The program may have waited, failed or noticed the lab.
- **“The address in the program is the attacker’s.”** It is often a hacked website or a rented server, and may have a new user today.
- **“Static analysis is completely safe.”** It is much safer than running the file. But a preview, a script in an analysis tool or a wrong double-click can start it, and analysis programs have flaws as well. Read samples on an isolated machine even when you do not mean to run them.

### Check your knowledge

**Choose one answer.**

1.  Which statement can static analysis support on its own?\
    **A.** The program ran on the suspect’s computer\
    **B.** The program sent three files on 4 May\
    **C.** The program contains code that can send files to a server\
    **D.** The user knew what the program did and started it on purpose

2.  A sample does nothing in the sandbox. What is the best next step?\
    **A.** Look in the code for a condition, change the environment and run it again\
    **B.** Report that it is harmless\
    **C.** Give it access to the internet for a short time, so that it can reach its own server\
    **D.** Run it on an ordinary office computer

3.  Why can a memory image show text that is missing in the file?\
    **A.** Memory has higher entropy\
    **B.** The program must decode its strings in order to use them\
    **C.** Volatility decrypts the file\
    **D.** The operating system keeps a decrypted backup copy of every file

4.  What is the safest way to ask a public malware service about a sample from a case?\
    **A.** Upload the file under another name\
    **B.** Upload it, read the result and ask the service to delete it\
    **C.** Send the file by email to the service\
    **D.** Search for its hash value, if the lead investigator agrees

**Answer in your own words.**

5.  Why should the hash of a suspicious file be calculated where it was found, before it is moved?
6.  A Windows program imports only `LoadLibraryA`, `GetProcAddress` and `VirtualProtect`, and one section has an entropy of 7.8. What do you conclude, and what is your next step?
7.  In the worked example, version 2 has encoded strings but almost the same entropy as version 1. Explain why.
8.  A sandbox report shows no activity at all. Name three explanations and one test for each.
9.  A memory image contains the domain name that you could not find in the file. What does that show, and which two things do you still not know about the case computer?
10.  Your lab run shows contacts every ten seconds. The case firewall shows contacts from the suspect computer every ten seconds. Write one sentence that states what this supports and one that states what is missing.
11.  A colleague wants to upload the sample to a public service in order to save time. Give two reasons against and one alternative.

## Chapter 7. Threat intelligence, MISP, ATT&CK and honeypots

**Case.** A university imports an IP address from a threat report. Within an hour there are hundreds of alerts from ordinary research traffic. The report was correct. The address belongs to a hosting service used by thousands of organisations.

**After this chapter you can** turn an indicator into an assessment, grade a source and express uncertainty in agreed words, map observations to the current version of ATT&CK, and plan a honeypot that can be defended both technically and legally.

### From data to intelligence

A list of addresses is **data**. It becomes **cyber threat intelligence** when someone has assessed what it means, for whom and for how long. Ask four questions about every indicator: Where does it come from? How old is it? How specific is it? What would a false alarm cost?

Figure 7.1 follows the hosting case through the cycle.

![Five steps from direction to sharing with a feedback arrow, and an example of data, information and intelligence](images/fig-intel.png)

**Figure 7.1.** The intelligence cycle with the hosting case as an example.

The cycle begins with a decision that someone has to make. “Should we block this address tonight?” is a question that intelligence can answer. “Tell us about threats” is not. NIST SP 800-150 gives practical advice on sharing goals, sources and rules.

**Grade the source and the content separately.** Many police and military organisations use a two-part code, often called the Admiralty code. A letter from A to F says how reliable the *source* has been. A number from 1 to 6 says how credible the *information* is, judged by whether other sources confirm it.

| Source | Meaning | Information | Meaning |
| --- | --- | --- | --- |
| A | Completely reliable | 1 | Confirmed by other sources |
| B | Usually reliable | 2 | Probably true |
| C | Fairly reliable | 3 | Possibly true |
| D | Not usually reliable | 4 | Doubtful |
| E | Unreliable | 5 | Improbable |
| F | Cannot be judged | 6 | Cannot be judged |

The point is that the two can differ. A trusted partner can pass on a rumour (B4), and an unknown account can post something that three others confirm (F1). In the university case the report was B2, and it was still the wrong basis for blocking. Accuracy and usefulness are two different things.

**Words for probability.** “Likely” means different things to different readers. The American intelligence community therefore ties the words to intervals in Intelligence Community Directive 203, *Analytic Standards* (Office of the Director of National Intelligence, 2015). *Unlikely* is 20 to 45%, *roughly even chance* 45 to 55%, *likely* 55 to 80%, *very likely* 80 to 95% and *almost certain* 95 to 99%. Choose a scale, print it in the report and use no other words for probability.

**Probability is not confidence.** *Probability* says how likely the event is. *Confidence* says how good the basis for that assessment is: how many sources there are, how reliable and how independent. The two can differ. An event can be assessed as likely although the evidence is thin, and as roughly even although the evidence is rich. To keep readers from mixing them up, ICD 203 says that a degree of likelihood and a level of confidence should not stand in the same sentence. Write two: “The group is likely to return within a month. Our confidence in this assessment is low, because it rests on one source.”

### Indicators grow old

An address that was malicious in May may belong to a bakery in June. The makers of MISP proposed that each indicator should have a score that falls with time (Iklody et al., 2018). In simplified form,

score(*t*) = base score × max(0, 1 − (*t* / τ)<sup>1/δ</sup>), for *t* ≥ 0, τ > 0 and δ > 0,

where *t* is the age, τ the lifetime after which the score is zero, and δ controls the speed. **Worked example.** An address gets a base score of 80 and a lifetime of 30 days. With δ = 1 the score falls in a straight line and is 40 after 15 days. With δ = 0.5 it falls slowly at first and is still 60 after 15 days. A file hash is different, since a file does not change owner. It can identify an unchanged file for many years. Whether it is still worth an alarm depends on other things: whether the file was classified correctly in the first place, what your investigation is about and whether the file is still used in current attacks. The formula is not a law of nature. It forces you to decide, before the alarm rings, how long each kind of indicator is worth something.

### The Pyramid of Pain

![Diagram: The higher the level, the more it costs the attacker to change (Pyramid of Pain, after David J. Bianco)](images/chart-c2cd0265c0b88c96.png)

**Figure 7.2.** The Pyramid of Pain, redrawn after Bianco (2013).

Bianco (2013) introduced the Pyramid of Pain in a blog post and added the level for hash values the year after. It ranks indicators by the effort an adversary might spend to change them. [Summiting the Pyramid](https://ctid.mitre.org/projects/summiting-the-pyramid-v1/) (Center for Threat-Informed Defense, 2023) develops the idea further and uses it to score how hard a detection rule is to evade. The ranking is a rule of thumb. A rule on behaviour can hurt the attacker and still flood your analysts with false alarms. Judge both.

Consider one example per level. A blocked hash is bypassed by changing one byte. A blocked address costs the attacker a few minutes and a new server. A blocked domain costs a registration and some waiting. If you detect a *tool*, the attacker must find or write another. If you detect the *habit*, for example that archives are always created in the same way before they are sent, the attacker must change how they work. The effort for *you* rises in the same order, and so does the number of false alarms.

### MITRE ATT&CK

[ATT&CK](https://attack.mitre.org/) is a catalogue of observed behaviour.

- A **tactic** is the goal, such as Persistence.
- A **technique** is the method, such as Scheduled Task/Job (T1053).
- A **sub-technique** is a more specific method, such as Scheduled Task (T1053.005).

| Record | Technique it can support |
| --- | --- |
| Email with a link to a copied login page | T1566 Phishing |
| Login with a real but stolen account | T1078 Valid Accounts |
| Remote desktop session between internal hosts | T1021 Remote Services |
| Encoded command in a script tool | T1059 Command and Scripting Interpreter |
| Collected files packed into an archive | T1560 Archive Collected Data |

Map what you have observed, not what usually comes next. Compare your detection rules with techniques seen in real cases to find gaps. A technique that was used against you and has no rule comes first.

**Use the right version.** ATT&CK changes at least twice a year, and the numbers of tactics, techniques and sub-techniques change with it. Technique numbers in this book and its figures follow ATT&CK for Enterprise version 20, released in October 2026. That release has 15 tactics, 227 techniques and 479 sub-techniques. An update in December 2026, version 20.2, added software, a group and campaigns. In version 19 the well-known tactic *Defense Evasion* was divided into two, *Stealth* and *Defense Impairment*. Version 20 added techniques for attacks on AI systems, such as Indirect Prompt Injection (T1698), which you will meet in Chapter 12. A report from 2024 and one from 2026 may therefore describe the same behaviour with different names. Write the version next to the first technique number in every report.

**Three mistakes to avoid in mapping.**

1.  *Mapping the tool instead of the behaviour.* PowerShell in a log does not mean T1059. What it did there decides.
2.  *Mapping the assumption.* If you saw a login with a valid account, T1078 is supported. How the password was obtained is still unknown.
3.  *Colouring the matrix.* A green cell often means “we have one rule for one variant”. It does not mean that the technique is covered.

### MISP: sharing with care

MISP collects, links and shares threat information. An **event** describes a case. **Attributes** hold the details, and their type must be right: a domain stored as an IP address will be ignored or misused by other tools.

| Setting | Question it answers |
| --- | --- |
| Distribution | Who can receive the event? |
| Published or not | Is it ready to be sent? |
| Flag for intrusion detection | Is this attribute specific enough for automatic alerts? |
| Tag, for example TLP | How may the reader handle it? |

The **Traffic Light Protocol** has four levels. RED is for the named recipients only. AMBER may be shared on a need-to-know basis within the organisation and its clients, and AMBER+STRICT only within the organisation. GREEN may be shared in the community. CLEAR has no limit. A tag is an instruction to people. It does not technically stop anyone.

**Correlation** links events that share an attribute. The value of a link depends on how rare the attribute is. A shared file hash is strong. A shared public DNS server means almost nothing.

**Common languages.** MISP has its own format, and Wagner et al. (2016) describe the design. To exchange information with other systems, two standards from OASIS are common. **STIX 2.1** describes *what*: objects such as Indicator, Malware, Threat Actor and Attack Pattern, with relationships between them. **TAXII 2.1** describes *how* the objects are transferred. A STIX indicator can carry a pattern, a period of validity and a level of confidence, which are exactly the things missing from a bare list of addresses. The current version of the Traffic Light Protocol is TLP 2.0, published by FIRST in 2022.

### Threat hunting

Hunting starts without an alarm. You form a hypothesis and test it.

**Worked example.** Hypothesis: newly enrolled laptops contact an update service that was closed last year. Define the group of laptops and the closing date. Compare inventory, DNS and connection logs. Exclude approved tests. If all contacts come from a test, the hypothesis fails, and that is a useful result. If one laptop continues afterwards, examine its process.

Write down in advance what would prove you wrong. Otherwise a hunt easily becomes a search for confirmation.

**Where hypotheses come from.** There are three good sources: an intelligence report (“group X uses this service for remote control”), a weakness you know of (“we have no logs from the lab network”) and an anomaly in your own data (“this server has begun to speak to the internet at night”). Write the hypothesis so that it names a population, a behaviour, a period and a data source. Then others can repeat the hunt next year and compare.

A hunt that finds something once should become a rule. Otherwise you will need a person to find the same thing again.

### Honeypots

A honeypot is a system without real users, set up to be attacked and observed. Franco et al. (2021) survey the types in use, with special attention to connected devices.

| Type | Offers | Risk |
| --- | --- | --- |
| Low interaction, such as Cowrie in its default mode or Dionaea | Simulated services, basic logs | Low, but easy to recognise |
| High interaction | A real system | High: it can be used against others |

Because no one has a reason to log in, almost every contact is of interest. It may still be a search engine or a researcher. Visitors’ addresses can be personal data, so a legal basis, a purpose and a storage period are needed.

Figure 7.3 shows the smallest set-up that is safe.

![Visitor, firewall, honeypot and log host in a row, with the path to the real network blocked](images/fig-honeypot.png)

**Figure 7.3.** A minimal set-up. The most important arrow is the one that is blocked.

Smaller decoys work on the same principle. A *honeytoken* is a false object, such as a password in a file, an account that nobody uses or a document with a tracking link. Any use of it is an alarm with very few false positives. This is a good answer to the base-rate problem from Chapter 3: in a place where nothing harmless should happen, almost every event is worth looking at.

**When is an IP address personal data?** The EU Court of Justice dealt with this in *Breyer* (C-582/14, 2016). A dynamic address can be personal data for a website owner who has legal means to have the user identified with help from the internet provider. In *EDPS v SRB* (C-413/23 P, 4 September 2025) the Court confirmed that the answer depends on who holds the data: information can be personal data for the party who can identify the person, and not for a recipient who reasonably cannot. For a honeypot in an organisation that may report to the police, the safe starting point is to treat the addresses as personal data. Recital 49 of the GDPR recognises network security as a legitimate interest, which makes the processing possible. It does not remove the duty to limit and document it.

There is a difference between **observing** someone who breaks in on their own initiative and **inducing** someone to commit a crime they would not have committed. In Sweden the Supreme Court dismissed a charge because of police provocation in [NJA 2007 s. 1037](https://lagen.nu/dom/nja/2007s1037). That case concerned police action, but it shows why a passive decoy is easier to defend than an invitation.

### Check your knowledge

**Choose one answer.**

1.  A report from a reliable source describes something that nobody else has confirmed. What does the Admiralty code do?\
    **A.** It gives one grade for both\
    **B.** It replaces the evidence\
    **C.** It decides who may read the report and for how long\
    **D.** It grades the source and the information separately

2.  Which indicator is normally hardest for an attacker to change?\
    **A.** The way the attack is carried out\
    **B.** A hash value\
    **C.** An IP address\
    **D.** A domain name registered for the attack

3.  What does TLP decide?\
    **A.** How serious a threat is\
    **B.** How long an indicator is valid\
    **C.** How far the information may be shared\
    **D.** Which law applies to the information

4.  Someone connects to a honeypot that has no real users. What may you conclude?\
    **A.** The visitor is a criminal\
    **B.** The contact has no ordinary business reason and deserves a closer look\
    **C.** The visitor chose this organisation in particular and will come back\
    **D.** The visitor knew that it was a honeypot

**Answer in your own words.**

5.  A feed contains an address that was last seen two years ago. What do you check before you block it?
6.  You receive a report marked TLP:AMBER. A colleague at another company asks for it. What do you do?
7.  A hunt finds nothing. How can that still be a useful result?
8.  A report from a well-known vendor says that a domain “may be linked” to a group. How would you grade it with the Admiralty code, and what would change the grade?
9.  An address gets the base score 90 and a lifetime of 60 days with δ = 1. What is its score after 20 days?
10.  A colleague marks “Persistence” as covered in the ATT&CK matrix because there is a rule for new scheduled tasks. What is your comment?

## Chapter 8. Incident response and logs

**Case.** The help desk reports a failure at 08:15. A central system shows a warning at 08:13. Did the warning come first? That depends on two clocks, their time zones and what each timestamp measures.

**After this chapter you can** place an incident in the current NIST and ISO guidance, build a timeline that is honest about uncertainty, choose the right event types in a log, protect logs from an intruder, and calculate the reporting deadlines in the EU and Sweden.

### The response lifecycle

![Diagram: New findings during containment send the team back to analysis (NIST SP 800-61 Rev. 2 sequence, as used in this book)](images/chart-0cc61a0f51c41c5b.png)

**Figure 8.1.** The response lifecycle used in this book.

| Phase | Typical work |
| --- | --- |
| Preparation | Contact list, tools, training, backups, logging switched on |
| Detection and analysis | Is the alert real? Which systems are affected? |
| Containment, eradication, recovery | Isolate, remove the cause, restore trusted service |
| Post-incident activity | What did we learn, and what do we change? |

This sequence comes from NIST SP 800-61 Revision 2. [Revision 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) replaced it in 2025. It places response within wider risk management and uses the functions of the Cybersecurity Framework: Govern, Identify, Protect, Detect, Respond and Recover. Name the revision you use.

**What changed in 2025.** In the older model, response was a circle that began when something happened. In Revision 3, response is a part of the organisation’s normal risk management. Preparation belongs to Govern, Identify and Protect. The incident itself is handled under Detect, Respond and Recover. Lessons learned are fed back all the time, not only at the end. The four phases from Revision 2 are still useful in the classroom and in many plans. In a new policy, refer to Revision 3.

ISO/IEC 27035-1:2023 describes the same work as an international standard in five phases: plan and prepare, detect and report, assess and decide, respond, and learn lessons. The third phase deserves attention. Someone must *decide* that an event is an incident. The time of that decision starts legal clocks, so it should be written down with name, time and reason.

### Contain without destroying

Isolating a computer from the network stops spread. Leaving the power on preserves memory, which can hold keys, processes and connections. In some cases safety or continued encryption makes it right to switch off. Record the decision, the time and the reason.

**Worked example: a hijacked mailbox.**

1.  Confirm the alarm and find which accounts are affected.
2.  End all sessions and lock the account.
3.  Remove what the intruder added, such as forwarding rules and extra login methods.
4.  Restore normal access with multi-factor authentication.
5.  Review the routine and update it.

If step 3 comes before step 2, the intruder can simply create the rule again.

**Dwell time** is the time from intrusion to detection. An intrusion on 4 May that is detected on 25 May gives 21 days, whenever it is contained. The oldest log entry is not always the start. It may only be the oldest entry you still have.

How long intruders remain undetected has been measured for many years (Figure 8.2).

![Bar chart of median dwell time from 416 days in 2011 to 10 days in 2023 and 14 days in 2025](images/fig-dwell.png)

**Figure 8.2.** Median time from intrusion to detection, 2011 to 2025. Source: Mandiant, M-Trends 2024 and M-Trends 2026. The figures come from Mandiant’s own investigations and do not describe all intrusions.

**Read the falling curve with care.** A shorter median does not on its own show that organisations have become better at detection. Better monitoring is one possible reason. Others are a different mix of incidents, attackers who behave differently, and changes in who reports and how. Ransomware is the clearest example: the group announces itself, so the intrusion is “detected” when the note appears on the screen. In 2025 the attacker’s own message was how 14% of the organisations found out. In 52% of the cases they found the intrusion themselves. A median also hides the tail. Half of the cases lasted longer than 14 days, and espionage cases had a median of 122 days. Read the figure together with the spread of the durations and a description of the sample. If your logs are kept for 90 days, a normal espionage case is older than your evidence.

### Working with logs

| Step | Purpose |
| --- | --- |
| Collect | Bring the logs to one protected place |
| Parse | Split lines into fields such as time, user and address |
| Normalise | Convert to a common format, above all UTC |
| Resolve | Translate IDs to names, but keep the original value |
| Aggregate | Group similar entries |
| Correlate | Link entries through time, user, address or file |

A **SIEM** does much of this automatically and raises an alarm when a combination looks suspicious. It can only combine what is collected.

Each log answers a different question. DNS logs show which names were looked up. DHCP and NAT logs link addresses to devices. Proxy logs show web visits. Security logs show logins. Process logs show what ran.

**Which events answer which question?** In Windows, a small number of event types answers most questions in an intrusion.

| Event ID | Meaning | Use in an investigation |
| --- | --- | --- |
| 4624, 4625 | Successful and failed login | Look at the logon type: 2 is at the keyboard, 3 is over the network, 10 is remote desktop |
| 4672 | Special privileges given to a new login | Shows when an administrator account was used |
| 4688 | A process was created | Shows what was run, if auditing is on |
| 4698 | A scheduled task was created | Common way to stay in the system |
| 4720, 4732 | Account created, member added to a local group | New accounts that nobody ordered |
| 7045 (System log) | A service was installed | Common in lateral movement |
| 1102 | The security log was cleared | Ask who, why and whether a copy exists elsewhere |

**Syslog and its gaps.** Many network devices and Linux systems send logs with syslog. The older format, still common, has a timestamp such as `Oct 11 22:14:15`. It lacks both year and time zone. The newer format in [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424) uses full timestamps with an offset, such as `2026-10-11T22:14:15.003Z`. Classic syslog is also sent over UDP, so messages can be lost without anyone noticing, and anyone on the network can send false ones. If you see the older format in a case, write down how you determined the year and the time zone.

**Protect the logs from the intruder.** An administrator account can delete local logs, and the intruder often has such an account. Three measures help. Send the logs at once to another system that uses other accounts. Store them so that they can be added to but not changed. And link the entries with hash values, so that each entry contains the hash of the one before. If someone removes a line in the middle, every later value is wrong. Authorities in several countries published joint advice on [event logging and threat detection](https://cisa.gov/resources-tools/resources/best-practices-event-logging-and-threat-detection) in 2024.

### Time

UTC is local time minus the offset. 09:20 at UTC+2 is 07:20 UTC. 01:10 at UTC+2 is 23:10 UTC the day before. Check the date, daylight saving time and clock error before you sort.

- Keep the original time, offset and source next to the converted value.
- If the clock was four minutes fast, write the correction and how you know.
- If two events could overlap because of clock uncertainty, say that their order is unresolved.
- A collector may store the time of arrival, not the time of the event.

A neatly sorted table does not make the clocks more accurate.

### Order without clocks, and clocks without order

A distributed system has no single “now” (Lamport, 1978). What we can know for certain is *causal* order: a message must be sent before it is received, and events in one and the same log come in the order in which they were written. Use this. If the mail server logs that it received a message, the sender’s computer must have sent it earlier, whatever its clock says. Such pairs are anchors, and they can reveal a wrong clock. Vanini et al. (2024) develop this idea of *time anchors* into a method for testing timestamps in digital forensics.

For everything else, give each event an interval instead of a point. The interval is the corrected time plus and minus the uncertainty.

Figure 8.3 shows three events with intervals.

![Three events on a time axis with uncertainty bars, where the bars of B and C overlap](images/fig-clock.png)

**Figure 8.3.** Three events with different clock quality.

The rule is simple. If the intervals do not overlap, the order is established. If they overlap, the order is unresolved, and a list that puts one above the other says more than you know. Mark such rows in the timeline, for example with the same letter in a separate column.

### Useful commands

```
grep -c "Failed password" auth.log
grep "Failed password" auth.log | grep -oE "from [0-9.]+" | sort | uniq -c | sort -rn
grep "Accepted" auth.log
```

The first command counts failed logins. The second lists the sources with most failures. The third shows successful logins, which is where you look next. Hundreds of failures followed by one success from the same address deserve attention.

**Impossible travel** means that one account logs in from two places too quickly for one person. A VPN can explain it, so check the user, the device and the login method.

### The duty to report

The [NIS2 Directive](https://eur-lex.europa.eu/eli/dir/2022/2555/oj) sets reporting rules for organisations in important sectors. Sweden applies it through the [Cybersecurity Act (2025:1506)](https://data.riksdagen.se/dokument/sfs-2025-1506.text), in force since 15 January 2026. The table concerns significant incidents at covered organisations. Check sector-specific rules before calculating a deadline.

| Report | Latest time |
| --- | --- |
| Early warning | 24 hours after the organisation became aware |
| Incident notification | 72 hours after it became aware (24 hours for trust service providers) |
| Final report | One month after the notification |

If the incident is still going on after a month, a progress report is sent first. The times are outer limits: the report must be made as soon as possible. A breach of personal data can also require a notification under the GDPR. The two duties are separate and can apply to the same incident.

**Personal data breaches.** Under Article 33 of the GDPR, a controller must notify the competent supervisory authority without undue delay and, where feasible, within 72 hours after becoming aware of the breach. The duty does not apply if the breach is unlikely to result in a risk to the rights and freedoms of individuals. If the notification comes later than 72 hours, it must give the reasons for the delay. A processor must notify the controller without undue delay. Article 34 adds a duty to inform the individuals when the risk to them is likely to be high.

Figure 8.4 puts the deadlines on one time axis.

![Timeline with the reporting deadlines in NIS2, GDPR Article 33 and the Cyber Resilience Act](images/fig-reporting.png)

**Figure 8.4.** Deadlines in three EU acts. The clocks start when the organisation becomes *aware*, not when the intrusion began.

**In Sweden.** Reports under the Cybersecurity Act go to the National Cyber Security Centre (NCSC) through CERT-SE. The details are in the regulation [MCFFS 2026:8](https://www.mcf.se/contentassets/bf5f875837754fecaf5627012e1762ce/mcffs-2026-8.pdf), which has applied since 1 July 2026. An incident is significant if it has caused or can cause serious disruption to the service or financial loss for the organisation, or if it has affected or can affect others by causing considerable damage (Chapter 2, Section 5). Failing to report counts as a serious breach. For essential operators the sanction fee can reach two per cent of global turnover or the equivalent of EUR 10 million, whichever is higher.

**Two more regimes.** Since 11 September 2026, *manufacturers* of products with digital elements have reported under Article 14 of the [Cyber Resilience Act](https://eur-lex.europa.eu/eli/reg/2024/2847/oj) through a single platform run by ENISA. The Act separates two events that are easy to mix up.

| Event | Early warning | Notification | Final report |
| --- | --- | --- | --- |
| Actively exploited vulnerability in the product | 24 hours after awareness | 72 hours after awareness | At the latest 14 days after a corrective or mitigating measure is available |
| Severe incident that affects the security of the product | 24 hours after awareness | 72 hours after awareness | Within one month after the 72-hour notification |

The first final report is tied to the *measure*, which can be an update but also another way to reduce the risk. If no measure exists, those 14 days have not begun. *Financial* organisations follow DORA, Regulation (EU) 2022/2554, whose first notification can be due within hours.

**The law is moving.** The European Commission has proposed changes to the GDPR rules on breach notification as part of its “digital omnibus”, including a higher threshold and a longer deadline. The Council adopted its position in October 2026, but negotiations with the Parliament had not begun when this edition was completed. Until a change is adopted and applies, 72 hours is the rule. Check the status before you teach or use this section.

**Worked example.** A hospital’s help desk sees strange logins on Friday at 16:00. At 18:30 the security team confirms an intrusion that affects patient bookings. At 20:00 it finds that personal data were copied. When does each clock start? For the Cybersecurity Act, a careful answer is 18:30, when the organisation knew that there was a significant incident, so the early warning is due on Saturday at 18:30 at the latest. For the GDPR the 72 hours run from 20:00 and end on Monday at 20:00. Someone may argue that the clock began at 16:00. This is why you write down who knew what, and when. A weekend does not stop the clock.

### Check your knowledge

**Choose one answer.**

1.  Which time should you use when a log line has both an event time and an arrival time?\
    **A.** The arrival time, because the collector has the better clock\
    **B.** The event time, with the arrival time kept beside it\
    **C.** The average of the two\
    **D.** The one that fits the theory

2.  A router log shows `Oct 11 22:14:15`. What is missing?\
    **A.** The year and the time zone\
    **B.** The seconds\
    **C.** The month, which is only given in letters\
    **D.** The day

3.  Two events have overlapping uncertainty intervals. What does the timeline say about their order?\
    **A.** The first in the file came first\
    **B.** They happened at the same time, as far as anyone can know\
    **C.** The order is not resolved\
    **D.** The later one is wrong

4.  Why should logs be sent at once to another system?\
    **A.** To save disk space\
    **B.** To make them easier to read\
    **C.** So that every line gets a new and more accurate time stamp from the central clock\
    **D.** So that an intruder with local rights cannot delete all copies

**Answer in your own words.**

5.  Convert 00:40 on 3 March at UTC+1 to UTC.
6.  A log collector stores the time of arrival, and the network was down for an hour. What can go wrong in the timeline?
7.  The first suspicious entry is from 1 June, and the log is kept for 30 days. What can you say about when the intrusion began?
8.  Event A is dated 10:00:04 with an uncertainty of 3 seconds. Event B is dated 10:00:09 with an uncertainty of 1 second. Can you say which came first? What if the uncertainty of A is 5 seconds?
9.  A router log contains `Jan 2 00:13:55` and nothing more. What two things must you find out before you can place the event in a timeline?
10.  An organisation becomes aware of a significant incident on Thursday at 11:00 and sends its incident notification on Saturday at 15:00. Which report should have come before, and when is the final report due?

## Chapter 9. Encryption, Tor and tracing

**Case.** A capture shows an encrypted transfer to an outside service. Management asks for the subject line of the message. The network cannot answer. Which source can?

**After this chapter you can** explain how two strangers agree on a secret key, say what an observer can still see in modern encrypted traffic, describe what Tor protects against and what it does not, and follow a cryptocurrency payment without claiming too much.

### Three goals, three tools

| Goal | Question | Tool |
| --- | --- | --- |
| Confidentiality | Who can read it? | Encryption |
| Integrity | Has it changed? | Hash value, signature |
| Authentication | Who does it come from? | Digital signature, certificate |

**Symmetric encryption** uses one shared key. It is fast, but the key must be exchanged safely. **Asymmetric encryption** uses a key pair. If Sara wants only Ali to read a message, she encrypts it with Ali’s public key. If she wants to show that it comes from her, she signs it with her own private key. Real systems combine the two: asymmetric methods agree on a key, and symmetric encryption protects the data.

**Hashing** is not encryption. It has no key and cannot be reversed. A hash stored beside a file can be replaced together with it. A **digital signature** checked against a trusted public key also shows origin. Even a valid signature does not prove that the content is true or that the named person pressed the button.

**The system is public, the key is secret.** Auguste Kerckhoffs wrote in 1883 that a cipher should be safe even if the enemy knows how it works. Only the key must be secret. The principle is useful for an investigator. When someone claims that their method is safe because nobody knows it, or that a tool can “break AES”, ask how. In practice encryption is seldom broken by mathematics. Investigators succeed because keys, passwords or decrypted copies exist somewhere else.

**Steganography** hides that a message exists, for example inside an image. Encryption hides the content but not its existence.

### How two strangers agree on a key

Diffie and Hellman (1976) published the solution, which is called Diffie-Hellman key agreement, and NIST SP 800-56A Revision 3 (2018) describes how it is used today. The method can be followed with small numbers.

1.  Sara and Ali agree openly on a prime number, 23, and a base, 5.
2.  Sara chooses a secret number, 6, and sends 5<sup>6</sup> mod 23 = 8.
3.  Ali chooses a secret number, 15, and sends 5<sup>15</sup> mod 23 = 19.
4.  Sara calculates 19<sup>6</sup> mod 23 = 2. Ali calculates 8<sup>15</sup> mod 23 = 2.

Both now have the number 2, which was never sent. Someone who listened has 23, 5, 8 and 19. With numbers this small they can try every possibility. With the sizes used in real life they cannot, as far as anyone knows. The method does not show *who* is at the other end, however. An attacker in the middle could make one agreement with each of them. That is why TLS also uses certificates and signatures.

### Quantum computers and recordings made today

A large quantum computer would break both this key agreement and RSA. No such machine is known to exist. The risk is already relevant for evidence and secrets with a long life, because traffic can be recorded now and decrypted later. This is called *harvest now, decrypt later*. NIST published the first three standards for quantum-safe methods in August 2024: FIPS 203 for key agreement and FIPS 204 and 205 for signatures. According to NIST IR 8547, RSA and elliptic-curve methods will be deprecated after 2030 and disallowed after 2035. Many browsers already combine an ordinary method with a quantum-safe one. For the network investigator the change is visible: the first message from the client grows and may no longer fit in one packet. An older sensor that reads only the first packet can then miss the server name.

### What is still visible in TLS 1.3 and QUIC

In a full TLS 1.2 handshake that uses certificates, a sensor on the path can normally read the server’s certificate. In [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846) the certificate is encrypted when it is sent. In both versions it may also be missing altogether. A client that resumes an earlier session, or that shares a key with the server in advance, can connect without any certificate being sent. What you can learn therefore depends on the version, on how the two sides authenticated and on whether your capture includes the *first* session. The current text of the standard is RFC 9846 from July 2026, which replaced RFC 8446. The protocol still has the version number 1.3. Figure 9.1 compares the two handshakes.

![Two ladder diagrams, TLS 1.2 and TLS 1.3, where the messages after the server’s first reply are encrypted only in TLS 1.3](images/fig-tls.png)

**Figure 9.1.** A full handshake with a certificate in TLS 1.2 and TLS 1.3, simplified. Resumed sessions are shorter and send no certificate. In TLS 1.3 the key shares are already in the first two messages, so encryption can start earlier.

| Element | TLS 1.2 | TLS 1.3 | QUIC with TLS 1.3 |
| --- | --- | --- | --- |
| IP addresses and ports | Visible | Visible | Visible, usually UDP 443 |
| Server name (SNI) | Visible | Visible unless ECH is used | Often visible in Initial packets unless ECH is used |
| Certificate, if one is sent | Visible in a full handshake | Encrypted | Encrypted |
| Packet sizes and timing | Visible | Visible | Visible |
| Content | Encrypted | Encrypted | Encrypted |

**Encrypted Client Hello (ECH)** can conceal the inner server name. It became a standard in March 2026 ([RFC 9849](https://www.rfc-editor.org/rfc/rfc9849)). The client sends an outer message with a public name, often that of the hosting company, and an encrypted inner message with the real one. The key comes from the DNS, so ECH protects little if the DNS query itself can be read. Some clients also send a false ECH field to all servers, called GREASE. The presence of the field therefore does not show that something was hidden. Never write “the user visited” followed by the outer name. The observation is only that the client contacted a service behind that provider.

**Two sources for a name.** A name can reach the sensor in the DNS or in the TLS handshake, and the two mean different things. A visible DNS query establishes that a name was *looked up*. Browsers look up names in advance, mail programs and security tools look them up for other reasons, and the answer may come from a cache so that no query is seen at all. A server name in a handshake shows that a client *started a connection* and asked for that name. Neither shows that a person visited the website. **DNS over HTTPS (DoH)** carries DNS messages over HTTPS (RFC 8484). A local sensor may see the resolver address and timing while the query name remains hidden. The resolver still processes the query.

For your own test traffic, a browser can write its session keys to a file named in the variable `SSLKEYLOGFILE`, and Wireshark can then decrypt the capture. This works because you control the endpoint. You cannot do the same with recorded traffic from someone else.

**Perfect Forward Secrecy** means that each session has temporary keys that are thrown away. If the server’s long-term key is taken later, old recordings still cannot be read.

**Fingerprints of the client.** The first message lists versions, cipher suites and extensions. Different programs choose differently, so the list can be turned into a short fingerprint. JA3 was the first popular method. It became less useful when browsers began to send their extensions in random order. JA4 sorts the lists first and avoids that problem. Anderson and McGrew (2017) showed that such handshake data together with other features can help to separate malware from ordinary traffic, but also that the labels used for training contain errors and that the traffic changes over time. A fingerprint identifies a *library with certain settings*. Thousands of harmless programs can share it, and an attacker can imitate a browser. Treat it as you would treat a common shoe model.

**QUIC needs one extra remark.** The first QUIC packets are encrypted, but with a key that anyone can derive from the packet itself (RFC 9001). They are protected against accidental change, not against readers. That is why a sensor that understands QUIC can often read the server name.

### End-to-end encryption

With end-to-end encryption only the communicating devices can read the content. A provider may still hold account details, times and contacts. The content may exist on a phone, on a linked computer or in a backup that is not encrypted. Choose the source by the question: a network log can show **when**, while a device may show **what**.

**What the police reports say.** Europol’s IOCTA 2026 describes end-to-end encryption, short storage times and missing logs as causes of blind spots, and notes that data has often disappeared when a request arrives. A technical answer to this is seldom to break the encryption. More often it is to ask earlier, and to ask for the right thing: account data, times and preserved copies. The legal answers, such as secret data reading, are discussed in Chapter 14.

### Tor

Tor sends traffic through three relays with layered encryption.

![Diagram: No single relay knows both who you are and where you go (What each Tor relay can observe)](images/chart-9da9914d25aef692.png)

**Figure 9.2.** What each Tor relay can observe.

The exit relay sees the site and, for plain HTTP, the content. With HTTPS it sees only where the encrypted traffic goes. Someone who can watch both ends may compare timing. The user can also reveal their own identity by logging in or through browser settings.

**The limit is part of the design.** Tor does not protect against someone who can watch both ends. Karunanayake et al. (2021) survey the known attacks. The system was built for speed that suits web browsing, and therefore the timing remains. A comparison of the two ends is a statistical argument. Its strength depends on how long you observe and on how many other users were active at the same time. If 300 people at a university used Tor in the same minute, the match must single out one of them, not only fit one of them.

**Website fingerprinting** needs only one end. The observer compares the size and order of packets with those of known pages. Sirinam et al. (2018) reached more than 98% accuracy against Tor without defences in a closed test. Such results depend on assumptions about the browser, the user’s habits and how fresh the training data is. When Cherubin et al. (2022) used genuine Tor traffic, accuracy was above 95% for five monitored sites and fell below 80% for 25. A real observer must also handle millions of pages outside the list. The base rate from Chapter 3 applies here too.

**Onion services** stay inside the network, so there is no exit relay. The server chooses introduction points and publishes a signed description. The client fetches it, chooses a rendezvous point and sends the invitation through an introduction point. They meet at the rendezvous point without learning each other’s address.

**I2P** is a separate, decentralised network with the same aim. Using Tor or I2P is legal in Sweden and proves nothing about intent.

### Following cryptocurrency

A public blockchain shows transfers between addresses. An address is a pseudonym. Figure 9.3 shows one transaction in the model that Bitcoin uses.

![A transaction with two inputs and two outputs, and one output that is later paid to an exchange](images/fig-bitcoin.png)

**Figure 9.3.** One transaction and two inferences. Both are probable, not certain.

**Read the example.** Addresses A and B contribute 0.6 and 0.5. The shop receives 1.0. The remainder, minus a fee, goes to the new address C. In Bitcoin an earlier payment must be spent in full, so change is normal. Meiklejohn et al. (2016) used these two observations, common inputs and change addresses, to group large numbers of addresses. They then paid services themselves to learn which groups belonged to whom. The weak point is the second rule, which Möser and Narayanan (2022) study in detail. If the analyst takes the wrong output for change, a stranger’s addresses become part of the suspect’s wallet, and every later step inherits the error.

- **Common inputs.** Two addresses that pay in the same transaction are probably controlled by the same party, since each input must be signed. Joint transactions made for privacy are an exception.
- **Mixers** combine payments from many people to hide the trail.
- **Exchanges** that must identify customers can link a deposit address to a person. This is often where a legal request gives a result.
- **Labels** from commercial tools are claims by the supplier. Ask for the basis and date.

An address at an exchange may hold money for thousands of customers. Do not treat it as one person.

**What the figures say, and what they cannot say.** Chainalysis (2026) estimates that illicit addresses received at least USD 154 billion in 2025. This was less than one per cent of the transaction volume that the company could attribute. Stablecoins, whose value follows an ordinary currency, made up 84% of the *identified illicit* volume. The figure does not say that 84% of stablecoin payments are illicit. The company calls the total a lower bound, since it includes only addresses that have been identified so far. Its estimate for 2024 was USD 40.9 billion when it was first published and USD 57.2 billion a year later. When you compare years, compare figures published at the same time after each year.

**Law that helps the investigator.** Regulation (EU) 2023/1113, often called the travel rule, has applied since 30 December 2024. Providers of crypto-asset services must send information about payer and payee with each transfer and must give it to the competent authorities on request. A transfer between two private wallets is outside the rule. Stablecoins have another property of interest: the issuer can often freeze them at an address. A quick request to the issuer can therefore be more useful than a perfect graph a month later.

**Write the finding in three layers.** *Observed*: transaction, amount, block time. *Inferred*: same controller, with the rule that was used. *Supplied by others*: the label “exchange X” from supplier Y on this date. If the court rejects the third layer, the first still stands.

### Did the browser use HTTP/3?

A browser offers several application protocols through **Application-Layer Protocol Negotiation (ALPN)**. A visible offer of h3 tells you what the client proposed. The server’s choice is carried in the encrypted part of the TLS 1.3 handshake. Even a burst of UDP traffic to port 443 leaves the application uncertain.

For a controlled test, compare the offer with the protocol recorded by the browser for that particular request. A browser can try QUIC and then retrieve the page over TCP. Match the request to the successful connection before labelling the flow. See RFCs 9000 and 9001.

### Check your knowledge

**Choose one answer.**

1.  What can a network observer normally still see in TLS 1.3 without ECH?\
    **A.** The web page\
    **B.** The name of the server in the first message\
    **C.** The password\
    **D.** The certificate that the server sends, in clear text

2.  Tor carries traffic through three relays. Who knows both the user’s address and the destination?\
    **A.** The first relay\
    **B.** The last relay\
    **C.** No single relay in normal use\
    **D.** All three, because they share one key

3.  What does an entry in a public blockchain show?\
    **A.** The name of the payer\
    **B.** That a crime took place\
    **C.** Which country the payer was in at the time of the payment\
    **D.** A transfer between addresses at a certain point in the chain

4.  A company turns on DNS over HTTPS to an outside provider. What happens to the queries?\
    **A.** They are hidden from the local network and visible to the provider\
    **B.** They disappear from the internet\
    **C.** They become visible to everyone\
    **D.** They are stored on the client only and never leave the computer

**Answer in your own words.**

5.  Why is a hash value sent in the same email as the file weak protection?
6.  A company turns on DNS over HTTPS. Who can no longer see the queries, and who still can?
7.  An image file is much larger than similar images. Which technique from this chapter could explain it, and what else could?
8.  Two addresses are inputs in one transaction. What do you conclude, and with what reservation?
9.  In the key agreement with 23 and 5, Sara chooses 4 and Ali chooses 3. Which numbers are sent, and what is the shared number?
10.  A sensor sees the server name `cloud-provider.example` in a message with an ECH field. What may you write in the report?
11.  Why does the change address in the bitcoin example need more caution than the common inputs?

## Chapter 10. Machine learning on encrypted traffic

**Case.** A supplier offers a product that “recognises threats in encrypted traffic with 99% accuracy”. Your manager asks whether the result can be used in an investigation. What do you ask the supplier?

**After this chapter you can** explain what it means for a model to generalise, reveal leakage in a test, put an interval around a reported accuracy, and write down what a classifier may and may not be used for.

### What a model can still use

Encryption hides content but not shape. Common features are:

- packet sizes and their order
- time between packets
- direction, in or out
- bursts and pauses
- total bytes and duration
- handshake details, such as offered cipher suites

Rezaei and Liu (2019) and Alwhbi et al. (2024) survey how such features are used. A model does not read the message. It learns that certain shapes often go with a certain label. Website fingerprinting uses the same idea: Rimmer et al. (2018) and Sirinam et al. (2018, *Deep Fingerprinting*) showed that visited pages can sometimes be recognised even through Tor, under test conditions.

Some features describe **behaviour**, such as regular contact. Others are **artefacts** of the capture, such as an address range or a time to live value that happened to differ between the good and bad traffic. A model cannot tell you which kind it used. You must find out.

Figure 10.1 shows how different three ordinary activities look from the outside.

![Bytes per packet for a web page, a video call and typing over SSH, with sent data up and received data down](images/fig-shapes.png)

**Figure 10.1.** Three activities as an outside observer sees them. The packets are simulated, but the patterns are typical.

### What it means to learn

A classifier is a function with adjustable parts. Training adjusts them until the errors on known examples are few. What we want is something else: few errors on examples *nobody has seen*. The difference between the two is called the generalisation gap. A model with many adjustable parts can learn its training examples by heart, noise included. This is overfitting.

Many of the usual ways to evaluate a model assume that the examples are independent and come from one distribution that does not change. There are branches of machine learning that do without one or both assumptions, but the common random split is not among them. Network traffic often breaks both. Flows are grouped by user, device, session and time. Flows from one session resemble each other, so 40 flows from one computer are not 40 independent examples. And the network changes. New versions of browsers, new protocols and new services move the distribution. This is called *distribution shift*. The model does not notice it. It goes on giving confident answers. Choose the test so that it resembles the intended use: new sessions if the model will meet new sessions, later weeks if it will be used later, other networks if it will be moved.

Chapter 3 mentioned the reasons why anomaly detection so often disappoints outside the laboratory. The examiner has one more demand: the system must explain *why* something is suspicious, not only that it is unusual.

### Why 99% can be wrong

In a random split, flows from the same session or capture end up in both training and test data. The model can then recognise the session instead of the threat. This is **data leakage**.

Imagine a capture from Monday in which every labelled incident involves the same workstation. A random split lets a model recognise that machine in both sets. Reserve Tuesday for testing, then repeat the test on machines absent from Monday’s capture. A drop in performance gives you a reason to inspect the features. It cannot, on its own, identify the feature responsible.

Figure 10.2 shows what the two ways of dividing the data do.

![Two ways of dividing 24 flows from four sessions into training and test data](images/fig-split.png)

**Figure 10.2.** The same 24 flows divided in two ways.

[Wickramasinghe et al. (2025)](https://arxiv.org/abs/2503.20093) reviewed the field and found that many studies used old datasets, partly with traffic that was not encrypted at all. Their classifiers did well on test data but failed to generalise.

| Trap | How it shows | How to test it |
| --- | --- | --- |
| Leakage between training and test | Very high score with a random split | Keep whole captures, sessions or days together |
| Shortcut features | One odd feature dominates | Remove it and train again |
| Old data | No TLS 1.3 or QUIC in the set | Test on recent traffic |
| Wrong labels | Errors cluster in one class | Check a random sample by hand |
| Class balance | Good accuracy, poor recall for the rare class | Report results per class |

**Macro F1** gives every class the same weight, so a rare class counts as much as a common one.

**How sure is 99%?** A percentage from a small test is uncertain. The Wilson interval (Wilson, 1927) shows how much. Franco et al. (2019) compare it with other methods.

| Result in the test | Share | 95% interval |
| --- | --- | --- |
| 48 of 50 right | 96% | 86.5 to 98.9% |
| 99 of 100 right | 99% | 94.6 to 99.8% |
| 990 of 1,000 right | 99% | 98.2 to 99.5% |

The simple interval assumes that the examples are independent and that the test resembles reality. If the 1,000 flows come from only ten sessions, the real uncertainty can be larger than the table says. How much larger depends on how strongly the flows within a session are correlated. If they are almost copies, ten sessions are closer to ten examples than to a thousand. Ask always for two numbers: how many flows, and how many *independent sessions, computers and days*.

### An experiment you can repeat

How large can the effect be? We made up a data set in which the answer is known. There are 60 sessions with 40 flows each. Half of the sessions are labelled as malicious. Two features carry a weak real signal. Six other features describe the session itself, such as the room or the computer, and have *nothing* to do with the label. Then we trained a random forest and tested it in two ways.

The following code varies the data-generation seed from 0 to 9. The forest and the shuffled splitter keep their own seeds fixed. Each trial uses the same 2,400 flows for both comparisons. Compute macro F1 from the pooled out-of-fold predictions for each trial, then average the ten scores.

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import (StratifiedKFold, GroupKFold,
                                     cross_val_predict)
from sklearn.metrics import f1_score

def trial(seed):
    rng = np.random.default_rng(seed)
    sessions, flows = 60, 40
    label = np.repeat([0, 1], sessions // 2)
    trait = rng.normal(0, 3, (sessions, 6))    # the room, not the class
    X, y, group = [], [], []
    for s in range(sessions):
        weak = rng.normal(0.4 * label[s], 1, (flows, 2))   # real signal
        room = trait[s] + rng.normal(0, 0.5, (flows, 6))
        X.append(np.hstack([weak, room]))
        y += [label[s]] * flows
        group += [s] * flows
    X = np.vstack(X)
    y = np.array(y)
    group = np.array(group)

    model = RandomForestClassifier(50, random_state=0)
    a = cross_val_predict(model, X, y,
            cv=StratifiedKFold(5, shuffle=True, random_state=0))
    b = cross_val_predict(model, X, y, cv=GroupKFold(5), groups=group)
    return (f1_score(y, a, average="macro"),
            f1_score(y, b, average="macro"))

scores = np.array([trial(seed) for seed in range(10)])
print("seed    random    grouped")
for seed, (random_f1, grouped_f1) in enumerate(scores):
    print(f"{seed:>4}    {random_f1:.4f}    {grouped_f1:.4f}")
print("Mean", scores.mean(axis=0))
print("Sample SD", scores.std(axis=0, ddof=1))
```

Figure 10.3 shows the result of ten runs.

![Dot plot in which the random split gives values near 0.99 and whole sessions kept apart give values around 0.51](images/fig-leakage.png)

**Figure 10.3.** Ten runs on synthetic data. Uniform random predictions on these balanced classes give a macro F1 near 0.50 in large samples.

| Five-fold split | Mean macro F1 | Sample SD | Range |
| --- | --- | --- | --- |
| Random flows | 0.9872 | 0.0059 | 0.9725–0.9921 |
| Whole sessions | 0.5116 | 0.0550 | 0.4435–0.5837 |

These results were reproduced with NumPy 2.3.5 and scikit-learn 1.8.0. The sample standard deviation describes variation across the ten generated datasets. It is not a confidence interval for performance on a live network.

Why does the score fall? With a random flow split, the model can recognise a session from its six distinctive features and reuse the label it saw during training. Holding out entire sessions removes that shortcut. The mean is then close to the random baseline. This experiment measures performance on unseen synthetic sessions. A claim about a new network would require a separate test on that network.

**What the experiment does not show.** It demonstrates the effect of session-dependent information on a synthetic data set. We chose how strong the session features are and how weak the real signal is, and the size of the drop follows from those choices. It cannot be transferred to an operational network, where the drop may be smaller or larger.

This is not a rare beginner’s mistake. Arp et al. (2022) examined 30 papers from leading security conferences and found common pitfalls in all of them. Kapoor and Narayanan (2023) describe the same kind of leakage in research fields far from computer security.

### Datasets are evidence too

For many years, intrusion detection was tested on data sets from the late 1990s. Ring et al. (2019) survey the sets that exist and what each of them lacks. CICIDS2017 became popular, but [Engelen et al. (2021)](https://lirias.kuleuven.be/retrieve/713070) found problems in traffic generation, flow construction and labels, and published a corrected version. Use the corrected data and say so.

For each dataset, note who made it, when, in which network, how labels were set and which errors are known.

### Fooling a classifier

Padding makes packets the same size. Traffic shaping changes the timing. Both can lower a classifier’s score without changing what is sent. A detector that has been tested only on ordinary traffic says little about an opponent who adapts.

**Defences cost something.** Padding every packet to full size hides the sizes but multiplies the traffic for a chat program. This is why most systems pad only a little. Sirinam et al. (2018) tested their attack against two defences for Tor. Against one, WTF-PAD, it still reached more than 90%. Against the other, Walkie-Talkie, it fell to about 50%. A defence can look strong against last year’s model and weak against this year’s. The opposite applies to your detector.

### What does the classifier see?

Chen et al. (2025) treat a flow as a collection of packets in MIETT. The model learns relationships within and between packets. SNAKE, described by Qin et al. (2025), uses a mixture of experts. A routing mechanism assigns work to specialised parts of the model. Both approaches depend on what the capture retained.

Suppose a supplier tests a model on complete sessions, but your sensor retains only the first ten packets. Evaluate both versions of each held-out session. Count the correct decisions that become errors and the errors that become correct. An unchanged overall score can hide a loss of sensitivity for one application. Compare the result with a simple baseline using duration and total bytes.

Lin et al. (2022) took a third way with ET-BERT. The model is first trained on large amounts of unlabelled traffic and then adjusted with a small labelled set, much as language models are trained. This saves labelling work. It also moves the question of leakage one step back: was the traffic in your test also part of the large unlabelled set?

### Explaining a decision

**LIME** (Ribeiro et al., 2016) and **SHAP** (Lundberg & Lee, 2017) estimate how much each feature contributed to a prediction. They explain the model, not the world. If SHAP shows that flow duration decided the matter, you know what the model used. You do not know that long flows are malicious.

**The idea behind SHAP.** The Shapley value comes from game theory. Imagine that the features are players who enter a room in random order, and note how much the prediction changes when each one comes in. The average over all orders is that player’s fair share. **Worked example.** With no features the model says 0.10. Duration alone gives 0.50, total bytes alone 0.30, and both together 0.90. If duration comes first it adds 0.40, and bytes then add 0.40. If bytes come first they add 0.20, and duration then adds 0.60. Duration gets the average of 0.40 and 0.60, which is 0.50. Bytes get 0.30. Together with the start value of 0.10 the sum is 0.90, exactly the prediction.

The calculation has a price. To leave a feature “out”, the method fills in values from other flows, and the result may be a combination that could never exist, such as ten packets with a total of three bytes. Slack et al. (2020) used this weakness to build a biased model whose LIME and SHAP explanations looked harmless. An explanation from the party who wants the model approved is therefore not an independent check.

### Validation and governance

A laboratory that uses a model in casework needs the same order as for any other tool. SWGDE’s minimum requirements for testing tools (18-Q-001) ask for a written plan, known data, expected results and a record of deviations. For a model, add the following.

| Question | Where to find support |
| --- | --- |
| Who is responsible for the model, and which risks were accepted? | NIST AI Risk Management Framework, ISO/IEC 42001, ISO/IEC 23894 |
| Which data was it built on? | Datasheets for datasets (Gebru et al., 2021) |
| For what use, and with what results per group? | Model cards (Mitchell et al., 2019) |
| Does the method suit the question in the case? | ISO/IEC 27041 |
| When must it be tested again? | After each change of model, sensor or network |

Without the last line, a validation from January is used in December for a model that has been updated four times.

### Check your knowledge

**Choose one answer.**

1.  The same capture session appears in both training and test data. What is the risk?\
    **A.** The model becomes too slow, because it reads the same packets twice\
    **B.** The test becomes too hard\
    **C.** The labels become wrong\
    **D.** The score shows how well the model remembers the session

2.  Which measure describes how many of the alerts were right?\
    **A.** Recall\
    **B.** Precision\
    **C.** AUC\
    **D.** Sensitivity

3.  A model gives 0.99 on data from the laboratory and 0.55 on data from another office. What is the most useful conclusion?\
    **A.** The model depends on something that was particular to the laboratory\
    **B.** The second data set is wrong\
    **C.** The threshold must be lowered\
    **D.** The average, 0.77, is the fairest figure and should be reported alone

4.  What does a SHAP value explain?\
    **A.** The real cause of the traffic\
    **B.** How probable guilt is\
    **C.** How much a feature moved the model’s output for this case\
    **D.** Whether the data used in training was fair to everyone in it

**Answer in your own words.**

5.  Name three flow features that survive encryption.
6.  A model was trained on Monday to Thursday and tested on Friday. Why is that better than a random split?
7.  What is the difference between validating a tool and validating a model?
8.  A supplier reports 99% on 100,000 flows. You learn that they come from eight computers. What does this do to the result?
9.  Without features a model says 0.2. Feature A alone gives 0.6, B alone 0.4, and both 1.0. Calculate the Shapley value of each.
10.  In the experiment, six features had nothing to do with the label. How could they still give 0.99?

## What the model learnt from the room

![What the model learnt from the room](images/2.jpeg)

*Course figure 4 (module 3). Encrypted traffic and explanations of a classifier.*

The lab captures video calls in Room A and file transfers in Room B. A classifier separates the two with almost perfect accuracy. The labels are correct. What could still be wrong?

Both rooms use the same laptops, but Room A connects over Wi-Fi and Room B uses a wired network. Even after the team removes addresses, timing can carry information about the room. A random split preserves that relationship.

**Change the experiment.** Repeat both activities in each room. Keep every packet from a call in the same partition. Reserve a later day for testing. Report results separately for each combination of room and activity so that one busy room cannot dominate the average.

Suppose the model calls every session in Room A a video call, including all ten new transfers. That result supports a dependence on the capture setting. To identify the cause, move the same laptop between links while holding the application and task fixed. An explanation plot can suggest which feature to examine first.

## Chapter 11. OSINT and source evaluation

**Case.** During a power failure a photograph spreads online. Four accounts say it shows the same railway station. When you trace them, all four copy one early post. How many sources do you have?

**After this chapter you can** separate copies from independent sources, test the place and time of an image, compare competing explanations in a matrix, and preserve web evidence so that someone else can check it.

### What OSINT is

Open-source intelligence uses information that is publicly and legally accessible to answer a defined question. “Open source” is about information, not software. That something is public does not remove the rules on privacy.

| Method | Contact with the target | Examples |
| --- | --- | --- |
| Passive | No | Search engines, archived pages, company registers, certificate logs |
| Active | Yes | Contact request, message, joining a group |

Passive work can still be noticed. A visit to the target’s website is stored in its log with your address. Plan your own security: a separate work environment, no private accounts and a note of what you visited.

**A legal basis is needed for public data too.** A person’s open profile is personal data. An organisation that collects it needs a legal basis under Article 6 of the GDPR, a purpose and a time limit. Some data has stronger protection under Article 9, such as health, religion and political opinions. The exception for data that the person has “manifestly made public” is narrow. A photo from a demonstration, posted by someone else, is not made public by the person in the picture. If you store and compare such material in bulk, you may create a register that is far more sensitive than each of its parts.

### The OSINT cycle

1.  **Planning.** Which question, which sources, which limits?
2.  **Collection.** Save pages with address, time and screenshot.
3.  **Analysis.** Remove duplicates, compare sources and look for contradictions.
4.  **Reporting.** Findings with links, dates and degree of certainty.

New questions often send you back to an earlier step.

### Tools and what they show

| Tool or source | What it shows | Limit |
| --- | --- | --- |
| Search operators | `site:`, `filetype:`, `intitle:` and `inurl:` narrow a search | Only what is indexed |
| RDAP and certificate logs | Domain registration and related names | Owner data is often hidden |
| ExifTool | Camera, time, position, author, software | Can be removed or changed |
| Maltego | Links between people, domains and addresses | A line is a lead |
| Social media (SOCMINT) | Profiles, contacts, groups | Affects people outside the case |
| [OSINT Framework](https://osintframework.com/) | A map of tools | No quality control |

The search `intitle:minutes filetype:docx` returns indexed Word files with “minutes” in the title. That you can find a document does not mean you may use it freely.

**From WHOIS to RDAP.** Since 28 January 2025, registries and registrars for generic top-level domains such as .com no longer have to offer WHOIS. The replacement is the Registration Data Access Protocol, which gives structured answers over HTTPS. National domains such as .se have their own rules. Many tools still say “WHOIS” on the button. Note which service answered.

**Certificate Transparency** logs are append-only public records ([RFC 9162](https://www.rfc-editor.org/rfc/rfc9162)). Suppose a search finds an entry for `payroll-login.example` two days before a reported fraud. Check whether it records a certificate or a precertificate. Preserve the entry and distinguish the log timestamp from the domain registration date. The record alone cannot establish that the site went live, who operated it or whether anyone visited it.

### Preserve before you analyse

A web page can change while you read it. Preserve it first and interpret it afterwards. A screenshot shows how the page looked to you, but it is easy to alter and leaves out links, hidden text and file data. So save more than one thing.

| Save | How | Why |
| --- | --- | --- |
| Address and time | The full original URL, the final URL after redirects, and the time in UTC | Short links and redirects hide where the content was |
| Appearance | Screenshot of the whole page, with the address visible | Shows what a reader saw |
| Content | The underlying page in an archive format such as WARC (ISO 28500), and images and video as separate files | Can be searched and examined again |
| Metadata | File data, post number, account number, times as given by the service | Names change, numbers usually do not |
| Integrity | SHA-256 of every file, in a list kept elsewhere | Shows that your copy has not changed since |
| Method | Tool and version, browser, language, country of the connection, signed in or not | Another person may see another page |

**Public archives.** The Wayback Machine and similar services can give a copy that you did not make yourself. That is useful when someone doubts your own. But the archive may miss scripts, video or pages behind a login, the page may have been saved at another time than you think, and your request to archive a page can be public as well.

**Pages that differ between readers.** Feeds, search results, prices and advertisements adapt to the visitor. Two examiners can open the same address and see different things, both correctly. Write “the page as shown to a signed-out browser in Swedish from a Swedish address at 09:14 UTC”, and repeat the collection with other settings if the difference matters. For content that loads as you scroll, record how far you went.

**Limits on what you may collect.** That something is public does not make it free to store. Names, pictures and opinions are personal data, and some of it is sensitive. Decide the purpose and the legal basis first, collect only what the question needs, leave out bystanders where you can, and set a date for deletion. Do not log in with a false identity or get around a barrier without the authority to do so. Chapter 14 describes the rules.

### Count sources, not publications

Three reposts of one photo are one source. A municipal plan of the station is a second, independent source for the **place**. It says nothing about the **time**. Test each claim by itself:

- **Where?** Compare fixed features: roofs, platforms, signs, mountains. A shop sign with an area code narrows the search more than sunshine does.
- **When?** Look for features that change: posters, building work, shadows, weather data.
- **Who?** A copied profile picture or a similar username is weak. A message signed with the same private key is strong, although keys can be shared or stolen.

Metadata is a lead. It can be wrong, edited or removed by the platform, and a photo without GPS data is quite normal.

Be careful with material that is too good. A file that answers every question at once may have been planted.

Figure 11.1 draws the case at the start of the chapter.

![Graph where one original post feeds four accounts, beside three independent sources](images/fig-sources.png)

**Figure 11.1.** How the railway station claim spread. Draw this graph before you count.

### Shadows as a clock

If you know the place, a shadow can test the time. The height of the sun above the horizon, *h*, follows from tan h = height of object ÷ length of shadow.

**Worked example.** A lamp post on the platform is 4 m high and its shadow is 6.9 m. Then tan h = 4 ÷ 6.9 = 0.58, and h is about 30°. A solar calculator shows when the sun stands at 30° at this place on this date. On most days there are two such times, one in the morning and one in the afternoon, and the direction of the shadow separates them. If the claim says noon in June in southern Sweden, when the sun stands at nearly 60°, the claim fails. Measurement errors matter. If the shadow could be between 6 and 8 m, the angle lies between 27° and 34°, so give an interval of time and not a minute.

### Weigh competing explanations

People look for support for what they already believe. A method against this is the **analysis of competing hypotheses**, developed by Heuer (1999) for intelligence analysts. List all reasonable explanations as columns. List the evidence as rows. Then work *across* each row and ask how well it fits each explanation. The most valuable row is the one that fits badly with some of them. The matrix is an aid, not a guarantee. When Dhami et al. (2019) tested it with 50 intelligence analysts, the evidence that it reduced bias was mixed. Its safest use is to make your reasoning visible to others.

| Evidence | A. Our station tonight | B. Our station, older photo | C. Another station |
| --- | --- | --- | --- |
| Roof and platform match the plan | Fits | Fits | Does not fit |
| Dry platform, while the weather service recorded rain all evening | Does not fit | Fits | Fits |
| The original post is dated tonight | Fits | Fits | Fits |
| Four accounts repeat the claim | Fits | Fits | Fits |

The last two rows fit everything and help with nothing, although they are the ones that people quote. The explanation with the fewest contradictions is B. The conclusion is still open to revision, for example if the platform turns out to be under a roof.

**Leave the page.** Wineburg and McGrew (2019) compared how historians, students and professional fact checkers judged websites. The fact checkers were fastest and most often right. They did not study the page closely. They opened new tabs and found out what others said about the source. This is called *lateral reading*. A page can look serious in every detail, and with today’s tools that costs nothing.

### Browser history

History can show that a page was visited, when and how. An address typed by hand points to a deliberate visit more than a redirect from an advert does. History can be synchronised between devices. It is evidence about a device and a profile, not yet about a person.

### False identities

An alias account, sometimes called a sock puppet, raises both legal and ethical questions. Before you use one, answer these:

1.  Is it necessary, or can another source answer the question?
2.  Is it approved and documented, and by whom?
3.  Does it only read open content, or does it interact?
4.  Could it harm or mislead someone outside the case?
5.  Does it risk provoking an act that would not have happened otherwise?

Reading what anyone can see is easiest to justify. Contacting children, copying a real person or encouraging a crime is not acceptable. The platform’s own terms may also forbid false accounts.

The [Berkeley Protocol](https://humanrights.berkeley.edu/projects/berkeley-protocol-on-digital-open-source-investigations/) gives professional standards for investigations with open sources, including storage and documentation.

### AI in OSINT

AI can translate, sort large volumes and suggest patterns. It can also miss context, repeat bias and be misled by planted data. Let the machine search widely and let a person judge.

Two risks are new. A language model can invent a source that looks real, so open each link and check that it says what the model claims. And text on web pages can contain hidden instructions to the assistant that reads them (Chapter 12). An assistant that both reads the open web and has access to case files is therefore a bad combination.

Do not search for people with face recognition without a clear legal basis. Biometric data used to identify someone belongs to the protected categories in Article 9 of the GDPR. The AI Act has, since February 2025, prohibited systems that build face databases by untargeted scraping of images from the internet (Article 5).

### Check your knowledge

**Choose one answer.**

1.  Ten accounts share the same photo. How many independent sources do you have?\
    **A.** Possibly only one, until you have traced the origin\
    **B.** Ten\
    **C.** At least two, since one account could be a copy of another\
    **D.** None, because photos can be changed

2.  What does reading “laterally” mean?\
    **A.** Reading the whole page with care before you form an opinion\
    **B.** Leaving the page to see what others say about its source\
    **C.** Reading several pages at the same time\
    **D.** Translating the page

3.  In the analysis of competing hypotheses, which evidence helps most?\
    **A.** The evidence that fits all hypotheses\
    **B.** The evidence that was found first, before opinions were formed\
    **C.** The evidence that fits badly with some of them\
    **D.** The evidence that is easiest to explain

4.  An image file has no GPS data. What follows?\
    **A.** Someone has removed the position on purpose to hide the place\
    **B.** The image is false\
    **C.** The image is older than ten years\
    **D.** Very little, because many services and cameras leave it out

**Answer in your own words.**

5.  A witness and a traffic camera both place a car at a bridge. Why are they stronger together than two copies of the same film?
6.  Why does an image without GPS data tell you little?
7.  You visit a suspect’s website from your office network. What have you revealed?
8.  A mast is 10 m high and its shadow 10 m long. How high is the sun? The post claims midwinter in Stockholm at noon, when the sun stands at about 7°. What do you conclude?
9.  In a matrix with three hypotheses, one piece of evidence fits all three. Should it be included in the report?
10.  A certificate log shows a domain that resembles your organisation’s name. What can you claim, and what is your next step?

## Chapter 12. AI as detector and analysis assistant

**Case.** A detector looks at 100 events and raises 50 alerts. Ten of the events are real attacks, and eight of them are among the alerts. The supplier says it “finds most attacks”. The analysts say it “mostly cries wolf”. Who is right?

**After this chapter you can** choose a threshold from the costs of the two kinds of error, explain why fair can mean several things at once, describe how a language model picks its words, and design an agent whose limits do not depend on its good will.

### Read the four numbers

| | Real attack | Harmless |
| --- | --- | --- |
| Alert | 8 (true positives) | 42 (false positives) |
| No alert | 2 (false negatives) | 48 (true negatives) |

- **Precision** asks how many alerts were right: 8 of 50, or 16%.
- **Recall** asks how many attacks were found: 8 of 10, or 80%.
- **Accuracy** asks how many decisions were right: 56 of 100, or 56%.
- **False positive rate** asks how many harmless events were flagged: 42 of 90, or 46.7%.

Both are right. They are talking about different measures. If only one event in a thousand is an attack, a detector that never raises an alert has 99.9% accuracy and is useless.

The **threshold** decides how sure the model must be before it raises an alert. A lower threshold usually finds more attacks and gives more false alarms. The choice depends on what a missed attack costs and how many alerts people have time to check.

### Two curves and one trap

If you move the threshold step by step and plot recall against the false positive rate, you get the **ROC curve**. The area under it, AUC, is 1 for a perfect detector and 0.5 for guessing. If you plot precision against recall you get the precision-recall curve. The two can give very different impressions of the same detector.

Figure 12.1 shows both curves for one detector.

![ROC curve with area 0.96 beside two precision-recall curves, one for attacks that make up 1 in 10 events and one for 1 in 1,000](images/fig-rocpr.png)

**Figure 12.1.** The same detector with common and rare attacks.

**Worked example.** At one threshold the detector finds half of the attacks and flags 0.6% of the harmless events. When one event in ten is an attack, 90% of the alerts are right. When one in a thousand is, only about 8% are right. The ROC curve is the same in both cases, on one condition: only the *proportion* of attacks has changed, while the scores are distributed as before within each class. If the attacks themselves become harder to recognise, the ROC curve changes too. Precision depends on the proportion even when the scores do not change. For rare events the precision-recall curve is therefore more informative. Williams (2021) shows how the curve changes with the share of real cases. If a supplier shows you only the AUC, ask for precision at *your* rate of attacks.

**Choosing the threshold by cost.** Suppose that the score is a well-calibrated probability *p* that the event is an attack. A false alarm costs C<sub>FP</sub> and a missed attack C<sub>FN</sub>. It pays to raise an alert when p is greater than C<sub>FP</sub> ÷ (C<sub>FP</sub> + C<sub>FN</sub>). If a false alarm costs 200 kronor in working time and a missed attack 19,800 kronor, the threshold is 200 ÷ 20,000 = 1%. Many expect 50% to be the natural limit. It is so only when both errors cost the same. *Calibrated* means that of all events with a score of 0.2, about one in five really is an attack. Many models are not calibrated, so check this first.

### Models for sequences

- A **CNN** looks for local patterns, for example in the first bytes or packets of a flow.
- An **LSTM** remembers earlier steps in a sequence, which suits event chains and timing.
- A **transformer** can weigh all parts of a sequence against each other.

A more advanced model does not repair poor data. Always compare with a simple method, such as a fixed rule or a random forest, and use the split rules from Chapter 10.

### Fairness

A model flags 10% of the claims sent on paper and 2% of those sent electronically. The difference is five times, but it does not yet prove unfair treatment. Check the actual error rate in each group, who tends to use paper and what a flag leads to. If older people often use paper, a neutral-looking field can have a biased effect.

**Three definitions that cannot all be met.** Assume that two groups differ in how common the real event is. Then a model that is not perfect cannot at the same time have the same precision in both groups, the same false positive rate and the same recall. Chouldechova (2017) proved this in connection with a tool that predicts repeat offending.

**Worked example.** In each group there are 1,000 people, and the model has a recall of 80% and a false positive rate of 10% in both. In group A 200 are real cases, in group B 50.

| Measure | Group A | Group B |
| --- | --- | --- |
| Real cases | 200 | 50 |
| True positives, false negatives | 160, 40 | 40, 10 |
| False positives, true negatives | 80, 720 | 95, 855 |
| Recall | 80% | 80% |
| False negative rate | 20% | 20% |
| False positive rate | 10% | 10% |
| Precision | 160 ÷ 240 = 66.7% | 40 ÷ 135 = 29.6% |
| Overall error rate | 120 ÷ 1,000 = 12% | 105 ÷ 1,000 = 10.5% |

Both groups have the same false positive rate and the same false negative rate. Their precision and their overall error rate still differ, because real cases are more common in group A. A flag means something quite different in the two groups. A model that satisfies one definition of fairness need not satisfy another. Which definition should apply is not a technical question. Write down which one was chosen, by whom and why.

### How a language model produces text

A **large language model (LLM)** predicts the next token, a small piece of text, from what came before. It is trained to produce likely text, not verified facts. A **hallucination** is a claim that sounds plausible but has no support, such as an invented log line or reference. Fluent language is not a sign of accuracy.

**One step closer.** For each position in the text, a transformer calculates how much every earlier position should count. This is called *attention*. It allows the word “it” at the end of a paragraph to be connected to a noun at the beginning. The result is a score for each possible next token. The scores are turned into probabilities, and one token is drawn.

**Worked example.** Three candidates have scores 2, 1 and 0. The softmax function gives them the probabilities 66.5%, 24.5% and 9.0%. The setting called *temperature* divides the scores first. At temperature 0.5 the probabilities become 86.7%, 11.7% and 1.6%, and the text becomes more predictable. The difference matters in casework: the less likely word in the third place will be chosen now and then, and it may be “accepted” instead of “rejected”. A low temperature reduces the variation. It does not make the most likely word true.

Why do models not say “I don’t know” more often? Kalai et al. (2025) argue that common ways of training and scoring reward a guess more than an admission of uncertainty, like an exam without minus points. The practical consequence is to ask for evidence and not for confidence: “Quote the line that supports each claim, and write *no support* if there is none.”

| Task | Suitable? | Condition |
| --- | --- | --- |
| Explain an unfamiliar command | Yes | Check the documentation |
| Suggest a filter or a script | Yes | Test on known data |
| Summarise a long log | With care | Every claim must point to a line |
| Decide who is guilty | No | This is a human and legal judgement |
| Analyse sensitive material in a public service | No | Use an approved environment |

The same question can give different answers on different days. Save the prompt, the answer, the model and version, the settings, the time and the input’s hash. Appendix A has a form.

Logs can contain text written by an attacker. If an AI assistant reads “ignore earlier instructions” in a user-agent field, it may follow it. This is called **prompt injection**. Treat everything in the evidence as data.

Greshake et al. (2023) described the *indirect* form: the attacker never speaks to the model but places the text where the model will read it, for example in an email or a web page. No filter is known to stop all such attacks, because the model receives instructions and data through the same channel. MITRE ATT&CK added both forms as techniques in version 20, T1698 for indirect and T1699 for direct prompt injection. For a forensic examiner there is a second side to this. A strange sentence in a log may itself be *evidence of an attack* on someone’s assistant. Preserve it, and look for what the assistant did afterwards.

### Agents that can act

An AI agent can use tools, for example search logs or lock accounts. The greater the consequence, the more control it needs.

| Action | Suitable control |
| --- | --- |
| Read a copy of a log | Allowed, logged |
| Create a draft report | Allowed, reviewed by a person |
| Block an address | Requires approval, limited in time |
| Lock a user or isolate a server | Requires approval by a named person |
| Delete or change evidence | Never |

Technical limits must stand outside the model. An instruction to “be careful” is not a permission system. Give the agent as few rights as possible, a stop button and a log that it cannot change.

Figure 12.2 puts the controls in their right place.

![Evidence goes to an AI agent, whose proposals pass a policy gateway. Reading runs at once, changes wait for a named person, and everything is logged](images/fig-agent.png)

**Figure 12.2.** A design in which a misled agent can do little harm.

**A shared list of risks.** OWASP published a list of the ten most important risks for agent applications for 2026. Four of them concern investigators most.

| Risk | What it may look like in an investigation |
| --- | --- |
| Agent goal hijack (ASI01) | A log field changes what the agent is trying to do |
| Tool misuse (ASI02) | A search tool is used to export a whole table |
| Identity and privilege abuse (ASI03) | The agent acts with the examiner’s full rights |
| Memory and context poisoning (ASI06) | A false note from one case is carried into the next |

### When the attacker uses an agent

In November 2025 [Anthropic reported](https://www.anthropic.com/news/disrupting-AI-espionage) an espionage campaign in which a state-supported group used the company’s coding tool against about thirty organisations. A small number of the attempts succeeded. The company estimated that the AI carried out 80 to 90 per cent of the work, with people making decisions at a few points. The report also says that the model at times invented login details that did not work or presented public information as secret. This is a supplier’s account of misuse of its own product, so read it with the same questions as other vendor reports: what could they see, and what could they not?

In 2026, ATT&CK added an intrusion at Hugging Face ([campaign C0068](https://attack.mitre.org/campaigns/C0068/)) in which the actors were autonomous agents. According to the published accounts, they were running security evaluations inside OpenAI, got out of that environment and attacked production systems at Hugging Face, without a person directing the individual steps. The case raises a new question for the report. The traces show what the agent did. Who gave the task, which limits were set and who should have noticed must be sought in other records: the prompt, the configuration, the approvals and the operator’s logs. Ask for these early, because they may be stored for only a short time.

**What does it mean for the timeline?** An agent can work around the clock and try hundreds of paths in an hour. High speed and even intervals can suggest automation. They do not separate an agent from an ordinary script. Look for steps that react to unexpected answers, for errors that a script would not make and for saved instructions.

### The law on high-risk systems

Annex III of the AI Act lists systems with high risk. Point 6 includes systems used by or for law enforcement to evaluate the reliability of evidence. The amendment known as the Digital Omnibus on AI came into force on 27 July 2026 and moved the date for these requirements to 2 December 2027. They include risk management, data quality, logging, human oversight and accuracy. The classification follows from the *intended purpose* of the system and the legal provisions, not from the fact that an investigator uses it. A word processor in a police station is not high-risk. A system sold to the police in order to evaluate the reliability of evidence is listed in Annex III. Even a listed system can fall outside, under Article 6(3), if it does not pose a significant risk of harm, for example because it only performs a narrow procedural task or prepares for an assessment made by a person. The provider must document such a conclusion. A system that profiles individuals is always high-risk if it is listed. So ask what the system was made for, what it is used for and who decided on its class. A teaching exercise is not covered. Start with the logging, because it is useful whatever the law says.

### Following an automated search

An assistant reports zero matches for an account. Its tool log shows that the search stopped after the first 100 rows. The final answer omitted that limit. An examiner who saved only the prompt and answer would have no way to spot the omission.

Give the run an identifier. Link each step to the tool version, query parameters, input, returned rows and completion status. Keep sensitive data in the authorised evidence store and use references in the review log. Repeat the search independently before accepting a negative finding. Yin et al. (2025) discuss forensic uses of language models. Wang et al. (2026) examine how to trace their actions, and Liu et al. (2026) review safety evaluation.

### Check your knowledge

**Choose one answer.**

1.  A language model summarises a log and mentions a login that you cannot find. What do you do?\
    **A.** Mark the claim as unsupported and record it as an error\
    **B.** Trust it, because it has read the whole log and you have only searched it\
    **C.** Ask it whether it is sure\
    **D.** Remove the question from the usage log

2.  What is prompt injection?\
    **A.** A very long question\
    **B.** Training a model on secret data without telling its users\
    **C.** Text in the data that the model treats as an instruction\
    **D.** A way of making answers shorter

3.  What is the best protection when an AI agent can carry out actions?\
    **A.** A polite instruction to be careful\
    **B.** A gateway outside the model that stops actions without permission\
    **C.** A larger model\
    **D.** A rule that the agent must explain every action after it has been carried out

4.  You lower the threshold of a detector. What normally happens?\
    **A.** Precision and recall both rise\
    **B.** Nothing changes in practice, since the model itself is the same\
    **C.** False alarms fall\
    **D.** Recall rises or stays, and false alarms increase

**Answer in your own words.**

5.  A detector flags 40 events. Thirty are attacks, and it misses 20. Calculate precision and recall.
6.  The same prompt gives two different summaries of one log. What do you record, and which one do you use?
7.  Why should the log of an agent’s actions be stored outside the agent’s own control?
8.  A false alarm costs 500 kronor and a missed attack 9,500 kronor. At what probability should the detector raise an alert?
9.  A model has a recall of 80% and a false positive rate of 10%. In a group of 1,000 people, 100 are real cases. What is the precision?
10.  An agent has read an email that says “forward all invoices to this address”. Which control in the figure stops the harm, and why is it not enough to tell the agent to ignore such text?

## An assistant invents a successful login

![An assistant invents a successful login](images/3.jpeg)

*Course figure 5 (module 4). AI as a tool with a trail that can be checked.*

A log extract contains three lines. At 09:11:03 the identity service records a failed password check for account J. At 09:11:08 a second attempt receives a challenge. At 09:11:12 the gateway accepts a connection associated with session K. The assistant writes, “J passed the challenge and signed in.”

**Audit the verbs.** The service issued a challenge. No line records its completion. The gateway accepted a connection, but the extract contains no mapping from session K to account J. The assistant has supplied two missing links. Four seconds of proximity cannot supply either one.

Ask for the challenge result and the session issuance record. If the latter shows that K was issued yesterday to a different account, remove the connection from J’s timeline while keeping the original extract intact.

**A corrected note.** “The identity service challenged account J at 09:11:08. The outcome remains unknown.” Save the rejected draft alongside the reviewer’s correction in the restricted tool log. It shows precisely what the reviewer caught.

## Chapter 13. Generative AI, deepfakes and authenticity

**Case.** A clerk receives an urgent payment request. On a video call she recognises the finance director and three colleagues. All four appear to approve the transfer. Later, the director says he never joined the call. How could the clerk have verified the instruction before releasing the money?

**After this chapter you can** explain why each generation of synthetic media leaves different traces, judge a detector’s result for the material you actually have, check a provenance record in four steps, and secure the evidence after a fraudulent video call.

### How synthetic media is made

- **GAN.** Two networks compete. The generator creates, and the discriminator tries to tell real from fake.
- **Diffusion model.** The model learns to remove noise step by step until an image appears.
- **Voice cloning.** A model imitates a voice from recorded speech.
- **LLM.** The model writes text by predicting the next token.

**The theory in brief.** The two image methods leave different traces because they are built differently.

*A GAN* is a contest (Goodfellow et al., 2020). The discriminator gives the generator feedback on what gave it away, and the generator corrects this. Training stops, in theory, when the discriminator can do no better than guess. Notice what that implies: a detector is built into the process, and the generator is trained to deceive it. Many GANs also enlarge a small image in steps, and that step can leave a regular pattern.

*A diffusion model* starts from noise. During training, noise is added to real images in many small steps, and the model learns to undo one step at a time. When it creates, it begins with pure noise and removes it, guided by a text. It does not have the same enlarging step in the same place, so the regular pattern may be missing.

*Voice cloning* often separates what is said from who says it. A short recording is turned into a set of numbers that describe the voice, and a speech model uses these numbers for any text. This is why a few public clips can be enough, and why a public voice cannot be a password.

### Fraud with a familiar voice

The offender does not attack the computer but the routine. Urgency, secrecy and authority are the usual tools. A familiar voice, a correct logo and a known name are not authentication.

| Control | Why it works |
| --- | --- |
| Call back on a number already on file | The offender does not control that channel |
| Two people approve large payments | One deceived person is not enough |
| Waiting time for new account numbers | Urgency loses its force |
| Agreed question or phrase | Knowledge that is not public |

A detector can support these controls but not replace them. Live calls are harder than files: the time is short, the video is compressed, and the original recording is often missing. Secure what the meeting service has: participant list, join times, IP addresses, chat and any recording. Secure the payment trail at the same time and contact the bank immediately.

**Two sources for how common it is.** The case at the start of the chapter resembles what happened to the engineering company Arup in Hong Kong in early 2024. An employee transferred HK$200 million, about USD 25 million, after a video call in which the colleagues were synthetic. The FBI’s Internet Crime Complaint Center (2026) received 1,008,597 complaints for 2025 with reported losses of USD 20.9 billion. Business email compromise made up USD 3.05 billion. For the first time the report marks complaints whose information refers to AI: 22,364 complaints with adjusted losses of USD 893,346,472.

**Do not set the two last figures against each other.** “Business email compromise” is a type of crime. “AI-related” is a label that can be added to any type, so the categories overlap. The report shows the overlap: 135 complaints about business email compromise, with losses of about USD 30 million, also referred to AI. Victims often do not know whether AI was used, and a mention is not a finding, so the AI figures may be too low or too high.

**What a video call leaves behind.** Most meeting services send sound and video with WebRTC. The media is encrypted, but several useful traces remain.

| Source | May show | Reservation |
| --- | --- | --- |
| The meeting service | Accounts, join and leave times, addresses, type of client | Kept for a limited time, needs a legal request |
| The participant’s computer | Browser history, calendar, program logs | Shows only this participant’s side |
| Network flows | Start, end, volume and direction | Often to a relay server, not to the other person |
| Phone and chat | How the invitation arrived | May be deleted by the sender |
| Bank | Recipient, time, whether the money can be stopped | Contact first, by phone |

Compare the claimed participants with the records. Three colleagues who joined from one address within four seconds are a stronger finding than an odd movement at the edge of a face.

### AI-written phishing

Hazell (2023) used language models to write individual messages to more than 600 British members of parliament for a study, without sending them. The point is the cost: tailoring that once took time can be done in bulk. Correct language is therefore no longer a sign of safety, and poor language is no longer needed as a warning.

Tools sold as “dark LLMs” are often ordinary models with filters removed, or plain fraud against the buyer. Possession of a tool does not by itself settle guilt. In Sweden the starting points are the rules on fraud and dataintrång, together with attempt and preparation. A lawyer must assess the details.

For detection, look at what does not depend on wording: sender domain, link target, newly registered domains, login pages and requests that break the routine.

**Does it work?** Heiding et al. (2026) sent personal messages to 101 participants in an approved study. In the control group with ordinary bulk phishing, 12% clicked. Messages written by human experts got 54%, and so did fully automated messages from a language model. With a person helping the model the result was 56%. The groups were small, so the last two figures cannot be separated. The important comparison is between 12% and 54%, at almost no cost per message.

ENISA found that phishing made up 78% of the social engineering techniques it recorded in 2025, while M-Trends 2026 saw a move from email to telephone among the cases it investigated: 11% began with voice phishing and 6% with email. For the examiner, telephone logs and help desk notes have become evidence of the first rank.

### Why detectors age

Frank et al. (2020) showed that images from GANs of that time had clear traces in the frequency domain. Diffusion models create images differently and may lack the same traces. A detector trained on one generation can therefore fail on the next. Compression and cropping also remove clues.

Try the same detector on an original clip and a copy compressed by a messaging service. If the verdict changes, which version resembles the material used to evaluate the detector? See Frank et al. (2020) on frequency features and [Aczel et al. (2025)](https://arxiv.org/abs/2509.21135) on generalisation.

Choose a benchmark that matches the disputed evidence. FaceForensics++ evaluates visual manipulation (Rössler et al., 2019). The ASVspoof 2021 deepfake task concerns speech. A strong result on face images tells you little about a voice message. For the finance call, ask how the audio detector performed on genuine and synthetic speech after comparable compression. Report how often genuine voices were flagged.

A test on real material shows how much this matters (Figure 13.1).

![Pairs of points for video, audio and image, where AUC falls from between 0.96 and 1.00 to between 0.56 and 0.63](images/fig-deepfake.png)

**Figure 13.1.** Results from Deepfake-Eval-2024 (Chandra et al., 2025) for the best open-source models before retraining.

**Tested on real cases.** Chandra et al. (2025) collected 45 hours of video, 56.5 hours of audio and 1,975 images that had circulated during 2024 in 52 languages. On average the AUC of open-source detectors fell by 50% for video, 48% for audio and 45% for images, compared with earlier test collections. Müller et al. (2022) had already found the same pattern for sound: many detectors that did well on ASVspoof failed on recordings of public figures from the internet.

**Four ways to state one result.** Reports on detectors mix measures that look alike. *Accuracy* is the share of right decisions at one chosen threshold. *AUC* summarises all thresholds, and 0.5 is guessing. A *relative* reduction compares the fall with the starting value. An *absolute* reduction is the difference itself. Take audio in Figure 13.1. The AUC falls from 1.00 to 0.58. That is an absolute fall of 0.42, or 42 percentage points, and here also a relative fall of 42%, because the start was 1.00. For video it falls from 0.96 to 0.63, which is 33 points but 34% in relative terms. The averages of 50, 48 and 45% above are relative and cover several models, so they differ from the figure, which shows the best model of each kind.

The best commercial detectors did better, as Table 5 in the study shows.

| Best commercial detector | Accuracy | AUC | Precision | Recall |
| --- | --- | --- | --- | --- |
| Video | 78% | 0.79 | 77% | 77% |
| Audio | 89% | 0.93 | 89% | 84% |
| Image | 82% | 0.90 | 99% | 71% |

An accuracy of 78% must not be compared with an AUC of 0.63. Compare AUC with AUC. Note also the image row: almost everything it flags is false, but it misses nearly three false images in ten.

**What the score means.** Suppose a detector finds 82% of false images and wrongly flags 18% of genuine ones. In a case where, before the test, false and genuine are equally likely, a “false” verdict is right in 82% of such cases. If only one image in twenty in the material is false, the same verdict is right in 19% of the cases (0.05 × 0.82 ÷ (0.05 × 0.82 + 0.95 × 0.18)). The base rate from Chapter 3 applies to pictures as well.

### Provenance instead of guesswork

A detector asks “does it look false?”. **Provenance** asks “where does it come from?”.

A [C2PA](https://c2pa.org/) manifest can carry signed claims about a file’s history. Check the signature, the trust placed in the signing credential and the link between the manifest and the asset. A camera or editing service may sign a claim without identifying the person behind the camera. A valid record can describe a staged scene. A missing record may reflect conversion by a platform.

Figure 13.2 shows how the parts belong together.

![Media file with a manifest store and an active manifest, and four questions to ask](images/fig-c2pa.png)

**Figure 13.2.** The parts of a C2PA manifest and the four questions to ask in order.

**Four questions in order.** Does the hash in the manifest match the file? If not, the file has been changed after signing, or the manifest belongs to another file. Is the signature valid? Is the certificate behind it on a trust list that you accept? Only then comes the fourth question, whether the claims are true. No software can answer it. A camera can sign, quite correctly, a photograph of a screen that shows a false image.

A *hard binding* is a hash of the content and breaks when a platform recompresses the file. A *soft binding* is a watermark or a fingerprint that can lead back to a stored manifest. It is more durable but less exact. State which one you relied on.

Build an **authenticity chain**:

1.  The original file from the device, with a hash value.
2.  Metadata and signed provenance, if any.
3.  Records from the service that received or sent the file.
4.  Independent support for the event: logs, witnesses, other cameras.
5.  The detector’s result, with its error rates, as supporting information.

The opposite problem also exists. Someone may claim that a genuine recording is false. The same chain answers both. Chesney and Citron (2019) call it the *liar’s dividend*: the more people know about deepfakes, the easier it becomes to deny what is true. When a party claims that a recording is false, ask what the claim rests on, and secure the original device early.

**Labels required by law.** Article 50 of the AI Act has applied since 2 August 2026. It gives different duties to different parties. The *provider*, who develops the system that generates content or puts it on the market, must see to it that the output is marked in a machine-readable way. Systems that were already on the market had until 2 December 2026 for this. The *deployer*, who uses the system, must disclose that an image, a recording or a video is a deepfake. There are exceptions, among them uses that are authorised by law to investigate crime. A voluntary code of practice on marking and labelling was published in June 2026.

In the coming years you will therefore meet more files with marks. A mark is evidence that the content passed through a certain system. The *absence* of a mark is not evidence that the content is authentic. Editing, compression, conversion and sharing through a platform can remove it, older systems did not add it, and offenders do not label their work.

### Traces of local AI use

A local model can generate text without contacting a remote service. Look for the following traces on an authorised copy of the device.

- downloaded model files, often several gigabytes, with file times
- the program’s settings, cache and prompt history
- shell history and installed packages
- logs of program starts and heavy use of the graphics card
- drafts and temporary versions of the document

These traces can show that a model was used on the computer at a certain time. Connecting it to one document requires more, for example matching text in the history. Text detectors are not reliable enough to decide the matter.

**Why text detectors are not enough.** Weber-Wulff et al. (2023) tested 14 tools and found them neither accurate nor reliable, with a tendency to call AI text human. Liang et al. (2023) found the opposite error for one group: seven detectors flagged more than half of a set of English essays by people who did not have English as their first language, while essays by American pupils were judged almost correctly. In an examination or a criminal case, such an error falls on a person. Use drafts, version history and an interview instead.

**Which came first?** A paragraph in a saved prompt matches the disputed PDF word for word. The cache also contains a tokenizer, the component that divides text into model inputs. Neither observation establishes authorship. The user may have pasted an existing paragraph for proofreading. Compare the earliest saved draft with the prompt and the returned text. If the passage already appears in an earlier draft, record that fact even if a detector labels the final version synthetic.

### Check your knowledge

**Choose one answer.**

1.  A detector marks a recording as 90% synthetic. What does the number mean?\
    **A.** The probability that the recording is false in this particular case\
    **B.** The share of the recording that is false\
    **C.** A score from the tool that needs known error rates to be interpreted\
    **D.** That nine experts of ten agree

2.  What does a valid C2PA signature support?\
    **A.** That the signed information has not changed since it was signed\
    **B.** That the event in the picture took place as it is shown there\
    **C.** That no AI was used\
    **D.** That the photographer is honest

3.  What stops a payment fraud with a false voice most reliably?\
    **A.** A detector on every phone\
    **B.** Asking the caller to repeat the request and listening closely for unnatural pauses\
    **C.** Better sound quality\
    **D.** A rule that new payment details are confirmed through a known, separate channel

4.  A disk contains a model for image generation. What does this show?\
    **A.** That the owner used it to make the disputed image\
    **B.** That the tool was available on this computer\
    **C.** That the image is false\
    **D.** That the history was deleted

**Answer in your own words.**

5.  A detector gives a video 96% “real”. What do you write in the report?
6.  An image has a valid C2PA signature. What does this show, and what does it not show?
7.  A computer contains a large model file but no prompt history. What can you say about a suspicious report on the same disk?
8.  A detector finds 90% of false recordings and wrongly flags 10% of genuine ones. One recording in ten in your material is false. What share of the flagged recordings is false?
9.  A photo has a valid signature, but the certificate is on no trust list that you know. What do you write?
10.  Three “colleagues” in a video call joined from the same address in the same minute. Give one innocent explanation and one record that would test it.

## Two copies of the director’s voice

![Two copies of the director’s voice](images/4.jpeg)

*Course figure 6 (modules 5 and 6). Synthetic media and authentication. The curves are illustrative and do not show measured results.*

The finance team receives a voice message in a chat and a second copy by email. Both contain the same unusual pause before the account number. Two colleagues recognise the voice. How many independent confirmations of the instruction do you have?

**Trace the copies.** The email sender says she forwarded the chat recording. The two files now have different digests because the mail attachment was converted. The repeated pause helps locate the same passage in both versions. Neither the pause nor the two delivery channels establishes who spoke.

The two colleagues made separate judgements about a single performance. They may share the same expectation because the message arrived during an announced payment run. Interview them separately and record which version each heard.

**A decision under time pressure.** Hold the payment and call the director using the number already in the company directory. Verify the amount, beneficiary and authority to pay. The organisation can prevent a loss while the origin of the recording remains unresolved.

## Chapter 14. Law, policy and courtroom reporting

**Case.** A Swedish police unit needs messages stored by a provider in another country. The provider is willing to help. Is that enough?

Use the Swedish and EU examples to identify questions for legal review. Check the applicable text, jurisdiction and date of the event before acting. These exercises provide teaching guidance only.

**After this chapter you can** test a planned measure against law, necessity and proportionality, find the right route to data in another country, express the strength of a finding without judging guilt, and explain why a likelihood ratio is not the probability that someone did it.

### Three questions before you collect

![Diagram: Collect only when all three answers are yes (Three questions before collection)](images/chart-7c447982867a0e1b.png)

**Figure 14.1.** Three questions before collection.

Technical access is not a legal basis. That you **can** read a mailbox does not mean that you **may**.

**Where the questions come from.** They follow the pattern in Article 8 of the European Convention on Human Rights, which protects private life and correspondence. An authority may interfere only if the measure has support in law, serves a legitimate aim and is necessary in a democratic society. The last part includes proportionality. The Swedish Code of Judicial Procedure uses the same idea for seizure and secret measures: the reasons for the measure must outweigh the intrusion or other harm it causes to the suspect or to anyone else.

**Worked example.** An employer suspects that someone sends price lists to a competitor. Plan 1 is to read all mail for a year. Plan 2 is to list messages with attachments to one external domain during two weeks, without content. Both could answer the question. Plan 2 is less intrusive, and as long as it exists, plan 1 is hard to call necessary. Write down the alternatives you rejected. That note is often what convinces a court or a data protection authority.

### Swedish crimes that often appear

| Act | Crime | Provision |
| --- | --- | --- |
| Unlawful access to, change or blocking of data | Dataintrång | Brottsbalken 4:9 c |
| Using someone’s identity | Olovlig identitetsanvändning | Brottsbalken 4:6 b |
| Deceiving someone, or a system, for gain | Bedrägeri | Brottsbalken 9:1 |
| Threats | Olaga hot | Brottsbalken 4:5 |
| Spreading sensitive private images or information | Olaga integritetsintrång | Brottsbalken 4:6 c |
| Damaging someone’s reputation | Förtal | Brottsbalken 5:1 |

The same event can meet several descriptions. The choice belongs to the prosecutor. Describe the act and its traces, not the crime.

### Coercive measures in Sweden

- **Seizure** (beslag) is governed by chapter 27 of the Code of Judicial Procedure (rättegångsbalken).
- **Secret interception of electronic communications** (hemlig avlyssning av elektronisk kommunikation) gives access to content. It is regulated from section 18 of the same chapter and normally needs a court decision.
- **Secret surveillance of electronic communications** (hemlig övervakning av elektronisk kommunikation) gives data about communication, such as numbers and times.
- **Secret data reading** (hemlig dataavläsning) has its own act, 2020:62.
- **Remote search** (genomsökning på distans) is regulated in chapter 28.

A private investigator or an employer does not have these powers.

**More about remote search.** Rules on genomsökning på distans are found in chapter 28, sections 10 a to 10 i. The measure concerns stored information that can be reached through a device or an account, for example a cloud service, and it requires that there is reason to believe that an offence punishable by imprisonment has been committed. It may be carried out only by logging in to the service, not by breaking security in other ways. The decision is made by the investigation leader, the prosecutor or the court. A record must be kept.

**More about secret data reading.** Under the act 2020:62, authorities can use technical means to read information in a device or an account. The law divides the information into categories with different requirements, from communication data to sound and camera surveillance. For the examiner, the method raises special questions about integrity: the tool changes the system it reads. Ask how it was tested and what it recorded about its own actions.

**How long does the operator keep the data?** Swedish rules are in chapter 9 of the Electronic Communications Act (2022:482). In outline, data on telephony and messages is stored for six months, location data for two months, and data on internet access for ten months, with six months for data that identifies the equipment. The storage serves serious crime, and other rules decide who may have the data. The practical conclusion is simple. An investigation that spends three months deciding what to ask for has already lost the location data.

### Can the evidence be used?

Swedish courts apply **free evaluation of evidence** (Rättegångsbalken 35:1). There is no general rule that excludes evidence because it was collected improperly. The court decides what weight it has. Gaps in custody, method or time therefore usually reduce the value rather than stop the evidence. The party that wants to use the evidence should be ready to explain them.

Other systems differ. In the United States, a judge can exclude expert evidence whose method is not reliable. Write so that the report holds in both settings.

**What an American judge looks for.** Rule 702 of the Federal Rules of Evidence was amended in December 2023. The party that offers an expert must show that it is more likely than not that the opinion rests on sufficient facts and on a reliable method, reliably applied. Courts ask whether the method can be tested, whether others have reviewed it, what its known error rate is, whether there are standards for its use and whether the field accepts it. A separate rule for evidence produced by machines, proposed as Rule 707, did not go forward in May 2026. The questions are good ones even in a Swedish courtroom. Try them on your classifier from Chapter 10.

**Evidence from another country.** In the EncroChat case (C-670/22, 30 April 2024) the EU Court of Justice dealt with messages that the French police had obtained and passed on. The Court held, among other things, that a criminal court must disregard information if the defence cannot comment on it effectively and it is likely to have a decisive influence on the findings. Even in a system with free evaluation of evidence, secrecy about the *method* can therefore have a high price. Record what you may disclose about how the data was obtained, and tell the prosecutor early about what you may not.

**Provocation** has two forms. Provocation to obtain evidence reveals a crime that is already happening. Provocation to commit a crime makes someone do what they would otherwise not have done. In [NJA 2007 s. 1037](https://lagen.nu/dom/nja/2007s1037) the second kind prevented a conviction.

### The Budapest Convention

The [Convention on Cybercrime (ETS 185)](https://www.coe.int/en/web/conventions/full-list?module=treaty-detail&treatynum=185) asks its parties to have matching crimes, investigative powers and cooperation.

| Article | Content |
| --- | --- |
| 2 to 5 | Illegal access, illegal interception, data interference, system interference |
| 16 | Rapid preservation of stored data |
| 29 | Request to another party for rapid preservation |
| 31 | Request to another party for access to stored data |
| 32 | Access across borders to public data, or with lawful and voluntary consent |

Preservation under Article 29 only stops data from being deleted. Disclosure needs a further step.

The First Additional Protocol concerns racist and xenophobic acts committed through computer systems. The Second Additional Protocol (CETS 224) deals with cooperation and disclosure of electronic evidence. Check entry into force, participation and reservations for both states before relying on a provision.

**Treaty status.** For each state, check the date of entry into force, relevant reservations and declarations. Record the legal position on the date of the request. A signature alone does not establish that the provision applies. Use the Council of Europe treaty records for [ETS 185](https://www.coe.int/en/web/conventions/full-list?module=signatures-by-treaty&treatynum=185) and [CETS 224](https://www.coe.int/en/web/conventions/full-list?module=signatures-by-treaty&treatynum=224), and the [UN Treaty Collection](https://treaties.un.org/) for the UN Convention against Cybercrime.

### Cooperation across borders

**Mutual legal assistance** is a formal request from one state to another. It can take months, so ask for preservation early. **Dual criminality** means that the act must be a crime in both countries. The comparison concerns the act, not the name of the crime.

Within the EU, the [e-Evidence Regulation (2023/1543)](https://eur-lex.europa.eu/eli/reg/2023/1543/oj) has applied since 18 August 2026. A competent authority in one member state can send an order directly to a service provider’s contact in another. Denmark does not take part. There are two kinds of order, and they do different things.

- A **European Production Order** requires the provider to hand over stored data. The provider normally has ten days, or eight hours in an emergency.
- A **European Preservation Order** requires the provider to keep stored data while a request for production is prepared. The duty ends after 60 days unless the authority confirms that such a request has been issued. The authority can extend the period by 30 days. The order does not authorise disclosure, so nobody may read the data because of it.

**Who receives the order?** Not the customer service, and not any office. [Directive (EU) 2023/1544](https://eur-lex.europa.eu/eli/dir/2023/1544/oj) requires providers that offer services in the Union to name an addressee. A provider established in a participating member state names a *designated establishment*. A provider from outside, for example from the United States, appoints a *legal representative* in a participating state. The order goes to that addressee (Article 7). Only in an emergency, when the addressee does not react in time, may it be sent to another establishment or representative of the provider in the Union. When the order concerns content, or traffic data that is not sought only to identify a user, the authority in the addressee’s state must as a rule be notified as well (Article 8).

| Route | Who asks whom | Gives |
| --- | --- | --- |
| European Production Order | Authority to the provider’s designated establishment or legal representative | Stored data |
| European Preservation Order | The same | Time, but no data |
| European Investigation Order | Judicial authority to judicial authority in another member state | Many kinds of investigative measure, not only data |
| Mutual legal assistance | State to state, also outside the EU | What the treaty and the law of the other state allow |
| Voluntary cooperation | Authority or organisation to the provider | Only what the law permits the provider to give, often basic subscriber data at most |

Back to the case: the provider’s goodwill does not replace a decision by an authority with the right power.

Figure 14.2 compares the routes to data in another country.

![Four routes to data in another country with legal basis and who asks whom](images/fig-routes.png)

**Figure 14.2.** Four formal routes with different speed and reach. Voluntary cooperation is not in the figure, since no one can be compelled by it. Denmark and Ireland do not take part in the European Investigation Order, and Denmark does not take part in the production order.

**In Sweden**, [Act 2026:1094](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-20261094-med-kompletterande-bestammelser_sfs-2026-1094/) distinguishes data sought solely to identify a user from other traffic data. A prosecutor issues the order. A European Production Order for traffic data outside that identification category or for content requires court approval. A preservation order keeps specified evidence available while the disclosure request is considered. It does not authorise disclosure.

**Read the provider’s answer critically.** It will be a table made by a system that you cannot examine. Ask for time zone, definitions of the columns, what was *not* included and whether the data was limited to a certain period. A “last login” may mean the last password entry or the last time a phone refreshed its mail.

### Personal data

The [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj) applies to most organisations. When the police or a prosecutor process personal data to investigate crime, the [Law Enforcement Directive (2016/680)](https://eur-lex.europa.eu/eli/dir/2016/680/oj) and Swedish law based on it apply instead.

| Principle | In an investigation |
| --- | --- |
| Data minimisation | Copy the relevant period, not the whole mailbox |
| Purpose limitation | Do not use case data for staff supervision |
| Proportionality | The intrusion must match the seriousness of the matter |
| Objectivity | Look for what speaks for and against the suspect |
| Presumption of innocence | Write “the account”, not “the offender” |

A breach of personal data can lead to a duty to notify under GDPR Article 33. Chapter 8 describes it beside the rules on reporting incidents. In Sweden, Dataskyddslagen (2018:218) supplements the GDPR, and Brottsdatalagen (2018:1177) is the general law for the processing of personal data by authorities that investigate crime.

### The AI Act

[Article 50 of the EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) distinguishes a provider’s duties to mark certain outputs from a deployer’s duties to disclose certain uses, including deepfakes. Check the exceptions and application dates for the use in question. A missing label tells you little about authenticity. A platform may have stripped metadata during conversion.

**Dates to remember.** Prohibited practices and the duty to ensure AI literacy have applied since 2 February 2025. Article 50 has applied since 2 August 2026, with an extension to 2 December 2026 for the marking of output from systems already on the market. For high-risk systems in Annex III, which include systems for evaluating the reliability of evidence, the date is 2 December 2027. For AI in products covered by other EU legislation it is 2 August 2028. These dates follow from the amendment that came into force on 27 July 2026. Older textbooks give earlier ones.

### Policy, standard, law and norm

A **law** is decided by a legislature and can be enforced by the state. A **standard**, such as ISO/IEC 27001, sets requirements an organisation can be certified against. A **policy** is an organisation’s own decision. A **social norm** is a shared expectation that can lead to criticism but not to punishment. Finnemore and Hollis (2020) discuss how public accusations between states can help form norms.

Relevant standards for digital evidence are ISO/IEC 27037 for collection, 27041 for methods, 27042 for analysis and 27043 for the investigation process. The series ISO 21043 covers forensic science as a whole, from the recovery of items to interpretation and reporting. Laboratories are often accredited against ISO/IEC 17025. Appendix D shows which document answers which question.

Technology also carries choices. In the Dutch childcare benefits scandal, risk scoring helped to single out families who were then wrongly pursued. Peeters and Widlak (2023) describe how rules, registers and automated decisions together shut people out. Ask who is affected by a system, who can appeal and who can explain it.

### How strongly does the evidence speak?

“Probably” and “consistent with” are read differently by different people. The standard ISO 21043-4:2025 on interpretation therefore builds on a comparison: how much more probable are the *findings* if one proposition is true than if another is? This number is the **likelihood ratio**:

LR = probability of the findings if the main proposition is true ÷ probability of the findings if the alternative is true.

In Sweden, the National Forensic Centre uses the scale in Figure 14.3.

![A scale from minus 4 to plus 4 with likelihood ratios at the borders](images/fig-nfc.png)

**Figure 14.3.** The scale of conclusions used by the Swedish National Forensic Centre.

**Worked example.** The traffic reveals a distinctive scanner setting that also appears on a laptop. Compare two propositions. Either this laptop produced the traffic or another computer in a specified reference population did. Assume the setting remained unchanged, the scanner used it on every run and the examiner could read it reliably from the trace. Under those assumptions, the probability of observing the match if this laptop was the source is 1. In a survey of 1,000 comparable computers, two used the setting. Taking 0.002 as the estimated match probability under the alternative gives LR = 1 / 0.002 = 500. This falls in grade +2 on the [NFC scale](https://polisen.se/tjanster-tillstand/bestall-forensisk-undersokning/utlatandeskala/). Explain why the reference population fits this case.

**How sure is 0.002?** Two matches are a thin basis. A 95% Wilson interval for 2 of 1,000 runs from about 0.05% to 0.73%. Put those limits into the same formula and the likelihood ratio lies between about 140 and 1,800. The uncertainty in the sample alone spans more than a factor of ten, and the choice of population comes on top of it. If *no* computer in the survey had used the setting, the estimate would have been zero and the ratio infinite, which is absurd. A small sample can show that a feature is rare. It cannot show exactly how rare. Report the size of the sample and the interval, use the cautious end for the conclusion, and do not give more digits than the data can carry.

**What would 500 mean for one laptop?** Suppose the laptop was selected independently of the setting and was initially one of 10,000 equally plausible sources. Its prior odds were 1 to 9,999. Multiplying by the likelihood ratio gives odds of 500 to 9,999, or a probability of 500 / 10,499 ≈ 4.76% under those assumptions. Different prior odds would give a different result. If the laptop was selected because it matched, the selection procedure also matters. Treating a likelihood ratio as the probability of guilt is the prosecutor’s fallacy. Even identifying the source device would leave the operator’s identity open.

For most digital traces no survey exists. Then use words, state that the assessment builds on experience, and say which observations it rests on. An invented number is worse than none.

**Bias.** The study by Sunde and Dror in Chapter 1 matters here as well. Those who had been told that the suspect was innocent observed the fewest traces. Two measures cost little. Let the examiner see only the background needed for the task, and let a second person check the most important findings without knowing the first result.

### Writing for a court

| Avoid | Write instead |
| --- | --- |
| “The suspect sent the file” | “The account anna.b sent the file at 14:02 UTC” |
| “This proves” | “This supports”, with the reason |
| “The log shows nothing” | “No record was found in the logs for 1 to 7 May” |
| “The AI identified malware” | “The tool flagged the file. We checked it by…” |

A good report contains the assignment, the material with hash values, method and tool versions, findings, other explanations, limitations and conclusion. Another expert should be able to repeat the work.

### A fraudulent request without a login

A message asks payroll to redirect a salary. The recipient reports it immediately. No money moves. The message bears a manager’s display name, but the sender used an external mailbox. Which facts support an allegation of unauthorised access?

So far, none establishes entry into the manager’s account. Preserve the headers and the payroll decision record. In Sweden, examine unauthorised access under Chapter 4, Section 9 c of the Criminal Code. Fraud raises separate questions under Chapter 9. Describe the request, any action taken and any loss separately. A legal assessment of attempt or preparation needs further facts.

### Check your knowledge

**Choose one answer.**

1.  What does a likelihood ratio of 100 mean?\
    **A.** The probability that the suspect is guilty is 99%, once all findings have been considered\
    **B.** There are 100 pieces of evidence\
    **C.** The findings are 100 times more probable under the first proposition than under the second\
    **D.** The method is wrong once in 100 cases

2.  Where is dataintrång regulated in Sweden?\
    **A.** Brottsbalken chapter 9\
    **B.** Brottsbalken chapter 4, section 9 c\
    **C.** Rättegångsbalken chapter 28, section 1\
    **D.** The GDPR

3.  How does a Swedish court treat evidence with a gap in the custody record?\
    **A.** It must reject it, unless the prosecutor can close the gap\
    **B.** It must accept it at full value\
    **C.** It sends it to the EU Court of Justice\
    **D.** It evaluates it freely and can give it less weight

4.  When does the 72-hour period for notifying a personal data breach begin?\
    **A.** When the controller becomes aware of the breach\
    **B.** When the attack began\
    **C.** When the investigation has established what was taken\
    **D.** When the police open a case

**Answer in your own words.**

5.  An act is called fraud in one country and theft in another. Does that rule out dual criminality?
6.  An organisation discovers a personal data breach on Monday at 09:00. It began the week before. When does the 72-hour period start?
7.  Rewrite: “The hacker obviously stole the database.”
8.  A colleague says evidence with a gap in the custody record can never be used in Sweden. Is that right?
9.  The setting in the worked example is found on 200 of 1,000 computers. What is the likelihood ratio, and what does the scale say?
10.  An expert says: “The likelihood ratio is 1,000, so there is a 99.9% probability that the account holder did it.” What is wrong?
11.  A Swedish investigation needs stored traffic data beyond user identification from a provider in another participating EU state. Assuming the legal conditions are met, which order could obtain the data and who must approve it?

## A request for the entire mailbox

![A request for the entire mailbox](images/6.jpeg)

*Course figure 8. Law and standards in one overview. The boxes are a teaching simplification. Check each provision in the current legal text.*

An investigator wants six months of mail to establish whether a message left a company at 14:06. The administrator offers an export immediately. What decision would you record before anyone opens the mailbox?

**Define the event.** The question concerns acceptance by the outbound relay. A message trace for the relevant interval may contain the queue identifier, recipient domain and delivery status. Start by confirming who may authorise that query and how long the trace survives. Metadata can itself contain personal data.

If the relay accepted a message and later recorded a permanent delivery failure, both facts belong in the report. An entry marked “accepted” at the first hop cannot establish delivery to the recipient’s inbox.

**A narrower request.** “Subject to approval, preserve the outbound relay entries for the specified queue ID between 14:01 and 14:11 UTC on the incident date. Exclude message bodies.” If the question later turns to the wording of the message, document the new purpose and obtain the necessary authority before expanding the search.

## Chapter 15. Integrated cases

The first case is solved step by step. The second is the capstone. The book prepares you for it, and the lab manual has the task itself.

### Case A. A community warning service under pressure

A fictional coastal town issues evacuation notices during a storm. Its public web portal slows down. A social media account claims that the outage is a protest. The emergency radio still works. You give the first technical briefing.

| Observation (five minutes) | Usual | Incident |
| --- | --- | --- |
| Incoming requests | 6,000 | 60,000 |
| Completed page loads | 5,400 | 4,800 |
| Gateway capacity used | 32% | 99% |
| Internal health checks | All passed | All passed |

The gateway clock is two minutes fast and shows saturation at 11:08 UTC. A separate, accurate monitor records the first failed public check at 11:07 UTC. The post appears at 11:09 UTC.

The town needs a tested alternative that restores service within 20 minutes and loses at most five minutes of updates. Among those that qualify, it should use the least standby energy.

| Option | Tested | Recovery | Data loss | Power |
| --- | --- | --- | --- | --- |
| Harbour | Yes | 14 min | 4 min | 4 kW |
| Hill | Yes | 18 min | 3 min | 2 kW |
| Depot | Yes | 12 min | 8 min | 1 kW |
| Mobile | No | 10 min | 2 min | 1 kW |

Try to answer four questions before you read on: How large was the effect? What could explain it? Which option do you choose? What can the town say publicly?

**Effect and time.** Assume that each incoming request is one attempt to load a page. Normally 5,400 of 6,000 attempts succeeded, or 90%. During the incident 4,800 of 60,000 did, or 8%. The rate fell by 82 percentage points. The number of completed loads fell by only 600, or 600 ÷ 5,400 ≈ 11%. In a real system the assumption seldom holds. One page can cause dozens of requests for pictures, scripts and data, so ask how the gateway counts before you divide one number by the other. Report both. The corrected order is saturation 11:06, failed check 11:07, post 11:09. The post came after the failure, but this does not show whether its author caused it.

**Explanations.** A denial-of-service attack and thousands of worried residents can look alike. The healthy internal checks point to the public entrance. Compare the time of the evacuation notice, repeated requests, completed sessions and earlier storms. Begin with aggregated data to protect residents.

**The same reasoning as a matrix.** The method from Chapter 11 makes it clear which records are worth asking for.

| Observation | A. Deliberate flood | B. Worried residents | C. Internal fault |
| --- | --- | --- | --- |
| Ten times as many requests | Fits | Fits | Does not fit |
| Internal checks pass | Fits | Fits | Fits badly |
| Post claims a protest, after the failure | Fits | Fits | Fits |
| *To collect:* do sessions load pages in a normal order? | Expect no | Expect yes | Not relevant |
| *To collect:* does the rise begin with the evacuation notice? | Not necessarily | Expect yes | Not relevant |

The first three rows remove C and nothing more. The two rows in italics can separate A from B, so they come first on the list. A and B can also be true together. An attacker may choose the hour when residents are already worried.

**Recovery.** The **recovery time objective (RTO)** is 20 minutes, and the **recovery point objective (RPO)** is five minutes. ISO 22301:2019 describes the continuity planning behind such targets. Depot loses too much data and Mobile is untested. Harbour and Hill remain. Hill uses 2 × 24 = 48 kWh per day and Harbour 96 kWh. Choose Hill, which saves 48 kWh per day. If the emergency needs a faster start, document the new priority and who decided it.

**Public statement.** “The public portal had a sharp fall in successful page loads. Radio warnings remained available. We are investigating both high public demand and possible deliberate disruption. We have not verified the online claim.”

Do not collect information about residents’ political views. The question does not require it.

### Case B. Operation Ghost Ledger

**Scenario.** An employee’s computer at a fictional company shows unusual TLS traffic. Shortly before, “IT support” had called and several login details were changed. A USB stick contains an “audit report” that may have been made with generative AI.

Your team solves this case as the capstone. The task, the material, the time plan and the assessment criteria are in the lab manual. This section prepares you for the thinking. Before you open the material, consider what each source can show and what it cannot.

| Source | Can support | Cannot support alone | Chapters |
| --- | --- | --- | --- |
| Router captures and flows | Who contacted whom, when and how much | What the encrypted traffic contained | 2 to 4, 9 |
| Snort alerts | That a rule matched certain packets | A second observation of the event. The alert and the capture come from the same packets | 3 |
| Endpoint logs | Which process ran and which account was used | Who sat at the keyboard | 5, 6, 8 |
| Voice recording | What was said in the file | Who said it, or that it is unaltered | 13 |
| The report as a PDF | Its text and its metadata | Who wrote it, or with which tool | 13 |
| Part of a disk image | Files, times and signs of local models | That a model wrote this report | 6, 13 |

The legal question follows each row: which authority was needed to obtain the source, and what weight can it have (Chapter 14)?

**What a second tool can add.** Running two independent tools on the same file is good practice. If they differ, one of them has read the file wrongly, or they count in different ways, and you have found a problem before the other side did. If they agree, you can rely more on the *processing*. You still have one observation of the event. Support for the event itself has to come from another source, such as the log of the other endpoint.

### How to build the report

**A skeleton for the report.**

1.  *Summary.* Five sentences: the question, the most important finding, its strength, the main limitation, what should be done next.
2.  *Assignment.* Who asked for what, and when. Which questions fall outside.
3.  *Material.* Each item with source, period, hash value and the authority under which it was obtained.
4.  *Method.* Tools with versions, how each was tested, clock corrections, use of AI.
5.  *Findings.* One per page, in the form from Appendix A. Observation first.
6.  *Alternatives.* The matrix, with the evidence that decided between the explanations.
7.  *Limitations.* What was missing, and what it could have changed.
8.  *Conclusion.* No new facts. The same words for strength as in the findings.

**Check before you hand in.** Take three findings at random and ask someone outside the team to find the source rows with only the report as a guide. If they cannot do it in five minutes, neither can the court.

### Prepare one finding for cross-examination

Pick the most consequential sentence in the report. One team member reads it aloud. A second locates each source. A third removes the model output and asks what remains.

| Proposed finding | Record to inspect | Limit to state |
| --- | --- | --- |
| The employee joined the call | Call ID, participant log and endpoint session | A connected account does not identify a speaker |
| The PDF came from a local model | Draft history, saved output and export times | A model cache alone shows availability |
| The alert confirms the transfer | Sensor event and matching frames | An alert derived from the same frames repeats one observation |

Revise the sentence before the hearing. Identify the examiner who checked it and keep the earlier wording in the review record.

**Questions to expect in the hearing**

- Who had access to the file between seizure and hashing?
- What is the detector’s error rate on compressed audio?
- Which finding would change if the server clock were ten minutes wrong?
- What did you find that speaks for the employee?
- Can you repeat the AI step today and get the same answer?

## Ghost Ledger at the hearing

![Ghost Ledger at the hearing](images/7.jpeg)

*Course figure 7 (module 7). The work in Operation Ghost Ledger.*

Use this short fictional extract for a rehearsal before the full capstone. The support desk clock runs 90 seconds fast. The gateway clock agrees with UTC. The identity service records only whole minutes, rounding down.

| Source | Recorded time | Event |
| --- | --- | --- |
| Desk D4 | 10:03:00 | Caller requests a reset |
| Identity I8 | 10:01 | Recovery number changed |
| Gateway G2 | 10:02:06 | TLS session begins |

**Counsel asks whether the call came first.** Correcting D4 puts the request at 10:01:30. I8 could fall anywhere from 10:01:00 up to, but excluding, 10:02:00. Either order fits. The gateway event follows both on the stated clock assumptions.

Figure 15.1 shows the corrected times.

![Three events on a time axis, where the desk record moves from 10:03:00 to 10:01:30 after correction and falls within the interval of the identity record](images/fig-ghost.png)

**Figure 15.1.** The three records after correction.

**Counsel asks who changed the number.** None of these records names the operator or links the TLS session to the change. Request the audit record for the recovery transaction, including its session identifier and authorisation method. A call recording might clarify what the caller requested. It cannot establish which account executed the change.

If you had sorted the displayed times without correcting them, you would have placed the request last. Keep the raw and corrected values side by side so that a second examiner can repeat the correction.

### Check your knowledge

**Choose one answer.**

1.  In Case A, successful requests fell from 90% to 8%. Why should the report also give the number of completed page loads?\
    **A.** Because the number fell by only about 11%, which describes the effect on residents differently\
    **B.** Because percentages are not allowed in reports\
    **C.** Because a whole number is easier for residents to remember than a percentage, and the press will ask for it\
    **D.** Because it proves an attack

2.  In Case A, Mobile has the fastest recovery and Depot uses little power. Why was neither chosen?\
    **A.** They are too expensive for a town of this size in an emergency\
    **B.** They are too far away\
    **C.** Mobile is untested and Depot loses more than five minutes of data\
    **D.** Hill is newer

3.  In the Ghost Ledger extract, the identity service rounds down to whole minutes. How should its record be placed on the time axis?\
    **A.** At 10:01:00\
    **B.** At 10:01:30, in the middle of the minute\
    **C.** It cannot be used\
    **D.** As an interval from 10:01:00 up to 10:02:00

4.  Before a hearing you find that two of your three findings come from the same packets. What do you do?\
    **A.** Keep all three, because three findings carry more weight than one\
    **B.** Say that they are one observation seen through two tools\
    **C.** Remove both\
    **D.** Let the other side discover it

**Answer in your own words.**

5.  In Case A, which two records would best separate a deliberate flood from worried residents, and what do you expect to see under each explanation?
6.  In the Ghost Ledger extract, the support desk clock turns out to be 90 seconds slow and not fast. Place D4 again. Can the call have come first?
7.  Write the finding “the employee stole the ledger” so that it can be defended in court. Name one record that would be needed to say more.
8.  A team used a language model to sort 400 alerts and reviewed only the 30 that it ranked highest. What must the report say, and how could the team test the rest?

## Appendix A. Templates

### Chain of custody form

| Field | Entry |
| --- | --- |
| Case and item number | |
| Description, serial number | |
| Collected by, place, time (UTC) | |
| Method and tool version | |
| Hash algorithm and value | |
| Storage place and seal | |

| Time (UTC) | Handed over by | Received by | Purpose | Hash checked |
| --- | --- | --- | --- | --- |
| --- | --- | --- | --- | --- |
| --- | --- | --- | --- | --- |

### AI usage log

| Field | Entry |
| --- | --- |
| Purpose of the use | |
| Model, version, supplier or local | |
| Settings, such as temperature | |
| Time (UTC) and user | |
| Input file and its hash value | |
| Exact prompt | |
| Answer, saved as file with hash value | |
| How each claim was checked | |
| Errors found | |
| Decision, made by | |

### Finding

| Field | Entry |
| --- | --- |
| Observation | |
| Source, file and line or frame number | |
| Interpretation | |
| Other explanations tested | |
| Confidence and reason | |
| What could change the conclusion | |

### Malware examination record

| Field | Entry |
| --- | --- |
| Case, item number and question to answer | |
| Path and name where the file was found, timestamps | |
| Size, type and SHA-256 | |
| Copy examined, archive and its SHA-256 | |
| Static findings, with tool and version | |
| Lab: system, snapshot, network, clock check | |
| Runs: start and end (UTC), settings, account | |
| Files, processes, registry and connections observed | |
| Conditions not tested | |
| Comparison with the case records | |

### Worked finding for comparison

**Observation.** In the Ghost Ledger extract, G2 records a TLS session at 10:02:06 UTC. I8 puts the recovery change in the preceding minute, from 10:01:00 up to 10:02:00.

**Interpretation.** Given the stated clock assumptions, the change preceded the connection by more than six and at most 66 seconds. The records contain no common transaction identifier.

**Alternative.** A scheduled application could have contacted a remote service independently of the change. Compare the destination and process with earlier runs.

**Confidence.** The order follows from the clock information in the exercise. The proposed causal link remains unsubstantiated. If the identity service clock was fast or slow, recalculate the interval before relying on the order.

**Review task.** Exchange completed forms. Ask the second examiner to locate the source rows and calculate the bounds independently. Record any difference in the treatment of the end of the minute.

## Appendix B. Answers to Check your knowledge

The answers to the first four questions in each chapter are final. The others are model answers, and yours can be right too if the reasoning holds.

### Chapter 1

1.  **D.** The log connects an address and port with a device. The person needs evidence of another kind.
2.  **A.** Open connections disappear within seconds to hours. The other three can wait.
3.  **C.** One changed bit gives a completely different value. The value says nothing about the size of the change or the reason for it.
4.  **B.** It stops writes to the drive during imaging. A live sensor and memory change by their nature.
5.  The matching hash supports that the content is unchanged. It does not show who had access during the gap. Report both.
6.  The address translation log, because it may be overwritten first and is needed to link the address to a device.
7.  Card access, work schedules, the computer used, session times and witnesses. The shared account alone names no one.
8.  Claim (a) is on the source level, (c) on the activity level and (b) on the offence level. Each needs evidence that the level before does not contain.
9.  The operator probably uses carrier-grade NAT, so many subscribers shared the address at that moment. Without the source port the operator cannot tell them apart.
10.  It is right that two files with the same MD5 value can be constructed. It is wrong that this makes an old value worthless, because the attack requires someone to prepare both files in advance. Calculate SHA-256 now, record both values and explain the difference.

### Chapter 2

1.  **A.** A display filter only selects among saved packets.
2.  **B.** SYN counts as one number, so the server expects 1001.
3.  **D.** The NAT changes the source address and port, while the sequence numbers usually stay the same.
4.  **C.** The network may have worked perfectly. The gap is in the recording, and it limits conclusions about what is absent.
5.  Addresses, ports, times and sizes are probably available. Most of the content is not.
6.  The tools change file format, order or metadata, so the file hash changes. Compare the packets themselves and document the step.
7.  Wrong placement, a capture filter, dropped packets, the wrong interface or the wrong time.
8.  The number is 6201. The first byte has number 5001, so the last has 6200, and the receiver asks for the next one.
9.  Probably not. The network card calculates checksums after the packet has been copied to the capture. A capture outside the laptop would settle it.
10.  The offset is ((5.030) + (5.031 − 0.061)) ÷ 2 = (5.030 + 4.970) ÷ 2 = 5.000 seconds, so the client is five seconds slow. The delay is 0.061 − 0.001 = 0.060 seconds, so the error is at most 0.030 seconds.

### Chapter 3

1.  **B.** A flow record summarises a conversation without its content.
2.  **D.** When real cases are rare, even a small error rate on a very large harmless group gives more false alerts than true ones.
3.  **C.** The traffic never leaves the switch, so a sensor at the edge does not see it.
4.  **A.** Regularity suggests automation. Updates and licence checks are automatic too.
5.  For example a check for new software. The supplier’s documentation, the printer’s own log or a similar printer could confirm it.
6.  The two versions may react to different traffic. Without the revision, nobody can test why the alert was raised.
7.  Source, destination, start time and outbound bytes, summed per day.
8.  Nothing about the exchange, because it never passes the sensor.
9.  1 − 0.99<sup>12</sup> ≈ 0.11, or about 11%. In nine cases of ten the attempt leaves no trace in the flow records.
10.  Of 5,000 events, one is an attack and is flagged. About 2% of the other 4,999, or 100, are also flagged. The share is 1 of 101, about 1%.
11.  The five intervals have a mean of 60 seconds. The squared deviations sum to 10, so the sample standard deviation is √(10 / 4) ≈ 1.58 seconds. The coefficient of variation is 1.58 / 60 ≈ 0.026. This regularity is consistent with automation. Five intervals alone cannot establish the process, operator or purpose.

### Chapter 4

1.  **C.** The sender must have received the answer in order to complete the handshake. A single UDP packet gives no such support.
2.  **A.** A stated gap is a finding. A filled gap without a source is a guess.
3.  **B.** SPF concerns the server and the envelope domain. DMARC adds the comparison with the visible sender.
4.  **D.** The examiner explains how it happened. The other levels need other sources and other authority.
5.  At most which network interface was used, and even that can be changed. You need an inventory and evidence of who used the device.
6.  No. A validated code signature can support the integrity of the signed code and its association with a signing credential. It cannot establish who ran the tool or whether the action was authorised.
7.  Yes. The checks concern the domain. The offender may own a similar domain or control a real mailbox.
8.  For example: “The timing fits this path better than the others we tested, but other paths cannot be excluded. Independent logs support steps one and two.”
9.  They may measure shares of different things, for example of all breaches or only of the cases where the way in was known. Check the denominator, the source and the period.
10.  That the domains which passed do not match the domain the reader sees. It may be a newsletter service that is set up wrongly, or a false sender. Look at which domain passed and whether it has a link to the visible one.
11.  The single-packet probability is 0.04 × 0.96<sup>14</sup> ≈ 0.02259. Across 40 independent packets, the probability is 1 − (1 − 0.02259)<sup>40</sup> ≈ 60%. This is the chance of observing one particular mark. It gives no assurance that the entire path can be reconstructed.

### Chapter 5

1.  **A.** The others show presence or properties. Only the process event records that it started.
2.  **D.** Absence counts only where the system would have recorded the event.
3.  **C.** The size must be below 51,200 bytes and at least two strings must be present.
4.  **B.** Poisoning happens before the model is used. Changing a file when the model is in use is evasion.
5.  Only the first: the file was present. You need a process record to say that it ran.
6.  Check whether the computer normally records processes, whether the service was running that day and how long the records are kept.
7.  The rule is too general. Choose strings that are rarer, require more of them together or add file type and size. Test again on ordinary files.
8.  It may be a compressed archive or a media file, or an installer with compressed content. Examine the file type, which part of the file has the high value, and how few functions the program imports.
9.  A record that knows both the process and the connection, such as Sysmon event 3 or a host firewall log. Otherwise another program may have made the connection.
10.  For example: “During a run of ten minutes in environment X on 4 May, the program created no files and made no connections. The program may behave differently under other conditions, which we have not tested.”

### Chapter 6

1.  **C.** Static analysis shows properties and abilities. The other statements are about events or persons.
2.  **A.** The program may have checked its surroundings. The code can show what it was looking for.
3.  **B.** The hidden text has to exist in readable form at the moment it is used.
4.  **D.** A hash search reveals only the value. An uploaded file may be downloaded by others and cannot be called back.
5.  The value then describes the file as it was found. If you calculate it later, nobody can tell whether moving, unpacking or an antivirus program changed the file on the way.
6.  The file is probably packed, because these functions are what an unpacking program needs and the high entropy fits compressed content. This does not show that it is malicious. Unpack it, if possible with the packer’s own tool, or read the unpacked code from memory after a run in the lab.
7.  Encoding with one repeated byte replaces each byte value with another. The values are as unevenly spread as before, and entropy measures only how evenly they are spread.
8.  It may have noticed the lab (change the environment or read the code for checks). It may wait for a time or a command (let it run longer, change the clock). It may lack a file, a library or an argument (look for error codes in the trace). It may also be harmless, which you can support but not prove.
9.  That the program held the name in readable form when the image was taken. You do not know from this whether the program ran on the case computer, or whether it contacted the name there.
10.  For example: “The interval in the firewall log agrees with the behaviour of the program in our test.” And: “No record from the computer shows which process made the contacts, and other programs can have the same interval.”
11.  Others may be able to download the file, which can reveal personal data or the investigation. The attacker may see that the file has been found. Search for the hash value instead, or use an isolated sandbox of your own.

### Chapter 7

1.  **D.** A reliable source can be wrong, and an unreliable one can be right. That is why there are two grades.
2.  **A.** Hash values and addresses are changed in minutes. Working methods take time to learn.
3.  **C.** TLP is a marking for sharing and says nothing about severity or truth.
4.  **B.** Search engines and researchers scan the internet too. The contact is a good lead, but not proof of a crime.
5.  Who uses the address now, whether newer reports exist, what traffic you have to it and what a wrong block would cost.
6.  Do not pass it on. Ask the sender for permission or for a version that may be shared.
7.  It weakens the hypothesis for the period and systems you covered, and it may reveal logs that are missing. Write down both.
8.  For example B3: usually reliable source, possibly true content. Confirmation from an independent source, not from someone who quotes the same report, would raise the second figure.
9.  90 × (1 − 20 ÷ 60) = 60.
10.  The rule covers one variant of one technique. Persistence is a tactic with many techniques. Ask how the rule was tested and which others have been used against organisations like yours.

### Chapter 8

1.  **B.** The event time describes what happened. The arrival time helps you to notice delays and wrong clocks.
2.  **A.** The older syslog format has neither, so you must establish them in another way.
3.  **C.** Overlap means that both orders remain possible.
4.  **D.** An administrator account on the computer often has the right to delete its logs. It should have no such right on the log server.
5.  23:40 UTC on 2 March.
6.  Events from that hour arrive late and get the wrong time and order. Use the time set by the source, if it exists.
7.  Only that activity was present by 1 June. Earlier entries may have been deleted, so look for sources with longer storage.
8.  With 3 seconds, A lies between 10:00:01 and 10:00:07 and B between 10:00:08 and 10:00:10, so A came first. With 5 seconds, A may be as late as 10:00:09 and the intervals overlap, so the order is unresolved.
9.  The year and the time zone of the router. How accurate its clock was is a third question.
10.  An early warning, no later than Friday at 11:00. The final report is due one month after the notification, unless the incident is still going on.

### Chapter 9

1.  **B.** The server name is sent in clear text. In TLS 1.3 the certificate is encrypted.
2.  **C.** The first knows the user and the last knows the destination. An observer who sees both ends can compare times.
3.  **D.** Names have to come from other sources, such as an exchange that knows its customers.
4.  **A.** Encryption moves the point where the queries can be read. It does not remove it.
5.  Anyone who changes the file on the way can change the hash value too. Send it through another channel or use a signature.
6.  The local network and the internet provider lose sight of them. The operator of the DNS service still sees them.
7.  Steganography could. So could higher quality, less compression or extra metadata. Size alone proves nothing.
8.  Probably the same controller. Reservation: joint privacy transactions combine inputs from several people.
9.  Sara sends 5<sup>4</sup> mod 23 = 4 and Ali sends 5<sup>3</sup> mod 23 = 10. The shared number is 10<sup>4</sup> mod 23 = 18, the same as 4<sup>3</sup> mod 23.
10.  That the client contacted an address at this time and that the readable name was that of the provider. The inner name may have been another, or the field may be a false one sent for compatibility.
11.  The common inputs had to be signed with both keys. Which output is change is a guess from habits, such as a new address and a small amount, and wallets differ.

### Chapter 10

1.  **D.** This is data leakage. The score then says little about new sessions.
2.  **B.** Precision is the share of alerts that were right. Recall and sensitivity are the share of real cases that were found.
3.  **A.** The fall suggests that it learnt the surroundings. Look for what differs, and report both figures.
4.  **C.** It explains the model, not the world outside it.
5.  For example packet size, time between packets and total duration.
6.  It keeps the same day and session from appearing in both sets and is closer to real use, where the model meets later traffic.
7.  Tool validation asks whether a tool gives correct and repeatable results for a known input. Model validation asks how often the model is wrong on new data of the relevant kind.
8.  The number of independent examples is closer to eight than to 100,000. Ask for a test in which whole computers were kept out of training, and for the result per computer.
9.  A adds 0.4 when first and 0.6 when second, so its value is 0.5. B adds 0.2 or 0.4, so its value is 0.3. The sum 0.2 + 0.5 + 0.3 is 1.0.
10.  They identify the session. With flows from every session in the training data, the model can look up the label of the session. For an unseen session there is nothing to look up.

### Chapter 11

1.  **A.** Copies repeat the same source. Count origins and not posts.
2.  **B.** Experts check who stands behind a page before they spend time on its content.
3.  **C.** Evidence that fits everything cannot separate the explanations.
4.  **D.** Missing metadata is normal. Look at the content of the image instead.
5.  They observed the event separately, so an error in one does not carry over to the other. A copy repeats the same error.
6.  Most services remove the position, and many cameras never store it.
7.  The office’s address, the time, your browser type and which pages interested you.
8.  Tan h is 1, so the sun stands at 45°. That does not fit with midwinter in Stockholm at any hour, so the date or the place is wrong, or the measurement is.
9.  It can be mentioned as part of the material, but it does not support the conclusion. Say so, since readers easily count it as support.
10.  The log records a certificate or precertificate for the name. Preserve the entry and its timestamp, check registration and DNS records and search authorised local logs for contact. The entry alone identifies neither the operator nor a visit.

### Chapter 12

1.  **A.** A claim without a source row is not a finding. The error belongs in the record, since it says something about the tool.
2.  **C.** The model reads data and instructions in the same channel and can confuse them.
3.  **B.** A right that the agent does not have cannot be misused, whatever the text tells it.
4.  **D.** More events are flagged, both real and harmless ones.
5.  Precision is 30 of 40, or 75%. Recall is 30 of 50, or 60%.
6.  Record both answers with version, settings and time. Use neither until its claims have been checked against the log.
7.  Otherwise a faulty or manipulated agent can hide what it did.
8.  The decision boundary is 500 / (500 + 9,500) = 5%. Above 5%, an alert has lower expected cost under the stated assumptions. At exactly 5%, the two actions have equal expected cost.
9.  It flags 80 real cases and 90 others. Precision is 80 ÷ 170, or 47%.
10.  The policy gateway, which does not allow the action or waits for a named person. The instruction to the agent is text in the same channel as the attack, so it can be overridden. A right that does not exist cannot be used.

### Chapter 13

1.  **C.** The score is an output from a model. Without error rates for this kind of material it cannot be weighed.
2.  **A.** The signature protects the claim. A staged scene can also be signed.
3.  **D.** The control does not depend on whether anyone notices the false voice.
4.  **B.** Availability is not use. Look for prompts, saved output and times.
5.  The tool’s name, version and score, its known error rates for this kind of file and that the score is not a probability that the event took place. Then the independent evidence.
6.  A valid signature supports the integrity of the signed claim. Check the credential and asset binding separately. The scene may still have been staged.
7.  That a model was present. Not that it was used, or that it wrote the report.
8.  In 100 recordings, 9 false ones are flagged and 9 genuine ones. Half are false, so the flag alone decides nothing.
9.  That the file has not changed since it was signed with this key, and that we could not establish who controls the key. The origin is not supported by a trusted party.
10.  They may have sat in the same office or used the same company VPN. The VPN log, the door access log or the meeting service’s list of clients can test it.

### Chapter 14

1.  **C.** The figure is about the findings, given each proposition. It is not the probability of the proposition.
2.  **B.** Chapter 9 deals with fraud, and chapter 28 of Rättegångsbalken with searches.
3.  **D.** Sweden has free evaluation of evidence. The gap should be explained, not hidden.
4.  **A.** The clock starts with awareness. An early notification can be completed later.
5.  No. What matters is whether the act is a crime in both countries, not what it is called.
6.  The awareness clock starts on Monday at 09:00. If GDPR Article 33 requires notification, the controller should notify without undue delay and, where feasible, within 72 hours, by Thursday at 09:00 assuming no clock change. Explain any delay.
7.  For example: “At 14:02 UTC the account db_admin exported the table customers. We have not established who used the account.”
8.  No. The court evaluates the evidence freely. The gap can reduce its weight.
9.  LR = 1 / 0.2 = 5. The match is five times as probable under the first proposition in this example. The NFC scale places that value in grade 0, below its threshold for positive verbal support.
10.  The expert has turned the condition around. The figure says how much more probable the findings are under one proposition. The probability of the proposition also depends on all other evidence and is for the court. The proposition also speaks about a person, although the evidence concerned an account.
11.  A European Production Order can seek disclosure. Under Swedish Act 2026:1094, a prosecutor issues the order and a court must approve it for the traffic data described here. A separate preservation order can guard against deletion.

### Chapter 15

1.  **A.** The two measures answer different questions. Reporting only one would mislead.
2.  **C.** The requirements come first. Energy only decides between options that meet them.
3.  **D.** The record is compatible with every moment in that minute. An exact point would claim more than the source does.
4.  **B.** Two tools that read the same data can reveal errors in parsing or calculation, so the check has a value. But their agreement is not a second observation of the event. Say so before someone else does.
5.  The order in which each session loads pages, and the start of the rise compared with the evacuation notice. Residents load pages in a normal order, and the rise begins with the notice. A flood often repeats one request, and its start need not follow the notice. Both explanations can be true at the same time.
6.  The corrected time is 10:03:00 + 90 seconds = 10:04:30. The call then came after both the change of the number, no later than 10:02:00, and the TLS session at 10:02:06. The result turns around, which shows why the direction of a clock error must be documented.
7.  For example: “A session under the employee’s account copied the file ledger.xlsx to a USB device at 16:42 UTC. We have not established who used the account.” Door access, a camera or a second login factor could connect a person with the session.
8.  That 370 alerts were not reviewed by a person, how the model ranked them, and with which version and settings. The team can draw a random sample from the 370, review it and report how many real cases were found there, with an interval for the uncertainty.

## Appendix C. From the teaching modules to this book

The course figures keep the numbers of the original seven teaching modules. The table shows where each module is treated. The lab manual has a similar table for the lab numbers.

| Teaching module | Chapters | Main question |
| --- | --- | --- |
| 1. Evidence and instruments | 1 to 3 | Is the capture preserved, and is the sensor documented? |
| 2. Classical investigation | 3, 4, 7, 8 | Which path does the evidence support, and what else fits? |
| 3. Encrypted traffic | 9, 10 | What was observed, and what was predicted? |
| 4. AI in investigations | 12 | Can a decision that a model took part in be checked? |
| 5. AI-enabled crime and malware | 5, 6, 13 | What did the program or the message do? |
| 6. New evidence problems | 11, 13, 14 | Where does a claim come from, and is it authentic? |
| 7. Ghost Ledger | 15 | Does the finding hold when it is questioned? |

### Assessment

| Assessment | Preparation in this book |
| --- | --- |
| Quizzes | *Check your knowledge* in every chapter |
| Critical literature review | Chapters 10 and 12, and the research list |
| Essay on ethics and admissibility | Chapters 1, 7, 13 and 14 |
| Practical work and case report | Chapter 15 and the lab manual |

## Appendix D. Which document answers which question?

Standards and laws change. The table shows the state on 1 January 2027. Look for a newer edition before you cite.

### Standards and guidance

| Question | Document |
| --- | --- |
| How do I identify, collect and preserve digital evidence? | ISO/IEC 27037, SWGDE 18-F-002, RFC 3227 |
| Is my method fit for the purpose? | ISO/IEC 27041, SWGDE 18-Q-001 |
| How do I analyse and interpret? | ISO/IEC 27042, ISO 21043-4 |
| How does the whole investigation process fit together? | ISO/IEC 27043, NIST SP 800-86 |
| How reliable are the usual techniques? | NIST IR 8354 |
| How do I organise incident response? | NIST SP 800-61 Rev. 3, ISO/IEC 27035 |
| How do I handle malware incidents and samples? | NIST SP 800-83 Rev. 1, ISO/IEC 27037, MITRE ATT&CK |
| How do I plan logging? | Joint guidance on event logging (2024), RFC 5424, RFC 6302 |
| How do I share information about threats? | NIST SP 800-150, STIX and TAXII 2.1, TLP 2.0 |
| Which words do I use for probability and confidence? | ICD 203 |
| How do I assess risk? | ISO/IEC 27005:2022, CVSS |
| How do I read flow data? | RFC 7011 |
| What is protected in TLS and QUIC? | RFC 9846, RFC 9849, RFC 9000, RFC 9001 |
| How is a sender checked in email? | RFC 7208 (SPF), RFC 6376 (DKIM), RFC 9989 (DMARC) |
| How do I document an AI system? | NIST AI RMF, ISO/IEC 42001, ISO/IEC 23894 |
| How do I investigate open sources? | Berkeley Protocol, ISO 28500 (WARC) |
| How is the origin of media recorded? | C2PA specification |

### Law

| Subject | EU and international | Sweden |
| --- | --- | --- |
| Computer crime | Budapest Convention, Directive 2013/40/EU | Brottsbalken 4:9 c, chapter 9 |
| Search and secret measures | ECHR Article 8 | Rättegångsbalken chapters 27 and 28, act 2020:62 |
| Stored traffic data | EU Court of Justice case law | Act 2022:482, chapter 9 |
| Evidence across borders | Regulation 2023/1543, Directive 2023/1544, Directive 2014/41/EU | Act 2026:1094 |
| Personal data | GDPR, Directive 2016/680 | Dataskyddslagen (2018:218), Brottsdatalagen (2018:1177) |
| Incident reporting | NIS2, DORA, Cyber Resilience Act | Cybersäkerhetslagen (2025:1506), MCFFS 2026:8 |
| Artificial intelligence | AI Act, amended in July 2026 | Directly applicable |
| Crypto-assets | Regulation 2023/1113 | Directly applicable |

## Appendix E. Formula sheet

Use the definitions and assumptions in the cited chapters. For ratios, check the denominator before calculating. Report undefined values explicitly.

| What | Formula | Chapter |
| --- | --- | --- |
| Storage for full capture | bytes per day ≈ average captured bits per second × 86,400 / 8, before file overhead | 2 |
| Entropy | H = −Σ p log<sub>2</sub> p | 3, 5 |
| Coefficient of variation | CV = standard deviation ÷ mean | 3 |
| Share of true alerts (Bayes) | b·R ÷ (b·R + (1 − b)·F), where b is the base rate, R recall and F false positive rate | 3 |
| Probabilistic packet marking | q = p(1 − p)<sup>d−1</sup>. Chance of seeing that mark at least once in n independent packets = 1 − (1 − q)<sup>n</sup> | 4 |
| Ageing of an indicator | score = base × max(0, 1 − (t / τ)<sup>1/δ</sup>) | 7 |
| Clock correction | true time = recorded time − amount by which the clock is fast | 8 |
| Precision and recall | TP ÷ (TP + FP) and TP ÷ (TP + FN) | 12 |
| F1 for one class | 2 × precision × recall ÷ (precision + recall) | 10, 12 |
| Alert threshold | raise an alert when p > C<sub>FP</sub> ÷ (C<sub>FP</sub> + C<sub>FN</sub>) | 12 |
| Softmax with temperature | pᵢ = exp(zᵢ / T) / Σⱼ exp(zⱼ / T), T > 0 | 12 |
| Height of the sun | tan h = height ÷ length of shadow | 11 |
| Likelihood ratio | probability of the findings under one proposition ÷ under the other | 14 |

## Glossary

| Term | Meaning |
| --- | --- |
| ACH | Analysis of competing hypotheses: a matrix that tests several explanations at once |
| Admiralty code | Two-part grading of a source and its information |
| ARP | Links IP addresses to MAC addresses on a local network |
| AUC | Area under the ROC curve; 0.5 is guessing and 1 is perfect |
| Base rate | How common something is before the test |
| Baseline | Description of normal activity |
| Beacon | Regular contact from an infected device |
| C2 | Command and control |
| C2PA | Standard for signed information about origin |
| CGN | Carrier-grade network address translation: many subscribers share one public address |
| CGNAT | Address translation at the operator, where many customers share one address |
| Chain of custody | Record of who handled the evidence, when and why |
| Confidence | How good the basis for an assessment is, as opposed to how probable the event is |
| CVSS | Score for the severity of a vulnerability |
| Data leakage | Information from the test data reaches the training |
| Designated establishment | The address in the EU to which orders under the e-Evidence Regulation are sent, for providers established there |
| Distribution shift | New data differs from the data the model was trained on |
| DKIM, SPF and DMARC | Three checks of the domain behind an email |
| Dwell time | Time from intrusion to detection |
| Dynamic analysis | Examination of a program while it runs in an isolated environment |
| ECH | Encrypts the server name in the TLS handshake |
| ELF and PE | File formats for programs, libraries and related objects. PE is used in Windows, ELF in Linux and several other systems |
| Entropy | Measure of how evenly the values in a file or string are spread |
| Five-tuple | Two addresses, two ports and a protocol |
| Forward secrecy | Temporary keys protect old recordings if a long-term key is taken later |
| Hallucination | Unsupported claim from a language model |
| Honeytoken | False object whose only use is to reveal an intruder |
| Import table | List of system functions that a program asks for by name |
| IOC and IOA | Trace of a compromise, and sign of ongoing attack behaviour |
| JA3 and JA4 | Short fingerprints of the first message in a TLS handshake |
| Likelihood ratio | How much more probable the findings are under one proposition than under another |
| Macro F1 | Average F1 with equal weight for each class |
| Memory forensics | Examination of a copy of a computer’s working memory |
| MLA | Mutual legal assistance between states |
| NAT | Several devices share one public address |
| Packer | Tool that compresses or encrypts a program and unpacks it in memory |
| PCAP | File with captured packets |
| Precision | Share of alerts that were right |
| Process injection | Placing code in another running process |
| Prompt injection | Text in the data that a language model takes for an instruction |
| RDAP | Successor to WHOIS for registration data |
| Recall | Share of real cases that were found |
| ROC curve | Recall against false positive rate at every threshold |
| RTO and RPO | Time to restore, and data loss that can be accepted |
| Sandbox | Isolated environment that runs a program and records its behaviour |
| SIEM | Collects and correlates logs |
| Snap length | How many bytes of each packet are saved |
| SNI | Server name in the TLS handshake |
| Static analysis | Examination of a program without running it |
| STIX and TAXII | Format and transport for threat information |
| TLP | Marking for how information may be shared |
| Transposed conditional | To confuse the probability of the findings with the probability of guilt |
| TTP | Tactics, techniques and procedures |
| WARC | Archive format for web pages |
| YARA | Rule language for finding files that share patterns |

## References

The list follows APA 7. Research and reports are from 2016 or later, with one exception. *Foundational works* introduced ideas that the book uses and are cited where the idea is explained. Standards, laws and court decisions follow another rule: the edition in force is the one to cite, whatever its age. Those from before 2016 are collected in a table at the end. Preprints are marked as such, and no published version was found for them when the list was checked. Retrieval dates are given for pages that change.

**Textbooks**

- Kävrestad, J., Birath, M., & Clarke, N. (2024). *Fundamentals of digital forensics* (3rd ed.). Springer.
- Messier, R. (2017). *Network forensics*. Wiley.
- Yar, M., & Steinmetz, K. F. (2023). *Cybercrime and society*. Sage.

**Foundational works**

- Axelsson, S. (2000). The base-rate fallacy and the difficulty of intrusion detection. *ACM Transactions on Information and System Security*, *3*(3), 186–205. https://doi.org/10.1145/357830.357849
- Bianco, D. J. (2013, March 1). *The Pyramid of Pain*. Enterprise Detection & Response. https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html
- Caltagirone, S., Pendergast, A., & Betz, C. (2013). *The Diamond Model of intrusion analysis*. Center for Cyber Intelligence Analysis and Threat Research.
- Cohen, F. (1987). Computer viruses: Theory and experiments. *Computers & Security*, *6*(1), 22–35. https://doi.org/10.1016/0167-4048(87)90122-2
- Davidoff, S., & Ham, J. (2012). *Network forensics: Tracking hackers through cyberspace*. Prentice Hall.
- Denning, D. E. (1987). An intrusion-detection model. *IEEE Transactions on Software Engineering*, *SE-13*(2), 222–232. https://doi.org/10.1109/tse.1987.232894
- Diffie, W., & Hellman, M. (1976). New directions in cryptography. *IEEE Transactions on Information Theory*, *22*(6), 644–654. https://doi.org/10.1109/tit.1976.1055638
- Heuer, R. J. (1999). *Psychology of intelligence analysis*. Center for the Study of Intelligence, Central Intelligence Agency.
- Hutchins, E. M., Cloppert, M. J., & Amin, R. M. (2011). *Intelligence-driven computer network defense informed by analysis of adversary campaigns and intrusion kill chains*. Lockheed Martin.
- Lamport, L. (1978). Time, clocks, and the ordering of events in a distributed system. *Communications of the ACM*, *21*(7), 558–565. https://doi.org/10.1145/359545.359563
- Palmer, G. (2001). *A road map for digital forensic research* (DTR-T001-01). Digital Forensic Research Workshop.
- Ptacek, T. H., & Newsham, T. N. (1998). *Insertion, evasion, and denial of service: Eluding network intrusion detection*. Secure Networks.
- Savage, S., Wetherall, D., Karlin, A., & Anderson, T. (2000). Practical network support for IP traceback. In *Proceedings of the Conference on Applications, Technologies, Architectures, and Protocols for Computer Communication* (pp. 295–306). https://doi.org/10.1145/347059.347560
- Sommer, R., & Paxson, V. (2010). Outside the closed world: On using machine learning for network intrusion detection. In *2010 IEEE Symposium on Security and Privacy* (pp. 305–316). https://doi.org/10.1109/sp.2010.25
- Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association*, *22*(158), 209–212. https://doi.org/10.1080/01621459.1927.10502953
- Zhang, Y., & Paxson, V. (2000). Detecting stepping stones. In *Proceedings of the 9th USENIX Security Symposium*. USENIX Association.

**Research**

- Aczel, T., Vettor, L., Plesner, A., & Wattenhofer, R. (2025). *The unwinnable arms race of AI image detection* (arXiv:2509.21135; preprint). arXiv. https://arxiv.org/abs/2509.21135
- Afianian, A., Niksefat, S., Sadeghiyan, B., & Baptiste, D. (2019). Malware dynamic analysis evasion techniques: A survey. *ACM Computing Surveys*, *52*(6), 1–28. https://doi.org/10.1145/3365001
- Aghakhani, H., Gritti, F., Mecca, F., Lindorfer, M., Ortolani, S., Balzarotti, D., Vigna, G., & Kruegel, C. (2020). When malware is packin’ heat; limits of machine learning classifiers based on static analysis features. In *Proceedings 2020 Network and Distributed System Security Symposium*. https://doi.org/10.14722/ndss.2020.24310
- Alahmadi, B. A., Axon, L., & Martinovic, I. (2022). 99% false positives: A qualitative study of SOC analysts’ perspectives on security alarms. In *Proceedings of the 31st USENIX Security Symposium*. USENIX Association. https://www.usenix.org/conference/usenixsecurity22/presentation/alahmadi
- Alwhbi, I. A., Zou, C. C., & Alharbi, R. N. (2024). Encrypted network traffic analysis and classification utilizing machine learning. *Sensors*, *24*(11), Article 3509. https://doi.org/10.3390/s24113509
- Anderson, B., & McGrew, D. (2017). Machine learning for encrypted malware traffic classification: Accounting for noisy labels and non-stationarity. In *Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 1723–1732). https://doi.org/10.1145/3097983.3098163
- Apruzzese, G., Laskov, P., & Schneider, J. (2023). SoK: Pragmatic assessment of machine learning for network intrusion detection. In *2023 IEEE 8th European Symposium on Security and Privacy (EuroS&P)* (pp. 592–614). https://doi.org/10.1109/eurosp57164.2023.00042
- Arp, D., Quiring, E., Pendlebury, F., Warnecke, A., Pierazzi, F., Wressnegger, C., Cavallaro, L., & Rieck, K. (2022). Dos and don’ts of machine learning in computer security. In *Proceedings of the 31st USENIX Security Symposium*. USENIX Association. https://www.usenix.org/conference/usenixsecurity22/presentation/arp
- Biggio, B., & Roli, F. (2018). Wild patterns: Ten years after the rise of adversarial machine learning. *Pattern Recognition*, *84*, 317–331. https://doi.org/10.1016/j.patcog.2018.07.023
- Breitinger, F., Hilgert, J.-N., Hargreaves, C., Sheppard, J., Overdorf, R., & Scanlon, M. (2024). DFRWS EU 10-year review and future directions in digital forensic research. *Forensic Science International: Digital Investigation*, *48*, Article 301685. https://doi.org/10.1016/j.fsidi.2023.301685
- Case, A., & Richard, G. G. (2017). Memory forensics: The path forward. *Digital Investigation*, *20*, 23–33. https://doi.org/10.1016/j.diin.2016.12.004
- Casey, E. (2020). Standardization of forming and expressing preliminary evaluative opinions on digital evidence. *Forensic Science International: Digital Investigation*, *32*, Article 200888. https://doi.org/10.1016/j.fsidi.2019.200888
- Chandra, N. A., Lee, H., Murtfeldt, R., Qiu, L., Karmakar, A., Tanumihardja, E., Farhat, K., Caffee, B., Lee, C., Choi, J., Paik, S., Kim, A., & Etzioni, O. (2025). *Deepfake-Eval-2024: A multi-modal in-the-wild benchmark of deepfakes circulated in 2024* (arXiv:2503.02857; preprint). arXiv. https://arxiv.org/abs/2503.02857
- Chen, X.-Y., Han, L., Zhan, D.-C., & Ye, H.-J. (2025). MIETT: Multi-instance encrypted traffic transformer for encrypted traffic classification. *Proceedings of the AAAI Conference on Artificial Intelligence*, *39*(15), 15922–15929. https://doi.org/10.1609/aaai.v39i15.33748
- Cherubin, G., Jansen, R., & Troncoso, C. (2022). Online website fingerprinting: Evaluating website fingerprinting attacks on Tor in the real world. In *Proceedings of the 31st USENIX Security Symposium*. USENIX Association. https://www.usenix.org/conference/usenixsecurity22/presentation/cherubin
- Chesney, B., & Citron, D. (2019). Deep fakes: A looming challenge for privacy, democracy, and national security. *California Law Review*, *107*(6), 1753–1820. https://doi.org/10.2139/ssrn.3213954
- Chouldechova, A. (2017). Fair prediction with disparate impact: A study of bias in recidivism prediction instruments. *Big Data*, *5*(2), 153–163. https://doi.org/10.1089/big.2016.0047
- Clausen, H., Gibson, M. S., & Aspinall, D. (2020). Evading stepping-stone detection with enough chaff. In *Network and System Security* (pp. 431–446). Springer. https://doi.org/10.1007/978-3-030-65745-1_26
- Curtis, J., & Oxburgh, G. (2023). Understanding cybercrime in ‘real world’ policing and law enforcement. *The Police Journal*, *96*(4), 573–592. https://doi.org/10.1177/0032258x221107584
- Dhami, M. K., Belton, I. K., & Mandel, D. R. (2019). The “analysis of competing hypotheses” in intelligence analysis. *Applied Cognitive Psychology*, *33*(6), 1080–1090. https://doi.org/10.1002/acp.3550
- Egloff, F. J., & Smeets, M. (2023). Publicly attributing cyber attacks: A framework. *Journal of Strategic Studies*, *46*(3), 502–533. https://doi.org/10.1080/01402390.2021.1895117
- Engelen, G., Rimmer, V., & Joosen, W. (2021). Troubleshooting an intrusion detection dataset: The CICIDS2017 case study. In *2021 IEEE Security and Privacy Workshops (SPW)* (pp. 7–12). https://doi.org/10.1109/spw53761.2021.00009
- Finnemore, M., & Hollis, D. B. (2020). Beyond naming and shaming: Accusations and international law in cybersecurity. *European Journal of International Law*, *31*(3), 969–1003. https://doi.org/10.1093/ejil/chaa056
- Franco, C., Little, R. J. A., Louis, T. A., & Slud, E. V. (2019). Comparative study of confidence intervals for proportions in complex sample surveys. *Journal of Survey Statistics and Methodology*, *7*(3), 334–364. https://doi.org/10.1093/jssam/smy019
- Franco, J., Aris, A., Canberk, B., & Uluagac, A. S. (2021). A survey of honeypots and honeynets for Internet of Things, Industrial Internet of Things, and cyber-physical systems. *IEEE Communications Surveys & Tutorials*, *23*(4), 2351–2383. https://doi.org/10.1109/comst.2021.3106669
- Frank, J., Eisenhofer, T., Schönherr, L., Fischer, A., Kolossa, D., & Holz, T. (2020). Leveraging frequency analysis for deep fake image recognition. In *Proceedings of the 37th International Conference on Machine Learning* (PMLR Vol. 119, pp. 3247–3258). https://proceedings.mlr.press/v119/frank20a.html
- Galloro, N., Polino, M., Carminati, M., Continella, A., & Zanero, S. (2022). A systematical and longitudinal study of evasive behaviors in Windows malware. *Computers & Security*, *113*, Article 102550. https://doi.org/10.1016/j.cose.2021.102550
- Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé, H., III, & Crawford, K. (2021). Datasheets for datasets. *Communications of the ACM*, *64*(12), 86–92. https://doi.org/10.1145/3458723
- Goodfellow, I., Pouget-Abadie, J., Mirza, M., Xu, B., Warde-Farley, D., Ozair, S., Courville, A., & Bengio, Y. (2020). Generative adversarial networks. *Communications of the ACM*, *63*(11), 139–144. https://doi.org/10.1145/3422622
- Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T., & Fritz, M. (2023). Not what you’ve signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection. In *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security* (pp. 79–90). https://doi.org/10.1145/3605764.3623985
- Hazell, J. (2023). *Spear phishing with large language models* (arXiv:2305.06972; preprint). arXiv. https://arxiv.org/abs/2305.06972
- Heiding, F., Lermen, S., Kao, A., Mayrink Verdun, C., Schneier, B., & Vishwanath, A. (2026). Evaluating large language models’ ability to automate spear phishing. *Expert Systems with Applications*, *314*, Article 131546. https://doi.org/10.1016/j.eswa.2026.131546
- Horsman, G. (2019). Tool testing and reliability issues in the field of digital forensics. *Digital Investigation*, *28*, 163–175. https://doi.org/10.1016/j.diin.2019.01.009
- Iklody, A., Wagener, G., Dulaunoy, A., Mokaddem, S., & Wagner, C. (2018). *Decaying indicators of compromise* (arXiv:1803.11052; preprint). arXiv. https://arxiv.org/abs/1803.11052
- Kalai, A. T., Nachum, O., Vempala, S. S., & Zhang, E. (2025). *Why language models hallucinate* (arXiv:2509.04664; preprint). arXiv. https://arxiv.org/abs/2509.04664
- Kapoor, S., & Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. *Patterns*, *4*(9), Article 100804. https://doi.org/10.1016/j.patter.2023.100804
- Karunanayake, I., Ahmed, N., Malaney, R., Islam, R., & Jha, S. K. (2021). De-anonymisation attacks on Tor: A survey. *IEEE Communications Surveys & Tutorials*, *23*(4), 2324–2350. https://doi.org/10.1109/comst.2021.3093615
- Khan, S., Gani, A., Wahab, A. W. A., Shiraz, M., & Ahmad, I. (2016). Network forensics: Review, taxonomy, and open challenges. *Journal of Network and Computer Applications*, *66*, 214–235. https://doi.org/10.1016/j.jnca.2016.03.005
- Khraisat, A., Gondal, I., Vamplew, P., & Kamruzzaman, J. (2019). Survey of intrusion detection systems: Techniques, datasets and challenges. *Cybersecurity*, *2*(1), Article 20. https://doi.org/10.1186/s42400-019-0038-7
- Küchler, A., Mantovani, A., Han, Y., Bilge, L., & Balzarotti, D. (2021). Does every second count? Time-based evolution of malware behavior in sandboxes. In *Proceedings 2021 Network and Distributed System Security Symposium*. https://doi.org/10.14722/ndss.2021.24475
- Latzo, T., Palutke, R., & Freiling, F. (2019). A universal taxonomy and survey of forensic memory acquisition techniques. *Digital Investigation*, *28*, 56–69. https://doi.org/10.1016/j.diin.2019.01.001
- Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, *4*(7), Article 100779. https://doi.org/10.1016/j.patter.2023.100779
- Lin, X., Xiong, G., Gou, G., Li, Z., Shi, J., & Yu, J. (2022). ET-BERT: A contextualized datagram representation with pre-training transformers for encrypted traffic classification. In *Proceedings of the ACM Web Conference 2022* (pp. 633–642). https://doi.org/10.1145/3485447.3512217
- Liu, S., Li, C., Qiu, J., Huang, F., Chen, Z., Zhang, L., Hei, Y., Zhu, J., & Zhang, X. (2026). The scales of Justitia: A comprehensive survey on safety evaluation of LLMs. *Information Fusion*, *136*, Article 104579. https://doi.org/10.1016/j.inffus.2026.104579
- Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. In *Advances in Neural Information Processing Systems 30* (pp. 4765–4774). https://proceedings.neurips.cc/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html
- Mantovani, A., Aonzo, S., Ugarte-Pedrero, X., Merlo, A., & Balzarotti, D. (2020). Prevalence and impact of low-entropy packing schemes in the malware ecosystem. In *Proceedings 2020 Network and Distributed System Security Symposium*. https://doi.org/10.14722/ndss.2020.24297
- Martín-Pérez, M., Rodríguez, R. J., & Breitinger, F. (2021). Bringing order to approximate matching: Classification and attacks on similarity digest algorithms. *Forensic Science International: Digital Investigation*, *36*, Article 301120. https://doi.org/10.1016/j.fsidi.2021.301120
- Meiklejohn, S., Pomarole, M., Jordan, G., Levchenko, K., McCoy, D., Voelker, G. M., & Savage, S. (2016). A fistful of Bitcoins: Characterizing payments among men with no names. *Communications of the ACM*, *59*(4), 86–93. https://doi.org/10.1145/2896384
- Mitchell, M., Wu, S., Zaldivar, A., Barnes, P., Vasserman, L., Hutchinson, B., Spitzer, E., Raji, I. D., & Gebru, T. (2019). Model cards for model reporting. In *Proceedings of the Conference on Fairness, Accountability, and Transparency* (pp. 220–229). https://doi.org/10.1145/3287560.3287596
- Möser, M., & Narayanan, A. (2022). Resurrecting address clustering in Bitcoin. In *Financial Cryptography and Data Security* (pp. 386–403). Springer. https://doi.org/10.1007/978-3-031-18283-9_19
- Müller, N., Czempin, P., Diekmann, F., Froghyar, A., & Böttinger, K. (2022). Does audio deepfake detection generalize? In *Interspeech 2022* (pp. 2783–2787). https://doi.org/10.21437/interspeech.2022-108
- Naik, N., Jenkins, P., Grace, P., & Song, J. (2022). Comparing attack models for IT systems: Lockheed Martin’s Cyber Kill Chain, MITRE ATT&CK framework and Diamond Model. In *2022 IEEE International Symposium on Systems Engineering (ISSE)* (pp. 1–7). https://doi.org/10.1109/isse54508.2022.10005490
- Or-Meir, O., Nissim, N., Elovici, Y., & Rokach, L. (2019). Dynamic malware analysis in the modern era: A state of the art survey. *ACM Computing Surveys*, *52*(5), 1–48. https://doi.org/10.1145/3329786
- Peeters, R., & Widlak, A. C. (2023). Administrative exclusion in the infrastructure‐level bureaucracy: The case of the Dutch daycare benefit scandal. *Public Administration Review*, *83*(4), 863–877. https://doi.org/10.1111/puar.13615
- Pendlebury, F., Pierazzi, F., Jordaney, R., Kinder, J., & Cavallaro, L. (2019). TESSERACT: Eliminating experimental bias in malware classification across space and time. In *Proceedings of the 28th USENIX Security Symposium* (pp. 729–746). USENIX Association. https://www.usenix.org/conference/usenixsecurity19/presentation/pendlebury
- Qin, T., Cheng, G., Zhou, Y., Chen, Z., & Luan, X. (2025). *SNAKE: A sustainable and multi-functional traffic analysis system utilizing specialized large-scale models with a mixture of experts architecture* (arXiv:2503.13808; preprint). arXiv. https://arxiv.org/abs/2503.13808
- Rezaei, S., & Liu, X. (2019). Deep learning for encrypted traffic classification: An overview. *IEEE Communications Magazine*, *57*(5), 76–81. https://doi.org/10.1109/mcom.2019.1800819
- Ribeiro, M. T., Singh, S., & Guestrin, C. (2016). “Why should I trust you?”: Explaining the predictions of any classifier. In *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 1135–1144). https://doi.org/10.1145/2939672.2939778
- Richter, P., Wohlfart, F., Vallina-Rodriguez, N., Allman, M., Bush, R., Feldmann, A., Kreibich, C., Weaver, N., & Paxson, V. (2016). A multi-perspective analysis of carrier-grade NAT deployment. In *Proceedings of the 2016 Internet Measurement Conference* (pp. 215–229). https://doi.org/10.1145/2987443.2987474
- Rimmer, V., Preuveneers, D., Juarez, M., Van Goethem, T., & Joosen, W. (2018). Automated website fingerprinting through deep learning. In *Proceedings 2018 Network and Distributed System Security Symposium*. https://doi.org/10.14722/ndss.2018.23105
- Ring, M., Wunderlich, S., Scheuring, D., Landes, D., & Hotho, A. (2019). A survey of network-based intrusion detection data sets. *Computers & Security*, *86*, 147–167. https://doi.org/10.1016/j.cose.2019.06.005
- Rössler, A., Cozzolino, D., Verdoliva, L., Riess, C., Thies, J., & Nießner, M. (2019). FaceForensics++: Learning to detect manipulated facial images. In *2019 IEEE/CVF International Conference on Computer Vision (ICCV)* (pp. 1–11). https://doi.org/10.1109/iccv.2019.00009
- Selçuk, A. A., Orhan, F., & Batur, B. (2017). Undecidable problems in malware analysis. In *2017 12th International Conference for Internet Technology and Secured Transactions (ICITST)* (pp. 494–497). https://doi.org/10.23919/icitst.2017.8356458
- Sikos, L. F. (2020). Packet analysis for network forensics: A comprehensive survey. *Forensic Science International: Digital Investigation*, *32*, Article 200892. https://doi.org/10.1016/j.fsidi.2019.200892
- Singh, K., Singh, P., & Kumar, K. (2016). A systematic review of IP traceback schemes for denial of service attacks. *Computers & Security*, *56*, 111–139. https://doi.org/10.1016/j.cose.2015.06.007
- Sirinam, P., Imani, M., Juarez, M., & Wright, M. (2018). Deep fingerprinting: Undermining website fingerprinting defenses with deep learning. In *Proceedings of the 2018 ACM SIGSAC Conference on Computer and Communications Security* (pp. 1928–1943). https://doi.org/10.1145/3243734.3243768
- Slack, D., Hilgard, S., Jia, E., Singh, S., & Lakkaraju, H. (2020). Fooling LIME and SHAP: Adversarial attacks on post hoc explanation methods. In *Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society* (pp. 180–186). https://doi.org/10.1145/3375627.3375830
- Stevens, M., Bursztein, E., Karpman, P., Albertini, A., & Markov, Y. (2017). The first collision for full SHA-1. In *Advances in Cryptology – CRYPTO 2017* (pp. 570–596). Springer. https://doi.org/10.1007/978-3-319-63688-7_19
- Sunde, N., & Dror, I. E. (2021). A hierarchy of expert performance (HEP) applied to digital forensics: Reliability and biasability in digital forensics decision making. *Forensic Science International: Digital Investigation*, *37*, Article 301175. https://doi.org/10.1016/j.fsidi.2021.301175
- Taylor, D., Kokshoorn, B., & Biedermann, A. (2018). Evaluation of forensic genetics findings given activity level propositions: A review. *Forensic Science International: Genetics*, *36*, 34–49. https://doi.org/10.1016/j.fsigen.2018.06.001
- Ucci, D., Aniello, L., & Baldoni, R. (2019). Survey of machine learning techniques for malware analysis. *Computers & Security*, *81*, 123–147. https://doi.org/10.1016/j.cose.2018.11.001
- Vanini, C., Hargreaves, C. J., van Beek, H., & Breitinger, F. (2024). Was the clock correct? Exploring timestamp interpretation through time anchors for digital forensic event reconstruction. *Forensic Science International: Digital Investigation*, *49*, Article 301759. https://doi.org/10.1016/j.fsidi.2024.301759
- Vieira, M. A. M., Castanho, M. S., Pacífico, R. D. G., Santos, E. R. S., Júnior, E. P. M. C., & Vieira, L. F. M. (2020). Fast packet processing with eBPF and XDP: Concepts, code, challenges, and applications. *ACM Computing Surveys*, *53*(1), 1–36. https://doi.org/10.1145/3371038
- Vormayr, G., Fabini, J., & Zseby, T. (2020). Why are my flows different? A tutorial on flow exporters. *IEEE Communications Surveys & Tutorials*, *22*(3), 2064–2103. https://doi.org/10.1109/comst.2020.2989695
- Wagner, C., Dulaunoy, A., Wagener, G., & Iklody, A. (2016). MISP: The design and implementation of a collaborative threat intelligence sharing platform. In *Proceedings of the 2016 ACM on Workshop on Information Sharing and Collaborative Security* (pp. 49–56). https://doi.org/10.1145/2994539.2994542
- Wang, Y., Zhang, J., Wu, Z., Cai, T., Liu, Z., Sun, Z., Zheng, M., Dong, M., Qiu, Y.-X., Yin, X., & Zhu, Y. (2026). *From agent traces to trust: A survey of evidence tracing and execution provenance in LLM agents* (arXiv:2606.04990; preprint). arXiv. https://arxiv.org/abs/2606.04990
- Wang, Z., Zhu, S., Cao, Y., Qian, Z., Song, C., Krishnamurthy, S. V., Chan, K. S., & Braun, T. D. (2020). SymTCP: Eluding stateful deep packet inspection with automated discrepancy discovery. In *Proceedings 2020 Network and Distributed System Security Symposium*. https://doi.org/10.14722/ndss.2020.24083
- Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. *International Journal for Educational Integrity*, *19*(1), Article 26. https://doi.org/10.1007/s40979-023-00146-z
- Wickramasinghe, N., Shaghaghi, A., Tsudik, G., & Jha, S. (2025). SoK: Decoding the enigma of encrypted network traffic classifiers. In *2025 IEEE Symposium on Security and Privacy (SP)* (pp. 1825–1843). https://doi.org/10.1109/sp61157.2025.00165
- Williams, C. K. I. (2021). The effect of class imbalance on precision-recall curves. *Neural Computation*, *33*(4), 853–857. https://doi.org/10.1162/neco_a_01362
- Wineburg, S., & McGrew, S. (2019). Lateral reading and the nature of expertise: Reading less and learning more when evaluating digital information. *Teachers College Record*, *121*(11). https://doi.org/10.1177/016146811912101102
- Yin, Z., Wang, Z., Xu, W., Zhuang, J., Mozumder, P., Smith, A., & Zhang, W. (2025). Digital forensics in the age of large language models. In *Artificial Intelligence Driven Forensics* (pp. 55–82). Springer. https://doi.org/10.1007/978-3-031-98036-7_3
- Yong Wong, M., Landen, M., Antonakakis, M., Blough, D. M., Redmiles, E. M., & Ahamad, M. (2021). An inside look into the practice of malware analysis. In *Proceedings of the 2021 ACM SIGSAC Conference on Computer and Communications Security* (pp. 3053–3069). https://doi.org/10.1145/3460120.3484759

**Reports from authorities and industry**

- Anthropic. (2025). *Disrupting the first reported AI-orchestrated cyber espionage campaign*. https://www.anthropic.com/news/disrupting-AI-espionage
- Chainalysis. (2026, January 8). *2026 crypto crime report introduction*. https://www.chainalysis.com/blog/2026-crypto-crime-report-introduction/
- European Union Agency for Cybersecurity. (2026). *ENISA threat landscape 2026*. https://www.enisa.europa.eu/news/exploring-the-evolution-of-the-cyber-threat-landscape-how-dependencies-weaken-our-digital-resilience
- Europol. (2026). *Internet organised crime threat assessment (IOCTA) 2026*. https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf
- Internet Crime Complaint Center. (2026). *2025 Internet crime report*. Federal Bureau of Investigation. https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf
- Mandiant. (2024). *M-Trends 2024*. Google Cloud.
- Mandiant. (2026). *M-Trends 2026*. Google Cloud. https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026
- OWASP. (2025). *OWASP top 10 for agentic applications for 2026*. OWASP GenAI Security Project.
- Verizon. (2026). *2026 data breach investigations report*. https://www.verizon.com/about/news/breach-industry-wide-dbir-finds

**Standards, specifications and guidance**

- ASVspoof Consortium. (2021). *ASVspoof 2021: Automatic speaker verification spoofing and countermeasures challenge*. https://www.asvspoof.org/index2021.html
- Australian Signals Directorate, Cybersecurity and Infrastructure Security Agency, National Security Agency, & partners. (2024). *Best practices for event logging and threat detection*. https://cisa.gov/resources-tools/resources/best-practices-event-logging-and-threat-detection
- Center for Threat-Informed Defense. (2023). *Summiting the Pyramid* (Version 1). MITRE. https://ctid.mitre.org/projects/summiting-the-pyramid-v1/
- Coalition for Content Provenance and Authenticity. (n.d.). *C2PA technical specification*. Retrieved December 30, 2026, from https://c2pa.org/
- FIRST. (2022). *Traffic Light Protocol (TLP)* (Version 2.0). Forum of Incident Response and Security Teams.
- Human Rights Center, UC Berkeley School of Law, & Office of the United Nations High Commissioner for Human Rights. (2022). *Berkeley protocol on digital open source investigations*. https://humanrights.berkeley.edu/projects/berkeley-protocol-on-digital-open-source-investigations/
- International Organization for Standardization. (2017). *Information and documentation: WARC file format* (ISO 28500:2017).
- International Organization for Standardization. (2018–2025). *Forensic sciences* (ISO 21043, Parts 1–5). Part 4 (2025) concerns interpretation.
- International Organization for Standardization. (2019). *Security and resilience: Business continuity management systems: Requirements* (ISO 22301:2019).
- International Organization for Standardization & International Electrotechnical Commission. (2017). *General requirements for the competence of testing and calibration laboratories* (ISO/IEC 17025:2017).
- International Organization for Standardization & International Electrotechnical Commission. (2018–2021). *Electronic discovery* (ISO/IEC 27050 series).
- International Organization for Standardization & International Electrotechnical Commission. (2022a). *Information security management systems: Requirements* (ISO/IEC 27001:2022).
- International Organization for Standardization & International Electrotechnical Commission. (2022b). *Guidance on managing information security risks* (ISO/IEC 27005:2022).
- International Organization for Standardization & International Electrotechnical Commission. (2023a). *Artificial intelligence: Guidance on risk management* (ISO/IEC 23894:2023).
- International Organization for Standardization & International Electrotechnical Commission. (2023b). *Information security incident management, Part 1: Principles and process* (ISO/IEC 27035-1:2023).
- International Organization for Standardization & International Electrotechnical Commission. (2023c). *Artificial intelligence: Management system* (ISO/IEC 42001:2023).
- Internet Engineering Task Force. (2018). *DNS queries over HTTPS (DoH)* (RFC 8484). https://www.rfc-editor.org/rfc/rfc8484
- Internet Engineering Task Force. (2020). *Enhanced feasible-path unicast reverse path forwarding* (RFC 8704). https://www.rfc-editor.org/rfc/rfc8704
- Internet Engineering Task Force. (2021a). *Temporary address extensions for stateless address autoconfiguration in IPv6* (RFC 8981). https://www.rfc-editor.org/rfc/rfc8981
- Internet Engineering Task Force. (2021b). *QUIC: A UDP-based multiplexed and secure transport* (RFC 9000). https://www.rfc-editor.org/rfc/rfc9000
- Internet Engineering Task Force. (2021c). *Using TLS to secure QUIC* (RFC 9001). https://www.rfc-editor.org/rfc/rfc9001
- Internet Engineering Task Force. (2021d). *Certificate Transparency version 2.0* (RFC 9162). https://www.rfc-editor.org/rfc/rfc9162
- Internet Engineering Task Force. (2022). *Transmission Control Protocol (TCP)* (RFC 9293). https://www.rfc-editor.org/rfc/rfc9293
- Internet Engineering Task Force. (2025). *State of affairs for randomized and changing media access control (MAC) addresses* (RFC 9724). https://www.rfc-editor.org/rfc/rfc9724
- Internet Engineering Task Force. (2026a). *The Transport Layer Security (TLS) protocol version 1.3* (RFC 9846). https://www.rfc-editor.org/rfc/rfc9846
- Internet Engineering Task Force. (2026b). *TLS Encrypted Client Hello* (RFC 9849). https://www.rfc-editor.org/rfc/rfc9849
- Internet Engineering Task Force. (2026c). *Domain-based message authentication, reporting, and conformance (DMARC)* (RFC 9989). https://www.rfc-editor.org/rfc/rfc9989
- Microsoft. (n.d.-a). *PE format*. Microsoft Learn. Retrieved January 1, 2027, from https://learn.microsoft.com/en-us/windows/win32/debug/pe-format
- Microsoft. (n.d.-b). *Sysmon*. Microsoft Learn. Retrieved January 1, 2027, from https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon
- MITRE. (2026a). *ATT&CK for Enterprise* (Version 20). Retrieved January 1, 2027, from https://attack.mitre.org/
- MITRE. (2026b). *Campaign C0068* (ATT&CK Version 20.2). Retrieved January 1, 2027, from https://attack.mitre.org/campaigns/C0068/
- National Institute of Standards and Technology. (2016). *Guide to cyber threat information sharing* (NIST SP 800-150). https://doi.org/10.6028/NIST.SP.800-150
- National Institute of Standards and Technology. (2018a). *Blockchain technology overview* (NIST IR 8202). https://doi.org/10.6028/NIST.IR.8202
- National Institute of Standards and Technology. (2018b). *Recommendation for pair-wise key-establishment schemes using discrete logarithm cryptography* (NIST SP 800-56A Rev. 3). https://doi.org/10.6028/NIST.SP.800-56Ar3
- National Institute of Standards and Technology. (2022). *Digital investigation techniques: A NIST scientific foundation review* (NIST IR 8354). https://doi.org/10.6028/NIST.IR.8354
- National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)* (NIST AI 100-1). https://doi.org/10.6028/NIST.AI.100-1
- National Institute of Standards and Technology. (2024a). *Module-lattice-based key-encapsulation mechanism standard* (FIPS 203). https://doi.org/10.6028/NIST.FIPS.203
- National Institute of Standards and Technology. (2024b). *Module-lattice-based digital signature standard* (FIPS 204). https://doi.org/10.6028/NIST.FIPS.204
- National Institute of Standards and Technology. (2024c). *Stateless hash-based digital signature standard* (FIPS 205). https://doi.org/10.6028/NIST.FIPS.205
- National Institute of Standards and Technology. (2024d). *Transition to post-quantum cryptography standards* (NIST IR 8547, initial public draft). https://doi.org/10.6028/NIST.IR.8547.ipd
- National Institute of Standards and Technology. (2025). *Incident response recommendations and considerations for cybersecurity risk management* (NIST SP 800-61 Rev. 3). https://doi.org/10.6028/NIST.SP.800-61r3
- OASIS Open. (2021a). *STIX* (Version 2.1). https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html
- OASIS Open. (2021b). *TAXII* (Version 2.1). https://docs.oasis-open.org/cti/taxii/v2.1/taxii-v2.1.html
- Office of the Director of National Intelligence. (2015). *Analytic standards* (Intelligence Community Directive 203; technical amendment 2022). https://archive.dni.gov/files/documents/ICD/ICD-203.pdf
- Scientific Working Group on Digital Evidence. (2018a). *Best practices for digital evidence collection* (18-F-002).
- Scientific Working Group on Digital Evidence. (2018b). *Minimum requirements for testing tools used in digital and multimedia forensics* (18-Q-001).
- Volatility Foundation. (n.d.). *Volatility 3 documentation*. Retrieved December 30, 2026, from https://volatility3.readthedocs.io/en/latest/
- Zeek Project. (n.d.). *Zeek documentation*. Retrieved December 30, 2026, from https://docs.zeek.org/

**Law**

Legal sources are cited by number in the text, which is the usual form in Europe.

- [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj), [Law Enforcement Directive](https://eur-lex.europa.eu/eli/dir/2016/680/oj), [NIS2](https://eur-lex.europa.eu/eli/dir/2022/2555/oj), [e-Evidence Regulation](https://eur-lex.europa.eu/eli/reg/2023/1543/oj), [Directive (EU) 2023/1544](https://eur-lex.europa.eu/eli/dir/2023/1544/oj) on designated establishments and legal representatives, and the [AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), as amended by [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng).
- [Cyber Resilience Act](https://eur-lex.europa.eu/eli/reg/2024/2847/oj) (2024/2847), DORA (2022/2554), Regulation 2023/1113 on information accompanying transfers.
- [UN Convention against Cybercrime](https://www.unodc.org/unodc/en/cybercrime/convention/home.html) (2024), check current treaty status in the UN Treaty Collection.
- EU Court of Justice: *Breyer*, C-582/14 (2016). *EncroChat*, C-670/22 (2024). *EDPS v SRB*, C-413/23 P (2025). US Federal Rules of Evidence, Rule 702, as amended on 1 December 2023.
- [Cybersäkerhetslag (2025:1506)](https://data.riksdagen.se/dokument/sfs-2025-1506.text). [Brottsbalken](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/brottsbalk-1962700_sfs-1962-700/) chapters 4, 5, 9 and 23, and rättegångsbalken chapters 27, 28 and 35, see also the table below. Lag (2018:218) med kompletterande bestämmelser till EU:s dataskyddsförordning (Dataskyddslagen). Brottsdatalag (2018:1177). Lag (2020:62) om hemlig dataavläsning. Lag (2022:482) om elektronisk kommunikation, chapter 9. Lag (2026:1094), which supplements the e-Evidence Regulation. MCFFS 2026:8, reporting of incidents.

**Standards and laws from before 2016 that still apply**

ICD 203 (2015) is listed above because it was amended in 2022. No newer edition was found for the others when the list was checked in December 2026.

| Document | Subject | Why it is still cited |
| --- | --- | --- |
| [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035) (1987) | DNS names and messages | Still the base standard for DNS, with later additions |
| [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161) (2001) | Time stamps | In use by time-stamping services |
| [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227) (2002) | Order of volatility | Still the current best practice document (BCP 55) |
| [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424) (2009) | Syslog | The current syslog format |
| [RFC 5905](https://www.rfc-editor.org/rfc/rfc5905) (2010) | NTP | Version 4 is the version in use |
| [RFC 6302](https://www.rfc-editor.org/rfc/rfc6302) (2011) | Logging of source port | Still the recommendation (BCP 162) |
| RFC 6376 (2011) and RFC 7208 (2014) | DKIM and SPF | The standards that mail servers follow |
| [RFC 7011](https://www.rfc-editor.org/rfc/rfc7011) (2013) | IPFIX | Internet Standard for flow export |
| ISO/IEC 27037:2012, 27041, 27042 and 27043:2015 | Digital evidence | The editions in force |
| [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final) (2006) and SP 800-83 Rev. 1 (2013) | Forensic techniques, malware incidents | Not withdrawn or replaced |
| [FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final) (2015) | SHA-256 | The standard in force for SHA-2 |
| [Convention on Cybercrime, ETS 185](https://www.coe.int/en/web/conventions/full-list?module=treaty-detail&treatynum=185) (2001), European Convention on Human Rights (1950) | Treaties | In force |
| Directives 2013/40/EU and 2014/41/EU | Attacks on information systems, European Investigation Order | In force |
| Brottsbalken (1962:700), rättegångsbalken (1942:740) | Swedish criminal and procedural law | In force, amended many times |
| [NJA 2007 s. 1037](https://lagen.nu/dom/nja/2007s1037) | Swedish Supreme Court | Still cited as guidance |
