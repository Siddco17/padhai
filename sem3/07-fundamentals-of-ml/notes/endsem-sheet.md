---
tags: [course/foml, summary]
aliases: [FoML endsem sheet, FoML formula sheet]
---

# FoML — formula card, worked examples, practice

Endsem is the 3-hour paper. The September mid (any 5 of 6, calculator allowed, every question a small table) is the format: Bayes, a 2×2 eigenpair, least squares, one gradient step, a tree, logistic plus cross-entropy, a confusion matrix. The after-midsem notebook adds k-means, average-linkage hierarchical clustering, a forward net, one convolution, PCA, scaled k-NN, and a hard-margin SVM.

Redo a solved example with the arithmetic covered, then do the practice before reading the answer. Every number here was recomputed. A few lines in the handwritten notebook slip (a hidden-unit sum, one cluster distance); use this sheet.

Worked examples are the method: the September paper, the lecture drills, and university solutions where a clean numerical exists. Practice is the other question from the same notes: the after-midsem notebook, the lecture PDFs, or the September paper. Keys sometimes replace an entropy expression by a nearby fraction. Compute the logs.

Handy values if the calculator is in `log10`: $\log_2 x = \log_{10} x / 0.3010$. $\ln 2 \approx 0.693$.

| $p$ | $\log_2 p$ | $p$ | $\log_2 p$ |
|---|---:|---|---:|
| $1/2$ | $-1$ | $1/3$ | $-1.585$ |
| $1/4$ | $-2$ | $2/3$ | $-0.585$ |
| $3/4$ | $-0.415$ | $1/5$ | $-2.322$ |
| $1/8$ | $-3$ | $3/8$ | $-1.415$ |
| $5/8$ | $-0.678$ | $5/6$ | $-0.263$ |

---

## Card

**Bayes.** $P(H\mid D)=P(D\mid H)P(H)/P(D)$, and $P(D)=\sum_H P(D\mid H)P(H)$. MAP compares the numerators. MLE drops the prior.

**MLE.** Bernoulli: $\hat p=k/n$. Gaussian: $\hat\mu=\bar x$, $\hat\sigma^2=\frac1n\sum(x_i-\bar x)^2$. Unbiased variance divides by $n-1$ only if the question says so.

**Naive Bayes.** $P(y\mid x)\propto P(y)\prod_i P(x_i\mid y)$. Laplace, feature with $k$ values: $(n_c+1)/(n+k)$.

**Confusion.** Rows truth, columns prediction. Accuracy $(TP+TN)/N$, precision $TP/(TP+FP)$, recall $TP/(TP+FN)$, $F_1=2PR/(P+R)$.

**Line.** $y=a_0+a_1 x$.

$$
a_1=\frac{n\sum xy-(\sum x)(\sum y)}{n\sum x^2-(\sum x)^2},\qquad a_0=\bar y-a_1\bar x.
$$

Through the origin, re-derive: $a_1=\sum xy/\sum x^2$. Power $y=ax^b$ is a line of $\ln y$ on $\ln x$. Exponential $y=ae^{bx}$ is a line of $\ln y$ on $x$.

**One squared-error step.** $\mathrm{MSE}=\frac1n\sum(y-\hat y)^2$, $\hat y=wx+b$.

$$
\frac{\partial\mathrm{MSE}}{\partial w}=-\frac2n\sum x(y-\hat y),\qquad
\frac{\partial\mathrm{MSE}}{\partial b}=-\frac2n\sum(y-\hat y),\qquad
w\leftarrow w-\alpha\frac{\partial\mathrm{MSE}}{\partial w}.
$$

**Tree, class.** $H=-\sum p_c\log_2 p_c$, and $0\log 0=0$. Gain $= H(\text{parent})-\sum (|S_v|/|S|)H(S_v)$. Largest gain is the root. Gini $=1-\sum p_c^2$, same gain formula.

**Tree, regression.** Leaf predicts the mean of $y$ in the leaf. Split score is $\sum(y-\bar y_{\text{leaf}})^2$. Smallest score wins. Candidate cuts are midpoints between sorted unique values.

**Logistic.** $z=w^\top x+b$, $\sigma(z)=1/(1+e^{-z})$, loss $L=-[y\ln p+(1-y)\ln(1-p)]$. One step: $\partial L/\partial w=(p-y)x$, $\partial L/\partial b=p-y$, then subtract $\alpha$ times the partial. Boundary is $z=0$ when the threshold is $1/2$. Read the printed exponent before you call it $z$.

**k-means.** Assign each point to the nearest centre (squared distance is enough). Replace each centre by the mean of its points. Stop when the assignment repeats.

**Hierarchical, average linkage.** Start with one cluster per point. Merge the closest pair. Distance between clusters is the mean of all cross pairs. Single linkage uses the min, complete uses the max.

**Net.** $z=\sum w_i x_i+b$, then $\sigma$, ReLU $\max(0,z)$, or $\mathrm{softmax}_i=e^{z_i}/\sum_j e^{z_j}$. Backward step on cross-entropy through a sigmoid: $\partial L/\partial z=p-y$, then the chain rule.

**Convolution.** Output side length $(N-F+2P)/S+1$. Each cell is the sum of elementwise products with the kernel. ReLU, then max-pool, then a weighted sum and a sigmoid.

**PCA.** Subtract the feature means. Covariance divides by $n-1$ in the notebook. First component is the unit eigenvector of the largest eigenvalue. Project a centred point by the dot product.

**2×2 eigen.** $\det\begin{bmatrix}a&b\\c&d\end{bmatrix}=ad-bc$. Solve $\det(A-\lambda I)=0$. Check $\mathrm{trace}=\lambda_1+\lambda_2$ and $\det=\lambda_1\lambda_2$.

**k-NN.** Min-max on each feature, $(x-x_{\min})/(x_{\max}-x_{\min})$, using the training min and max. Euclidean distance, then majority of the $k$ nearest labels. Odd $k$ avoids a tie.

**SVM, labels $\pm 1$.** Boundary $w^\top x+b=0$. Margin edges $w^\top x+b=\pm 1$. Width $2/\|w\|$. A support vector has $y(w^\top x+b)=1$. Slack $\xi=\max(0,\,1-yf(x))$. Soft objective $\tfrac12\|w\|^2+C\sum\xi_i$.

**Perceptron, labels $\pm 1$.** If $y(w^\top x+b)\le 0$, then $w\leftarrow w+\eta y x$ and $b\leftarrow b+\eta y$. A correct point does not move the weights.

**Three piles.** Train fits. Validation chooses depth, $k$, $\alpha$. Test is one number after those choices are frozen.

---

## 1. Bayes

### Formulas

$$
P(H\mid D)=\frac{P(D\mid H)\,P(H)}{P(D)},\qquad
P(D)=\sum_H P(D\mid H)\,P(H).
$$

$P(H)$ is the prior. $P(D\mid H)$ is the likelihood. $P(H\mid D)$ is the posterior. MAP picks the largest numerator $P(D\mid H)\,P(H)$. The shared denominator cancels when you only compare.

### Solved 1 — two bolt machines

Montgomery College, Bayes worksheet: Machine I makes 60% of the bolts and 3% of those are defective. Machine II makes 40%, with 2% defective. A bolt is defective. Which machine?

$$
P(D)=0.60\cdot 0.03+0.40\cdot 0.02=0.018+0.008=0.026.
$$

$$
P(I\mid D)=\frac{0.018}{0.026}=\frac{9}{13}\approx 0.692,\qquad
P(II\mid D)=\frac{0.008}{0.026}=\frac{4}{13}\approx 0.308.
$$

MAP is Machine I. The defective bolt is still more likely from the busier machine.

### Solved 2 — three factories

Penn State STAT 414, Luminar lamps. Production and defect rates:

| Factory | Prior | $P(D\mid\text{factory})$ | Numerator |
|---|---:|---:|---:|
| A | 0.35 | 0.015 | 0.00525 |
| B | 0.35 | 0.010 | 0.00350 |
| C | 0.30 | 0.020 | 0.00600 |

$P(D)=0.01475$. Posteriors: $A\mapsto 0.356$, $B\mapsto 0.237$, $C\mapsto 0.407$. MAP is C, the factory with the worst defect rate, even though it makes the fewest lamps.

### Practice

**1.** A disease has prior $P(c)=0.008$, so $P(\neg c)=0.992$. A test is positive for 98% of people who have the disease and for 3% of people who do not: $P(+|c)=0.98$, $P(+|\neg c)=0.03$. A patient tests positive. Which diagnosis does MAP choose, cancer or not cancer? What is $P(c|+)$?

