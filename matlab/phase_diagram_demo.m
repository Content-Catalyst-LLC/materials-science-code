% Simple MATLAB/Octave-compatible binary phase diagram teaching data

composition = 0:0.05:1;
liquidus = 660 - 180 .* composition + 40 .* composition .* (1 - composition);
solidus = 548 - 90 .* composition - 25 .* composition .* (1 - composition);

disp("composition,liquidus_c,solidus_c")
for i = 1:length(composition)
    fprintf("%.2f,%.2f,%.2f\n", composition(i), liquidus(i), solidus(i));
end
