# Internal source review after the prediction seal

I curated this convenience sample and reviewed it after the seal signal. I did not consult any prediction outputs or correction histories. This is a separate manual assessment inside the same project. It is neither external custody nor an expert trial. I analyzed the source text and wrote independent mathematical calculations. I never executed the supplied files.

Assume standard ideal gate semantics, zero initial state, successful construction and Qiskit ordering with qubit zero least significant. Claims concern the measurement law, conditional on reaching that measurement. Imports, environment, compiler, backend and version compatibility are separate questions. For single-occurrence tests all other gates stay fixed.

## Contracts and outcomes

**D01, lines 14–28, 32, 40.** The first Hadamard creates two equal positive amplitudes. Each CX copies the last correlated bit onto the next unused zero. Induction gives GHZ for every positive width. The default has probability 1/2 each on 000 and 111. Width five gives 00000 and 11111. The two CX gates at width three agree with the profile. Computational counts alone do not certify coherence. The claim is about preparation and is supported by the gates.

**D02, lines 8–11, 27–38, 40–61.** With the default one qubit and two layers, no CX occurs. The two Y rotations add and the expected integer is sin²((θ₀+θ₁)/2). Either occurrence independently spans the entire probability range. At larger widths the statistic is the histogram average of the unsigned binary integer, not a spin mean. It is unbiased for that target with successful sampling at the requested shot count. No particular numerical expectation is stated. The annotation uses an unimported Iterable, a construction problem under eager annotation evaluation in a clean namespace. A one-qubit default does not establish an entanglement claim about arbitrary layers.

**D03–D06.** For m positive counting bits, N=2^m and phase f in turns, the pre-inverse-transform amplitudes are exp(2πifx)/√N. The inverse Fourier transform gives a point mass at Nf for an exact grid phase, otherwise

    p(y) = [sin(πN(f−y/N)) / (N sin(π(f−y/N)))]².

At exact grid phases, changing a single controlled phase by Δ multiplies half the summands at that peak by exp(iΔ), so its probability becomes cos²(Δ/2). At half-grid phases the two nearest peaks are equal. A single controlled phase is still detectable there. At a nearest peak the Fourier sum factors into one factor per bit. Each unperturbed factor has positive modulus, and the altered factor vanishes for a suitable shift. These conclusions use fixed eigenstate one. Preparing eigenstate zero would disable all these controlled phases.

- **D03, lines 19–32, 36–54.** The phase 3/8 gives 011 with certainty and decodes to 3/8. The example's exact claim is supported.
- **D04, lines 17–41, 43–51.** The T phase 1/8 gives 001 ideally. If the optional imports fail there is no experiment. The fallback uses a primitive named Sampler. No Aer provider assertion follows from the circuit text alone.
- **D05, lines 19–53.** The sum called lam equals θ/N for odd sampled integer θ. Multiplication by π puts the phase at θ/(2N) turns as required for inexact estimation. Folding the angle preserves the unitary. Half-grid ambiguity is intentional.
- **D06, lines 24–57.** Exact mode samples θ/N and stores the corresponding m-bit word. Inexact mode uses odd θ over 2N. Swapping the two controlled-phase wires preserves the diagonal action. The exact reference agrees. The positive-bit restriction matters because the sampler with zero precision and an exact target would reject zero indefinitely.

**D07, lines 6–11, 28–29.** Support exactly matches the stated 00 and 11. Both have probability 1/2. Their joint appearance is not guaranteed in a finite sample. The text is naturally read as a support statement.

**D08, lines 4–28.** Both inputs start in zero, so the swap acts trivially. The two Hadamards cancel and the explicit inversion makes the measured bit one with certainty. For pure inputs u,v the one probability is (1+|⟨u,v⟩|²)/2 with this inversion. No conflicting label is supplied.

**D09, lines 7–23 and 26–52.** The helper functions are separate. If the preparation is passed to the measurement helper, the Z probabilities are 1/2 each for every rotation angle. Inserting a final H changes the zero probability to (1+cos θ)/2. There is no top-level composition or explicit claim of phase sensitivity. The conversion helper discards later space-separated register fields as documented.

**D10, lines 19–37.** All four words have probability 1/4 at every angle. After the initial Hadamards, CX permutes basis words and RZ changes only their phases. Let a,b,c,d denote the four RZ angles in application order. The two CX operations restore the original bits u,v. The final phase up to a global constant is (a+c)u + b(u XOR v) + dv. For X readout on qubit zero the mean is cos(a+c)cos(b). On qubit one it is cos(d)cos(b). A single final H on a suitable site therefore exposes each occurrence around the supplied 0.1 radians. The source does not predict an angle-dependent measured law.

## Adjudication

I found no unambiguous scientific prediction contradicted by its ideal circuit in these ten files. D09 and D10 present useful intervention opportunities. D02 raises a runtime issue. D05 and D06 are related by a benchmark lineage acknowledged in D05, so distinct repository identifiers do not imply independent scientific tasks. This set alone cannot support a sensitivity estimate for scientific errors.

## Independent finite cross-check

The following Python and NumPy calculation tests 252 grid and half-grid instances, exact peak suppression, and 625 D10 angle tuples. It passed with Python 3.12.16 and NumPy 2.3.5. It constructs its own mathematical models and leaves source-to-formula correspondence to the derivations above.

```python
import numpy as np
from itertools import product
for n in range(1,7):
 N=1<<n
 indices=np.arange(N)
 for k in range(2*N):
  phi=k/(2*N)
  phases=np.ones(N,dtype=complex)
  for bit in range(n):
   alpha=(k*(1<<bit)/N)%2
   alpha-=2*(alpha>1)
   phases*=np.exp(1j*np.pi*alpha*((indices>>bit)&1))
  y=abs(np.fft.fft(phases)/N)**2
  ref=(indices==k//2).astype(float) if k%2==0 else 1/(N*np.sin(np.pi*(phi-indices/N)))**2
  np.testing.assert_allclose(y,ref,rtol=0,atol=1e-12)
  if k%2==0:
   for bit in range(n):
    edited=phases*(1-2*((indices>>bit)&1))
    assert abs(np.fft.fft(edited)[k//2]/N)<1e-12
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
C=np.eye(4)[[0,3,2,1]]
I=np.eye(2)
def R(t):
 return np.diag(np.exp(1j*t*np.array([-.5,.5])))
X=np.array([[0,1],[1,0]])
for a,b,c,d in product([0.,.1,.3,1.8,np.pi],repeat=4):
 v=np.kron(R(d),R(c))@C@np.kron(R(b),R(a))@C@np.ones(4)/2
 np.testing.assert_allclose(abs(v)**2,.25,atol=1e-13)
 np.testing.assert_allclose(np.vdot(v,np.kron(I,X)@v),np.cos(a+c)*np.cos(b),atol=1e-13)
 np.testing.assert_allclose(np.vdot(v,np.kron(X,I)@v),np.cos(d)*np.cos(b),atol=1e-13)
print('PASS')
```
