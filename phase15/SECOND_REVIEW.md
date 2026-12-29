# Secondary source review

The curator read the ten sources in full after the seal signal, blind to the system predictions. Syntax checking at assembly exposed E06 before sealing and its source remained unchanged. This internal assessment shares the curator with collection. It does not involve external custody. No supplied files were executed.

Assume zero initial state, ordinary ideal gates and little-endian qubit indices. One occurrence varies while every other gate is held fixed unless the variation is identified as shared. State assertions below concern the premeasurement state. Version and hardware support are outside this review.

## Two substantive mismatches

**E09, lines 16–28, 37, 54.** Reading the state comment with the conventional normalization of both branches, the target is (|000⟩ + i|111⟩)/√2. H and P on site 1 instead give (|000⟩ + i|010⟩)/√2. Both CX calls have control zero on this state and the two calls are identical. In particular line 28 contradicts its own target-wire comment. Even changing the target there to 2 leaves the control inactive. A consistent circuit keeping the existing superposition site uses CX(1,0) followed by CX(1,2). That proposal is a derived repair, not an observed upstream correction.

A single label 010 suffices as a forbidden outcome under the target. Its ideal implementation probability is 1/2, so the probability of missing it in n independent shots is 2^(−n). This checks the support discrepancy and leaves phase unresolved. In both circuits changing only the phase θ leaves the full Z law fixed. For the actual product state, H before measuring site 1 gives P(0)=(1+cos θ)/2 on that site. This local test does not work on the intended GHZ state, where each one-site reduced state is maximally mixed.

The operator actually specified in E09 is M = XXY + XYX + YXX − YYY. Its only nonzero matrix elements connect 000 and 111, with M|000⟩=4i|111⟩ and M|111⟩=−4i|000⟩. The ideal expectation is zero on the implemented state and 4 sin θ after the proposed repair, hence four at π/2. This prediction concerns exact expectations. The source requests estimator precision 0.001. No observed estimator output or actual run is claimed.

**E08, lines 13–21 and 39–46.** Two comments explicitly describe creating entanglement. H on every qubit gives a uniform product of plus states. Each controlled bit permutation preserves that vector exactly, including each intermediate CX and the Toffoli. All remaining rotations are local, so no entanglement is produced on this preparation. This refutes the entanglement comments under ordinary semantics. The separate function description predicting multiple outcomes is supported at valid widths.

In the XOR and AND branches the X rotation acts by a global phase. Changing the readout alone cannot expose it. Preparing site zero in one before the H layer makes a minus eigenstate and still produces an X eigenstate there after the classical permutations in these branches. Instead inserting H immediately before RX on its target maps plus to zero, giving a sensitive Z response. The Y rotation on site one yields P(1)=(1+sin θ)/2. The OR branch is uniform. In the fallback branch all Z rotations are invisible in Z, and each is detectable in its own X basis. Require at least two wires for XOR and three for AND or OR. The imported default width is outside the sample. No particular Boolean truth table is inferred from branch names.

## Controls and exclusions

**E01, lines 5–14.** For angles a,b before the CX, the output probability at word vu is A(u)B(v XOR u) where A(0)=cos²(a/2), B(0)=cos²(b/2) and the one probabilities are complements. Both angle occurrences are sensitive. For the top-level call a=arccos(.8) and b=.6 exp(−|sin(.8π)|). The maximal individual word swings are cos²(b/2) and .9 respectively. Varying kappa generally changes both rotations, while varying gamma changes only the second. The n argument does not set the width of the supplied circuit.

**E02, lines 6–30.** The custom circuit subclass and imported barrier helper prevent an unconditional source-level conclusion. With ordinary gate semantics and a passive barrier, set all RX angles except one to zero. The remaining RX creates two amplitudes and the later CX ladder permutes the corresponding distinct words. Their probabilities span zero to one. The two constructed circuits have different parameter vectors, so an angle on one does not automatically transfer to the other. The binder's all-2π setting would give the all-zero word under standard semantics.

**E03, lines 9–18, 30–34, 37–47.** For m positive steps the repeated Y rotations combine to a single rotation of the total angle t. Thus P(1)=sin²(t/2). Adding Δ to one rotation gives sin²((t+Δ)/2), while adding Δ to every step gives sin²((t+mΔ)/2). Changing the source argument t by Δ adds Δ/m per step. The reported count fraction is an estimator, not an exact probability at arbitrary finite shots.

