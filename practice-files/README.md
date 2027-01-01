# Practice files for the lab manual of Network Forensics and Cybercrime

All data is synthetic. The people, companies, domains and addresses do not exist.

1. Check the files: `sha256sum -c SHA256SUMS.txt`
2. Copy the folder you need to a working folder. Keep the original unchanged.
3. Follow the lab manual. Folder names begin with the chapter number of the lab.

`06_malware` holds CourseSim, a harmless training program for Linux with its source code.
It writes only in the folder `sim_out`, contacts only 127.0.0.1 and stops by itself after
about two minutes. Version 3 is packed with UPX, so an antivirus program may flag it.
Unpack the files inside the lab machine.

Licence: data CC BY 4.0, program code MIT. DOI: 10.5281/zenodo.25867341
