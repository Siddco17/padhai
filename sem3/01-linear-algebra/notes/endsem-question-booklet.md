---
tags: [course/la, endsem, practice]
aliases: [LA question booklet]
---
                            
# Linear Algebra — question booklet

If the formulas on this page show as raw `\\mathsf` or `neq`, open [endsem-question-booklet.html](endsem-question-booklet.html) in a browser.

Two questions of each type. **A is worked.** **B is for you.** The solution of B is printed after the question, so cover it until you have an answer.

The order is the likely exam order: least squares and the four subspaces first, then eigenvalues, SVD, and Gram–Schmidt, then elimination, PCA, maps, classifiers, and one gradient step. The questions are from the practice sets, the question-bank style drills, and the post-mid class notebook.

---

## 1. Least squares

### 1A — worked

Cost of publication $b$ and number of books $t$ at three observations: $(t,b)=(-1,1)$, $(1,1)$, $(2,3)$. Fit $b=Ct+D$ and find the errors. (Class notebook, 22 Sep.)

The model puts the times in column 1 and a column of ones in column 2.

$$
A=\begin{bmatrix}-1&1\\1&1\\2&1\end{bmatrix},\qquad
x=\begin{bmatrix}C\\D\end{bmatrix},\qquad
b=\begin{bmatrix}1\\1\\3\end{bmatrix}.
$$

Column check: $-a+b=1$, $a+b=1$ would force $a=0$, $b=1$, and then $2a+b=1\neq 3$. So $b$ is not in $C(A)$. Use the normal equation $A^\mathsf{T}A\,\hat x=A^\mathsf{T}b$.

$$
A^\mathsf{T}A=\begin{bmatrix}6&2\\2&3\end{bmatrix},\qquad
A^\mathsf{T}b=\begin{bmatrix}6\\5\end{bmatrix}.
$$

$\det=14$.

$$
(A^\mathsf{T}A)^{-1}=\frac{1}{14}\begin{bmatrix}3&-2\\-2&6\end{bmatrix}.
$$

$$
\hat x=\frac{1}{14}\begin{bmatrix}3&-2\\-2&6\end{bmatrix}\begin{bmatrix}6\\5\end{bmatrix}
=\frac{1}{14}\begin{bmatrix}8\\18\end{bmatrix}
=\begin{bmatrix}4/7\\9/7\end{bmatrix}.
$$

So $b=\dfrac{4}{7}t+\dfrac{9}{7}$.

$$
p=A\hat x=\begin{bmatrix}-1&1\\1&1\\2&1\end{bmatrix}\begin{bmatrix}4/7\\9/7\end{bmatrix}
=\begin{bmatrix}5/7\\13/7\\17/7\end{bmatrix},\qquad
e=b-p=\begin{bmatrix}2/7\\-6/7\\4/7\end{bmatrix}.
$$

Check $A^\mathsf{T}e=0$: $\frac{2}{7}-\frac{6}{7}+\frac{8}{7}=0$ against the first column, and $\frac{2}{7}-\frac{6}{7}+\frac{4}{7}=0$ against the second.

### 1B — you solve

Fit $b=C+Dt$ to $(t,b)=(1,1)$, $(2,3)$, $(3,2)$. Find $\hat C$, $\hat D$, the projection $p$, and the error $e$. Check $A^\mathsf{T}e=0$.

### Solution 1B

$$
A=\begin{bmatrix}1&1\\1&2\\1&3\end{bmatrix},\qquad
b=\begin{bmatrix}1\\3\\2\end{bmatrix},\qquad
A^\mathsf{T}A=\begin{bmatrix}3&6\\6&14\end{bmatrix},\qquad
A^\mathsf{T}b=\begin{bmatrix}6\\13\end{bmatrix}.
$$

$C+2D=2$ and $6C+14D=13$. Then $C=2-2D$, so $6(2-2D)+14D=13$, hence $D=\tfrac12$ and $C=1$.

$$
p=\begin{bmatrix}3/2\\2\\5/2\end{bmatrix},\qquad
e=\begin{bmatrix}-1/2\\1\\-1/2\end{bmatrix}.
$$

$A^\mathsf{T}e=\begin{bmatrix}0\\0\end{bmatrix}$.