**2.** A factory has two units. Unit A makes 70% of the units and Unit B makes 30%. An inspection of a unit says “made by Unit B”. The inspection is correct 85% of the time and wrong 15% of the time. Find $P(\text{the unit was actually made by B}\mid\text{inspection says B})$.

### Answers

1. Numerators $0.008\cdot 0.98=0.00784$ and $0.992\cdot 0.03=0.02976$. MAP is not cancer. $P(c|+)=0.00784/0.0376\approx 0.208$.
2. Numerators $0.85\cdot 0.30=0.255$ and $0.15\cdot 0.70=0.105$. Sum $0.360$. $P(B\mid\text{says B})=0.255/0.360=0.708$.

---

## 2. MLE

### Formulas

Bernoulli, $k$ successes in $n$ trials:

$$
\hat p=\frac{k}{n}.
$$

Gaussian, mean and variance both unknown:

$$
\hat\mu=\bar x,\qquad
\hat\sigma^2_{\mathrm{ML}}=\frac1n\sum_i(x_i-\bar x)^2,\qquad
p(x)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right).
$$

The unbiased variance divides by $n-1$. An MLE question wants the $1/n$ version.

### Solved 1 — coin

$7$ heads in $10$ flips. Likelihood $p^7(1-p)^3$. Log derivative $7/p-3/(1-p)=0$ gives $\hat p=7/10$.

### Solved 2 — Gaussian

Data $2,2,4,8$. $\bar x=4$. Squared deviations $4+4+0+16=24$. MLE variance $24/4=6$. The $n-1$ version is $24/3=8$. Box 6 and write “MLE”.

### Practice

**1.** Four observations from a Gaussian are $2, 2, 4, 8$. The mean and the variance are both unknown. Find the maximum-likelihood mean and the maximum-likelihood variance. Also write the unbiased sample variance, and say which of the two variances this course wants when the question says MLE.

**2.** One continuous feature, two classes, equal priors. Class 0 was observed at $1, 2, 3$. Class 1 was observed at $8, 9, 10$. Fit a Gaussian to each class by maximum likelihood. A new point has $x=4$. Which class does Gaussian Naive Bayes assign, and why can you decide from the squared distances?

### Answers

1. MLE variance is $6$. Unbiased is $8$. Default on this paper is the MLE, divide by $n$.
2. Both means are $2$ and $9$. Both MLE variances are $2/3$. Squared distance to the means is $4$ against $25$, and the variances match, so class 0. The Gaussian exponents are $-3$ and $-18.75$.

---

## 3. Naive Bayes

### Formulas

$$
P(y\mid x)\propto P(y)\prod_i P(x_i\mid y).
$$

A count is $n_c/n$ inside that class. Laplace, for a feature with $k$ values:

$$
\hat P=\frac{n_c+1}{n+k}.
$$

A continuous feature uses the Gaussian density from section 2, with that class’s own $\hat\mu$ and $\hat\sigma^2$. Equal priors and equal variances: the nearer mean wins. Normalise the two scores only when the question asks for a probability.

### Solved 1 — Laplace, then classify

MIT 6.034 review (spring 2012). 12 rows, 6 with $y=0$ and 6 with $y=1$. Counts of the value 1:

|         | $y=0$ | $y=1$ |
| ------- | ----: | ----: |
| $x_1=1$ |     6 |     6 |
| $x_2=1$ |     0 |     0 |
| $x_3=1$ |     2 |     4 |

Binary features, so $k=2$ and the denominator is $6+2=8$.

$$
P(x_1=1\mid y=0)=\frac{7}{8},\quad
P(x_2=1\mid y=1)=\frac{1}{8},\quad
P(x_3=1\mid y=0)=\frac{3}{8},\quad
P(x_3=1\mid y=1)=\frac{5}{8}.
$$

New point $(x_1,x_2,x_3)=(1,0,1)$. The $x_1$ and $x_2$ factors match on both classes ($7/8$ and $7/8$). Only $x_3$ differs.

$$
s_1=\frac12\cdot\frac78\cdot\frac78\cdot\frac58,\qquad
s_0=\frac12\cdot\frac78\cdot\frac78\cdot\frac38.
$$

Ratio $5:3$. Predict $y=1$. Posterior $P(y=1\mid x)=5/8$.

### Solved 2 — counts, no smoothing

Six emails. Classify $(\mathrm{free}=1,\mathrm{money}=1)$.

| free | money | spam |
|---:|---:|---|
| 1 | 1 | yes |
| 1 | 0 | yes |
| 0 | 1 | yes |
| 1 | 0 | no |
| 0 | 1 | no |
| 0 | 0 | no |

$P(\mathrm{yes})=P(\mathrm{no})=1/2$.

$$
s_{\mathrm{yes}}=\frac12\cdot\frac23\cdot\frac23=\frac29,\qquad
s_{\mathrm{no}}=\frac12\cdot\frac13\cdot\frac13=\frac1{18}=\frac1{18}.
$$

$\frac29=\frac4{18}$. Predict yes. $P(\mathrm{yes}\mid x)=(4/18)/(5/18)=4/5$.

### Practice

A mailbox has six labelled messages. Predict whether a new message with free $=1$ and money $=1$ is spam. Use Naive Bayes with Laplace smoothing. Each feature is binary, so add 1 to every count and add 2 to every class total.

| free | money | spam |
|---:|---:|---|
| 1 | 1 | yes |
| 1 | 0 | yes |
| 0 | 1 | yes |
| 0 | 0 | no |
| 0 | 1 | no |
| 0 | 0 | no |

**1.** The predicted class.

**2.** $P(\mathrm{spam}=\mathrm{yes}\mid\mathrm{free}=1,\mathrm{money}=1)$.

### Answers

1. Yes rows are unchanged: free $=1$ on 2 of 3, money $=1$ on 2 of 3. No rows: free $=1$ on 0 of 3, money $=1$ on 1 of 3. Laplace: $3/5$, $3/5$ for yes and $1/5$, $2/5$ for no. Scores $\frac12\cdot\frac35\cdot\frac35=9/50$ and $\frac12\cdot\frac15\cdot\frac25=1/25$. Predict yes.
2. $9/50$ against $2/50$. Posterior $9/11$.

---

## 4. Confusion matrix

### Formulas

Rows are the truth, columns are the prediction.

$$
\mathrm{Accuracy}=\frac{TP+TN}{N},\quad
\mathrm{Precision}=\frac{TP}{TP+FP},\quad
\mathrm{Recall}=\frac{TP}{TP+FN},\quad
F_1=\frac{2PR}{P+R}.
$$

False positive rate is $FP/(FP+TN)$. Precision uses the predicted-positive column. Recall uses the truly-positive row. Fix which label is positive before you count.

### Solved 1

100 predictions: $TP=40$, $FP=10$, $FN=5$, $TN=45$.

Accuracy $85/100=0.85$. Precision $40/50=0.80$. Recall $40/45=8/9\approx 0.889$.

$$
F_1=\frac{2\cdot(4/5)\cdot(8/9)}{4/5+8/9}=\frac{64}{76}=\frac{16}{19}\approx 0.842.
$$

False positive rate $10/55=2/11\approx 0.182$.

### Solved 2 — same cells, the other class called positive

Old “negative” is now the positive class: $TP=45$, $FP=5$, $FN=10$, $TN=40$.

Accuracy is still $0.85$. Precision $45/50=0.90$. Recall $45/55=9/11\approx 0.818$. $F_1=6/7\approx 0.857$.

### Practice

Positive means the class the notes called positive. For each count, find accuracy, precision, recall, and $F_1$. There are 10 rows in each case.

**1.** True positives 4, true negatives 3, false positives 1, false negatives 2.

**2.** True positives 4, true negatives 3, false positives 2, false negatives 1.

### Answers

1. $N=10$. Accuracy $0.70$. Precision $4/5=0.80$. Recall $4/6\approx 0.667$. $F_1=8/11\approx 0.727$.
2. Accuracy $0.70$. Precision $4/6=2/3$. Recall $4/5=0.80$. $F_1=8/11\approx 0.727$. Count the printed table before you reuse either quadruple.

---

## 5. Least squares

### Formulas

Model $y=a_0+a_1 x$.

