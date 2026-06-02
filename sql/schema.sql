CREATE TABLE IF NOT EXISTS materials (
    material TEXT PRIMARY KEY,
    family TEXT NOT NULL,
    density_kg_m3 REAL NOT NULL,
    yield_strength_mpa REAL,
    elastic_modulus_gpa REAL,
    thermal_conductivity_w_mk REAL,
    embodied_carbon_kg_co2e_per_kg REAL,
    recyclability_score REAL
);

CREATE TABLE IF NOT EXISTS lifecycle_inventory (
    material TEXT,
    kg_material REAL,
    embodied_carbon_kg_co2e_per_kg REAL,
    recycled_content_fraction REAL,
    service_life_years REAL,
    end_of_life_recovery_fraction REAL
);
