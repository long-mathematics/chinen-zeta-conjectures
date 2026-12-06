"""Build a self-contained submission TeX file from the audited proof sources.

Editorial templates live in paper/. Shared definitions, coefficient inversion,
beta representation, and zero-counting tools appear once. Each application's
normalization and proof order are preserved. The output has no local inputs.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
PAPER = ROOT / "paper"
PAPER.mkdir(exist_ok=True)


def between(text, start, end):
    assert text.count(start) == 1, (start, text.count(start))
    assert text.count(end) == 1, (end, text.count(end))
    return text.split(start, 1)[1].split(end, 1)[0]


def replace_once(text, old, new):
    assert text.count(old) == 1, (old[:100], text.count(old))
    return text.replace(old, new, 1)


def references(text, prefix, special=None, citations=None):
    special = special or {}
    citations = citations or {}
    text = re.sub(
        r"\\(label|ref|eqref|pageref|autoref)\{([^}]+)\}",
        lambda m: "\\" + m[1] + "{" + special.get(m[2], prefix + ":" + m[2]) + "}",
        text,
    )
    return re.sub(
        r"(\\cite(?:\[[^\]]*\])?)\{([^}]+)\}",
        lambda m: m[1] + "{" + ",".join(citations.get(k, k) for k in m[2].split(",")) + "}",
        text,
    )


def demote(text):
    return re.sub(
        r"\\(section|subsection)\{",
        lambda m: "\\" + {"section": "subsection", "subsection": "subsubsection"}[m[1]] + "{",
        text,
    )


signed = (ROOT / "signed-classical/signed-classical.tex").read_text()
q43 = (ROOT / "q-4-3/chinen.tex").read_text()
parameter = (ROOT / "chinen-imamura/chinen-imamura.tex").read_text()

coefficient_part = (
    r"\begin{theorem}\label{coefficients}"
    + between(parameter, r"\begin{theorem}\label{coefficients}",
              r"\section{An open interval of parameters around one}")
)
coefficient_part = coefficient_part.replace(r"\begin{theorem}", r"\begin{proposition}", 1)
coefficient_part = coefficient_part.replace(r"\end{theorem}", r"\end{proposition}", 1)
coefficient_part = replace_once(
    coefficient_part,
    "Conjecture 6.2, with a larger index range and weaker hypotheses.",
    r"Chinen--Imamura Conjecture~6.2 \cite[p.~73]{ci}, with a larger index range and weaker hypotheses.",
)
coefficient_part = references(coefficient_part, "pre", {
    "coefficients": "prop:coefficients", "inverse": "eq:inverse", "def": "eq:zeta",
})

euler = (
    r"\begin{lemma}\label{lem:euler}"
    + between(q43, r"\begin{lemma}\label{lem:euler}",
              r"\begin{proposition}\label{prop:two}")
)
euler = references(euler, "tools", {"lem:euler": "lem:euler"})
euler += r"""
\begin{corollary}[Real-rooted numerator]\label{cor:real-preservation}
Under the hypotheses of Lemma~\ref{lem:euler}, if $p$ has only real
zeros, the numerator of $(\E+a)(p/D^s)$ also has only real zeros.
Neither pole cancels.
\end{corollary}
\begin{proof}
Its number of nonreal zeros is at most zero.
\end{proof}

