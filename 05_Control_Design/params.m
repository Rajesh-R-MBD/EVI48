% EVI-48 motor parameters, Option B (interior PM).
% All values marked ASSUMED are not from a real motor datasheet.
p.pole_pairs = 4;          % from Phase 1 sizing
p.psi_m      = 0.0238;     % Wb, from Phase 1 sizing
p.Rs         = 6e-3;       % ohm at 25 degC, ASSUMED
p.Ld         = 80e-6;      % H, ASSUMED
p.Lq         = 160e-6;     % H, ASSUMED
p.J          = 0.008;      % kg*m^2, ASSUMED
p.I_peak     = 300;        % A, peak phase current (requirement)
p.n_max      = 6000;       % rpm (requirement)
p.Vdc_min    = 39;         % V
p.Vdc_nom    = 48;         % V
p.Vdc_max    = 58;         % V
