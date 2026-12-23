# Out-of-sample source transfer and a follow-up on MWIS

## Frozen evaluation

The [preselection](preselection.md) and [retrieval code](blind.py) were frozen on the fork at 9076a3d before the four documents were scanned. Notebook paths came from [documentation link metadata](https://github.com/pasqal-io/Pulser/tree/03458f54d67d189f8f06217510838ad9c171d981/docs/source/tutorials). Each retrieved blob matched its Git object identifier. No exact tutorial title was found in the accessible Python, Markdown or JSON material in phases II through VII or research. This establishes a limited project-local check. There is no independent custodian or assurance against prior model exposure. The four public documents share a repository and authoring ecosystem.

The original phase VII parser was attempted on each Markdown and code cell with its original width setting of twelve as a **syntax transfer baseline**. Its original geometry remains specific to the AFM problem. Matching a cell alone would not have certified another experiment. The second grammar uses literal features of delimited math and Python syntax to retrieve pairs of cells. No cell ran during retrieval. Unmatched documents were retained. All four abstentions are by design for feature-only evidence.

| Notebook | Delimited math fragments | Phase VII two-sided acceptance | Feature links |
|---|---:|---|---|
| Local addressability with DMM | 7 | No | None |
| State preparation with the SLM mask | 19 | No | None |
| QAA for MWIS | 67 | No | Inverse sixth power |
| Three-atom XY spin chain | 18 | No | None |

The [frozen output](../runs/20261223-phase-viii/blind.json) covers 111 fragments. One shared feature linked Markdown cells 14 and 31 to Python cells 21 and 41 in the MWIS example. All indices are zero-based. The single retrieval and zero complete transfers are descriptive coverage results. Accuracy, sensitivity and prevalence cannot be calculated without independently established labels. The frozen method did not diagnose a fault.

## Exploratory analysis after opening the retrieved example

The [MWIS notebook](https://github.com/pasqal-io/Pulser/blob/03458f54d67d189f8f06217510838ad9c171d981/tutorials/applications/QAA%20to%20solve%20a%20MWIS%20problem.ipynb) presents an interaction proportional to inverse sixth power in cell 14. Cell 40 describes the drive scale as the maximum energy of two non-connected nodes. Interpreting energy in angular-frequency units and using the positive device interaction coefficient C, the literal reading is

    max { C / distance(i,j)^6 | j < i and Q[i,j] = 0 }.

The [diagnostic](mwis.py) binds the source by SHA-256, extracts the matrix, the interaction exponent, the inner range stop, and the final factor. Other structure was reviewed manually and is trusted only on this pin. The nonedges of the matrix in cell 9 are (2,1) and (3,1). The loop in cell 41 ends before i−1 and visits only (3,1). It then multiplies the resulting interaction by ten. The factor may be a deliberate heuristic. The source does not establish which scientific convention should be preferred.

Two synthetic one-dimensional coordinate assignments use the original graph and C=1. These examples test the function on alternative coordinates, without claiming physical feasibility. The original cell 41 is executed on both and checked against the exact arithmetic.

| Coordinates by node index | Literal maximum | Cell 41 |
|---|---:|---:|
| 0, 1, 2, 11 | 1 | 1/100000 |
| 0, 1, 11, 2 | 1 | 10 |

The optional native replay runs the original mapping procedure from cells 21 and 22 with MockDevice, constructs the register and sequence, then replays cell 41. It records optimizer success, coordinates, nonedge interactions and the ratio to the literal maximum in the workflow artifact. The nearest nonedge can change under numerical perturbation. No claim follows about preparation quality, graph encoding optimality, hardware or whether a historical correction exists. The comparison with cell 40 was devised after retrieval. It is development evidence, outside the frozen transfer count.

## Reproduction

Use the after checkout of Pulser in the [preselection](preselection.md). CPython 3.12 and the standard library suffice for the frozen scan. The cell replay needs NumPy and SciPy, plus Pulser 1.9.0 for the native mapping.

    python -m unittest phase8.test_blind
    python -m phase8.blind after > /tmp/blind.json
    diff runs/20261223-phase-viii/blind.json /tmp/blind.json
    python -m phase8.mwis after > /tmp/mwis.json
    diff runs/20261223-phase-viii/mwis.json /tmp/mwis.json
    python -m phase8.mwis after --native
