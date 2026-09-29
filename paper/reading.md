# Six-dimensional extensions of the Q5 and R5 kissing configurations

**Timofei Iuzhakov and Dmitry Vetrov**  
Manuscript dated 29 September 2026.

[Reference PDF](Conj31.pdf) · [Repository overview](../README.md)

> Full-text reading transcription. The PDF is authoritative; this is not the original TeX source. The theorem and equation numbers follow the manuscript.

<a name="abstract"></a>

## Abstract

We prove that a kissing configuration in $\mathbb R^6$ containing an isometric copy of either $Q_5$ or $R_5$, two $40$-point kissing configurations in $\mathbb R^5$, has at most $70$ points. This proves and strengthens Conjecture 3.1 of Cohn and Rajagopal, which excludes such configurations with $72$ or more points. The additional points are not assumed to lie at prescribed or equal heights. The proof combines a sharp bound for the norms of points of the polar polytope of $Q_5$ and $R_5$ with the classical linear programming bound for spherical codes in $\mathbb S^4$ with maximal inner product $1/5$. If an open half-space contains $16$ additional points, the equality case of this bound forces their heights to coincide and their projections to be outermost points of the polar polytope; an explicit analysis of those points rules this out. For $R_5$, the polar bound follows from a positive polynomial identity with integer coefficients.

<a name="sec:intro"></a>

## 1. Introduction

A *kissing configuration* in $\mathbb R^d$ is a finite set $Z$ satisfying

<a name="eq:kissing"></a>

$$
\lVert z\rVert^2=2\quad(z\in Z),\qquad
 \langle z,z'\rangle\leq 1\quad(z,z'\in Z,\ z\ne z').
$$

*(1.1)*

Thus distinct points of $Z$ are at distance at least $\sqrt2$ from each other, i.e., they subtend an angle of at least $\pi/3$ at the origin. We use this normalization throughout, except where we explicitly project to the unit sphere.

