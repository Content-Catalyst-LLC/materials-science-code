-- Materials with high strength-to-weight teaching proxy
SELECT
    material,
    family,
    yield_strength_mpa / density_kg_m3 AS strength_to_weight
FROM materials
ORDER BY strength_to_weight DESC;

-- Low embodied-carbon materials in the synthetic dataset
SELECT
    material,
    family,
    embodied_carbon_kg_co2e_per_kg,
    recyclability_score
FROM materials
WHERE embodied_carbon_kg_co2e_per_kg < 5
ORDER BY embodied_carbon_kg_co2e_per_kg ASC;
