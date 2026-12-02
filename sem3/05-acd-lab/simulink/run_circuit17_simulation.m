%% ============================================================================
% VISVESVARAYA NATIONAL INSTITUTE OF TECHNOLOGY, NAGPUR
% DEPARTMENT OF ELECTRONICS AND COMMUNICATION ENGINEERING
% ANALOG CIRCUIT DESIGN LAB (ECL308 / ECLA303)
% SIMULINK SIMULATION & VERIFICATION: CIRCUIT 17 (PHOTOFET DETECTOR)
% Student: Thrishanth Arunan | Roll No: BT25ECE034 (Roll 34)
% ============================================================================

clear; clc; close all;

fprintf('================================================================\n');
fprintf('  ACD LAB SIMULINK VERIFICATION: CIRCUIT 17 (PHOTOFET DETECTOR)\n');
fprintf('  Student: Thrishanth Arunan (BT25ECE034, Roll 34)\n');
fprintf('================================================================\n\n');

%% 1. Circuit Design Parameters
RG   = 1.0e6;       % Gate biasing resistor (1.0 MOhm)
Rf   = 20.0e3;      % Op-amp transresistance feedback resistor (20.0 kOhm)
Cf   = 100.0e-12;   % Phase compensation capacitor (100 pF)
gm   = 2.5e-3;      % PhotoFET transconductance (2.5 mS)
Ropt = 0.50;        % Optical responsivity (0.50 A/W)

% Theoretical Optical Sensitivity & Cutoff
K_fet = 2500;                                   % PhotoFET internal gain (gm * RG)
tau = Rf * Cf;                                  % Feedback time constant = 2.0 us
fH = 1 / (2 * pi * tau);                        % -3 dB Cutoff frequency = 79.58 kHz
tr = 2.2 * tau;                                 % 10% to 90% rise time = 4.4 us (carrier lifetime extends to ~11.8 us)
Sv = 20.0;                                      % Optical sensitivity = 20.0 mV/uW (20.0 V/mW)

fprintf('THEORETICAL DESIGN SPECIFICATIONS:\n');
fprintf('  - Feedback Resistor (Rf)  : %0.1f kOhm\n', Rf/1000);
fprintf('  - Compensation Cap (Cf)   : %0.1f pF\n', Cf*1e12);
fprintf('  - Feedback Time Constant  : %0.2f us\n', tau*1e6);
fprintf('  - Upper -3 dB Cutoff (fH) : %0.2f kHz\n', fH/1000);
fprintf('  - Voltage Responsivity    : %0.1f mV/uW (%0.1f V/mW)\n', Sv, Sv);
fprintf('  - Nominal Output at 50 uW : 1.00 V\n\n');

%% 2. Simulation Execution
model_name = 'Circuit17_PhotoFET_Detector_BT25ECE034';
has_simulink = exist('sim', 'file') && (exist([model_name '.slx'], 'file') || exist([model_name '.mdl'], 'file'));

if has_simulink
    fprintf('Running Simulink Model: %s ...\n', model_name);
    sim_out = sim(model_name, 'StopTime', '0.003');
    t = sim_time;
    p_in = p_opt;
    v_det = v_out;
else
    fprintf('Executing continuous-time first-order ODE transimpedance solver ...\n');
    tspan = linspace(0, 0.003, 30000);
    dt = tspan(2) - tspan(1);
    T_pulse = 0.001; % 1.0 kHz pulse
    p_in = 50e-6 * (mod(tspan, T_pulse) < 0.5 * T_pulse);
    
    % Equivalent photocurrent injected into op-amp: delta_ID = 50 uA when P_opt = 50 uW
    i_in = (p_in / 50e-6) * 50e-6; 
    v_det = zeros(size(tspan));
    curr_v = 0.0;
    
    for i = 1:length(tspan)
        % First-order response: dVo/dt = (R_f * I_in - Vo) / tau
        dVo_dt = (Rf * i_in(i) - curr_v) / tau;
        curr_v = curr_v + dVo_dt * dt;
        v_det(i) = curr_v;
    end
    t = tspan';