For a long time the only known $40$-point kissing configurations in $\mathbb R^5$ were the $D_5$ root system and a configuration $L_5$ found by Leech [\[4\]](#ref-4). Szöllősi [\[6\]](#ref-6) found a third one, which he denoted by $Q_5$, and Cohn and Rajagopal [\[2, Section 2\]](#ref-2) constructed a fourth one, $R_5$. Both $D_5$ and $L_5$ are cross sections of $72$-point kissing configurations in $\mathbb R^6$, obtained by adding two layers of $16$ points placed over deep holes [\[2, Section 3\]](#ref-2). Cohn and Rajagopal observed that each of $Q_5$ and $R_5$ also has $32$ deep holes, and they checked by a computer search that no $16$ of them are compatible in the way this layered construction requires. This does not exclude extensions in which the additional points lie at other, possibly different, heights. They conjectured [\[2, Conjecture 3.1\]](#ref-2) that no six-dimensional kissing configuration with $Q_5$ or $R_5$ as a cross section contains $72$ or more points.

We prove this conjecture in the following stronger form. Explicit coordinates for $Q_5$ and $R_5$ are given in Section [2](#sec:coordinates).

<a name="thm:main"></a>

**Theorem 1.1**. Let $K\in\{Q_5,R_5\}$, and let $Z\subset\mathbb R^6$ satisfy [(1.1)](#eq:kissing). If

$$
K\times\{0\}\subseteq Z,
$$

then $\lvert Z\rvert\leq70$. Moreover, $Z$ has no other points on the hyperplane $\mathbb R^5\times\{0\}$, and each of the two open half-spaces bounded by this hyperplane contains at most $15$ points of $Z$.

By Lemma [2.1](#lem:center), every isometric copy of $K$ on the sphere $\sqrt2\,\mathbb S^5$ is an orthogonal image of $K\times\{0\}$. Thus Theorem [1.1](#thm:main) proves Conjecture 3.1 of [\[2\]](#ref-2). We do not know whether $70$ is attained (Remark [6.2](#rem:attainment)).

<a name="outline-of-the-proof"></a>

### Outline of the proof

Write an additional point of $Z$ as $(y,h)\in\mathbb R^5\times\mathbb R$. The inequalities $\langle y,k\rangle\leq1$ for $k\in K$ mean that $y$ lies in the polar polytope

$$
P_K=\{y\in\mathbb R^5:\langle y,k\rangle\leq1\text{ for every }k\in K\}.
$$

We first show that $\lVert y\rVert^2\leq5/4$ on $P_K$ and determine all points where equality holds (Proposition [3.1](#prop:polar)). Consequently, $\lvert h\rvert\geq\sqrt3/2$.

Apart from the pole case, which allows only one point in the half-space, we first project $(y,h)$ orthogonally onto $\mathbb R^5$ and then normalize $y$ to $y/\lVert y\rVert\in\mathbb S^4$. The resulting spherical code has maximal inner product at most $1/5$. Applying the Delsarte–Goethals–Seidel linear programming method [\[3\]](#ref-3) gives at most $16$ points; a code attaining $16$ is listed in [\[1, Table 1\]](#ref-1). We include the short proof, since we need the equality conditions. If $16$ points of $Z$ lie above the hyperplane $\mathbb R^5\times\{0\}$, then all of them have height $\sqrt3/2$, their projections $y$ are outermost points of $P_K$ and sum to zero, and the pairwise inner products of the $y$ take only two values. The outermost points of $P_K$ split into two sets of $16$ points that are almost incompatible with each other (Lemma [5.1](#lem:cross)), and this contradicts the equality conditions. The points below the hyperplane are treated in the same way. We do not need a classification of the codes attaining the bound.

<a name="sec:coordinates"></a>

## 2. Coordinates and normalization

Let $e_1,\ldots,e_5$ be the standard basis of $\mathbb R^5$, write $[m]=\{1,\ldots,m\}$, and put

<a name="eq:reflection"></a>

$$
\mathbf 1=(1,1,1,1,1),\qquad s(y)=\langle y,\mathbf 1\rangle,\qquad
 \rho(y)=y-\frac25s(y)\mathbf 1.
$$

*(2.1)*

The map $\rho$ is the orthogonal reflection in the hyperplane $s=0$. Define

<a name="eq:B"></a>
<a name="eq:CQ"></a>
<a name="eq:CR"></a>

$$
\begin{aligned}
 B&=\{-e_i-e_j:1\leq i<j\leq5\},\\
 C_Q&=\{e_i-e_j:1\leq i\ne j\leq5\},\\
 C_R&=\{e_i-e_j:1\leq i\ne j\leq4\}\\
 &\quad\cup\{e_i-e_5:1\leq i\leq4\}\\
 &\quad\cup\left\{e_i-\frac12(e_1+e_2+e_3+e_4)+e_5:1\leq i\leq4\right\}.
 
\end{aligned}
$$

*(2.2)–(2.4)*

We use the coordinates

<a name="eq:configurations"></a>

$$
Q_5=B\cup C_Q\cup\rho(B),\qquad
 R_5=B\cup C_R\cup\rho(B).
$$

*(2.5)*

These are exactly the coordinates of $Q_5$ and $R_5$ given in [\[2, Section 2, Table 2\]](#ref-2). In both cases the layer $B$ of coordinate sum $-2$ is kept and the layer of coordinate sum $2$ is replaced by the reflection $\rho(B)$ of $B$. The middle layer, of coordinate sum $0$, is the $A_4$ root system $C_Q$ for $Q_5$, as in $D_5$, and the set $C_R$ for $R_5$, as in $L_5$ (see [\[2, Section 2\]](#ref-2)). The three layers have $10$, $20$, and $10$ points, respectively. All points have squared norm $2$, and [(1.1)](#eq:kissing) is checked directly.

Both configurations are invariant under $\rho$. The configuration $Q_5$ is invariant under all coordinate permutations, while $R_5$ is invariant under permutations of the first four coordinates. The affine span of each configuration is $\mathbb R^5$: the differences between points of $B$ span the hyperplane $s=0$, and the points of $\rho(B)$ do not lie in the affine hyperplane $s=-2$ containing $B$.

<a name="lem:center"></a>

**Lemma 2.1**. *If an isometric copy of $K\in\{Q_5,R_5\}$ lies on the sphere of radius $\sqrt2$ centered at the origin in $\mathbb R^6$, then an orthogonal transformation of $\mathbb R^6$ maps it to $K\times\{0\}$.*

*Proof.* Since $K$ affinely spans $\mathbb R^5$, every distance-preserving map $K\to\mathbb R^6$ is the restriction of an affine map $k\mapsto Ak+b$, where $A:\mathbb R^5\to\mathbb R^6$ is a linear isometric embedding and $b\in\mathbb R^6$. As $\lVert Ak+b\rVert^2=2=\lVert Ak\rVert^2$ for $k\in K$, we have

$$
2\langle Ak,b\rangle+\lVert b\rVert^2=0\qquad(k\in K).
$$

Subtracting two of these identities shows that $b$ is orthogonal to $A(k-k')$ for all $k,k'\in K$. The vectors $k-k'$ span $\mathbb R^5$, so $A^Tb=0$, and then $\lVert b\rVert^2=-2\langle k,A^Tb\rangle=0$. Thus $b=0$. Extending $A$ to an orthogonal transformation $U$ of $\mathbb R^6$ with $U(k,0)=Ak$, we see that $U^{-1}$ maps the copy to $K\times\{0\}$. ◻

<a name="sec:polar"></a>

## 3. The polar bound and its equality cases

For $K\in\{Q_5,R_5\}$, define

<a name="eq:polar"></a>

$$
P_K=\{y\in\mathbb R^5:\langle y,k\rangle\leq1\text{ for every }k\in K\}.
$$

*(3.1)*

For $S\subseteq[5]$, put

<a name="eq:vS"></a>

$$
v_S=-\frac12\mathbf 1+\sum_{i\in S}e_i,
 \qquad u_i=-e_i+\frac12e_5\quad(i\in[4]).
$$

*(3.2)*

Note that the set $H_K^-\cup H_K^+$ in the next proposition consists only of the vertices of $P_K$ of maximal norm; $P_K$ has other vertices as well.

<a name="prop:polar"></a>

**Proposition 3.1**. For $K\in\{Q_5,R_5\}$, every $y\in P_K$ satisfies $\lVert y\rVert^2\leq5/4$. Equality holds exactly on $H_K^-\cup H_K^+$, where

<a name="eq:HQ"></a>
<a name="eq:HR"></a>
<a name="eq:Hplus"></a>

$$
\begin{aligned}
 H_{Q_5}^-&=\{v_S:S\subseteq[5],\ \lvert S\rvert\leq2\},\\
 H_{R_5}^-&=\{v_S:S\subseteq[4],\ \lvert S\rvert\leq2\}
       \cup\{v_{\{5\}}\}\cup\{u_i:i\in[4]\},\\
 H_K^+&=\rho(H_K^-).
\end{aligned}
$$

*(3.3)–(3.5)*

Each of $H_K^-$ and $H_K^+$ has $16$ points. The coordinate sum $s$ is negative on $H_K^-$ and positive on $H_K^+$.

<a name="subsec:polarQ"></a>

### 3.1. The configuration $Q_5$

Since $P_{Q_5}$ and the norm are invariant under $\rho$, it suffices to consider $s(y)\leq0$. In this half-space the inequalities defining $P_{Q_5}$ are equivalent to

<a name="eq:Qconstraints"></a>

$$
y_i+y_j\geq-1\quad(i\ne j),\qquad
 \max_i y_i-\min_i y_i\leq1,\qquad s(y)\leq0.
$$

*(3.6)*

Indeed, the first two sets of inequalities come from $B$ and $C_Q$. For a point of $\rho(B)$,

$$
\langle y,\rho(-e_i-e_j)\rangle=-y_i-y_j+\frac45s(y)\leq-y_i-y_j,
$$

so the corresponding inequality follows from those for $B$ on this half-space.

Let $m=\min_i y_i$, so $m\leq0$. If $m\geq-1/2$, every coordinate lies in $[m,m+1]$, and hence $(y_i-m)(y_i-m-1)\leq0$, that is,

$$
y_i^2\leq(2m+1)y_i-m(m+1).
$$

Summing and using $2m+1\geq0$ and $s(y)\leq0$, we obtain

<a name="eq:Qsecant"></a>

$$
\lVert y\rVert^2\leq-5m(m+1)\leq\frac54.
$$

*(3.7)*

Equality requires $m=-1/2$ and $y_i\in\{-1/2,1/2\}$ for every $i$. The condition $s(y)\leq0$ then allows at most two positive coordinates.

Now let $m<-1/2$, and fix $i_0$ with $y_{i_0}=m$. For $j\ne i_0$ the inequalities $y_j+m\geq-1$ and $y_j\leq m+1$ give $y_j\in[-1-m,1+m]$. This interval is nonempty, so $b=1+m$ belongs to $[0,1/2)$. Consequently,

<a name="eq:Qstrict"></a>

$$
\lVert y\rVert^2\leq(b-1)^2+4b^2
 =\frac54-\left(\frac12-b\right)\left(5b+\frac12\right)<\frac54.
$$

*(3.8)*

The equality points in the half-space are therefore precisely those in [(3.3)](#eq:HQ), and they satisfy [(3.6)](#eq:Qconstraints). Their coordinate sums are $\lvert S\rvert-5/2<0$, so reflection gives $16$ further equality points, distinct from these. This proves Proposition [3.1](#prop:polar) for $Q_5$.

<a name="subsec:polarR"></a>

### 3.2. A positive identity for $R_5$

Using the symmetries of $R_5$, we may assume that

$$
y_1\geq y_2\geq y_3\geq y_4,\qquad s(y)\leq0.
$$

In this chamber define the affine functions

<a name="eq:forms"></a>

$$
\begin{aligned}
 \ell_1&=y_1-y_2,& \ell_2&=y_2-y_3,& \ell_3&=y_3-y_4,\\
 \ell_4&=1+y_3+y_4,& \ell_5&=1+y_4+y_5,\\
 \ell_6&=1-y_1+y_4,& \ell_7&=1-y_1+y_5,\\
 \ell_8&=1-\tfrac12y_1+\tfrac12y_2+\tfrac12y_3+\tfrac12y_4-y_5,
 &\ell_9&=-s(y).
\end{aligned}
$$

*(3.9)*

The part of $P_{R_5}$ lying in the chamber is exactly the set where all nine functions are nonnegative. Indeed, $\ell_1,\ell_2,\ell_3$ describe the ordering of the coordinates and $\ell_9$ the half-space. Among the pair sums $y_i+y_j$ occurring in the inequalities for $B$, the smallest one with $i,j\leq4$ is $y_3+y_4$, and the smallest one involving $y_5$ is $y_4+y_5$; this gives $\ell_4$ and $\ell_5$. For the three types of points in [(2.4)](#eq:CR), the largest inner products with $y$ are $y_1-y_4$, $y_1-y_5$, and $\tfrac12y_1-\tfrac12y_2-\tfrac12y_3-\tfrac12y_4+y_5$, respectively; this gives $\ell_6$, $\ell_7$, and $\ell_8$. As before, the inequalities coming from $\rho(B)$ are redundant.

The bound follows from the polynomial identity

<a name="eq:certificate"></a>

$$
112\left(\frac54-\sum_{i=1}^5y_i^2\right)
   =\sum_I c_I\prod_{j\in I}\ell_j,
$$

*(3.10)*

where the sum is over the $34$ index sets $I$ listed in Table [1](#tab:certificate) (an entry such as $128$ stands for $I=\{1,2,8\}$) and all $c_I$ are positive integers. To verify [(3.10)](#eq:certificate), substitute [(3.9)](#eq:forms) and expand the right-hand side: all cubic, mixed quadratic and linear terms cancel, and $140-112\sum_i y_i^2$ remains. Since every factor on the right-hand side is nonnegative in the chamber, this proves the bound for $R_5$.

<a name="tab:certificate"></a>

| $I$ | $c_I$ | $I$ | $c_I$ | $I$ | $c_I$ |
|----:|------:|----:|------:|----:|------:|
|  12 |    77 |  13 |    84 |  16 |    56 |
|  17 |    56 |  23 |    77 |  26 |   154 |
|  27 |    14 |  36 |   112 |  38 |    14 |
|  45 |    30 |  49 |    28 |  58 |    14 |
| 128 |    28 | 129 |    14 | 138 |    42 |
| 145 |    30 | 147 |     4 | 148 |    14 |
| 149 |    42 | 158 |    56 | 239 |    14 |
| 245 |    20 | 247 |     2 | 259 |    28 |
| 278 |    56 | 345 |    10 | 349 |    14 |
| 378 |    42 | 458 |    20 | 467 |    18 |
| 478 |    30 | 479 |    20 | 578 |    28 |
| 589 |    28 |   – |     – |   – |     – |

Table 1. The coefficients $c_I$ in [(3.10)](#eq:certificate).

<a name="subsec:equalityR"></a>

### 3.3. Equality for $R_5$

If equality holds in [(3.10)](#eq:certificate), then every term on the right-hand side vanishes. The $12$ quadratic terms already determine all possibilities in the chamber.

If $\ell_1>0$, the terms indexed by $12,13,16,17$ force $\ell_2=\ell_3=\ell_6=\ell_7=0$. Hence

$$
y_2=y_3=y_4=y_5=a,\qquad y_1=a+1.
$$

The term $45$ gives $(1+2a)^2=0$, and therefore

$$
y=(1/2,-1/2,-1/2,-1/2,-1/2).
$$

If $\ell_1=0$ and $\ell_2>0$, the terms $23,26,27$ force $\ell_3=\ell_6=\ell_7=0$. Thus $y_1=y_2=b+1$ and $y_3=y_4=y_5=b$. Again the term $45$ gives $b=-1/2$, so

$$
y=(1/2,1/2,-1/2,-1/2,-1/2).
$$

If $\ell_1=\ell_2=0$ and $\ell_3>0$, the terms $36,38$ give $\ell_6=\ell_8=0$. It follows that

$$
y_1=y_2=y_3=a,\qquad y_4=a-1,\qquad y_5=a+1/2.
$$

Here $\ell_4=2a\geq0$ and $\ell_5=2a+1/2>0$, so the term $45$ implies $a=0$, that is,

$$
y=(0,0,0,-1,1/2).
$$

Finally, suppose $\ell_1=\ell_2=\ell_3=0$, so that the first four coordinates are equal to some $a$. If $\ell_4>0$, the terms $45,49$ give $\ell_5=\ell_9=0$. These equations imply $a=1/3$ and $y_5=-4/3$, which contradicts $\ell_7\geq0$. Thus $\ell_4=0$ and $a=-1/2$, and the term $58$ gives $y_5\in\{-1/2,1/2\}$.

We obtain five points in the chamber. All of them satisfy the nine inequalities and have squared norm $5/4$. Their orbits under permutations of the first four coordinates have sizes $4,6,4,1,1$, respectively, and the union of these orbits is exactly [(3.4)](#eq:HR). All these points have negative coordinate sum, and applying $\rho$ gives the $16$ points with positive coordinate sum. This completes the proof of Proposition [3.1](#prop:polar).

<a name="sec:hemisphere"></a>

## 4. A sharp bound for each half-space

The following lemma is an instance of the Delsarte–Goethals–Seidel linear programming method [\[3\]](#ref-3); its bound is attained by a $16$-point code listed in [\[1, Table 1\]](#ref-1). We include the short proof because the equality conditions are used below.

<a name="lem:LP"></a>

**Lemma 4.1**. Let $x_1,\ldots,x_N\in\mathbb S^4$ satisfy $\langle x_i,x_j\rangle\leq1/5$ for $i\ne j$. Then $N\leq16$. If $N=16$, then

<a name="eq:LPequality"></a>

$$
\sum_{i=1}^{16}x_i=0,\qquad
 \langle x_i,x_j\rangle\in\{-3/5,1/5\}\quad(i\ne j),
$$

*(4.1)*

and for each $i$ there are exactly $10$ indices $j$ with $\langle x_i,x_j\rangle=1/5$.

*Proof.* Set

<a name="eq:f"></a>

$$
f(t)=\left(t+\frac35\right)^2\left(t-\frac15\right)
     =t^3+t^2+\frac3{25}t-\frac9{125}.
$$

*(4.2)*

For a unit vector $x\in\mathbb R^5$, define a matrix and a third-order tensor by

<a name="eq:Qmoment"></a>
<a name="eq:Tmoment"></a>

$$
\begin{aligned}
 Q(x)&=xx^T-\frac15 I_5,\\
 T(x)_{abc}&=x_ax_bx_c-\frac17(x_a\delta_{bc}+x_b\delta_{ac}+x_c\delta_{ab})
 \quad(a,b,c\in[5]).
\end{aligned}
$$

*(4.3)–(4.4)*

Here $\delta$ is the Kronecker delta, and inner products of matrices and tensors are the sums of products of corresponding entries. For unit vectors $x,y$, a direct computation gives

<a name="eq:Qcontraction"></a>
<a name="eq:Tcontraction"></a>

$$
\begin{aligned}
 \langle Q(x),Q(y)\rangle&=\langle x,y\rangle^2-\frac15,\\
 \langle T(x),T(y)\rangle&=\langle x,y\rangle^3-\frac37\langle x,y\rangle.
\end{aligned}
$$

*(4.5)–(4.6)*

For [(4.6)](#eq:Tcontraction), put $U(x)_{abc}=x_a\delta_{bc}+x_b\delta_{ac}+x_c\delta_{ab}$; then $\langle x^{\otimes 3},U(y)\rangle=3\langle x,y\rangle$ and $\langle U(x),U(y)\rangle=21\langle x,y\rangle$.

Since $f(t)=\frac{16}{125}+\frac{96}{175}t+(t^2-\frac15)+(t^3-\frac37t)$, it follows that

<a name="eq:sos"></a>

$$
\sum_{i,j=1}^N f(\langle x_i,x_j\rangle)
 =\frac{16}{125}N^2+\frac{96}{175}\lVert \sum_i x_i\rVert^2
  +\lVert \sum_i Q(x_i)\rVert_F^2+\lVert \sum_i T(x_i)\rVert_F^2,
$$

*(4.7)*

where $\lVert \cdot\rVert_F$ denotes the Euclidean norm of the entries. The polynomial $f$ is nonpositive on $[-1,1/5]$, and $f(1)=256/125$. Thus

<a name="eq:LPbound"></a>

$$
\frac{16}{125}N^2\leq\sum_{i,j=1}^N f(\langle x_i,x_j\rangle)\leq\frac{256}{125}N,
$$

*(4.8)*

If $N=0$, the conclusion is immediate; otherwise division by $N$ gives $N\leq16$.

If $N=16$, both inequalities in [(4.8)](#eq:LPbound) are equalities. Therefore the last three terms in [(4.7)](#eq:sos) vanish, and $f(\langle x_i,x_j\rangle)=0$ for all $i\ne j$. This gives [(4.1)](#eq:LPequality). If $p_i$ is the number of indices $j$ with $\langle x_i,x_j\rangle=1/5$, then taking the inner product of $x_i$ with $\sum_jx_j=0$ gives

$$
0=1+\frac{p_i}{5}-\frac{3(15-p_i)}5,
$$

so $p_i=10$. ◻

The bound in Lemma [4.1](#lem:LP) is attained by the $16$ vectors

$$
\frac1{\sqrt5}(\varepsilon_1,\ldots,\varepsilon_5),\qquad
 \varepsilon_i\in\{-1,1\},\qquad\prod_{i=1}^5\varepsilon_i=1.
$$

Two distinct such sign vectors differ in two or four coordinates, so their inner products are $1/5$ or $-3/5$. These are the vertices of the five-dimensional demicube, rescaled to the unit sphere.

<a name="prop:hemi"></a>

**Proposition 4.2**. Let $K\subset\sqrt2\,\mathbb S^4$ be a finite kissing configuration whose polar polytope $P_K$, defined as in [(3.1)](#eq:polar), satisfies $P_K\subseteq\{y:\lVert y\rVert^2\leq5/4\}$. Suppose that $Z\subset\mathbb R^6$ satisfies [(1.1)](#eq:kissing) and contains $K\times\{0\}$. Put

$$
Z_+=\{(y,h)\in Z:h>0\},\qquad Z_-=\{(y,h)\in Z:h<0\}.
$$

Then $Z\setminus(K\times\{0\})$ has no points with $h=0$, and $\lvert Z_+\rvert,\lvert Z_-\rvert\leq16$. If $\lvert Z_+\rvert=16$ and $Z_+=\{(y_i,h_i):1\leq i\leq16\}$, then

<a name="eq:hemiEquality"></a>

$$
h_i=\frac{\sqrt3}{2},\qquad\lVert y_i\rVert^2=\frac54,
 \qquad\sum_i y_i=0,
$$

*(4.9)*

and

<a name="eq:polarAngles"></a>

$$
\langle y_i,y_j\rangle\in\{-3/4,1/4\}\quad(i\ne j).
$$

*(4.10)*

If $\lvert Z_-\rvert=16$, the same conclusions hold with $h_i=-\sqrt3/2$ in [(4.9)](#eq:hemiEquality).

*Proof.* Let $(y,h)\in Z\setminus(K\times\{0\})$. Its inner products with the points of $K\times\{0\}$ are at most $1$, so $y\in P_K$ and

<a name="eq:height"></a>

$$
h^2=2-\lVert y\rVert^2\geq\frac34.
$$

*(4.11)*

In particular, $h\ne0$.

It suffices to consider $Z_+$, and we may assume $Z_+\ne\varnothing$. If $Z_+$ contains the pole $(0,\sqrt2)$, then by [(4.11)](#eq:height) the inner product of the pole with any other point of $Z_+$ is at least $\sqrt{3/2}>1$; hence $\lvert Z_+\rvert=1$.

Otherwise, write $Z_+=\{(y_i,h_i)\}$; then $y_i\ne0$, and we set $x_i=y_i/\lVert y_i\rVert\in\mathbb S^4$. The heights satisfy $\sqrt3/2\leq h_i<\sqrt2$. For $i\ne j$, the condition $\langle y_i,y_j\rangle+h_ih_j\leq1$ gives

<a name="eq:projection"></a>

$$
\langle x_i,x_j\rangle\leq
 \frac{1-h_ih_j}{\sqrt{2-h_i^2}\sqrt{2-h_j^2}}=g(h_i,h_j).
$$

*(4.12)*

For $h,k\in[\sqrt3/2,\sqrt2)$ we have

<a name="eq:monotone"></a>

$$
\frac{\partial g}{\partial h}(h,k)
 =\frac{h-2k}{(2-h^2)^{3/2}\sqrt{2-k^2}}<0,
$$

*(4.13)*

since $h<\sqrt2<\sqrt3\leq2k$. By symmetry, $g$ is strictly decreasing in each argument. Therefore

<a name="eq:maxprojection"></a>

$$
\langle x_i,x_j\rangle\leq g(\sqrt3/2,\sqrt3/2)=\frac15.
$$

*(4.14)*

In particular, the $x_i$ are distinct, and Lemma [4.1](#lem:LP) gives $\lvert Z_+\rvert\leq16$.

If $\lvert Z_+\rvert=16$, then by Lemma [4.1](#lem:LP) each $x_i$ has some $x_j$ with $\langle x_i,x_j\rangle=1/5$. For such a pair, [(4.14)](#eq:maxprojection) is an equality, and the strict monotonicity of $g$ forces $h_i=h_j=\sqrt3/2$. Thus all heights equal $\sqrt3/2$, and $\lVert y_i\rVert^2=2-h_i^2=5/4$. Since $y_i=\frac{\sqrt5}{2}x_i$, [(4.1)](#eq:LPequality) gives [(4.9)](#eq:hemiEquality) and [(4.10)](#eq:polarAngles). ◻

<a name="sec:exclude"></a>

## 5. Excluding the equality case

It remains to show that the equality case of Proposition [4.2](#prop:hemi) cannot occur for $Q_5$ and $R_5$. Recall that $H_K^-$ and $H_K^+$ are distinguished by the sign of the coordinate sum $s(y)$ in $\mathbb R^5$; this should not be confused with the sign of the height $h$ in $\mathbb R^6$.

<a name="lem:cross"></a>

**Lemma 5.1**. Let $K\in\{Q_5,R_5\}$. A pair $(a,b)\in H_K^-\times H_K^+$ satisfies $\langle a,b\rangle\in\{-3/4,1/4\}$ if and only if it is one of the pairs

<a name="eq:crossPairs"></a>

$$
(v_\varnothing,\rho(v_{\{i\}}))\quad\text{or}\quad
 (v_{\{i\}},\rho(v_\varnothing))\qquad(i\in[5]).
$$

*(5.1)*

For all these pairs, $\langle a,b\rangle=-3/4$.

*Proof.* First let $a=v_S$ and $b=\rho(v_T)$, with $p=\lvert S\rvert\leq2$, $q=\lvert T\rvert\leq2$, and $j=\lvert S\cap T\rvert$. By [(2.1)](#eq:reflection) and [(3.2)](#eq:vS),

<a name="eq:crossCubic"></a>

$$
\langle v_S,\rho(v_T)\rangle=j+\frac{p+q}2-\frac25pq-\frac54.
$$

*(5.2)*

This equals $1/4$ or $-3/4$ if and only if

$$
20j+10(p+q)-8pq=30\quad\text{or}\quad10,
$$

respectively. Reduction modulo $10$ gives $5\mid pq$. As $0\leq p,q\leq2$, this forces $pq=0$, and hence $j=0$. Since then $p+q\leq2$, only $p+q=1$ is possible, which gives [(5.1)](#eq:crossPairs) with inner product $-3/4$.

For $R_5$ we must also consider the points $u_i$, $i\in[4]$. For every point $v_T$ of $H_{R_5}^-$,

<a name="eq:crossMixed"></a>

$$
\langle u_i,\rho(v_T)\rangle=-\frac14-\mathbf 1_{i\in T}
     +\frac12\mathbf 1_{5\in T}+\frac{\lvert T\rvert}5.
$$

*(5.3)*

For $T=\varnothing$ this is $-1/4$. For $\lvert T\rvert=1$, the possible values are $9/20$, $-21/20$, and $-1/20$. For $\lvert T\rvert=2$, we have $T\subseteq[4]$, and the possible values are $3/20$ and $-17/20$. None of these values is $1/4$ or $-3/4$. Since $\rho$ is self-adjoint, this also covers the pairs $(v_T,\rho(u_i))$. Finally,

<a name="eq:crossExtra"></a>

$$
\langle u_i,\rho(u_j)\rangle=\delta_{ij}+\frac3{20},
$$

*(5.4)*

which is never $1/4$ or $-3/4$. ◻

*Proof of Theorem [1.1](#thm:main).* By Propositions [3.1](#prop:polar) and [4.2](#prop:hemi), $Z$ has no points on $\mathbb R^5\times\{0\}$ other than those of $K\times\{0\}$, and $\lvert Z_\pm\rvert\leq16$. Suppose that $\lvert Z_+\rvert=16$. Then the projections $y_1,\ldots,y_{16}$ lie in $H_K^-\cup H_K^+$ and satisfy [(4.9)](#eq:hemiEquality) and [(4.10)](#eq:polarAngles). Let $A=\{y_1,\ldots,y_{16}\}\cap H_K^-$ and $C=\{y_1,\ldots,y_{16}\}\cap H_K^+$. Since $s$ is negative on $H_K^-$ and positive on $H_K^+$, while $\sum_i s(y_i)=0$ by [(4.9)](#eq:hemiEquality), both $A$ and $C$ are nonempty. By [(4.10)](#eq:polarAngles) and Lemma [5.1](#lem:cross), every pair $(a,c)\in A\times C$ is one of the pairs [(5.1)](#eq:crossPairs).

If $v_\varnothing\in A$, then every $c\in C$ is of the form $\rho(v_{\{i\}})$. The only point of $H_K^-$ that forms a pair [(5.1)](#eq:crossPairs) with $\rho(v_{\{i\}})$ is $v_\varnothing$, so $A=\{v_\varnothing\}$ and $\lvert C\rvert\leq5$. If $v_\varnothing\notin A$, then every $a\in A$ is of the form $v_{\{i\}}$, so $C=\{\rho(v_\varnothing)\}$ and $\lvert A\rvert\leq5$. In both cases $16=\lvert A\rvert+\lvert C\rvert\leq6$, a contradiction.

Hence $\lvert Z_+\rvert\leq15$. Applying this to the image of $Z$ under the reflection $(y,h)\mapsto(y,-h)$ gives $\lvert Z_-\rvert\leq15$. Therefore

$$
\lvert Z\rvert=40+\lvert Z_+\rvert+\lvert Z_-\rvert\leq40+15+15=70.
$$

 ◻

<a name="sec:stability"></a>

## 6. A stability consequence

A compactness argument turns Theorem [1.1](#thm:main) into a statement about configurations that contain approximate copies of $Q_5$ or $R_5$.

<a name="cor:stability"></a>

**Corollary 6.1**. There exists $\varepsilon>0$ with the following property. Let $K\in\{Q_5,R_5\}$, and let $U$ be an orthogonal transformation of $\mathbb R^6$. Then no kissing configuration $Z\subset\mathbb R^6$ with at least $71$ points contains $40$ distinct points $z_k$, $k\in K$, such that

$$
\lVert z_k-U(k,0)\rVert<\varepsilon\qquad(k\in K).
$$

*Proof.* Suppose not. Then there are kissing configurations $Z_n$ containing points $z_k^{(n)}$ with $\lVert z_k^{(n)}-U_n(k,0)\rVert<1/n$ for $k\in K_n$. Passing to a subsequence, we may assume that $K_n=K$ is fixed; replacing $Z_n$ by $U_n^{-1}Z_n$, we may assume $U_n=I$; and discarding only points outside the prescribed set of $40$, we may assume $\lvert Z_n\rvert=71$. Label the remaining $31$ points of each $Z_n$ arbitrarily. By compactness of the product of $71$ copies of the sphere $\sqrt2\,\mathbb S^5$, a subsequence of these labeled configurations converges. The conditions [(1.1)](#eq:kissing) are closed, so the limit points again satisfy them; in particular, they are pairwise at distance at least $\sqrt2$ and hence distinct. The limit is therefore a $71$-point kissing configuration containing $K\times\{0\}$, which contradicts Theorem [1.1](#thm:main). ◻

<a name="rem:attainment"></a>

*Remark 6.2*. The proof of Corollary [6.1](#cor:stability) gives no explicit value of $\varepsilon$. We do not know the largest size of a kissing configuration in $\mathbb R^6$ containing $Q_5$ or $R_5$; in particular, we do not know whether the bound $70$ in Theorem [1.1](#thm:main) is attained.

<a name="computer-verification"></a>

### Computer verification

The accompanying exact-arithmetic Python script `verify.py`, supplied as ancillary material, checks the identity [(3.10)](#eq:certificate), the coordinates of $Q_5$ and $R_5$, the sets $H_K^\pm$, and the inner products [(5.2)](#eq:crossCubic)–[(5.4)](#eq:crossExtra). As a consistency check, it also treats the two known $72$-point kissing configurations in $\mathbb R^6$ with a $D_5$ cross section, namely the $E_6$ root system and the configuration of Leech [\[5\]](#ref-5). The proof does not depend on these computations.

<a name="acknowledgments"></a>

### Acknowledgments

During the preparation of this manuscript, the authors used an AI language model for assistance with the mathematical analysis, the verification script, the literature search, language editing, and typesetting. The authors take full responsibility for the content of the paper.

<a name="references"></a>

## References

<a name="ref-1"></a>

\[1\] H. Cohn and A. Kumar, *Universally optimal distribution of points on spheres*, J. Amer. Math. Soc. **20** (2007), no. 1, 99–148, [doi:10.1090/S0894-0347-06-00546-7](https://doi.org/10.1090/S0894-0347-06-00546-7), [arXiv:math/0607446](https://arxiv.org/abs/math/0607446).

<a name="ref-2"></a>

\[2\] H. Cohn and I. Rajagopal, *Variations on five-dimensional sphere packings*, Discrete Comput. Geom. **76** (2026), no. 3, 1660–1678, [doi:10.1007/s00454-026-00841-x](https://doi.org/10.1007/s00454-026-00841-x), [arXiv:2412.00937](https://arxiv.org/abs/2412.00937).

<a name="ref-3"></a>

\[3\] P. Delsarte, J. M. Goethals, and J. J. Seidel, *Spherical codes and designs*, Geom. Dedicata **6** (1977), no. 3, 363–388, [doi:10.1007/BF03187604](https://doi.org/10.1007/BF03187604).

<a name="ref-4"></a>

\[4\] J. Leech, *Five dimensional non-lattice sphere packings*, Canad. Math. Bull. **10** (1967), 387–393, [doi:10.4153/CMB-1967-037-5](https://doi.org/10.4153/CMB-1967-037-5).

<a name="ref-5"></a>

\[5\] J. Leech, *Six and seven dimensional non-lattice sphere packings*, Canad. Math. Bull. **12** (1969), 151–155, [doi:10.4153/CMB-1969-014-1](https://doi.org/10.4153/CMB-1969-014-1).

<a name="ref-6"></a>

\[6\] F. Szöllősi, *A note on five dimensional kissing arrangements*, Math. Res. Lett. **30** (2023), no. 5, 1609–1615, [doi:10.4310/MRL.2023.v30.n5.a13](https://doi.org/10.4310/MRL.2023.v30.n5.a13), [arXiv:2301.08272](https://arxiv.org/abs/2301.08272).