---

## 2. Projection onto a subspace

### 2A — worked

Practice set, Gram–Schmidt, Problem 5. Project

$$
x=\begin{bmatrix}2\\-1\\0\end{bmatrix}
$$

onto $U=\operatorname{span}\{a_1,a_2\}$ with

$$
a_1=\begin{bmatrix}1\\1\\0\end{bmatrix},\qquad
a_2=\begin{bmatrix}1\\0\\1\end{bmatrix}.
$$

Find $p$, the residual, and the distance from $x$ to $U$.

Orthonormalise first. $q_1=a_1/\sqrt{2}$.

$$
q_1^\mathsf{T}a_2=\frac{1}{\sqrt{2}},\qquad
\tilde q_2=a_2-\frac12 a_1=\begin{bmatrix}1/2\\-1/2\\1\end{bmatrix}.
$$

The same direction is $(1,-1,2)$, length $\sqrt{6}$, so $q_2=(1,-1,2)/\sqrt{6}$.

$$
q_1^\mathsf{T}x=\frac{1}{\sqrt{2}},\qquad
q_2^\mathsf{T}x=\frac{2+1+0}{\sqrt{6}}=\frac{3}{\sqrt{6}}=\sqrt{\frac{3}{2}}.
$$

$$
p=(q_1^\mathsf{T}x)q_1+(q_2^\mathsf{T}x)q_2
=\frac12\begin{bmatrix}1\\1\\0\end{bmatrix}
+\frac{3}{6}\begin{bmatrix}1\\-1\\2\end{bmatrix}
=\begin{bmatrix}1/2\\1/2\\0\end{bmatrix}
+\begin{bmatrix}1/2\\-1/2\\1\end{bmatrix}
=\begin{bmatrix}1\\0\\1\end{bmatrix}.
$$

$$
e=x-p=\begin{bmatrix}1\\-1\\-1\end{bmatrix}.
$$

Distance $\|e\|=\sqrt{3}$. And $a_1^\mathsf{T}e=1-1=0$, $a_2^\mathsf{T}e=1+0-1=0$.

The same $p$ comes from $B(B^\mathsf{T}B)^{-1}B^\mathsf{T}x$ with $B=\begin{bmatrix}a_1&a_2\end{bmatrix}$. The coefficients are $(0,1)$: $0\cdot a_1+1\cdot a_2=p$.

### 2B — you solve

Project $b=\begin{bmatrix}2\\0\end{bmatrix}$ onto the line through $a=\begin{bmatrix}1\\1\end{bmatrix}$. Find $p$ and the residual, and check that the residual is perpendicular to $a$. (Lecture 13.)

### Solution 2B

$$
\hat x=\frac{a^\mathsf{T}b}{a^\mathsf{T}a}=\frac{2}{2}=1,\qquad
p=\begin{bmatrix}1\\1\end{bmatrix},\qquad
e=\begin{bmatrix}1\\-1\end{bmatrix}.
$$

$a^\mathsf{T}e=0$.

---

## 3. Complete solution, $x_p$ plus the nullspace

### 3A — worked

Practice Set 2, Problem 6.

$$
\begin{bmatrix}1&0&1\\0&1&1\end{bmatrix}
\theta
=\begin{bmatrix}3\\2\end{bmatrix}.
$$

Give the full family. Then compare the predictions of two exact solutions on the new row $\phi_{\text{new}}^\mathsf{T}=\begin{bmatrix}1&1&0\end{bmatrix}$.

The equations are $\theta_1+\theta_3=3$ and $\theta_2+\theta_3=2$. Columns 1 and 2 are pivot columns. $\theta_3$ is free. Set it to $0$:

$$
\theta_p=\begin{bmatrix}3\\2\\0\end{bmatrix}.
$$

For the nullspace, set $\theta_3=1$. Then $\theta_1=-1$ and $\theta_2=-1$.

$$
\theta=\begin{bmatrix}3\\2\\0\end{bmatrix}
+t\begin{bmatrix}-1\\-1\\1\end{bmatrix}
=\begin{bmatrix}3-t\\2-t\\t\end{bmatrix}.
$$

Rank $2$, three columns, nullity $1$.

