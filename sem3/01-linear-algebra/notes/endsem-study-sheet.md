---
tags: [course/la, endsem]
aliases: [LA endsem sheet, LA one stop]
---

# Linear Algebra — endsem study sheet

**ECLA 301A. Monday 23 Nov 2026, Slot C, 2:00–5:00 pm.** This is the sheet to study from. The September paper is the only LA script in the vault; there is no endsem paper in the notes or in the chats.

Syllabus used here is the list that went around the section on 10 Nov (`Endsem_Syllabus_2026-11-10.pdf`): column vectors, Gaussian elimination, inverse, the four subspaces and dimension, linear maps (reflection, rotation, projection), orthogonality, the projection matrix, least squares as projection, systems of equations, eigenvalues, positive semidefinite and positive definite, Gram–Schmidt, eigenvalue decomposition, SVD, PCA, classifiers, optimization, gradient descent, directional derivative.

The topics below follow that list, in the order the lectures build. Gram–Schmidt sits before the symmetric eigenvalue decomposition, because that decomposition needs an orthonormal basis.

**Where each question comes from**

- Topics through the four subspaces: the 7 Sep 2026 mid, written out in full. Photos: `resources/pyqs/`. Question 2 on that paper asks for a permutation and elimination matrices, but the coefficient matrix is not readable on the photograph. The worked example of that type is Practice Set 2, Problem 10, which is the same ask.
- Elimination, least squares, eigenvalues, positive definite, SVD: Gilbert Strang, *Linear Algebra and its Applications*, 4th edition, the PDF in `resources/books/`. Section numbers are on the examples.
- PCA, classifiers, gradient descent: Strang 4e has no chapter on these. The numbers are from Lectures 12–17 and the solved practice sets in `resources/notes/drive-sec-a/`.
- A few extra questions are from the mathematics-department papers MAL 206 (mid 2020, endsem 2020, sessionals and endsem 2022). Those papers also contain proofs, polynomial spaces, integral inner products, minimal polynomials, and a full Numerical Methods and Probability paper. None of that is on the ECLA list, so it is not here.
- The class notebook in Downloads, `LA POST MID SEM (SAUGATA SINHA)`, is the source of the weighted least squares formula, the three projection cases, the line $b=\frac47 t+\frac97$, the $1/(N-1)$ covariance, and the warning about $w=7/3$.

**How to use it.** For each topic, read the picture and the formulas, cover the solution, and redo the worked example on paper. Then do the practice. The check under each practice is only the final answer.

Redraw every matrix. Do not memorise a page number.

---

## The one picture everything else uses

A matrix $A$ with columns $a_1,\ldots,a_n$ mixes those columns:

$$
Ax = x_1 a_1 + x_2 a_2 + \cdots + x_n a_n.
$$

Rows are the equations. Columns are the directions you are allowed to mix. The whole course is five questions about that mix.

```text
Which weights hit b?              solve Ax = b
Which b can be hit at all?        column space
Which weights do nothing?         nullspace
b is off the columns. Closest?    projection = least squares
Which directions only stretch?    eigenvectors, or singular vectors
```

```mermaid
flowchart TD
  start["Ax = b"] --> piv{"A pivot in every column?"}
  piv -->|"square, and yes"| one["Exactly one x"]
  piv -->|"a pivot is missing"| row{"A zero row on the right is 0 = d with d not 0?"}
  row -->|yes| none["No solution"]
  row -->|no| many["Infinitely many: one particular x plus the nullspace"]
```

Real linear systems have no solution, one solution, or infinitely many. Two different solutions force the whole line between them to be solutions too.

---

## 1. Column vectors and $Ax=b$

### What is going on

A vector in this course is an ordered list, drawn as an arrow. A data point with features “hours, marks, score” is one arrow in $\mathbb{R}^3$. Several points side by side are a data matrix. The number of features and the number of observations are different numbers: $m$ rows is the length of one column, $n$ columns is how many directions you mix.

Two equations in two unknowns are two lines. The solution is the crossing point. The same fact in columns: find weights so the weighted columns land on $b$.

```text
column picture                    row picture

      a2                          line 2
     /                           /
    / b                         /  solution
   /                           /
  a1                          line 1
```

$b$ is reachable exactly when it lies in the column space. The solution set of $Ax=b$ with $b\neq 0$ is a shifted copy of the nullspace. That flat does not contain $0$, so it is not a subspace. The name for the shifted flat is affine.

### Formulas

$$
A\in\mathbb{R}^{m\times n},\quad x\in\mathbb{R}^n,\quad b\in\mathbb{R}^m.
$$

$$
(AB)^\mathsf{T}=B^\mathsf{T}A^\mathsf{T}.
$$

$A^\mathsf{T}A$ and $AA^\mathsf{T}$ are always symmetric. Matrix multiplication is associative and not commutative.

A set is a subspace when it contains $0$ and is closed under addition and scaling. A span is always a subspace. Vectors are linearly independent when $Ac=0$ forces $c=0$. A basis is an independent spanning set. Dimension is the number of vectors in any basis.

Difference of two profiles: $\Delta x=x_{\text{after}}-x_{\text{before}}$. Midpoint: $\tfrac12 x_{\text{before}}+\tfrac12 x_{\text{after}}$.

### Solved — Strang, preface and §1.2

The columns $v=(1,2,3)$ and $w=(1,3,4)$ fill a plane through the origin in $\mathbb{R}^3$. Decide whether $b=(2,5,7)$ is on that plane, and find the weights if it is.

$$
c\begin{bmatrix}1\\2\\3\end{bmatrix}+d\begin{bmatrix}1\\3\\4\end{bmatrix}=\begin{bmatrix}2\\5\\7\end{bmatrix}.
$$

Row by row: $c+d=2$, $2c+3d=5$, $3c+4d=7$.

From the first, $c=2-d$. The second becomes $2(2-d)+3d=5$, so $4+d=5$ and $d=1$, hence $c=1$. The third checks: $3(1)+4(1)=7$.

So $b=1\cdot v+1\cdot w$. It is on the plane. The weights are not unique in a larger problem once a third column sits in the same plane; here two independent columns in $\mathbb{R}^3$ give a unique pair $(c,d)$ whenever $b$ is on the plane, and no pair when it is not.

### Practice

**1.** Four observations are stored as columns. Build $X$, state its shape, and compute the mean column.

$$
x^{(1)}=\begin{bmatrix}2\\1\end{bmatrix},\;
x^{(2)}=\begin{bmatrix}4\\3\end{bmatrix},\;
x^{(3)}=\begin{bmatrix}6\\5\end{bmatrix},\;
x^{(4)}=\begin{bmatrix}8\\7\end{bmatrix}.
$$

**2.** Show that one of these feature columns is redundant, and find a nonzero $c$ with $[f_1\;f_2\;f_3]c=0$.

$$
f_1=\begin{bmatrix}1\\2\\0\\1\end{bmatrix},\;
f_2=\begin{bmatrix}0\\1\\1\\2\end{bmatrix},\;
f_3=\begin{bmatrix}2\\3\\-1\\0\end{bmatrix}.
$$

**Check.**

1. $X=\begin{bmatrix}2&4&6&8\\1&3&5&7\end{bmatrix}\in\mathbb{R}^{2\times 4}$. Mean $\begin{bmatrix}5\\4\end{bmatrix}$.
2. $f_3=2f_1-f_2$, so $c=\begin{bmatrix}2\\-1\\-1\end{bmatrix}$.

---

## 2. Gaussian elimination, $E$, $LU$, and a row swap

### What is going on

Elimination clears the entries under each pivot, left to right, top to bottom. Then you solve from the bottom up. That upward pass is back-substitution.

The multiplier that clears row $i$ using pivot row $k$ is

$$
m_{ik}=\frac{a_{ik}}{a_{kk}},\qquad R_i\leftarrow R_i-m_{ik}R_k.
$$

A pivot is not required to be $1$. A pivot is required to be nonzero, because you divide by it.

```text
proposed pivot is 0, and something nonzero sits below  →  swap rows
proposed pivot is 0, and everything below is 0         →  no pivot in this column
a finished row [0 0 … 0 | 0]                           →  redundant equation
a finished row [0 0 … 0 | d] with d ≠ 0                →  no solution
```

Each row operation is left-multiplication by an elementary matrix $E$, built by doing that same operation to $I$. The last operation sits on the left:

$$
E_{\text{last}}\cdots E_{\text{first}}A=U.
$$

With no swaps, $A=LU$. The matrix $L$ is lower triangular with $1$s on the diagonal, and it stores the multipliers themselves, not the minus signs. With a swap, permute first:

$$
PA=LU,\qquad P^{-1}=P^\mathsf{T}.
$$

Forward elimination changes $Ax=b$ into $Ux=c$. The unknown $x$ is the same unknown. If $E$ is the product of the elimination matrices, then $E(Ax)=Eb$, so you must apply $E$ to $b$ as well. Keeping $b$ as an extra column makes that automatic.

### Solved — Strang §1.3

Solve

$$
\begin{aligned}
2u+v+w&=5\\
4u-6v&=-2\\
-2u+7v+2w&=9.
\end{aligned}
$$

Augmented matrix, then the two multipliers from the first pivot $2$:

$$
\begin{bmatrix}2&1&1&5\\4&-6&0&-2\\-2&7&2&9\end{bmatrix}
\xrightarrow{R_2-2R_1,\; R_3-(-1)R_1}
\begin{bmatrix}2&1&1&5\\0&-8&-2&-12\\0&8&3&14\end{bmatrix}.
$$

Second pivot $-8$. Multiplier $8/(-8)=-1$, so add the second row to the third:

$$
\begin{bmatrix}2&1&1&5\\0&-8&-2&-12\\0&0&1&2\end{bmatrix}.
$$

Pivots $2,-8,1$. Back-substitution: $w=2$. Then $-8v-2(2)=-12$, so $-8v=-8$ and $v=1$. Then $2u+1+2=5$, so $u=1$.

$$
\begin{bmatrix}u\\v\\w\end{bmatrix}=\begin{bmatrix}1\\1\\2\end{bmatrix}.
$$

The multipliers go into $L$ as they were, before the minus sign of the row operation:

$$
L=\begin{bmatrix}1&0&0\\2&1&0\\-1&-1&1\end{bmatrix},\qquad
U=\begin{bmatrix}2&1&1\\0&-8&-2\\0&0&1\end{bmatrix},\qquad A=LU.
$$

The elimination matrices have the negatives of those multipliers. For the first stage,

$$
E_{21}=\begin{bmatrix}1&0&0\\-2&1&0\\0&0&1\end{bmatrix},\qquad
E_{31}=\begin{bmatrix}1&0&0\\0&1&0\\1&0&1\end{bmatrix},\qquad
E_{32}=\begin{bmatrix}1&0&0\\0&1&0\\0&1&1\end{bmatrix}.
$$

$E_{31}$ has $+1$ in position $(3,1)$ because the multiplier was $-1$, and the row operation subtracts that multiplier.

### Solved — same ask as mid Q2

Mid Q2 says: elimination cannot start with $a_{11}$ as the first pivot; build $P$; build the elimination matrices that take $PA$ to $U$; if $T=E_{32}E_{31}P$, verify $TA=U$ and compute $Tb$; solve for $\theta$. The photograph does not show that $A$. This is the same question, with the matrix from Practice Set 2, Problem 10.

$$
A=\begin{bmatrix}0&2&1\\1&1&1\\2&3&0\end{bmatrix},\qquad
b=\begin{bmatrix}0\\2\\-1\end{bmatrix}.
$$

$a_{11}=0$ and $a_{21}=1\neq 0$, so swap rows 1 and 2.

$$
P=\begin{bmatrix}0&1&0\\1&0&0\\0&0&1\end{bmatrix},\qquad
PA=\begin{bmatrix}1&1&1\\0&2&1\\2&3&0\end{bmatrix},\qquad
Pb=\begin{bmatrix}2\\0\\-1\end{bmatrix}.
$$

Multiplier under the first pivot: $2/1=2$.

$$
E_{31}=\begin{bmatrix}1&0&0\\0&1&0\\-2&0&1\end{bmatrix},\qquad
E_{31}PA=\begin{bmatrix}1&1&1\\0&2&1\\0&1&-2\end{bmatrix},\qquad
E_{31}Pb=\begin{bmatrix}2\\0\\-5\end{bmatrix}.
$$

Multiplier under the second pivot: $1/2$.

$$
E_{32}=\begin{bmatrix}1&0&0\\0&1&0\\0&-1/2&1\end{bmatrix},\qquad
U=\begin{bmatrix}1&1&1\\0&2&1\\0&0&-5/2\end{bmatrix},\qquad
c=\begin{bmatrix}2\\0\\-5\end{bmatrix}.
$$

There was no $E_{21}$, because after the swap the $(2,1)$ entry was already $0$. That is why the paper’s product is $E_{32}E_{31}P$ and not a longer product.

$$
T=E_{32}E_{31}P=\begin{bmatrix}0&1&0\\1&0&0\\-1/2&-2&1\end{bmatrix}.
$$

Direct multiplication gives $TA=U$ and $Tb=c$. Back-substitution: $(-5/2)\theta_3=-5$, so $\theta_3=2$. Then $2\theta_2+\theta_3=0$, so $\theta_2=-1$. Then $\theta_1+\theta_2+\theta_3=2$, so $\theta_1=1$.

$$
\theta=\begin{bmatrix}1\\-1\\2\end{bmatrix}.
$$

