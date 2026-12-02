---
tags: [course/foml, summary]
aliases: [FoML summary, FoML cold sheet]
---

# Fundamentals of Machine Learning — cold summary

The exam slot is still unconfirmed. The two empty slots are Fri 20 Nov and Sat 21 Nov, both 2–5 pm. Ask before you assume either one. This was the strongest mid of the filed scores. Practice is [[sem3/07-fundamentals-of-ml/notes/crash-course|the crash course]]. The linear-algebra half of regression is the same arithmetic as [[sem3/01-linear-algebra/notes/summary-sheet|the LA sheet]].

## The whole subject

You are given examples and you want a rule that works on a **new** example.

Mitchell’s sentence: a program learns if its performance at a task, measured by some score, improves with experience.

| Kind | What you are given | What you produce |
|---|---|---|
| Supervised | inputs and the correct output | a predictor |
| Unsupervised | inputs only | groups, or a shorter description |

Regression predicts a number. Classification predicts a label. The course’s toolkit, in the order it is used: update a belief with Bayes, fit a line, grow a tree of yes/no questions, squash a line into a probability (logistic regression). Neural nets, $k$-means, and PCA are the same ideas with more moving parts. The failure mode that ties them together is **overfitting**: the rule memorises the examples and misses the new ones.

## 1. Bayes

**Joint** $P(A,B)$ is the probability both happen. **Conditional** $P(A|B)$ is the probability of $A$ once you know $B$. They are tied by $P(A,B)=P(A|B)P(B)$. If you only know $P(A|B)P(B)$ and $P(A|\text{not }B)P(\text{not }B)$, add them to get $P(A)$. That addition is the marginal.

**Bayes** runs the conditional backwards:

$$
P(H|D)=\frac{P(D|H)\,P(H)}{P(D)}.
$$

$P(H)$ is the prior, what you believed before the data. $P(D|H)$ is the likelihood, how expected the data is if the hypothesis is true. $P(H|D)$ is the posterior. The denominator is whatever it takes to make the posteriors of all hypotheses add to 1. Posterior is proportional to likelihood times prior.

Tiny numerical, the one to redo closed-book. A disease has prior $0.01$. The test is positive in $90\%$ of sick people and in $5\%$ of healthy people.

$$
P(+)=0.90\times 0.01+0.05\times 0.99=0.0585,
\qquad
P(\text{sick}|+)=\frac{0.009}{0.0585}\approx 0.154.
$$

A positive test still leaves the person probably healthy, because the disease is rare. Skipping the denominator is how that fact gets lost.

**MAP** picks the hypothesis with the biggest likelihood times prior. If you are only comparing, the shared denominator cancels, so you may skip it. **MLE** is MAP with a flat prior: pick the hypothesis that makes the data most likely. For a Gaussian, the MLE of the mean is the sample mean, and the MLE of the variance is $\sum(x_i-\bar x)^2/n$ (divide by $n$, not $n-1$).

**Naive Bayes** assumes that, once you know the class, the features are independent. Then

$$
P(y|x)\propto P(y)\prod_i P(x_i|y).
$$

You estimate each one-dimensional $P(x_i|y)$ from the training rows of that class (a frequency, or a Gaussian with that class’s mean and variance), multiply, and pick the class with the larger product. The independence is false in real data and still often good enough, because only the comparison has to come out right.

## 2. Did the rule work?

Fix which label you call positive. A **confusion matrix** counts the four outcomes. Label the axes; here the rows are the truth and the columns are the prediction.

|  | Predicted positive | Predicted negative |
|---|---|---|
| Truly positive | TP | FN |
| Truly negative | FP | TN |

$$
\text{accuracy}=\frac{TP+TN}{\text{all}},
\quad
\text{precision}=\frac{TP}{TP+FP},
\quad
\text{recall}=\frac{TP}{TP+FN},
\quad
F_1=\frac{2PR}{P+R}.
$$

Precision answers “of the ones I called positive, how many were?” Recall answers “of the ones that were positive, how many did I catch?” $F_1$ is their harmonic mean. Accuracy alone lies when one class is rare: calling everything negative can score $99\%$ and catch nobody.

## 3. A straight line

[[Linear regression]] predicts $y\approx a_0+a_1 x$, or $Xw$ when there are several inputs. The fit minimises the sum of squared errors. That is least squares: if the column of ones and the column of $x$-values form $A$, and the $y$-values form $b$,

$$
A^TA\hat w=A^Tb.
$$

Two points determine a line by arithmetic; you do not need the matrix. Through the origin, the best slope is $\sum xy/\sum x^2$.

A line through a transformed variable is still this fit. $\ln y$ against $x$ fits an exponential. $\ln y$ against $\ln x$ fits a power. Say which transform you used.

