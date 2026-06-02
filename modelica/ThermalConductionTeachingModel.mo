model ThermalConductionTeachingModel
  parameter Real k = 45 "Thermal conductivity W/mK";
  parameter Real area = 0.01 "Area m2";
  parameter Real length = 0.1 "Length m";
  parameter Real hot = 373.15 "Hot side K";
  parameter Real cold = 293.15 "Cold side K";
  Real q "Heat transfer rate W";
equation
  q = k * area * (hot - cold) / length;
end ThermalConductionTeachingModel;
