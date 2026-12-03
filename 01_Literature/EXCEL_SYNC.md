# Excel synchronization

The canonical file is `references.csv`. On each commit to that file, GitHub Actions regenerates `WaveletBC7_Literature_Matrix.xlsx` with eight worksheet tabs. The workbook is a readable, filterable view of the CSV and associated study plans. Changes made only in the XLSX will be overwritten by the next synchronization; edit CSV to preserve changes. Download the workbook via GitHub's **Download raw file** button.

The local full-featured Excel template can be more richly formatted; GitHub's synchronized version is deliberately lightweight and dependency-free. Do not mark a bibliography entry fully verified without checking its original publication/library metadata.