$$
a_1=\frac{n\sum xy-(\sum x)(\sum y)}{n\sum x^2-(\sum x)^2}
=\frac{\sum(x-\bar x)(y-\bar y)}{\sum(x-\bar x)^2},\qquad
a_0=\bar y-a_1\bar x.
$$

Through the origin, $y=a_1 x$ and $a_1=\sum xy/\sum x^2$.

$$
\mathrm{RSS}=\sum(y_i-\hat y_i)^2,\qquad
\mathrm{SST}=\sum(y_i-\bar y)^2,\qquad
R^2=1-\frac{\mathrm{RSS}}{\mathrm{SST}}.
$$

| Printed model | Regress | Recover |
|---|---|---|
| $y=ax^b$ | $\ln y$ on $\ln x$ | $a=e^{a_0}$, $b=a_1$ |
| $y=ae^{bx}$ | $\ln y$ on $x$ | $a=e^{a_0}$, $b=a_1$ |

### Solved 1 — with an intercept

September 2026 mid, Q4. Hours $x$ and score $y$: $(2,65),(4,72),(5,78),(7,85),(8,88)$.

$\sum x=26$, $\sum y=388$, $\sum xy=2107$, $\sum x^2=158$, $n=5$.

$$
a_1=\frac{5\cdot 2107-26\cdot 388}{5\cdot 158-26^2}=\frac{447}{114}=\frac{149}{38}\approx 3.921,
$$

$$
a_0=\frac{388}{5}-a_1\cdot\frac{26}{5}=\frac{1087}{19}\approx 57.211.
$$

At 6 hours, $\hat y=1534/19\approx 80.74$.

### Solved 2 — through the origin, then a log line

Same four points as a drill: $(1,2),(2,3),(3,5),(4,4)$. $\sum xy=39$, $\sum x^2=30$.

The model $y=a_1 x$ has $a_1=39/30=1.3$. The intercept formula is a different model. On these points the intercept fit is $a_1=0.8$, $a_0=1.5$.

Power and exponential, after the line is fit:

| Printed model | What you regress | Recover |
|---|---|---|
| $y=ax^b$ | $\ln y$ on $\ln x$ | $a=e^{a_0}$, $b=a_1$ |
| $y=ae^{bx}$ | $\ln y$ on $x$ | $a=e^{a_0}$, $b=a_1$ |

Check: $(1,2)$ and $(e, 2e^2)$ is exactly $y=2x^2$, so the log-log fit must return $a_0=\ln 2$, $a_1=2$.

### Practice

**1.** Fit $y=a_0+a_1 x$ by least squares to

| $x$ | 1 | 2 | 3 | 4 | 5 |
|---:|---:|---:|---:|---:|---:|
| $y$ | 2 | 3 | 5 | 4 | 6 |

Find $a_1$, $a_0$, the prediction at $x=6$, and $R^2$. Add the products $(x-\bar x)(y-\bar y)$ yourself.

**2.** A diver’s maximum time $y$, in minutes, is measured against depth $x$, in feet.

| Depth $x$ | 50 | 60 | 70 | 80 | 90 | 100 |
|---:|---:|---:|---:|---:|---:|---:|
| Time $y$ | 80 | 55 | 45 | 35 | 25 | 22 |

Fit the least-squares line and predict the time at 110 ft. If the printed paper shows a different cell, use the printed cell.

### Answers

1. $\bar x=3$, $\bar y=4$, $S_{xx}=10$. $a_1=9/10=0.9$, $a_0=1.3$. At $x=6$, $\hat y=6.7$. Residuals $-0.2,-0.1,1,-0.9,0.2$, RSS $=1.9$, SST $=10$, $R^2=0.81$. The slide’s boxed line $\hat y=1+x$ and $T=3.876$ belong to a different residual table.
2. $a_1=-39/35\approx -1.114$, $a_0=2672/21\approx 127.24$. At 110 ft, $\hat y=14/3\approx 4.67$.

---

## 6. One gradient step

### Formulas

$\hat y=wx+b$ and $\mathrm{MSE}=\frac1n\sum(y-\hat y)^2$.

$$
\frac{\partial\mathrm{MSE}}{\partial w}=-\frac2n\sum x(y-\hat y),\qquad
\frac{\partial\mathrm{MSE}}{\partial b}=-\frac2n\sum(y-\hat y).
$$

$$
w\leftarrow w-\alpha\frac{\partial\mathrm{MSE}}{\partial w},\qquad
b\leftarrow b-\alpha\frac{\partial\mathrm{MSE}}{\partial b}.
$$

The $2/n$ belongs to this loss. If the printed loss has no $2$ and no $1/n$, drop them. Write $\hat y$ and $(y-\hat y)$ before you touch $\alpha$.

### Solved 1 — salary line

Lecture drill. $x=1,2,3$, $y=30,40,50$, $w=10$, $b=10$, $\alpha=0.02$.

$\hat y=20,30,40$. Errors $y-\hat y=10,10,10$.

$$
\frac{\partial\mathrm{MSE}}{\partial w}=-\frac2{3}(1\cdot 10+2\cdot 10+3\cdot 10)=-40,\qquad
\frac{\partial\mathrm{MSE}}{\partial b}=-\frac2{3}(30)=-20.
$$

$$
w\leftarrow 10-0.02(-40)=10.8,\qquad b\leftarrow 10-0.02(-20)=10.4.
$$

### Solved 2 — start at zero

$x=1,2$, $y=2,4$, $w=0$, $b=0$, $\alpha=0.1$, $n=2$. Predictions are 0. Errors $2,4$.

$$
\frac{\partial\mathrm{MSE}}{\partial w}=-(1\cdot 2+2\cdot 4)=-10,\qquad
\frac{\partial\mathrm{MSE}}{\partial b}=-(2+4)=-6.
$$

$w\leftarrow 1$, $b\leftarrow 0.6$.

### Practice

Three salaries are predicted by $\hat y=wx+b$. The rows are $(x,y)=(1,30),\ (2,40),\ (3,50)$. The loss is the mean of the squared errors, and the step is $w\leftarrow w-\alpha\,\partial\mathrm{MSE}/\partial w$, likewise for $b$.

**1.** Start at $w=10$, $b=10$, $\alpha=0.02$. After one update the weights are $w=10.8$, $b=10.4$. Write the three predictions and the new MSE.

**2.** Start again at $w=10$, $b=10$, but take $\alpha=0.01$. Find the weights after one update.

### Answers

1. Predictions $21.2,\ 32,\ 42.8$. Errors $8.8,\ 8,\ 7.2$. MSE $=64.43$. It started at $100$.
2. The partials are still $-40$ and $-20$. $w=10.4$, $b=10.2$.

---

## 7. Classification tree

### Formulas

$$
H=-\sum_c p_c\log_2 p_c,\qquad 0\log 0=0.
$$

$$
\mathrm{IG}=H(\mathrm{parent})-\sum_v\frac{|S_v|}{|S|}H(S_v).
$$

$$
\mathrm{Gini}=1-\sum_c p_c^2,\qquad
\mathrm{Gini\ gain}=\mathrm{Gini}(\mathrm{parent})-\sum_v\frac{|S_v|}{|S|}\mathrm{Gini}(S_v).
$$

A pure leaf has $H=0$ and Gini $0$. A 50/50 leaf has $H=1$ and Gini $1/2$. The root is the largest gain. Use Gini only when the question says Gini.

### Solved 1 — the laptop table, entropy and Gini

Will this person buy a laptop? Using entropy, then Gini, find the information gain of Age, Income, and Student, and name the root.

| Person | Age | Income | Student | Buy |
|---:|---|---|---|---|
| 1 | Young | High | No | No |
| 2 | Young | High | Yes | Yes |
| 3 | Young | Low | No | Yes |
| 4 | Young | Low | Yes | Yes |
| 5 | Old | High | No | No |
| 6 | Old | High | Yes | Yes |
| 7 | Old | Low | No | No |
| 8 | Old | Low | Yes | Yes |

Buy is Yes on five rows and No on three.

$$
H=-\frac58\log_2\frac58-\frac38\log_2\frac38\approx 0.954.
$$

| Feature | Children | Weighted $H$ | Gain |
|---|---|---:|---:|
| Student | Yes: 4 Yes. No: 1 Yes, 3 No ($H\approx 0.811$) | 0.406 | **0.548** |
| Age | Young: 3 Yes, 1 No ($H\approx 0.811$). Old: 2–2 ($H=1$) | 0.906 | 0.048 |
| Income | High: 2–2. Low: 3 Yes, 1 No | 0.906 | 0.048 |