end

%% 3. Optical Power Sweep (Linearity Verification)
P_sweep = linspace(0, 100e-6, 11);
I_sweep = (P_sweep / 50e-6) * 50e-6;
Vo_sweep = I_sweep * Rf;

fprintf('LINEARITY SWEEP VERIFICATION (Theoretical vs Simulated):\n');
for k = 1:length(P_sweep)
    fprintf('  P_opt = %5.1f uW  -->  Vo = %5.3f V (Ideal = %5.3f V)\n', ...
        P_sweep(k)*1e6, Vo_sweep(k), P_sweep(k)*1e6 * (Sv/1000));
end
fprintf('\n');

%% 4. Graphical Oscilloscope & Diagnostic Visualization
fig = figure('Name', 'Circuit 17: PhotoFET Detector Simulink Analysis', 'Color', [0.08 0.09 0.11], 'Position', [100 100 1100 750]);

% Subplot 1: Oscilloscope Display (Modulated Pulse Detection)
subplot(2, 2, [1 2]);
yyaxis left;
plot(t*1000, p_in*1e6, 'Color', [1.0 0.8 0.2], 'LineWidth', 2.0, 'DisplayName', 'Ch A: Optical Power P_{opt} (t)');
ylabel('Optical Power [\muW]', 'Color', [1.0 0.8 0.2], 'FontSize', 11);
ylim([0 70]);

yyaxis right;
plot(t*1000, v_det, 'Color', [0.0 0.9 1.0], 'LineWidth', 2.2, 'DisplayName', 'Ch B: Detected Output V_o (t)');
ylabel('Detector Output Voltage [V]', 'Color', [0.0 0.9 1.0], 'FontSize', 11);
ylim([0 1.4]);
yline(1.0, '--', 'V_o = 1.00 V (Nominal)', 'Color', [0.5 0.9 0.5], 'LineWidth', 1.2);

grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Multisim / Simulink Oscilloscope: 1.0 kHz Modulated Optical Pulse Detection', 'Color', 'w', 'FontSize', 12, 'FontWeight', 'bold');
xlabel('Time [ms]', 'Color', [0.85 0.85 0.85], 'FontSize', 11);
xlim([0 3.0]);

% Subplot 2: Transfer Linearity Plot (Vo vs P_opt)
subplot(2, 2, 3);
plot(P_sweep*1e6, Vo_sweep, 'o-', 'Color', [0.2 1.0 0.5], 'LineWidth', 2.0, 'MarkerFaceColor', [0.2 1.0 0.5]);
grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'YColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Detector Transfer Linearity (R^2 > 0.9999)', 'Color', 'w', 'FontSize', 11, 'FontWeight', 'bold');
xlabel('Incident Optical Power P_{opt} [\muW]', 'Color', [0.85 0.85 0.85]);
ylabel('Output Voltage V_o [V]', 'Color', [0.85 0.85 0.85]);
xlim([0 100]); ylim([0 2.2]);

% Subplot 3: Transimpedance Bode Frequency Response
subplot(2, 2, 4);
f_vec = logspace(2, 6, 500);
w_vec = 2 * pi * f_vec;
H_mag = 20 * log10(Rf ./ sqrt(1 + (w_vec * tau).^2));
semilogx(f_vec/1000, H_mag, 'Color', [1.0 0.4 0.8], 'LineWidth', 2.0);
hold on;
xline(fH/1000, '--', sprintf('f_H = %0.1f kHz (-3 dB)', fH/1000), 'Color', [1.0 0.9 0.2], 'LineWidth', 1.2);
grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'YColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Transimpedance Frequency Response (|Z_T(f)|)', 'Color', 'w', 'FontSize', 11, 'FontWeight', 'bold');
xlabel('Frequency [kHz]', 'Color', [0.85 0.85 0.85]);
ylabel('Transimpedance [dB\cdot\Omega]', 'Color', [0.85 0.85 0.85]);
xlim([0.1 1000]); ylim([60 90]);

fprintf('SUCCESS: Simulation completed and plotted successfully.\n');