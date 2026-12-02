---
tags: [course/la, summary]
aliases: [LA summary, LA cold sheet]
---

# Linear Algebra — cold summary

Mon 23 Nov, 2–5 pm. The paper to study from is [[sem3/01-linear-algebra/notes/endsem-study-sheet|the endsem sheet]]. Read this page once if the subject is still a blank. Practice before that sheet existed: [[sem3/01-linear-algebra/notes/crash-course|the crash course]] and [[sem3/01-linear-algebra/notes/midsem-formulas|the formula sheet]].

## The whole subject

A **vector** is an ordered list of numbers, drawn as an arrow. A **matrix** $A$ is a machine that turns one vector into another: $Ax$ means “mix the columns of $A$, using the entries of $x$ as the weights.”

$$
Ax = x_1\,(\text{column 1}) + x_2\,(\text{column 2}) + \cdots
$$

Every topic in the course is a question about that mix.

| Question | Name |
|---|---|
| Which weights hit a target $b$? | Solve $Ax=b$ |
| Which targets can be hit at all? | Column space |
| Which weights do nothing? | Nullspace |
| $b$ is off the columns. What is the closest hit? | Least squares, a projection |
| Along which directions does the machine only stretch? | Eigenvectors |
| What are the stretch amounts of any matrix, even a rectangular one? | SVD |
| Which direction in a cloud of data has the most spread? | PCA |
| How do you walk downhill on a loss? | One gradient step |

## 1. What $Ax=b$ is

Two equations in two unknowns are two lines. The solution is the intersection. The same algebra, said with columns: find $x$ and $y$ so that

$$
x\begin{bmatrix}2\\1\end{bmatrix}+y\begin{bmatrix}-1\\1\end{bmatrix}=\begin{bmatrix}1\\5\end{bmatrix}.
$$

That system is $2x-y=1$, $x+y=5$, and the answer is $(2,3)$. A real linear system has no solution, one solution, or infinitely many. Two different solutions imply the whole line between them is also a solution.

**Elimination** is how you find the weights on paper. To kill the entry under a pivot, subtract (entry / pivot) times the pivot row from the lower row. Go left to right, top to bottom, then solve from the bottom up. A zero in the pivot slot with something nonzero underneath is a row swap. A whole row of zeros under the pivot is a missing pivot: either a free variable, or the row $0=1$, which means no solution.

The same row operations, done to the identity, are matrices $E$. Last operation sits on the left: $EA=U$. With no swaps, $A=LU$, and $L$ stores the multipliers under the diagonal. With a swap, permute first: $PA=LU$.

A square matrix has an inverse exactly when elimination produces a pivot in every column. Then there is exactly one $x$ for every $b$, and $x=A^{-1}b$. For $2\times 2$,

$$
\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1}=\frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}.
$$

If $ad-bc=0$, or if $Ax=0$ for some $x\neq 0$, there is no inverse. Solve one system by elimination. Building $A^{-1}$ is the long way.

## 2. The four rooms

Let $A$ be $m\times n$ with $r$ pivots. Rank $r$ is that pivot count. Row rank equals column rank.

| Room | Lives in | What sits there | Dimension |
|---|---|---|---|
| Column space $C(A)$ | $\mathbb{R}^m$ | every $Ax$; the targets you can hit | $r$ |
| Row space $C(A^T)$ | $\mathbb{R}^n$ | mixes of the rows | $r$ |
| Nullspace $N(A)$ | $\mathbb{R}^n$ | solutions of $Ax=0$ | $n-r$ |
| Left nullspace $N(A^T)$ | $\mathbb{R}^m$ | $y$ with $y^TA=0$ | $m-r$ |

A basis of the column space is the **original** columns that sit in pivot positions. Row operations change the columns, so you read the positions from $U$ and the vectors from $A$. A basis of the nullspace is one special solution per free variable: set that free variable to 1, the other free variables to 0, and solve for the pivot variables. Keep the minus signs.

The complete solution of a consistent system is one particular solution plus every nullspace vector:

$$
x = x_p + x_n.
$$

Set the free variables to 0 to get a convenient $x_p$. A row $0=d$ with $d\neq 0$ means stop: no solution.

A **subspace** contains 0 and is closed under addition and scaling. The nullspace always is. The solution set of $Ax=b$ with $b\neq 0$ is a shifted copy of the nullspace (an affine flat). It does not contain 0.

**Linear maps.** $T(x)=Ax$ sends 0 to 0. A shift $Ax+b$ with $b\neq 0$ is not linear. The columns of $A$ are where the standard basis vectors go. Full rank and tall ($m>n$, $r=n$): one-to-one, not onto. Full rank and wide ($m<n$, $r=m$): onto, not one-to-one. Square and $r=n$: both, and invertible.

In the plane, these are the maps you should recognise:

$$
R_\theta=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}
\quad\text{(counterclockwise rotation)}
$$