A polynomial $F$ of degree $N$ is \emph{self-inversive} if
$F(z)=\omega z^N\overline{F(1/\bar z)}$ for some $|\omega|=1$.
The symmetric real coefficient weights in $\D_{m,N}$ preserve this
property. We allow complex coefficients here because inserting
individual unit-circle linear factors can leave the real coefficient
class at intermediate steps.
"""
insertion = (
    r"\begin{lemma}\label{insert}"
    + between(signed, r"\begin{lemma}\label{insert}", r"\section{Coefficient transforms}")
)
insertion = replace_once(
    insertion,
    "Suppose $F$ is self-inversive with nonzero constant term.",
    "Let $m,N\\ge0$ be integers and let $F$ be self-inversive of degree $N$ with nonzero constant term.",
)
insertion = references(insertion, "tools", {"insert": "lem:insert"})

signed_family = between(signed, "We consider normalized", "Duursma's zeta polynomial is specified by")
signed_family = "We consider normalized" + signed_family
signed_family = replace_once(
    signed_family,
    r"We consider normalized homogeneous polynomials $W(x,y)=x^n+\sum_{w=d}^n A_wx^{n-w}y^w$, $A_d\ne0$, satisfying $W^{\sigma_q}=-W$.",
    r"We consider the normalized MacWilliams anti-invariants $W^{\sigma_q}=-W$.",
)
signed_body = (
    r"\section{Coefficient transforms}"
    + between(signed, r"\section{Coefficient transforms}",
              r"\section*{Exact algebra checks and provenance}")
)
old_beta = between(signed_body, "Initially for real $z>0$,", r"With $u=L_+(v)/L_-(v)$")
signed_body = replace_once(
    signed_body,
    "Initially for real $z>0$," + old_beta,
    r"For real $z>0$, apply the beta representation \eqref{beta} with $R=\D_{m,N}F$."
    + "\n",
)
signed_body = references(signed_body, "signed", {
    "def": "eq:zeta", "main": "thm:signed", "euler": "lem:euler",
    "insert": "lem:insert", "beta": "eq:beta",
})
signed_body = demote(signed_body)
SIGNED = (
    r"\section{Signed classical extremal families}\label{sec:signed}" + "\n"
    r"\subsection{The families and their extremal degrees}" + "\n"
    + signed_family
    + r"""
