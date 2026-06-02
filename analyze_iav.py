import csv

significativos = 0
sobreexpresados = 0
subexpresados = 0

with open("data/iav_deseq2_results.tsv") as archivo:
    lector = csv.DictReader(archivo, delimiter="\t")

    for fila in lector:

        padj = float(fila["padj"])
        lfc = float(fila["log2FoldChange"])

        if padj < 0.05 and abs(lfc) >= 1:

            significativos += 1

            if lfc > 0:
                sobreexpresados += 1
            else:
                subexpresados += 1

print("Genes significativos:", significativos)
print("Sobreexpresados:", sobreexpresados)
print("Subexpresados:", subexpresados)
