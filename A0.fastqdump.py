import os, glob

ifile = open("SRR_Acc_List.txt")
SRRlist=[]
for line in ifile:
    SRRlist.append(line.replace("\n",""))

for SRRacc in SRRlist:
    cmd = "~/Software/sratoolkit.3.1.0-ubuntu64/bin/fastq-dump --outdir FASTQ --skip-technical --split-files -A "+SRRacc+" -gzip"
    print(cmd)
    os.system(cmd)
