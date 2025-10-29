import os, glob

file_list = glob.glob("FASTQ/*")

for i in range(len(file_list)):
    cmd = "trim_galore --fastqc -o trim_galore "+file_list[i]
    print(cmd)
    os.system(cmd)