At $t=0$, $\theta=(3,2,0)$ and the new prediction is $3+2=5$. At $t=1$, $\theta=(2,1,1)$ and the new prediction is $2+1=3$. Both satisfy the original two equations. They disagree on the new row because $\phi_{\text{new}}$ is not perpendicular to the nullspace vector: $1+1+0=2\neq 0$.

### 3B — you solve

Practice Set 2, Problem 5. The first pivot is zero. Solve

$$
\begin{bmatrix}0&1&2\\1&1&1\\2&1&3\end{bmatrix}
\theta
=\begin{bmatrix}1\\2\\6\end{bmatrix}.
$$

### Solution 3B

Swap rows 1 and 2, then clear column 1 and column 2. The reduced system is

$$
\theta_1+\theta_2+\theta_3=2,\qquad \theta_2+2\theta_3=1,\qquad 3\theta_3=3.
$$

So $\theta_3=1$, $\theta_2=-1$, $\theta_1=2$.

$$
\theta=\begin{bmatrix}2\\-1\\1\end{bmatrix}.
$$

Three pivots, no free variable, one solution.

---

## 4. Rank, image, kernel, one-to-one, onto

### 4A — worked

Practice Set 2, Problem 19.

$$
A=\begin{bmatrix}1&0&1&2\\0&1&1&1\\1&1&2&3\end{bmatrix}.
$$

Find the rank, a basis of the image, a basis of the kernel, and say whether $T(x)=Ax$ is one-to-one and whether it is onto.

Row 3 is row 1 plus row 2, and the right-hand side is not in play because this is the matrix alone. Columns 1 and 2 are not multiples, so they are independent. Column 3 is column 1 plus column 2. Column 4 is $2\cdot$(column 1) plus column 2. Rank is $2$.

$$
\operatorname{image}=\operatorname{span}\left\{
\begin{bmatrix}1\\0\\1\end{bmatrix},
\begin{bmatrix}0\\1\\1\end{bmatrix}
\right\}.
$$

That is a plane in $\mathbb{R}^3$, so $T$ is not onto. From the dependencies,

$$
N(A)=\operatorname{span}\left\{
\begin{bmatrix}-1\\-1\\1\\0\end{bmatrix},
\begin{bmatrix}-2\\-1\\0\\1\end{bmatrix}
\right\}.
$$

Nullity $2$. Rank–nullity: $2+2=4$. The kernel is not $\{0\}$, so $T$ is not one-to-one. Domain $\mathbb{R}^4$, codomain $\mathbb{R}^3$.

### 4B — you solve

Practice Set 2, Problem 23. For each matrix, state the rank, the nullity, and whether the map is one-to-one and onto.

$$
A=\begin{bmatrix}1&0\\0&1\\1&1\end{bmatrix},\qquad
B=\begin{bmatrix}1&0&1\\0&1&1\end{bmatrix},\qquad
C=\begin{bmatrix}1&1\\1&-1\end{bmatrix}.
$$

### Solution 4B

$A$ is $3\times 2$, rank $2$, nullity $0$. One-to-one, not onto.

$B$ is $2\times 3$, rank $2$, nullity $1$. Onto, not one-to-one. A nullspace basis vector is $(-1,-1,1)$.

$C$ is $2\times 2$, determinant $-2\neq 0$, rank $2$, nullity $0$. One-to-one and onto, hence invertible.

---

## 5. Eigenvalues and diagonalization

### 5A — worked

Gram–Schmidt and EVD practice, Problem 8.

$$
A=\begin{bmatrix}1&1&1\\0&2&1\\0&0&3\end{bmatrix}.
$$

Find the eigenvalues, a basis of each eigenspace, and $P$, $D$ with $A=PDP^{-1}$.

$A$ is triangular, so the eigenvalues are the diagonal entries $1$, $2$, $3$. They are distinct, so $A$ is diagonalizable, and $P$ need not be orthogonal because $A$ is not symmetric.

$\lambda=1$: $A-I=\begin{bmatrix}0&1&1\\0&1&1\\0&0&2\end{bmatrix}$. Then $z=0$ and $y=0$, so $E_1=\operatorname{span}\{(1,0,0)\}$.

