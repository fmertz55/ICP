# Response to Reviewer 1 (report on Revision 1)

Manuscript BIOSYS-D-26-01842R1, "The Constrained Future: Testing an
Information-Constraint Principle for Persistence Across Carrier Replacement"

We thank the reviewer for a second report as careful as the first. Two of the
five points identified errors rather than gaps, and we have corrected them
rather than defended the text. Section, table, figure and equation numbers
below refer to the present revision.

---

## Comment 1. The proposed INO1 experiment does not implement the criterion

*Box 1 compares a successor with the original; the proposed readout compares
starved with naive cells. The reviewer asks that both comparisons be in the
design, with the reference distribution, the acceptable deterioration, and the
generation at which succession fails all specified.*

Agreed, and this is the change that reorganized the revision. The two
comparisons are now carried side by side throughout, under the same panel
condition and for the same successor.

**Both comparisons.** Box 1 (Section 2.4) defines, for each condition in the
prespecified panel, the residual history effect *M* = TV(S_k, N_k) and the
functional drift *D* = TV(S_k, R). *M* is the comparison the previous version
measured; *D* is the one the criterion actually requires. Section 6.3 reports
both at every generation, together with the bin probabilities, the signed
early-response difference, and parallel promoter ChIP.

**The reference.** *R* is the original response law, acquired under each panel
condition during calibration before any successor is measured, and the same
*R* is used at every *k*. The panel, bins, threshold, delays and horizon are
frozen in that calibration, and every exclusion is reported before successors
are read.

**Acceptable deterioration.** We propose retaining at least 90% of the initial
separation from a stable naive control, implemented as a margin of 0.10 times
a simultaneous 95% lower confidence bound on TV(R, N_0) from independent
calibration. The triangle inequality shows that a passing drift preserves at
least that fraction while the control is stable. We state plainly that the 10%
allowance is a proposed stringency and not an established biological cutoff,
that a smaller allowance is required where a smaller timing change is
consequential, and that the choice must be justified and frozen prospectively.

**The generation at which succession fails.** Similarity passes at *k* when
every upper drift bound is within its margin. The first confirmed failure is
the earliest *k* at which any lower drift bound exceeds its margin. Between
those, the decision is indeterminate and is reported as such, together with
any gap between the last pass and the first confirmed failure. Later recovery
does not erase a failure, and passing through the last generation yields a
right-censored first-failure time rather than a pass. A worked example with a
margin of 0.06 is given in Section 6.3.

We also now state what the reviewer's distinction implies for the claim
itself: role succession requires a residual history effect in the original
direction *and* drift within margin *and* evidence of replacement and causal
dependence. A detectable difference from naive cells on its own establishes
only that some history remains. Readouts after Sfl1 returns establish at most
recoverability at the sampled intervals; they cannot demonstrate uninterrupted
expression of the role while Sfl1 is absent.

## Comment 2. The quantitative decay prediction needs stronger justification

*Mark abundance and the functional response it supports need not decline at
the same rate; KL divergence is nonlinear. Either justify the agreement, state
the additional assumptions, or present proportional decay as a separate,
stronger hypothesis.*

Agreed. The reviewer is right, and the unconditional prediction has been
withdrawn. We have taken the third route he offers.

**The counterexample.** Section 6.4 shows that the two rates can differ even
under linear mixing. With early-response probabilities of 0.80 in memory and
0.20 in naive cells and a memory fraction of one half, both TV distances equal
0.30, while the binary KL divergence from naive falls from 0.832 to 0.223,
about 27% of its initial value. Half the mark would remain where roughly a
quarter of the KL signal does. Figure 1 shows the corresponding geometry.

**The stronger hypothesis, with its assumptions named.** Section 6.4 states a
two-state mixture: each cell responds by one of two stable laws, with no
intermediate responses and no change in how those states are read, and a
single fraction applies across conditions. Under those assumptions the
distances factor as *M* = w_k B and *D* = (1 - w_k) B. A further and stronger
form, w_k = g^k for per-generation retention *g*, additionally requires an
initially intact population, constant memoryless loss, no regain, and equal
growth of the two subpopulations. The predicted first failure is then the
first *k* at which (1 - g^k)B exceeds the margin for any registered condition.
Each of these is stated as an assumption that can fail, not as a consequence
of ICP.

**What rejects it.** A systematic departure of held-out bins from the mixture
rejects the specified model even where its scalar decay curve fits. We also
now state that ChIP abundance can supply the fraction only through an
independently validated calibration, and that fitting it to each response
would remove the test. The equation inventory in Section 2.6 lists the
conditional mixture forecast under predictions.

**Consequence for Section 9.1.** The cross-system claim now rests on this
conditional form and its stated assumptions, not on an asserted equality of
decay rates. The abstract states the same limitation.

## Comment 3. The discriminating power of the controls, and arm (c)

*Arm (g) is under-developed; it is unclear why re-establishment would
contradict ICP. Distinguish outcomes that challenge ICP, outcomes that
challenge the identification of H3K4me2 as the carrier, and outcomes
compatible with both. Reconcile the arm (c) text with Figure 3b.*