### Practice

**1.** The first proposed pivot is zero. Exchange, eliminate, and solve. (Practice Set 2, Problem 5. The formula sheet’s target answer is this vector.)

$$
\begin{bmatrix}0&1&2\\1&1&1\\2&1&3\end{bmatrix}
\begin{bmatrix}\theta_1\\\theta_2\\\theta_3\end{bmatrix}
=\begin{bmatrix}1\\2\\6\end{bmatrix}.
$$

**2.** Strang §1.3, the breakdown. For the system above, say what fails if the first equation is replaced by $0\cdot u+v+w=5$ and every entry under that new pivot is also zero. Do not compute a new inverse. Name the two possible endings.

**Check.**

1. After swapping rows 1 and 2, the triangular system is $x_1+x_2+x_3=2$, $x_2+2x_3=1$, $3x_3=3$. So $\theta=\begin{bmatrix}2\\-1\\1\end{bmatrix}$.
2. A whole column with no pivot. The zero row is either $0=0$ (free variable, infinitely many solutions) or $0=d$ with $d\neq 0$ (no solution).

### More practice — inconsistent system, Practice Set 2, Problem 7

$$
\begin{bmatrix}1&2&-1\\2&4&-2\\0&1&1\end{bmatrix}
\begin{bmatrix}\theta_1\\\theta_2\\\theta_3\end{bmatrix}
=\begin{bmatrix}3\\7\\2\end{bmatrix}.
$$

Decide whether there is an exact solution. One elimination step is enough.

**Check.** The second row of the coefficient matrix is twice the first, but $7\neq 2\cdot 3$. Row 2 minus twice row 1 is $\begin{bmatrix}0&0&0&1\end{bmatrix}$, so $0=1$. No solution.

---

## 3. The inverse

### What is going on

$A^{-1}$ exists only for a square matrix, and only when elimination finds $n$ pivots. Then every $b$ has exactly one $x$, and $x=A^{-1}b$.

One system $Ax=b$ should be eliminated once. Building the inverse is the long way: it solves $n$ systems, one for each column of $I$.

Gauss–Jordan is that long way written as one augmented matrix:

$$
[A\mid I]\longrightarrow[I\mid A^{-1}].
$$

The same row operations that turn $A$ into $I$ turn $I$ into $A^{-1}$. If $A=LU$, those operations are $U^{-1}L^{-1}$, which is $A^{-1}$. A missing pivot on the left means there is no inverse. Stop.

### Formulas

$$
\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1}
=\frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}
\quad\text{when }ad-bc\neq 0.
$$

$$
(AB)^{-1}=B^{-1}A^{-1},\qquad (A^\mathsf{T})^{-1}=(A^{-1})^\mathsf{T},\qquad A^{-1}A=I.
$$

These are the same fact, said five ways. For square $A$:

| Fact | Equivalent |
|---|---|
| $A^{-1}$ exists | $n$ pivots |
| | $\operatorname{rank}(A)=n$ |
| | $N(A)=\{0\}$ |
| | $Ax=b$ has one solution for every $b$ |
| | $0$ is not an eigenvalue |

If $Ax=0$ for some $x\neq 0$, then $A$ is singular.

### Solved — mid Q1, 7 Sep 2026

$$
A=\begin{bmatrix}2&1&0\\1&2&1\\0&1&2\end{bmatrix}.
$$

**(a) Gauss–Jordan.**

$$
\begin{bmatrix}
2&1&0&1&0&0\\
1&2&1&0&1&0\\
0&1&2&0&0&1
\end{bmatrix}
\xrightarrow{R_2-\tfrac12 R_1}
\begin{bmatrix}
2&1&0&1&0&0\\
0&3/2&1&-1/2&1&0\\
0&1&2&0&0&1
\end{bmatrix}.
$$

Multiplier $1/(3/2)=2/3$:

$$
\xrightarrow{R_3-\tfrac23 R_2}
\begin{bmatrix}
2&1&0&1&0&0\\
0&3/2&1&-1/2&1&0\\
0&0&4/3&1/3&-2/3&1
\end{bmatrix}.
$$

Pivots $2$, $3/2$, $4/3$. Their product is $4$, which is $\det(A)$. Now clear upward. The $(2,3)$ entry is $1$ and the pivot is $4/3$, so the multiplier is $3/4$:

$$
R_2\leftarrow R_2-\tfrac34 R_3
$$

gives second row $\begin{bmatrix}0&3/2&0&-3/4&3/2&-3/4\end{bmatrix}$. The first row has a $0$ already in column 3. Then $R_1\leftarrow R_1-\tfrac23 R_2$:

$$
\begin{bmatrix}
2&0&0&3/2&-1&1/2\\
0&3/2&0&-3/4&3/2&-3/4\\
0&0&4/3&1/3&-2/3&1
\end{bmatrix}.
$$

Divide by the pivots:

$$
A^{-1}=\begin{bmatrix}
3/4&-1/2&1/4\\
-1/2&1&-1/2\\
1/4&-1/2&3/4
\end{bmatrix}.
$$

Check the first column of $AA^{-1}$: $2(3/4)+1(-1/2)+0(1/4)=1$, and the other two entries of that column are $0$. The pattern continues for the other columns.

**(b) Why this is $A^{-1}$, using $A=LU$.** The multipliers were $1/2$ under the first pivot and $2/3$ under the second, and the $(3,1)$ multiplier was $0$. So

$$
L=\begin{bmatrix}1&0&0\\1/2&1&0\\0&2/3&1\end{bmatrix},\qquad
U=\begin{bmatrix}2&1&0\\0&3/2&1\\0&0&4/3\end{bmatrix},
$$

and $A=LU$. Gauss–Jordan does not stop at $U$. The upward steps and the divisions by the pivots multiply by $U^{-1}$. The whole product of elementary matrices is therefore $U^{-1}L^{-1}=(LU)^{-1}=A^{-1}$. On the paper, those matrices never need to be written separately: they are applied to $I$ in the right half, and the right half becomes the inverse.

### Practice

**1.** Strang §1.6 and Practice Set 2, Problem 11. Compute the inverse, then recover $X$ from $Y=AX$.

$$
A=\begin{bmatrix}1&2\\3&5\end{bmatrix},\qquad
X=\begin{bmatrix}1&0&2\\2&-1&1\end{bmatrix}.
$$

**2.** Decide, without a full inverse, whether this matrix is invertible, and give one nonzero vector in the nullspace if it is not.

$$
\begin{bmatrix}2&4\\1&2\end{bmatrix}.
$$

**Check.**

1. $A^{-1}=\begin{bmatrix}-5&2\\3&-1\end{bmatrix}$. Then $Y=AX=\begin{bmatrix}5&-2&4\\13&-5&11\end{bmatrix}$, and $X=A^{-1}Y$.
2. $\det=0$. The second row is half the first. $A\begin{bmatrix}2\\-1\end{bmatrix}=0$.

---

## 4. Four subspaces, rank, dimension, complete solution

### The words, in the order the lectures build them

Everything below is one ladder. Each word is the previous word with one extra demand.

```text
linear combination  →  span  →  subspace
        →  independent  →  basis  →  dimension
                →  column space  →  rank
                        →  the four subspaces
```

**Linear combination.** Given vectors $v_1,\ldots,v_k$ and scalars $c_1,\ldots,c_k$,

$$
c_1 v_1+\cdots+c_k v_k
$$

is one linear combination. No products of vectors, no squares. Only scale, then add.

**Span.** The span is every combination you can make:

$$
\operatorname{span}\{v_1,\ldots,v_k\}=\{c_1 v_1+\cdots+c_k v_k:c_i\in\mathbb{R}\}.
$$

Span means “which vectors can I reach?”

- $\operatorname{span}\{v\}$ for $v\neq 0$ is the line through $0$ and $v$.
- Two vectors that are not multiples span a plane through $0$.
- Three independent vectors in $\mathbb{R}^3$ span all of $\mathbb{R}^3$.

Lecture 10’s three vectors:

$$
v_1=\begin{bmatrix}1\\0\\1\end{bmatrix},\;
v_2=\begin{bmatrix}0\\1\\1\end{bmatrix},\;
v_3=\begin{bmatrix}1\\1\\2\end{bmatrix}.
$$

$v_3=v_1+v_2$, so

$$
c_1 v_1+c_2 v_2+c_3 v_3=(c_1+c_3)v_1+(c_2+c_3)v_2.
$$

Anything $v_3$ can reach, $v_1$ and $v_2$ could already reach. $\operatorname{span}\{v_1,v_2,v_3\}=\operatorname{span}\{v_1,v_2\}$, a plane in $\mathbb{R}^3$. The third vector added no new direction.

A span is automatically a subspace: a combination of combinations is still a combination, and the zero combination gives $0$.

**Subspace.** A nonempty subset $U$ of $\mathbb{R}^n$ is a subspace when the arithmetic stays inside $U$. The test from Lecture 9 has three checks:

1. $0\in U$.
2. $u,v\in U$ implies $u+v\in U$.
3. $u\in U$ and $c\in\mathbb{R}$ imply $cu\in U$.

One check that covers 2 and 3: $u,v\in U$ implies $\alpha u+\beta v\in U$.

In $\mathbb{R}^3$ the subspaces are only: the origin, a line through the origin, a plane through the origin, and all of $\mathbb{R}^3$. The words “through the origin” are part of the definition.

Two sets that fail:

- The line $x+y=1$ does not contain $(0,0)$. It is a shifted copy of a subspace. The name is affine. It is not a subspace.
- The first quadrant, $x\ge 0$, $y\ge 0$, contains $(1,0)$ but not $-(1,0)$. Closed under addition, not under scaling by $-1$.

$N(A)=\{x:Ax=0\}$ always passes the three checks, because $A0=0$, $A(u+v)=Au+Av$, and $A(cu)=c\,Au$. The solution set of $Ax=b$ with $b\neq 0$ does not contain $0$. It is $x_p+N(A)$, an affine flat, not a subspace.

**Linear independence.** $v_1,\ldots,v_k$ are linearly dependent when some combination gives zero with not all coefficients zero:

$$
c_1 v_1+\cdots+c_k v_k=0,\qquad \text{some }c_i\neq 0.
$$

They are linearly independent when the only combination that gives zero is the zero combination: every $c_i=0$.

Dependent means redundant. Independent means each vector adds a new direction.

Three tests that need no elimination:

- Two nonzero vectors are dependent exactly when one is a scalar multiple of the other.
- A set that contains $0$ is dependent, because $1\cdot 0+0\cdot v_2+\cdots=0$.
- More than $n$ vectors in $\mathbb{R}^n$ are dependent. Eight columns in $\mathbb{R}^6$ cannot be independent. This is September question 5(c).

The computation, when the test above does not finish it: put the vectors in the columns of $A$. Then $c_1 v_1+\cdots+c_k v_k=0$ is exactly $Ac=0$. The columns are independent exactly when the only solution is $c=0$. Independence is the homogeneous system you already know how to solve.

**Basis.** A basis of a space $V$ is a set that does both jobs:

1. it spans $V$;
2. it is linearly independent.

Enough vectors to reach everything, and no vector you could have thrown away. $\{v_1,v_2\}$ above is a basis of the plane. $\{v_1,v_2,v_3\}$ spans the same plane but is not a basis, because $v_3$ is redundant. $\{v_1\}$ is independent but does not span the plane.

Coordinates in a basis are unique. If $x=c_1 b_1+\cdots+c_r b_r$ and also $x=d_1 b_1+\cdots+d_r b_r$, subtract. Independence forces $c_i=d_i$. The vector did not change. Only the coordinate language changed.

The standard basis of $\mathbb{R}^2$ is $e_1=(1,0)$, $e_2=(0,1)$, so $(5,3)=5e_1+3e_2$. In the basis $b_1=(1,1)$, $b_2=(1,-1)$ the same vector is $4b_1+1b_2$, because $4+1=5$ and $4-1=3$.

**Dimension.** $\dim V$ is the number of vectors in any basis of $V$. Every basis of the same space has the same number of vectors, even when the vectors look different.

$$
\dim\mathbb{R}^n=n.
$$

A line through the origin has dimension $1$. A plane through the origin has dimension $2$. The ambient space and the subspace are different numbers: a plane of sensor readings can sit inside $\mathbb{R}^5$ and still have dimension $2$. “Lives in $\mathbb{R}^5$” is not “has dimension $5$.”

**Column space.** For $A$ with columns $a_1,\ldots,a_n$,

$$
C(A)=\operatorname{span}\{a_1,\ldots,a_n\}=\{Ax:x\in\mathbb{R}^n\}.
$$

$Ax=b$ has a solution exactly when $b$ is in the column space. That is the whole solvability test, said without matrices: $b$ has to be a combination of the columns.

**Rank.** Rank is the dimension of the column space:

$$
\operatorname{rank}(A)=\dim C(A).
$$

It equals the number of independent columns, which equals the number of pivots after elimination. For an $m\times n$ matrix,

$$
0\le \operatorname{rank}(A)\le \min(m,n).
$$

You cannot have more than $n$ independent columns, and you cannot have more than $m$ independent directions inside $\mathbb{R}^m$. A $7\times 4$ matrix has rank at most $4$. A $3\times 8$ matrix has rank at most $3$, so its eight columns are dependent.

Row rank equals column rank. The nonzero rows of $U$ and the pivot columns are two bases of two different spaces, and those bases have the same length. That common length is $r$.