$\lambda=2$: $A-2I=\begin{bmatrix}-1&1&1\\0&0&1\\0&0&1\end{bmatrix}$. Then $z=0$ and $y=x$, so $E_2=\operatorname{span}\{(1,1,0)\}$.

$\lambda=3$: $A-3I=\begin{bmatrix}-2&1&1\\0&-1&1\\0&0&0\end{bmatrix}$. Then $z=y$ and $x=y$, so $E_3=\operatorname{span}\{(1,1,1)\}$.

$$
P=\begin{bmatrix}1&1&1\\0&1&1\\0&0&1\end{bmatrix},\qquad
D=\begin{bmatrix}1&0&0\\0&2&0\\0&0&3\end{bmatrix},\qquad
P^{-1}=\begin{bmatrix}1&-1&0\\0&1&-1\\0&0&1\end{bmatrix}.
$$

$A^k=PD^kP^{-1}$, and $D^k=\operatorname{diag}(1,2^k,3^k)$.

### 5B — you solve

Same practice set, Problem 9.

$$
A=\begin{bmatrix}2&1&0\\0&2&1\\0&0&2\end{bmatrix}.
$$

Find the eigenvalue, the dimension of its eigenspace, and decide whether $A$ is diagonalizable.

### Solution 5B

$A$ is triangular, so the only eigenvalue is $2$, with algebraic multiplicity $3$.

$$
A-2I=\begin{bmatrix}0&1&0\\0&0&1\\0&0&0\end{bmatrix}
$$

forces the second and third coordinates to be $0$. The eigenspace is $\operatorname{span}\{(1,0,0)\}$, dimension $1$. Geometric multiplicity $1$ is less than algebraic multiplicity $3$, so $A$ is not diagonalizable. Gram–Schmidt cannot invent the missing eigenvectors. They are not there.

---

## 6. Positive definite, semidefinite, saddle

### 6A — worked

For $f=ax^2+2bxy+cy^2$, the matrix is $\begin{bmatrix}a&b\\b&c\end{bmatrix}$. Classify

$$
A_1=\begin{bmatrix}2&1\\1&2\end{bmatrix},\qquad
A_2=\begin{bmatrix}5&6\\6&7\end{bmatrix}.
$$

$A_1$: $a=2>0$ and $ac-b^2=4-1=3>0$, so positive definite. Eigenvalues $3$ and $1$, both positive. The same fact: $x^\mathsf{T}A_1x=(x_1+x_2)^2+x_1^2+x_2^2>0$ for $x\neq 0$.

$A_2$: $a=5>0$ but $ac-b^2=35-36=-1<0$, so indefinite. One positive eigenvalue and one negative. A vector with a negative form is $(6,-5)$: $A_2(6,-5)=(0,1)$ and the form equals $-5$.

### 6B — you solve

Classify each matrix. Do not compute the eigenvalues unless the $2\times 2$ test is tied.

$$
B_1=\begin{bmatrix}2&2\\2&1\end{bmatrix},\qquad
B_2=\begin{bmatrix}0&1\\1&0\end{bmatrix},\qquad
B_3=\begin{bmatrix}1&3\\3&5\end{bmatrix}.
$$

$B_1$ is the matrix of $2x^2+4xy+y^2$. $B_2$ is the matrix of $2xy$. (Class notebook.)

### Solution 6B

$B_1$: $a=2>0$ and $ac-b^2=2-4<0$. Saddle.

$B_2$: $ac-b^2=-1<0$. Saddle. Eigenvalues $1$ and $-1$.

$B_3$: $a=1>0$ and $\det=5-9=-4<0$. Indefinite, not positive definite.

---

## 7. Singular value decomposition

### 7A — worked

SVD practice, Problem 1.

$$
A=\begin{bmatrix}1&0\\1&1\\0&1\end{bmatrix}.
$$

$$
A^\mathsf{T}A=\begin{bmatrix}2&1\\1&2\end{bmatrix}.
$$

Eigenvalues $3$ and $1$, so $\sigma_1=\sqrt{3}$ and $\sigma_2=1$. Both positive, so the rank is $2$ and $N(A)=\{0\}$.

$$
v_1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix},\qquad
v_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\end{bmatrix}.
$$

