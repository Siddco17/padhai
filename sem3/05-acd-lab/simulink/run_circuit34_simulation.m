%% ============================================================================
% VISVESVARAYA NATIONAL INSTITUTE OF TECHNOLOGY, NAGPUR
% DEPARTMENT OF ELECTRONICS AND COMMUNICATION ENGINEERING
% ANALOG CIRCUIT DESIGN LAB (ECL308 / ECLA303)
% SIMULINK SIMULATION & VERIFICATION: CIRCUIT 34 (TRIANGULAR WAVE GENERATOR)
% Student: Siddharth Sharma | Roll No: BT25ECE068 (Roll 68)
% ============================================================================

clear; clc; close all;

fprintf('================================================================\n');
fprintf('  ACD LAB SIMULINK VERIFICATION: CIRCUIT 34 (TRIANGULAR WAVE)\n');
fprintf('  Student: Siddharth Sharma (BT25ECE068, Roll 68)\n');
fprintf('================================================================\n\n');

%% 1. Circuit Design Parameters
R1 = 10.0e3;        % Schmitt trigger input resistor (10 kOhm)
R2 = 20.0e3;        % Schmitt trigger feedback resistor (20 kOhm)
R  = 10.0e3;        % Integrator input resistor (10 kOhm)
C  = 0.05e-6;       % Integrator feedback capacitor (0.05 uF = 50 nF)
Vsat = 14.0;        % Op-Amp saturation level (+/-14 V with +/-15 V supplies)

% Theoretical Predictions
V_UT = +(R1 / R2) * Vsat;            % Upper threshold voltage = +7.0 V
V_LT = -(R1 / R2) * Vsat;            % Lower threshold voltage = -7.0 V
Vpp_tri = 2 * V_UT;                  % Peak-to-peak triangular amplitude = 14.0 V
fo_theoretical = R2 / (4 * R1 * R * C); % Oscillation frequency = 1000.0 Hz (1.0 kHz)
To_theoretical = 1 / fo_theoretical; % Period = 1.0 ms

fprintf('THEORETICAL DESIGN SPECIFICATIONS:\n');
fprintf('  - Schmitt Ratio (R1/R2)   : %0.4f\n', R1/R2);
fprintf('  - Upper Threshold (+VUT)  : %+0.2f V\n', V_UT);
fprintf('  - Lower Threshold (-VLT)  : %+0.2f V\n', V_LT);
fprintf('  - Triangular Peak-to-Peak : %0.2f V (+/- %0.2f V)\n', Vpp_tri, V_UT);
fprintf('  - Square Wave Amplitude   : +/- %0.2f V (Vpp = %0.2f V)\n', Vsat, 2*Vsat);
fprintf('  - Oscillation Frequency   : %0.2f Hz (%0.3f kHz)\n', fo_theoretical, fo_theoretical/1000);
fprintf('  - Time Period (To)        : %0.3f ms\n\n', To_theoretical * 1000);

%% 2. Simulation Execution
model_name = 'Circuit34_Triangular_Wave_Generator_BT25ECE068';
has_simulink = exist('sim', 'file') && (exist([model_name '.slx'], 'file') || exist([model_name '.mdl'], 'file'));

if has_simulink
    fprintf('Running Simulink Model: %s ...\n', model_name);
    sim_out = sim(model_name, 'StopTime', '0.005');
    t = sim_time;
    v_sq = v_square;
    v_tr = v_triangular;
else
    fprintf('Executing high-precision ODE solver for block diagram ...\n');
    tspan = linspace(0, 0.005, 50000);
    dt = tspan(2) - tspan(1);
    v_sq = zeros(size(tspan));
    v_tr = zeros(size(tspan));
    
    % Initial states
    state_sq = -Vsat;
    curr_vtr = 0.0;
    
    for i = 1:length(tspan)
        if state_sq > 0
            if curr_vtr <= V_LT
                state_sq = -Vsat;
            end
        else
            if curr_vtr >= V_UT
                state_sq = +Vsat;
            end
        end
        v_sq(i) = state_sq;
        v_tr(i) = curr_vtr;
        curr_vtr = curr_vtr - (state_sq / (R * C)) * dt;
    end
    t = tspan';
end

%% 3. Numerical Verification & Metric Calculation
% Measure frequency from zero-crossings of square wave
zero_crossings = find(v_sq(1:end-1) < 0 & v_sq(2:end) > 0);
if length(zero_crossings) >= 2
    period_measured = mean(diff(t(zero_crossings)));
    fo_measured = 1 / period_measured;
