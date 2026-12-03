# Operational closure and intervention timing — pass 17

## Root finding and adjudication

The previous test mixed several different times and states: it described x_j(T) after knockout integration as a post-recovery value, while the repair restoration appeared only later; it also spoke of downstream recovery without defining the downstream endpoint requirement. That is a protocol ambiguity, not a proof of an intervention failure. Earlier audits already showed that the deposited H/I/J simulations do not establish all the declared controls or baseline assumptions; this pass does not reinterpret those numerical results as new evidence.

## Revision

The main definition now explicitly separates the knockout trajectory over a physical-time horizon T_K from the restored trajectory over T_R; requires a specified viable pre-intervention steady baseline; defines the downstream set as protocol data; and states the downstream drop-and-return and restoration-tolerance tests mathematically. A numerical step count is no longer conflated with a continuous-time horizon. Restoring a state-dependent repair law is distinguished from setting a rate to a fixed pre-knockout number.

The target's original endpoint criterion remains an endpoint criterion: it does not itself require the target to drop below threshold first. A separately required drop is necessary if the proposed causal narrative claims a target knockdown followed by recovery. The name 'causally internal under this operational test' is explicitly a convention for this particular test, not a proof that the observations establish causal internality under every interpretation. This retains the intervention program while exposing what must be measured and controlled.

## Counterexample and checks

A scalar reference model starts at 2 with threshold 1, decreases under knockout to sqrt(2)>1 without ever crossing the threshold, and returns within 1/4 of the reference after one unit of restored dynamics. Thus an endpoint and tolerance pass do not themselves prove a drop-and-recovery event. The example is a mathematical illustration, not a validated maintenance graph or biological model. `checks/closure_endpoint_pass17.py` and `closure_endpoint_checks_pass17.txt` check its values.

Structural reconciliation retains all 37 historical anchors with no missing or duplicate local labels or absent figures. The main manuscript rebuilt in two final LaTeX passes (94 pages), with the unchanged supplement at 15 pages. The searched logs contain no unresolved references/citations, duplicate labels, overfull boxes or oversized floats.

## Remaining scope

One must verify the baseline, intervention, food and rescue controls, target and downstream trajectories, restoration law, norm and tolerances before interpreting an actual network as passing the defined test. No new H/I/J simulations or biological causal claims were produced. Whole-manuscript merit examination remains unfinished.