Elimination is allowed to find the pivot positions because a reversible row operation preserves which columns are dependent. If $c_1 a_1+\cdots+c_n a_n=0$, the same $c$ kills the new columns. The geometry of the columns moves. The dependence relations do not. So you read positions from $U$, and you copy the vectors from the original $A$.

Full rank means $\operatorname{rank}(A)=\min(m,n)$.

| Phrase | Meaning | Invertible? |
|---|---|---|
| Full column rank, $r=n$ | columns independent, $N(A)=\{0\}$ | only if also square |
| Full row rank, $r=m$ | columns span $\mathbb{R}^m$, the map is onto | only if also square |
| Square and $r=n$ | both of the above | yes |
| Rank deficient, $r<\min(m,n)$ | a pivot is missing | no |

A $7\times 4$ matrix of rank $4$ is full column rank and has no two-sided inverse. Full rank is not a synonym of invertible.

Before eliminating, look for an obvious column relation. If column 3 is column 1 plus column 2, and the first two columns are not multiples, the rank is $2$ and you are done.

### The four subspaces

$A$ is $m\times n$ of rank $r$.

```text
                 input  R^n                         output  R^m

                 row space C(A^T)                  column space C(A)
                 dimension r                        dimension r
                 mixes of the rows                  mixes of the columns
                 A sends this onto the              every Ax lives here
                 column space, one-to-one

                 nullspace N(A)                     left nullspace N(A^T)
                 dimension n − r                    dimension m − r
                 Ax = 0                             A^T y = 0, also written y^T A = 0
                 perpendicular to the row space     perpendicular to the column space
```

Two names for the same sets, because a linear map $T(x)=Ax$ has

$$
\operatorname{image}(T)=C(A),\qquad \operatorname{kernel}(T)=N(A).
$$

The image is everything that comes out. The kernel is everything that is sent to $0$.

**Pivot variable and free variable.** After elimination, a column with a pivot owns a pivot variable. The equation solves for it. A column with no pivot owns a free variable. Nothing solves for it, so you may assign it. There are $r$ pivot variables and $n-r$ free variables.

**How to write a basis of each room.**

1. Column space, in $\mathbb{R}^m$. Eliminate. The pivot columns of $U$ tell you the positions. The basis vectors are those columns of the original $A$, not the columns of $U$.
2. Row space, in $\mathbb{R}^n$. A basis is the nonzero rows of $U$, or of the reduced form $R$. Those rows already live in $\mathbb{R}^n$.
3. Nullspace, in $\mathbb{R}^n$. One special solution per free variable. Set that free variable to $1$, the other free variables to $0$, and solve for the pivot variables. From a reduced row $x_{\text{pivot}}+\cdots=0$, the pivot variable equals minus the free terms. Keep the minus signs. $N(A)$ is the span of those specials, not “the free variables $(s,t)$” written without the pivot entries.
4. Left nullspace, in $\mathbb{R}^m$. Solve $A^\mathsf{T}y=0$. On the elimination, each zero row was produced by a combination of the original rows. Those combination weights are a left-null vector. There are $m-r$ independent ones.

Rank–nullity, including the version that is only a count:

$$
\operatorname{rank}(A)+\dim N(A)=n, \qquad \operatorname{rank}(A)+\dim N(A^\mathsf{T})=m.
$$

If the question is only “how many independent solutions does $Ax=0$ have?”, answer $n-r$. Do not build the vectors unless they ask for a basis.

**Complete solution**, once the system is consistent:

$$
x=x_p+x_n,\qquad Ax_p=b,\qquad Ax_n=0.
$$

$x_n$ runs through the whole nullspace, which is every combination of the special solutions. A convenient $x_p$ sets every free variable to $0$ and reads the pivot variables off the reduced right-hand side. That choice is not the only particular solution. Any other one is this $x_p$ plus some nullspace vector. If a row says $0=d$ with $d\neq 0$, there is no $x_p$. Stop.

The decision, in the order you should ask it:

1. Is the system consistent? A zero row must have a zero on the right.
2. Are there free variables?
3. No free variables and consistent: one solution. Free variables and consistent: infinitely many, $x_p$ plus the nullspace. Inconsistent: none.

### Solved — all four rooms of one matrix

$$
A=\begin{bmatrix}1&2&3\\2&4&6\\1&1&1\end{bmatrix}.
$$

The second row is twice the first, so the rows are dependent before any pivot arithmetic. That will become the left nullspace. The columns still need a count.

**Step 1. Eliminate, and name the pivots.**

$$
\begin{bmatrix}1&2&3\\2&4&6\\1&1&1\end{bmatrix}
\xrightarrow{R_2-2R_1,\; R_3-R_1}
\begin{bmatrix}1&2&3\\0&0&0\\0&-1&-2\end{bmatrix}
\xrightarrow{\text{swap rows 2 and 3}}
\begin{bmatrix}1&2&3\\0&-1&-2\\0&0&0\end{bmatrix}
\xrightarrow{R_2\leftarrow -R_2,\; R_1\leftarrow R_1-2R_2}
\begin{bmatrix}1&0&-1\\0&1&2\\0&0&0\end{bmatrix}.
$$

Two pivots, in columns 1 and 2. So $r=2$. Column 3 has no pivot, so $x_3$ is free. $x_1$ and $x_2$ are pivot variables. $\dim N(A)=3-2=1$ and $\dim N(A^\mathsf{T})=3-2=1$.

**Step 2. Column space.** Pivot positions 1 and 2. Copy those columns from the original $A$, not from the reduced matrix. The reduced first column is $(1,0,0)$, which is not a column of $A$.

$$
C(A)=\operatorname{span}\left\{
\begin{bmatrix}1\\2\\1\end{bmatrix},
\begin{bmatrix}2\\4\\1\end{bmatrix}
\right\}.
$$

Those two are independent: neither is a multiple of the other, and we already have two pivots. They are a basis. The third column is in their span. The nullspace vector below says how: $a_3=-a_1+2a_2$, because

$$
1\cdot a_1+(-2)\cdot a_2+1\cdot a_3=0.
$$

Check: $-(1,2,1)+2(2,4,1)=(3,6,1)$.

**Step 3. Row space.** Nonzero rows of the reduced matrix:

$$
C(A^\mathsf{T})=\operatorname{span}\left\{
\begin{bmatrix}1\\0\\-1\end{bmatrix},
\begin{bmatrix}0\\1\\2\end{bmatrix}
\right\}.
$$

Dimension $2$, same as the rank. The original second row is $2$ times the first, so it is not needed in a basis. The first and third original rows, $(1,2,3)$ and $(1,1,1)$, are another basis of the same plane.

**Step 4. Nullspace.** Reduced equations, right-hand side $0$:

$$
x_1-x_3=0,\qquad x_2+2x_3=0.
$$

Set the one free variable $x_3=1$. Then $x_1=1$ and $x_2=-2$.

$$
N(A)=\operatorname{span}\left\{\begin{bmatrix}1\\-2\\1\end{bmatrix}\right\}.
$$

This vector is perpendicular to both row-space basis vectors: $1+0-1=0$ and $0-2+2=0$. That is the rule $N(A)\perp C(A^\mathsf{T})$, checked rather than assumed.

**Step 5. Left nullspace.** The elimination itself produced the relation. Row 2 of $A$ minus twice row 1 is the zero row, and row 3 was not part of that relation. The weights are $y=(-2,1,0)$:

$$
-2\begin{bmatrix}1&2&3\end{bmatrix}
+\begin{bmatrix}2&4&6\end{bmatrix}
=\begin{bmatrix}0&0&0\end{bmatrix}.
$$

$$
N(A^\mathsf{T})=\operatorname{span}\left\{\begin{bmatrix}-2\\1\\0\end{bmatrix}\right\}.
$$

It is perpendicular to both column-basis vectors: $-2+2+0=0$ and $-4+4+0=0$. So $N(A^\mathsf{T})\perp C(A)$.

**Step 6. Say what the map does.** $A$ is $3\times 3$ of rank $2$. $N(A)\neq\{0\}$, so it is not one-to-one and not invertible. $C(A)$ is a plane, not all of $\mathbb{R}^3$, so it is not onto. Rank–nullity: $2+1=3$.

### Maps, one-to-one, onto

$T(x)=Ax$ is linear: $T(0)=0$, and $T(u+v)=T(u)+T(v)$, $T(cu)=c\,T(u)$. A shift $Ax+b$ with $b\neq 0$ sends $0$ to $b$, so it is not linear.

The $j$th column of $A$ is $T(e_j)$. One-to-one means different inputs give different outputs, which is exactly $N(A)=\{0\}$. Onto $\mathbb{R}^m$ means every target is hit, which is exactly $C(A)=\mathbb{R}^m$.

| Shape, full rank | One-to-one | Onto |
|---|---|---|
| Tall $m>n$, $r=n$ | yes | no |
| Wide $m<n$, $r=m$ | no | yes |
| Square $r=n$ | yes | yes |

A square matrix is one-to-one, onto, and invertible together, or not at all. A rectangular matrix cannot be both one-to-one and onto.

### Solved — mid Q3

A noiseless model with four parameters satisfies $\Phi\theta=y$.

$$
\Phi=\begin{bmatrix}1&0&1&2\\0&1&1&1\\1&1&2&3\end{bmatrix},\qquad
y=\begin{bmatrix}4\\1\\5\end{bmatrix}.
$$

**(a) Dependency, pivots, free variables, without a long elimination.**

In the words above: column 3 is in $\operatorname{span}\{\text{column 1},\text{column 2}\}$, and so is column 4. A vector in the span of the others is not part of a basis. Columns 1 and 2 are independent because neither is a multiple of the other, so they are a basis of the column space and the rank is $2$. The other two columns have no pivot. Their variables are free.

Column 3 is column 1 plus column 2. Column 4 is $2\cdot$(column 1) plus column 2.

The third row of $\Phi$ is the sum of the first two, and $5=4+1$, so the system is consistent. That check is the whole consistency test.

**(b) One particular solution.** Set the free variables to $0$. The first two rows say $\theta_1=4$ and $\theta_2=1$. The third row checks: $4+1=5$.

$$
\theta_p=\begin{bmatrix}4\\1\\0\\0\end{bmatrix}.
$$

**(c) Basis of $N(\Phi)$, and the full family.**

$\theta_3=1$, $\theta_4=0$ forces $\theta_1=-1$, $\theta_2=-1$, because column 3 must be cancelled by columns 1 and 2.

$\theta_4=1$, $\theta_3=0$ forces $\theta_1=-2$, $\theta_2=-1$.

$$
N(\Phi)=\operatorname{span}\left\{
\begin{bmatrix}-1\\-1\\1\\0\end{bmatrix},
\begin{bmatrix}-2\\-1\\0\\1\end{bmatrix}
\right\}.
$$

$$
\theta=\begin{bmatrix}4\\1\\0\\0\end{bmatrix}
+s\begin{bmatrix}-1\\-1\\1\\0\end{bmatrix}
+t\begin{bmatrix}-2\\-1\\0\\1\end{bmatrix}
=\begin{bmatrix}4-s-2t\\1-s-t\\s\\t\end{bmatrix}.
$$

Rank–nullity: $r=2$, $n=4$, nullity $2$.

**(d)** $\phi_{\text{new}}^\mathsf{T}=\begin{bmatrix}0&0&1&1\end{bmatrix}$. Two exact fits that predict different values on this new input.

$\theta_p$ predicts $\phi_{\text{new}}\cdot\theta_p=0$.

$$
\theta_p+\begin{bmatrix}-1\\-1\\1\\0\end{bmatrix}=\begin{bmatrix}3\\0\\1\\0\end{bmatrix}
$$

predicts $0+0+1+0=1$. Both give $\Phi\theta=y$, because the added vector is in the nullspace. They disagree on the new input because

$$
\phi_{\text{new}}\cdot\begin{bmatrix}-1\\-1\\1\\0\end{bmatrix}=1\neq 0.
$$

The new feature vector is not perpendicular to the nullspace, so sliding along a null direction changes the prediction. Exact fit on the observed rows does not determine the prediction on a new row when the columns are redundant.

### Solved — mid Q4, without multiplying

$$
A=\begin{bmatrix}2&4\\8&10\\4&14\end{bmatrix}
\begin{bmatrix}6&0&6\\2&2&4\end{bmatrix}.
$$

Call the factors $B$ ($3\times 2$) and $C$ ($2\times 3$), so $A=BC$ is $3\times 3$. Do not form the nine entries.

Columns of $B$: $\begin{bmatrix}2\\8\\4\end{bmatrix}$ and $\begin{bmatrix}4\\10\\14\end{bmatrix}$. Twice the first is $\begin{bmatrix}4\\16\\8\end{bmatrix}$, which is not the second. So $\operatorname{rank}(B)=2$.

Rows of $C$: $\begin{bmatrix}6&0&6\end{bmatrix}$ and $\begin{bmatrix}2&2&4\end{bmatrix}$. The second is not a multiple of the first. So $\operatorname{rank}(C)=2$. A $2\times 3$ rank-$2$ matrix is onto $\mathbb{R}^2$.

Every column of $BC$ is $B$ times a column of $C$, so it lies in $C(B)$. And because $C$ is onto $\mathbb{R}^2$, both columns of $B$ themselves appear as columns of $BC$ after the right weights. Therefore

