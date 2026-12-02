# Tutorial 5 — 5- & 6-Variable K-Maps and Quine–McCluskey (DCHD / ECLA201)

Visvesvaraya National Institute of Technology, Nagpur  
Department of Electronics and Communication Engineering  
Digital Circuits and Hardware Design (ECLA201 / ECL216)

---

## Conventions

- A prime denotes complement ($B' = \text{NOT } B$). The first variable listed is MSB.
- **5-variable K-map:** $4 \times 8$ grid. Rows are $AB$ ($00, 01, 11, 10$); columns are $CDE$ in reflected Gray code ($000, 001, 011, 010, 110, 111, 101, 100$). Cell index $= 8(AB) + (CDE)$.
- **6-variable K-map:** $8 \times 8$ grid. Rows are $ABC$ and columns are $DEF$, both in reflected Gray code. Cell index $= 8(ABC) + (DEF)$.
- **Adjacency:** Adjacent cells, wrap-around across opposite outer edges, and cells placed symmetrically across the central mirror line differ in exactly one variable.
- Loops must be powers of 2 ($1, 2, 4, 8, 16, 32$). Don't-cares ($d$) are included only if they enlarge a loop.

---

## Q1. 5-Variable K-Map Minimization

### 1(a) $f(A,B,C,D,E) = \sum m(1, 3, 4, 5, 7, 12, 13, 15, 17, 19, 21, 23, 28, 29, 31)$

**Prime Implicants / Loops:**
- **Octet** ($m_1, m_3, m_5, m_7, m_{17}, m_{19}, m_{21}, m_{23}$): Rows $AB = 00, 10$ (wrap-around) $\implies B=0$; columns $CDE \implies E=1$. Term: **$B'E$**
- **Octet** ($m_5, m_7, m_{13}, m_{15}, m_{21}, m_{23}, m_{29}, m_{31}$): All four rows; columns $111, 101 \implies C=1, E=1$. Term: **$CE$**
- **Quad** ($m_4, m_5, m_{12}, m_{13}$): Rows $00, 01 \implies A=0$; columns $100, 101 \implies C=1, D=0$. Essential for $m_4$. Term: **$A'CD'$**
- **Quad** ($m_{12}, m_{13}, m_{28}, m_{29}$): Rows $01, 11 \implies B=1$; columns $100, 101 \implies C=1, D=0$. Essential for $m_{28}$. Term: **$BCD'$**

$$
f = B'E + CE + A'CD' + BCD'
$$

---

### 1(b) $f(A,B,C,D,E) = \sum m(0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30)$

Every even minterm from 0 to 30 is present (16 minterms total).
- Columns with $E=0$ are $000, 010, 110, 100$ (columns 0, 3, 4, 7).
- Across all 4 rows, these 4 full columns contain all 16 minterms.
- All variables $A, B, C, D$ eliminate.

$$
f = E'
$$

---

### 1(c) $f(A,B,C,D,E) = \sum m(0, 2, 8, 10, 13, 15, 16, 18, 24, 26, 29, 31) + d(5, 7, 21, 23)$

- **Octet 1** ($m_0, m_2, m_8, m_{10}, m_{16}, m_{18}, m_{24}, m_{26}$):
  - Spans all 4 rows ($AB$).
  - Columns $000, 010$ (first quadrant $C=0, E=0$).
  - Term: **$C'E'$**
- **Octet 2** ($m_{13}, m_{15}, m_{29}, m_{31}$ plus $d_5, d_7, d_{21}, d_{23}$):
  - With the 4 don't-cares, spans all 4 rows ($AB$) and columns $111, 101$ ($C=1, E=1$).
  - Term: **$CE$**

$$
f = C'E' + CE
$$

---

### 1(d) $f(A,B,C,D,E) = \sum m(1, 4, 5, 11, 12, 13, 17, 20, 21, 27) + d(3, 9, 19, 25, 28, 29)$

- **Octet 1** ($m_4, m_5, m_{12}, m_{13}, m_{20}, m_{21}$ plus $d_{28}, d_{29}$):
  - Spans all 4 rows ($AB$).
  - Columns $100, 101 \implies C=1, D=0$.
  - Term: **$CD'$**
- **Octet 2** ($m_1, m_5, m_{11}, m_{17}, m_{21}, m_{27}$ plus $d_3, d_9, d_{19}, d_{25}$):
  - Spans all 4 rows ($AB$).
  - Columns $000, 001, 011$ with $C=0, E=1$.
  - Term: **$C'E$**

$$
f = CD' + C'E
$$

---

## Q2. 6-Variable K-Map Minimization

Rows: $ABC$ ($000 \dots 100$). Columns: $DEF$ ($000 \dots 100$).

### 2(a) $f(A,B,C,D,E,F) = \sum m(0, 2, 8, 10, 16, 18, 24, 26, 32, 34, 40, 42, 48, 50, 56, 58)$

- 16 minterms.
- Rows: present in all 8 rows ($ABC = 000 \dots 100$). Thus $A, B, C$ eliminate.
- Columns: minterms fall in columns $000$ and $010$ ($D=0, F=0$).
- Size-16 loop across all rows and columns with $D=0, F=0$.

$$
f = D'F'
$$

---

### 2(b) $f(A,B,C,D,E,F) = \sum m(17, 19, 21, 23, 25, 27, 29, 31, 49, 51, 53, 55, 57, 59, 61, 63)$

- 16 minterms: all odd minterms in the ranges $16\text{--}31$ and $48\text{--}63$.
- Row group: rows $010, 011, 111, 110 \implies B=1$.
- Column group: columns $001, 011, 111, 101 \implies F=1$.
- Size-16 block where $B=1$ and $F=1$.

$$
f = BF
$$

---

### 2(c) $f(A,B,C,D,E,F) = \sum m(0, 4, 16, 20, 32, 36, 48, 52) + d(1, 5, 17, 21, 33, 37, 49, 53)$

- 8 minterms + 8 don't-cares $= 16$ cells total.
- Rows: $000, 010, 100, 110 \implies C=0$.
- Columns: $DEF \in \{000, 001, 100, 101\} \implies E=0$.
- Combines into a single 16-cell loop with $C=0$ and $E=0$.

$$
f = C'E'
$$

---

### 2(d) $f(A,B,C,D,E,F) = \sum m(12, 13, 14, 15, 28, 29, 30, 31) + d(44, 45, 46, 47, 60, 61, 62, 63)$

- 8 minterms + 8 don't-cares $= 16$ cells total.
- Rows: rows $001, 011, 101, 111 \implies C=1$.
- Columns: columns $110, 111, 101, 100 \implies D=1$.
- Size-16 block across $C=1$ and $D=1$.

$$
f = CD
$$

---

## Q3. Quine–McCluskey (Tabulation) Method

### Procedure:
1. **Step 1:** Write each minterm in binary; group by the number of 1s (Hamming weight).
2. **Step 2:** Compare adjacent groups (differing by count of 1s by $+1$). Combine terms that differ in exactly one bit position (replace that bit with a dash `–`). Tick ($\checkmark$) combined terms.
3. **Step 3:** Repeat for size-4, size-8 implicants (dashes must align).
4. **Step 4:** Unticked terms form the set of **Prime Implicants (PIs)**.
5. **Step 5:** Build the **Prime Implicant Table** to identify **Essential Prime Implicants (EPIs)** and find the minimal cover.

---

### 3(a) $f(A,B,C,D) = \sum m(2, 3, 7, 9, 11, 13, 15)$
*(Note: $m_{16}$ on sheet is outside 4-variable range $0\text{--}15$ and treated as typo).*

- Group 1: $m_2$ ($0010$)
- Group 2: $m_3$ ($0011$), $m_9$ ($1001$)
- Group 3: $m_7$ ($0111$), $m_{11}$ ($1011$), $m_{13}$ ($1101$)
- Group 4: $m_{15}$ ($1111$)

**Size-2:**
- $(2,3) = 001-$ $\implies$ **PI: $A'B'C$** (unticked)
- $(3,7) = 0-11$, $(3,11) = -011$, $(9,11) = 10-1$, $(9,13) = 1-01$, $(7,15) = -111$, $(11,15) = 1-11$, $(13,15) = 11-1$ (all ticked)

**Size-4:**
- $(3,7,11,15) = --11 \implies$ **PI: $CD$**
- $(9,11,13,15) = 1--1 \implies$ **PI: $AD$**

**EPI selection:**
- $m_2$ only covered by $A'B'C$ $\implies$ Essential
- $m_7$ covered by $CD$ $\implies$ Essential
- $m_9, m_{13}$ covered by $AD$ $\implies$ Essential

$$
f = A'B'C + CD + AD
$$

---

### 3(b) $f(A,B,C,D,E) = \sum m(0, 1, 2, 8, 9, 10, 16, 17, 18, 24, 25, 26)$

- All minterms have $C=0$.
- Forms two size-8 octets:
  - $(0, 1, 8, 9, 16, 17, 24, 25) = --00- \implies$ **$C'D'$**
  - $(0, 2, 8, 10, 16, 18, 24, 26) = --0-0 \implies$ **$C'E'$**
- Both octets are essential and cover all minterms.

$$
f = C'D' + C'E' = C'(D' + E')
$$

---

### 3(c) $f(A,B,C,D,E,F) = \sum m(0, 2, 16, 18, 32, 34, 48, 50, 60, 62)$

- Pair $(60, 62) = 1111-0$ does not combine with others $\implies$ **PI: $ABCDF'$**
- Remaining 8 minterms combine into a size-8 octet:
  - $(0, 2, 16, 18, 32, 34, 48, 50) = --00-0 \implies$ **PI: $C'D'F'$**
- Both PIs are essential.

$$
f = C'D'F' + ABCDF'
$$

---

### 3(d) $f(X_6, X_5, X_4, X_3, X_2, X_1, X_0) = \sum m(0, 1, 64, 65, 126, 127)$

7 variables ($X_6 \dots X_0$).
- Pair $(126, 127) = 111111- \implies$ **PI: $X_6 X_5 X_4 X_3 X_2 X_1$**
- Quad $(0, 1, 64, 65) = -00000- \implies$ **PI: $X_5' X_4' X_3' X_2' X_1'$**
- Both are essential.

$$
f = X_5' X_4' X_3' X_2' X_1' + X_6 X_5 X_4 X_3 X_2 X_1
$$

---

## Summary of Answers

| Question | Minimized Expression | Method |
|:---|:---|:---|
| **1(a)** | $B'E + CE + A'CD' + BCD'$ | 5-var K-map |
| **1(b)** | $E'$ | 5-var K-map |
| **1(c)** | $C'E' + CE$ | 5-var K-map |
| **1(d)** | $CD' + C'E$ | 5-var K-map |
| **2(a)** | $D'F'$ | 6-var K-map |
| **2(b)** | $BF$ | 6-var K-map |
| **2(c)** | $C'E'$ | 6-var K-map |
| **2(d)** | $CD$ | 6-var K-map |
| **3(a)** | $A'B'C + CD + AD$ | Quine–McCluskey |
| **3(b)** | $C'D' + C'E'$ | Quine–McCluskey |
| **3(c)** | $C'D'F' + ABCDF'$ | Quine–McCluskey |
| **3(d)** | $X_5' X_4' X_3' X_2' X_1' + X_6 X_5 X_4 X_3 X_2 X_1$ | Quine–McCluskey |
