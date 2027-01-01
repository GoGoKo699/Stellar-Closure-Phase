# Verifying the finite examples

Use Python 3.10 or later with NumPy. Run the following command from the repository root, with assertions enabled.

```sh
python3 verification/check.py
```

Expected output

```text
21 density-matrix readouts and 3 limiting score identities passed.
```

The test compares the full matrix transformation with the reduced click law at seven ring sizes and three visibilities. It also evaluates the information integral on a 2,048-point grid. This checks signs, normalization and the information factor. The asymptotic minimax converse needs the likelihood argument.

[Scientific reading route](../science/README.md) · [Test source](check.py) · [Overview](../README.md)
