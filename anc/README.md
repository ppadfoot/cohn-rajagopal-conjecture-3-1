# Exact-arithmetic supplement

The reference manuscript is `../paper/Conj31.pdf`, by Timofei Iuzhakov and Dmitry
Vetrov. Python 3.10+ and the standard library suffice.

From the repository root:

```sh
python3 anc/verify.py --output /tmp/conj31-checks.json
python3 anc/test_verifier.py --output /tmp/conj31-negative-tests.json
```

`verify.py` and `test_verifier.py` preserve the previously checked code unchanged.
Only the human-readable `source` field in `certificate.json` was updated to point
to equations (3.9)-(3.10) and Table 1 of the final manuscript. All nine affine
forms and all 34 coefficient/index pairs are unchanged. The printed table used
by the code is `../paper/certificate_table.tex`.

The code checks finite algebra, coordinates, polar feasibility, all cross pairs,
a chamber-vertex enumeration and known positive controls. The full theorem,
arbitrary-height reduction, equality-case coverage and compactness argument are
proved in the paper. Finite tensor/projection spot checks are not a substitute
for those analytic proofs. This code is not a formal proof-assistant verification
and is not the original Cohn–Rajagopal search code.

See `../REPRODUCIBILITY.md` for the full procedure and expected outputs.
