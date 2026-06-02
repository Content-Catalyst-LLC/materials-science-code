# Lightweight Julia diffusion simulation

function simulate_diffusion(nodes::Int=21, steps::Int=80, alpha::Float64=0.25)
    if alpha > 0.5
        error("alpha must be <= 0.5 for stability")
    end

    c = zeros(Float64, nodes)
    c[1] = 1.0

    for _ in 1:steps
        new = copy(c)
        for i in 2:(nodes - 1)
            new[i] = c[i] + alpha * (c[i - 1] - 2c[i] + c[i + 1])
        end
        new[1] = 1.0
        new[end] = new[end - 1]
        c = new
    end

    return c
end

profile = simulate_diffusion()
mkpath(joinpath(@__DIR__, "..", "outputs", "tables"))
output = joinpath(@__DIR__, "..", "outputs", "tables", "julia_diffusion_profile.csv")
open(output, "w") do io
    println(io, "node,concentration")
    for (i, value) in enumerate(profile)
        println(io, "$(i),$(round(value, digits=6))")
    end
end
println("Wrote $output")