$$
C(A)=C(B)=\operatorname{span}\left\{
\begin{bmatrix}2\\8\\4\end{bmatrix},
\begin{bmatrix}4\\10\\14\end{bmatrix}
\right\}.
$$

That pair is a basis. Each row of $BC$ is a combination of the rows of $C$, and $B$ has full column rank, so the row space does not shrink:

$$
C(A^\mathsf{T})=C(C^\mathsf{T})=\operatorname{span}\left\{
\begin{bmatrix}6\\0\\6\end{bmatrix},
\begin{bmatrix}2\\2\\4\end{bmatrix}
\right\}.
$$

$$
\dim C(A)=\dim C(A^\mathsf{T})=2.
$$

$A$ is $3\times 3$ of rank $2$, so it is not invertible. A square matrix needs rank equal to its side.

### Solved — free variables, MAL 206 mid 2020

The same system is question 1 of the Winter 2022 first sessional. Three equations, five unknowns. This is the elimination the September paper did not make you carry out, because there the dependencies were visible by eye.

$$
\begin{aligned}
x_1-3x_2+2x_3-x_4+2x_5&=2\\
3x_1-9x_2+7x_3-x_4+3x_5&=7\\
2x_1-6x_2+7x_3+4x_4-5x_5&=7.
\end{aligned}
$$

$$
\begin{bmatrix}
1&-3&2&-1&2&2\\
3&-9&7&-1&3&7\\
2&-6&7&4&-5&7
\end{bmatrix}
\xrightarrow{R_2-3R_1,\; R_3-2R_1}
\begin{bmatrix}
1&-3&2&-1&2&2\\
0&0&1&2&-3&1\\
0&0&3&6&-9&3
\end{bmatrix}
\xrightarrow{R_3-3R_2}
\begin{bmatrix}
1&-3&2&-1&2&2\\
0&0&1&2&-3&1\\
0&0&0&0&0&0
\end{bmatrix}.
$$

The last row is $0=0$, so the system is consistent. Clear the $2$ above the second pivot:

$$
\begin{bmatrix}
1&-3&0&-5&8&0\\
0&0&1&2&-3&1
\end{bmatrix}.
$$

Pivot columns are 1 and 3, so $x_1$ and $x_3$ are the pivot variables: each reduced equation solves for one of them. Free variables are $x_2,x_4,x_5$: no pivot equation owns them. Read the equations as

$$
x_1=3x_2+5x_4-8x_5,\qquad x_3=1-2x_4+3x_5.
$$

Set the free variables to $0$ for one particular solution, then build one special solution per free variable from the homogeneous equations $x_1=3x_2+5x_4-8x_5$ and $x_3=-2x_4+3x_5$.

$$
x_p=\begin{bmatrix}0\\0\\1\\0\\0\end{bmatrix},\qquad
x=\begin{bmatrix}0\\0\\1\\0\\0\end{bmatrix}
+a\begin{bmatrix}3\\1\\0\\0\\0\end{bmatrix}
+b\begin{bmatrix}5\\0\\-2\\1\\0\end{bmatrix}
+c\begin{bmatrix}-8\\0\\3\\0\\1\end{bmatrix}.
$$

Rank $2$, five columns, nullity $3$.

### More practice — image and nullspace from the images of the standard basis

Winter 2022 first sessional. $T:\mathbb{R}^4\to\mathbb{R}^3$ is given by

$$
T(e_1)=\begin{bmatrix}1\\2\\3\end{bmatrix},\;
T(e_2)=\begin{bmatrix}-1\\-2\\-3\end{bmatrix},\;
T(e_3)=\begin{bmatrix}1\\3\\4\end{bmatrix},\;
T(e_4)=\begin{bmatrix}1\\4\\5\end{bmatrix}.
$$

Write $A$, a basis of the image, a basis of the nullspace, and check rank–nullity.

**Check.** The columns are those four vectors.

$$
A=\begin{bmatrix}1&-1&1&1\\2&-2&3&4\\3&-3&4&5\end{bmatrix}.
$$

Column 2 is minus column 1. Column 4 equals $-$(column 1)$+2$(column 3). Pivot columns 1 and 3.

$$
C(A)=\operatorname{span}\left\{\begin{bmatrix}1\\2\\3\end{bmatrix},\begin{bmatrix}1\\3\\4\end{bmatrix}\right\},\qquad
N(A)=\operatorname{span}\left\{\begin{bmatrix}1\\1\\0\\0\end{bmatrix},\begin{bmatrix}1\\0\\-2\\1\end{bmatrix}\right\}.
$$

Rank $2$, nullity $2$, and $2+2=4$.

### Practice — the rest of the September paper

**1. Mid Q5.**

(a) $A$ is $6\times 6$ and its columns are a basis of $\mathbb{R}^6$. Solve $AX=0$.

(b) For the same $A$, what condition on $b$ makes $Ax=b$ solvable?

(c) A different matrix $C$ has $6$ rows and $8$ columns. Can you conclude that the columns of $C$ are not all linearly independent?

(d) $D$ is $67\times 19$ with rank $13$. How many independent vectors satisfy $DX=0$?

**2. Mid Q6.** The design matrix has feature columns

$$
a_1=\begin{bmatrix}1\\0\\1\\2\\1\end{bmatrix},\;
a_2=\begin{bmatrix}0\\1\\1\\1\\2\end{bmatrix},\;
a_3=\begin{bmatrix}1\\1\\2\\3\\3\end{bmatrix},\;
a_4=\begin{bmatrix}2\\-1\\1\\3\\0\end{bmatrix},
\qquad
X=\begin{bmatrix}a_1&a_2&a_3&a_4\end{bmatrix}.
$$

(a) Without a full row reduction, find the relation that $a_3$ and $a_4$ have with the earlier columns.

(b) A basis for $C(X)$, and $\operatorname{Rank}(X)$.

(c) A basis for $N(X)$, and the rank–nullity check.

**Check.**

1. (a) The columns are a basis, so $A$ is invertible and $X=0$. (b) Every $b\in\mathbb{R}^6$. The columns already span the whole output. (c) Yes. Eight vectors in $\mathbb{R}^6$ cannot be independent, because a basis of $\mathbb{R}^6$ has only six vectors. (d) $n-r=19-13=6$.
2. (a) $a_3=a_1+a_2$ and $a_4=2a_1-a_2$. (b) Basis $\{a_1,a_2\}$, rank $2$. (c) Basis

$$
\left\{
\begin{bmatrix}-1\\-1\\1\\0\end{bmatrix},
\begin{bmatrix}-2\\1\\0\\1\end{bmatrix}
\right\}.
$$

Rank $2$ plus nullity $2$ equals $4$ columns.

---

## 5. Linear maps: rotation, reflection, projection

### What is going on

Once the origin stays fixed, a linear map of the plane is completely known from the two images $T(e_1)$ and $T(e_2)$. Those images are the columns.

```text
e1 = (1, 0)  lands on column 1
e2 = (0, 1)  lands on column 2

rotation keeps lengths and turns both axes
reflection flips across a mirror and keeps lengths
projection squashes the perpendicular direction to 0
```

A projection matrix satisfies $P^2=P$. Doing it twice changes nothing the second time, because the vector is already on the line or the plane. A projection that is not the identity is singular: the direction it squashes is a whole nullspace.

Rotation and reflection in the plane are invertible. Projection onto a proper subspace is not. A flip is not a squash. Reflection across the $y$-axis sends $(1,0)$ to $(-1,0)$. Projection onto the $y$-axis sends $(1,0)$ to $(0,0)$.

### Formulas — Strang §2.6

Counterclockwise rotation by $\theta$:

$$
Q_\theta=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}.
$$

The first column is where $(1,0)$ goes. The second column is where $(0,1)$ goes.

$$
Q_\theta^{-1}=Q_{-\theta}=Q_\theta^\mathsf{T},\qquad Q_\theta Q_\phi=Q_{\theta+\phi},\qquad Q_\theta^2=Q_{2\theta}.
$$

Quarter turn counterclockwise:

$$
Q_{90^\circ}=\begin{bmatrix}0&-1\\1&0\end{bmatrix}.
$$

Reflections:

$$
\text{across the $y$-axis }\begin{bmatrix}-1&0\\0&1\end{bmatrix},\quad
\text{across the $x$-axis }\begin{bmatrix}1&0\\0&-1\end{bmatrix},\quad
\text{across $y=x$ }\begin{bmatrix}0&1\\1&0\end{bmatrix}.
$$

Projection onto the $x$-axis, and onto the $y$-axis:

$$
\begin{bmatrix}1&0\\0&0\end{bmatrix},\qquad
\begin{bmatrix}0&0\\0&1\end{bmatrix}.
$$

Projection onto the line through a unit vector $q$ is $qq^\mathsf{T}$. If $u$ is not a unit vector,

$$
P=\frac{uu^\mathsf{T}}{u^\mathsf{T}u},\qquad
\operatorname{proj}_u v=\frac{v^\mathsf{T}u}{u^\mathsf{T}u}\,u.
$$

### Solved

**(1) Quarter turn.** $Q_{90^\circ}\begin{bmatrix}1\\0\end{bmatrix}=\begin{bmatrix}0\\1\end{bmatrix}$ and $Q_{90^\circ}\begin{bmatrix}0\\1\end{bmatrix}=\begin{bmatrix}-1\\0\end{bmatrix}$. So $(3,1)$ goes to

$$
\begin{bmatrix}0&-1\\1&0\end{bmatrix}\begin{bmatrix}3\\1\end{bmatrix}=\begin{bmatrix}-1\\3\end{bmatrix}.
$$

$Q_{90^\circ}^2=-I$, a half turn. $Q_{90^\circ}^\mathsf{T}Q_{90^\circ}=I$, so the inverse is the clockwise quarter turn.

**(2) Mirror $y=x$.** $\begin{bmatrix}0&1\\1&0\end{bmatrix}\begin{bmatrix}3\\1\end{bmatrix}=\begin{bmatrix}1\\3\end{bmatrix}$. The matrix equals its own inverse: reflecting twice is the identity. Determinant is $-1$, which is the usual sign of a reflection. Two pivots, so it is invertible.

**(3) Squash onto the $x$-axis.** $\begin{bmatrix}1&0\\0&0\end{bmatrix}\begin{bmatrix}3\\4\end{bmatrix}=\begin{bmatrix}3\\0\end{bmatrix}$. Squaring the matrix returns the same matrix. The nullspace is the whole $y$-axis. Column space is the $x$-axis. This is the projection in the syllabus, as a linear map. The formula that projects onto a tilted line is the next topic.

### Practice

**1.** Write the matrix of rotation by $180^\circ$ and the matrix of rotation by $45^\circ$. Apply the $45^\circ$ matrix to $\begin{bmatrix}1\\0\end{bmatrix}$ and state the length of the result.

**2.** Let $P=\begin{bmatrix}1&0\\0&0\end{bmatrix}$ and $H=\begin{bmatrix}1&0\\0&-1\end{bmatrix}$. Compute $P\begin{bmatrix}2\\5\end{bmatrix}$ and $H\begin{bmatrix}2\\5\end{bmatrix}$. Which matrix is singular, and which satisfies $M^2=I$?

**Check.**

1. $180^\circ$ is $-I$. The $45^\circ$ matrix is $\frac{1}{\sqrt{2}}\begin{bmatrix}1&-1\\1&1\end{bmatrix}$. It sends $(1,0)$ to $\frac{1}{\sqrt{2}}(1,1)$, which still has length $1$.
2. $P$ sends $(2,5)$ to $(2,0)$. $H$ sends it to $(2,-5)$. $P$ is singular and $P^2=P$. $H^2=I$, so $H$ is the reflection, and it is invertible.

### More practice — MAL 206 endsem 2020

**1.** $T:\mathbb{R}^2\to\mathbb{R}^2$ satisfies $T(1,2)=(2,3)$ and $T(0,1)=(1,4)$. Find $T(a,b)$.

**2.** Find one linear map $F:\mathbb{R}^3\to\mathbb{R}^4$ whose image is spanned by $(1,2,0,-4)$ and $(2,0,-1,-3)$.

**3.** $T:\mathbb{R}^3\to\mathbb{R}^4$ satisfies

$$
T(1,0,0)=(1,-2,0,1),\quad
T(1,2,1)=(0,2,-1,0),\quad
T(0,0,1)=(3,-2,3,1).
$$

Find the matrix of $T$ on the standard basis. Then give a basis of the column space of $A^\mathsf{T}$, and the nullity of $T$.

**Check.**

1. $T(1,0)=T(1,2)-2T(0,1)=(0,-5)$. So $T(a,b)=(b,\,-5a+4b)$.
2. One answer is $F(x,y,z)=x(1,2,0,-4)+y(2,0,-1,-3)$. The matrix is those two columns followed by a zero column. Any other matrix with the same column space is also an answer.
3. $T(e_2)=\tfrac12\big(T(1,2,1)-T(e_1)-T(e_3)\big)=(-2,3,-2,-1)$.

$$
A=\begin{bmatrix}1&-2&3\\-2&3&-2\\0&-2&3\\1&-1&1\end{bmatrix}.
$$

Rank $3$, so the nullity is $0$ and the column space of $A^\mathsf{T}$ is all of $\mathbb{R}^3$. One basis is the first three rows, $(1,-2,3)$, $(-2,3,-2)$, $(0,-2,3)$. Their determinant is $5$, so they are independent.

---

## 6. Orthogonality, Gram–Schmidt, projection, least squares

### What is going on

