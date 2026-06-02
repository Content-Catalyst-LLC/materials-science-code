# Simple Julia structure-property teaching model

materials = [
    ("Structural Steel", 7850.0, 350.0, 200.0),
    ("Recycled Aluminum Alloy", 2700.0, 240.0, 69.0),
    ("Titanium Alloy Ti-6Al-4V", 4430.0, 880.0, 114.0)
]

mkpath(joinpath(@__DIR__, "..", "outputs", "tables"))
output = joinpath(@__DIR__, "..", "outputs", "tables", "julia_structure_property.csv")

open(output, "w") do io
    println(io, "material,strength_to_weight,stiffness_to_weight")
    for (name, density, strength, modulus) in materials
        println(io, "$name,$(strength / density),$(modulus / density)")
    end
end

println("Wrote $output")
