#[derive(Debug)]
struct Material {
    name: &'static str,
    density: f64,
    yield_strength: f64,
}

fn main() {
    let mut materials = vec![
        Material { name: "Structural Steel", density: 7850.0, yield_strength: 350.0 },
        Material { name: "Recycled Aluminum Alloy", density: 2700.0, yield_strength: 240.0 },
        Material { name: "Titanium Alloy Ti-6Al-4V", density: 4430.0, yield_strength: 880.0 },
    ];

    materials.sort_by(|a, b| {
        let score_a = a.yield_strength / a.density;
        let score_b = b.yield_strength / b.density;
        score_b.partial_cmp(&score_a).unwrap()
    });

    println!("material,strength_to_weight");
    for material in materials {
        println!("{},{}", material.name, material.yield_strength / material.density);
    }
}