Two vectors are orthogonal when their inner product is zero. For ordinary columns that inner product is $x^\mathsf{T}y$. Orthogonal vectors that each have length $1$ are orthonormal.

The orthogonal complement of a subspace $V$ is every vector perpendicular to all of $V$:

$$
V^\perp=\{x:x^\mathsf{T}v=0\text{ for every }v\in V\}.
$$

It is enough to test against a basis of $V$. In $\mathbb{R}^n$, $\dim V+\dim V^\perp=n$. The four subspaces are two pairs of complements: $N(A)=C(A^\mathsf{T})^\perp$ inside $\mathbb{R}^n$, and $N(A^\mathsf{T})=C(A)^\perp$ inside $\mathbb{R}^m$.

```text
        b
       /|
      / |
   p /  | e = b − p
    /   |
   •————•————————  column space
   0    p

   e is perpendicular to every column
   p is the closest point in the column space
```

That picture is the whole of least squares. If $b$ is not in the column space, $Ax=b$ has no solution. The best $\hat x$ is the one for which $A\hat x$ is the projection of $b$. The error $b-A\hat x$ is perpendicular to every column, which is the matrix sentence $A^\mathsf{T}(b-A\hat x)=0$.

Gram–Schmidt builds an orthonormal basis of the same subspace. At each step you subtract, from the next vector, its projections onto the directions you have already kept. A zero result means the new vector was already in the earlier span.

### Formulas

Length, cosine, orthonormal:

$$
\|x\|=\sqrt{x^\mathsf{T}x},\qquad
\cos\theta=\frac{x^\mathsf{T}y}{\|x\|\|y\|},\qquad
q_i^\mathsf{T}q_j=\begin{cases}1&i=j\\0&i\neq j\end{cases}.
$$

If $Q$ has orthonormal columns, $Q^\mathsf{T}Q=I$. If $Q$ is also square, $Q^{-1}=Q^\mathsf{T}$.

Projection onto a line in the direction of a unit $q$:

$$
p=(q^\mathsf{T}b)\,q,\qquad P=qq^\mathsf{T}.
$$

Gram–Schmidt, Lecture 13. Start with independent $a_1,\ldots,a_k$.

$$
\tilde q_1=a_1,\qquad q_1=\frac{\tilde q_1}{\|\tilde q_1\|},
$$

and for $j\ge 2$,

$$
\tilde q_j=a_j-\sum_{i=1}^{j-1}(q_i^\mathsf{T}a_j)\,q_i,\qquad
q_j=\frac{\tilde q_j}{\|\tilde q_j\|}.
$$

$\tilde q_j=0$ means $a_j$ is in the span of the earlier vectors. The span does not change. The order of the $a_j$ changes the $q_j$, not the subspace.

With those orthonormal columns in $Q$,

$$
P=QQ^\mathsf{T}
$$

projects onto their span, and $I-P$ projects onto the orthogonal complement. If the columns of $A$ are independent but not orthonormal,

$$
P=A(A^\mathsf{T}A)^{-1}A^\mathsf{T},\qquad P^2=P,\qquad P^\mathsf{T}=P.
$$

Least squares, Strang §3.3 and Lecture 13:

$$
A^\mathsf{T}A\,\hat x=A^\mathsf{T}b,\qquad p=A\hat x=Pb,\qquad e=b-p,\qquad A^\mathsf{T}e=0.
$$

$A^\mathsf{T}A$ is invertible exactly when the columns of $A$ are independent. A column of all ones makes $\hat x$ the average of $b$: the closest constant to a list of numbers is their mean.

Three cases from the post-mid class notebook. They are the same formula, read at the extremes.

- If $b$ is already in $C(A)$, the error is $0$ and $p=b$.
- If $b$ is in the left nullspace, $A^\mathsf{T}b=0$, so $p=0$.
- If $A$ is square and invertible, $C(A)$ is the whole space, so again $p=b$.

The error $e=b-p$ lies in the left nullspace. That is the sentence $A^\mathsf{T}e=0$.

Weighted least squares, same notebook. If some measurements are trusted more, put positive weights $w_i$ on the diagonal of $W$ and minimise $\sum w_i(\text{residual}_i)^2$. The normal equation becomes

$$
\hat x=(A^\mathsf{T}WA)^{-1}A^\mathsf{T}Wb.
$$

Ordinary least squares is the case $W=I$.

Straight-line fit $C+Dt$ at times $t_i$, with measurements $b_i$. Strang’s normal equation is

$$
\begin{bmatrix}m&\sum t_i\\\sum t_i&\sum t_i^2\end{bmatrix}
\begin{bmatrix}\hat C\\\hat D\end{bmatrix}
=\begin{bmatrix}\sum b_i\\\sum t_i b_i\end{bmatrix}.
$$

Gram–Schmidt in matrix form is $A=QR$. The columns of $Q$ are the orthonormal vectors, and $R$ is upper triangular with $r_{ij}=q_i^\mathsf{T}a_j$ on and above the diagonal. The normal equation then collapses to $R\hat x=Q^\mathsf{T}b$. The class notebook’s comparison: elimination factors a matrix as $LU$; Gram–Schmidt factors it as $QR$.

### Solved — Gram–Schmidt, Lecture 13

$$
a_1=\begin{bmatrix}1\\1\\0\end{bmatrix},\quad
a_2=\begin{bmatrix}1\\0\\1\end{bmatrix},\quad
a_3=\begin{bmatrix}1\\1\\1\end{bmatrix}.
$$

$q_1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\\0\end{bmatrix}$.

$q_1^\mathsf{T}a_2=\frac{1}{\sqrt{2}}$, so

$$
\tilde q_2=\begin{bmatrix}1\\0\\1\end{bmatrix}-\frac12\begin{bmatrix}1\\1\\0\end{bmatrix}
=\begin{bmatrix}1/2\\-1/2\\1\end{bmatrix}.
$$

The same direction is $\begin{bmatrix}1\\-1\\2\end{bmatrix}$, length $\sqrt{6}$.

$$
q_2=\frac{1}{\sqrt{6}}\begin{bmatrix}1\\-1\\2\end{bmatrix}.
$$

$q_1^\mathsf{T}a_3=\sqrt{2}$ and $q_2^\mathsf{T}a_3=\frac{2}{\sqrt{6}}$, so

$$
\tilde q_3=\begin{bmatrix}1\\1\\1\end{bmatrix}
-\sqrt{2}\cdot\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\\0\end{bmatrix}
-\frac{2}{\sqrt{6}}\cdot\frac{1}{\sqrt{6}}\begin{bmatrix}1\\-1\\2\end{bmatrix}
=\begin{bmatrix}-1/3\\1/3\\1/3\end{bmatrix}.
$$

$$
q_3=\frac{1}{\sqrt{3}}\begin{bmatrix}-1\\1\\1\end{bmatrix}.
$$

$Q=\begin{bmatrix}q_1&q_2&q_3\end{bmatrix}$ satisfies $Q^\mathsf{T}Q=I$. The three $q$’s span $\mathbb{R}^3$, the same space as the original three independent vectors.

### Solved — projection matrix onto the plane of $a_1$ and $a_2$

Use the first two vectors above. They are independent, so

$$
A=\begin{bmatrix}1&1\\1&0\\0&1\end{bmatrix},\qquad
A^\mathsf{T}A=\begin{bmatrix}2&1\\1&2\end{bmatrix},\qquad
(A^\mathsf{T}A)^{-1}=\frac13\begin{bmatrix}2&-1\\-1&2\end{bmatrix}.
$$

$$
P=A(A^\mathsf{T}A)^{-1}A^\mathsf{T}
=\begin{bmatrix}2/3&1/3&1/3\\1/3&2/3&-1/3\\1/3&-1/3&2/3\end{bmatrix}.
$$

Project $b=\begin{bmatrix}1\\1\\1\end{bmatrix}$:

$$
Pb=\begin{bmatrix}4/3\\2/3\\2/3\end{bmatrix}.
$$

The error is $b-Pb=\begin{bmatrix}-1/3\\1/3\\1/3\end{bmatrix}$, which is a multiple of $q_3$, so it is perpendicular to both columns. That is the check $A^\mathsf{T}e=0$. Notice $\tilde q_3$ from Gram–Schmidt was this same error: Gram–Schmidt’s third step subtracts the projection onto the plane.

### Solved — Strang §3.3, the straight line

Fit $C+Dt$ to the three points $(t,b)=(-1,1)$, $(1,1)$, $(2,3)$. The points are not on a line, so $Ax=b$ is impossible.

$$
A=\begin{bmatrix}1&-1\\1&1\\1&2\end{bmatrix},\qquad
b=\begin{bmatrix}1\\1\\3\end{bmatrix}.
$$

$$
A^\mathsf{T}A=\begin{bmatrix}3&2\\2&6\end{bmatrix},\qquad
A^\mathsf{T}b=\begin{bmatrix}5\\6\end{bmatrix}.
$$

Solve $3\hat C+2\hat D=5$ and $2\hat C+6\hat D=6$. From the second, $\hat C+3\hat D=3$. Subtract a suitable multiple: the solution in the book is

$$
\hat C=\frac97,\qquad \hat D=\frac47.
$$

The best line is $\frac97+\frac47 t$. Its heights at $t=-1,1,2$ are $\frac57,\frac{13}{7},\frac{17}{7}$. Those are the entries of $p=A\hat x$. The error is

$$
e=b-p=\begin{bmatrix}2/7\\-6/7\\4/7\end{bmatrix}.
$$

Check perpendicular to both columns: $\frac27-\frac67+\frac47=0$, and $-\frac27-\frac67+\frac87=0$.

The same three points are worked in the class notebook with the columns swapped. There the model is $b=Ct+D$, so the first column holds the times and the second column is all ones:

$$
\begin{bmatrix}-1&1\\1&1\\2&1\end{bmatrix}
\begin{bmatrix}C\\D\end{bmatrix}
\approx
\begin{bmatrix}1\\1\\3\end{bmatrix}.
$$

The notebook’s answer is $C=4/7$ and $D=9/7$, so $b=\frac47 t+\frac97$. That is the same line. Only the names of the slope and the intercept have traded places.

### Practice

**1.** Lecture 13. One column only.

$$
A=\begin{bmatrix}1\\1\end{bmatrix},\qquad b=\begin{bmatrix}2\\0\end{bmatrix}.
$$

Find the closest vector in $C(A)$ to $b$, and check that the residual is orthogonal to that column.

**2.** Strang §3.3, the constant fit. The times do not matter. $A$ is the single column $\begin{bmatrix}1\\1\\1\end{bmatrix}$ and $b=\begin{bmatrix}1\\1\\3\end{bmatrix}$. Find $\hat C$ from the normal equation and say what it is in words.

**Check.**

1. $p=\begin{bmatrix}1\\1\end{bmatrix}$, residual $\begin{bmatrix}1\\-1\end{bmatrix}$, and $\begin{bmatrix}1&1\end{bmatrix}\begin{bmatrix}1\\-1\end{bmatrix}=0$.
2. $\hat C=\frac{1+1+3}{3}=\frac53$. The closest constant is the mean of the measurements.

### More practice — MAL 206 endsems, and one dependence from the Gram–Schmidt set

**1.** Endsem 2020. Orthonormalize

$$
v_1=\begin{bmatrix}1\\1\\1\\1\end{bmatrix},\;
v_2=\begin{bmatrix}1\\1\\2\\4\end{bmatrix},\;
v_3=\begin{bmatrix}1\\2\\-4\\-3\end{bmatrix}.
$$

**2.** Endsem 2022. Project $v=(1,3,5,7)$ onto the span of $u_1=(1,1,1,1)$ and $u_2=(1,2,3,2)$. Give $p$ and the error.

**3.** Practice set, Gram–Schmidt, Problem 3. These four vectors in $\mathbb{R}^4$:

$$
a_1=\begin{bmatrix}1\\0\\0\\1\end{bmatrix},\;
a_2=\begin{bmatrix}0\\1\\0\\1\end{bmatrix},\;
a_3=\begin{bmatrix}0\\0\\1\\1\end{bmatrix},\;
a_4=\begin{bmatrix}1\\1\\1\\3\end{bmatrix}.
$$

Find the dependence, the dimension of the span, and say what Gram–Schmidt does at $a_4$.

**Check.**

1. Orthogonal vectors, before normalizing: $(1,1,1,1)$, $(-1,-1,0,2)$, $(1,3,-6,2)$.

$$
q_1=\frac12\begin{bmatrix}1\\1\\1\\1\end{bmatrix},\;
q_2=\frac{1}{\sqrt{6}}\begin{bmatrix}-1\\-1\\0\\2\end{bmatrix},\;
q_3=\frac{1}{\sqrt{50}}\begin{bmatrix}1\\3\\-6\\2\end{bmatrix}.
$$

2. $\hat x=\begin{bmatrix}0\\2\end{bmatrix}$, so $p=(2,4,6,4)$ and $e=(-1,-1,-1,3)$. Both columns are orthogonal to $e$.
3. $a_4=a_1+a_2+a_3$. The span has dimension $3$. The Gram–Schmidt residual of $a_4$ is $0$, which is the algorithm’s way of reporting that dependence.

---

## 7. Eigenvalues, positive definite, eigenvalue decomposition

### What is going on

An eigenvector is a direction the matrix only stretches or flips. The eigenvalue is the stretch factor, with a minus sign when the arrow reverses.

