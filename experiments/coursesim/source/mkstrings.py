"""Writes strings_v.h for coursesim.c. Usage: python3 mkstrings.py KEY (0 = readable)."""
import sys
key = int(sys.argv[1], 0)
S = ["update_check_v2 stage one, harmless course file\n",
     "Run=C:\\Temp\\stage\\coursesim.exe (text only, nothing is registered)\n",
     "id -un > sim_out/account.txt",
     "This is a course exercise. No file has been encrypted.\n",
     "update.course.example", "/check", "CourseSim/2.0",
     "finished after twelve requests\n"]
with open("strings_v.h", "w") as f:
    f.write("#define KEY 0x%02X\n" % key)
    for i, s in enumerate(S):
        b = bytes(c ^ key for c in s.encode())
        if key == 0:
            f.write("static const unsigned char S%d[] = \"%s\";\n" % (i, s.replace("\\", "\\\\").replace("\n", "\\n")))
        else:
            f.write("static const unsigned char S%d[] = {%s};\n" % (i, ",".join("0x%02X" % c for c in b)))
        f.write("#define L%d %d\n" % (i, len(b)))
