/* CourseSim: a harmless training program for Labs 6.1 to 6.3.
 *
 * It imitates the traces of malware and does no harm:
 *   - writes only inside the folder ./sim_out
 *   - starts one child process (id -un) and stores the answer in sim_out
 *   - sends a DNS question and web requests to 127.0.0.1 only
 *   - registers no start-up entry; it only writes a text file that looks like one
 *   - stops by itself after twelve requests (about two minutes)
 *
 * Version 1: readable strings.
 * Version 2: same behaviour, strings stored XOR 0x5A and decoded at run time.
 * Version 3: version 2 plus a language check (LANG must begin with "sv").
 *            build.sh also packs version 3 with UPX.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <time.h>
#include <fcntl.h>
#include <sys/stat.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <arpa/inet.h>

#ifndef VERSION
#define VERSION 1
#endif
#include "strings_v.h"          /* made by build.sh: S0..S7, KEY */

static char *S[8];
static void load(void) {
    static const unsigned char *raw[8] = {S0, S1, S2, S3, S4, S5, S6, S7};
    static const int len[8] = {L0, L1, L2, L3, L4, L5, L6, L7};
    for (int i = 0; i < 8; i++) {
        S[i] = malloc(len[i] + 1);
        for (int j = 0; j < len[i]; j++) S[i][j] = raw[i][j] ^ KEY;
        S[i][len[i]] = 0;
    }
}
static void put(const char *name, const char *text) {
    char p[256]; snprintf(p, sizeof p, "sim_out/%s", name);
    int fd = open(p, O_WRONLY | O_CREAT | O_TRUNC, 0644);
    if (fd < 0) exit(1);
    if (write(fd, text, strlen(text)) < 0) exit(1);
    close(fd);
}
static void dns(const char *name) {             /* one A question to 127.0.0.1:5353 */
    unsigned char q[300] = {0x1c, 0x0e, 1, 0, 0, 1}; int n = 12;
    const char *p = name;
    while (*p) { const char *d = strchr(p, '.'); int l = d ? (int)(d - p) : (int)strlen(p);
        q[n++] = l; memcpy(q + n, p, l); n += l; p += l + (d ? 1 : 0); }
    q[n++] = 0; q[n++] = 0; q[n++] = 1; q[n++] = 0; q[n++] = 1;
    int s = socket(AF_INET, SOCK_DGRAM, 0);
    struct sockaddr_in a = {.sin_family = AF_INET, .sin_port = htons(5353)};
    a.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    struct timeval t = {2, 0}; setsockopt(s, SOL_SOCKET, SO_RCVTIMEO, &t, sizeof t);
    sendto(s, q, n, 0, (void *)&a, sizeof a);
    recv(s, q, sizeof q, 0); close(s);
}
static int beacon(const char *host, const char *path, const char *ua, int i) {
    int s = socket(AF_INET, SOCK_STREAM, 0); char b[512];
    struct sockaddr_in a = {.sin_family = AF_INET, .sin_port = htons(8080)};
    a.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    if (connect(s, (void *)&a, sizeof a)) { close(s); return -1; }
    int n = snprintf(b, sizeof b, "GET %s?n=%02d HTTP/1.1\r\nHost: %s\r\nUser-Agent: %s\r\nConnection: close\r\n\r\n", path, i, host, ua);
    if (write(s, b, n) < 0) { close(s); return -1; }
    while (read(s, b, sizeof b) > 0) ;
    close(s); return 0;
}
int main(void) {
    load();
#if VERSION == 3
    const char *lang = getenv("LANG");
    if (!lang || strncmp(lang, "sv", 2)) return 0;      /* quiet exit in the wrong environment */
#endif
    mkdir("sim_out", 0755);
    put("stage.txt", S[0]);
    put("autostart.entry", S[1]);
    if (system(S[2])) return 1;
    put("restore_files.txt", S[3]);
    dns(S[4]);
    srand(8005);
    for (int i = 1; i <= 12; i++) {
        beacon(S[4], S[5], S[6], i);
        if (i < 12) usleep(9000000 + rand() % 2000001);  /* 10 s with +/- 1 s jitter */
    }
    put("done.txt", S[7]);
    return 0;
}