```text
most vectors:  Ax leaves the line
eigenvectors:  Ax stays on the line, length scaled by λ

λ > 1     stretch
0 < λ < 1 shrink
λ < 0     flip and scale
λ = 0     squash to the origin  (this direction is the nullspace)
```

The zero vector is never an eigenvector. Any nonzero multiple of an eigenvector is an eigenvector for the same $\lambda$. The whole line is the object that matters.

Ordinary eigenvalues need a square matrix, because $Av$ and $\lambda v$ have to live in the same space. A rectangular matrix uses the SVD instead.

Elimination is the wrong tool here. Row operations change the eigenvalues.

### Formulas

$$
Av=\lambda v,\qquad (A-\lambda I)v=0,\qquad E_\lambda=N(A-\lambda I).
$$

$\lambda$ is an eigenvalue exactly when $A-\lambda I$ is singular. For a $2\times 2$ matrix,

$$
\lambda^2-(\operatorname{tr} A)\lambda+\det(A)=0.
$$

Trace equals the sum of the eigenvalues, counting repeats. Determinant equals the product. So $0$ is an eigenvalue exactly when $A$ is singular.

If there are $n$ independent eigenvectors, put them in the columns of $P$ and the eigenvalues on the diagonal of $D$:

$$
A=PDP^{-1},\qquad A^k=PD^kP^{-1}.
$$

Distinct eigenvalues automatically give independent eigenvectors. A repeated eigenvalue might not: if $A-\lambda I$ has a nullspace smaller than the multiplicity, there are not enough independent eigenvectors, and $A$ is not diagonalizable.

Symmetric matrices are the case this course cares about. The spectral theorem:

$$
A=A^\mathsf{T}\implies A=Q\Lambda Q^\mathsf{T},\qquad Q^\mathsf{T}Q=I.
$$

Eigenvectors for different eigenvalues of a symmetric matrix are orthogonal. Inside a repeated eigenspace, run Gram–Schmidt so the columns of $Q$ are orthonormal. Then $Q^{-1}=Q^\mathsf{T}$, and there is no separate inverse to compute.

**Positive semidefinite and positive definite.** These words are only for symmetric matrices in this course.

| Name | Eigenvalues | Quadratic form |
|---|---|---|
| Positive definite (PD) | all $\lambda>0$ | $x^\mathsf{T}Ax>0$ for every $x\neq 0$ |
| Positive semidefinite (PSD) | all $\lambda\ge 0$ | $x^\mathsf{T}Ax\ge 0$ for every $x$ |

$A^\mathsf{T}A$ and $AA^\mathsf{T}$ are always PSD. They are PD exactly when $A$ has independent columns, respectively independent rows.

For a $2\times 2$ symmetric matrix $\begin{bmatrix}a&b\\b&c\end{bmatrix}$, Strang §6.2:

- PD when $a>0$ and $ac-b^2>0$.
- PSD when $a\ge 0$, $c\ge 0$, and $ac-b^2\ge 0$.
- Negative definite when $a<0$, $c<0$, and $ac-b^2>0$. Every eigenvalue is then negative, and $x^\mathsf{T}Ax<0$ for every $x\neq 0$.
- Indefinite, a saddle, when $ac-b^2<0$. The form is positive in some directions and negative in others.

The quadratic $ax^2+2bxy+cy^2$ is the matrix product

$$
\begin{bmatrix}x&y\end{bmatrix}
\begin{bmatrix}a&b\\b&c\end{bmatrix}
\begin{bmatrix}x\\y\end{bmatrix}.
$$

The class notebook’s two saddles: $2x^2+4xy+y^2$ has matrix $\begin{bmatrix}2&2\\2&1\end{bmatrix}$, and $2-4<0$. The form $2xy$ has matrix $\begin{bmatrix}0&1\\1&0\end{bmatrix}$, and $0-1<0$. The matrix $\begin{bmatrix}1&3\\3&5\end{bmatrix}$ has determinant $-4$, so it is not positive definite.

A covariance matrix is symmetric and PSD. Its eigenvalues are variances, so they cannot be negative. That is why PCA’s stretches are safe.

### Solved — Lecture 14

$$
A=\begin{bmatrix}2&1\\1&2\end{bmatrix}.
$$

Characteristic polynomial: $(2-\lambda)^2-1=\lambda^2-4\lambda+3=(\lambda-3)(\lambda-1)$.

$$
\lambda_1=3,\qquad \lambda_2=1.
$$

$A-3I=\begin{bmatrix}-1&1\\1&-1\end{bmatrix}$ gives $v_1=v_2$. $A-I=\begin{bmatrix}1&1\\1&1\end{bmatrix}$ gives $v_1=-v_2$.

$$
Q=\frac{1}{\sqrt{2}}\begin{bmatrix}1&1\\1&-1\end{bmatrix},\qquad
\Lambda=\begin{bmatrix}3&0\\0&1\end{bmatrix},\qquad
A=Q\Lambda Q^\mathsf{T}.
$$

Both eigenvalues are positive, so $A$ is positive definite. The quadratic form says the same thing:

$$
x^\mathsf{T}Ax=2x_1^2+2x_1x_2+2x_2^2=(x_1+x_2)^2+x_1^2+x_2^2,
$$

which is positive whenever $x\neq 0$.

Check the geometry: $A\begin{bmatrix}1\\1\end{bmatrix}=\begin{bmatrix}3\\3\end{bmatrix}$ and $A\begin{bmatrix}1\\-1\end{bmatrix}=\begin{bmatrix}1\\-1\end{bmatrix}$. The vector $\begin{bmatrix}1\\0\end{bmatrix}$ goes to $\begin{bmatrix}2\\1\end{bmatrix}$, which is not on the same line. Most directions are not eigenvectors.

### Solved — a circle stretched into an ellipse, MAL 206 endsem 2022

A point $(x_1,y_1)$ on the membrane is sent to

$$
\begin{bmatrix}x_2\\y_2\end{bmatrix}
=\begin{bmatrix}5&3\\3&5\end{bmatrix}
\begin{bmatrix}x_1\\y_1\end{bmatrix}.
$$

The principal directions are the eigenvectors: directions that stay on the same line.

$$
\begin{bmatrix}5&3\\3&5\end{bmatrix}\begin{bmatrix}1\\1\end{bmatrix}=8\begin{bmatrix}1\\1\end{bmatrix},\qquad
\begin{bmatrix}5&3\\3&5\end{bmatrix}\begin{bmatrix}1\\-1\end{bmatrix}=2\begin{bmatrix}1\\-1\end{bmatrix}.
$$

The unit circle meets those axes at distance $1$. After the map those points sit at distance $8$ and $2$. The circle becomes an ellipse aligned with $(1,1)$ and $(1,-1)$, with semi-axes $8$ and $2$.

### Practice

**1.** Strang §5.2. Which of these cannot be diagonalized?

$$
A_1=\begin{bmatrix}2&-2\\2&-2\end{bmatrix},\quad
A_2=\begin{bmatrix}2&0\\2&-2\end{bmatrix},\quad
A_3=\begin{bmatrix}2&0\\2&2\end{bmatrix}.
$$

**2.** Strang §5.2, problem 7. Diagonalize and then write $A^{100}$.

$$
A=\begin{bmatrix}4&3\\1&2\end{bmatrix}.
$$

**3.** Strang §6.2. Using $a>0$ and $ac>b^2$, not the eigenvalues, classify each matrix as PD, PSD, indefinite, or negative definite. For $A_1$, also give an $x$ with $x^\mathsf{T}A_1x<0$.

$$
A_1=\begin{bmatrix}5&6\\6&7\end{bmatrix},\;
A_2=\begin{bmatrix}-1&-2\\-2&-5\end{bmatrix},\;
A_3=\begin{bmatrix}1&10\\10&100\end{bmatrix},\;
A_4=\begin{bmatrix}1&10\\10&101\end{bmatrix}.
$$

**Check.**

1. $A_1$ has a double eigenvalue $0$ and only one independent eigenvector, $\begin{bmatrix}1\\1\end{bmatrix}$. Not diagonalizable. $A_2$ has eigenvalues $2$ and $-2$, so it is diagonalizable. $A_3$ has a double eigenvalue $2$ and $A_3-2I$ has rank $1$, so only one independent eigenvector. Not diagonalizable.
2. Eigenvalues $5$ and $1$, with eigenvectors $\begin{bmatrix}3\\1\end{bmatrix}$ and $\begin{bmatrix}1\\-1\end{bmatrix}$.

$$
A^{100}=\frac14\begin{bmatrix}3\cdot 5^{100}+1&3\cdot 5^{100}-3\\5^{100}-1&5^{100}+3\end{bmatrix}.
$$

3. $A_1$: $a>0$ but $\det=-1$, indefinite. $A_1\begin{bmatrix}6\\-5\end{bmatrix}=\begin{bmatrix}0\\1\end{bmatrix}$, and the form equals $-5$. $A_2$: $a<0$ and $\det=1$, negative definite. $A_3$: $\det=0$ and $a>0$, PSD, not PD. $A_4$: $a>0$ and $\det=1$, PD.

### More practice — two $3\times 3$ maps from the maths papers

**1.** Winter 2022 second sessional. 

$$
T(x,y,z)=(2x+y-2z,\; 2x+3y-4z,\; x+y-z).
$$

Find the eigenvalues, a basis of each eigenspace, and decide whether $T$ is diagonalizable. If it is, write $D$.

**2.** Endsem 2020. Same questions for

$$
T(x,y,z)=(11x-8y+4z,\; -8x-y-2z,\; 4x-2y-4z).
$$

**Check.**

1. The matrix is $\begin{bmatrix}2&1&-2\\2&3&-4\\1&1&-1\end{bmatrix}$. Eigenvalue $2$ once, with basis vector $(1,2,1)$. Eigenvalue $1$ twice, and $T-I$ has rank $1$, so the eigenspace is a plane: basis $(-1,1,0)$ and $(2,0,1)$. Two independent eigenvectors for a double eigenvalue, so $T$ is diagonalizable and $D=\operatorname{diag}(2,1,1)$. The matrix is not symmetric. A repeated eigenvalue can still be diagonalizable.

2. The matrix is symmetric,

$$
\begin{bmatrix}11&-8&4\\-8&-1&-2\\4&-2&-4\end{bmatrix}.
$$

Eigenvalue $16$ with basis vector $(4,-2,1)$. Eigenvalue $-5$ twice, with basis $(1,0,-4)$ and $(0,1,2)$. Symmetric, and the repeated eigenvalue still has two independent eigenvectors, so $T$ is diagonalizable and $D=\operatorname{diag}(16,-5,-5)$. Those two vectors for $-5$ are not orthogonal. Gram–Schmidt inside that plane produces an orthonormal eigenbasis if the question asks for $Q\Lambda Q^\mathsf{T}$. Diagonalization itself only needs the three independent directions.

---

## 8. Singular value decomposition

### What is going on

Eigenvalues ask: which directions come back on the same line? A rectangular matrix cannot answer that, because the input and the output have different lengths.

SVD asks a different question. Which orthonormal input directions are sent to orthogonal output directions, and by how much?

```text
input R^n                         output R^m

v1  --× σ1-->  u1
v2  --× σ2-->  u2
vr  --× σr-->  ur
v with σ = 0  ------>  0
```

$$
Av_i=\sigma_i u_i,\qquad \sigma_i\ge 0.
$$

Every real matrix has this factorization, square or not:

$$
A=U\Sigma V^\mathsf{T}.
$$

$\Sigma$ is $m\times n$, diagonal in the rectangular sense, with nonnegative diagonal entries. $U$ is $m\times m$ orthogonal. $V$ is $n\times n$ orthogonal.

### Formulas — Lecture 15 and Strang §6.3

The practical construction for a small matrix, using the smaller of $A^\mathsf{T}A$ and $AA^\mathsf{T}$:

1. $A^\mathsf{T}A$ is $n\times n$, symmetric, and PSD. Its eigenvalues satisfy $\lambda_i\ge 0$.
2. Singular values: $\sigma_i=\sqrt{\lambda_i}$, sorted $\sigma_1\ge\sigma_2\ge\cdots\ge 0$.
3. Columns of $V$ are orthonormal eigenvectors of $A^\mathsf{T}A$. These are the right singular vectors.
4. For each $\sigma_i>0$,

$$
u_i=\frac{Av_i}{\sigma_i}.
$$

5. If $m>r$, extend the $u_i$ to an orthonormal basis of $\mathbb{R}^m$. Those extra columns span the left nullspace. Do not use $Av/\sigma$ when $\sigma=0$.
6. $\operatorname{rank}(A)$ equals the number of nonzero singular values.

The four subspaces, read off the SVD:

| Space | Basis |
|---|---|
| Row space | $v_1,\ldots,v_r$ |
| Nullspace | $v_{r+1},\ldots,v_n$ |
| Column space | $u_1,\ldots,u_r$ |
| Left nullspace | $u_{r+1},\ldots,u_m$ |

Outer-product form, which is the one to write when they ask for a low-rank approximation:

$$
A=\sigma_1 u_1 v_1^\mathsf{T}+\cdots+\sigma_r u_r v_r^\mathsf{T}.
$$

The best rank-$k$ approximation, in the sense of Eckart–Young, keeps the first $k$ terms and drops the rest. “Best” means smallest sum of squared entrywise errors.

Shapes, the mark they can take in ten seconds:

$$
A_{m\times n}=U_{m\times m}\,\Sigma_{m\times n}\,V^\mathsf{T}_{n\times n}.
$$

