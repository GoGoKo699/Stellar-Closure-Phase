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

## Changing phases

Run `python3 verification/check_affine.py` with the same environment. Expected output

> `64 products passed for both harmonics, including opposite phases.`

The [affine check](check_affine.py) computes output probabilities from normalized two-port modes for triangles and squares. It verifies both moments of the complex score and the product for single and double turns under sampled offsets and slopes. It normalizes before comparison to detect errors even at faint occupation. These finite calculations check the [receiver](../science/affine.md). The all-measurement lower bound uses the purification proof.

[Scientific reading route](../science/README.md) · [Test source](check.py) · [Overview](../README.md)
