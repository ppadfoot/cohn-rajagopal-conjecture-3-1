# Reproduce the checks

## Complete local check

From the repository root, with Python 3.10 or later:

```sh
python3 tools/check_repository.py
```

The complete command uses the Python standard library, performs no network calls,
and writes temporary outputs outside the tracked repository. It verifies the
checksum manifest, checks local HTML links, runs `anc/verify.py` twice, compares
the outputs byte for byte with `verification/checks.json`, and runs the three
negative tests in `anc/test_verifier.py`.

Success means those stated checks passed. It does not mean the mathematical
argument was formalized or independently peer reviewed.

## Individual checks

```sh
python3 tools/checksums.py
python3 anc/verify.py
python3 anc/test_verifier.py
```

The committed reference results are `verification/checks.json` and
`verification/negative_tests.json`. The verifier uses exact `fractions.Fraction`
arithmetic. There is no optimizer, random seed, checkpoint or external input.

| Check | Meaning |
|---|---|
| 34 positive coefficient terms | Exact polynomial expansion equals `140 - 112*(y1^2+...+y5^2)`. |
| 3,120 shell pairs | Coordinates, squared norms, affine spans and pair profiles of the four supplied shells. |
| 2,560 polar inequalities | Feasibility of the listed outermost points. |
| 512 cross pairs | Exact comparison with the two allowed equality-case inner products. |
| 126 active bases | Auxiliary chamber enumeration; not a premise of the analytic proof. |
| 16-point demicube | Known sharp spherical code and its moment/neighbor checks. |
| 121 projection and 225 tensor tests | Finite rational spot checks only; the general inequalities are proved in the paper. |
| Two 72-point positive controls | 2,556 pair checks for each known continuation with a D5 section. |
| Three corrupted fixtures | An altered coefficient, a nonpositive coefficient and a changed printed table must be rejected. |

## Bind the actual PDF table to the certificate

An optional check reads Table 1 from the final PDF's text layer and expands the
result using exact arithmetic:

```sh
python3 -m pip install -r tools/requirements-pdf-audit.txt
python3 tools/check_pdf_table.py
```

`verification/pdf-table-binding.json` records the executed check, including the
SHA-256 of the PDF. This optional step needs PyMuPDF; the main verification above
does not. The nine affine forms are read from `anc/certificate.json` and were
matched to equation (3.9) during preparation. The coefficients are extracted
from the PDF itself, rather than copied from a remembered result.

## Full-text reading editions

The PDF is the reference article. `paper/reading.md` and `paper/reading.html` are
transcriptions with the same theorem and equation numbering, all proof sections,
Table 1 and six bibliography entries. HTML mathematics is pre-rendered as MathML;
reading the page does not require fetching a JavaScript mathematics library.
The final author-edited typesetting source is not included or replaced with an
older source version.

## Changes and integrity

After intentional edits, review the changes and regenerate the checksums:

```sh
python3 tools/checksums.py --write
python3 tools/check_repository.py
```

Do not run `--write` merely to hide an unexpected mismatch. Released files should
be preserved; use a new release version for subsequent changes. A checksum
identifies bytes. It is not an independent timestamp or a certificate of the
continuous mathematical theorem.
