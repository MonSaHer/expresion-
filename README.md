# Análisis de expresión génica IAV

## Descripción

Este proyecto analiza resultados de expresión diferencial, que los obtenemos mediante DESeq2.

## Criterios de selección
 consideramos un gen diferencialmente expresado si:

- padj < 0.05
- |log2FoldChange| >= 1

## Archivos

- data/iav_deseq2_results.tsv
- analyze_iav.py
- results/genes_significativos.tsv

## Ejecución

```bash
python3 analyze_iav.py
```

## Resultados obtenidos

- 100 genes significativos
- 60 genes sobreexpresados
- 40 genes subexpresados