# A proof of Cohn and Rajagopal's Conjecture 3.1

Contact email: <yuzhakovtimofei@gmail.com>

## Six-dimensional extensions of the Q5 and R5 kissing configurations

**Timofei Iuzhakov and Dmitry Vetrov**  
Manuscript dated **29 September 2026** · Repository version **v1.0.0**

**We prove that a six-dimensional kissing configuration containing an isometric copy of either $Q_5$ or $R_5$ has at most 70 points.** This proves and strengthens Conjecture 3.1 of Henry Cohn and Isaac Rajagopal in *Variations on five-dimensional sphere packings*, which rules out 72 or more points under the same prescribed-section condition. No common-height or two-layer assumption is imposed on the additional points.

[**Read the complete paper (PDF, 9 pages)**](paper/Conj31.pdf) · [Full text (Markdown)](paper/reading.md) · [HTML reading edition](https://ppadfoot.github.io/cohn-rajagopal-conjecture-3-1/paper/reading.html) · [Verification](REPRODUCIBILITY.md) · [Citation](CITATION.cff)

This repository contains the complete manuscript and its exact-arithmetic supplement, not only an announcement. An arXiv submission is planned; **no arXiv identifier for this manuscript has yet been assigned in this release**. The identifier `2412.00937` below refers to the paper that posed the conjecture, not to our proof.

## Main theorem

Use the normalization

$$
\|z\|^2=2,\qquad \langle z,z'\rangle\leq1\quad(z\ne z').
$$

Let $K\in\{Q_5,R_5\}$ and let $Z\subset\mathbb{R}^6$ be a finite kissing configuration with $K\times\{0\}\subseteq Z$. **Theorem 1.1** gives

$$
|Z|\leq70.
$$

There are no additional points in $\mathbb{R}^5\times\{0\}$, and each of the two open half-spaces contains at most 15 points. Thus the bound is $40+15+15=70$.

An isometric copy need not be placed in these coordinates in advance: Lemma 2.1 reduces that formulation to the displayed one by an orthogonal transformation. This is a theorem about extensions of **two prescribed configurations**, not an upper bound for arbitrary six-dimensional kissing configurations. The paper does not establish that 70 is attained.

## Which conjecture is proved?

The source is **Conjecture 3.1**, in Section 3 of:

Henry Cohn and Isaac Rajagopal, *Variations on five-dimensional sphere packings*, Discrete & Computational Geometry **76** (2026), 1660–1678. [Journal article](https://doi.org/10.1007/s00454-026-00841-x) · [arXiv:2412.00937](https://arxiv.org/abs/2412.00937).

Cohn and Rajagopal excluded a particular continuation using 16 compatible deep holes in each new layer. Their conjecture also concerns extensions whose additional points have other, possibly unequal, heights. The proof in this repository covers those arbitrary heights.

This is **not** the four-color density conjecture (Conjecture 4.1 in the same source).

## Proof in brief

The full proofs, coordinates, equality cases and coefficient table are in the manuscript.

1. **Polar geometry.** For $K=Q_5,R_5$, the polar polytope
   $P_K=\{y:\langle y,k\rangle\leq1\text{ for all }k\in K\}$
   satisfies $\|y\|^2\leq5/4$. Its 32 outermost points are described explicitly. For $R_5$, a 34-term positive polynomial identity proves the bound.
2. **Unrestricted heights.** An additional point $(y,h)$ has $h^2\geq3/4$. Except for the separately treated pole, normalized projections of points in one open half-space form a code on $S^4$ with inner products at most $1/5$.
3. **Sharp equality.** The classical linear programming bound is 16. For the upper half-space, equality forces every height to be $\sqrt{3}/2$, the projections sum to zero, and their inner products belong to $\{-3/4,1/4\}$.
4. **Incompatibility.** The outermost polar points of $Q_5,R_5$ cannot meet those equality conditions. Each half-space therefore contains at most 15 additional points.

Corollary 6.1 also gives a qualitative stability statement: some positive tolerance excludes approximate copies inside configurations of at least 71 points. No numerical tolerance is claimed.

## Verify the supplementary calculations

Python **3.10 or later** and the standard library suffice for the main checks. From the repository root:

```sh
python3 tools/check_repository.py
```

This checks the SHA-256 manifest, runs the exact verifier twice, compares both outputs with the committed reference result, and runs three deliberate-corruption tests. It also checks local HTML navigation. Individual commands and the exact scope of each test are in [REPRODUCIBILITY.md](REPRODUCIBILITY.md).

The checks cover the 34-term identity, coordinates, polar feasibility, cross-pair products and positive controls. Finite projection and tensor spot checks **do not** replace the analytic proofs in the manuscript. No numerical optimizer, external service or original Cohn–Rajagopal search code is needed for the main checks.

## Files

| Location | Contents |
|---|---|
| `paper/Conj31.pdf` | Latest supplied PDF with both author names; the reference manuscript for this version. |
| `paper/reading.html`, `paper/reading.md` | Searchable reading editions with the full argument and references. |
| `anc/` | Exact verifier, certificate data and negative tests. |
| `verification/` | Deterministic reference outputs and PDF-table binding check. |
| `CITATION.cff`, `CITATION.bib` | Citation metadata for the manuscript, rather than a software-only citation. |
| `release-manifest.json`, `SHA256SUMS` | Version identity and file integrity information. |
| `VERSION_RECORD.md` | How to identify and preserve the first public repository version. |

The final PDF is included without changing its bytes. The HTML/Markdown editions are transcriptions for reading and discovery; the PDF is authoritative. Original TeX for the author-edited final PDF is not included in this initial package. `paper/certificate_table.tex` contains only the certificate table used by the verifier, not the full paper source.

## Cite this work

Timofei Iuzhakov and Dmitry Vetrov, *Six-dimensional extensions of the Q5 and R5 kissing configurations*, manuscript, 2026, repository version v1.0.0.

Use [CITATION.bib](CITATION.bib), or GitHub's **Cite this repository** panel. Include a release or commit identifier when a particular version matters. The release record is [here](https://github.com/ppadfoot/cohn-rajagopal-conjecture-3-1/releases/tag/v1.0.0); it becomes available when the maintainers publish that release.

When an arXiv identifier becomes available, the current README and citation metadata can link to it without rewriting the first release.

## Version record and reuse

The manuscript bears the date 29 September 2026. **That printed date is not a claim about when the files became public.** For the public disclosure time, consult the server-recorded publication time of the GitHub release. File hashes identify content; on their own they do not establish a public timestamp, mathematical correctness or worldwide priority.

For an immutable release, preserve the attached PDF, repository archive, checksum manifest and release attestation. See [VERSION_RECORD.md](VERSION_RECORD.md).

No open-source or Creative Commons license has been assigned automatically; see [RIGHTS.md](RIGHTS.md). The manuscript's acknowledgment of AI assistance is retained in the PDF and full-text reading edition. Questions or corrections may be submitted through the repository's Issues tab.