**E04, lines 1–3 and 18–37.** NumPy is not imported as np. In the clean source namespace, construction at line 29 fails for otherwise valid inputs and the wrapper catches exceptions. No successful output is established. Conditional on supplying the missing alias, the three final controlled Z rotations are diagonal and cannot change computational probabilities, individually or jointly. This conditional calculation does not repair the supplied file.

**E05, lines 5–30.** The source draws a circuit. Its theoretical measured distribution is still defined. My dense calculation below found 43 sensitive occurrences out of 48. Four final RZs are invisible. The fifth-layer RZ on site one is also invisible since the next RY there is 6π·0.5=3π, a signed basis permutation. The other sixth-layer RYs act on distinct sites and commute with the perturbed RZ. The remaining suffix only permutes and phases words. This proves the five zeros algebraically. For the other occurrences the largest single-word swings ranged from .12849 to .55668. A change to one dummy feature changes twelve angles, so the single-occurrence result does not imply feature invariance.

**E06, lines 30–34.** A syntax error prevents any execution. The putative prefix alone would produce uniform Z probabilities on all 32 words for every frequency. It starts uniform in amplitude modulus and only phases and permutes words. The file remains in the denominator.

**E07, lines 14–25 and 34–45.** With random angles a,b,c held fixed in RX, RY, RZ order, the final Z mean is cos(a) cos(b). The first two angles each matter except at zero cosine of the other. The last is invisible to Z and generally visible in the saved state or an equatorial observable. No fixed numerical draw is supplied. Marginalizing independent uniform draws is a different question.

**E10, lines 4–12.** At θ=π/2 the claimed normalized state is correct. The two CX calls distribute the bit from the active control to both targets. The Z law puts 1/2 each on 000 and 111 for every θ. Single-site basis changes with other sites measured in Z cannot mix the two branches. Joint equatorial readout recovers phase. The similar comments in E09 and E10 suggest related instructional material. Their relationship is unverified and E10 is not assumed to be a historical correction.

## Independent replay

The following calculation uses Python 3.12.16 and NumPy 2.3.5. It checks the Mermin functional on both supports at sixteen phases and separately builds the full four-qubit layer matrices. Each single-angle probability is a constant plus first harmonics by the Pauli rotation formula. The fourth angle is a cross-check. The arithmetic is binary64. No upstream import or interpreter is used.

```python
import numpy as np
from functools import reduce
from itertools import product
X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
def tensor(*args):
    return reduce(np.kron,args)

M = (tensor(X,X,Y)+tensor(X,Y,X)+tensor(Y,X,X)-tensor(Y,Y,Y))
u = np.eye(8)
for j in [2,7]:
    for t in np.arange(16)*np.pi/8:
        v=(u[0]+np.exp(1j*t)*u[j])/np.sqrt(2)
        np.testing.assert_allclose(np.vdot(v,M@v),4*np.sin(t) if j==7 else 0,atol=1e-13)
        np.testing.assert_allclose(abs(v)**2,(u[0]+u[j])/2,atol=1e-13)
    
I=np.eye(2)
def R(t):
    c,s=np.cos(t/2),np.sin(t/2)
    return np.array([[c,-s],[s,c]])
def Z(t):
    return np.diag(np.exp(.5j*t*np.array([-1,1])))
def layer(op,angles):
    return tensor(*map(op,angles[::-1]))
C=np.zeros((16,16))
for x in range(16):
    b=[int(c) for c in f'{x:04b}'[::-1]]
    for i in range(4):
        b[(i+1)%4]^=b[i]
    C[sum(y<<i for i,y in enumerate(b)),x]=1

def words(angles):
    v=np.eye(16)[0]
    for ry,rz in angles:
        v=layer(Z,rz)@C@layer(R,ry)@v
    return abs(v)**2
angles=np.pi*np.arange(1,7)[:,None,None]*np.tile([.3,.5,.7,.9],(1,2,1))
swings=[]
for i in np.ndindex(angles.shape):
    def law(t):
        a=angles.copy()
        a[i]=t
        return words(a)
    A,B,D=map(law,[0,np.pi/2,np.pi])
    delta=np.hypot(A-D,2*B-A-D)
    np.testing.assert_allclose(law(.73),.5*(A+D+(A-D)*np.cos(.73)+(2*B-A-D)*np.sin(.73)),atol=1e-13,rtol=0)
    swings.append(max(delta))
s=np.array(swings).reshape(6,2,4)
print(s)
print('insensitive',np.argwhere(s<1e-11))
print('sensitive range',s[s>1e-11].min(),s.max())
print(words(angles))
```