The normalized extremal coefficients are real, since the generators and
the unique triangular elimination are real. In the two binary types,
both endpoints $T=\pm1/\sqrt2$ are forced by \eqref{eq:functional}.
In odd-degree Type IV, the forced endpoint is $T=1/2$.
We now prove Theorem~\ref{thm:signed}.
"""
    + signed_body
)

q43_family = between(q43, r"\section{Statement and conventions}", "For completeness, the zeta polynomial is characterized by")
q43_family = q43_family.rstrip()
q43_family = replace_once(
    q43_family,
    r"Existence, uniqueness, and this value of $d$ also follow from the coefficient calculation in Section~\ref{sec:lambda}.",
    r"These extremal conventions agree with \cite[Section~4]{chinen}. Existence, uniqueness, and this value of $d$ also follow from the coefficient calculation in Section~\ref{sec:lambda}.",
)
q43_family += r"""
The functional equation \eqref{eq:functional} has positive sign and
$M=2g=n+2-2d$; its constant coefficient is positive.
The proof first leaves at most two possible off-circle zeros and then
excludes the last reciprocal pair by endpoint signs for $k\ge130$.
Section~\ref{sec:finite} treats every smaller positive even degree.
"""
q43_body = (
    r"\section{A differential coefficient transform}"
    + between(q43, r"\section{A differential coefficient transform}",
              r"\begin{thebibliography}{9}")
)
common_euler = (
    r"\begin{lemma}\label{lem:euler}"
    + between(q43_body, r"\begin{lemma}\label{lem:euler}",
              r"\begin{proposition}\label{prop:two}")
)
q43_body = replace_once(q43_body, common_euler, "")
old_count_intro = ("We use a real-variable zero-counting observation. The term "
                   + chr(96)*2 + "nonreal zeros'' in this section always includes multiplicities.")
q43_body = replace_once(
    q43_body, old_count_intro,
    r"We apply Lemma~\ref{lem:euler}, counting zeros with multiplicity.",
)
old_beta = between(q43_body, "The beta integral for the inverse binomial coefficients gives", r"Let $\eta=e^{\pi i/6}$")
q43_body = replace_once(
    q43_body,
    "The beta integral for the inverse binomial coefficients gives" + old_beta,
    r"The polynomial $R$ is $\Bin_{m,N}F$. Apply the beta representation \eqref{eq:beta} for real $z>0$."
    + "\n",
)
q43_body = replace_once(
    q43_body,
    r"\section{Exact finite certificate and reproducibility}",
    r"\section{The exact finite completion}",
)
finite_start = between(q43_body, "The accompanying program", "It constructs all extremal polynomials")
q43_body = replace_once(
    q43_body,
    "The accompanying program" + finite_start,
    r"The finite certificate is implemented in the fixed source revision \cite{software}, using python-flint~0.9.0 \cite{pythonflint} and Arb ball arithmetic \cite{arb}. Commands and verification records are given in Appendix~\ref{app:reproducibility}."
    + "\n",
)
q43_body = replace_once(
    q43_body,
    r"The direct construction of $P$ uses the Taylor shift of $W_y(1+s,1)$.",
    r"The direct construction of $P$ uses the Taylor shift of $W_y(1+s,1)$ and is an equivalent form of Proposition~\ref{prop:coefficients}.",
)
q43_body = replace_once(
    q43_body,
    r"Let $M=q^{-1/2}\bigl(\begin{smallmatrix}1&q-1\\1&-1\end{smallmatrix}\bigr)$ and $J=\operatorname{diag}(1,-1)$. Direct substitution gives",
    r"Put $J=\operatorname{diag}(1,-1)$, $\xi=(X,Y)^{\mathsf T}$, and $v=(x,y)^{\mathsf T}$. Direct substitution gives",
)
q43_body = replace_once(q43_body, r"p(M^{\mathsf T}\xi)", r"p(\sigma_q^{\mathsf T}\xi)")
q43_body = replace_once(q43_body, r"A(Mv)", r"A(\sigma_qv)")
q43_body = replace_once(q43_body, r"invariant under $M,J$", r"invariant under $\sigma_q,J$")
q43_body = replace_once(
    q43_body,
    "The triangular construction of the extremal invariant is equivalently truncation at order $k$",
    r"The triangular construction and the following formulas for $c_{k+1},c_{k+2}$ hold for all integers $k\ge0$ and $0\le r\le5$, with $(k,r)\ne(0,0)$; the estimates later in this proof require $k\ge20$. The construction is equivalently truncation at order $k$",
)
q43_body = replace_once(
    q43_body,
    "A validated discrete Fourier transform evaluates it on a uniform grid, with mesh a power of two larger than $12g$ and precision $150+2g$ bits. Only values whose real Arb interval lies strictly on one side of zero are assigned a sign. The program finds exactly $g$ sign changes. The intermediate value theorem gives $g$ distinct zeros on the upper semicircle; conjugation gives another $g$ distinct zeros on the lower semicircle.",
    "A validated discrete Fourier transform evaluates it on a uniform grid; the number of grid points is a power of two larger than $12g$, and the precision is $150+2g$ bits. Only values whose real Arb interval lies strictly on one side of zero are assigned a sign. Undecided samples are skipped. The program finds exactly $g$ sign changes between consecutive retained samples, defining disjoint open intervals with strictly signed endpoints. The intermediate value theorem gives $g$ distinct zeros on the open upper semicircle; conjugation gives another $g$ distinct zeros on the open lower semicircle.",
)
q43_body = references(q43_family + "\n" + q43_body, "q43", {
    "eq:def": "eq:zeta", "eq:fe": "eq:functional", "eq:functional": "eq:functional",
    "thm:main": "thm:q43", "lem:euler": "lem:euler",
    "eq:beta": "eq:beta", "prop:coefficients": "prop:coefficients",
    "app:reproducibility": "app:reproducibility",
}, {"chinen": "chinen17"})
Q43 = (
    r"\section{Extremal invariants at \texorpdfstring{\(q=4/3\)}{q=4/3}}\label{sec:q43}" + "\n"
    r"\subsection{The invariant ring}" + "\n"
    + demote(q43_body)
)

nearone = between(parameter, r"\begin{theorem}\label{nearone}", r"\section{The exact classification at \(q=2\)}")
nearone = nearone.split(r"\end{theorem}", 1)[1]
nearone = replace_once(
    nearone, r"\begin{proof}",
    r"\begin{proof}[Proof of Theorem~\ref{thm:parameter}(i)]",
)
nearone = nearone.replace(r"Theorem \ref{nearone}", r"Theorem \ref{thm:parameter}(i)")
classification = between(parameter, r"\begin{theorem}\label{classification}", r"\section{An independent moment proof of the sign lemma}")
classification = classification.split(r"\end{theorem}", 1)[1]
classification = replace_once(
    classification,
    r"this proves Theorem \ref{classification}.",
    r"this proves Theorem \ref{thm:parameter}(ii).",
)
parameter_special = {
    "def": "eq:zeta", "fe": "eq:functional", "inverse": "eq:inverse",
    "thm:parameter": "thm:parameter",
}
PARAMETER = r"""
\section{The quadratic-power family}\label{sec:parameter}
Throughout this section $m$ is an integer with $m\ge2$ and
$W_{m,q}=(x^2+(q-1)y^2)^m$, with $q>0$, $q\ne1$.
This polynomial is MacWilliams invariant, with
$n=2m$, $d=2$, and zeta degree $2m-2$.
We write its zeta polynomial as $P_{m,q}$.

