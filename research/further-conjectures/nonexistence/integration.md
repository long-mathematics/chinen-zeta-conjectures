# Integration and provenance

Integrated into `long-mathematics/chinen-zeta-conjectures` on December 6, 2026.
The complete proof was developed in a separate research conversation under
Christopher D. Long's direction and saved before this integration.

## Source package

The original proof file has 17,582 bytes and SHA-256
`a5b9faceffa925790d802a793180d4f1364819904c1994fa4e8aa12159653fba`.
Its saved-file identity is
`libfile_fde3_f-c0e785662cac8191bdaca4c980737b14_cbc09eaf5c9c8191afde229a1f9f771a`,
version 1. The associated original ZIP is
`chinen_c17_c19_proof_and_certificates.zip`.

All eight original file hashes and sizes were verified against
[source-manifest.json](source-manifest.json) before copying. The Python
verifiers, exact JSON data, and original logs are unchanged. Markdown
math delimiters and terminal whitespace were normalized for GitHub rendering;
the mathematical text was not changed. This integration note and a short
README link were added. [manifest.json](manifest.json) records the resulting
repository files; the source manifest retains the original hashes.

## Integration checks

The complete proof was read, and a separate internal reader checked the
module scope, complex-to-real reduction, differential descent, all-degree
coverage, odd-moment identity, and positive-certificate contradiction.
No additional hypothesis about extremality or root simplicity is used.

Both exact verifiers were independently rerun successfully during integration:

- The finite verifier checked all 45 even degrees 10--98, all 125 field
  identities on harmonic bases, and all 125 positive multiplier certificates.
- The tail verifier checked the logarithmic inequality and all rational
  bounds establishing the contradiction for every degree at least 100.

These are internal AI-assisted checks, not external mathematical review.
The original proof and certificate package already records its own internal
audit. Integration does not assert publication priority.