A reflection across an axis flips one coordinate and keeps the other. A projection onto the $x$-axis is $\begin{bmatrix}1&0\\0&0\end{bmatrix}$: it squares to itself, and it is singular because the whole $y$-direction is crushed to 0.

## 3. Closest point: projection and least squares

When $b$ is not in the column space, no $x$ satisfies $Ax=b$. The best $\hat x$ makes $A\hat x$ the closest point in that column space. The error $b-A\hat x$ is perpendicular to every column, which is the matrix sentence $A^T(b-A\hat x)=0$:

$$
A^TA\hat x = A^Tb.
$$

That is the normal equation. The projection matrix onto the columns is $P=A(A^TA)^{-1}A^T$, and $Pb=A\hat x$. Geometry and algebra are the same fact: least squares **is** projection.

A one-column matrix of all ones recovers the average: the closest constant to a list of numbers is their mean.

This is also [[Linear regression]] in [[FoML]], and the straight-line fit in [[MNI]]. Same arithmetic.

## 4. Eigenvalues

An eigenvector is a direction the matrix only stretches or flips, and the eigenvalue is the stretch factor:

$$
Av=\lambda v,\qquad (A-\lambda I)v=0.
$$

For $2\times 2$, the trace $a+d$ and the determinant $ad-bc$ build the quadratic

$$
\lambda^2-(a+d)\lambda+(ad-bc)=0.
$$

Each root $\lambda$ goes back into $(A-\lambda I)v=0$. A zero row there means a free variable: pick 1, and solve for the other entry. The vector is defined up to scale. $(2,4)$ and $(1,2)$ are the same direction.

If $A$ is symmetric it has a full set of perpendicular eigenvectors, and $A=Q\Lambda Q^T$ with $Q^{-1}=Q^T$.

**Positive semidefinite:** symmetric, and every $\lambda\ge 0$. Then $x^TAx\ge 0$ for every $x$. **Positive definite:** symmetric, and every $\lambda>0$. A covariance matrix is positive semidefinite. That is why PCA’s stretches are variances, which cannot be negative.

## 5. Perpendicular bases, SVD, PCA

**Gram–Schmidt** turns independent vectors into perpendicular ones. Keep $a_1$. Replace $a_2$ by $a_2$ minus its projection onto $a_1$:

$$
\operatorname{proj}_u v=\frac{v\cdot u}{u\cdot u}\,u.
$$

Continue, subtracting the projection onto every vector you already kept. Divide each result by its length to make them unit length.

**SVD** does this job for any $m\times n$ matrix, square or not:

$$
A=U\Sigma V^T.
$$

$\Sigma$ is diagonal with nonnegative entries $\sigma_i$, the singular values. They are the square roots of the eigenvalues of $A^TA$. Columns of $V$ are orthonormal eigenvectors of $A^TA$. Columns of $U$ are orthonormal eigenvectors of $AA^T$. On the paper, shapes and the sentence are the marks: $\Sigma$ diagonal and nonnegative, $U$ and $V$ orthonormal. A full $3\times 3$ SVD is optional.

**PCA.** Center the data (subtract the mean of each coordinate). The first right singular vector of that centered matrix is the direction of largest variance. Keep the first few if you want a short description of the cloud. [[PCA]] in FoML is this paragraph.

A **linear classifier** scores a point by $w\cdot x+b$. The boundary is the plane perpendicular to $w$. Points on one side are one class, points on the other side the other. Fitting $w$ is an optimization problem, which is the next block.

## 6. One step downhill

A loss $L(\theta)$ is a number you want small. The **gradient** $\nabla L$ points in the direction of steepest increase. The directional derivative in a unit direction $u$ is $\nabla L\cdot u$. Steepest ascent is $u$ along the gradient; steepest descent is the opposite direction.

One step of [[Gradient descent]]:

$$
\theta \leftarrow \theta-\alpha\nabla L(\theta).
$$

$\alpha$ is the step size. A made-up one-variable loss is enough to practise: if $L(\theta)=\theta^2$ and $\theta=3$, $\alpha=0.1$, then $\nabla L=6$ and the new $\theta$ is $3-0.6=2.4$.

## Morning card

1. $Ax$ is a mix of the columns. Elimination, then back-substitution. Zero pivot: swap if something sits below, otherwise a free variable or $0=1$.
2. Rank $r$ = number of pivots. $\dim N(A)=n-r$. Complete solution $x_p+x_n$.
3. $2\times 2$ eigenvalues from $\lambda^2-(\mathrm{tr})\lambda+\det=0$, then $(A-\lambda I)v=0$.
4. Symmetric and every $\lambda\ge 0$ means PSD. Symmetric and every $\lambda>0$ means PD.
5. Least squares: $A^TA\hat x=A^Tb$.
6. SVD: $A=U\Sigma V^T$, $\Sigma$ diagonal, nonnegative. PCA: center, then the first right singular vector.
7. One update $\theta\leftarrow\theta-\alpha\nabla L$.