$$
Av_1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\2\\1\end{bmatrix},\qquad
u_1=\frac{Av_1}{\sqrt{3}}=\frac{1}{\sqrt{6}}\begin{bmatrix}1\\2\\1\end{bmatrix}.
$$

$$
Av_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\0\\-1\end{bmatrix},\qquad
u_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\0\\-1\end{bmatrix}.
$$

One unit vector orthogonal to both, for the left nullspace:

$$
u_3=\frac{1}{\sqrt{3}}\begin{bmatrix}-1\\1\\-1\end{bmatrix}.
$$

$$
\Sigma=\begin{bmatrix}\sqrt{3}&0\\0&1\\0&0\end{bmatrix}.
$$

$C(A)=\operatorname{span}\{u_1,u_2\}$ and $N(A^\mathsf{T})=\operatorname{span}\{u_3\}$.

### 7B — you solve

SVD practice, Problem 2.

$$
A=\begin{bmatrix}1&0&1\\0&1&1\end{bmatrix}.
$$

Find the singular values, a full SVD, the rank, and a basis of the nullspace. Give two different inputs with the same output.

### Solution 7B

$$
A^\mathsf{T}A=\begin{bmatrix}1&0&1\\0&1&1\\1&1&2\end{bmatrix}.
$$

Eigenvalues $3$, $1$, $0$. So $\sigma_1=\sqrt{3}$, $\sigma_2=1$, $\sigma_3=0$. Rank $2$.

$$
v_1=\frac{1}{\sqrt{6}}\begin{bmatrix}1\\1\\2\end{bmatrix},\quad
v_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\\0\end{bmatrix},\quad
v_3=\frac{1}{\sqrt{3}}\begin{bmatrix}1\\1\\-1\end{bmatrix}.
$$

$$
u_1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix},\qquad
u_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\end{bmatrix}.
$$

$$
U=\frac{1}{\sqrt{2}}\begin{bmatrix}1&1\\1&-1\end{bmatrix},\qquad
\Sigma=\begin{bmatrix}\sqrt{3}&0&0\\0&1&0\end{bmatrix}.
$$

$N(A)=\operatorname{span}\{v_3\}$. The inputs $v_3$ and $0$ both give output $0$. Any $x$ and $x+v_3$ have the same output, because $A v_3=0$.

---

## 8. Gram–Schmidt

### 8A — worked

Gram–Schmidt practice, Problem 1.

$$
a_1=\begin{bmatrix}1\\1\\0\end{bmatrix},\quad
a_2=\begin{bmatrix}1\\0\\1\end{bmatrix},\quad
a_3=\begin{bmatrix}1\\1\\1\end{bmatrix}.
$$

$q_1=(1,1,0)/\sqrt{2}$.

$q_1^\mathsf{T}a_2=1/\sqrt{2}$, so

$$
\tilde q_2=\begin{bmatrix}1/2\\-1/2\\1\end{bmatrix},
$$

and $q_2=(1,-1,2)/\sqrt{6}$.

$q_1^\mathsf{T}a_3=\sqrt{2}$ and $q_2^\mathsf{T}a_3=2/\sqrt{6}$, so

$$
\tilde q_3=\begin{bmatrix}-1/3\\1/3\\1/3\end{bmatrix},\qquad
q_3=\frac{1}{\sqrt{3}}\begin{bmatrix}-1\\1\\1\end{bmatrix}.
$$

The three $q_i$ are orthonormal and span $\mathbb{R}^3$, the same space as $a_1,a_2,a_3$, because those three were independent. Gram–Schmidt changes the basis, not the span.

### 8B — you solve

Same set, DIY 1.

$$
a_1=\begin{bmatrix}1\\1\\1\end{bmatrix},\quad
a_2=\begin{bmatrix}1\\1\\-1\end{bmatrix},\quad
a_3=\begin{bmatrix}1\\-1\\0\end{bmatrix}.
$$

Find $q_1,q_2,q_3$.

### Solution 8B

$q_1=(1,1,1)/\sqrt{3}$.

The component of $a_2$ along $q_1$ is $1/\sqrt{3}$, so