Root is Student. The Yes child is a Yes leaf.

On the four Student $=$ No rows the parent entropy is $0.811$. Age and Income each leave one pure child and one 50/50 child, so each has gain $0.811-0.5=0.311$. Either can be the next question. One finished tree: Student Yes $\to$ Yes; Student No and Income High $\to$ No; Student No, Income Low, Age Young $\to$ Yes; Student No, Income Low, Age Old $\to$ No.

Gini on the same root, so the other impurity is the same arithmetic. Parent Gini $=1-((5/8)^2+(3/8)^2)=15/32=0.469$. Student gain $=0.469-0.5\cdot 0-0.5\cdot 0.375=0.281$. Age gain is about $0.031$. Student still wins.

### Solved 2 — rain table

Will it rain? Eight days. Find the entropy of WillRain and the information gain of IsCloudy. IsCloudy is 1 on days 1, 2, 6, and 7.

| Day | IsHumid | IsCloudy | RainedYesterday | Temp$>20$ | WillRain |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 0 | 1 |
| 2 | 0 | 1 | 0 | 0 | 0 |
| 3 | 1 | 0 | 0 | 0 | 0 |
| 4 | 1 | 0 | 0 | 1 | 0 |
| 5 | 1 | 0 | 1 | 1 | 0 |
| 6 | 1 | 1 | 0 | 1 | 1 |
| 7 | 0 | 1 | 0 | 0 | 0 |
| 8 | 1 | 0 | 1 | 1 | 0 |

Rain on 2 of the 8 days.

$$
H=-\frac28\log_2\frac28-\frac68\log_2\frac68\approx 0.811.
$$

(The posted key writes $7/8$. The counts in that key are right; the value of this expression is $0.811$.)

IsCloudy $=$ 1 on four days with labels $1,0,1,0$, so $H=1$. IsCloudy $=$ 0 on four days, all dry, so $H=0$.

$$
\mathrm{IG}=0.811-\frac48\cdot 1-\frac48\cdot 0=0.311.
$$

The other gains on this table: IsHumid $0.123$, RainedYesterday $0.016$, Temp$>20$ is $0$. Root is IsCloudy. The dry-cloud child is already a No leaf.

### Practice

**1.** A child goes out to play or stays in. Using entropy and information gain, find the gain of every feature and name the root. Then name the feature used under Sunny and under Rainy. Cloudy is already pure.

| Day | Weather | Temperature | Humidity | Wind | Play |
|---:|---|---|---|---|---|
| 1 | Sunny | Hot | High | Weak | No |
| 2 | Cloudy | Hot | High | Weak | Yes |
| 3 | Sunny | Mild | Normal | Strong | Yes |
| 4 | Cloudy | Mild | High | Strong | Yes |
| 5 | Rainy | Mild | High | Strong | No |
| 6 | Rainy | Cool | Normal | Strong | No |
| 7 | Rainy | Mild | High | Weak | Yes |
| 8 | Sunny | Hot | High | Strong | No |
| 9 | Cloudy | Hot | Normal | Weak | Yes |
| 10 | Rainy | Mild | High | Strong | No |

**2.** On the same ten days, the parent Gini of Play is $1/2$. Find the Gini gain of a split on Weather.

### Answers

**1.** Five Yes and five No, so $H=1$.

| Feature | Children | Gain |
|---|---|---:|
| Weather | Sunny 1 Yes 2 No; Cloudy 3 Yes; Rainy 1 Yes 3 No | **0.400** |
| Temperature | Hot 2–2; Mild 3 Yes 2 No; Cool 1 No | 0.115 |
| Humidity | High 3 Yes 4 No; Normal 2 Yes 1 No | 0.035 |
| Wind | Strong 2 Yes 4 No; Weak 3 Yes 1 No | 0.125 |

Root is Weather. Under Sunny, Humidity beats Wind ($0.918$ against $0.252$): High $\to$ No, Normal $\to$ Yes. Under Rainy, Wind beats Humidity ($0.811$ against $0.123$): Strong $\to$ No, Weak $\to$ Yes. Cloudy $\to$ Yes.

**2.** Sunny Gini $4/9$, Cloudy $0$, Rainy $3/8$. Weighted Gini $0.283$. Gain $0.217$.

---

## 8. Regression tree

### Formulas

A leaf predicts the mean of $y$ in the leaf. Candidate cuts sit halfway between sorted unique values.

$$
\mathrm{RSS}=\sum_{\mathrm{leaves}}\sum_{i\in\mathrm{leaf}}(y_i-\bar y_{\mathrm{leaf}})^2.
$$

The smallest RSS wins. Weighted MSE of a split is $\mathrm{RSS}/n$, so it ranks the cuts in the same order.

### Solved 1 — one feature, four cuts

| $x$ | 1 | 2 | 3 | 6 | 7 |
|---|---:|---:|---:|---:|---:|
| $y$ | 1 | 2 | 2 | 8 | 9 |

Parent mean $4.4$, parent RSS $57.2$.

| Cut | Left mean | Right mean | RSS |
|---|---:|---:|---:|
| $x<1.5$ | 1 | 5.25 | 42.75 |
| $x<2.5$ | 1.5 | 6.33 | 29.17 |
| $x<4.5$ | $5/3$ | 8.5 | **$7/6\approx 1.17$** |
| $x<6.5$ | 3.25 | 9 | 30.75 |

The $x<4.5$ score: left deviations from $5/3$ give RSS $2/3$, right $(0.5)^2+(0.5)^2=1/2$, total $7/6$. Predict 1, 2, or 3 as $5/3$. Predict 6 or 7 as $8.5$.

### Solved 2 — two features, same $y$

Add $x_2=4,1,5,2,3$ on those five rows. Best $x_2$ cut is $x_2<3.5$, RSS $29.17$. Every $x_1$ comparison above is already done. $7/6$ beats $29.17$, so the first split is $x_1<4.5$.

### Practice

**1.** Build the first split of a regression tree. A leaf predicts the mean of $Y$ in the leaf. Score a split by the residual sum of squares. Candidate cuts are $1.5$ and $2.5$ on each feature. Which split wins?

| $X_1$ | 1 | 2 | 3 | 1 | 2 | 3 | 1 | 2 | 3 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $X_2$ | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 | 3 |
| $Y$ | 3 | 5 | 7 | 4 | 6 | 9 | 6 | 9 | 13 |

**2.** Build a regression tree for salary, in thousands of rupees, from experience in years and education. Diploma is 1, Degree is 2, Masters is 3. Use residual sum of squares. Predict the salary of a person with 2 years of experience and a Diploma.

| Employee | Experience | Education | Salary |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 25 |
| 2 | 2 | 1 | 30 |
| 3 | 3 | 2 | 35 |
| 4 | 5 | 2 | 50 |
| 5 | 6 | 3 | 65 |
| 6 | 8 | 3 | 80 |

### Answers

1. RSS $45.5$, $40.17$, $58.83$, $48$. First split $X_1<2.5$. Left mean $5.5$, right mean $9.67$.
2. Experience $<5.5$ and education $<2.5$ both have RSS $462.5$. Weighted MSE is that RSS divided by $6$, so the ranking does not change. Either split leaves the query in the group $\{25,30,35,50\}$. The next cut there is experience $<4$, RSS $50$, and the leaf mean is $30$.

---

## 9. Logistic regression

### Formulas

$$
z=w^\top x+b,\qquad
\sigma(z)=\frac{1}{1+e^{-z}},\qquad
p=\sigma(z).
$$

$$
L=-[y\ln p+(1-y)\ln(1-p)].
$$

$$
\frac{\partial L}{\partial w}=(p-y)x,\qquad
\frac{\partial L}{\partial b}=p-y,\qquad
w\leftarrow w-\alpha\frac{\partial L}{\partial w}.
$$

Threshold $0.5$ predicts class 1 when $z\ge 0$. Use the threshold the question prints. Read the exponent in the printed formula before you call it $z$. $\sigma(z)$ and $1/(1+e^{z})$ are different numbers.

### Solved 1 — the mid’s formula

September 2026 mid, Q5.

$$
P(Y=1\mid X)=\frac{1}{1+e^{1.5-0.4X}}.
$$

At $X=2$ the exponent is $1.5-0.8=0.7$.

$$
P=\frac{1}{1+e^{0.7}}\approx\frac{1}{1+2.014}=0.332.
$$

