# Base R lifecycle comparison

root <- getwd()
if (basename(root) == "r") {
  root <- dirname(root)
}

input <- file.path(root, "data", "synthetic", "lifecycle_inventory.csv")
output <- file.path(root, "outputs", "tables", "r_lifecycle_comparison.csv")
dir.create(dirname(output), recursive = TRUE, showWarnings = FALSE)

lca <- read.csv(input)
lca$gross_kg_co2e <- lca$kg_material * lca$embodied_carbon_kg_co2e_per_kg
lca$net_kg_co2e <- lca$gross_kg_co2e -
  (lca$gross_kg_co2e * lca$recycled_content_fraction * 0.20) -
  (lca$gross_kg_co2e * lca$end_of_life_recovery_fraction * 0.15)

write.csv(lca, output, row.names = FALSE)
cat("Wrote", output, "\n")
