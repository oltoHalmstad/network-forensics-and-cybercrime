"""One recorded run of CourseSim in a network namespace without any route out.

Usage (as root, Linux):
  unshare -n python3 run.py OUTPUT_FOLDER FOLDER_WITH_PROGRAMS coursesim_v1 [LANG] [--memory]

The namespace has only a loopback interface, so nothing can leave the computer.
Needs strace, tcpdump and Python 3. The program runs for about two minutes.
This is the script of the original runs with the folder names turned into arguments."""
import fcntl, os, shutil, signal, socket, struct, subprocess as sp, sys, time
mem = "--memory" in sys.argv
a = [x for x in sys.argv[1:] if x != "--memory"]
out, src, prog = (os.path.abspath(a[0]), os.path.abspath(a[1]), a[2])
lang = a[3] if len(a) > 3 else None
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
fcntl.ioctl(s, 0x8914, struct.pack("16sh", b"lo", 0x1 | 0x40))          # bring loopback up
os.makedirs(out); os.chdir(out); shutil.copy(os.path.join(src, prog), prog)
net = sp.Popen([sys.executable, os.path.join(src, "fakenet_mini.py")], stdout=sp.DEVNULL)
cap = sp.Popen(["tcpdump", "-i", "lo", "-U", "-w", "lo.pcap"], stderr=open("tcpdump.txt", "w"))
time.sleep(2)
env = {"PATH": os.environ["PATH"]}
if lang: env["LANG"] = lang
calls = "execve,openat,open,mkdir,connect,sendto,clone,clone3,vfork,fork,exit_group,readlink,mprotect,mmap,memfd_create"
p = sp.Popen(["strace", "-f", "-tt", "-e", "trace=" + calls, "-o", "trace.txt", "./" + prog], env=env)
if mem:
    time.sleep(14)
    child = open(f"/proc/{p.pid}/task/{p.pid}/children").read().split()[0]
    open("maps.txt", "w").write(open(f"/proc/{child}/maps").read())
    open("mem.txt", "w").write(sp.run([sys.executable, os.path.join(src, "memstrings.py"), child],
                                      capture_output=True, text=True).stdout)
p.wait(timeout=150); time.sleep(1)
cap.terminate(); net.send_signal(signal.SIGINT); cap.wait(5); net.wait(5)
