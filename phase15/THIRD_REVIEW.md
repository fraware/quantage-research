# Exploratory F review

Internal manual review after receiving the prediction seal. I also selected these sources. I did not consult engine predictions, correction histories or external package implementations. I inspected the text and separately calculated ideal states. All claims below assume ordinary gate semantics, successful construction, all-zero inputs and qubit zero least significant. A preparation claim attaches to the stated stage of execution. A measurement collapses the state and a later decoding circuit changes it. Those facts matter for defining the comparison.

I found no clear preparation contradiction in these twelve sources. The collection heavily repeats simple Bell and GHZ templates. Distinct repositories do not supply twelve independent scientific challenges. Conditional controls and scope qualifications follow.

## Algebra and individual source alignment

Apply H to zero on wire 0, creating two equal positive amplitudes. Each CX from wire i to i+1 copies the correlated bit into a fresh zero. Induction gives (|0ⁿ⟩+|1ⁿ⟩)/√2 before measurement for all positive widths. The expected extreme-word probabilities are 1/2 each. At n≥2 the state is entangled across every nontrivial cut because its two branches are orthogonal on both sides. X on all wires jointly has expectation +1. One sign flip would give −1 with precisely the same computational probabilities.

- **F01, lines 11–22.** Bell is correct directly after line 14. X on wire zero and Z on wire one yield (|01⟩−|10⟩)/√2. CX then H on zero decode to 11 with certainty, up to global phase. A Bell check on the final state would be attached to the wrong stage. A fixed sequence does not demonstrate transmission of arbitrary bits.
- **F02, lines 6–13 and 21–27.** The statevector is Bell plus. The plot title names the two branches with conventional implicit normalization. The histogram comes from computed state probabilities.
- **F03, lines 4–19.** The preparation and ideal counts are correct. See below for the separate fidelity interpretation.
- **F04, lines 14–25.** Bell at the call to verify_circuit. No conclusion on the behavior or soundness of the external verifier.
- **F05, lines 14–25.** The embedded string describes a correct Bell preparation. Its content is a fragment passed to an external helper. Actual execution or subsequent measurement is outside this assessment.
- **F06, lines 3–18.** Two functions. Both the Bell preparation and the variable-width GHZ preparation satisfy the stated ideal contracts for their respective widths, taking n≥2 for entanglement.
- **F07, lines 4–7, 13–20 and 28.** Correct state and support under ideal conditions. Observing only even words is insufficient by itself to infer entanglement. The specified gates support the claim. Distance is not an experimental variable here.
- **F08, lines 4–12.** Zero at the first statevector query and plus at the second. Both statements are correct in their own scopes.
- **F09, lines 3–5.** The premeasurement state is plus. The two outcomes are equiprobable. No exact equality of finite shot counts follows.
- **F10, lines 6–13.** Conditional on a valid configuration with at least two qubits, the GHZ claim follows by induction. The separate variational builder at lines 15–26 does not assert a GHZ output.
- **F11, lines 1–17.** Bell is correct. The comment at lines 9–10 describes two classical bits and a second argument, but line 11 allocates only quantum wires. This is a local documentation discrepancy. No measurement uses those missing bits.
- **F12, lines 20–36 and 54–76.** The 20-wire version follows by induction. The stated ideal 50/50 law is correct. Extreme-word frequencies verify population support in a sample, not the relative phase or backend fidelity. Hardware, timing and memory claims are outside the comparison.

## F03 and the observable being scored

Lines 13–19 explicitly define the score as rounded even support. For positive shots equal to the histogram total this implements the documented quantity. For a general density matrix let p,q be the 00 and 11 populations. The population score before rounding is p+q. Squared overlap with Bell plus equals (p+q)/2 + Re ρ₀₀,₁₁. Keeping all four populations fixed permits every value from (p+q)/2−√(pq) to (p+q)/2+√(pq) by varying only that real off-diagonal entry within its positive block. At p=q=1/2 the entire unit interval is possible. In particular Bell minus scores one with zero overlap. The score therefore cannot be interpreted as general state fidelity. The local definition makes this an interpretation boundary rather than a contradiction of a specified overlap formula.

## Independent finite replay

Python 3.12.16 using the standard library and assertions enabled. Sparse amplitudes are unnormalized integers. Common normalization cancels in each law. The calculation passed for all widths 1–20, for the explicit F01 decoder and for opposite Bell signs. It checks the derived models. Source correspondence was reviewed manually. No supplied code was executed.

```python
from fractions import Fraction as F

def h(state):
    out={}
    for x,a in state.items():
        out[x^1]=out.get(x^1,0)+a
        out[x]=out.get(x,0)+(-a if x&1 else a)
    return {x:a for x,a in out.items() if a}

def cx(state,i):
    return {x^(((x>>i)&1)<<(i+1)):a for x,a in state.items()}

def law(state):
    norm=sum(a*a for a in state.values())
    return {x:F(a*a,norm) for x,a in state.items()}

s={0:1}
assert law(s)=={0:1}
s=h(s)
for n in range(1,21):
    if n>1:
        s=cx(s,n-2)
    assert s=={0:1,2**n-1:1}
    assert law(s)=={0:F(1,2),2**n-1:F(1,2)}
pair=cx(h({0:1}),0)
coded={x^1:(-a if x&2 else a) for x,a in pair.items()}
assert coded=={1:1,2:-1}
assert law(h(cx(coded,0)))=={3:1}
other={0:1,3:-1}
assert law(pair)==law(other)
assert sum(pair[x]*other[x] for x in pair)==0
```