\subsection{A punctured interval around one}
"""
PARAMETER += references(nearone, "parameter", parameter_special)
PARAMETER += r"""
\subsection{The coefficient signs at \texorpdfstring{\(q=2\)}{q=2}}
For the remainder of this section, put
$P_m(T)=P_{m,2}(T)=\sum_{j=0}^{2m-2}a_jT^j$.
"""
classification = replace_once(classification, r"\subsection{A strict coefficient-sign lemma}", "")
PARAMETER += references(classification, "parameter", parameter_special)

moment = between(parameter, r"\section{An independent moment proof of the sign lemma}",
                 r"\section*{Verification and provenance}")
moment = replace_once(
    moment,
    r"There is a useful second derivation of Lemma \ref{negative}.",
    r"Assume $m\ge4$ and retain the coefficients $a_j$ of $P_{m,2}$ from Section~\ref{sec:parameter}. We give a second derivation of Lemma~\ref{negative}.",
)
MOMENT = (
    r"\section{An alternative moment proof}\label{app:moment}" + "\n"
    + references(moment, "parameter", {**parameter_special, "sec:parameter": "sec:parameter"})
)

parts = [
    (PAPER / "frontmatter.tex").read_text(),
    coefficient_part,
    (PAPER / "common-tools.tex").read_text(),
    euler, insertion, SIGNED, Q43, PARAMETER,
    (PAPER / "backmatter.tex").read_text(),
    MOMENT,
    (PAPER / "references.tex").read_text(),
]
result = "\n".join(parts).lstrip()
labels = re.findall(r"\\label\{([^}]+)\}", result)
assert len(labels) == len(set(labels)), "Duplicate labels"
uses = set(re.findall(r"\\(?:ref|eqref|pageref|autoref)\{([^}]+)\}", result))
assert not (uses - set(labels)), "Missing labels: " + repr(uses - set(labels))
bibitems = set(re.findall(r"\\bibitem\{([^}]+)\}", result))
cites = {k for group in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", result) for k in group.split(",")}
assert not (cites - bibitems), "Missing bibliography entries: " + repr(cites - bibitems)
assert not (bibitems - cites), "Uncited bibliography entries: " + repr(bibitems - cites)
assert result.count(r"\begin{document}") == result.count(r"\end{document}") == 1
assert r"\input" not in result and r"\include{" not in result
target = PAPER / "main.tex"
target.write_text(result)
print(f"{target}: {len(result.splitlines())} lines; {len(labels)} labels; {len(bibitems)} references")