That is $\sigma(-0.7)$, since $\sigma(0.7)\approx 0.668$ is the reciprocal case. Threshold $0.4$: $0.332<0.4$, so the predicted class is 0.

True label $Y=0$:

$$
L=-\ln(1-0.332)=-\ln(0.668)\approx 0.403.
$$

### Solved 2 — one cross-entropy step

Lecture drill, one row. $x=3$, $y=0$, $b_0=b_1=0$, $\alpha=0.1$. Model $p=\sigma(b_0+b_1 x)$.

$z=0$, $p=0.5$, $L=-\ln 0.5\approx 0.693$.

$$
\frac{\partial L}{\partial b_1}=(0.5-0)\cdot 3=1.5,\qquad
\frac{\partial L}{\partial b_0}=0.5.
$$

$$
b_1\leftarrow 0-0.1\cdot 1.5=-0.15,\qquad b_0\leftarrow -0.05.
$$

The partial is $(p-y)$ times the input. Squared error is a different partial.

### Practice

**1.** A logistic model has produced $z=-1$. Write $\sigma(z)=1/(1+e^{-z})$ as a number, assign the class with threshold $0.5$, and compute the binary cross-entropy if the true label is $y=1$.

**2.** The loss on one row is $L=-[y\ln\hat y+(1-y)\ln(1-\hat y)]$. The true label is $y=1$. Find $L$ when $\hat y=0.9$, and find $L$ when $\hat y=0.1$.

### Answers

1. $\sigma(-1)=1/(1+e)\approx 0.269$. Class 0. $L=-\ln 0.269\approx 1.313$.
2. $-\ln 0.9\approx 0.105$, and $-\ln 0.1\approx 2.303$.

---

## 10. k-means

### Formulas

$$
d^2=(x_1-c_1)^2+(x_2-c_2)^2.
$$

Assign the point to the centre with the smallest $d^2$. The new centre of a cluster is the coordinate-wise mean of its points. Stop when the assignment is unchanged. A tie goes to the centre the question names; otherwise the first centre.

### Solved 1 — one epoch, eight points

University of Houston, clustering tutorial, exercise 1. Points $A_1(2,10)$, $A_2(2,5)$, $A_3(8,4)$, $A_4(5,8)$, $A_5(7,5)$, $A_6(6,4)$, $A_7(1,2)$, $A_8(4,9)$. Seeds $A_1$, $A_4$, $A_7$. Squared distances to those three seeds:

| Point | to $A_1$ | to $A_4$ | to $A_7$ | Cluster |
|---|---:|---:|---:|---|
| $A_1$ | 0 | 13 | 65 | 1 |
| $A_2$ | 25 | 18 | 10 | 3 |
| $A_3$ | 72 | 25 | 53 | 2 |
| $A_4$ | 13 | 0 | 52 | 2 |
| $A_5$ | 50 | 13 | 45 | 2 |
| $A_6$ | 52 | 17 | 29 | 2 |
| $A_7$ | 65 | 52 | 0 | 3 |
| $A_8$ | 5 | 2 | 58 | 2 |

(The sheet’s distance matrix prints $A_1$–$A_3$ as 36. From the coordinates it is $6^2+6^2=72$. $A_3$ still joins $A_4$.)

Cluster 1 is $\{A_1\}$, centre $(2,10)$. Cluster 2 is $\{A_3,A_4,A_5,A_6,A_8\}$, centre $(30/5,\,30/5)=(6,6)$. Cluster 3 is $\{A_2,A_7\}$, centre $(1.5,\,3.5)$.

### Solved 2 — five points until it stops

Notebook points, initial centres $C_1(1,1)$ and $C_2(5,4)$.

| | $A(1,1)$ | $B(2,1)$ | $C(4,3)$ | $D(5,4)$ | $E(6,5)$ |
|---|---:|---:|---:|---:|---:|
| $d^2$ to $C_1$ | 0 | 1 | 13 | 25 | 41 |
| $d^2$ to $C_2$ | 25 | 18 | 2 | 0 | 2 |
| Assigned | 1 | 1 | 2 | 2 | 2 |

New $C_1=((1+2)/2,\ (1+1)/2)=(1.5,\ 1)$. New $C_2=((4+5+6)/3,\ (3+4+5)/3)=(5,\ 4)$.

Second pass: $A$ and $B$ stay nearer $(1.5,1)$; $C,D,E$ stay nearer $(5,4)$. Assignment unchanged, so stop. Clusters $\{A,B\}$ and $\{C,D,E\}$.

### Practice

Use $k$-means with $k=2$ and Euclidean distance. Assign every point to the nearer centre, then replace each centre by the mean of its points. Do one pass. If a point is equally far from both centres, put it with the first centre.

**1.** Points $A(2,2)$, $B(3,2)$, $C(4,3)$, $D(8,7)$, $E(9,8)$, $F(10,7)$. Initial centres $(2,2)$ and $(9,8)$.

**2.** Points $A(1,1)$, $B(1.5,2)$, $C(3,4)$, $D(5,7)$, $E(3.5,5)$, $F(4.5,5)$. Initial centres $(1,1)$ and $(5,7)$.

### Answers

1. $\{A,B,C\}$ and $\{D,E,F\}$. New centres $(3,\ 7/3)$ and $(9,\ 22/3)$.
2. With $C$ in the first cluster: $\{A,B,C\}$ and $\{D,E,F\}$. New centres $(11/6,\ 7/3)\approx(1.83,\ 2.33)$ and $(13/3,\ 17/3)\approx(4.33,\ 5.67)$. The other side of the tie is $\{A,B\}$ and $\{C,D,E,F\}$, centres $(1.25,\ 1.5)$ and $(4,\ 5.25)$, which is the case the notebook also writes.

---

## 11. Hierarchical clustering

### Formulas

Euclidean distance $d=\sqrt{(x_1-y_1)^2+(x_2-y_2)^2}$. Start with one point per cluster and merge the closest pair.

$$
\begin{align*}
d_{\mathrm{avg}}(A,B)&=\frac{1}{|A|\,|B|}\sum_{a\in A}\sum_{b\in B}d(a,b),\\
d_{\mathrm{single}}&=\min d(a,b),\qquad
d_{\mathrm{complete}}=\max d(a,b).
\end{align*}
$$

The notebook uses average linkage.

### Solved 1 — four points in the plane

$A(1,1)$, $B(2,2)$, $C(5,5)$, $D(6,6)$.

$$
\begin{align*}
d(A,B)&=\sqrt 2\approx 1.41, & d(C,D)&=\sqrt 2,\\
d(A,C)&=4\sqrt 2\approx 5.66, & d(B,C)&=3\sqrt 2\approx 4.24,\\
d(B,D)&=4\sqrt 2, & d(A,D)&=5\sqrt 2\approx 7.07.
\end{align*}
$$

Closest pairs are $\{A,B\}$ and $\{C,D\}$, tied. Merge $A$ with $B$.

$$
d(\{A,B\},C)=\frac{4\sqrt 2+3\sqrt 2}{2}=3.5\sqrt 2\approx 4.95,\qquad
d(\{A,B\},D)=4.5\sqrt 2\approx 6.36.
$$

$d(C,D)$ is still the smallest, so merge $C$ with $D$.

$$
d(\{A,B\},\{C,D\})=\frac{(4+5+3+4)\sqrt 2}{4}=4\sqrt 2\approx 5.66.
$$

Last merge. A cut under $5.66$ leaves the two pairs. A cut above it leaves one cluster.

### Solved 2 — four points on a line

$A=0$, $B=2$, $C=3$, $D=10$. Distances: $BC=1$, $AB=2$, $AC=3$, $CD=7$, $BD=8$, $AD=10$.

Merge $B$ with $C$. Then

$$
d(\{B,C\},A)=\frac{2+3}{2}=2.5,\qquad d(\{B,C\},D)=\frac{8+7}{2}=7.5,\qquad d(A,D)=10.
$$

Merge $A$ in. Last distance is the mean of $10$, $8$, and $7$:

$$
d(\{A,B,C\},D)=\frac{25}{3}\approx 8.33.
$$

### Practice

Cluster with average linkage. Start with one point per cluster. Merge the closest pair. The distance between two clusters is the mean of every pair of points with one point in each cluster. Write the merge order and the distance of the final merge.

**1.** $A(1,2)$, $B(2,3)$, $C(6,5)$, $D(7,8)$. Use Euclidean distance.

**2.** The distances are already given.

