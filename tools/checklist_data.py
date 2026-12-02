"""
Comprehensive Curriculum Data for VNIT ECE Sem 3 (NEP 2025).
Contains all 7 subjects broken down into units, granular subtopics, topic types, and default priorities.
"""

SUBJECTS_DATA = [
    {
        "id": "la",
        "sheet_name": "1. Linear Algebra",
        "name": "Linear Algebra for ML",
        "full_name": "Linear Algebra for Machine Learning Applications",
        "code": "ECL3xx",
        "credits": "3 Credits (3-0-0)",
        "category": "Department Core Theory",
        "prefix": "LA",
        "books": "Gilbert Strang (4e); Stephen Boyd & Vandenberghe; Carl D. Meyer",
        "midsem_status": "Paper filed (Slot C, 30M); Score pending",
        "endsem_target": "35+ / 50 (Target Grade: BB / 8)",
        "strategy": "Strang 18.06 problem patterns: Gaussian elimination, complete solution x=xp+N(A), rank-nullity, projections, Gram-Schmidt, and SVD.",
        "units": [
            {
                "unit_id": "Unit 1",
                "unit_name": "Systems of Linear Equations, Elimination & Matrix Inverses",
                "topics": [
                    ("Row picture vs Column picture of Ax = b (Hyperplanes intersection vs linear combinations of columns)", "Theory", "High", "Strang §1.2"),
                    ("Matrix multiplication viewpoints: row combinations, column combinations, outer products of rank 1", "Theory", "Medium", "Strang §1.4"),
                    ("Gaussian Elimination: forward elimination, pivot selection, row operations, echelon form U", "Problem / Numerical", "High", "Midsem core; PS2 #5"),
                    ("Elimination matrices E_ij, permutation matrices P, elementary row operations", "Derivation", "High", "PS2 #9, #10"),
                    ("PA = LU Decomposition: calculating multipliers l_ij without row swaps and with partial pivoting", "Problem / Numerical", "High", "Strang §1.5"),
                    ("Matrix Invertibility: full rank condition, non-zero pivots, Gauss-Jordan elimination [A | I] -> [I | A^-1]", "Problem / Numerical", "High", "PS2 #11; 2x2 formula"),
                    ("Computational complexity of Gaussian elimination (flop count ~ 2/3 n^3 for elimination, n^2 for back-sub)", "Theory", "Low", "Strang §1.3"),
                    ("Symmetric matrices and Transpose properties: (AB)^T = B^T A^T, (A^-1)^T = (A^T)^-1", "Theory", "Medium", "Strang §1.6")
                ]
            },
            {
                "unit_id": "Unit 2",
                "unit_name": "Vector Spaces, Subspaces & Complete Solution Structure",
                "topics": [
                    ("Vector space axioms, subspace verification rules (closed under addition and scalar multiplication)", "Theory", "Medium", "Strang §2.1"),
                    ("The Four Fundamental Subspaces of a matrix A (m x n): C(A), N(A), C(A^T), N(A^T)", "Theory", "High", "Strang §2.4"),
                    ("Null space N(A): pivot variables vs free variables, setting free variables to 1/0, special solutions", "Problem / Numerical", "High", "Midsem Q1; Strang §2.2"),
                    ("Complete solution x = x_p + x_n to Ax = b: finding particular solution x_p, conditions for 0, 1, or inf solutions", "Problem / Numerical", "High", "PS2 #6, #7"),
                    ("Linear Independence: definition via c1*v1 + ... + ck*vk = 0, columns of A being independent iff N(A)={0}", "Theory", "High", "Strang §2.3"),
                    ("Spanning sets, Basis of a subspace, Dimension: minimal spanning set and maximal independent set", "Theory", "High", "Strang §2.3"),
                    ("Rank of a matrix r: row rank = column rank, Full column rank (r = n), Full row rank (r = m)", "Theory", "High", "Lecture 10-11"),
                    ("Rank-Nullity Theorem (dim C(A) + dim N(A) = n) and dimensions of all 4 subspaces", "Derivation", "High", "Strang §2.4"),
                    ("Linear Transformations / Maps: matrix representation T(x) = Ax, Kernel (null space) and Image (column space)", "Theory", "Medium", "Strang §7.1"),
                    ("Injective (one-to-one) vs Surjective (onto) vs Bijective (isomorphism) linear mappings", "Theory", "Medium", "Midsem 2026")
                ]
            },
            {
                "unit_id": "Unit 3",
                "unit_name": "Orthogonality, Projections & Least Squares Estimation",
                "topics": [
                    ("Inner product spaces, inner product axioms, Euclidean norm ||x|| = sqrt(x^T x), Cauchy-Schwarz inequality", "Theory", "Medium", "Strang §3.1"),
                    ("Orthogonal vectors, orthogonal subspaces: N(A) is orthogonal complement of C(A^T) in R^n", "Theory", "High", "Strang §3.1"),
                    ("Orthogonal Projection onto a 1D line: projection scalar c = (a^T b)/(a^T a), projection vector p = c*a", "Derivation", "High", "Strang §3.2"),
                    ("Projection onto a general subspace: Projection Matrix P = A(A^T A)^-1 A^T, properties P^2 = P, P^T = P", "Derivation", "High", "Strang §3.2"),
                    ("Least Squares Problem: finding x_hat minimizing ||Ax - b||^2, geometric interpretation of error vector e = b - Ax_hat", "Theory", "High", "Strang §3.3; Endsem core"),
                    ("Normal Equations (A^T A) x_hat = A^T b: invertibility of A^T A (true iff columns of A are linearly independent)", "Derivation", "High", "Strang §3.3"),
                    ("Fitting a straight line y = C + D*t to experimental data using least squares normal equations", "Problem / Numerical", "High", "Fitting drill"),
                    ("Orthonormal bases: properties q_i^T q_j = delta_ij, orthogonal matrices Q (Q^T Q = I), norm preservation", "Theory", "High", "Strang §3.4"),
                    ("Gram-Schmidt Orthogonalization Process: constructing orthonormal basis from independent vectors", "Problem / Numerical", "High", "Strang §3.4"),
                    ("QR Factorization A = Q*R: upper triangular matrix R = Q^T A, solving least squares via R x_hat = Q^T b", "Derivation", "High", "Strang §3.4"),
                    ("Signal space representation: continuous and discrete-time signals as vectors in Hilbert space", "Theory", "Medium", "Coursebook p.20")
                ]
            },
            {
                "unit_id": "Unit 4",
                "unit_name": "Eigenvalues, Eigenvectors & Spectral Decomposition",
                "topics": [
                    ("The Eigenvalue equation Ax = lambda*x: characteristic polynomial det(A - lambda*I) = 0, trace and determinant", "Problem / Numerical", "High", "Strang §5.1; 2x2 & 3x3"),
                    ("Properties of eigenvalues: sum of eigenvalues = trace(A), product of eigenvalues = det(A), shifts A + c*I", "Theory", "High", "Strang §5.1"),
                    ("Algebraic multiplicity vs Geometric multiplicity of an eigenvalue, defective matrices", "Theory", "Medium", "Strang §5.2"),
                    ("Diagonalization A = S * Lambda * S^-1: condition of n independent eigenvectors, powers A^k = S * Lambda^k * S^-1", "Problem / Numerical", "High", "Strang §5.2"),
                    ("Solving systems of linear differential / difference equations using eigenvalue diagonalization", "Problem / Numerical", "Medium", "Strang §5.3"),
                    ("Symmetric Matrices: real eigenvalues, orthogonal eigenvectors, Spectral Theorem A = Q * Lambda * Q^T", "Derivation", "High", "Strang §6.4"),
                    ("Quadratic Forms q(x) = x^T A x: Positive definite, positive semi-definite, negative definite, indefinite matrices", "Theory", "High", "Strang §6.5"),
                    ("Tests for Positive Definiteness: all eigenvalues > 0, all upper-left subdeterminants > 0, Cholesky A = R^T R", "Problem / Numerical", "High", "Strang §6.5")
                ]
            },
            {
                "unit_id": "Unit 5",
                "unit_name": "Singular Value Decomposition (SVD), PCA & Signal Subspace Methods",
                "topics": [
                    ("Singular Value Decomposition (SVD) definition A = U * Sigma * V^T for any m x n matrix", "Theory", "High", "Strang §6.7; Endsem core"),
                    ("Singular values sigma_i = sqrt(lambda_i(A^T A)), Left singular vectors U (eigenvectors of AA^T)", "Problem / Numerical", "High", "Computation drill"),
                    ("Right singular vectors V (eigenvectors of A^T A), relation Av_i = sigma_i u_i", "Derivation", "High", "Strang §6.7"),
                    ("Geometric interpretation of SVD: mapping the unit sphere into a hyper-ellipsoid", "Theory", "Medium", "Boyd App. A"),
                    ("Low-rank matrix approximation: Eckart-Young-Mirsky theorem, truncating SVD to rank k", "Theory", "High", "Image compression app"),
                    ("Covariance Matrix Sigma_X = (1/N) X_c^T X_c: symmetry, positive semi-definiteness, variance along directions", "Derivation", "High", "Coursebook p.20"),
                    ("Principal Component Analysis (PCA): finding principal directions maximizing variance, connection to SVD", "Derivation", "High", "FoML bridge"),
                    ("Signal Subspace Methods: partitioning into signal subspace and noise subspace, application in estimation", "Theory", "Medium", "Coursebook p.20"),
                    ("MIMO Channel Modeling and Beamforming using SVD of channel matrix H", "Theory", "Medium", "Coursebook p.20")
                ]
            },
            {
                "unit_id": "Unit 6",
                "unit_name": "Optimization Fundamentals (Convexity, Gradient Descent & KKT)",
                "topics": [
                    ("Optimization problem formulation: objective function f_0(x), inequality constraints f_i(x) <= 0, equality h_i(x) = 0", "Theory", "Medium", "Boyd Ch 1-2"),
                    ("Convex Sets: line segment, hyperplanes, halfspaces, polyhedra, intersection of convex sets", "Theory", "Medium", "Boyd Ch 2"),
                    ("Convex Functions: epigraph, first-order condition (tangent hyperplane underestimator), second-order condition (Hessian >= 0)", "Derivation", "High", "Boyd Ch 3"),
                    ("Conditions for global optimality in convex problems: any local minimum is a global minimum", "Theory", "High", "Boyd Ch 4"),
                    ("Unconstrained Optimization: Gradient Descent algorithm x_{k+1} = x_k - alpha * grad f(x_k), step size selection", "Problem / Numerical", "High", "FoML / LA cross-drill"),
                    ("Newton's Method for optimization: Hessian inverse Delta x_nt = - (grad^2 f)^-1 grad f, quadratic convergence", "Derivation", "Medium", "Boyd Ch 9"),
                    ("Constrained Optimization: Lagrange Multipliers for equality constraints L(x, nu) = f_0(x) + sum nu_i h_i(x)", "Problem / Numerical", "High", "Boyd Ch 5"),
                    ("Karush-Kuhn-Tucker (KKT) Conditions: Primal feasibility, Dual feasibility, Complementary slackness, Stationarity", "Derivation", "High", "Coursebook p.20"),
                    ("Applications: Parameter tuning and regularized loss in ML, resource allocation in communication systems", "Theory", "Medium", "Boyd Ch 5")
                ]
            }
        ]
    },
    {
        "id": "dchd",
        "sheet_name": "2. DCHD",
        "name": "Digital Circuits & Hardware Design",
        "full_name": "Digital Circuits and Hardware Design",
        "code": "ECL 216",
        "credits": "5 Credits (3-1-2)",
        "category": "Department Core Anchor (5 cr)",
        "prefix": "DC",
        "books": "Mano & Ciletti (5e); Kohavi & Niraj K. Jha (3e); Brown & Vranesic (VHDL)",
        "midsem_status": "18 / 30 (Solid anchor base; protect 5 cr weight)",
        "endsem_target": "38+ / 50 (Target Grade: AB / 9)",
        "strategy": "Quine-McCluskey, 5-var K-maps, MUX leftover-variable, counter design, overlapping sequence detectors, and HDL templates.",
        "units": [
            {
                "unit_id": "Unit 1",
                "unit_name": "Number Systems, Arithmetic Codes & Boolean Algebra",
                "topics": [
                    ("Radix number systems: conversions between binary, octal, decimal, hexadecimal, and base-r (including fractions)", "Problem / Numerical", "High", "Tutorial 1; Mano Ch 1"),
                    ("Signed number representations: Signed magnitude, 1's complement, and 2's complement arithmetic", "Problem / Numerical", "High", "S25 Q1a; Mano §1.5"),
                    ("Subtraction using 1's and 2's complement (M - N cases: positive result vs negative result with end-around carry)", "Problem / Numerical", "High", "Tutorial 1; DCMP Q1a"),
                    ("Arithmetic overflow detection in 2's complement addition/subtraction (carry into sign bit XOR carry out)", "Theory", "High", "Mano §1.5"),
                    ("Binary Codes: BCD (8421), Excess-3 (self-complementing property), Gray code (reflected binary, unit-distance)", "Problem / Numerical", "High", "Tutorial 1; S25 Q1b"),
                    ("Gray to Binary and Binary to Gray code conversion logic and XOR gate implementation", "Problem / Numerical", "High", "Mano §1.7"),
                    ("Parity generation and checking: Even and odd parity, error detection codes", "Theory", "Medium", "Mano §1.7"),
                    ("Boolean Algebra Postulates & Theorems: Idempotent, Involution, Absorption, Consensus theorem", "Derivation", "High", "Tutorial 2; Mano Ch 2"),
                    ("De Morgan's Laws for n variables: (A + B + ...)' = A'B'... and (A*B*...)' = A' + B' + ...", "Derivation", "High", "Tutorial 2"),
                    ("Canonical Forms: Minterms (m_i), Maxterms (M_i), Canonical SOP and POS representations, duality principle", "Problem / Numerical", "High", "Tutorial 2"),
                    ("Two-Level Logic Implementations: Universal NAND-NAND and NOR-NOR synthesis, bubble logic", "Problem / Numerical", "High", "Tutorial 2; Mano §3.7")
                ]
            },
            {
                "unit_id": "Unit 2",
                "unit_name": "Combinational Logic Minimization (K-Maps & Quine-McCluskey)",
                "topics": [
                    ("K-map representation: Gray code indexing, adjacency, grouping into pairs, quads, octets for 2, 3, and 4 variables", "Problem / Numerical", "High", "Tutorial 3; Mano Ch 3"),
                    ("Implicants, Prime Implicants (PI), and Essential Prime Implicants (EPI) identification", "Problem / Numerical", "High", "Tutorial 3; S24 Q1"),
                    ("Handling Don't-Care conditions (d / X) in K-maps for optimal logic minimization", "Problem / Numerical", "High", "Tutorial 3"),
                    ("5-Variable K-Maps: two 4x4 overlays (A=0 and A=1 planes), 3D adjacency grouping", "Problem / Numerical", "High", "Tutorial 5; Midsem core"),
                    ("Quine-McCluskey (QM / Tabular Method) Step 1: grouping minterms by number of 1s in binary representation", "Problem / Numerical", "High", "Coursebook p.26; S24 Q1 (8M)"),
                    ("QM Step 2: systematic column matching, single-bit difference elimination, generating all prime implicants", "Problem / Numerical", "High", "Tutorial 5; 5-variable drill"),
                    ("QM Step 3: Prime Implicant Table construction, identifying essential prime implicants via single-check columns", "Problem / Numerical", "High", "Tutorial 5"),
                    ("QM Step 4: cyclic prime implicant tables, Petrick's method, row and column dominance reduction", "Problem / Numerical", "High", "Kohavi & Jha Ch 4")
                ]
            },
            {
                "unit_id": "Unit 3",
                "unit_name": "Combinational MSI Circuits (Adders, Comparators, Decoders & MUX)",
                "topics": [
                    ("Half Adder (HA) and Full Adder (FA) design: logic equations, NAND implementation", "Derivation", "High", "Mano §4.3"),
                    ("Half Subtractor (HS) and Full Subtractor (FS) design: borrow equations", "Derivation", "Medium", "Mano §4.4"),
                    ("4-bit Parallel Adder / Subtractor using IC 7483 and XOR control (M=0 add, M=1 subtract)", "Problem / Numerical", "High", "Midsem map; Mano §4.5"),
                    ("Carry Lookahead Adder (CLA): Carry Generate G_i = A_i*B_i and Propagate P_i = A_i XOR B_i equations", "Derivation", "High", "Mano §4.5"),
                    ("BCD Adder design: correction logic (add 6 / 0110 when sum > 9 or carry = 1) using two 4-bit adders", "Derivation", "High", "Mano §4.6"),
                    ("Magnitude Comparator: 1-bit, 2-bit, and 4-bit comparator (IC 7485) cascading for word comparison", "Problem / Numerical", "High", "Tutorial 4"),
                    ("Decoders: 2-to-4 and 3-to-8 active-low decoders (IC 74138), enable gating, decoder expansion (3:8 to 4:16)", "Problem / Numerical", "High", "Tutorial 4; Mano §4.9"),
                    ("Implementing arbitrary multi-output Boolean functions using Decoders and OR/NAND gates", "Problem / Numerical", "High", "Tutorial 4"),
                    ("Priority Encoders: 8-to-3 priority encoder (IC 74148), valid bit V, priority resolution", "Problem / Numerical", "High", "Tutorial 4; Mano §4.9"),
                    ("Multiplexers (MUX): 2:1, 4:1, 8:1 (IC 74151), 16:1 MUX architecture, cascading MUX trees", "Problem / Numerical", "High", "Tutorial 4; Mano §4.10"),
                    ("Boolean function implementation using MUX: Standard n-select line method vs (n-1) select lines with Leftover Variable", "Problem / Numerical", "High", "MST S24 / S25 staple"),
                    ("Demultiplexers (DEMUX): 1-to-4, 1-to-8 demultiplexer design and dual relation to decoders", "Theory", "Medium", "Mano §4.9")
                ]
            },
            {
                "unit_id": "Unit 4",
                "unit_name": "Latches, Flip-Flops & Timing Parameters",
                "topics": [
                    ("Combinational vs Sequential circuits: feedback paths, memory states, classification into synchronous/asynchronous", "Theory", "Medium", "Mano Ch 5"),
                    ("SR Latch using NOR gates and NAND gates: truth tables, active-high vs active-low, forbidden invalid state (S=R=1)", "Theory", "High", "Mano §5.2"),
                    ("Gated SR Latch, Gated D Latch (transparent latch), race conditions in level-sensitive latches", "Theory", "High", "Mano §5.3"),
                    ("Edge-Triggered Flip-Flops: D Flip-Flop (IC 7474), internal master-slave and NAND steering gate architectures", "Theory", "High", "Mano §5.4"),
                    ("JK Flip-Flop: overcoming indeterminate state, toggle mode (J=K=1)", "Theory", "High", "Mano §5.4"),
                    ("Race-Around Condition in level-triggered JK flip-flop (when pulse width t_p > propagation delay t_pd)", "Derivation", "High", "Endsem classic"),
                    ("Elimination of Race-Around: Master-Slave JK Flip-Flop (IC 7473/7476) and edge-triggering mechanisms", "Derivation", "High", "Mano §5.4"),
                    ("T Flip-Flop (Toggle flip-flop) architecture and truth table", "Theory", "Medium", "Mano §5.4"),
                    ("Characteristic Tables, Characteristic Equations (Q_{next} for SR, JK, D, T), and Excitation Tables", "Derivation", "High", "Formula sheet must-know"),
                    ("Flip-Flop Conversion: converting any given flip-flop into target flip-flop using excitation table & K-map", "Problem / Numerical", "High", "Kohavi Ch 9"),
                    ("Timing Parameters: Setup time t_su, Hold time t_h, Clock-to-Q delay t_pd, clock skew, maximum clock frequency f_max", "Problem / Numerical", "High", "STA intro")
                ]
            },
            {
                "unit_id": "Unit 5",
                "unit_name": "Registers, Synchronous & Asynchronous Counters",
                "topics": [
                    ("Shift Registers: SISO, SIPO, PISO, PIPO architectures, timing waveforms", "Theory", "Medium", "Mano §6.1-6.2"),
                    ("Universal Shift Register (IC 74194): mode control S1 S0 (hold, shift right, shift left, parallel load)", "Problem / Numerical", "High", "Mano §6.2"),
                    ("Ring Counter: n-bit ring counter (n states, mod-n), self-starting logic and state diagram", "Problem / Numerical", "High", "Mano §6.5"),
                    ("Twisted Ring / Johnson Counter: n flip-flops producing 2n states, decoding gates for states", "Problem / Numerical", "High", "Mano §6.5"),
                    ("Asynchronous (Ripple) Up and Down Counters: cascading toggle flip-flops, propagation delay accumulation", "Problem / Numerical", "High", "Mano §6.3"),
                    ("Mod-N Asynchronous Counter: feedback reset using NAND gate and asynchronous clear pins", "Problem / Numerical", "High", "Mano §6.3"),
                    ("Synchronous Counter Design Procedure: state diagram, state table, excitation table, K-maps for J-K/D inputs", "Problem / Numerical", "High", "Mano §6.4; Endsem core"),
                    ("Design of Synchronous BCD Decade Counter (IC 7490 architecture)", "Problem / Numerical", "High", "Mano §6.4"),
                    ("Design of Arbitrary Sequence Counters with unused state lockout analysis and self-recovery verification", "Problem / Numerical", "High", "Mano §6.4"),
                    ("Morris Mano Don't-Care (X) Default for Unused Counter States: treating unused states as don't-care (X) by default in state table formulation, self-recovery vs lockout check", "Problem / Numerical", "High", "Dr. Satpute Exam Instruction; Mano Ch 6"),
                    ("Synchronous Up/Down Counter with direction control line M", "Problem / Numerical", "High", "Mano §6.4")
                ]
            },
            {
                "unit_id": "Unit 6",
                "unit_name": "Finite State Machines (FSM), ASM Charts & Controller Design",
                "topics": [
                    ("Finite State Machine formal model: States, Inputs, Outputs, Next-State logic, Output logic", "Theory", "High", "Coursebook p.26"),
                    ("Moore Machine vs Mealy Machine: output dependence on state only vs state + current input, timing differences", "Theory", "High", "Endsem Q2 classic"),
                    ("Sequence Detector Design: Step-by-step design of Overlapping vs Non-Overlapping sequence detectors", "Problem / Numerical", "High", "E.g. detect 1101 / 1011"),
                    ("State Reduction: Equivalent states identification, Row matching method, Implication Table / Partitioning method", "Problem / Numerical", "High", "Kohavi & Jha Ch 10"),
                    ("State Assignment: Binary state assignment, Gray code assignment, One-Hot encoding (tradeoff flip-flops vs logic)", "Theory", "High", "Coursebook p.26"),
                    ("Controller Design Methods: Minimal number of flip-flops method vs Shift-register based method", "Problem / Numerical", "High", "Coursebook p.26"),
                    ("Algorithmic State Machine (ASM) Charts: State box (Moore output), Decision box, Conditional output box (Mealy)", "Theory", "High", "Mano §8.2-8.4"),
                    ("Converting State Diagrams to ASM Charts and deriving Next-State and Output equations", "Problem / Numerical", "High", "Mano §8.5"),
                    ("Controller design using Multiplexers and Decoders based on ASM charts", "Problem / Numerical", "High", "Mano §8.6")
                ]
            },
            {
                "unit_id": "Unit 7",
                "unit_name": "HDL (Verilog/VHDL), CAD Synthesis & Static Timing Analysis",
                "topics": [
                    ("Introduction to HDL: Hardware Description Languages vs software programming, abstraction levels", "Theory", "Medium", "Coursebook p.26"),
                    ("Verilog HDL fundamentals: module declaration, ports (input, output, inout), data types (wire, reg)", "Theory", "High", "Mano Ch 4 HDL"),
                    ("Modeling styles: Dataflow modeling (`assign` continuous assignment), Structural / Gate-level modeling", "Problem / Numerical", "High", "Verilog syntax"),
                    ("Behavioral modeling: `always @(sensitivity list)` blocks, procedural statements (`if-else`, `case`, `casex`)", "Problem / Numerical", "High", "Mano Ch 5 HDL"),
                    ("Blocking (`=`) vs Non-Blocking (`<=`) assignments: race conditions in simulation, synthesizable coding rules", "Theory", "High", "Critical HDL trap"),
                    ("HDL implementation of combinational modules: 4-to-1 MUX, 3-to-8 Decoder, 4-bit CLA Adder", "Problem / Numerical", "High", "Lab / Exam template"),
                    ("HDL implementation of sequential modules: D Flip-Flop with asynchronous reset, 4-bit Counter, Shift Register", "Problem / Numerical", "High", "Lab template"),
                    ("VHDL Modeling Styles & Concurrent vs Sequential Statements: Entity-Architecture, dataflow (<=), structural (component/port map), behavioral (process, if-else, case)", "Theory", "High", "Tutorial 8 DCHD (Nov 2026)"),
                    ("VHDL Structural & Behavioral Implementations: Half/Full Adder, 8:1 MUX (from 2:1), 4:1 MUX, 3-to-8 Decoder with enable, 4-to-2 Priority Encoder with valid", "Problem / Numerical", "High", "Tutorial 8 Q1-Q8"),
                    ("VHDL Complex Designs: BCD-to-7-segment decoder with blanking, synthesizable 8-bit ALU (8 operations), 4-bit Universal Shift Register, 3-bit Synchronous Up/Down Counter", "Problem / Numerical", "High", "Tutorial 8 Q9-Q12"),
                    ("HDL implementation of Finite State Machines: 3-process vs 2-process FSM templates (state reg, next state, output)", "Problem / Numerical", "High", "Endsem core"),
                    ("CAD Synthesis Flow: RTL elaboration, logic synthesis, technology mapping, gate-level netlist generation", "Theory", "Medium", "Coursebook p.26"),
                    ("Physical Design Flow: floorplanning, placement, clock tree synthesis (CTS), routing (P&R)", "Theory", "Low", "Coursebook p.26"),
                    ("Static Timing Analysis (STA): Data path delay, Clock path delay, Arrival time, Required time, Slack (Setup and Hold)", "Problem / Numerical", "High", "Coursebook p.26")
                ]
            },
            {
                "unit_id": "Unit 8",
                "unit_name": "Digital System Architecture, Hazards, Memory & Fault Models",
                "topics": [
                    ("Digital Bus Structure: Tri-state buffers (high-impedance Hi-Z state), Address bus, Data bus, Control bus, contention", "Theory", "High", "Coursebook p.26"),
                    ("Simple Processor Datapath: Arithmetic Logic Unit (ALU), Accumulator, Program Counter, Instruction Register", "Theory", "High", "Coursebook p.26"),
                    ("Design of a Bit-Counting Circuit (Datapath registers + Controller FSM)", "Problem / Numerical", "High", "Coursebook p.26"),
                    ("Clock Synchronization & Clock Domain Crossing (CDC): Metastability, two-flip-flop synchronizer", "Theory", "Medium", "Coursebook p.26"),
                    ("Asynchronous Sequential Logic: Fundamental mode vs Pulse mode, Primitive flow table, Transition table", "Theory", "High", "Kohavi Ch 11"),
                    ("Races and Cycles in Asynchronous circuits: Critical race (state depends on winner) vs Non-critical race, race-free state assignment", "Theory", "High", "Coursebook p.26"),
                    ("Hazards in Digital Circuits: Static-1 Hazard, Static-0 Hazard, Dynamic Hazard (causes and detection on K-map)", "Derivation", "High", "Mano §9.7; Kohavi"),
                    ("Elimination of Static Hazards: adding consensus terms / redundant prime implicants", "Problem / Numerical", "High", "K-map hazard cover"),
                    ("Essential Hazards in asynchronous sequential circuits: cause (delay in feedback vs delay in input path)", "Theory", "Medium", "Kohavi Ch 11"),
                    ("Semiconductor Memories: ROM, PROM, EPROM, EEPROM, Flash memory architectures", "Theory", "Medium", "Mano Ch 7"),
                    ("Static RAM (SRAM): 6T memory cell, read and write operations, bit lines and word lines", "Theory", "High", "Coursebook p.26"),
                    ("Dynamic RAM (DRAM): 1T-1C memory cell, charge leakage, read-refresh cycle", "Theory", "High", "Coursebook p.26"),
                    ("Programmable Logic: PROM (fixed AND, programmable OR), PAL (programmable AND, fixed OR), PLA (both programmable)", "Problem / Numerical", "High", "Mano §7.7-7.8"),
                    ("FPGA Architecture: Configurable Logic Blocks (CLBs), Look-Up Tables (LUTs), I/O Blocks (IOBs), Switch matrices", "Theory", "High", "Coursebook p.26"),
                    ("Fault Models: Stuck-at-0 (SA0) and Stuck-at-1 (SA1) faults, Path sensitizing method for test generation, fault coverage", "Problem / Numerical", "High", "Coursebook p.26")
                ]
            }
        ]
    },
    {
        "id": "sns",
        "sheet_name": "3. Signals & Systems",
        "name": "Signals and Systems Analysis",
        "full_name": "Signals and System Analysis",
        "code": "ECL 211",
        "credits": "4 Credits (3-0-2)",
        "category": "Department Core Foundation",
        "prefix": "SS",
        "books": "Oppenheim, Willsky & Nawab (2e); B. P. Lathi; Schaum's Outlines",
        "midsem_status": "Exam completed; Score pending",
        "endsem_target": "35+ / 50 (Target Grade: BB / 8)",
        "strategy": "Weekly drills on Oppenheim: Convolution graphical drills, Fourier Transform properties, Sampling theorem, and Laplace/Z-transform ROCs.",
        "units": [
            {
                "unit_id": "Unit 1",
                "unit_name": "Continuous-Time & Discrete-Time Signals and Systems",
                "topics": [
                    ("Continuous-Time (CT) vs Discrete-Time (DT) signals: definition, mathematical representation, analog vs digital", "Theory", "Medium", "Oppenheim §1.1"),
                    ("Signal Energy E and Average Power P for continuous-time signals: E = int |x(t)|^2 dt, P = lim 1/T int |x(t)|^2 dt", "Problem / Numerical", "High", "Oppenheim §1.1"),
                    ("Signal Energy and Power for discrete-time signals: E = sum |x[n]|^2, classification as Energy, Power, or neither", "Problem / Numerical", "High", "Oppenheim §1.1"),
                    ("Transformations of the Independent Variable: Time Shifting x(t - t0), Time Scaling x(at), Time Reversal x(-t)", "Problem / Numerical", "High", "Midsem staple; Oppenheim §1.2"),
                    ("Combined transformations: rule of precedence (shifting then scaling vs scaling then shifting)", "Problem / Numerical", "High", "Drill problems"),
                    ("Periodic Signals: fundamental period T0 in CT, condition for sum of periodic signals (commensurability / rational T1/T2)", "Problem / Numerical", "High", "Oppenheim §1.2"),
                    ("Periodicity of Discrete-Time Sinusoids: requirement that omega_0 / (2*pi) = m / N (rational fraction), fundamental period N", "Problem / Numerical", "High", "Oppenheim §1.3"),
                    ("Even and Odd Signals: definitions x(-t) = x(t) and x(-t) = -x(t), even-odd decomposition formulas x_e(t) and x_o(t)", "Problem / Numerical", "High", "Oppenheim §1.2"),
                    ("Elementary Signals: Real and Complex Exponentials e^(s*t), sinusoidal signals, decaying/growing sinusoids", "Theory", "Medium", "Oppenheim §1.3"),
                    ("The Unit Step Function u(t) and u[n]: definitions, relationship to ramp function r(t)", "Theory", "Medium", "Oppenheim §1.4"),
                    ("The Unit Impulse Function delta(t) and delta[n]: Dirac delta properties, sifting property int x(t)*delta(t-t0)dt = x(t0)", "Derivation", "High", "Oppenheim §1.4"),
                    ("Derivative of unit step d u(t) / dt = delta(t) and integration of impulse", "Derivation", "High", "Oppenheim §1.4"),
                    ("System Properties 1: Memory (Static / Memoryless vs Dynamic / Memory)", "Problem / Numerical", "High", "Oppenheim §1.6"),
                    ("System Properties 2: Invertibility and Inverse Systems", "Problem / Numerical", "Medium", "Oppenheim §1.6"),
                    ("System Properties 3: Causality (output depends only on present and past inputs)", "Problem / Numerical", "High", "Oppenheim §1.6"),
                    ("System Properties 4: BIBO Stability (Bounded-Input Bounded-Output stability criterion)", "Problem / Numerical", "High", "Oppenheim §1.6"),
                    ("System Properties 5: Time-Invariance (shift in input causes identical shift in output: S{x(t-t0)} = y(t-t0))", "Problem / Numerical", "High", "Oppenheim §1.6"),
                    ("System Properties 6: Linearity (Superposition principle: Additivity and Homogeneity / Scaling)", "Problem / Numerical", "High", "Oppenheim §1.6")
                ]
            },
            {
                "unit_id": "Unit 2",
                "unit_name": "Linear Time-Invariant (LTI) Systems & Convolution",
                "topics": [
                    ("Representation of signals in terms of impulses: CT sifting integral and DT impulse decomposition", "Derivation", "High", "Oppenheim §2.1"),
                    ("Discrete-Time Convolution Sum y[n] = sum_{k=-inf}^inf x[k] h[n-k]: mathematical derivation", "Derivation", "High", "Oppenheim §2.1"),
                    ("Analytical evaluation of DT convolution sum for standard sequences (e.g., u[n], a^n u[n])", "Problem / Numerical", "High", "Oppenheim §2.1"),
                    ("Continuous-Time Convolution Integral y(t) = int_{-inf}^inf x(tau) h(t - tau) dtau: derivation", "Derivation", "High", "Oppenheim §2.2"),
                    ("Graphical method of continuous convolution: Fold (tau -> -tau), Shift (add t), Multiply x(tau)*h(t-tau), Integrate", "Problem / Numerical", "High", "Midsem / Endsem staple"),
                    ("Properties of Convolution: Commutative (x*h = h*x), Associative (x*(h1*h2) = (x*h1)*h2), Distributive", "Derivation", "High", "Oppenheim §2.3"),
                    ("LTI System Characterization by Impulse Response h(t): Memoryless condition (h(t) = K*delta(t))", "Theory", "Medium", "Oppenheim §2.3"),
                    ("Causality of LTI Systems: h(t) = 0 for t < 0 (CT) and h[n] = 0 for n < 0 (DT)", "Problem / Numerical", "High", "Oppenheim §2.3"),
                    ("BIBO Stability of LTI Systems: absolutely integrable condition int |h(t)| dt < inf and sum |h[n]| < inf", "Problem / Numerical", "High", "Oppenheim §2.3"),
                    ("Step Response s(t) of LTI systems: s(t) = int_{-inf}^t h(tau) dtau, relation h(t) = ds(t)/dt", "Derivation", "High", "Oppenheim §2.3"),
                    ("Interconnection of LTI systems: Cascade / Series (h = h1 * h2), Parallel (h = h1 + h2), Feedback", "Problem / Numerical", "High", "Oppenheim §2.3"),
                    ("LTI systems described by Linear Constant-Coefficient Differential Equations: Natural, Forced, Total response", "Problem / Numerical", "Medium", "Oppenheim §2.4")
                ]
            },
            {
                "unit_id": "Unit 3",
                "unit_name": "Continuous-Time Fourier Series (CTFS)",
                "topics": [
                    ("Eigenfunctions of LTI systems: complex exponential input e^(s*t) yields output H(s)*e^(s*t), Frequency Response H(j*omega)", "Derivation", "High", "Oppenheim §3.2"),
                    ("Continuous-Time Fourier Series (CTFS) Synthesis equation: x(t) = sum_{k=-inf}^inf a_k e^(j*k*omega_0*t)", "Theory", "High", "Oppenheim §3.3"),
                    ("CTFS Analysis equation: a_k = (1/T) int_T x(t) e^(-j*k*omega_0*t) dt", "Derivation", "High", "Oppenheim §3.3"),
                    ("Alternative forms of CTFS: Trigonometric Fourier Series (a0, a_n, b_n) and Polar form (C_n, theta_n)", "Theory", "Medium", "Oppenheim §3.3"),
                    ("Calculation of Fourier Series coefficients a_k for periodic square wave (sinc envelope)", "Problem / Numerical", "High", "Oppenheim §3.5"),
                    ("Calculation of a_k for periodic impulse train, symmetric triangular wave, and half/full-wave rectified sine", "Problem / Numerical", "High", "Drill set"),
                    ("Convergence of Fourier Series: Dirichlet Conditions (absolutely integrable, finite extrema, finite discontinuities)", "Theory", "High", "Oppenheim §3.4"),
                    ("Gibbs Phenomenon: 9% overshoot at jump discontinuities upon truncating Fourier series", "Theory", "High", "Oppenheim §3.4"),
                    ("Properties of CTFS: Linearity, Time Shifting x(t-t0) <-> a_k e^(-j*k*omega_0*t0), Frequency Shifting", "Derivation", "High", "Oppenheim §3.5"),
                    ("Properties of CTFS: Time Reversal, Time Scaling, Multiplication of signals (discrete convolution of coefficients)", "Derivation", "Medium", "Oppenheim §3.5"),
                    ("Conjugation and Conjugate Symmetry: real x(t) implies a_{-k} = a_k^* (Re{a_k} even, Im{a_k} odd)", "Derivation", "High", "Oppenheim §3.5"),
                    ("Parseval's Relation for CTFS: Average power P = (1/T) int_T |x(t)|^2 dt = sum_{k=-inf}^inf |a_k|^2", "Derivation", "High", "Oppenheim §3.5")
                ]
            },
            {
                "unit_id": "Unit 4",
                "unit_name": "Continuous-Time Fourier Transform (CTFT)",
                "topics": [
                    ("Development of CTFT: viewing an aperiodic signal as the limiting case of a periodic signal with T0 -> infinity", "Derivation", "High", "Oppenheim §4.1"),
                    ("CTFT Analysis integral: X(j*omega) = int_{-inf}^inf x(t) e^(-j*omega*t) dt", "Theory", "High", "Oppenheim §4.1"),
                    ("Inverse CTFT Synthesis integral: x(t) = (1 / 2*pi) int_{-inf}^inf X(j*omega) e^(j*omega*t) d*omega", "Theory", "High", "Oppenheim §4.1"),
                    ("Convergence of CTFT: Dirichlet conditions for aperiodic signals", "Theory", "Medium", "Oppenheim §4.1"),
                    ("CTFT of elementary signals: Delta function delta(t) <-> 1, DC constant 1 <-> 2*pi*delta(omega)", "Problem / Numerical", "High", "Oppenheim §4.2"),
                    ("CTFT pairs: Unit step u(t) <-> (1 / j*omega) + pi*delta(omega), decaying exponential e^(-at)u(t) <-> 1/(a + j*omega)", "Problem / Numerical", "High", "Oppenheim §4.2"),
                    ("CTFT pairs: Rectangular pulse rect(t/T) <-> T * sinc(omega*T / 2), Triangular pulse tri(t)", "Problem / Numerical", "High", "Oppenheim §4.2"),
                    ("CTFT pairs: Signum function sgn(t) <-> 2 / (j*omega), complex exponential e^(j*omega_0*t) <-> 2*pi*delta(omega - omega_0)", "Problem / Numerical", "High", "Oppenheim §4.2"),
                    ("Properties of CTFT: Linearity, Time Shifting x(t - t0) <-> e^(-j*omega*t0) X(j*omega)", "Derivation", "High", "Oppenheim §4.3"),
                    ("Properties of CTFT: Frequency Shifting / Modulation x(t) e^(j*omega_0*t) <-> X(j(omega - omega_0))", "Derivation", "High", "Oppenheim §4.3"),
                    ("Properties of CTFT: Time and Frequency Scaling x(at) <-> (1/|a|) X(j*omega / a) (time-bandwidth product)", "Derivation", "High", "Oppenheim §4.3"),
                    ("Properties of CTFT: Duality property (if x(t) <-> X(j*omega), then X(jt) <-> 2*pi*x(-omega))", "Problem / Numerical", "High", "Oppenheim §4.3"),
                    ("Properties of CTFT: Differentiation in Time d x(t) / dt <-> j*omega * X(j*omega)", "Derivation", "High", "Oppenheim §4.3"),
                    ("Properties of CTFT: Integration in Time int_{-inf}^t x(tau) dtau <-> (1 / j*omega) X(j*omega) + pi*X(0)*delta(omega)", "Derivation", "High", "Oppenheim §4.3"),
                    ("Convolution Property: x(t) * h(t) <-> X(j*omega) * H(j*omega) (convolution in time is multiplication in frequency)", "Derivation", "High", "Oppenheim §4.4"),
                    ("Multiplication Property (Modulation theorem): x(t)*p(t) <-> (1 / 2*pi) [X(j*omega) * P(j*omega)]", "Derivation", "High", "Oppenheim §4.5"),
                    ("Parseval's Energy Theorem for CTFT: Total Energy E = int |x(t)|^2 dt = (1 / 2*pi) int |X(j*omega)|^2 d*omega", "Derivation", "High", "Oppenheim §4.3"),
                    ("Fourier Transform of Periodic Signals: expressing periodic signals as train of Dirac impulses in frequency domain", "Problem / Numerical", "High", "Oppenheim §4.2")
                ]
            },
            {
                "unit_id": "Unit 5",
                "unit_name": "Discrete-Time Fourier Series & Transform (DTFS & DTFT)",
                "topics": [
                    ("Discrete-Time Fourier Series (DTFS): periodic representation of DT signals x[n] with period N", "Theory", "Medium", "Oppenheim §3.6"),
                    ("DTFS Analysis and Synthesis equations: finite summation over N harmonic components", "Derivation", "Medium", "Oppenheim §3.6"),
                    ("Properties of DTFS: linearity, shifting, duality, Parseval's relation for DT periodic signals", "Theory", "Medium", "Oppenheim §3.7"),
                    ("Discrete-Time Fourier Transform (DTFT) definition: X(e^(j*omega)) = sum_{n=-inf}^inf x[n] e^(-j*omega*n)", "Theory", "High", "Oppenheim §5.1"),
                    ("Periodicity of DTFT: X(e^(j(omega + 2*pi))) = X(e^(j*omega)) (spectrum is strictly 2*pi-periodic)", "Derivation", "High", "Oppenheim §5.1"),
                    ("Inverse DTFT synthesis integral: x[n] = (1 / 2*pi) int_{2*pi} X(e^(j*omega)) e^(j*omega*n) d*omega", "Theory", "High", "Oppenheim §5.1"),
                    ("DTFT pairs: delta[n], u[n], a^n u[n] (|a| < 1), rectangular window rect_M[n]", "Problem / Numerical", "High", "Oppenheim §5.2"),
                    ("Properties of DTFT: Linearity, Time-shifting, Frequency shifting, Time-reversal, Frequency differentiation", "Derivation", "High", "Oppenheim §5.3"),
                    ("Convolution Property in DT: y[n] = x[n]*h[n] <-> Y(e^(j*omega)) = X(e^(j*omega)) * H(e^(j*omega))", "Derivation", "High", "Oppenheim §5.4"),
                    ("Multiplication Property in DT: x[n]*w[n] <-> periodic convolution (1 / 2*pi) int X(e^(j*theta)) W(e^(j(omega-theta))) d*theta", "Derivation", "Medium", "Oppenheim §5.5"),
                    ("Parseval's Theorem for DTFT: sum |x[n]|^2 = (1 / 2*pi) int_{2*pi} |X(e^(j*omega))|^2 d*omega", "Derivation", "Medium", "Oppenheim §5.3")
                ]
            },
            {
                "unit_id": "Unit 6",
                "unit_name": "Time & Frequency Characterization of Signals and Systems",
                "topics": [
                    ("Magnitude-Phase representation of Fourier Transform: X(j*omega) = |X(j*omega)| e^(j * angle(X(j*omega)))", "Theory", "High", "Oppenheim §6.1"),
                    ("Linear Phase vs Non-Linear Phase systems: distortionless transmission requirements", "Theory", "High", "Oppenheim §6.2"),
                    ("Phase Delay vs Group Delay in LTI Systems: Phase delay t_p(omega) = - theta(omega)/omega vs Group delay tau_g(omega) = - d theta(omega)/d omega, envelope delay in narrowband signals", "Derivation", "High", "Oppenheim §6.2; WhatsApp Study Forward"),
                    ("Group Delay: definition tau_g(omega) = - d/d*omega [angle(H(j*omega))], physical significance of dispersion", "Derivation", "High", "Coursebook p.21"),
                    ("Time-Frequency Uncertainty Principle (Heisenberg Inequality): duration-bandwidth tradeoff Delta t * Delta omega >= 1/2, equality constraint for Gaussian signal", "Derivation", "High", "Oppenheim §6.2; WhatsApp Study Forward"),
                    ("Unifying Relations Between Transform Domains: Comparative matrix of FS, FT, DFS, and DFT (continuous vs discrete, periodic vs aperiodic, sampling & windowing)", "Theory", "High", "Oppenheim Ch 3, 4, 5; WhatsApp Study Forward"),
                    ("Ideal Frequency-Selective Filters: Ideal Low-Pass Filter (LPF), HPF, BPF, BSF frequency responses", "Theory", "High", "Oppenheim §6.3"),
                    ("Non-causality of ideal brick-wall filters (Paley-Wiener criterion): impulse response is non-causal sinc function", "Theory", "High", "Oppenheim §6.3"),
                    ("First-Order Continuous-Time Systems: transfer function H(s) = 1 / (1 + s*tau), frequency response, cut-off frequency", "Problem / Numerical", "High", "Oppenheim §6.5"),
                    ("Second-Order Continuous-Time Systems: H(s) = omega_n^2 / (s^2 + 2*zeta*omega_n*s + omega_n^2), damping ratio, resonance peak", "Problem / Numerical", "High", "Oppenheim §6.5"),
                    ("Bode Plots: asymptotic magnitude (dB) and phase plots for poles and zeros", "Problem / Numerical", "Medium", "Oppenheim §6.5")
                ]
            },
            {
                "unit_id": "Unit 7",
                "unit_name": "Sampling & Signal Reconstruction",
                "topics": [
                    ("The Nyquist Sampling Theorem: continuous signal bandlimited to omega_M uniquely determined if omega_s >= 2*omega_M", "Theory", "High", "Oppenheim §7.1; Endsem core"),
                    ("Nyquist rate (2*omega_M / 2*f_max) and Nyquist interval (T_s = 1 / (2*f_max)) calculation", "Problem / Numerical", "High", "Oppenheim §7.1"),
                    ("Impulse-Train Sampling: x_p(t) = x(t) * p(t) where p(t) = sum delta(t - n*Ts)", "Derivation", "High", "Oppenheim §7.1"),
                    ("Spectrum of sampled signal: X_p(j*omega) = (1/Ts) sum_{k=-inf}^inf X(j(omega - k*omega_s))", "Derivation", "High", "Oppenheim §7.1"),
                    ("Aliasing and the effect of undersampling (omega_s < 2*omega_M): spectral overlapping, folding frequency", "Problem / Numerical", "High", "Oppenheim §7.1"),
                    ("Signal Reconstruction using Ideal Low-Pass Filter: cut-off frequency omega_c = omega_s / 2, gain T_s", "Derivation", "High", "Oppenheim §7.2"),
                    ("Whittaker-Shannon / Sinc Interpolation formula: x(t) = sum x(n*Ts) * sinc((t - n*Ts)/Ts)", "Derivation", "High", "Oppenheim §7.2"),
                    ("Practical Reconstruction: Zero-Order Hold (ZOH) impulse response and frequency distortion, First-Order Hold (FOH)", "Theory", "Medium", "Oppenheim §7.2"),
                    ("Discrete-Time Processing of Continuous-Time Signals: C/D converter -> DT system H(e^(j*Omega)) -> D/C converter", "Theory", "High", "Coursebook p.21"),
                    ("Sampling of Discrete-Time Signals: Decimation (downsampling by factor M) and spectral expansion", "Problem / Numerical", "Medium", "Coursebook p.21"),
                    ("Interpolation (upsampling by factor L): inserting zeros and low-pass anti-imaging filtering", "Problem / Numerical", "Medium", "Coursebook p.21")
                ]
            },
            {
                "unit_id": "Unit 8",
                "unit_name": "The Laplace Transform & Continuous-Time LTI Analysis",
                "topics": [
                    ("Bilateral (Two-Sided) Laplace Transform definition: X(s) = int_{-inf}^inf x(t) e^(-st) dt, where s = sigma + j*omega", "Theory", "High", "Oppenheim §9.1; Endsem core"),
                    ("Relationship between Laplace Transform and Fourier Transform (Fourier is Laplace evaluated on j*omega axis: s = j*omega)", "Derivation", "High", "Oppenheim §9.1"),
                    ("Region of Convergence (ROC): definition, strip of convergence in s-plane parallel to j*omega axis", "Theory", "High", "Oppenheim §9.2"),
                    ("Properties of ROC: ROC cannot contain poles; ROC of right-sided signal is Re{s} > sigma_max; left-sided is Re{s} < sigma_min", "Theory", "High", "Oppenheim §9.2"),
                    ("ROC for two-sided signals (strip between poles) and finite-duration signals (entire s-plane)", "Theory", "High", "Oppenheim §9.2"),
                    ("Causality condition in terms of ROC: LTI system is causal iff ROC is right-half plane to right of rightmost pole", "Problem / Numerical", "High", "Oppenheim §9.4"),
                    ("BIBO Stability condition in terms of ROC: LTI system is stable iff ROC includes the j*omega axis (Re{s} = 0)", "Problem / Numerical", "High", "Oppenheim §9.4"),
                    ("Laplace Transform of standard signals: delta(t), u(t), e^(-at)u(t), -e^(-at)u(-t), cos(omega_0*t)u(t), sin(omega_0*t)u(t)", "Problem / Numerical", "High", "Oppenheim §9.3"),
                    ("Properties of Laplace Transform: Linearity, Time-shifting, s-domain shifting, Time scaling, Conjugation", "Derivation", "High", "Oppenheim §9.5"),
                    ("Differentiation in time d x(t)/dt <-> s*X(s), Integration in time x(t) <-> X(s)/s", "Derivation", "High", "Oppenheim §9.5"),
                    ("Convolution property: x1(t) * x2(t) <-> X1(s) * X2(s), with ROC containing intersection of ROCs", "Derivation", "High", "Oppenheim §9.5"),
                    ("Inverse Laplace Transform via Partial Fraction Expansion: distinct real poles, repeated poles, complex conjugate poles", "Problem / Numerical", "High", "Oppenheim §9.3"),
                    ("System Transfer Function H(s) = Y(s) / X(s): determining impulse response h(t) and differential equations", "Problem / Numerical", "High", "Oppenheim §9.4"),
                    ("Geometric evaluation of Fourier Transform from Pole-Zero plot: vector magnitude and phase evaluation on j*omega axis", "Problem / Numerical", "High", "Coursebook p.21"),
                    ("Unilateral (One-Sided) Laplace Transform: solving initial-value differential equations using L{dx/dt} = sX(s) - x(0^-)", "Problem / Numerical", "High", "Oppenheim §9.9")
                ]
            },
            {
                "unit_id": "Unit 9",
                "unit_name": "The Z-Transform & Discrete-Time LTI Analysis",
                "topics": [
                    ("Bilateral Z-Transform definition: X(z) = sum_{n=-inf}^inf x[n] z^(-n), where z = r * e^(j*omega)", "Theory", "High", "Oppenheim §10.1; Endsem core"),
                    ("Relationship between Z-Transform and DTFT (DTFT is Z-transform evaluated on the unit circle |z| = 1)", "Derivation", "High", "Oppenheim §10.1"),
                    ("Region of Convergence (ROC) in z-plane: ring centered at origin r_min < |z| < r_max", "Theory", "High", "Oppenheim §10.2"),
                    ("Properties of ROC in z-plane: ROC cannot contain poles; right-sided causal sequence has ROC |z| > r_max", "Theory", "High", "Oppenheim §10.2"),
                    ("Left-sided anti-causal sequence has ROC |z| < r_min; two-sided sequence has annular ring ROC", "Theory", "High", "Oppenheim §10.2"),
                    ("Causality of DT-LTI systems: causal iff ROC is exterior of circle including z = infinity", "Problem / Numerical", "High", "Oppenheim §10.4"),
                    ("BIBO Stability of DT-LTI systems: stable iff ROC contains the unit circle |z| = 1 (all poles strictly inside unit circle)", "Problem / Numerical", "High", "Oppenheim §10.4"),
                    ("Z-Transform of standard signals: delta[n] <-> 1, a^n u[n] <-> 1 / (1 - a*z^-1) (|z| > |a|), -a^n u[-n-1] (|z| < |a|)", "Problem / Numerical", "High", "Oppenheim §10.2"),
                    ("Properties of Z-Transform: Linearity, Time-shifting x[n-k] <-> z^(-k) X(z), Scaling in z-domain a^n x[n] <-> X(z/a)", "Derivation", "High", "Oppenheim §10.5"),
                    ("Time reversal x[-n] <-> X(1/z), Differentiation in z-domain n*x[n] <-> -z * d X(z)/dz", "Derivation", "High", "Oppenheim §10.5"),
                    ("Convolution property: x1[n] * x2[n] <-> X1(z) * X2(z)", "Derivation", "High", "Oppenheim §10.5"),
                    ("Inverse Z-Transform methods: Partial Fraction Expansion method, Power Series / Long Division method", "Problem / Numerical", "High", "Oppenheim §10.3"),
                    ("DT System Function H(z) = Y(z) / X(z): solving linear constant-coefficient difference equations", "Problem / Numerical", "High", "Oppenheim §10.4"),
                    ("Unilateral Z-Transform: solving difference equations with non-zero initial conditions", "Problem / Numerical", "Medium", "Oppenheim §10.9")
                ]
            }
        ]
    },
    {
        "id": "emft",
        "sheet_name": "4. EMFT",
        "name": "Electromagnetic Fields",
        "full_name": "Electromagnetic Field Theory",
        "code": "ECL 305",
        "credits": "4 Credits (3-1-0)",
        "category": "Department Core Analytical",
        "prefix": "EF",
        "books": "M. N. O. Sadiku (3e/7e primary); W. H. Hayt & Buck; David K. Cheng",
        "midsem_status": "Paper filed; Attendance multiplier active (>75% required)",
        "endsem_target": "32+ / 50 (Target Grade: BC / 7)",
        "strategy": "Sadiku end-of-chapter drills: Coordinate conversions, Gauss's law symmetry, Biot-Savart & Ampere, Maxwell equations, Plane waves in lossy media, and Brewster's angle.",
        "units": [
            {
                "unit_id": "Unit 1",
                "unit_name": "Vector Calculus & Curvilinear Coordinate Systems",
                "topics": [
                    ("Cartesian Coordinates (x, y, z): position vector, unit vectors a_x, a_y, a_z, metric coefficients (h1=1, h2=1, h3=1)", "Theory", "Medium", "Sadiku Ch 1-2"),
                    ("Cylindrical Coordinates (rho, phi, z): position vector, range of variables (rho >= 0, 0 <= phi < 2*pi, -inf < z < inf)", "Theory", "High", "Sadiku Ch 2"),
                    ("Transformation between Cartesian and Cylindrical coordinates: points and vector projections", "Problem / Numerical", "High", "Sadiku §2.3"),
                    ("Spherical Coordinates (r, theta, phi): position vector, range of variables (r >= 0, 0 <= theta <= pi, 0 <= phi < 2*pi)", "Theory", "High", "Sadiku Ch 2"),
                    ("Transformation between Cartesian and Spherical coordinates: conversion formulas and vector transformation matrix", "Problem / Numerical", "High", "Sadiku §2.4"),
                    ("Differential Elements in Cartesian, Cylindrical, Spherical: differential length vector dl, normal surface dS, volume dv", "Derivation", "High", "Sadiku Table 2.1; Must memorize"),
                    ("Line Integrals int_C A . dl, Surface Integrals int_S A . dS, Volume Integrals int_V rho dv", "Problem / Numerical", "High", "Sadiku §3.2"),
                    ("The Del Operator (nabla): definition in Cartesian coordinates", "Theory", "Medium", "Sadiku §3.3"),
                    ("Gradient of a Scalar Field (nabla V): physical significance as maximum rate of spatial increase and normal to level surface", "Derivation", "High", "Sadiku §3.3"),
                    ("Divergence of a Vector Field (nabla . A): physical significance as net outward flux per unit volume, source vs sink", "Derivation", "High", "Sadiku §3.4"),
                    ("The Divergence Theorem (Gauss-Ostrogradsky): closed surface integral equals volume integral of divergence", "Derivation", "High", "Sadiku §3.5; Midsem core"),
                    ("Curl of a Vector Field (nabla x A): physical significance as maximum circulation per unit area, paddle wheel analogy", "Derivation", "High", "Sadiku §3.6"),
                    ("Stokes' Theorem: line integral around closed contour equals surface integral of curl over open surface", "Derivation", "High", "Sadiku §3.7; Midsem core"),
                    ("Laplacian of a Scalar (nabla^2 V = div(grad V)) and Vector Laplacian (nabla^2 A = grad(div A) - curl(curl A))", "Derivation", "High", "Sadiku §3.8"),
                    ("Vector Null Identities: curl of a gradient is identically zero (nabla x grad V = 0) - irrotational / conservative fields", "Derivation", "High", "Sadiku §3.8"),
                    ("Divergence of a curl is identically zero (nabla . (nabla x A) = 0) - solenoidal fields; Helmholtz's Theorem", "Derivation", "High", "Sadiku §3.8")
                ]
            },
            {
                "unit_id": "Unit 2",
                "unit_name": "Electrostatics & Boundary Value Problems",
                "topics": [
                    ("Coulomb's Law: force between two point charges in vacuum, permittivity eps_0, vector formulation", "Problem / Numerical", "High", "Sadiku §4.2"),
                    ("Electric Field Intensity E due to: single point charge, system of discrete charges (superposition)", "Problem / Numerical", "High", "Sadiku §4.3"),
                    ("E-field due to continuous charge distributions: Line charge rho_L, Surface charge sheet rho_S, Volume charge rho_v", "Derivation", "High", "Sadiku §4.4"),
                    ("E-field due to infinite straight line charge: E = (rho_L / 2*pi*eps_0*rho) * a_rho (derivation from Coulomb)", "Derivation", "High", "Sadiku §4.4"),
                    ("E-field due to infinite sheet of charge: E = (rho_S / 2*eps_0) * a_n", "Derivation", "High", "Sadiku §4.4"),
                    ("Electric Flux Density D = eps * E and total electric flux Psi = int D . dS", "Theory", "Medium", "Sadiku §4.5"),
                    ("Gauss's Law in Integral Form: closed surface flux equals total enclosed charge: oint D . dS = Q_enc", "Derivation", "High", "Sadiku §4.6"),
                    ("Applications of Gauss's Law to symmetrical charge distributions: spherical shell, coaxial cylinders, parallel sheets", "Problem / Numerical", "High", "Sadiku §4.7"),
                    ("Differential / Point form of Gauss's Law: nabla . D = rho_v (Maxwell's First Equation for static fields)", "Derivation", "High", "Sadiku §4.8"),
                    ("Electric Potential V: definition as work done per unit charge against electric field: V = - int E . dl", "Derivation", "High", "Sadiku §4.9"),
                    ("Potential due to point charge (V = Q / 4*pi*eps*r) and continuous charge distributions", "Problem / Numerical", "High", "Sadiku §4.9"),
                    ("Conservative property of electrostatic field: oint E . dl = 0 and relation E = - nabla V", "Derivation", "High", "Sadiku §4.10"),
                    ("Electric Dipole: dipole moment p = Q*d, electric potential and field due to dipole in spherical coordinates", "Derivation", "High", "Sadiku §4.11"),
                    ("Electrostatic Energy Density w_e = 1/2 eps |E|^2 = 1/2 D . E and total stored energy W_e = int w_e dv", "Derivation", "High", "Sadiku §4.12"),
                    ("Current Density J = sigma * E (Ohm's law in point form), Continuity equation nabla . J = - d(rho_v)/dt", "Derivation", "High", "Sadiku §5.2-5.4"),
                    ("Conductors in electrostatic equilibrium: inside E = 0, charge resides on surface, equipotential body", "Theory", "High", "Sadiku §5.5"),
                    ("Dielectrics in electrostatic field: polarization vector P, bound volume charge rho_pv = - nabla . P, bound surface charge rho_ps", "Derivation", "High", "Sadiku §5.6"),
                    ("Dielectric breakdown, dielectric strength, and relative permittivity eps_r", "Theory", "Medium", "Sadiku §5.7"),
                    ("Electrostatic Boundary Conditions across dielectric-dielectric interface: E_1t = E_2t and D_1n - D_2n = rho_S", "Derivation", "High", "Sadiku §5.8; Endsem core"),
                    ("Boundary conditions across conductor-dielectric interface: E_t = 0 and D_n = rho_S", "Derivation", "High", "Sadiku §5.8"),
                    ("Poisson's Equation (nabla^2 V = - rho_v / eps) and Laplace's Equation (nabla^2 V = 0)", "Derivation", "High", "Sadiku §6.2"),
                    ("Uniqueness Theorem for electrostatic boundary value problems", "Theory", "Medium", "Sadiku §6.3"),
                    ("Solving 1D Laplace equation for capacitance derivation: Parallel plate, Coaxial cylindrical cable, Concentric spheres", "Problem / Numerical", "High", "Sadiku §6.5")
                ]
            },
            {
                "unit_id": "Unit 3",
                "unit_name": "Steady Magnetic Fields (Magnetostatics)",
                "topics": [
                    ("Biot-Savart Law: magnetic field intensity dH due to differential current filament I*dl: dH = (I*dl x a_R) / (4*pi*R^2)", "Derivation", "High", "Sadiku §7.2"),
                    ("Biot-Savart law for surface current K*dS and volume current J*dv", "Theory", "Medium", "Sadiku §7.2"),
                    ("H-field due to straight current-carrying filament of finite length (derivation using alpha1 and alpha2 angles)", "Derivation", "High", "Sadiku §7.3"),
                    ("H-field due to infinitely long straight current conductor: H = (I / 2*pi*rho) * a_phi", "Derivation", "High", "Sadiku §7.3"),
                    ("H-field on the axis of a circular current loop: H = (I * a^2) / [2(a^2 + z^2)^(3/2)] * a_z", "Derivation", "High", "Sadiku §7.3"),
                    ("Ampere's Circuital Law in Integral Form: oint H . dl = I_enc = int J . dS", "Derivation", "High", "Sadiku §7.4"),
                    ("Applications of Ampere's Law: infinite line current, infinite current sheet (H = 1/2 K x a_n), coaxial line", "Problem / Numerical", "High", "Sadiku §7.4"),
                    ("Ampere's Law for ideal solenoid (H = N*I*a_z) and toroidal coil", "Problem / Numerical", "High", "Sadiku §7.4"),
                    ("Differential / Point Form of Ampere's Circuital Law: nabla x H = J (Maxwell's Equation for steady magnetic fields)", "Derivation", "High", "Sadiku §7.5"),
                    ("Magnetic Flux Density B = mu * H, Magnetic Flux Phi = int B . dS", "Theory", "Medium", "Sadiku §7.6"),
                    ("Gauss's Law for Magnetism: oint B . dS = 0 and differential form nabla . B = 0 (non-existence of magnetic monopoles)", "Derivation", "High", "Sadiku §7.6"),
                    ("Magnetic Vector Potential A defined via B = nabla x A, Coulomb gauge condition nabla . A = 0", "Derivation", "High", "Sadiku §7.7"),
                    ("Vector Poisson's Equation nabla^2 A = - mu * J and integral expression for A", "Derivation", "High", "Sadiku §7.7"),
                    ("Magnetic Scalar Potential V_m in source-free regions (J = 0) where H = - nabla V_m", "Theory", "Medium", "Sadiku §7.7"),
                    ("Magnetic Forces: Lorentz Force equation on a moving charged particle: F = q(E + v x B)", "Problem / Numerical", "High", "Sadiku §8.2"),
                    ("Magnetic force on a differential current element dF = I dl x B and total force between parallel current conductors", "Derivation", "High", "Sadiku §8.3"),
                    ("Magnetic Torque on a current loop: magnetic dipole moment m = I * S * a_n, torque T = m x B", "Derivation", "High", "Sadiku §8.4"),
                    ("Magnetic Materials: diamagnetic, paramagnetic, ferromagnetic materials, magnetization vector M, bound currents", "Theory", "Medium", "Sadiku §8.5-8.6"),
                    ("Magnetostatic Boundary Conditions across media interfaces: H_1t - H_2t = K and B_1n = B_2n", "Derivation", "High", "Sadiku §8.7; Endsem core"),
                    ("Self-Inductance L = Lambda / I = N*Phi / I and Mutual Inductance M_12: derivation for coaxial cable and solenoid", "Problem / Numerical", "High", "Sadiku §8.8"),
                    ("Magnetic Energy Density w_m = 1/2 mu |H|^2 = 1/2 B . H and total magnetic stored energy W_m = 1/2 L * I^2", "Derivation", "High", "Sadiku §8.9")
                ]
            },
            {
                "unit_id": "Unit 4",
                "unit_name": "Maxwell's Equations & Time-Varying Fields",
                "topics": [
                    ("Faraday's Law of Electromagnetic Induction: induced EMF e = - d(Phi)/dt, Lenz's Law of opposition", "Derivation", "High", "Sadiku §9.2"),
                    ("Transformer EMF (stationary circuit in time-varying B-field): e_tr = - int (dB/dt) . dS", "Derivation", "High", "Sadiku §9.2"),
                    ("Motional EMF (moving conductor in static B-field): e_m = oint (v x B) . dl", "Derivation", "High", "Sadiku §9.2"),
                    ("Maxwell-Faraday Equation in differential form: nabla x E = - dB/dt", "Derivation", "High", "Sadiku §9.2"),
                    ("Inconsistency of Ampere's Law for time-varying fields: taking divergence yields nabla . J = 0 != - d(rho_v)/dt", "Derivation", "High", "Sadiku §9.3; Endsem staple"),
                    ("Displacement Current: introduction of displacement current density J_d = dD/dt to satisfy continuity equation", "Derivation", "High", "Sadiku §9.3"),
                    ("Conduction current vs Displacement current in a parallel-plate capacitor circuit", "Problem / Numerical", "High", "Sadiku §9.3"),
                    ("Maxwell-Ampere Equation in differential form: nabla x H = J + dD/dt", "Derivation", "High", "Sadiku §9.3"),
                    ("Summary of Maxwell's Equations in Point (Differential) Form and Integral Form for time-varying fields", "Derivation", "High", "Sadiku Table 9.1; Must write cold"),
                    ("Boundary Conditions for time-varying electromagnetic fields: general relations across interface", "Theory", "High", "Sadiku §9.4"),
                    ("Time-Harmonic Fields: phasor notation for E(r, t) = Re{E_s(r) e^(j*omega*t)} and Maxwell's equations in phasor form", "Theory", "High", "Sadiku §9.5"),
                    ("Electromagnetic Potentials in time-varying fields: scalar potential V and vector potential A", "Derivation", "Medium", "Sadiku §9.6"),
                    ("The Lorentz Gauge Condition: nabla . A = - mu * eps * dV/dt, decoupling the inhomogeneous wave equations for V and A", "Derivation", "High", "Sadiku §9.6"),
                    ("Retarded Potentials: accounting for finite propagation delay of fields at speed c: V(r, t) and A(r, t)", "Theory", "High", "Coursebook p.23")
                ]
            },
            {
                "unit_id": "Unit 5",
                "unit_name": "Uniform Plane Waves in Lossless & Lossy Media",
                "topics": [
                    ("Derivation of the Electromagnetic Wave Equation (Helmholtz Equation) from Maxwell's equations: nabla^2 E - gamma^2 E = 0", "Derivation", "High", "Sadiku §10.2; Endsem core"),
                    ("Complex Propagation Constant gamma = alpha + j*beta = sqrt(j*omega*mu * (sigma + j*omega*eps))", "Derivation", "High", "Sadiku §10.2"),
                    ("Attenuation Constant alpha (Np/m) and Phase Constant beta (rad/m) general formulas", "Derivation", "High", "Sadiku §10.2"),
                    ("Wavelength lambda = 2*pi / beta and Phase Velocity v_p = omega / beta", "Problem / Numerical", "High", "Sadiku §10.2"),
                    ("Intrinsic Impedance of a medium eta = |eta| e^(j*theta_eta) = sqrt(j*omega*mu / (sigma + j*omega*eps))", "Derivation", "High", "Sadiku §10.2"),
                    ("Loss Tangent and Dissipation Factor: tan(theta) = sigma / (omega * eps), loss angle classification", "Problem / Numerical", "High", "Sadiku §10.3"),
                    ("Plane waves in Lossless / Perfect Dielectrics (sigma = 0): alpha = 0, beta = omega*sqrt(mu*eps), eta = sqrt(mu/eps)", "Problem / Numerical", "High", "Sadiku §10.4"),
                    ("Plane waves in Free Space: speed of light c = 3x10^8 m/s, intrinsic impedance eta_0 = 120*pi approx 377 Ohm", "Problem / Numerical", "High", "Sadiku §10.4"),
                    ("Plane waves in Lossy Dielectrics: general propagation, phase lag between E and H fields", "Problem / Numerical", "High", "Sadiku §10.3"),
                    ("Plane waves in Good Conductors (sigma >> omega*eps): approximations alpha approx beta approx sqrt(pi*f*mu*sigma)", "Derivation", "High", "Sadiku §10.5"),
                    ("Intrinsic impedance in good conductors: eta = (1 + j) * sqrt(pi*f*mu / sigma) (45 degree phase lead of E over H)", "Derivation", "High", "Sadiku §10.5"),
                    ("Skin Effect & Skin Depth (Depth of Penetration) delta = 1 / alpha = 1 / sqrt(pi*f*mu*sigma)", "Problem / Numerical", "High", "Sadiku §10.5; Must calculate"),
                    ("Surface Resistance R_s = 1 / (sigma * delta) and high-frequency conductor losses", "Problem / Numerical", "Medium", "Sadiku §10.5"),
                    ("Wave Polarization: definition of trajectory traced by tip of electric field vector at fixed plane", "Theory", "High", "Sadiku §10.6"),
                    ("Linear Polarization: conditions on orthogonal field components (in-phase or 180 degrees out of phase)", "Theory", "High", "Sadiku §10.6"),
                    ("Circular Polarization: equal amplitudes and 90 degree phase difference; Right-Hand (RHCP) vs Left-Hand (LHCP)", "Problem / Numerical", "High", "Sadiku §10.6"),
                    ("Elliptical Polarization: unequal amplitudes or arbitrary phase difference", "Theory", "Medium", "Sadiku §10.6"),
                    ("Poynting's Theorem: derivation of electromagnetic power balance from Maxwell's equations", "Derivation", "High", "Sadiku §10.7; Endsem core"),
                    ("Poynting Vector S = E x H (instantaneous power density) and Time-Average Poynting Vector S_avg = 1/2 Re{E x H^*}", "Problem / Numerical", "High", "Sadiku §10.7")
                ]
            },
            {
                "unit_id": "Unit 6",
                "unit_name": "Reflection & Transmission of Electromagnetic Waves",
                "topics": [
                    ("Normal Incidence on a Plane Dielectric Boundary: incident, reflected, and transmitted waves", "Derivation", "High", "Sadiku §10.8; Endsem core"),
                    ("Boundary conditions at z = 0: continuity of tangential E and tangential H", "Derivation", "High", "Sadiku §10.8"),
                    ("Reflection Coefficient Gamma = (eta_2 - eta_1) / (eta_2 + eta_1) and Transmission Coefficient tau = 2*eta_2 / (eta_2 + eta_1)", "Derivation", "High", "Sadiku §10.8"),
                    ("Relationship between coefficients: 1 + Gamma = tau", "Derivation", "High", "Sadiku §10.8"),
                    ("Normal Incidence on a Perfect Conductor (eta_2 = 0): complete reflection Gamma = -1, tau = 0", "Derivation", "High", "Sadiku §10.8"),
                    ("Standing Waves: complete interference of incident and reflected wave, standing wave envelope, nodes and antinodes", "Derivation", "High", "Sadiku §10.8"),
                    ("Standing Wave Ratio (SWR / VSWR): S = (1 + |Gamma|) / (1 - |Gamma|), range 1 <= S <= infinity", "Problem / Numerical", "High", "Sadiku §10.8"),
                    ("Power reflection and transmission: Reflectance R = |Gamma|^2, Transmittance T = (eta_1/eta_2)|tau|^2, R + T = 1", "Problem / Numerical", "High", "Sadiku §10.8"),
                    ("Oblique Incidence on Plane Boundary: plane of incidence, angle of incidence theta_i, reflection theta_r, transmission theta_t", "Theory", "High", "Sadiku §10.9"),
                    ("Snell's Laws: Law of Reflection theta_r = theta_i; Law of Refraction sin(theta_t)/sin(theta_i) = sqrt(eps_1/eps_2)", "Derivation", "High", "Sadiku §10.9"),
                    ("Critical Angle theta_c = sin^-1(sqrt(eps_2/eps_1)) and Total Internal Reflection (TIR) when propagating from denser to rarer medium", "Problem / Numerical", "High", "Sadiku §10.9"),
                    ("Parallel Polarization (TM / p-polarization): E-field in plane of incidence, Fresnel reflection/transmission formulas", "Derivation", "High", "Sadiku §10.9"),
                    ("Perpendicular Polarization (TE / s-polarization): E-field normal to plane of incidence, Fresnel formulas", "Derivation", "High", "Sadiku §10.9"),
                    ("Brewster's Angle theta_B (polarizing angle): condition where reflection coefficient vanishes (Gamma_parallel = 0)", "Derivation", "High", "Coursebook p.23; Endsem classic"),
                    ("Brewster's angle formula for non-magnetic media: tan(theta_B) = sqrt(eps_2 / eps_1)", "Problem / Numerical", "High", "Sadiku §10.9"),
                    ("Non-existence of Brewster angle for perpendicular polarization in non-magnetic media (mu_1 = mu_2)", "Theory", "High", "Sadiku §10.9")
                ]
            }
        ]
    },
    {
        "id": "acd",
        "sheet_name": "5. ACD",
        "name": "Analog Circuit Design",
        "full_name": "Analog Circuit Design",
        "code": "ECL 308",
        "credits": "4 Credits (3-0-2)",
        "category": "Department Core Hardware (Repair)",
        "prefix": "AC",
        "books": "Ramakant Gaikwad; Sedra & Smith (7e); D. Roy Choudhury",
        "midsem_status": "9 / 30 (Critical repair; focus on core patterns & lab full marks)",
        "endsem_target": "34+ / 50 (Target Grade: BC / 7)",
        "strategy": "Five patterns cold: Inverting/Non-inverting, Schmitt Trigger, Integrator, Sallen-Key 2nd-order filters, and 555 astable/monostable.",
        "units": [
            {
                "unit_id": "Unit 1",
                "unit_name": "Differential Amplifiers & Op-Amp Fundamentals",
                "topics": [
                    ("BJT Differential Pair: circuit operation, emitter-coupled pair, tail current source I_EE", "Theory", "High", "Midsem repair; Gaikwad Ch 1"),
                    ("Differential Amplifier Configurations: DIBO, DIUBO, SIBO, SIUBO architectures", "Theory", "High", "Class notes Unit II"),
                    ("DC Analysis of Differential Amplifier: quiescent collector currents I_CQ, operating point V_CEQ", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("AC Analysis of Differential Amplifier: Differential gain A_d, Common-mode gain A_cm", "Derivation", "High", "Gaikwad §1.4"),
                    ("Common-Mode Rejection Ratio (CMRR): definition CMRR = |A_d / A_cm|, expressed in decibels CMRR_dB = 20 log10(CMRR)", "Problem / Numerical", "High", "Midsem staple"),
                    ("Differential and Common-mode input and output resistances: R_id, R_ic, R_o", "Derivation", "Medium", "Sedra & Smith §9.1"),
                    ("Current Mirrors in Differential Amplifiers: Basic two-transistor BJT current mirror", "Derivation", "High", "Short notes BJT mirror"),
                    ("Wilson Current Mirror (high output resistance) and Widlar Current Source (micro-ampere tail currents)", "Derivation", "High", "Sedra & Smith §9.2"),
                    ("Level Shifter circuit: necessity of DC level translator between differential stage and output stage in DIUBO", "Theory", "High", "Unit II §2.6"),
                    ("Block Diagram of a General Operational Amplifier: Input diff stage, intermediate gain stage, level shifter, output push-pull", "Theory", "High", "Gaikwad §2.2"),
                    ("Ideal Op-Amp Characteristics: Infinite open-loop gain A_OL, infinite R_in, zero R_out, infinite BW, zero offset, infinite slew rate", "Theory", "High", "Cold memorization"),
                    ("The Concept of Virtual Short and Virtual Ground: mathematical justification via negative feedback loop", "Derivation", "High", "Gaikwad §2.3"),
                    ("Inverting Amplifier: closed-loop gain A_v = - R_f / R_1, input resistance R_in = R_1, output resistance R_out approx 0", "Derivation", "High", "Gaikwad §3.2"),
                    ("Non-Inverting Amplifier: closed-loop gain A_v = 1 + R_f / R_1, very high input resistance", "Derivation", "High", "Gaikwad §3.3"),
                    ("Voltage Follower / Unity-Gain Buffer (R_f = 0, R_1 = inf): characteristics, high Zin, low Zout, impedance matching", "Theory", "High", "Gaikwad §3.4"),
                    ("Differential Amplifier / Subtractor using single op-amp: gain condition for true subtraction (R_f/R_1 = R_3/R_2)", "Derivation", "High", "Gaikwad §4.3")
                ]
            },
            {
                "unit_id": "Unit 2",
                "unit_name": "Op-Amp DC/AC Parameters & IC 741 Internal Circuit",
                "topics": [
                    ("Input Offset Voltage V_io: definition, equivalent error source at input, output offset voltage V_oo = (1 + Rf/R1)*V_io", "Problem / Numerical", "High", "Gaikwad §5.2"),
                    ("Input Bias Current I_B = (I_B1 + I_B2)/2 and Input Offset Current I_io = |I_B1 - I_B2|", "Problem / Numerical", "High", "Gaikwad §5.3"),
                    ("Thermal Drift of V_io and I_io: temperature coefficients delta V_io / delta T, drift error calculation", "Problem / Numerical", "High", "Coursebook p.36"),
                    ("Offset Minimization: derivation of offset compensating resistor R_comp = R_1 || R_f at non-inverting terminal", "Derivation", "High", "Gaikwad §5.4"),
                    ("Offset voltage nulling circuit: external 10 kOhm potentiometer connected to pins 1 and 5 of IC 741", "Theory", "Medium", "Gaikwad §5.2"),
                    ("Open-Loop Frequency Response: dominant pole compensation, open-loop bandwidth f_OL, roll-off at -20 dB/decade", "Theory", "High", "Gaikwad §6.2"),
                    ("Gain-Bandwidth Product (GBW / Unity-Gain Bandwidth f_T): GBW = A_OL * f_OL = A_CL * f_CL", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("Slew Rate (SR): definition SR = dV_o/dt|_max (in V/microsecond), physical limitation due to charging internal capacitor C_c", "Derivation", "High", "Formula: SR = I_max / C_c"),
                    ("Full-Power Bandwidth f_max: maximum frequency of undistorted sinusoid f_max = SR / (2*pi*V_m)", "Problem / Numerical", "High", "Gaikwad §6.5"),
                    ("Power Supply Rejection Ratio (PSRR / SVRR): definition, effect of power supply ripple on output", "Theory", "Medium", "Gaikwad §5.5"),
                    ("Internal Circuit Schematic of IC 741: input stage lateral PNP differential pair (Q1-Q4) with active load current mirror (Q5-Q7)", "Theory", "High", "Coursebook p.36"),
                    ("Intermediate Stage of IC 741: high-gain Darlington pair (Q16, Q17) with internal 30 pF compensation capacitor C_c", "Theory", "High", "Coursebook p.36"),
                    ("Output Stage of IC 741: complementary push-pull Class-AB stage (Q14, Q20), short-circuit protection transistors (Q15, Q22)", "Theory", "High", "Coursebook p.36")
                ]
            },
            {
                "unit_id": "Unit 3",
                "unit_name": "Linear Applications of Op-Amps",
                "topics": [
                    ("Summing Amplifier: Inverting adder (V_o = - [Rf/R1 V1 + Rf/R2 V2 + ...]) and Non-inverting adder", "Problem / Numerical", "High", "Gaikwad §4.2"),
                    ("Averaging Amplifier and Scaling Amplifier design", "Problem / Numerical", "Medium", "Gaikwad §4.2"),
                    ("Instrumentation Amplifier (Three Op-Amp Topology): circuit diagram, high input impedance, high CMRR", "Derivation", "High", "Endsem core; Gaikwad §4.4"),
                    ("Gain derivation for Instrumentation Amplifier: V_o = (1 + 2*R_1/R_G) * (R_3/R_2) * (V_2 - V_1)", "Derivation", "High", "Formula sheet staple"),
                    ("Voltage-to-Current Converter (V-to-I) with Floating Load (load in feedback path: I_L = V_in / R_1)", "Derivation", "High", "Gaikwad §4.5"),
                    ("Voltage-to-Current Converter with Grounded Load (Howland Current Pump): circuit analysis and load current formula", "Derivation", "High", "Gaikwad §4.5"),
                    ("Current-to-Voltage Converter (I-to-V / Transimpedance Amplifier): photodiode and sensor current measurement (V_o = - I_in * R_f)", "Derivation", "High", "Gaikwad §4.6"),
                    ("Ideal Op-Amp Integrator: circuit, derivation of output V_o(t) = - (1/RC) int V_in(t) dt, frequency response H(j*omega) = - 1 / (j*omega*R*C)", "Derivation", "High", "Gaikwad §4.10"),
                    ("Limitations of Ideal Integrator: DC offset accumulation, saturation to supply rails", "Theory", "High", "Endsem staple"),
                    ("Practical / Lossy Integrator: shunting feedback capacitor with parallel resistor R_f", "Derivation", "High", "Gaikwad §4.10"),
                    ("Practical Integrator Mathematical Analysis: derivation of why parallel feedback resistor R_f is required, DC offset drift and saturation prevention, lower cutoff f_a = 1 / (2*pi*R_f*C), unity-gain frequency f_b = 1 / (2*pi*R_1*C)", "Derivation", "High", "Gaikwad §4.10; Batch 2 Viva Q11 & Exam Core"),
                    ("Frequency response of practical integrator: lower corner frequency f_a = 1 / (2*pi*Rf*C) and unity gain frequency f_b", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("Ideal Op-Amp Differentiator: V_o(t) = - R*C (d V_in / dt), frequency response H(j*omega) = - j*omega*R*C", "Derivation", "High", "Gaikwad §4.11"),
                    ("Limitations of Ideal Differentiator: high-frequency noise amplification, gain increases at +20 dB/dec, instability", "Theory", "High", "Gaikwad §4.11"),
                    ("Practical Differentiator: adding input resistor R_1 and feedback capacitor C_f for high-frequency attenuation", "Derivation", "High", "Gaikwad §4.11"),
                    ("Practical Differentiator Mathematical Analysis: derivation of why series input resistor R_1 and parallel feedback capacitor C_f are required, high-frequency noise attenuation, gain limiting, cutoffs f_a and f_b", "Derivation", "High", "Gaikwad §4.11; Batch 2 Viva Q10"),
                    ("Op-Amp Bridge & Transducer Signal Conditioning: bridge amplifiers, differential loading effect, CMRR requirements, and op-amp interfacing with resistive/capacitive bridges", "Derivation", "High", "ACD Quiz 2026 Core; MNI Overlap Focus"),
                    ("Precision Constant Current Sources using op-amps and Zener reference diodes", "Circuit Design", "Medium", "Coursebook p.36")
                ]
            },
            {
                "unit_id": "Unit 4",
                "unit_name": "Non-Linear Applications of Op-Amps",
                "topics": [
                    ("Open-Loop Voltage Comparators: Inverting and Non-inverting comparators, transfer curves (+Vsat, -Vsat)", "Theory", "High", "Gaikwad §7.2"),
                    ("Zero-Crossing Detector (ZCD) and Level Detector circuits", "Problem / Numerical", "Medium", "Gaikwad §7.3"),
                    ("Window Detector / Window Comparator: dual op-amp circuit detecting if input lies within voltage bounds V_L < V_in < V_H", "Problem / Numerical", "High", "Gaikwad §7.4"),
                    ("Schmitt Trigger (Regenerative Comparator): positive feedback mechanism for noise immunity", "Theory", "High", "One of Five patterns"),
                    ("Inverting Schmitt Trigger: derivation of Upper Threshold Voltage V_UT and Lower Threshold Voltage V_LT", "Derivation", "High", "Gaikwad §7.5"),
                    ("Hysteresis Width V_H = V_UT - V_LT and transfer characteristics of inverting Schmitt trigger", "Problem / Numerical", "High", "Gaikwad §7.5"),
                    ("Non-Inverting Schmitt Trigger: circuit diagram, derivation of threshold voltages V_UT and V_LT", "Derivation", "High", "Gaikwad §7.5"),
                    ("Precision Half-Wave Rectifier (Superdiode): eliminating 0.7V forward diode drop, inverting and non-inverting versions", "Derivation", "High", "Gaikwad §7.7"),
                    ("Precision Full-Wave Rectifier / Absolute Value Circuit: circuit schematic, summing rectifier outputs, waveform analysis", "Derivation", "High", "Gaikwad §7.8"),
                    ("Peak Detector Circuit: diode, hold capacitor, reset switch, buffer op-amp, leakage considerations", "Circuit Design", "High", "Gaikwad §7.6"),
                    ("Sample-and-Hold (S/H) Circuit: FET analog switch, holding capacitor C_H, buffer amps, acquisition time, aperture time, droop rate", "Theory", "High", "Coursebook p.36"),
                    ("Op-Amp Clippers: positive, negative, and biased clippers using diodes in feedback", "Circuit Design", "Medium", "Gaikwad §7.9"),
                    ("Op-Amp Clampers: precision clamping circuits (DC inserters)", "Circuit Design", "Medium", "Gaikwad §7.10"),
                    ("Logarithmic Amplifier: BJT in feedback path, derivation of V_o = - V_T ln(V_in / (R1 * I_s))", "Derivation", "High", "Gaikwad §7.12"),
                    ("Temperature dependence of Log-amp: saturation current I_s drift, temperature compensation using matched BJT and thermistor", "Derivation", "High", "Coursebook p.36"),
                    ("Anti-Logarithmic (Exponential) Amplifier: BJT at input, derivation of V_o = - R_f * I_s * exp(V_in / V_T)", "Derivation", "High", "Gaikwad §7.13"),
                    ("Analog Multiplier and Divider architectures using log-antilog summation/subtraction", "Theory", "Medium", "Coursebook p.36"),
                    ("Op-Amp Astable Multivibrator (Square-Wave Generator / Relaxation Oscillator): circuit schematic, capacitor charging between +/- beta*V_sat, derivation of frequency f = 1 / [2*R*C*ln((1+beta)/(1-beta))]", "Derivation", "High", "Batch 2 Viva Q7; Post-Mid Core"),
                    ("Op-Amp Monostable Multivibrator (One-Shot Pulse Generator): circuit operation, triggering mechanism, diode clamp across capacitor, derivation of output pulse width T", "Derivation", "High", "Batch 2 Viva Q7; Gaikwad §7.11"),
                    ("Op-Amp Voltage Limiters: Zener-based unidirectional and bidirectional limiters, clipping levels vs clamping difference", "Circuit Design", "High", "Section A Syllabus Forward"),
                    ("Function Generators: Square-wave and Triangular-wave generator using Schmitt trigger and Integrator loop", "Derivation", "High", "Batch 2 Viva Q8; Coursebook p.36")
                ]
            },
            {
                "unit_id": "Unit 5",
                "unit_name": "Active Filter Design",
                "topics": [
                    ("Filter Basics: Passband, Stopband, Transition band, 3 dB Cut-off frequency f_c, passband ripple, stopband attenuation", "Theory", "Medium", "Gaikwad Ch 8"),
                    ("Filter Approximations: Butterworth (maximally flat magnitude), Chebyshev (equiripple in passband, sharper cutoff), Bessel (linear phase)", "Theory", "High", "Gaikwad §8.2"),
                    ("First-Order Active Low-Pass Filter (LPF): transfer function H(s) = A_F / (1 + s/omega_c), cut-off frequency f_c = 1 / (2*pi*R*C)", "Derivation", "High", "Gaikwad §8.3"),
                    ("First-Order Active High-Pass Filter (HPF): transfer function H(s) = A_F * (s/omega_c) / (1 + s/omega_c)", "Derivation", "High", "Gaikwad §8.4"),
                    ("Second-Order Active Filter Topologies: Sallen-Key (Voltage-Controlled Voltage-Source VCVS) topology", "Derivation", "High", "Gaikwad §8.5"),
                    ("Second-Order Active Low-Pass Filter Design: Sallen-Key derivation of transfer function H(s), cut-off frequency f_0, quality factor Q", "Derivation", "High", "Endsem core pattern"),
                    ("Design component selection for 2nd-order Butterworth LPF: Equal-Component method (R1=R2, C1=C2, Av=1.586) vs Unity-Gain method", "Problem / Numerical", "High", "Gaikwad §8.5"),
                    ("Second-Order Active High-Pass Filter Design: Sallen-Key circuit, component equations, frequency response", "Problem / Numerical", "High", "Gaikwad §8.6"),
                    ("Band-Pass Filters (BPF): Wide-band BPF (cascading LPF and HPF stages) vs Narrow-band Multiple Feedback (MFB) BPF", "Problem / Numerical", "High", "Gaikwad §8.7-8.8"),
                    ("Band-Pass parameters: Center frequency f_0, Bandwidth BW = f_H - f_L, Quality factor Q = f_0 / BW", "Problem / Numerical", "High", "Gaikwad §8.7"),
                    ("Band-Reject / Notch Filters: Active Twin-T Notch Filter design for 50 Hz power-line interference rejection", "Circuit Design", "High", "Gaikwad §8.9"),
                    ("All-Pass Filter: constant gain across all frequencies, controllable phase shift from 0 to -180 degrees", "Derivation", "High", "Gaikwad §8.10"),
                    ("Higher-Order Filter Design: cascading 1st and 2nd order stages up to 6th order using Butterworth pole tables", "Problem / Numerical", "High", "Coursebook p.36")
                ]
            },
            {
                "unit_id": "Unit 6",
                "unit_name": "Oscillators, Converters & Specialized Analog ICs",
                "topics": [
                    ("Barkhausen Criterion for sustained oscillations: loop gain magnitude |A*beta| = 1 and loop phase shift angle(A*beta) = 0 or 360", "Theory", "High", "Gaikwad §9.2"),
                    ("RC Phase Shift Oscillator using op-amp: three-stage RC feedback network, derivation of frequency f_0 = 1 / (2*pi*R*C*sqrt(6))", "Derivation", "High", "Gaikwad §9.3"),
                    ("Gain requirement for RC Phase Shift Oscillator: inverting op-amp gain |A_v| >= 29 to maintain oscillations", "Derivation", "High", "Gaikwad §9.3"),
                    ("Wien Bridge Oscillator: lead-lag RC bridge network, derivation of oscillation frequency f_0 = 1 / (2*pi*R*C)", "Derivation", "High", "Gaikwad §9.4"),
                    ("Gain requirement for Wien Bridge Oscillator: non-inverting gain A_v = 1 + R_f/R_1 >= 3, amplitude stabilization using diodes/FET", "Derivation", "High", "Gaikwad §9.4"),
                    ("LC Oscillators: Colpitts oscillator (tapped capacitor feedback) and Hartley oscillator (tapped inductor feedback)", "Theory", "Medium", "Sedra & Smith Ch 15"),
                    ("Crystal Oscillators: piezoelectric quartz crystal equivalent circuit, series and parallel resonance, high Q stability", "Theory", "Medium", "Sedra & Smith Ch 15"),
                    ("Digital-to-Analog Converters (DAC): Weighted-Resistor DAC circuit analysis, limitation of wide resistor ratios", "Derivation", "High", "Gaikwad §10.2"),
                    ("R-2R Ladder DAC: standard R-2R and inverted R-2R (virtual ground current switching) architectures, advantages", "Derivation", "High", "Gaikwad §10.3"),
                    ("DAC Performance Parameters: Resolution (n-bit, % resolution), Accuracy, Linearity, Monotonicity, Settling Time", "Problem / Numerical", "High", "Coursebook p.36"),
                    ("Analog-to-Digital Converters (ADC): Flash / Parallel Comparator ADC (highest speed, 2^n - 1 comparators, priority encoder)", "Derivation", "High", "Gaikwad §10.4"),
                    ("Counter-Type ADC and Servo / Tracking ADC architectures", "Theory", "Medium", "Gaikwad §10.4"),
                    ("Successive Approximation Register (SAR) ADC: binary search algorithm, internal DAC, conversion time n clock cycles", "Problem / Numerical", "High", "Gaikwad §10.4"),
                    ("Single-Slope and Dual-Slope Integrating ADC: integration of input and de-integration of reference, rejection of 50 Hz noise", "Derivation", "High", "Gaikwad §10.4"),
                    ("Sigma-Delta (Sigma-Delta) ADC: 1-bit oversampling modulator, noise shaping, digital decimation filter", "Theory", "High", "Coursebook p.36"),
                    ("ADC Specifications: Quantization Error (+/- 1/2 LSB), Signal-to-Quantization-Noise Ratio SNR = 6.02*n + 1.76 dB, ENOB", "Problem / Numerical", "High", "Coursebook p.36"),
                    ("LM 555 Timer IC: internal block diagram (resistive divider 1/3 Vcc and 2/3 Vcc, two comparators, SR flip-flop, discharge transistor Q1)", "Theory", "High", "One of Five patterns"),
                    ("LM 555 Monostable Multivibrator (One-Shot): circuit, timing diagram, derivation of output pulse width T = 1.1 * R_A * C", "Derivation", "High", "Gaikwad §10.5"),
                    ("LM 555 Astable Multivibrator (Free-Running): circuit, charging (RA+RB) and discharging (RB) cycles, frequency f = 1.44 / [(RA + 2RB)C]", "Derivation", "High", "Gaikwad §10.5"),
                    ("LM 555 Duty Cycle adjustment: D = (RA + RB) / (RA + 2RB), achieving 50% square wave using bypass diode across RB", "Problem / Numerical", "High", "Gaikwad §10.5"),
                    ("LM 565 Phase Locked Loop (PLL): operating principle, Phase Detector (multiplier), Low Pass Filter, Voltage Controlled Oscillator (VCO)", "Theory", "High", "Coursebook p.36"),
                    ("PLL Characteristics: Free-running frequency f_0, Lock Range f_L, Capture Range f_C (f_C <= f_L), applications in FM demodulation and FSK", "Problem / Numerical", "High", "Gaikwad §10.6"),
                    ("LM 723 Voltage Regulator: internal architecture (reference amplifier, error amplifier, series pass power transistor, current limiter)", "Theory", "High", "Coursebook p.36"),
                    ("LM 723 Low-Voltage Configuration (2V to 7V output) and High-Voltage Configuration (7V to 37V output) design equations", "Problem / Numerical", "High", "Gaikwad §10.7"),
                    ("Current Boosting using external NPN pass transistor and Foldback Current Limiting design for short-circuit protection", "Circuit Design", "High", "Gaikwad §10.7")
                ]
            }
        ]
    },
    {
        "id": "mni",
        "sheet_name": "6. MNI",
        "name": "Measurements & Instrumentation",
        "full_name": "Measurements and Instrumentation",
        "code": "ECL 204",
        "credits": "4 Credits (3-0-2)",
        "category": "Department Core Instrumentation (Repair)",
        "prefix": "MI",
        "books": "A. K. Sawhney; Ernest O. Doebelin; John P. Bentley; Helfrick & Cooper",
        "midsem_status": "4 / 30 (Critical damage control; full marks needed in Lab & Mini-Project)",
        "endsem_target": "32+ / 50 (Target Grade: CC/BC / 6-7)",
        "strategy": "Precise textbook definitions: Static characteristics dartboards, limiting error formulas, AC bridge balances, thermocouple/RTD/LVDT, and digital counters.",
        "units": [
            {
                "unit_id": "Unit 1",
                "unit_name": "Generalized Measurement Systems, Characteristics & Error Analysis",
                "topics": [
                    ("Functional Elements of Generalized Measurement System: Primary Sensing, Variable Conversion, Manipulation, Transmission, Presentation", "Theory", "High", "Sawhney Ch 1; Bentley"),
                    ("Static Characteristics 1: Accuracy (closeness to true value) vs Precision (repeatability among readings)", "Theory", "High", "Four dartboards analogy"),
                    ("Static Characteristics 2: Resolution (smallest detectable increment) vs Threshold (smallest detectable input from zero)", "Theory", "High", "Definitions drill"),
                    ("Static Characteristics 3: Sensitivity (ratio of change in output to change in input S = delta_q_o / delta_q_i)", "Problem / Numerical", "High", "Ex 2.5 drill"),
                    ("Static Characteristics 4: Dead Zone, Dead Band, Backlash, Range, Span (Span = q_max - q_min)", "Theory", "Medium", "Sawhney Ch 2"),
                    ("Static Characteristics 5: Linearity (independent linearity, proportional linearity), Hysteresis in loading/unloading curves", "Theory", "High", "Sawhney Ch 2"),
                    ("Static Characteristics 6: Drift: Zero Drift, Span Drift (Sensitivity Drift), Zonal Drift", "Theory", "High", "Sawhney Ch 2"),
                    ("Dynamic Characteristics: Speed of response, Measuring Lag (Retardation lag vs Time delay), Fidelity, Dynamic Error", "Theory", "High", "Sawhney Ch 3"),
                    ("Mathematical Modeling of Instruments: Zero-order system (potentiometer), First-order system (thermometer, RC circuit)", "Derivation", "High", "Sawhney §3.4-3.5"),
                    ("First-Order Instrument Dynamic Response: Step input (q_o(t) = q_i(1 - e^(-t/tau))), Ramp input (dynamic lag = tau)", "Derivation", "High", "Tutorial 1 Q1-Q3"),
                    ("First-Order Instrument Response to Sinusoidal Input: amplitude ratio M = 1 / sqrt(1 + (omega*tau)^2), phase lag phi = - arctan(omega*tau)", "Problem / Numerical", "High", "Sawhney §3.5"),
                    ("Second-Order Instrument Response: Damping ratio zeta, undamped natural frequency omega_n, underdamped step response overshoot", "Derivation", "Medium", "Sawhney §3.6"),
                    ("Classification of Errors: Gross Errors (human mistakes), Systematic Errors (instrumental, environmental, observational), Random Errors", "Theory", "High", "Sawhney Ch 2"),
                    ("Statistical Analysis of Random Errors: Arithmetic Mean, Deviation d_i, Average Deviation, Standard Deviation sigma, Variance sigma^2", "Problem / Numerical", "High", "Sawhney §2.14"),
                    ("Gaussian / Normal Error Distribution: probability density curve, probable error r = 0.6745 * sigma, standard error of mean", "Problem / Numerical", "High", "Sawhney §2.14"),
                    ("Limiting Errors (Guarantee Errors): relative limiting error delta_A / A, combination rules for addition and subtraction: delta_X = +/- sum |delta_A_i|", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("Limiting Error combination for Multiplication and Division: relative errors sum: (delta_X / X) = +/- sum |delta_A_i / A_i|", "Problem / Numerical", "High", "Limiting error drill"),
                    ("Limiting Error for Power Functions: y = x^n implies relative error (delta_y / y) = +/- n * (delta_x / x)", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("Principle of Least Squares Curve Fitting: Linear regression y = a0 + a1*x, normal equations", "Derivation", "High", "Coursebook p.24"),
                    ("Exponential Curve Fitting y = a * exp(b*x) via logarithmic transformation ln(y) = ln(a) + b*x", "Problem / Numerical", "High", "Unit 2 notes")
                ]
            },
            {
                "unit_id": "Unit 2",
                "unit_name": "DC Bridges, AC Bridges & Analog Indicating Meters",
                "topics": [
                    ("DC Wheatstone Bridge: circuit, derivation of null balance condition R1*R4 = R2*R3", "Derivation", "High", "Sawhney §14.2"),
                    ("Sensitivity of Wheatstone Bridge: S_B = V_out / (delta_R / R), Maximum sensitivity condition (equal arm bridge: R1=R2=R3=R4)", "Derivation", "High", "Sawhney §14.2"),
                    ("Thevenin's Equivalent of Unbalanced Wheatstone Bridge: open-circuit voltage V_th and Thevenin resistance R_th", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("Quarter-Bridge, Half-Bridge, and Full-Bridge Configurations: strain gauge bridge output voltage comparison (e_o = V/4, V/2, V)", "Derivation", "High", "Bridge notes p.3-5"),
                    ("Loading Effect in Bridges: meter resistance R_m drawing current, zero-order loading effect correction", "Problem / Numerical", "High", "Bridge notes p.5"),
                    ("Kelvin Double Bridge for Low Resistance Measurement (< 1 Ohm): eliminating lead and contact resistance, balance derivation", "Derivation", "High", "Sawhney §14.3"),
                    ("General AC Bridge Balance Conditions: magnitude balance |Z1*Z4| = |Z2*Z3| and phase angle balance theta1 + theta4 = theta2 + theta3", "Derivation", "High", "AC Bridges note"),
                    ("Maxwell's Inductance Bridge and Maxwell-Wien Bridge: measuring medium-Q coils (1 < Q < 10), balance equations L1 = R2*R3*C4", "Derivation", "High", "AC Bridges note"),
                    ("Hay's Bridge for High-Q Coils (Q > 10): series RC arm, balance equations, frequency dependence", "Derivation", "High", "AC Bridges note"),
                    ("Anderson's Bridge: 6-arm bridge for precise inductance measurement in terms of standard capacitance", "Derivation", "Medium", "Sawhney §16.4"),
                    ("De Sauty's Bridge for Capacitance: balance condition C1/C2 = R4/R3, imperfect capacitor dissipation factor", "Derivation", "High", "AC Bridges note"),
                    ("Schering Bridge: measuring capacitance, relative permittivity, and dielectric loss tangent tan(delta) = omega*C4*R4", "Derivation", "High", "AC Bridges note"),
                    ("Wien Bridge for Audio Frequency Measurement: balance equation for frequency f = 1 / (2*pi*sqrt(R1*R2*C1*C2))", "Derivation", "High", "AC Bridges note"),
                    ("Wagner's Earth Device: eliminating stray capacitance errors between bridge arms and ground shield", "Theory", "High", "Sawhney §16.12"),
                    ("Operating Torques in Indicating Instruments: Deflecting torque T_d, Controlling torque T_c (spring vs gravity), Damping torque T_d", "Theory", "High", "Sawhney Ch 7"),
                    ("Permanent Magnet Moving Coil (PMMC) Instrument: working principle, deflecting torque equation T_d = B*I*N*A, linear scale", "Derivation", "High", "PMMC notes"),
                    ("Ammeter Shunts: extending current range, shunt resistance formula R_sh = R_m / (m - 1) where multiplying factor m = I / I_m", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("Ayrton Shunt / Universal Multirange Ammeter Shunt: circuit design, resistance string calculation", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("Voltmeter Multipliers: extending voltage range, series resistance formula R_se = R_m * (m - 1) where m = V / V_m", "Problem / Numerical", "High", "PMMC notes"),
                    ("Voltmeter Sensitivity (Ohm/Volt): S = 1 / I_fsd, calculating loading effect on high-resistance circuits", "Problem / Numerical", "High", "Sawhney §7.8"),
                    ("Ohmmeters: Series-type ohmmeter (mid-scale reading R_h) vs Shunt-type ohmmeter (for low resistances)", "Derivation", "High", "Sawhney §7.9"),
                    ("Volt-Ohm-Milliammeter (VOM / Analog Multimeter) internal switching architecture", "Theory", "Medium", "Sawhney §7.10"),
                    ("Moving Iron (MI) Instruments: Attraction type and Repulsion type, torque equation T_d = 1/2 I^2 (dL/d_theta), RMS measurement", "Derivation", "High", "Sawhney Ch 8"),
                    ("Electrodynamometer Instruments: Wattmeter operating principle, deflecting torque T_d = I1*I2*(dM/d_theta)*cos(phi), power measurement", "Derivation", "High", "Sawhney Ch 10"),
                    ("Wattmeter Errors: error due to pressure coil inductance and connection methods (load-side vs supply-side current coil)", "Derivation", "High", "Sawhney §10.6"),
                    ("Induction-Type Single-Phase Watt-Hour Meter: driving system, moving aluminum disc, braking magnet, creep error & anti-creep holes", "Theory", "High", "Sawhney Ch 11"),
                    ("Instrument Transformers: Current Transformer (CT) and Potential Transformer (PT), transformation ratio, phase angle error", "Theory", "High", "Sawhney Ch 12"),
                    ("Safety grounding of CT secondary (danger of opening CT secondary while primary is energized)", "Theory", "High", "Safety warning"),
                    ("Single-Phase Electrodynamometer Power Factor Meter: cross-coil mechanism, pressure coils with resistance and inductance, scale calibration", "Theory", "High", "Single_Phase_Dynamometer_Power_Factor_Meter.pptx; Sawhney Ch 10"),
                    ("Q-Meter: series resonant circuit principle, measuring inductance, effective resistance, and coil self-capacitance C_d", "Problem / Numerical", "High", "Sawhney §16.14")
                ]
            },
            {
                "unit_id": "Unit 3",
                "unit_name": "Transducers, Sensors & Process Instrumentation",
                "topics": [
                    ("Transducer Classification: Active vs Passive, Primary vs Secondary, Analog vs Digital, Inverse Transducers", "Theory", "Medium", "Sawhney Ch 25"),
                    ("Selection Criteria for Transducers: Operating range, sensitivity, loading effect, environmental compatibility", "Theory", "Medium", "Sawhney Ch 25"),
                    ("Resistance Temperature Detector (RTD): working principle, Pt100 standard, Callendar-Van Dusen equation", "Derivation", "High", "Bentley Ch 8"),
                    ("Lead Resistance Compensation in RTD: 2-wire, 3-wire (Siemens connection), and 4-wire Wheatstone bridge configurations", "Derivation", "High", "Endsem staple"),
                    ("Thermistors: Negative Temperature Coefficient (NTC) and PTC semiconductors, Steinhart-Hart equation, material constant beta", "Problem / Numerical", "High", "Gaikwad / Bentley"),
                    ("Thermistor linearization using parallel shunt resistor and op-amp bridge signal conditioning", "Problem / Numerical", "High", "Lab Exp 3"),
                    ("Thermocouples: Seebeck Effect, Peltier Effect, Thomson Effect", "Theory", "High", "Sawhney §25.6"),
                    ("Laws of Thermocouples: Law of Intermediate Temperatures and Law of Intermediate Metals", "Derivation", "High", "Sawhney §25.6"),
                    ("Cold Junction Compensation (CJC) for Thermocouples: Hardware ice bath, hardware bridge compensation, software CJC using thermistor", "Theory", "High", "Sawhney §25.6"),
                    ("Radiation Pyrometers and Optical Pyrometers: Stefan-Boltzmann law, Planck's distribution, non-contact temperature measurement", "Theory", "High", "Coursebook p.24"),
                    ("Linear Variable Differential Transformer (LVDT): construction, primary winding, two secondary windings in series opposition", "Derivation", "High", "Sawhney §25.11"),
                    ("LVDT Operation: differential output voltage vs core displacement, null voltage (residual voltage), phase angle reversal", "Derivation", "High", "Lab Exp 1"),
                    ("LVDT Signal Conditioning: Phase Sensitive Demodulator (PSD) and low-pass filter to extract signed displacement", "Circuit Design", "High", "Sawhney §25.11"),
                    ("Strain Gauges: piezoresistive principle, Gauge Factor derivation GF = (delta_R/R) / (delta_L/L) = 1 + 2*nu + (delta_rho/rho)/eps", "Derivation", "High", "Sawhney §25.7"),
                    ("Metallic Foil vs Semiconductor Strain Gauges (high gauge factor due to piezoresistance in silicon)", "Theory", "High", "Sawhney §25.7"),
                    ("Temperature Compensation in Strain Gauges: active gauge and dummy gauge arrangement in Wheatstone bridge", "Circuit Design", "High", "Sawhney §25.7"),
                    ("Elastic Pressure Sensing Elements: Bourdon Tube (C-type, spiral, helical), Diaphragm (flat, corrugated), Bellows, Capsules", "Theory", "High", "Sawhney §25.8"),
                    ("Piezoelectric Transducers: piezoelectric effect, Quartz and PZT crystals, Charge sensitivity d, Voltage sensitivity g", "Derivation", "High", "Sawhney §25.13"),
                    ("Piezoelectric Equivalent Circuit and High-Input Impedance Charge Amplifier design", "Derivation", "High", "Sawhney §25.13"),
                    ("Flow Measurement Regimes: Laminar vs Turbulent flow, Reynolds Number Re = rho*v*D / mu", "Theory", "Medium", "Doebelin Ch 7"),
                    ("Differential Pressure Flowmeters: Bernoulli's principle, continuity equation, Orifice plate, Venturi meter, Flow nozzle, Pitot tube", "Derivation", "High", "Sawhney §25.16"),
                    ("Electromagnetic Flowmeter: Faraday's law of induction for conductive fluids (induced voltage e = B*v*D), non-invasive sensing", "Derivation", "High", "Sawhney §25.16"),
                    ("Hot-Wire Anemometer: gas velocity measurement, Constant Current Method vs Constant Temperature Method (feedback bridge)", "Derivation", "High", "Sawhney §25.16"),
                    ("Ultrasonic Flowmeters: Transit-Time Differential Method and Doppler Shift Method", "Derivation", "High", "Sawhney §25.16"),
                    ("Hall Effect Sensors: Hall voltage V_H = (B * I) / (n * q * t), magnetic field measurement, non-contact current sensors, brushless motors", "Derivation", "High", "Coursebook p.24"),
                    ("Ultrasonic Distance & Level Transducers: Time-of-Flight (ToF) measurement distance d = (v * t) / 2, transducer matching", "Problem / Numerical", "High", "Mini-Project core")
                ]
            },
            {
                "unit_id": "Unit 4",
                "unit_name": "Signal Conditioning, Data Converters, Display Devices & Digital Instruments",
                "topics": [
                    ("Signal Conditioning Circuits: Instrumentation Amplifier integration with sensor bridge circuits", "Circuit Design", "High", "Coursebook p.24"),
                    ("Charge Amplifiers for high-impedance piezoelectric and capacitive transducers", "Circuit Design", "High", "Bentley §9.2"),
                    ("Phase-Sensitive Detectors (PSD) and Demodulators for LVDT and AC bridge null detection", "Circuit Design", "High", "Coursebook p.24"),
                    ("Standard 4-20 mA Current Loop: 2-wire transmitter architecture, receiver shunt conversion to 1-5 V, long-distance noise immunity", "Theory", "High", "Coursebook p.24"),
                    ("Digital-to-Analog Converters (DAC) in Instrumentation: Binary-weighted resistor and R-2R ladder architectures", "Problem / Numerical", "High", "Lab Exp 9"),
                    ("Analog-to-Digital Converters (ADC) in Instrumentation: Flash ADC, Dual-Slope Integrating ADC (50 Hz noise rejection), SAR ADC, Sigma-Delta", "Theory", "High", "Coursebook p.24"),
                    ("Digital Frequency Counter Architecture: Input conditioning, Schmitt trigger, Time-base oscillator, Decade frequency dividers, Main gate, Counter display", "Theory", "High", "Sawhney Ch 22"),
                    ("Digital Counter Modes of Operation: Frequency measurement, Period measurement, Multi-period averaging, Time interval measurement, Ratio measurement", "Problem / Numerical", "High", "Sawhney §22.4"),
                    ("Measurement Errors in Digital Counters: +/- 1 count gating error, Time base oscillator error, Trigger error (noise at zero-crossing)", "Problem / Numerical", "High", "Sawhney §22.5"),
                    ("Cathode Ray Oscilloscope (CRO) / CRT: Electron gun, Electrostatic deflection plates (vertical and horizontal), Delay line, Time base sweep generator", "Theory", "High", "Sawhney Ch 21"),
                    ("Deflection Sensitivity of CRT: S = L*l / (2*d*V_a) (in mm/Volt), Deflection factor G = 1 / S", "Derivation", "High", "Sawhney §21.3"),
                    ("Digital Storage Oscilloscope (DSO): Block diagram, Analog-to-digital sampling, Digital acquisition memory, Waveform reconstruction (linear vs sinc interpolation)", "Theory", "High", "Sawhney §21.14"),
                    ("DSO Operating Modes: Peak detect mode, Averaging mode (noise reduction), Roll mode, Pre-trigger viewing", "Theory", "High", "Sawhney §21.14"),
                    ("Spectrum Analyzers: Swept-tuned Superheterodyne Spectrum Analyzer block diagram (mixer, local oscillator, IF filter, detector)", "Theory", "High", "Sawhney §21.16"),
                    ("Spectrum Analyzer Parameters: Resolution Bandwidth (RBW), Video Bandwidth (VBW), Sweep time, Dynamic range", "Theory", "High", "Coursebook p.24"),
                    ("IEEE-488 Bus / GPIB (General Purpose Interface Bus): Physical interface (24-pin connector), 8 data lines (DIO1-DIO8)", "Theory", "High", "Sawhney Ch 23; Endsem core"),
                    ("GPIB Handshake Lines: DAV (Data Valid), NRFD (Not Ready For Data), NDAC (Not Data Accepted) - three-wire handshake timing sequence", "Derivation", "High", "Must draw timing diagram"),
                    ("GPIB Interface Management Lines: ATN (Attention), IFC (Interface Clear), SRQ (Service Request), REN (Remote Enable), EOI (End or Identify)", "Theory", "High", "Sawhney §23.2"),
                    ("GPIB Device Roles: Talker, Listener, Controller; bus address assignment and multidevice polling (serial poll vs parallel poll)", "Theory", "High", "Sawhney §23.2")
                ]
            }
        ]
    },
    {
        "id": "foml",
        "sheet_name": "7. FoML",
        "name": "Fundamentals of Machine Learning",
        "full_name": "Fundamentals of Machine Learning",
        "code": "CSLA 204",
        "credits": "4 Credits (3-0-2 OC)",
        "category": "Open Course Core",
        "prefix": "ML",
        "books": "Tom Mitchell; Christopher Bishop (PRML); Aurélien Géron; Ethem Alpaydin",
        "midsem_status": "18 / 30 (Stable base; lab is 25% of total grade)",
        "endsem_target": "35+ / 50 (Target Grade: AB / 9)",
        "strategy": "Weekly pass on Decision Trees (entropy/IG/Gini), OLS linear regression, Logistic regression GD, Naive Bayes tables, and clean lab notebooks.",
        "units": [
            {
                "unit_id": "Unit 1",
                "unit_name": "Mathematics for Machine Learning & Probabilistic Learning",
                "topics": [
                    ("Probability Foundations: Sample space, Mutually exclusive events, Conditional probability P(A|B) = P(A cap B) / P(B)", "Theory", "Medium", "Mitchell Ch 6"),
                    ("Law of Total Probability: P(A) = sum P(A|B_i) * P(B_i) for a partition B_i", "Derivation", "High", "Probability basics"),
                    ("Bayes' Theorem: Prior probability P(Y), Likelihood P(X|Y), Marginal P(X), Posterior probability P(Y|X) = [P(X|Y)*P(Y)] / P(X)", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("Random Variables: Probability Mass Function (PMF) for discrete, Probability Density Function (PDF) for continuous, CDF", "Theory", "Medium", "Trivedi / Bishop"),
                    ("Expectation E[X], Variance Var(X) = E[X^2] - (E[X])^2, Covariance Cov(X, Y), Correlation Coefficient rho", "Problem / Numerical", "High", "Bishop §1.2"),
                    ("Parameter Estimation: Method of Moments (equating sample moments to theoretical population moments)", "Problem / Numerical", "High", "Coursebook p.107"),
                    ("Maximum Likelihood Estimation (MLE): Likelihood function L(theta), Log-likelihood l(theta) = ln L(theta)", "Derivation", "High", "Bishop §1.2"),
                    ("Derivation of Gaussian MLE: Analytical solution for mean mu_ML and biased variance sigma^2_ML", "Derivation", "High", "Bishop §1.2"),
                    ("Maximum A Posteriori (MAP) Estimation: incorporating prior distribution theta_MAP = argmax [ln P(D|theta) + ln P(theta)]", "Derivation", "High", "Mitchell §6.2"),
                    ("Naive Bayes Classifier: Class-conditional independence assumption P(X1,...,Xd | Y) = prod P(Xi | Y)", "Derivation", "High", "Mitchell §6.9"),
                    ("Gaussian Naive Bayes for continuous features: estimating class-conditional mean mu_ci and variance sigma^2_ci", "Problem / Numerical", "High", "ML notes drill"),
                    ("Discrete Naive Bayes: Bernoulli NB vs Multinomial NB (word count likelihoods in text classification)", "Problem / Numerical", "High", "Mitchell §6.10"),
                    ("Zero-Frequency Problem and Smoothing: Laplace Smoothing (add-1) and Lidstone smoothing", "Problem / Numerical", "High", "Mitchell §6.9"),
                    ("Classification Performance Metrics: Confusion Matrix (True Positives TP, False Positives FP, True Negatives TN, False Negatives FN)", "Problem / Numerical", "High", "Midsem 2026 staple"),
                    ("Classification Accuracy: Acc = (TP + TN) / (TP + TN + FP + FN), paradox of accuracy on imbalanced datasets", "Problem / Numerical", "High", "ML notes drill"),
                    ("Precision (Positive Predictive Value): Prec = TP / (TP + FP) (cost of false alarms)", "Problem / Numerical", "High", "Midsem staple"),
                    ("Recall / Sensitivity (True Positive Rate TPR): Rec = TP / (TP + FN) (cost of missing positive cases)", "Problem / Numerical", "High", "Midsem staple"),
                    ("Specificity (True Negative Rate TNR): Spec = TN / (TN + FP) and False Positive Rate FPR = 1 - Specificity", "Problem / Numerical", "High", "ML notes drill"),
                    ("F1-Score: Harmonic mean of Precision and Recall F1 = 2 * (Prec * Rec) / (Prec + Rec), F_beta score", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("ROC Curve (Receiver Operating Characteristic): plotting TPR vs FPR across varying decision thresholds, Area Under ROC (AUC-ROC)", "Theory", "High", "Bishop §4.1")
                ]
            },
            {
                "unit_id": "Unit 2",
                "unit_name": "Machine Learning Paradigms & Validation Protocols",
                "topics": [
                    ("Definition of Machine Learning: Tom Mitchell's formulation (Task T, Performance measure P, Experience E)", "Theory", "Medium", "Mitchell Ch 1"),
                    ("Supervised Learning: Labeled data (x_i, y_i), Classification (discrete output) vs Regression (continuous output)", "Theory", "Medium", "Géron Ch 1"),
                    ("Unsupervised Learning: Unlabeled data x_i, Clustering, Density estimation, Dimensionality reduction", "Theory", "Medium", "Géron Ch 1"),
                    ("Semi-Supervised Learning and Self-Supervised Learning concepts", "Theory", "Low", "Coursebook p.107"),
                    ("Reinforcement Learning: Agent, Environment, State, Action, Reward function, Policy pi, Value function", "Theory", "Low", "Coursebook p.107"),
                    ("Dataset Partitioning: Training Set (parameter learning), Validation Set (hyperparameter tuning), Test Set (unbiased final evaluation)", "Theory", "High", "Géron Ch 2"),
                    ("Resampling Techniques: k-Fold Cross-Validation, Stratified k-Fold (preserving class proportions)", "Problem / Numerical", "High", "Géron Ch 2"),
                    ("Leave-One-Out Cross-Validation (LOOCV) and Bootstrap Sampling", "Theory", "Medium", "Coursebook p.107"),
                    ("Error Decomposition: Empirical Risk (Training error) vs True Risk (Generalization error)", "Theory", "High", "Bishop §1.3"),
                    ("The Bias-Variance Tradeoff: Expected prediction error = (Bias)^2 + Variance + Irreducible Noise", "Derivation", "High", "Bishop §3.2; Endsem core"),
                    ("Underfitting (High Bias, model too simple) vs Overfitting (High Variance, model memorizes noise)", "Theory", "High", "Bishop §3.2")
                ]
            },
            {
                "unit_id": "Unit 3",
                "unit_name": "Linear Models, Regression & Optimization",
                "topics": [
                    ("Linear Classifiers: Decision boundary, Hyperplane equation w^T x + b = 0, signed distance to boundary", "Theory", "High", "Bishop Ch 4"),
                    ("Simple Linear Regression: Model y = beta_0 + beta_1 * x + epsilon, Ordinary Least Squares (OLS) objective", "Derivation", "High", "Midsem 2026 redo"),
                    ("Derivation of OLS formulas for beta_1 = Cov(x, y) / Var(x) and beta_0 = y_bar - beta_1 * x_bar", "Derivation", "High", "LinearRegression.pdf"),
                    ("Multiple Linear Regression: Matrix formulation y = X * beta + epsilon, Design matrix X (N x (d+1))", "Derivation", "High", "Bishop §3.1"),
                    ("Normal Equations for Multiple Linear Regression: beta_hat = (X^T X)^-1 X^T y (derivation via gradient of MSE)", "Derivation", "High", "Endsem core"),
                    ("Loss Functions in Regression: Mean Squared Error (MSE), Residual Sum of Squares (RSS), Mean Absolute Error (MAE)", "Problem / Numerical", "High", "Formula drill"),
                    ("Regression Evaluation Metrics: Coefficient of Determination R^2 = 1 - (RSS / TSS), Adjusted R^2 for multiple features", "Problem / Numerical", "High", "LinearRegression.pdf"),
                    ("Residual Standard Error (RSE) = sqrt(RSS / (n - p - 1)) and Pearson correlation coefficient r (R^2 = r^2)", "Problem / Numerical", "High", "LinearRegression.pdf"),
                    ("Hypothesis Testing in Regression: Standard error of beta_1, t-test statistic T = beta_hat / SE(beta), p-value significance", "Problem / Numerical", "High", "LinearRegression.pdf slide 1"),
                    ("Gradient Descent for Linear Regression: Batch Gradient Descent parameter update rule w_j := w_j - eta * (1/m) sum (h(x) - y)*x_j", "Problem / Numerical", "High", "Midsem 2026 redo; one GD step"),
                    ("Learning Rate eta selection: effect of too small (slow convergence) vs too large (oscillation / divergence)", "Theory", "High", "Géron Ch 4"),
                    ("Stochastic Gradient Descent (SGD) and Mini-Batch Gradient Descent: noisy gradients, escaping saddle points", "Theory", "Medium", "Géron Ch 4"),
                    ("Regularization to Prevent Overfitting: Ridge Regression (L2 regularization) objective J(w) = MSE + lambda * ||w||_2^2", "Derivation", "High", "Bishop §3.1"),
                    ("Analytical solution for Ridge Regression: beta_ridge = (X^T X + lambda * I)^-1 X^T y (guaranteed invertibility)", "Derivation", "High", "Bishop §3.1"),
                    ("Lasso Regression (L1 regularization) objective J(w) = MSE + lambda * ||w||_1, sparsity promotion and feature selection", "Theory", "High", "Bishop §3.1"),
                    ("Geometric interpretation of L1 vs L2 regularization: diamond contour (corner solutions) vs circular contour", "Theory", "High", "Endsem classic"),
                    ("Logistic Regression for Binary Classification: Sigmoid / Logistic function sigma(z) = 1 / (1 + e^-z)", "Derivation", "High", "Midsem 2026 redo"),
                    ("Hypothesis h_theta(x) = sigma(theta^T x) representing P(y=1 | x), Log-odds (Logit) link function ln(p / (1-p)) = theta^T x", "Derivation", "High", "Logistic_Notes.pptx"),
                    ("Binary Cross-Entropy (BCE) / Log-Loss Cost Function: J(theta) = - (1/m) sum [y*ln(h) + (1-y)*ln(1-h)] (derivation from MLE)", "Derivation", "High", "Bishop §4.3"),
                    ("Gradient Descent update rule for Logistic Regression weights (one numerical step drill)", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("Decision Threshold Selection: default threshold 0.5 vs tuning threshold to trade off precision vs recall", "Problem / Numerical", "High", "Logistic_Notes.pptx"),
                    ("Multiclass Logistic Regression: One-vs-Rest (OvR / One-vs-All) and Softmax Regression (Multinomial Logistic Regression)", "Derivation", "High", "Bishop §4.3")
                ]
            },
            {
                "unit_id": "Unit 4",
                "unit_name": "Artificial Neural Networks & Deep Learning",
                "topics": [
                    ("Biological Neuron vs Artificial Neuron: McCulloch-Pitts model and Rosenblatt Perceptron architecture", "Theory", "Medium", "Mitchell Ch 4"),
                    ("Perceptron Learning Rule: w_i := w_i + eta * (y - y_hat) * x_i, Perceptron Convergence Theorem", "Problem / Numerical", "High", "Mitchell §4.4"),
                    ("Linear Separability and the XOR Problem: failure of single-layer perceptron (Minsky & Papert limitation)", "Derivation", "High", "Mitchell §4.4"),
                    ("Multi-Layer Perceptron (MLP) Architecture: Input layer, Hidden layers, Output layer, Fully connected dense layers", "Theory", "High", "Mitchell §4.5"),
                    ("Activation Functions 1: Sigmoid sigma(z) = 1/(1+e^-z), derivative sigma'(z) = sigma(z)(1 - sigma(z)), Vanishing Gradient issue", "Derivation", "High", "Coursebook p.107"),
                    ("Activation Functions 2: Hyperbolic Tangent tanh(z) = (e^z - e^-z)/(e^z + e^-z), zero-centered output, derivative", "Derivation", "Medium", "Bishop §5.1"),
                    ("Activation Functions 3: Rectified Linear Unit (ReLU) f(z) = max(0, z), constant gradient 1, computational speed", "Theory", "High", "Deep learning staple"),
                    ("Dying ReLU Problem and variations: Leaky ReLU (f(z) = max(alpha*z, z)), Parametric ReLU (PReLU), ELU", "Theory", "Medium", "Coursebook p.107"),
                    ("Softmax Activation Function for Multi-Class Output Layer: p_i = exp(z_i) / sum exp(z_j), cross-entropy loss", "Derivation", "High", "Bishop §5.2"),
                    ("Forward Propagation in MLP: matrix formulation z^[l] = W^[l] a^[l-1] + b^[l], a^[l] = g^[l](z^[l])", "Problem / Numerical", "High", "Bishop §5.1"),
                    ("Backpropagation Algorithm: Chain Rule of calculus, computation graphs, forward pass values and backward sensitivities", "Derivation", "High", "Mitchell §4.5; Endsem core"),
                    ("Derivation of output error delta^[L] = dL/dz^[L] and hidden layer error delta^[l] = (W^[l+1]^T delta^[l+1]) * g'^[l](z^[l])", "Derivation", "High", "Bishop §5.3"),
                    ("Weight gradients dL/dW^[l] = delta^[l] * (a^[l-1])^T and bias gradients dL/db^[l] = delta^[l]", "Derivation", "High", "Bishop §5.3"),
                    ("Optimizers in Neural Networks: Momentum (exponentially moving average of gradients), RMSprop, Adam optimizer", "Theory", "High", "Géron Ch 11"),
                    ("Weight Initialization Strategies: avoiding vanishing/exploding gradients, Xavier / Glorot initialization, He initialization", "Theory", "High", "Géron Ch 11"),
                    ("Regularization in Deep Learning: Dropout (random node deactivation during training, ensemble effect)", "Theory", "High", "Géron Ch 11"),
                    ("L2 Weight Decay in neural networks and Early Stopping protocol based on validation set loss curve", "Theory", "High", "Coursebook p.107")
                ]
            },
            {
                "unit_id": "Unit 5",
                "unit_name": "Selected Non-Parametric & Clustering Algorithms",
                "topics": [
                    ("Decision Trees Structure: Root node, Internal decision nodes, Branches (attribute tests), Leaf nodes (class labels)", "Theory", "High", "Mitchell Ch 3"),
                    ("Entropy of a Set: H(S) = - sum p_i * log2(p_i), measuring impurity, maximum entropy for uniform distribution", "Problem / Numerical", "High", "Midsem 2026 redo"),
                    ("Information Gain: IG(S, A) = H(S) - sum (|S_v| / |S|) * H(S_v) (ID3 Algorithm splitting criterion)", "Problem / Numerical", "High", "DecisionTreesClassification.pdf"),
                    ("Information Gain Ratio and Intrinsic Information (C4.5 Algorithm to overcome high-cardinality attribute bias)", "Derivation", "High", "Mitchell §3.7"),
                    ("Gini Impurity: Gini(S) = 1 - sum p_i^2 (CART Algorithm splitting criterion), comparison with entropy", "Problem / Numerical", "High", "ML notes drill"),
                    ("Handling Continuous Numerical Attributes in Decision Trees: sorting values and testing midpoint candidate thresholds", "Problem / Numerical", "High", "DecisionTreeRegression.pdf"),
                    ("Handling Missing Attribute Values in decision tree training and inference", "Theory", "Medium", "Mitchell §3.7"),
                    ("Overfitting in Decision Trees: unbounded tree depth, memorizing individual training instances", "Theory", "High", "Mitchell §3.7"),
                    ("Pruning Strategies: Pre-pruning (stopping tree growth: max depth, min samples split) vs Post-pruning (Cost-Complexity pruning)", "Theory", "High", "Mitchell §3.7"),
                    ("Decision Tree Regressors: CART regression using variance reduction / minimizing Residual Sum of Squares (RSS)", "Problem / Numerical", "High", "DecisionTreeRegression.pdf"),
                    ("k-Nearest Neighbors (k-NN) Classifier: Instance-based / lazy learning concept, non-parametric nature", "Theory", "High", "Mitchell Ch 8"),
                    ("Distance Metrics in k-NN: Euclidean distance d(x, y) = sqrt(sum (xi - yi)^2), Manhattan distance (L1), Minkowski distance", "Problem / Numerical", "High", "Mitchell §8.2"),
                    ("Choice of k in k-NN: small k (high variance / sensitive to noise) vs large k (high bias / over-smoothed boundaries)", "Theory", "High", "Mitchell §8.2"),
                    ("Distance-Weighted k-NN: weighting neighbor votes by inverse distance w_i = 1 / d(x_q, x_i)^2", "Problem / Numerical", "High", "Mitchell §8.2"),
                    ("Curse of Dimensionality in k-NN: exponential increase in volume, equidistant points in high dimensions", "Theory", "High", "Bishop Ch 1"),
                    ("k-Means Clustering: Objective function: Within-Cluster Sum of Squares (WCSS / Inertia) = sum ||x_i - mu_k||^2", "Derivation", "High", "Bishop §9.1; Endsem core"),
                    ("Lloyd's Algorithm for k-Means: Step 1 Initialize k centroids; Step 2 Assign points to nearest centroid; Step 3 Update centroids", "Problem / Numerical", "High", "Bishop §9.1"),
                    ("Sensitivity to Initial Centroids and Local Minima; k-Means++ smart initialization algorithm", "Theory", "High", "Géron Ch 9"),
                    ("Selecting Optimal k: The Elbow Method (plotting WCSS vs k) and Silhouette Coefficient / Silhouette Analysis", "Problem / Numerical", "High", "Géron Ch 9"),
                    ("Hierarchical Clustering: Agglomerative (bottom-up merge) vs Divisive (top-down split)", "Theory", "High", "Coursebook p.107"),
                    ("Linkage Criteria in Agglomerative Clustering: Single Linkage (min distance), Complete Linkage (max), Average, Ward's method", "Problem / Numerical", "High", "Coursebook p.107"),
                    ("Dendrograms: construction, interpretation, cutting dendrogram at distance threshold to form clusters", "Problem / Numerical", "High", "Coursebook p.107")
                ]
            },
            {
                "unit_id": "Unit 6",
                "unit_name": "Dimensionality Reduction, Feature Engineering & Engineering Applications",
                "topics": [
                    ("The Curse of Dimensionality: high-dimensional geometry, data sparsity, degradation of distance metrics", "Theory", "High", "Bishop §1.4"),
                    ("Feature Preprocessing 1: Min-Max Normalization (scaling features to [0, 1] range: x' = (x - min)/(max - min))", "Problem / Numerical", "High", "Géron Ch 2"),
                    ("Feature Preprocessing 2: Standardization / Z-Score Normalization (scaling to zero mean and unit variance: z = (x - mu)/sigma)", "Problem / Numerical", "High", "Géron Ch 2"),
                    ("Categorical Feature Encoding: One-Hot Encoding (binary indicator columns) vs Ordinal / Label Encoding", "Theory", "Medium", "Géron Ch 2"),
                    ("Missing Value Imputation: Simple imputation (mean, median, mode) vs Iterative / k-NN imputation", "Theory", "Medium", "Géron Ch 2"),
                    ("Principal Component Analysis (PCA) Objective: finding orthogonal projection axes that maximize data variance", "Derivation", "High", "Bishop §12.1; Endsem core"),
                    ("Mathematical Algorithm of PCA Step 1: Mean-centering the data matrix X (N x d)", "Problem / Numerical", "High", "Bishop §12.1"),
                    ("PCA Step 2: Compute sample covariance matrix Sigma = (1/N) X_c^T X_c", "Problem / Numerical", "High", "Bishop §12.1"),
                    ("PCA Step 3: Compute eigenvalues lambda_i and eigenvectors v_i of Sigma; sort by descending lambda_i", "Problem / Numerical", "High", "Bishop §12.1"),
                    ("PCA Step 4: Construct projection matrix W = [v1, ..., vk] and project data into k dimensions: Z = X_c * W", "Problem / Numerical", "High", "Bishop §12.1"),
                    ("Explained Variance Ratio: EVR_i = lambda_i / sum(lambda_j), selecting k based on cumulative explained variance (e.g. 95%)", "Problem / Numerical", "High", "PCA notes"),
                    ("Reconstruction of Data from PCA: X_approx = Z * W^T + mu, reconstruction error (loss of variance)", "Derivation", "High", "Bishop §12.1"),
                    ("Connection between PCA and Singular Value Decomposition (SVD): singular values of X_c relate directly to eigenvalues of Sigma", "Derivation", "High", "LA / FoML bridge"),
                    ("Engineering Applications: Feature extraction from audio/signals using FFT spectrograms and wavelet transforms", "Theory", "Medium", "Coursebook p.107"),
                    ("Engineering Applications: Image features and Computer Vision survey (edges, SIFT, Convolutional Neural Networks overview)", "Theory", "Medium", "Coursebook p.107"),
                    ("Engineering Applications: Machine learning in fault diagnosis, sensor drift detection, and predictive maintenance", "Theory", "Medium", "Coursebook p.107")
                ]
            }
        ]
    }
]

# Consolidate all Lab & Practical Experiments
LABS_DATA = [
    {
        "subject": "DCHD Lab",
        "code": "ECL 216 Lab",
        "credits": "2 of 5 Credits",
        "target": "Full Marks (Crucial buffer for 5-credit course)",
        "experiments": [
            ("Exp 1", "Verification of basic logic gates (AND, OR, NOT, NAND, NOR, XOR, XNOR) and Boolean De Morgan's laws using TTL ICs (7400, 7402, 7404, 7408, 7432, 7486)", "Breadboard / Digital IC Trainer", "Journal & Simulation"),
            ("Exp 2", "Design and implementation of Half Adder, Full Adder, Half Subtractor, and Full Subtractor circuits using basic gates", "Breadboard / IC 7486, 7408, 7432", "Journal & Simulation"),
            ("Exp 3", "Design of 4-bit Binary Parallel Adder / Subtractor and BCD Adder using IC 7483 and XOR control gating", "Breadboard / IC 7483, 7486", "Journal & Simulation"),
            ("Exp 4", "Study and implementation of Multiplexers (IC 74151 8:1 MUX, IC 74153 Dual 4:1 MUX) and realization of arbitrary Boolean functions", "Breadboard / IC 74151, 74153", "Journal & Simulation"),
            ("Exp 5", "Design and realization of 3-to-8 Decoder (IC 74138), 8-to-3 Priority Encoder (IC 74148), and BCD to 7-Segment Display Decoder (IC 7447)", "Breadboard / IC 74138, 74148, 7447", "Journal & Simulation"),
            ("Exp 6", "Study of Flip-Flops: SR, JK, D, and T Flip-Flops, verification of characteristic tables, excitation tables, and Master-Slave race-free operation", "Breadboard / IC 7474, 7473/7476", "Journal & Simulation"),
            ("Exp 7", "Design and implementation of Synchronous and Asynchronous Counters (MOD-N, Decade / BCD Counter) using JK and D flip-flops", "Breadboard / IC 7476, 7490", "Journal & Simulation"),
            ("Exp 8", "Design of Shift Registers: SISO, SIPO, PISO, PIPO, Ring Counter, and Johnson / Twisted Ring Counter using IC 74194", "Breadboard / IC 74194", "Journal & Simulation"),
            ("Exp 9", "HDL Programming (Verilog/VHDL): Simulation and behavioral modeling of combinational modules (Adders, MUX, Decoders) and sequential FSMs", "Xilinx Vivado / ModelSim", "HDL Code & Waveforms"),
            ("Exp 10", "FPGA Hardware Implementation: Synthesis, Pin Constraints assignment, Bitstream Generation, and hardware testing on FPGA Board (Spartan / Artix)", "FPGA Board / Vivado Hardware Manager", "Hardware Demonstration")
        ]
    },
    {
        "subject": "SnS Lab",
        "code": "ECL 211 Lab",
        "credits": "1 of 4 Credits",
        "target": "Full Marks (Software verification of signals)",
        "experiments": [
            ("Exp 1", "Generation of elementary continuous-time and discrete-time signals: Unit Step, Unit Impulse, Ramp, Real and Complex Exponentials, Sinusoids", "Python (NumPy/Matplotlib) / MATLAB", "Jupyter / Code Script"),
            ("Exp 2", "Exploration of signal symmetries: Even and Odd signal decomposition and verification of symmetry under algebraic operations", "Python / MATLAB", "Jupyter / Code Script"),
            ("Exp 3", "Signal parameter transformations: Time Shifting, Time Scaling (decimation and expansion), and Time Reversal on arbitrary signals", "Python / MATLAB", "Jupyter / Code Script"),
            ("Exp 4", "Exploration of Unit Impulse properties: Sifting property, derivative of unit step, and finite approximation of impulse", "Python / MATLAB", "Jupyter / Code Script"),
            ("Exp 5", "Verification of system properties: Linearity, Time-Invariance, Causality, and BIBO Stability for user-defined systems", "Python / MATLAB", "Jupyter / Code Script"),
            ("Exp 6", "Implementation of Discrete Convolution Sum and graphical visualization of flip-shift-multiply-sum steps", "Python / MATLAB", "Jupyter / Code Script"),
            ("Exp 7", "Computation of Discrete Fourier Transform (DFT) and verification of Parseval's theorem for sampled periodic square wave", "Python / MATLAB", "Jupyter / Code Script"),
            ("Exp 8", "Verification of Fourier Series properties: Multiplication property for periodic triangular wave and Shifting property for square wave", "Python / MATLAB", "Jupyter / Code Script"),
            ("Exp 9", "Demonstration of the Sampling Theorem and Aliasing effects under varying sampling frequencies (Nyquist vs Undersampled)", "Python / MATLAB", "Jupyter / Code Script"),
            ("Exp 10", "Signal Reconstruction from discrete samples using Zero-Order Hold (ZOH) and Ideal Sinc Interpolation", "Python / MATLAB", "Jupyter / Code Script"),
            ("Exp 11", "Pole-Zero plot visualization, Region of Convergence (ROC), and stability analysis using Laplace and Z-transforms", "Python (SciPy.signal) / MATLAB", "Jupyter / Code Script")
        ]
    },
    {
        "subject": "ACD Lab",
        "code": "ECL 308 Lab",
        "credits": "1 of 4 Credits",
        "target": "Full Marks (Hardware measurement & Multisim simulations)",
        "experiments": [
            ("Exp 1", "Measurement of Op-Amp Parameters: Input offset voltage V_io, Input bias current I_B, Input offset current I_io, Slew Rate (SR), CMRR of IC 741", "Breadboard / DMM / CRO / IC 741", "Lab Journal & Hardware"),
            ("Exp 2", "Design and testing of Inverting Amplifier, Non-Inverting Amplifier, Voltage Follower / Buffer, and AC-coupled amplifier", "Breadboard / IC 741 / Function Gen / CRO", "Lab Journal & Hardware"),
            ("Exp 3", "Design and verification of Summing Amplifier (Inverting Adder), Difference Amplifier, and Three Op-Amp Instrumentation Amplifier", "Breadboard / IC 741, 747 / Resistor Networks", "Lab Journal & Hardware"),
            ("Exp 4", "Design and frequency response of Op-Amp Practical Integrator and Practical Differentiator (waveform shaping square-to-triangular)", "Breadboard / IC 741 / Signal Gen / CRO", "Lab Journal & Hardware"),
            ("Exp 5", "Design and testing of Op-Amp Comparators, Zero-Crossing Detector (ZCD), and Schmitt Trigger with Upper/Lower threshold measurement", "Breadboard / IC 741 / CRO", "Lab Journal & Hardware"),
            ("Exp 6", "Design and implementation of Precision Half-Wave Rectifier, Precision Full-Wave Rectifier (Absolute Value Circuit), and Peak Detector", "Breadboard / IC 741 / Signal Diodes 1N4148", "Lab Journal & Hardware"),
            ("Exp 7", "Design and frequency response measurement of 1st and 2nd Order Active Butterworth Low-Pass and High-Pass Filters (Sallen-Key topology)", "Breadboard / IC 741 / Bode plot via CRO", "Lab Journal & Hardware"),
            ("Exp 8", "Design and testing of RC Audio Oscillators: RC Phase Shift Oscillator and Wien Bridge Oscillator with amplitude stabilization", "Breadboard / IC 741 / CRO", "Lab Journal & Hardware"),
            ("Exp 9", "Timer IC 555 Applications: Design of Monostable Multivibrator (pulse generator) and Astable Multivibrator with duty cycle control", "Breadboard / IC 555 / CRO", "Lab Journal & Hardware"),
            ("Exp 10", "Design and testing of 4-bit R-2R Ladder Digital-to-Analog Converter (DAC) and verification of transfer linearity", "Breadboard / IC 741 / R-2R Network", "Lab Journal & Hardware"),
            ("Exp 11", "Circuit Simulation in Multisim / LTspice: Simulation of linear op-amp circuits, active filters, Schmitt trigger, and IC 555 timer", "Multisim / LTspice / T-Spice", "Simulation Plots & Netlists")
        ]
    },
    {
        "subject": "MNI Lab",
        "code": "ECL 204 Lab",
        "credits": "1 of 4 Credits",
        "target": "Full Marks (Sensors, signal conditioning & mini-project salvages pass)",
        "experiments": [
            ("Exp 1", "Study and calibration of Linear Variable Differential Transformer (LVDT) for displacement measurement, determining sensitivity and linearity", "LVDT Setup / Micrometer / Signal Conditioner", "Lab Journal & Hardware"),
            ("Exp 2", "Study of static characteristics of Pressure Cell / Diaphragm pressure transducer and determination of error curve", "Pressure Measurement Rig / Calibrator", "Lab Journal & Hardware"),
            ("Exp 3", "Study of Thermistor (NTC) temperature-resistance characteristics and design of op-amp bridge signal conditioning circuit", "Thermistor Rig / Water Bath / Op-Amp Bridge", "Lab Journal & Hardware"),
            ("Exp 4", "Study and temperature calibration of Resistance Temperature Detector (RTD - Pt100) with 3-wire lead compensation", "RTD Setup / Heating Chamber / DMM", "Lab Journal & Hardware"),
            ("Exp 5", "Strain measurement using Cantilever Beam mounted Strain Gauges: determination of Gauge Factor and bending stress calibration", "Strain Gauge Cantilever Rig / Weights / Bridge", "Lab Journal & Hardware"),
            ("Exp 6", "Torque and Force measurement using Load Cells and semiconductor strain transducers", "Torque Measurement Trainer", "Lab Journal & Hardware"),
            ("Exp 7", "Capacitive transducer for angular displacement and liquid level measurement with charge amplifier signal conditioning", "Capacitive Sensor Rig / Op-Amp Circuit", "Lab Journal & Hardware"),
            ("Exp 8", "Design and realization of 4-bit R-2R ladder Digital-to-Analog Converter (DAC) and monotonicity check", "Breadboard / Precision Resistors / DMM", "Lab Journal & Hardware"),
            ("Exp 9", "MATLAB Simulation of experimental sensor data fitting using linear and non-linear least squares, digital filtering of noisy sensor readings", "MATLAB / Python", "Code & Regression Plots"),
            ("Exp 10", "Mini-Project Implementation: Hydrostatic / Ultrasonic Liquid Level Measurement System with sensor calibration, BOM, and demo", "Ultrasonic Sensor / Arduino / Op-Amp / Tank", "Hardware Demo, BOM & Report")
        ]
    },
    {
        "subject": "FoML Lab",
        "code": "CSLA 204 Lab",
        "credits": "1 of 4 Credits (25% Weight)",
        "target": "Full Marks (25% course weight; clean defendable Jupyter notebooks)",
        "experiments": [
            ("Lab 1", "NumPy, Pandas, and Matplotlib foundations: Exploratory Data Analysis (EDA), missing value imputation, and feature standardization", "Jupyter Notebook / Python", "Clean Notebook"),
            ("Lab 2", "Implementation of Gaussian Naive Bayes Classifier from scratch and comparison with Scikit-Learn; Confusion matrix, precision, recall, F1", "Jupyter Notebook / Python", "Clean Notebook"),
            ("Lab 3", "Linear Regression from scratch using Ordinary Least Squares (OLS) normal equations and Batch Gradient Descent; Residual analysis", "Jupyter Notebook / Python", "Clean Notebook"),
            ("Lab 4", "Regularized Linear Regression: Implementation of Ridge (L2) and Lasso (L1) regression, observing coefficient shrinkage vs lambda", "Jupyter Notebook / Scikit-Learn", "Clean Notebook"),
            ("Lab 5", "Logistic Regression implementation from scratch: Sigmoid activation, binary cross-entropy loss, decision boundary plot, ROC-AUC curve", "Jupyter Notebook / Python", "Clean Notebook"),
            ("Lab 6", "Decision Tree Classifier (ID3 / CART) from scratch using Entropy and Information Gain; Tree visualization and pre/post-pruning", "Jupyter Notebook / Scikit-Learn", "Clean Notebook"),
            ("Lab 7", "Decision Tree Regressor implementation and comparison with Linear Regression on non-linear dataset", "Jupyter Notebook / Python", "Clean Notebook"),
            ("Lab 8", "k-Nearest Neighbors (k-NN) classification: Analyzing classification boundary and accuracy variations across k and distance metrics", "Jupyter Notebook / Python", "Clean Notebook"),
            ("Lab 9", "Multi-Layer Perceptron (MLP) Artificial Neural Network implementation using PyTorch / TensorFlow: Forward pass, Backprop, Training curves", "PyTorch / TensorFlow / Keras", "Clean Notebook"),
            ("Lab 10", "Unsupervised k-Means Clustering and PCA: Elbow method, Silhouette score analysis, and 2D PCA projection of high-dimensional data", "Jupyter Notebook / Scikit-Learn", "Clean Notebook"),
            ("Course Project", "End-to-End Real-World Machine Learning Pipeline: Data cleaning, feature engineering, model selection, hyperparameter tuning, final test evaluation", "GitHub Repo / Jupyter Notebook", "Project Code & Defense")
        ]
    }
]