$$
\tilde q_2=\begin{bmatrix}2/3\\2/3\\-4/3\end{bmatrix},\qquad
q_2=\frac{1}{\sqrt{6}}\begin{bmatrix}1\\1\\-2\end{bmatrix}.
$$

Then $\tilde q_3=(1,-1,0)$ is already orthogonal to both, and

$$
q_3=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\\0\end{bmatrix}.
$$

---

## 9. Inverse

### 9A — worked

Practice Set 2, Problem 11.

$$
A=\begin{bmatrix}1&2\\3&5\end{bmatrix}.
$$

$ad-bc=-1$.

$$
A^{-1}=\begin{bmatrix}-5&2\\3&-1\end{bmatrix}.
$$

Check the first column of $AA^{-1}$: $1\cdot(-5)+2\cdot 3=1$ and $3\cdot(-5)+5\cdot 3=0$.

Build the inverse only when you need every column of the solution. One system $Ax=b$ is faster by elimination.

### 9B — you solve

$$
A=\begin{bmatrix}2&1\\1&2\end{bmatrix}.
$$

Find $A^{-1}$. Then say what fails for $\begin{bmatrix}2&4\\1&2\end{bmatrix}$.

### Solution 9B

$ad-bc=3$.

$$
A^{-1}=\frac13\begin{bmatrix}2&-1\\-1&2\end{bmatrix}.
$$

The second matrix has determinant $0$. The second row is half the first, and $\begin{bmatrix}2\\-1\end{bmatrix}$ is a nonzero null vector. No inverse.

---

## 10. PCA

### 10A — worked

PCA practice, Problem 1. Use $S=\frac14 XX^\mathsf{T}$.

$$
y_1=\begin{bmatrix}4\\3\end{bmatrix},\;
y_2=\begin{bmatrix}3\\4\end{bmatrix},\;
y_3=\begin{bmatrix}1\\0\end{bmatrix},\;
y_4=\begin{bmatrix}0\\1\end{bmatrix}.
$$

Mean $\mu=(2,2)$. Centered columns:

$$
X=\begin{bmatrix}2&1&-1&-2\\1&2&-2&-1\end{bmatrix},\qquad
S=\begin{bmatrix}2.5&2\\2&2.5\end{bmatrix}.
$$

Eigenvalues $4.5$ and $0.5$.

$$
b_1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix},\qquad
b_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\end{bmatrix}.
$$

The first component keeps $4.5/5=0.9$ of the variance. The centered $y_1$ is $(2,1)$. Its score is $3/\sqrt{2}$, and the reconstruction in the original coordinates is

$$
\mu+\frac{3}{2}\begin{bmatrix}1\\1\end{bmatrix}=\begin{bmatrix}3.5\\3.5\end{bmatrix}.
$$

The error in centered coordinates is $\bigl(\tfrac12,-\tfrac12\bigr)$, parallel to $b_2$.

### 10B — you solve

PCA practice, DIY 1. The covariance is already formed, and $x$ is already centered.

$$
S=\begin{bmatrix}6&2\\2&3\end{bmatrix},\qquad
x=\begin{bmatrix}3\\1\end{bmatrix}.
$$

Find both principal directions, the fraction kept by the first, and the one-component reconstruction of $x$.

### Solution 10B

$\lambda^2-9\lambda+14=0$, so $\lambda=7$ and $\lambda=2$.

$$
b_1=\frac{1}{\sqrt{5}}\begin{bmatrix}2\\1\end{bmatrix},\qquad
b_2=\frac{1}{\sqrt{5}}\begin{bmatrix}1\\-2\end{bmatrix}.
$$

The first component keeps $7/9$. The score is $7/\sqrt{5}$, and the reconstruction is $\bigl(\tfrac{14}{5},\tfrac{7}{5}\bigr)$.

---

## 11. Rotation, reflection, projection

### 11A — worked

Write the matrices, and apply each to $(3,1)$.

Quarter turn counterclockwise:

$$
Q=\begin{bmatrix}0&-1\\1&0\end{bmatrix},\qquad
Q\begin{bmatrix}3\\1\end{bmatrix}=\begin{bmatrix}-1\\3\end{bmatrix}.
$$

$Q^\mathsf{T}Q=I$, so $Q^{-1}$ is the clockwise quarter turn. $Q^2=-I$.