| | A | B | C | D |
|---|---:|---:|---:|---:|
| A | 0 | 2 | 6 | 10 |
| B | 2 | 0 | 5 | 9 |
| C | 6 | 5 | 0 | 4 |
| D | 10 | 9 | 4 | 0 |

### Answers

1. $d(A,B)=\sqrt 2\approx 1.41$ is first. Then $d(C,D)=\sqrt{10}\approx 3.16$ beats the averages to the pair $AB$ ($5.15$ and $7.78$). Last average of the four cross pairs is $\approx 6.46$.
2. Merge $AB$ (distance 2), then $CD$ (distance 4). Last average $(6+10+5+9)/4=7.5$.

---

## 12. Neural net

### Formulas

$$
z=\sum_i w_i x_i+b.
$$

$$
\sigma(z)=\frac{1}{1+e^{-z}},\quad
\sigma'(z)=\sigma(z)\bigl(1-\sigma(z)\bigr),\quad
\mathrm{ReLU}(z)=\max(0,z),
$$

$$
\tanh(z)=\frac{e^{z}-e^{-z}}{e^{z}+e^{-z}},\qquad
\mathrm{softmax}_i=\frac{e^{z_i}}{\sum_j e^{z_j}}.
$$

Cross-entropy through an output sigmoid, then one hidden sigmoid:

$$
\frac{\partial L}{\partial z_{\mathrm{out}}}=p-y,\quad
\frac{\partial L}{\partial w_{\mathrm{out}}}=(p-y)\,h,\quad
\frac{\partial L}{\partial w_{\mathrm{hid}}}=(p-y)\,w_{\mathrm{out}}\,h(1-h)\,x.
$$

The update subtracts $\alpha$ times the partial. Class 1 when the output sigmoid is at least $0.5$, unless the question prints another threshold.

### Solved 1 — two hidden units

$x_1=2$, $x_2=3$.

$$
z_1=2(0.5)+3(0.4)+0.1=2.3,\quad h_1=\sigma(2.3)\approx 0.909.
$$

$$
z_2=2(0.1)+3(-0.2)+0=-0.4,\quad h_2=\sigma(-0.4)\approx 0.401.
$$

Output weights $0.6$ and $0.7$, bias $0.1$:

$$
z=0.6(0.909)+0.7(0.401)+0.1\approx 0.926,\quad \sigma(z)\approx 0.716.
$$

Class 1 if the threshold is $0.5$.

Softmax on logits $(2,1,0)$, as a separate layer. $e^2\approx 7.389$, $e^1\approx 2.718$, $e^0=1$, sum $\approx 11.107$. Probabilities $\approx 0.665,\ 0.245,\ 0.090$.

### Solved 2 — one backward step

One input, one hidden sigmoid, one output sigmoid. $x=1$, $y=1$, $w_1=0.5$, $b_1=0$, $w_2=1$, $b_2=0$, $\alpha=0.1$.

$z_1=0.5$, $h=\sigma(0.5)\approx 0.622$. $z_2=0.622$, $p=\sigma(0.622)\approx 0.651$.

$$
\frac{\partial L}{\partial z_2}=p-y\approx -0.349.
$$

$$
\frac{\partial L}{\partial w_2}=(p-y)\,h\approx -0.217,\qquad
\frac{\partial L}{\partial b_2}\approx -0.349.
$$

$$
\frac{\partial L}{\partial w_1}=(p-y)\,w_2\,h(1-h)\,x\approx -0.349\cdot 0.622\cdot 0.378\approx -0.082.
$$

Update by subtracting $\alpha$ times the partial: $w_2\approx 1.022$, $b_2\approx 0.035$, $w_1\approx 0.508$. The output was too small for label 1, so the weights move up.

### Practice

Every unit is a sigmoid, $\sigma(z)=1/(1+e^{-z})$. Predict class 1 when the output is at least $0.5$.

**1.** One unit has inputs $x_1=2$ and $x_2=3$, weights $0.5$ and $0.4$, and bias $0.1$. Find $z=x_1 w_1+x_2 w_2+b$ and $\sigma(z)$. What class is predicted?

**2.** Two inputs, two hidden units, one output. $x_1=2$, $x_2=3$.

| Unit | Weights on $(x_1,x_2)$ or on $(h_1,h_2)$ | Bias |
|---|---|---:|
| $h_1$ | $0.5,\ 0.3$ | 0.1 |
| $h_2$ | $0.4,\ 0.2$ | 0.2 |
| output | $0.6,\ 0.7$ | 0.1 |

Find both hidden activations, the output probability, and the class.

### Answers

1. $z=2.3$, $\sigma(2.3)\approx 0.909$. Class 1.
2. $z_1=2.0$, $h_1=\sigma(2)\approx 0.881$. $z_2=1.6$, $h_2=\sigma(1.6)\approx 0.832$. Output $z\approx 1.211$, $\sigma\approx 0.770$. Class 1. That output matches the $0.770$ written in the notebook.

---

## 13. Convolution

### Formulas

Output side length, image side $N$, kernel side $F$, padding $P$, stride $S$:

$$
\frac{N-F+2P}{S}+1.
$$

One cell is the sum of the products of overlapping cells. Then

$$
\mathrm{ReLU}(z)=\max(0,z),
$$

and a max-pool window keeps its largest entry. Flatten, then

$$
z=w^\top x+b,\qquad p=\sigma(z)=\frac{1}{1+e^{-z}}.
$$

Class 1 when $p\ge 0.5$, unless a different threshold is printed. Padding is 0 unless a border is drawn.

### Solved 1 — stride 1, then pool

$$
\text{image}=\begin{bmatrix}1&2&0\\0&1&3\\2&1&1\end{bmatrix},\quad
\text{kernel}=\begin{bmatrix}1&-1\\0&1\end{bmatrix},\quad S=1,\ P=0.
$$

Side length $(3-2)/1+1=2$.

$$
\begin{align*}
\begin{bmatrix}1&2\\0&1\end{bmatrix}&\mapsto 1-2+1=0, &
\begin{bmatrix}2&0\\1&3\end{bmatrix}&\mapsto 2+3=5,\\
\begin{bmatrix}0&1\\2&1\end{bmatrix}&\mapsto -1+1=0, &
\begin{bmatrix}1&3\\1&1\end{bmatrix}&\mapsto 1-3+1=-1.
\end{align*}
$$

Feature map $\begin{bmatrix}0&5\\0&-1\end{bmatrix}$. ReLU $\begin{bmatrix}0&5\\0&0\end{bmatrix}$. A $2\times 2$ max-pool returns $5$.

### Solved 2 — stride 2, then a fully connected sigmoid

$$
\text{image}=\begin{bmatrix}1&2&0&1\\3&1&2&2\\0&1&3&1\\2&2&1&0\end{bmatrix},\quad
\text{kernel}=\begin{bmatrix}1&-1\\0&1\end{bmatrix},\quad S=2.
$$

Side $(4-2)/2+1=2$. The four placements give $\begin{bmatrix}0&1\\1&2\end{bmatrix}$. ReLU leaves it unchanged. Flatten $(0,1,1,2)$.

Weights $(0.5,\ 0.2,\ -0.4,\ 0.3)$, bias $0.1$:

$$
z=0.2-0.4+0.6+0.1=0.5,\quad \sigma(0.5)\approx 0.622.
$$

Threshold $0.5$ gives class 1.

### Practice

**1.** An image is convolved with a $2\times 2$ kernel, stride 1, padding 0. Apply ReLU, then a $2\times 2$ max-pool with stride 1. Flatten in row order. The fully connected layer has weights $(0.2,\ 0.4,\ -0.1,\ 0.5)$ and bias $0.2$, then a sigmoid. Predict class 1 if the sigmoid is at least $0.5$.

$$
\text{image}=\begin{bmatrix}1&2&1&0\\2&3&0&1\\1&0&2&2\\0&1&3&1\end{bmatrix},\qquad
\text{kernel}=\begin{bmatrix}1&0\\-1&1\end{bmatrix}.
$$

**2.** Same style of network, different sizes. Stride 2, padding 0, kernel $2\times 2$. ReLU, then one $2\times 2$ max-pool of the whole feature map. The fully connected layer is $z=0.5x+0.2$, then a sigmoid. Class 1 if the sigmoid is at least $0.5$.

$$
\text{image}=\begin{bmatrix}1&2&0&1\\3&1&2&2\\0&1&3&1\\2&2&1&0\end{bmatrix},\qquad
\text{kernel}=\begin{bmatrix}1&-1\\0&1\end{bmatrix}.
$$

