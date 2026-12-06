# Verification runs

All 32 commands exited successfully on December 6, 2026. The environment was CPython 3.12.16, SymPy 1.14.0 and python-flint 0.9.0 with assertions enabled. Each command below starts at the repository root. Replace python with the following prefix to obtain the pinned dependencies.

~~~sh
uv run --python 3.12 --with sympy==1.14.0 --with python-flint==0.9.0 python
~~~

The [run list](runs.json) includes arguments and SHA-256 hashes for scripts and logs. Some logs include elapsed time. Historical programs may end by describing a then-open issue. For signed Type III and the smaller golden parameter the later completion verifiers and the papers supersede that language. The [audit](../audit.md) distinguishes essential certificates from consistency checks.

| Invocation | Output |
|---|---|
| `python followups/exclusion/verify_determinants.py` | [Log](verify_determinants.txt) |
| `python followups/quadratic/audit_cover.py` | [Log](audit_cover.txt) |
| `python q-3-2/verify_actual_pencil_local_limit.py` | [Log](verify_actual_pencil_local_limit.txt) |
| `python q-3-2/verify_all_family_circle_count.py` | [Log](verify_all_family_circle_count.txt) |
| `python q-3-2/verify_chinen.py 2400` | [Log](verify_chinen.txt) |
| `python q-3-2/verify_face.py` | [Log](verify_face.txt) |
| `python research/further-conjectures/nonexistence/verify_c18_finite.py` | [Log](verify_c18_finite.txt) |
| `python research/further-conjectures/nonexistence/verify_c18_tail.py` | [Log](verify_c18_tail.txt) |
| `python research/further-conjectures/verify_determinant_chebyshev.py` | [Log](verify_determinant_chebyshev.txt) |
| `python research/further-conjectures/verify_dihedral_bounds.py` | [Log](verify_dihedral_bounds.txt) |
| `python research/further-conjectures/verify_dihedral_kernel_products.py` | [Log](verify_dihedral_kernel_products.txt) |
| `python research/further-conjectures/verify_general_rh_criterion.py` | [Log](verify_general_rh_criterion.txt) |
| `python research/further-conjectures/verify_golden_invariant_nonexistence.py` | [Log](verify_golden_invariant_nonexistence.txt) |
| `python research/further-conjectures/verify_hamming_rh.py` | [Log](verify_hamming_rh.txt) |
| `python research/further-conjectures/verify_higher_small_parameter_obstruction.py` | [Log](verify_higher_small_parameter_obstruction-extra.txt) |
| `python research/further-conjectures/verify_kernel_powers.py` | [Log](verify_kernel_powers.txt) |
| `python research/further-conjectures/verify_kernel_powers.py --extended` | [Log](verify_kernel_powers-extra.txt) |
| `python research/further-conjectures/verify_negative_q43_rh.py` | [Log](verify_negative_q43_rh.txt) |
| `python research/further-conjectures/verify_quadratic_power_global_envelope.py` | [Log](verify_quadratic_power_global_envelope.txt) |
| `python research/further-conjectures/verify_quadratic_power_intervals.py` | [Log](verify_quadratic_power_intervals.txt) |
| `python research/further-conjectures/verify_quadratic_power_small_q.py` | [Log](verify_quadratic_power_small_q.txt) |
| `python research/further-conjectures/verify_quadratic_power_thresholds.py` | [Log](verify_quadratic_power_thresholds.txt) |
| `python research/further-conjectures/verify_quadratic_power_thresholds.py --small-q` | [Log](verify_quadratic_power_thresholds-extra.txt) |
| `python research/further-conjectures/verify_quadratic_power_upper_classification.py` | [Log](verify_quadratic_power_upper_classification.txt) |
| `python research/further-conjectures/verify_quadratic_power_upper_envelope.py` | [Log](verify_quadratic_power_upper_envelope.txt) |
| `python research/further-conjectures/verify_signed_type_iii.py` | [Log](verify_signed_type_iii.txt) |
| `python research/further-conjectures/verify_signed_type_iii_completion.py` | [Log](verify_signed_type_iii_completion.txt) |
| `python research/further-conjectures/verify_signed_type_iii_real_support.py` | [Log](verify_signed_type_iii_real_support.txt) |
| `python research/further-conjectures/verify_small_golden_endpoint.py` | [Log](verify_small_golden_endpoint.txt) |
| `python research/further-conjectures/verify_small_golden_rh_completion.py` | [Log](verify_small_golden_rh_completion.txt) |
| `python research/further-conjectures/verify_small_parameter_reduction.py` | [Log](verify_small_parameter_reduction-extra.txt) |
| `python research/further-conjectures/verify_third_pass_review.py` | [Log](verify_third_pass_review.txt) |