Reflection in $y=x$:

$$
H=\begin{bmatrix}0&1\\1&0\end{bmatrix},\qquad
H\begin{bmatrix}3\\1\end{bmatrix}=\begin{bmatrix}1\\3\end{bmatrix}.
$$

$H^2=I$. Two pivots, invertible.

Projection onto the $x$-axis:

$$
P=\begin{bmatrix}1&0\\0&0\end{bmatrix},\qquad
P\begin{bmatrix}3\\1\end{bmatrix}=\begin{bmatrix}3\\0\end{bmatrix}.
$$

$P^2=P$. The nullspace is the $y$-axis, so $P$ is singular. A reflection flips. A projection squashes.

### 11B — you solve

1. Write the matrix of rotation by $45^\circ$ and apply it to $(1,0)$. What is the length of the result?
2. Let $H=\begin{bmatrix}1&0\\0&-1\end{bmatrix}$. Compute $H(2,5)$ and $H^2$. Is $H$ a reflection or a projection?

### Solution 11B

1. $\dfrac{1}{\sqrt{2}}\begin{bmatrix}1&-1\\1&1\end{bmatrix}$ sends $(1,0)$ to $\dfrac{1}{\sqrt{2}}(1,1)$, which has length $1$.

2. $H(2,5)=(2,-5)$ and $H^2=I$. This is reflection across the $x$-axis. It is invertible, so it is not a projection onto a smaller subspace.

---

## 12. Linear classifier

### 12A — worked

Practice Set 2, Problem 4. Centres $p=(2,2)$ and $q=(6,6)=3p$.

Any score $w^\mathsf{T}x$ with no bias has $w^\mathsf{T}q=3w^\mathsf{T}p$. The two numbers have the same sign unless both are zero. No line through the origin separates them.

The boundary $x_1+x_2-8=0$ has $w=(1,1)$ and $b=-8$.

$$
s(p)=-4<0,\qquad s(q)=4>0.
$$

Two points on the line are $(2,6)$ and $(5,3)$. Their difference is $(-3,3)$, and $w^\mathsf{T}(-3,3)=0$. So $w$ is normal to the boundary. Both centres sit at distance $4/\sqrt{2}=2\sqrt{2}$ from the line.

### 12B — you solve

The boundary is $2x_1-x_2+1=0$. Write $w$ and $b$. Find the signed distance from $(1,1)$ and from $(0,3)$. Which side is each point on?

### Solution 12B

$w=(2,-1)$, $b=1$, $\|w\|=\sqrt{5}$.

Signed distances: $(2-1+1)/\sqrt{5}=2/\sqrt{5}$ and $(0-3+1)/\sqrt{5}=-2/\sqrt{5}$.

$(1,1)$ is on the side $w$ points toward. $(0,3)$ is on the other side.

---

## 13. Gradient and directional derivative

### 13A — worked

Lecture 17. $f(x)=(x-3)^2$, start at $x_0=0$, step size $\eta=0.1$. Take two steps. Name the minimizer.

$f'(x)=2(x-3)$.

$$
x_1=0-0.1\cdot(-6)=0.6.
$$

$$
x_2=0.6-0.1\cdot\bigl(2(0.6-3)\bigr)=0.6+0.48=1.08.
$$

The minimizer is $x=3$. Two steps have only started the walk. The derivative is zero only at that point, so $x=3$ is stationary, and $f''=2>0$, so it is a minimum.

### 13B — you solve

Lecture 17. $f(x_1,x_2)=x_1^2+4x_2^2$ at $p=(2,0.5)$.

Find $\nabla f(p)$. Find the directional derivative along the unit vector $(1,-1)/\sqrt{2}$. Find the unit vector of steepest descent and the slope in that direction.

### Solution 13B

$\nabla f=(2x_1,\,8x_2)$, so $\nabla f(p)=(4,4)$.

Along $(1,-1)/\sqrt{2}$ the directional derivative is $(4-4)/\sqrt{2}=0$. That direction is tangent to the contour.

Steepest descent is $-(1,1)/\sqrt{2}$. The slope there is $-\|(4,4)\|=-4\sqrt{2}$.