### Answers

1. Feature map $\begin{bmatrix}2&-1&2\\1&5&0\\2&2&0\end{bmatrix}$. ReLU kills the $-1$. Every $2\times 2$ pool is $5$, so the vector is $(5,5,5,5)$. $z=5.2$, $\sigma\approx 0.995$, class 1.
2. Feature map $\begin{bmatrix}0&1\\1&2\end{bmatrix}$, pool $2$, $z=1.2$, $\sigma\approx 0.769$, class 1.

---

## 14. PCA and a 2×2 eigenpair

### Formulas

Subtract the mean of each feature. The notebook divides by $n-1$:

$$
\mathrm{Var}(x)=\frac{\sum(x-\bar x)^2}{n-1},\qquad
\mathrm{Cov}(x,y)=\frac{\sum(x-\bar x)(y-\bar y)}{n-1}.
$$

The first component is the unit eigenvector of the largest eigenvalue. Project a centred row by the dot product. In 2D the fraction of variance kept is $\lambda_1/(\lambda_1+\lambda_2)$.

$$
\det\begin{bmatrix}a&b\\c&d\end{bmatrix}=ad-bc.
$$

Eigenvalues solve $\det(A-\lambda I)=0$. Then $(A-\lambda I)v=0$. Check $\mathrm{trace}=\lambda_1+\lambda_2$ and $\det(A)=\lambda_1\lambda_2$.

### Solved 1 — the notebook’s four points

$A(1,2)$, $B(2,1)$, $C(3,4)$, $D(4,3)$. Means $(2.5,\ 2.5)$.

| | $x_1-\bar x_1$ | $x_2-\bar x_2$ |
|---|---:|---:|
| A | $-1.5$ | $-0.5$ |
| B | $-0.5$ | $-1.5$ |
| C | $0.5$ | $1.5$ |
| D | $1.5$ | $0.5$ |

$$
S=\begin{bmatrix}5/3&1\\1&5/3\end{bmatrix}.
$$

$(5/3-\lambda)^2-1=0$, so $\lambda=8/3$ and $\lambda=2/3$. First component: $v_1=v_2$, unit vector $(1/\sqrt 2,\ 1/\sqrt 2)\approx(0.707,\ 0.707)$.

Projections of the centred rows: $-\sqrt 2,\ -\sqrt 2,\ \sqrt 2,\ \sqrt 2$. About $1.414$ in absolute value. Variance kept: $(8/3)/(8/3+2/3)=0.8$.

The other eigenvector is $(1/\sqrt 2,\ -1/\sqrt 2)$.

### Solved 2 — points already on a line

$(1,1),\ (2,2),\ (3,3)$. Mean $(2,2)$. Centred $(-1,-1),\ (0,0),\ (1,1)$.

$$
S=\begin{bmatrix}1&1\\1&1\end{bmatrix},\quad \lambda=2,0,\quad u=\left(\frac{1}{\sqrt 2},\frac{1}{\sqrt 2}\right).
$$

Projections $-\sqrt 2,\ 0,\ \sqrt 2$. The second eigenvalue is 0, so one component keeps all of the variance. CMU 10-725 homework 3 is the reason this vector is the first component: it maximises $v^\top S v$ among unit vectors, and that maximiser is the top eigenvector.

### The mid’s matrix, same eigen steps

September 2026 mid, Q6B. $A=\begin{bmatrix}4&2\\1&3\end{bmatrix}$.

$$
\det(A-\lambda I)=(4-\lambda)(3-\lambda)-2=\lambda^2-7\lambda+10=(\lambda-5)(\lambda-2).
$$

Trace $7=5+2$, determinant $10=5\cdot 2$.

$\lambda=5$: $-x+2y=0$, so $v\propto(2,1)$. Check $A(2,1)=(10,5)$.

$\lambda=2$: $y=-x$, so $v\propto(1,-1)$. Check $A(1,-1)=(2,-2)$.

### Practice

**1.** Reduce two features to one principal component. Subtract the mean of each feature. Form the covariance matrix with divisor $n-1$. Find both eigenvalues, the unit eigenvector for the larger one, and the four projected coordinates.

| Point | $x_1$ | $x_2$ |
|---|---:|---:|
| A | 2 | 1 |
| B | 4 | 3 |
| C | 6 | 5 |
| D | 8 | 7 |

**2.** For $B=\begin{bmatrix}1&2\\2&1\end{bmatrix}$, find the determinant, both eigenvalues, and one eigenvector for each eigenvalue. Check that the eigenvalues add to the trace and multiply to the determinant.

### Answers

1. Means $(5,4)$. $S$ is $20/3$ in every entry. Eigenvalues $40/3\approx 13.33$ and $0$. Unit vector $(0.707,\ 0.707)$. Projections $-4.243,\ -1.414,\ 1.414,\ 4.243$.
2. $\det=-3$. $\lambda=3$ with $v\propto(1,1)$, and $\lambda=-1$ with $v\propto(1,-1)$.

---

## 15. k-NN

### Formulas

Min-max, using the training column’s own minimum and maximum:

$$
x'=\frac{x-x_{\min}}{x_{\max}-x_{\min}}.
$$

Standard scaling, when the question asks for it:

$$
z=\frac{x-\mu}{\sigma},\qquad
\sigma=\sqrt{\frac1n\sum_i(x_i-\mu)^2}.
$$

Euclidean distance $d=\sqrt{(x_1-y_1)^2+(x_2-y_2)^2}$. The prediction is the majority label among the $k$ nearest points. $k=1$ returns the nearest label. Scale before you measure distance when the columns have different units.

### Solved 1 — notebook colours, no scaling

$A(1,1)$, $B(2,2)$, $C(3,3)$ blue. $D(5,4)$, $E(6,5)$ red. Query $(4,4)$, $k=3$.

Distances: $D=1$, $C=\sqrt 2\approx 1.41$, $E=\sqrt 5\approx 2.24$, $B=\sqrt 8\approx 2.83$, $A=\sqrt{18}\approx 4.24$.

Three nearest: $D$ red, $C$ blue, $E$ red. Majority red.

### Solved 2 — notebook age and salary, min-max

The scaled column and the distances on the page match this table. Age 20 to 40, salary 20000 to 60000. A handwritten 80000 on $D$ fights the scale $0.75$; $0.75$ on that range is $50000$.

| | Age | Salary | Scaled | Class |
|---|---:|---:|---|---|
| A | 20 | 20000 | $(0,\ 0)$ | No |
| B | 25 | 30000 | $(0.25,\ 0.25)$ | No |
| C | 30 | 40000 | $(0.50,\ 0.50)$ | Yes |
| D | 35 | 50000 | $(0.75,\ 0.75)$ | Yes |
| E | 40 | 60000 | $(1,\ 1)$ | Yes |

Query $(28,\ 38000)$ scales to $(0.40,\ 0.45)$.

Distances: C $0.112$ Yes, B $0.250$ No, D $0.461$ Yes, A $0.602$ No, E $0.814$ Yes.

Three nearest: C, B, D. Majority Yes, which is the vote written in the notebook.

### Practice

**1.** Classify $P(5,4)$ by 3-nearest neighbours. Distance is Euclidean. The majority label wins.

| Point | $x$ | $y$ | Class |
|---|---:|---:|---|
| A | 1 | 2 | red |
| B | 2 | 3 | red |
| C | 4 | 5 | blue |
| D | 5 | 6 | blue |
| E | 6 | 3 | red |
| F | 7 | 5 | blue |

**2.** Predict whether a person buys, using 3-nearest neighbours after min-max scaling. Scale each column with that column’s own minimum and maximum. The new person is 28 years old and earns 35000.

| Person | Age | Income | Class |
|---|---:|---:|---|
| A | 20 | 20000 | No |
| B | 25 | 30000 | No |
| C | 30 | 40000 | Yes |
| D | 35 | 50000 | Yes |

### Answers

1. Distances $\sqrt{20}\approx 4.47$, $\sqrt{10}\approx 3.16$, $\sqrt 2\approx 1.41$, $2$, $\sqrt 2\approx 1.41$, $\sqrt 5\approx 2.24$. Three nearest: C blue, E red, D blue. Majority blue.
2. Age range $15$, salary range $30000$. Query scales to $(0.533,\ 0.50)$. Distances: C $0.213$ Yes, B $0.260$ No, D $0.684$ Yes, A $0.731$ No. Three nearest: C, B, D. Majority Yes.

---

## 16. SVM

### Formulas

