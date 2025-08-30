#!/usr/bin/python3
# Copyright (C) 2025 Jacco van der Have
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
print("Copyright (C) 2025 Jacco van der Have")
import subprocess,tempfile,os
temp_path=tempfile.mktemp()
temp_file=open(temp_path,"w+")

def write_includes():
	temp_file.write("""#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
#include <string.h>
#include <unistd.h>
#include <ctype.h>
#include <limits.h>
#include <errno.h>
#include <assert.h>
#include <stdint.h>
#include <signal.h>
int main() {\n""")
write_includes()
def my_exit_handler():
	print("exit")
	temp_file.close()
	os.unlink(temp_path)
	try:
		os.unlink(bin_path)
	except:
		pass
	exit()

def delline(n):
    temp_file.seek(0)
    lines = temp_file.readlines()  # lees alle regels
    if n <= len(lines):
        # verwijder de laatste n regels
        del lines[n-1]
    temp_file.seek(0)
    temp_file.truncate()
    temp_file.writelines(lines)
    temp_file.flush()

try:
	while True:
		temp_file.seek(0)
		file_lines=temp_file.readlines()
		if file_lines[-1]=="}":
			del file_lines[-1]
		temp_file.seek(0)
		temp_file.truncate()
		temp_file.writelines(file_lines)
		temp_file.flush()
		while True:
			command = input("C> ")
			if command == "exit":
				my_exit_handler()
			elif command.startswith("save"):
				filename=command.replace("save ","")
				temp_file.flush()
				temp_file.seek(0)
				try:
					with open(filename,"x") as f:
						f.write(temp_file.read())
				except FileExistsError:
					print(f"File {filename} already exists!")
			elif command.startswith("define"):
				macro = command.replace("define ","")
				temp_file.seek(0)
				file_lines=temp_file.readlines()
				file_lines.insert(0,f"#define {macro}\n")
				temp_file.seek(0)
				temp_file.truncate()
				temp_file.writelines(file_lines)
				temp_file.flush()
			elif command.startswith("insertline"):
				lineandcommand=command.replace("insertline ","")
				lineandcommandlist=lineandcommand.split(" ",1)
				line=lineandcommandlist[0]
				command=lineandcommandlist[1]
				if line.isdigit():
					line=int(line)
				else:
					print(f"{line} is not a digit!")
					continue
				temp_file.seek(0)
				file_lines=temp_file.readlines()
				file_lines.insert(line - 1,command+"\n")
				temp_file.seek(0)
				temp_file.truncate()
				temp_file.writelines(file_lines)
				temp_file.flush()
			elif command.startswith("insert"):
				snippet=command.replace("insert ","")
				temp_file.seek(0)
				file_lines=temp_file.readlines()
				file_lines.insert(0,snippet + "\n")
				temp_file.seek(0)
				temp_file.truncate()
				temp_file.writelines(file_lines)
				temp_file.flush()
			elif command.startswith("include"):
				temp_file.seek(0)
				header=command.replace("include ","")
				file_lines=temp_file.readlines()
				file_lines.insert(0,f"#include {header}\n")
				temp_file.seek(0)
				temp_file.truncate()
				temp_file.writelines(file_lines)
				temp_file.flush()
			elif command.startswith("delline"):
				num=command.replace("delline ","")
				if num.isdigit():
					delline(int(num))
				else:
					print(f"{num} is not digit.")
			elif command == "cat":
				temp_file.seek(0)
				regels=temp_file.readlines()
				for index,line in enumerate(regels,start=1):
					print(f"{index}    {line}",end="")
			elif command == "run":
				temp_file.seek(0)
				if not temp_file.read().strip().endswith("}"):
					temp_file.write("\n}")
				temp_file.flush()
				break
			elif command == "clean":
				temp_file.seek(0)
				temp_file.truncate(0)
				temp_file.flush()
				write_includes()
				temp_file.flush()
			else:
				temp_file.write(command+"\n")

		temp_file.flush()
		bin_path=tempfile.mktemp()
		exit1=subprocess.run(["/bin/gcc","-x","c","-Wall",temp_path,"-o",bin_path])
		if exit1.returncode != 0:
			print("Compile time error.")
		else:
			exit2=subprocess.run([bin_path])
			if exit2.returncode != 0:
				print("Runtime error.")

except (KeyboardInterrupt,EOFError):
	my_exit_handler()