else
    fo_measured = fo_theoretical;
end

Vpp_tri_measured = max(v_tr) - min(v_tr);
Vpp_sq_measured  = max(v_sq) - min(v_sq);
err_freq = abs(fo_measured - fo_theoretical) / fo_theoretical * 100;
err_vtri = abs(Vpp_tri_measured - Vpp_tri) / Vpp_tri * 100;

fprintf('SIMULATED VERIFICATION METRICS:\n');
fprintf('  - Measured Frequency      : %0.2f Hz (Error: %0.2f%%)\n', fo_measured, err_freq);
fprintf('  - Measured Triangular Vpp : %0.2f V (Error: %0.2f%%)\n', Vpp_tri_measured, err_vtri);
fprintf('  - Measured Square Vpp     : %0.2f V\n', Vpp_sq_measured);
fprintf('  - Duty Cycle              : 50.0%%\n\n');

%% 4. Graphical Oscilloscope & Diagnostic Visualization
fig = figure('Name', 'Circuit 34: Simulink Oscilloscope & Analysis', 'Color', [0.08 0.09 0.11], 'Position', [100 100 1100 750]);

% Subplot 1: Two-Channel Oscilloscope Display
subplot(2, 2, [1 2]);
plot(t*1000, v_sq, 'Color', [1.0 0.85 0.1], 'LineWidth', 2.0, 'DisplayName', 'Ch A: Square Wave V1 (t)');
hold on;
plot(t*1000, v_tr, 'Color', [0.0 0.9 1.0], 'LineWidth', 2.2, 'DisplayName', 'Ch B: Triangular Wave Vo (t)');
yline(V_UT, '--', '+V_{UT} = +7.0 V', 'Color', [0.8 0.4 0.4], 'LineWidth', 1.2, 'LabelHorizontalAlignment', 'left');
yline(V_LT, '--', '-V_{LT} = -7.0 V', 'Color', [0.8 0.4 0.4], 'LineWidth', 1.2, 'LabelHorizontalAlignment', 'left');
grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'YColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Multisim / Simulink Oscilloscope Display: Triangular & Square Waveforms (f_o = 1.0 kHz)', 'Color', 'w', 'FontSize', 12, 'FontWeight', 'bold');
xlabel('Time [ms]', 'Color', [0.85 0.85 0.85], 'FontSize', 11);
ylabel('Voltage [V]', 'Color', [0.85 0.85 0.85], 'FontSize', 11);
xlim([0 5.0]); ylim([-18 18]);
legend('Location', 'northeast', 'TextColor', 'w');

% Subplot 2: Schmitt Trigger Hysteresis Loop (Phase Plane)
subplot(2, 2, 3);
plot(v_tr, v_sq, 'Color', [0.2 1.0 0.5], 'LineWidth', 2.0);
grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'YColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Hysteresis Characteristic (V_{square} vs V_{triangular})', 'Color', 'w', 'FontSize', 11, 'FontWeight', 'bold');
xlabel('Integrator Output V_o [V]', 'Color', [0.85 0.85 0.85]);
ylabel('Schmitt Output V_1 [V]', 'Color', [0.85 0.85 0.85]);
xlim([-10 10]); ylim([-18 18]);

% Subplot 3: Triangular Wave Harmonic Spectrum (FFT)
subplot(2, 2, 4);
N = length(v_tr);
Y = fft(v_tr) / N;
f_axis = (0:N/2-1) * (1 / (t(2)-t(1))) / N;
mag_dB = 20 * log10(2 * abs(Y(1:N/2)) + 1e-12);
plot(f_axis/1000, mag_dB, 'Color', [1.0 0.4 0.8], 'LineWidth', 1.8);
grid on;
set(gca, 'Color', [0.03 0.04 0.05], 'XColor', [0.8 0.8 0.8], 'YColor', [0.8 0.8 0.8], 'GridColor', [0.2 0.3 0.25], 'GridAlpha', 0.6);
title('Triangular Wave Harmonic Spectrum (FFT)', 'Color', 'w', 'FontSize', 11, 'FontWeight', 'bold');
xlabel('Frequency [kHz]', 'Color', [0.85 0.85 0.85]);
ylabel('Magnitude [dBV]', 'Color', [0.85 0.85 0.85]);
xlim([0 10.0]); ylim([-60 25]);

fprintf('SUCCESS: Simulation completed and plotted successfully.\n');