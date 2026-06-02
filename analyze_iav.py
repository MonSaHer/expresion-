import csv

significativos = []

with open("data/iav_deseq2_results.tsv") as archivo:
    lector = csv.DictReader(archivo, delimiter="\t")

    for fila in lector:

        padj = float(fila["padj"])
        lfc = float(fila["log2FoldChange"])

        if padj < 0.05 and abs(lfc) >= 1:

            significativos.append(
                {"gene_id": fila["gene_id"], "log2FoldChange": lfc, "padj": padj}
            )

with open("results/genes_significativos.tsv", "w", newline="") as salida:

    columnas = ["gene_id", "log2FoldChange", "padj"]

    escritor = csv.DictWriter(salida, fieldnames=columnas, delimiter="\t")

    escritor.writeheader()
    escritor.writerows(significativos)

print("Genes significativos:", len(significativos))
