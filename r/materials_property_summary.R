# Base R materials property summary

args <- commandArgs(trailingOnly = FALSE)
file_arg <- "--file="
script_path <- sub(file_arg, "", grep(file_arg, args, value = TRUE))
if (length(script_path) > 0) {
  root <- normalizePath(file.path(dirname(script_path[1]), ".."), mustWork = FALSE)
} else {
  root <- getwd()
}

input <- file.path(root, "data", "synthetic", "material_properties.csv")
output <- file.path(root, "outputs", "tables", "r_material_family_summary.csv")
dir.create(dirname(output), recursive = TRUE, showWarnings = FALSE)

materials <- read.csv(input)
summary <- aggregate(
  cbind(density_kg_m3, yield_strength_mpa, embodied_carbon_kg_co2e_per_kg) ~ family,
  data = materials,
  FUN = mean
)

write.csv(summary, output, row.names = FALSE)
cat("Wrote", output, "\n")
