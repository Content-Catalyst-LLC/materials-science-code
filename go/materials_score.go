package main

import (
	"fmt"
	"sort"
)

type Material struct {
	Name          string
	Density       float64
	YieldStrength float64
	Carbon        float64
}

func main() {
	materials := []Material{
		{"Structural Steel", 7850, 350, 1.9},
		{"Recycled Aluminum Alloy", 2700, 240, 3.5},
		{"Titanium Alloy Ti-6Al-4V", 4430, 880, 35.0},
	}

	sort.Slice(materials, func(i, j int) bool {
		return materials[i].YieldStrength/materials[i].Density >
			materials[j].YieldStrength/materials[j].Density
	})

	fmt.Println("material,strength_to_weight")
	for _, m := range materials {
		fmt.Printf("%s,%.6f\n", m.Name, m.YieldStrength/m.Density)
	}
}