### Solved — Lecture 15

$$
A=\begin{bmatrix}1&0\\1&1\\0&1\end{bmatrix}\in\mathbb{R}^{3\times 2}.
$$

$$
A^\mathsf{T}A=\begin{bmatrix}2&1\\1&2\end{bmatrix}.
$$

This is the matrix from the previous topic. Eigenvalues $3$ and $1$, so

$$
\sigma_1=\sqrt{3},\qquad \sigma_2=1.
$$

$$
v_1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix},\qquad
v_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\end{bmatrix},\qquad
V=\frac{1}{\sqrt{2}}\begin{bmatrix}1&1\\1&-1\end{bmatrix}.
$$

$$
Av_1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\2\\1\end{bmatrix},\qquad
u_1=\frac{Av_1}{\sqrt{3}}=\frac{1}{\sqrt{6}}\begin{bmatrix}1\\2\\1\end{bmatrix}.
$$

$$
Av_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\0\\-1\end{bmatrix},\qquad
u_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\0\\-1\end{bmatrix}.
$$

One more unit vector orthogonal to both, for the left nullspace:

$$
u_3=\frac{1}{\sqrt{3}}\begin{bmatrix}-1\\1\\-1\end{bmatrix}.
$$

$$
U=\begin{bmatrix}
1/\sqrt{6}&1/\sqrt{2}&-1/\sqrt{3}\\
2/\sqrt{6}&0&1/\sqrt{3}\\
1/\sqrt{6}&-1/\sqrt{2}&-1/\sqrt{3}
\end{bmatrix},\qquad
\Sigma=\begin{bmatrix}\sqrt{3}&0\\0&1\\0&0\end{bmatrix},\qquad
V^\mathsf{T}=\frac{1}{\sqrt{2}}\begin{bmatrix}1&1\\1&-1\end{bmatrix}.
$$

Both singular values are positive, so $\operatorname{rank}(A)=2$, the nullspace is $\{0\}$, and the column space is the plane spanned by $u_1$ and $u_2$. The left nullspace is the line spanned by $u_3$.

The rank-one piece with the larger stretch is $\sqrt{3}\,u_1 v_1^\mathsf{T}$. Dropping $\sigma_2$ is the best rank-one approximation.

### Solved — a zero singular value, Lecture 15

$$
B=\begin{bmatrix}1&1\\1&1\\0&0\end{bmatrix},\qquad
B^\mathsf{T}B=\begin{bmatrix}2&2\\2&2\end{bmatrix}.
$$

Eigenvalues $4$ and $0$, so $\sigma_1=2$ and $\sigma_2=0$. Rank is $1$.

$$
v_1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix},\qquad
v_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\end{bmatrix}.
$$

$Bv_2=0$, so $N(B)=\operatorname{span}\{v_2\}$. And

$$
u_1=\frac{Bv_1}{2}=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\\0\end{bmatrix}.
$$

The column space is that line. Two more left singular vectors complete $U$; any orthonormal basis of the plane perpendicular to $u_1$ works, because their singular values are zero and they do not change $U\Sigma V^\mathsf{T}$.

### Practice

**1.** Strang §6.3, problem 15, the third matrix. Find the SVD of

$$
C=\begin{bmatrix}1&1\\0&0\end{bmatrix}.
$$

State the rank, a basis of the nullspace, and a basis of the column space.

**2.** Strang §6.3, problem 10. $A$ is $2\times 2$ symmetric, with unit eigenvectors $u_1,u_2$ and eigenvalues $\lambda_1=3$, $\lambda_2=-2$. What are $U$, $\Sigma$, and $V^\mathsf{T}$? Remember that a singular value cannot be negative.

**Check.**

1. $\sigma_1=\sqrt{2}$, $\sigma_2=0$. One valid choice is

$$
U=I,\quad
\Sigma=\begin{bmatrix}\sqrt{2}&0\\0&0\end{bmatrix},\quad
V^\mathsf{T}=\frac{1}{\sqrt{2}}\begin{bmatrix}1&1\\-1&1\end{bmatrix}.
$$

Rank $1$. Nullspace spanned by $\begin{bmatrix}1\\-1\end{bmatrix}$. Column space spanned by $\begin{bmatrix}1\\0\end{bmatrix}$.

2. The singular values are $3$ and $2$. Put the negative sign into $V$, not into $\Sigma$. If the eigenvector matrix is $Q=\begin{bmatrix}u_1&u_2\end{bmatrix}$, then $U=Q$, $\Sigma=\begin{bmatrix}3&0\\0&2\end{bmatrix}$, and $V=\begin{bmatrix}u_1&-u_2\end{bmatrix}$, so $V^\mathsf{T}$ is that matrix transposed. Then $U\Sigma V^\mathsf{T}$ reproduces eigenvalues $+3$ and $-2$.

### More practice — two small SVDs from the MAL 206 endsems

**1.** Endsem 2022.

$$
A=\begin{bmatrix}1&0&1\\0&1&0\end{bmatrix}.
$$

Find a full SVD. State the rank and a basis of the nullspace.

**2.** Endsem 2020. $A$ is the $1\times 3$ matrix $\begin{bmatrix}-1&2&2\end{bmatrix}$. Find the singular value and the corresponding right singular vector. Then name the nullspace.

**Check.**

1. Singular values $\sqrt{2}$, $1$, and $0$. One full SVD is $U=I$,

$$
\Sigma=\begin{bmatrix}\sqrt{2}&0&0\\0&1&0\end{bmatrix},\qquad
V=\begin{bmatrix}
1/\sqrt{2}&0&1/\sqrt{2}\\
0&1&0\\
1/\sqrt{2}&0&-1/\sqrt{2}
\end{bmatrix}.
$$

Rank $2$. Nullspace spanned by $(1,0,-1)$.

2. The only nonzero singular value is the length of the row, $\sigma=3$. The right singular vector is $(-1,2,2)/3$, with left singular “vector” $1$. The nullspace is the plane $-x+2y+2z=0$. One orthogonal basis of that plane is $(2,1,0)$ and $(2,-4,5)$.

---

## 9. PCA

### What is going on

PCA compresses a cloud of data. Each point is a column. You want $M$ numbers in place of $D$ features, and you want those $M$ numbers to keep as much of the spread as possible.

```text
        ·   ·
      ·   ·        the long axis of the cloud
    ·   ·          is the first principal direction
  ·   ·
        the short axis is the second
```

Two descriptions are the same mathematics: maximise the variance you keep, or minimise the squared distance from each point to its reconstruction. Both pick the top eigenvectors of the covariance.

Centering is not optional. Subtract the mean of each feature first, so the origin sits at the centre of the cloud. The principal subspace is a genuine subspace of the centered coordinates. In the original coordinates it is the flat through the mean, parallel to those eigenvectors.

### Formulas — Lecture 16

Points $x_1,\ldots,x_N$ in $\mathbb{R}^D$, stored as columns of $X$ after centering.

$$
\mu=\frac1N\sum_{n=1}^N x_n,\qquad x_n\leftarrow x_n-\mu.
$$

The typed Lecture 16 divides by $N$:

$$
S=\frac1N XX^\mathsf{T}=\frac1N\sum_{n=1}^N x_n x_n^\mathsf{T}.
$$

The 13 Oct class notebook divides by $N-1$ instead. The eigenvectors are the same either way. Every eigenvalue of the $1/(N-1)$ matrix is $\frac{N}{N-1}$ times the corresponding $1/N$ eigenvalue, so a ratio of eigenvalues does not change. If a question does not name the divisor, report the directions and the fraction of variance. Do not treat the two numerical values of $\lambda$ as the same number.

The notebook’s order of work is: mean, subtract the mean, covariance, eigenvalues, sort them downwards, then change coordinates. The fraction kept is

$$
\frac{\lambda_1+\cdots+\lambda_M}{\operatorname{tr}(S)}.
$$

The trace is the sum of every eigenvalue, so this is the same fraction as above. On an image with $100$ eigenvalues, keeping the first few that hold $95\%$ of the trace is the compression step in that notebook. The other eigenvalues are dropped.

$S$ is $D\times D$, symmetric, and PSD, because

$$
b^\mathsf{T}Sb=\frac1N\|X^\mathsf{T}b\|^2\ge 0.
$$

So every eigenvalue satisfies $\lambda_i\ge 0$. Spectral theorem: $S=B\Lambda B^\mathsf{T}$ with orthonormal columns in $B$, eigenvalues sorted $\lambda_1\ge\lambda_2\ge\cdots$.

The first $M$ columns of $B$ are the principal axes. For a centered point,

$$
z=B_M^\mathsf{T}x\in\mathbb{R}^M,\qquad \tilde x=B_M z.
$$

$z$ is the compressed coordinate. $\tilde x$ is the reconstruction, back in the original feature space. They are not the same object. Put the mean back on at the end if the data was centered: the point you plot is $\tilde x+\mu$.

Variance along a unit eigenvector $b_i$ equals $\lambda_i$. Fraction kept by the first $M$ components:

$$
\frac{\lambda_1+\cdots+\lambda_M}{\lambda_1+\cdots+\lambda_D}.
$$

SVD route, same answer. If the centered $X$ has SVD $X=U\Sigma V^\mathsf{T}$, the principal directions are the left singular vectors, and

$$
\lambda_i=\frac{\sigma_i^2}{N}.
$$

Use the smaller matrix when $D$ is large and $N$ is small: the nonzero eigenvalues of $X^\mathsf{T}X$ and of $XX^\mathsf{T}$ match, and the eigenvectors convert by $u=Xv/\sigma$.

### Solved — Lecture 16

Four centered points:

$$
x_1=\begin{bmatrix}2\\1\end{bmatrix},\;
x_2=\begin{bmatrix}1\\2\end{bmatrix},\;
x_3=\begin{bmatrix}-1\\-2\end{bmatrix},\;
x_4=\begin{bmatrix}-2\\-1\end{bmatrix}.
$$

Their mean is already $0$. 

$$
X=\begin{bmatrix}2&1&-1&-2\\1&2&-2&-1\end{bmatrix},\qquad
XX^\mathsf{T}=\begin{bmatrix}10&8\\8&10\end{bmatrix},\qquad
S=\frac14 XX^\mathsf{T}=\begin{bmatrix}2.5&2\\2&2.5\end{bmatrix}.
$$

Eigenvalues: $\det(S-\lambda I)=(2.5-\lambda)^2-4=\lambda^2-5\lambda+2.25=0$, so

$$
\lambda_1=4.5,\qquad \lambda_2=0.5.
$$

$$
b_1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix},\qquad
b_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\end{bmatrix}.
$$

$b_1$ is the long axis. One component keeps $4.5/(4.5+0.5)=0.9$ of the variance.

Coordinate of $x_1$ on that axis:

$$
z_1=b_1^\mathsf{T}x_1=\frac{3}{\sqrt{2}}.
$$

Reconstruction in the plane:

$$
\tilde x_1=z_1 b_1=\begin{bmatrix}3/2\\3/2\end{bmatrix}.
$$

The error $x_1-\tilde x_1=\begin{bmatrix}1/2\\-1/2\end{bmatrix}$ is parallel to $b_2$. That is the $10\%$ you threw away. The number $3/\sqrt{2}$ is the compressed code. The vector $(3/2,3/2)$ is the picture you get back.

### Practice

**1.** Using the same four points, compute the coordinate of $x_2$ on $b_1$ and its reconstruction. Then compute $b_2^\mathsf{T}x_2$ and check that $\lambda_2=0.5$ is plausible: the four coordinates on $b_2$ should have mean $0$ and mean square $0.5$.

**2.** Same cloud, but someone forgets to center and instead runs PCA on $X$ after adding $\begin{bmatrix}10\\10\end{bmatrix}$ to every column. Say what goes wrong, without recomputing a $2\times 2$ inverse. Which direction will look like the “largest variance,” and why is that direction useless for the shape of the cloud?

**Check.**

1. $z=3/\sqrt{2}$ again, reconstruction $(3/2,3/2)$. The four $b_2$-coordinates, in order $x_1$ to $x_4$, are $\frac{1}{\sqrt{2}},-\frac{1}{\sqrt{2}},\frac{1}{\sqrt{2}},-\frac{1}{\sqrt{2}}$. Mean $0$. Mean square $\frac14\cdot 4\cdot \frac12=0.5=\lambda_2$.
2. The cloud is a tight cluster far from the origin. The top eigenvector of the uncentered second-moment matrix points from the origin out toward the cluster, almost along $(1,1)$, and its “variance” is mostly $\|\mu\|^2$. The shape of the cloud, which lived along that same diagonal only after centering, gets mixed up with the mean. Center first.

### More practice — PCA set, DIY 1

The covariance is already formed and the point is already centered.

$$
S=\begin{bmatrix}6&2\\2&3\end{bmatrix},\qquad
x=\begin{bmatrix}3\\1\end{bmatrix}.
$$

Find both principal directions, the fraction of variance kept by the first component, and the one-component reconstruction of $x$.

**Check.** Eigenvalues $7$ and $2$, from $\lambda^2-9\lambda+14=0$.

$$
b_1=\frac{1}{\sqrt{5}}\begin{bmatrix}2\\1\end{bmatrix},\qquad
b_2=\frac{1}{\sqrt{5}}\begin{bmatrix}1\\-2\end{bmatrix}.
$$

