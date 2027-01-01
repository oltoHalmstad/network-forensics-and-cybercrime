# Experiment records for Network Forensics and Cybercrime

These are the original files behind two worked examples in the book: the CourseSim analysis in Chapter 6 and the data leakage experiment in Chapter 10.

**Students:** do Labs 6.1 to 6.3 and 10.1 first. This folder contains results that you are meant to find yourself.

## CourseSim (Chapter 6)

CourseSim is a harmless training program. It writes five text files in the folder `sim_out`, starts one child process, asks for one DNS name and contacts 127.0.0.1 twelve times. It stops by itself after about two minutes.

| Folder | Contents |
| --- | --- |
| `coursesim/source` | Source code, build script, the simulated DNS and web server, and the tool that reads strings from memory |
| `coursesim/runs/2026-12-30` | The four runs described in the book |
| `coursesim/runs/2027-01-01` | A repeat of version 1 |
| `coursesim/scripts` | `run.py` makes a run, `measure.py` calculates the results from the records |
| `coursesim/measurements` | Time of every contact, summary of every run, size, entropy and SHA-256 of every program |

Each run folder holds the program that ran (`coursesim_v1`, `_v2` or `_v3`), the packet capture (`lo.pcap`), the process trace from strace (`trace.txt`), the log of the simulated server (`fakenet_log.csv`), the message from tcpdump, and the files the program created. Where memory was read, `maps.txt` holds the memory map and `mem.txt` the strings that were found.

Times in `trace.txt` are local time in the container, which was UTC. Times in the packet capture are UTC.

| Run | Contacts | Mean interval | Sample SD | Files created |
| --- | --- | --- | --- | --- |
| 2026-12-30, version 1 | 12 | 10.1246 s | 0.4798 s | 5 |
| 2026-12-30, version 2 | 12 | 10.1246 s | 0.4799 s | 5 |
| 2026-12-30, version 3, language `sv_SE.UTF-8` | 12 | 10.1245 s | 0.4797 s | 5 |
| 2026-12-30, version 3, no language set | 0 | | | 0 |
| 2027-01-01, version 1 | 12 | 10.1246 s | 0.4798 s | 5 |

### What the records can and cannot show

- The random pauses come from a fixed seed. All runs therefore have almost the same intervals. They show that the experiment can be repeated. They are not independent samples, and the standard deviation says nothing about real malware.
- The runs on 30 December were made at the same time, each in its own network namespace.
- The runs were made in a container without a virtual machine. That was acceptable because the source code is known. Do not examine unknown programs in this way.

### Repeat it

You need Linux, root access, gcc, UPX, strace, tcpdump and Python 3. Work in a laboratory machine.

```sh
cp -r coursesim/source /tmp/cs && cd /tmp/cs && sh build.sh
cd -
sudo unshare -n python3 coursesim/scripts/run.py /tmp/run1 /tmp/cs coursesim_v1 --memory
sudo unshare -n python3 coursesim/scripts/run.py /tmp/run3 /tmp/cs coursesim_v3 sv_SE.UTF-8
python3 coursesim/scripts/measure.py
```

`unshare -n` gives the program a network with nothing but a loopback interface. `measure.py` reads the runs in `coursesim/runs`, so copy your own run there if you want it in the table. Another compiler version gives programs with other hash values. Behaviour and intervals should stay the same.

## Packing on Windows (Chapter 6)

`packing_windows` holds a small program (`note.c`), the compiled file and the same file packed with UPX. They are the measured files in the figure about packing. They were compiled for Windows and measured, but not run. An antivirus program may react to the packed file.

## Data leakage (Chapter 10)

`leakage/leakage.py` is the program printed in the book. `leakage/results_numpy2.3.5_sklearn1.8.0.txt` is its output with the versions named in the book. NumPy 2.5.3 with scikit-learn 1.10.0 gave the same numbers.

## Environment and integrity

`environment.txt` lists the versions. `SHA256SUMS.txt` lists the hash value of every file. Check them with `sha256sum -c SHA256SUMS.txt`. The hash list shows that the files are unchanged since 1 January 2027, when it was made. It does not show what happened to them before that.

Licence: data and text CC BY 4.0, program code MIT. DOI: 10.5281/zenodo.25867341