**Gradient descent** does the same job by walking. With loss $L$, one step is $w\leftarrow w-\alpha\nabla L$. For squared error the gradient points along (prediction minus truth) times the input. $\alpha$ too large overshoots; $\alpha$ too small crawls. One numerical step, with a derivative you can write by hand, is the exam version. The closed form and the walk are two ways to the same line.

## 4. A tree

A [[Decision trees|decision tree]] asks one yes/no question at a time. Each question is a feature and a threshold. The rows go left or right. You stop when a leaf is pure, or when you hit a depth or a minimum number of rows. A classification leaf predicts the majority class. A regression leaf predicts the mean of the $y$-values in it.

Which question to ask: the one that makes the children purer than the parent.

**Entropy** of a set of class fractions is

$$
H=-\sum_c p_c\log_2 p_c.
$$

A pure leaf has $H=0$. A 50/50 leaf has $H=1$. **Information gain** is the parent’s entropy minus the weighted average of the children’s entropies, weights $|child|/|parent|$. Pick the split with the largest gain. Gini, $1-\sum p_c^2$, is the other impurity; use it when the question says Gini. The lectures used entropy.

Regression trees use residual sum of squares instead of entropy. The leaf predicts the mean, and a split is good when the two children’s summed squared deviations from their own means are much smaller than the parent’s.

One split, on a table of about ten rows, is the whole numerical. Compute $H$ at the root, $H$ in each child, then the gain. Do it for two candidate features and keep the larger gain.

The classic play/tennis picture, so the diagram has a shape: the first split is Outlook. Overcast goes straight to Yes. Sunny then asks Humidity. Rain then asks Wind.

## 5. Logistic regression

A line can be any real number. A probability has to stay between 0 and 1. The **sigmoid** does that:

$$
\sigma(z)=\frac{1}{1+e^{-z}},
\qquad
z=w\cdot x+b.
$$

$\sigma(z)$ is the predicted probability of the positive class. The loss is **cross-entropy**, not squared error:

$$
L= -\big[y\ln p+(1-y)\ln(1-p)\big].
$$

Squared error on a sigmoid is a bumpy landscape. Cross-entropy is steep when the prediction is confidently wrong, which is what you want. The decision boundary is still the plane $w\cdot x+b=0$, because that is where the probability crosses one half. Fitting $w$ is gradient descent on $L$. There is no normal equation.

## 6. Overfitting, and the three piles of data

**Overfitting:** training error keeps falling while error on new data rises. The model has memorised noise. A tree that is $100\%$ correct on ten rows has probably done this. A line with more coefficients than independent observations will do it too.

What pushes back: more data, a simpler model (shallower tree, fewer features), a penalty on large weights (regularisation), or stopping the walk early.

Split the rows before you fit.

| Pile | Used for |
|---|---|
| Train | fitting the weights, growing the tree |
| Validation | choosing depth, $\alpha$, the number of features |
| Test | one final number, after every choice is frozen |

Tuning on the test set makes the test number optimistic. It is no longer a measurement of new data.

## 7. The later blocks, in the same language

**A neural net** is logistic regression stacked. Each unit computes a weighted sum and passes it through a nonlinearity. A stack of linear units, with no nonlinearity, collapses back into one linear map. **Backpropagation** is the chain rule: the slope of the loss with respect to an early weight is the product of the slopes along the path from that weight to the loss. Forward pass computes the predictions. Backward pass computes those slopes. Gradient descent then takes the step. You can describe that without expanding a three-layer derivative on the paper.

**$k$-means** is unsupervised. Pick $k$ centres. Assign each point to the nearest centre. Replace each centre by the mean of the points assigned to it. Repeat until the assignments stop changing. It minimises the sum of squared distances to centres, and the result depends on where the centres started. Hierarchical clustering is the other syllabus method: merge the closest clusters one at a time and read a dendrogram, with no $k$ chosen in advance.

**PCA** is the Linear Algebra singular-vector fact. Subtract the mean of each feature. The first right singular vector of what remains is the direction of largest variance. Keeping the first few coordinates is a shorter description of the same cloud. It is unsupervised: there are no labels in the calculation.

## Morning card

1. Bayes: write prior, likelihood, and $P(D)$, then divide. MAP compares likelihood times prior.
2. One confusion matrix: precision $TP/(TP+FP)$, recall $TP/(TP+FN)$, $F_1=2PR/(P+R)$.
3. One tree split. Entropy $-\sum p\log_2 p$, then information gain. One split, not a whole tree.
4. One line: normal equation, or one gradient step $w\leftarrow w-\alpha\nabla L$.
5. Logistic: sigmoid $1/(1+e^{-z})$, loss is cross-entropy, boundary where $z=0$.