Agreed on all three, including that the previous framing of the table was
wrong in kind.

**The contrast is no longer ICP versus chromatin.** Table 4 now contrasts two
restricted accounts that differ over one thing: whether a surviving mark is
required during the interval, or another surviving cue allows the machinery to
rebuild the state. We state explicitly that ICP alone assigns no distinct
arm-by-arm kinetics, and that neither a flat nor a declining *M* identifies a
mechanism by itself. This answers the reviewer's question about why
re-establishment would contradict ICP: by itself it does not, and the previous
table implied otherwise.

**Arm (g) outcomes are now separated.** Return of both mark and response after
verified erasure challenges the requirement for uninterrupted inheritance of
that mark. A retained role with the mark still absent challenges the necessity
of that mark at readout. A retained mark with excessive drift challenges its
sufficiency in the stated context. Loss of both is compatible with ordinary
maintenance failure and discriminates nothing. None of these outcomes alone
tests all realizations of ICP, and the text says so. Interpretation of arm (g)
further requires verified erasure, specificity and a check for rewriting
before readout, and the demethylase precedent we cite remains mammalian.

**The bounded hypothesis.** Because no single arm is decisive, Section 6.3
states the form of the claim that is testable: a bounded ICP hypothesis names
every proposed route by which the history can reach the reader and predicts
that resetting all of them to the matched naive state removes the history
effect. A reproducible residual effect beyond the declared error under a
verified reset rejects that application, and adding a hidden carrier
afterwards requires a new test.

**Arm (c).** The reviewer is right that the text and the figure disagreed, and
the figure was correct. Arm (c) shares the interval of arm (b) and
additionally removes Set3; it does not leave Sfl1 intact. The sentence has
been corrected and the caption now states the relationship explicitly.

## Comment 4. The mathematical definition of role equivalence

*A divergence threshold is not an equivalence relation: KL is asymmetric and
threshold similarity is not transitive. Adopt appropriate terminology or
supply a definition with the required properties. The replicate-based
tolerance also needs statistical justification.*

Agreed on both counts, and we have taken the terminological route the reviewer
suggests rather than claiming properties the construction does not have.

**Terminology and metric.** Box 1 is now titled "Functional similarity to a
fixed reference" and defines an operational criterion relative to a specified
reference carrier. The words "equivalence relation" and "role-equivalent" no
longer appear. Within Box 1 the asymmetric divergence is replaced by total
variation, which is symmetric and bounds the change in probability of every
event defined by the declared bins. The relative-entropy quantity is retained
only as a directional diagnostic where it is defined.

**Non-transitivity is stated, not assumed away.** The text says that a
threshold on total variation need not be transitive even though the distance
is symmetric, and gives the example of successive early-response probabilities
of 0.80, 0.70 and 0.60, which change by 0.10 per step and by 0.20 overall.
This is also why the criterion fixes one reference for all *k* rather than
comparing each successor with the one before it.

**The tolerance.** The largest pairwise divergence among replicates is no
longer used. The margin is a prespecified fraction of a simultaneous 95% lower
confidence bound on the calibration separation, so it does not inherit the
sensitivity to sample size and outliers that the reviewer identified.
Decisions use a block bootstrap that keeps cells, paired observations and
common references together, with simultaneous bands formed across all
registered contrasts, conditions and generations, and coverage and power are
to be checked under the planned replication and plausible heterogeneity before
use. The calibration bound and the subsequent test carry separate uncertainty
statements. We frame the comparison as an equivalence test and cite the
corresponding literature.

## Comment 5. The standard for establishing independent theoretical value

*A complete physical description would already contain the effects attributed
to carrier succession. Distinguish that from the best practically available
mechanistic model, and make Section 9.1 consistent with the alternatives
already raised in Section 2.5.*

Agreed. The standard was not achievable as written.

The complete description is now presented as a logical limit only (Sections
8.1 and 9), and the operative comparison throughout is against a feasible
rival: the best practically available mechanistic model of the same system.
Section 2.5 states the three ways the framework can earn predictive value, and
Section 9.1 uses the same three and no others: the carrier description
improves forecasts on withheld interventions, transfers between systems, or
reaches a specified accuracy with fewer measurements. Section 9.1 also
specifies how such a comparison is scored, at each observation time rather
than on summary lifetimes, and gives no credit for agreement between two
censored values.

## Overall assessment

The reviewer asks that the central experimental criterion and the relationship
between carrier retention and functional decay be resolved. We have done the
first by putting both comparisons, the fixed reference, the margin and the
failure rule into the design, and the second by withdrawing the unconditional
claim and retaining a conditional one whose assumptions are named and whose
rejection conditions are stated.

Two further changes are worth flagging because they were not requested.
Section 7 is now explicit that the companion simulations come from the
author's own projects and carry no weight as independent biological
validation; it reports an inconclusive follow-up as well as the positive
cases. The citation to an unpublished companion manuscript has been removed,
and those results are attributed instead to the project reports that cover
them, so that nothing in this paper depends on where that manuscript is
published.

This revision is shorter than the previous one in body text, tables and figure
captions.
