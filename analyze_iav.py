import csv

significativos = []

with open("data/iav_deseq2_results.tsv") as archivo:
    lector = csv.DictReader(archivo, delimiter="\t")

    for fila in lector:

        padj = float(fila["padj"])
        lfc = float(fila["log2FoldChange"])

        if padj < 0.05 and abs(lfc) >= 1:

            if lfc > 0:
                categoria = "sobreexpresado"
            else:
                categoria = "subexpresado"

            significativos.append(
                {
                    "gene_id": fila["gene_id"],
                    "log2FoldChange": lfc,
                    "padj": padj,
                    "categoria": categoria,
                }
            )

with open("results/genes_significativos.tsv", "w", newline="") as salida:

    columnas = ["gene_id", "log2FoldChange", "padj", "categoria"]

    escritor = csv.DictWriter(salida, fieldnames=columnas, delimiter="\t")

    escritor.writeheader()
    escritor.writerows(significativos)

sobre = 0
sub = 0

for gen in significativos:

    if gen["categoria"] == "sobreexpresado":
        sobre += 1
    else:
        sub += 1

print("Genes significativos:", len(significativos))
print("Sobreexpresados:", sobre)
print("Subexpresados:", sub)
print("Archivo generado: results/genes_significativos.tsv")