The first component keeps $7/9$ of the variance. The coordinate is $7/\sqrt{5}$, and the reconstruction is $\begin{bmatrix}14/5\\7/5\end{bmatrix}$.

---

## 10. Linear classifiers

### What is going on

A linear classifier scores a point and reads the sign.

$$
s(x)=w^\mathsf{T}x+b.
$$

$s(x)=0$ is the decision boundary. It is a line in $\mathbb{R}^2$ and a hyperplane in higher dimension.

```text
        s > 0          w points to the positive side
           ·
    ·      |      ·
           |  w
    -------+-------> 
           |
        s < 0
```

Take two points on the boundary. Their difference $x_a-x_b$ lies inside the boundary, and $w^\mathsf{T}(x_a-x_b)=0$. So $w$ is a normal vector. The bias $b$ slides the boundary off the origin. The unit normal is $w/\|w\|$, and the signed distance from a point $x$ to the boundary is

$$
\frac{w^\mathsf{T}x+b}{\|w\|}.
$$

The absolute value is the ordinary distance.

A score with no bias, $w^\mathsf{T}x$, has a boundary through the origin. If one class centre is a positive multiple of the other, every such score gives them the same sign. The bias is what makes the boundary able to sit between them.

### Solved — Lectures 9 and 12

Two centres: $p=\begin{bmatrix}2\\2\end{bmatrix}$ and $q=\begin{bmatrix}6\\6\end{bmatrix}=3p$.

Any homogeneous score satisfies $w^\mathsf{T}q=3w^\mathsf{T}p$. The two numbers are positive multiples, so they cannot have opposite signs unless both are zero. No line through the origin separates them.

The boundary $x_1+x_2-8=0$ has

$$
w=\begin{bmatrix}1\\1\end{bmatrix},\qquad b=-8.
$$

$$
s(p)=2+2-8=-4<0,\qquad s(q)=6+6-8=4>0.
$$

They fall on opposite sides. Two points on the line are $(2,6)$ and $(5,3)$. Their difference is $\begin{bmatrix}-3\\3\end{bmatrix}$, and

$$
\begin{bmatrix}1&1\end{bmatrix}\begin{bmatrix}-3\\3\end{bmatrix}=0.
$$

So $w$ is normal to the boundary. $\|w\|=\sqrt{2}$, and both centres sit at distance $4/\sqrt{2}=2\sqrt{2}$ from the line, on opposite sides.

### Practice

**1.** The boundary is $2x_1-x_2+1=0$. Write $w$ and $b$. Compute the signed distance from $\begin{bmatrix}1\\1\end{bmatrix}$ and from $\begin{bmatrix}0\\3\end{bmatrix}$. Which side of the line is each point on?

**2.** Class centres $p=\begin{bmatrix}1\\0\end{bmatrix}$ and $q=\begin{bmatrix}-2\\0\end{bmatrix}$. Does $w^\mathsf{T}x$ with no bias have a chance of separating them? If yes, give one $w$ that does. If you then add a bias, give one boundary that puts the origin on the same side as $p$.

**Check.**

1. $w=\begin{bmatrix}2\\-1\end{bmatrix}$, $b=1$, $\|w\|=\sqrt{5}$. Signed distances: $(2-1+1)/\sqrt{5}=2/\sqrt{5}$ and $(0-3+1)/\sqrt{5}=-2/\sqrt{5}$. The first point is on the side $w$ points to. The second is on the other side.
2. $q$ is a negative multiple of $p$, so a homogeneous score can separate them. $w=\begin{bmatrix}1\\0\end{bmatrix}$ gives $s(p)=1>0$ and $s(q)=-2<0$. One biased boundary with the origin on $p$’s side: $x_1+0.5=0$ scores the origin at $+0.5$, scores $p$ at $1.5$, and scores $q$ at $-1.5$.

---

## 11. Optimization, the directional derivative, gradient descent

### What is going on

A loss is a number you chose to mean “bad fit.” Optimization does not choose the meaning. It moves the parameters so that number gets smaller.

Lecture 17’s chain:

```text
data → prediction → residual → squared loss → average loss J → gradient → step
```

The circulated syllabus stops at gradient descent and the directional derivative. Lecture 17’s last page points at convexity, Lagrange multipliers, and KKT as the next chapter. Those are not on the 10 Nov list.

```text
contours of J

        ↖ gradient, uphill, perpendicular to the contour
      · · ·
    ·       ·
      · · ·
        ↙ −gradient, downhill
```

The gradient is the column of partial derivatives. It points in the direction of steepest increase. The directional derivative along a unit vector $d$ is the ordinary slope you feel walking in direction $d$. Steepest ascent is the unit vector along the gradient. Steepest descent is the opposite direction. One step of gradient descent walks a controlled distance that way.

A point where the gradient is zero is stationary. It might be a minimum, a maximum, or a saddle. A zero gradient does not, by itself, prove a minimum. If the objective is a positive definite quadratic, the stationary point is the unique global minimum. That is the PSD/PD fact from earlier, applied to the Hessian.

The update formula does not change with how much data you use. A batch step builds $\nabla J$ from every training pair, then steps once. A stochastic step builds the gradient from one pair. A mini-batch uses a small group. Same line $x\leftarrow x-\eta\nabla J$. Only the gradient changes.

### Formulas — Lecture 17

Residual and the objective used in the lecture, for a model $\hat y_n(w)$:

$$
r_n=\hat y_n-y_n,\qquad
J(w)=\frac1N\sum_{n=1}^N \frac12 r_n^2.
$$

The factor $\tfrac12$ cancels a $2$ from the derivative. Summing without the $1/N$, or without the $\tfrac12$, moves the minimizer by nothing and multiplies the gradient by a constant. The learning rate has to match the convention you actually differentiated.

$$
\nabla f(x)=\begin{bmatrix}\partial f/\partial x_1\\\vdots\\\partial f/\partial x_d\end{bmatrix}.
$$

First-order prediction of a small step $\Delta$:

$$
f(x+\Delta)\approx f(x)+\nabla f(x)^\mathsf{T}\Delta.
$$

Directional derivative, with $\|d\|=1$:

$$
D_d f(x)=\nabla f(x)^\mathsf{T}d.
$$

Among unit vectors the maximum value is $\|\nabla f\|$, at $d=\nabla f/\|\nabla f\|$. The minimum value is $-\|\nabla f\|$, at $d=-\nabla f/\|\nabla f\|$. If the gradient is zero, every directional derivative is zero.

Gradient descent, learning rate $\eta_k>0$:

$$
x_{k+1}=x_k-\eta_k\nabla f(x_k).
$$

One step with $\Delta=-\eta\nabla f$ changes the function, to first order, by $-\eta\|\nabla f\|^2$. If the gradient is not zero and $\eta$ is small enough, the value goes down. The algorithm does not jump to the answer. It produces a sequence.

For a quadratic $f(x)=\tfrac12 x^\mathsf{T}Qx+c^\mathsf{T}x$ with $Q$ symmetric, $\nabla f=Qx+c$. If $Q$ is PD, the only stationary point $Qx+c=0$ is the global minimizer.

### Solved — the lecture’s energy calibration

Operating times $x=1$ and $x=2$, measured energies $y=2$ and $y=5$. Model $\hat y=wx$. No single $w$ hits both points: the first measurement wants $w=2$, the second wants $w=2.5$.

$$
J(w)=\frac14\Big[(w-2)^2+(2w-5)^2\Big]
=\frac14(5w^2-24w+29)
=\frac54\Big(w-\frac{12}{5}\Big)^2+\frac{1}{20}.
$$

The bottom of the bowl is $w^\star=12/5=2.4$, and $J(w^\star)=0.05$.

The 19 Oct board wrote $J=\frac12\big[(w-2)^2+(2w-5)^2\big]$ and boxed $w=7/3$. Differentiating that expression gives $5w-12$, so the stationary point is still $w=12/5=2.4$. The boxed $7/3$ is what appears if the chain rule skips the factor $2$ inside $(2w-5)$. Use $2.4$.

Differentiate the average of squares:

$$
J'(w)=\frac12(w-2)+(2w-5)=\frac52 w-6.
$$

At $w=1$, $J'(1)=-3.5$. The negative gradient points toward larger $w$. One step with $\eta=0.2$:

$$
w_1=1-0.2(-3.5)=1.7.
$$

$J'(1.7)=-1.75$, so

$$
w_2=1.7-0.2(-1.75)=2.05.
$$

The sequence is walking toward $2.4$. It has not arrived after two steps. A larger $\eta$ walks faster until it overshoots; $\eta=1$ from $w=1$ gives $w=1-1\cdot(-3.5)=4.5$, which is on the other side of $2.4$ and higher up the bowl.

### Solved — directional derivative, Lecture 17

$$
f(x_1,x_2)=x_1^2+4x_2^2,\qquad p=\begin{bmatrix}2\\0.5\end{bmatrix}.
$$

$$
\nabla f=\begin{bmatrix}2x_1\\8x_2\end{bmatrix},\qquad
\nabla f(p)=\begin{bmatrix}4\\4\end{bmatrix}.
$$

Along the unit vector $d=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\end{bmatrix}$,

$$
\nabla f(p)^\mathsf{T}d=\frac{4-4}{\sqrt{2}}=0.
$$

That direction is tangent to the contour. The slope is zero to first order. The steepest ascent direction is

$$
\frac{\nabla f(p)}{\|\nabla f(p)\|}=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix},
$$

and the directional derivative there is $\|\nabla f(p)\|=\sqrt{32}=4\sqrt{2}$. Steepest descent is the opposite unit vector, with slope $-4\sqrt{2}$.

### Practice

**1.** Lecture 17’s one-variable drill. Minimize $f(x)=(x-3)^2$ by gradient descent from $x_0=0$ with $\eta=0.1$. Compute $x_1$ and $x_2$. Name the minimizer, and say whether two steps have reached it.

**2.** $f(x_1,x_2)=x_1^2+3x_1x_2+2x_2^2$. Compute $\nabla f$ at $\begin{bmatrix}1\\2\end{bmatrix}$. Take one gradient step with $\eta=0.1$. Then classify the stationary point: solve $\nabla f=0$, and decide from the Hessian whether it is a minimum. The Hessian is the symmetric matrix of second derivatives, $\begin{bmatrix}2&3\\3&4\end{bmatrix}$.

**Check.**

1. $f'(x)=2(x-3)$. $x_1=0-0.1\cdot(-6)=0.6$. $x_2=0.6-0.1\cdot(2(0.6-3))=1.08$. The minimizer is $x=3$. Two steps have only started the walk.
2. $\nabla f(1,2)=\begin{bmatrix}8\\11\end{bmatrix}$. The new point is $\begin{bmatrix}1\\2\end{bmatrix}-0.1\begin{bmatrix}8\\11\end{bmatrix}=\begin{bmatrix}0.2\\0.9\end{bmatrix}$. The only stationary point is $(0,0)$. Leading minors of the Hessian: $2>0$ and $\det=8-9=-1<0$, so the Hessian is indefinite and $(0,0)$ is a saddle, not a minimum.

---

## Morning of the paper

Write these from memory before you open this file. If a line will not come, that topic is the one to reread.

1. $Ax$ is a mix of the columns. Multiplier $a_{ik}/a_{kk}$. Zero pivot: swap if something sits below, otherwise a free variable or the row $0=d$.
2. $L$ stores multipliers. $E$ stores minus the multipliers. Last $E$ on the left. $[A\mid I]\to[I\mid A^{-1}]$. The $2\times 2$ formula has $1/(ad-bc)$ and the swapped diagonal.
3. Span means every combination. A basis spans and is independent. Dimension is the size of a basis. Rank is $\dim C(A)$, equal to the pivot count. $\dim N(A)=n-r$. Column basis: original pivot columns. Complete solution $x_p+x_n$.
4. Quarter turn $\begin{bmatrix}0&-1\\1&0\end{bmatrix}$. Mirror $y=x$ is $\begin{bmatrix}0&1\\1&0\end{bmatrix}$. Projection onto the $x$-axis is $\begin{bmatrix}1&0\\0&0\end{bmatrix}$, and it squares to itself.
5. Normal equation $A^\mathsf{T}A\hat x=A^\mathsf{T}b$. Error perpendicular to every column. Gram–Schmidt subtracts $(q_i^\mathsf{T}a_j)q_i$.
6. $2\times 2$ eigenvalues from $\lambda^2-(\operatorname{tr})\lambda+\det=0$. Symmetric and every $\lambda>0$ means PD. Symmetric and every $\lambda\ge 0$ means PSD. For $2\times 2$, test $a>0$ and $ac>b^2$.
7. SVD: $A=U\Sigma V^\mathsf{T}$, $\sigma_i=\sqrt{\lambda_i(A^\mathsf{T}A)}$, $u_i=Av_i/\sigma_i$ when $\sigma_i>0$. Rank equals the number of nonzero $\sigma$.
8. PCA: center, then the covariance. Lecture 16 uses $S=\frac1N XX^\mathsf{T}$. The class notebook uses $N-1$. Directions and the variance fraction are the same; the numerical eigenvalues are not. $z=B^\mathsf{T}x$, reconstruction $Bz$. The fraction is the sum of kept eigenvalues over the trace.
9. Classifier $w^\mathsf{T}x+b=0$. The vector $w$ is the normal. No bias means the boundary is forced through the origin.
10. Directional derivative $\nabla f^\mathsf{T}d$. One update $x\leftarrow x-\eta\nabla f$.