Labels are $+1$ and $-1$. $f(x)=w^\top x+b$.

$$
\begin{align*}
\text{boundary}&\quad w^\top x+b=0,\\
\text{margin edges}&\quad w^\top x+b=\pm 1,\\
\text{width}&\quad \frac{2}{\|w\|},\qquad \|w\|=\sqrt{w_1^2+w_2^2}.
\end{align*}
$$

Class $+1$ when $f(x)>0$. A support vector has $y\,f(x)=1$.

$$
\xi=\max\bigl(0,\ 1-y\,f(x)\bigr),\qquad
\frac12\|w\|^2+C\sum_i\xi_i.
$$

The hard-margin objective is the first term alone. Scale $w$ and $b$ so the closest opposite points sit on $y\,f(x)=1$.

### Solved 1 — two points on a line

MIT 6.034 quiz review. $x=0$ with $y=+1$, and $x=4$ with $y=-1$.

The midpoint is $x=2$. Width of the empty gap is 4, so $\|w\|=2/4=1/2$. The negative point sits to the right, so $w$ points left: $w=-1/2$. Then $b=1$, because $w\cdot 0+b=1$.

Check: $y_2(w\cdot 4+b)=-( -2+1)=1$. Both are support vectors. Hard objective $\tfrac12 w^2=1/8$. The dual coefficients in that review are $\alpha_1=\alpha_2=1/8$, and $w=\sum \alpha_i y_i x_i$.

### Solved 2 — four points, then one noisy point

$x=1,3$ labelled $-1$, and $x=5,7$ labelled $+1$. Closest opposite pair is $3$ and $5$. Boundary $x=4$, so $w=1$, $b=-4$, and $f(x)=x-4$.

$$
\begin{align*}
y f(1)&=-1\cdot(1-4)=3, & y f(3)&=1,\\
y f(5)&=1, & y f(7)&=3.
\end{align*}
$$

Support vectors are $x=3$ and $x=5$. Width $2/|w|=2$. Hard objective $\tfrac12 w^2=1/2$.

Add $E=(3,+1)$. $f(3)=-1$, so $y f=-1$ and

$$
\xi=\max(0,\ 1-(-1))=2.
$$

With $C=2$ the soft objective on this one slack is $1/2+2\cdot 2=4.5$. The hard boundary was not refit; this is the penalty of forcing the old $w$ to accept $E$.

A 2D check of the same formulas. $w=(1,1)$, $b=-4$. Boundary $x_1+x_2=4$. $\|w\|=\sqrt 2$, width $2/\sqrt 2=\sqrt 2$. Point $(3,2)$ has $f=1$. If its label is $+1$, then $yf=1$ and it is a support vector. Distance to the boundary is $1/\sqrt 2$.

### Practice

Labels are $+1$ and $-1$. The decision value is $f(x)=w^\top x+b$. Class $+1$ when $f(x)>0$. The margin width of a hard-margin solution is $2/\|w\|$.

**1.** $w=(2,\ 1)$ and $b=-5$. Write the decision boundary. Classify $(3,2)$ and $(1,1)$. Find the margin width.

**2.** The training set is $A(2,2)$ with label $+1$ and $B(1,1)$ with label $-1$. Find the hard-margin $w$ and $b$, so that both points satisfy $y\,f(x)=1$. Classify the new point $(2,1)$, and find the margin width.

### Answers

1. Boundary $2x_1+x_2-5=0$. Scores $3$ and $-2$, so the classes are $+1$ and $-1$. $\|w\|=\sqrt 5$, width $2/\sqrt 5\approx 0.894$.
2. The points differ by $(1,1)$ and the midpoint is $(1.5,\ 1.5)$. Then $w=(1,1)$, $b=-3$, boundary $x_1+x_2=3$. Both training points have $yf=1$. The query scores $0$, so it sits on the boundary. Width $2/\sqrt 2=\sqrt 2$.

---

## 17. Perceptron

### Formulas

Labels $\pm 1$. Leave the weights alone when $y(w^\top x+b)>0$. On a mistake, $y(w^\top x+b)\le 0$:

$$
w\leftarrow w+\eta\, y\, x,\qquad b\leftarrow b+\eta\, y.
$$

The lecture’s delta rule on one logistic row is the section 9 step, not this add-on-a-mistake rule:

$$
\frac{\partial L}{\partial b_1}=(p-y)x,\qquad
\frac{\partial L}{\partial b_0}=p-y,\qquad
b\leftarrow b-\alpha\frac{\partial L}{\partial b}.
$$

### Solved 1 — one mistake

$w=(0,0)$, $b=0$, $\eta=1$. First row $x=(1,1)$, $y=+1$. The score is 0, so update $w=(1,1)$, $b=1$.

### Solved 2 — two rows, then it separates

$x_1=(1,0)$, $y=+1$. $x_2=(0,1)$, $y=-1$. Start at $0$, $\eta=1$.

$x_1$ scores 0. Update $w=(1,0)$, $b=1$.

$x_2$ scores $1$. Times $y$ that is $-1\le 0$. Update $w=(1,0)-(0,1)=(1,-1)$, $b=0$.

Check: $x_1$ scores $1$, and $x_2$ scores $-1$ so $y$ times the score is $+1$. Both correct. Stop.

### Practice

One logistic unit, $p=\sigma(b_0+b_1 x)$, loss the binary cross-entropy of a single row. The gradient step uses $\partial L/\partial b_1=(p-y)x$ and $\partial L/\partial b_0=p-y$.

The only row is $x=3$, $y=0$. Start at $b_0=0$, $b_1=0$, with step size $\alpha=0.1$. Find $p$, the loss, and both weights after one update.

### Answers

$p=0.5$. New $b_1=-0.15$, new $b_0=-0.05$. That is solved 2 of section 9.

---

## 18. Train, validation, test

### Formulas

No fitting equation. The split is the whole topic.

| Pile | Used for |
|---|---|
| Train | fitting the weights, growing the tree |
| Validation | choosing depth, $k$, $\alpha$, the number of features |
| Test | one number, after every choice is frozen |

Overfitting: training error keeps falling while error on new rows rises. A tuning choice made on the test rows is no longer a test number.

You fit a tree on all 200 rows, try depths 1 through 10 on those same rows, keep the depth with the smallest error, and report that error as the test score.

What is wrong, in one sentence: the reported number is a training error of a depth that was chosen on the same rows, so it is optimistic. Depth belongs on a validation split. The test split is used once, after the depth is frozen.

A second sentence if they ask for the cure: more data, a shallower tree, or a penalty on a large fit. Early stopping is the same idea on a gradient walk: halt when validation error starts to rise.

---

## Order on the morning of the paper

1. Bayes: two numerators, then divide.
2. One line: $a_1$, $a_0$, one prediction. If they say “through the origin”, use $\sum xy/\sum x^2$.
3. One MSE step or one logistic step. Write $(p-y)$ or $(y-\hat y)$ before touching $\alpha$.
4. One tree. Entropy, two gains, name the root. Or one RSS table.
5. One confusion matrix, axes labelled.
6. One k-means update or one average-linkage merge.
7. One forward pass: sum, sigmoid or ReLU, threshold.
8. One eigenpair, and if it is PCA, centre first.
9. One SVM: boundary, $2/\|w\|$, slack if they add a point.
10. k-NN: scale, three distances, majority.

## Sources

The arithmetic above is recomputed from these problems and from the September paper.

- Bayes: Montgomery College, Bayes worksheet; Penn State STAT 414, Luminar lamps; Cal State East Bay STAT 481.
- Naive Bayes counts: MIT 6.034, spring 2012 review solutions, `courses.csail.mit.edu`.
- Rain tree: UPenn CIS 446 midterm, fall 2016, `cis.upenn.edu`.
- k-means points and seeds: University of Houston clustering tutorial.
- PCA as the top eigenvector: CMU 10-725, Gordon, homework 3 solutions.
- Logistic partial $(p-y)x$: CMU 18-661 lecture notes; Stanford CS 109 logistic handout; Stanford CS 230, section 3.
- Min-max before distance: UW CSE 446, winter 2021, section 4 solutions. Majority vote: Wisconsin CS 540.
- Two-point SVM: MIT OCW 6.034 quiz 2 review. Margin width $2/\|w\|$: CMU 10-315 recitation 9; Stanford STATS 202.
- Hard-margin dual and KKT: Bishop, *PRML*, pp. 226–331 and Appendix E pp. 707–710, as on the class SVM note.
