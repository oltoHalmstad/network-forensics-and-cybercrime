#include <windows.h>
#include <stdio.h>
/* harmless: writes one text file in its own folder and prints a line */
int main(void){ HANDLE h=CreateFileA("course_note.txt",GENERIC_WRITE,0,0,CREATE_ALWAYS,0,0);DWORD n;
 if(h!=INVALID_HANDLE_VALUE){WriteFile(h,"harmless course file\n",21,&n,0);CloseHandle(h);} Sleep(1000);printf("done\n");return 0;}
