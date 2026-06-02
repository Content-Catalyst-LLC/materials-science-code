# Base R corrosion and degradation summary

root <- getwd()
if (basename(root) == "r") {
  root <- dirname(root)
}

input <- file.path(root, "data", "synthetic", "corrosion_exposure.csv")
output <- file.path(root, "outputs", "tables", "r_corrosion_summary.csv")
dir.create(dirname(output), recursive = TRUE, showWarnings = FALSE)

corrosion <- read.csv(input)
summary <- aggregate(mass_loss_g_m2 ~ material + environment, data = corrosion, FUN = mean)
write.csv(summary, output, row.names = FALSE)
cat("Wrote", output, "\n")
