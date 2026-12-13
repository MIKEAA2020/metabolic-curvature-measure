# Observation maps and biological identifiability (v52)

## Observation map

Let `z` be a semantic state, `x` a native domain state, and `Y` an
observed measurement, with

```
z --E--> x --O--> Y,     H = O o E.
```

`H` is identifiable on a state class if it is injective there: if
`H(z1)=H(z2)`, then `z1=z2`. For stochastic observations, equality of
induced probability laws replaces equality of observations. If two
semantic states have the same observation law, no measurement using
that readout alone can distinguish them.

This is a necessary condition for biological identification, not
evidence that it holds. A public dataset must specify `E`, `O`, the
state class, the readout, and the observation noise model.

## Evidence hierarchy

| Level | Required result | Present status |
|---|---|---|
| F0 | Mathematical well-definedness | Established for the declared binary realization |
| F1 | Verified semantic realization | Exact rational and symbolic checks supplied; independent review remains |
| F2 | Explicit biological observation map | Open |
| F3 | Descriptive agreement with public observations | Existing condition-dependent evidence only |
| F4 | Discrimination against alternative explanations | Not established |
| F5 | Independent biological validation | Not established |
| F6 | Biological causal realization of the semantic loop | Not established |

The hierarchy allows mathematical progress without treating public
transcription data as validation of the semantic loop.
