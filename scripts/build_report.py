"""Assemble the self-contained LaTeX report from the audited research notes."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "build"
OUT.mkdir(exist_ok=True)

PREAMBLE = r"""
\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,amsthm,booktabs,microtype,array}
\usepackage[margin=1in]{geometry}
\usepackage[colorlinks=true,urlcolor=blue,linkcolor=black,citecolor=blue]{hyperref}
\hypersetup{pdftitle={Chinen zeta conjectures: resolutions and remaining questions},
 pdfauthor={Christopher D. Long}}
\newtheorem{theorem}{Theorem}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newcommand{\E}{\mathcal E}
\newcommand{\D}{\mathcal D}
\newcommand{\TT}{\mathbb T}
\newcommand{\RR}{\mathbb R}
\newcommand{\CC}{\mathbb C}
\newcommand{\asym}{\mathrel{\propto}}
\newcommand{\Eul}{\mathcal E}
\newcommand{\U}{\mathbb U}
\newcommand{\R}{\mathbb R}
\newcommand{\C}{\mathbb C}
\newcommand{\Q}{\mathbb Q}
\newcommand{\fall}[2]{(#1)_{\underline{#2}}}
\newcommand{\EE}{\mathbb E}
\newcommand{\coef}[2]{[#1^{#2}]}
\setlength{\emergencystretch}{2em}
\title{Chinen zeta conjectures:\\resolutions and remaining questions}
\author{Christopher D. Long}
\date{Research audit --- December 5, 2026}
\begin{document}
\maketitle
\begin{abstract}
We examine every problem group in the
\href{https://github.com/long-mathematics/chinen-zeta-conjectures}
{Chinen zeta conjectures repository}.
Complete proofs are obtained for the signed classical families of Types I,
II, and IV; the extremal invariant family at $q=4/3$; and all three
Chinen--Imamura conjectures in their 2021 paper.
The $q=4/3$ theorem uses a uniform analytic argument for every degree at
least $1560$ and a validated finite certificate for the $779$ initial
polynomials, comprising $404\,822$ zeros.
The two all-degree RH assertions at $q=3/2$ remain unresolved.
Their sharp first-weight bounds were already proved in the repository.
\end{abstract}

\section*{Scope and outcome}
The repository was examined at commit \texttt{a126cee}. The table distinguishes
the existing result from the new resolutions and the remaining open assertions.
References identify the original questions; the full proofs appear below.

\begin{center}
\renewcommand{\arraystretch}{1.15}
\begin{tabular}{p{0.47\linewidth}p{0.44\linewidth}}
\toprule
Question & Audit outcome\\
\midrule
$q=3/2$ first-weight bounds, Chinen Conjecture 5 &
Already proved in the repository; the proof checks out.\\
$q=3/2$ invariant and anti-invariant RH &
Both remain unresolved in unbounded degree.\\
Signed Type II RH, Chinen Problem 3.3 &
Proved in every admissible degree.\\
Signed Types I and IV RH, Chinen Conjecture 3.7 &
Both proved in every admissible degree.\\
$q=4/3$ invariant RH, Chinen Conjecture 4.5 &
Proved in every positive even degree.\\
Chinen--Imamura Conjecture 6.1 &
Proved for an entire punctured neighborhood of $1$, depending on $m$.\\
Chinen--Imamura Conjecture 6.3 &
At $q=2$, RH holds exactly for $m=2,3,4,5$.\\
Chinen--Imamura Conjecture 6.2, additionally &
Coefficient formula proved without invariance and for every coefficient.\\
\bottomrule
\end{tabular}
\end{center}

\paragraph{How to read this report.}
Part I (page~\pageref{part:signed}) proves the three signed classical
families. Part II (page~\pageref{part:q43}) proves the $q=4/3$ theorem,
including the explicit cutoff and reproducible finite certificate.
Part III (page~\pageref{part:parameter}) treats the Chinen--Imamura
conjectures, including two independent proofs of the coefficient-sign
lemma. Part IV (page~\pageref{part:remaining}) specifies the remaining
$q=3/2$ problem.

\paragraph{Evidence and status.}
The new arguments received separate mathematical cross-audits during the December 5, 2026 audit. All accompanying verification programs were run successfully.
For the signed and parameter families, these computations check algebraic
identities; their all-degree conclusions follow from the displayed
analytic arguments. For $q=4/3$, the validated finite run is an essential,
explicit part of the proof. These are research proofs developed with AI
assistance under Christopher D. Long's direction and await independent
external review.

\paragraph{Attribution of the coefficient identity.}
The resolution of Chinen--Imamura Conjecture 6.2 is an explicit inversion
of Duursma's defining transform. Its content also follows immediately
from the standard normalized-weight identity, as recorded in
\cite[Proposition 2.2]{ky}; it should not be presented as an independent
new general transform.
"""


def body(name, prefix, cite_map=None):
    source = (ROOT / name).read_text()
    result = source.split(r"\end{abstract}", 1)[1]
    result = result.split(r"\begin{thebibliography}", 1)[0]
    result = re.sub(
        r"\\(label|ref|eqref|pageref|autoref)\{([^}]+)\}",
        lambda match: "\\" + match[1] + "{" + prefix + ":" + match[2] + "}",
        result,
    )
    cite_map = cite_map or {}
    result = re.sub(
        r"(\\cite(?:\[[^\]]*\])?)\{([^}]+)\}",
        lambda match: match[1] + "{"
        + ",".join(cite_map.get(key, key) for key in match[2].split(",")) + "}",
        result,
    )
    return result


REMAINING = r"""
\clearpage
\part{The remaining \(q=3/2\) circle problem}\label{part:remaining}
\section{What is already established}
The repository's first note proves both parts of Chinen's Conjecture~5
\cite{chinen32}, including sharpness and uniqueness in each admissible
degree. For MacWilliams sign $(-1)^\epsilon$, $\epsilon\in\{0,1\}$,
the maximal first weight is
\[
 d_{\max}
 =3\left(1+\left\lfloor\frac{n-12\epsilon}{24}\right\rfloor\right).
\]
Its first surviving coefficient satisfies $(-1)^\epsilon A_{d_{\max}}>0$.
The proof uses triangular truncation in the invariant generators, Lagrange
inversion for positive sign, and a residue cancellation for negative sign.
The separate RH assertion follows immediately after Conjecture~5 in the
original paper \cite[p.~181]{chinen32}; the weight bound alone does not
give zero location.

The repository reports a rigorous finite certificate through degree
$2400$: $400$ invariant and $399$ anti-invariant polynomials, with
$721\,592$ simple critical-circle zeros in total.
This audit inspected the certificate and reran the initial range through
degree $240$, obtaining $7\,352$ certified zeros. The full reported range
remains finite.

For invariant degree $24k$, the second repository note proves that at least
$12k-4$ of the $18k-4$ zeta zeros lie on the circle, counted with
multiplicity, for $k\ge2$. The exact transform introduces
\[
 E(T)=(3T^2-6T+4)(3T^2-3T+1).
\]
Its four zeros have moduli $2/\sqrt3$ and $1/\sqrt3$, whereas the
critical radius is $\sqrt{2/3}$. The outstanding uniform assertion is
that these four prescribed zeros are the only off-circle zeros of
$E(T)P_k(T)$. The corresponding problem must also be treated in the
other degree classes and for anti-invariants.

\section{Why the successful proofs do not yet close this case}
The signed classical proofs reduce to finitely many residual Euler
polynomials of bounded degree. Their roots are real and lie inside the
permitted decay interval. At $q=4/3$, a quadratic residual multiplier
leaves at most two off-circle zeta zeros, and the two endpoint signs
exclude that last pair.

At $q=3/2$, the residual multiplier in the available face-coordinate
formula has degree growing with $k$ and can have nonreal roots.
The combined Euler operators can still produce circle zeros, so the
multiplier's nonreal roots do not settle the zeta problem. A separate
second-order transform also fails its proposed all-circle input
condition in every degree class: the repository computes a limiting
variance of $-1/54$ under that input hypothesis, which is impossible.

Thus the current proofs establish neither an all-degree RH theorem nor
a counterexample at $q=3/2$. The precise remaining target is a uniform
four-exception bound for the octic transform, with all residues and both
MacWilliams signs included. This is the only unresolved problem group
in the original README after the resolutions in Parts I--III.
"""

BIBLIOGRAPHY = r"""
\clearpage
\begin{thebibliography}{99}
\bibitem{chinen05} K. Chinen,
\emph{Zeta functions for formal weight enumerators and the extremal property},
Proc. Japan Acad. Ser. A Math. Sci. 81 (2005), 168--173.
\href{https://doi.org/10.3792/pjaa.81.168}{doi:10.3792/pjaa.81.168}.
\bibitem{chinen17} K. Chinen,
\emph{On some families of divisible formal weight enumerators and their
zeta functions}, \href{https://arxiv.org/abs/1709.03396}{arXiv:1709.03396}
(2017). Published as \emph{On Some Families of Certain Divisible
Polynomials and Their Zeta Functions}, Tokyo J. Math. 43 (2020), 1--23.
Conjecture numbers in this report refer to the arXiv version.
\bibitem{chinen32} K. Chinen,
\emph{On some families of invariant polynomials divisible by three and
their zeta functions}, Math. J. Okayama Univ. 63 (2021), 175--182.
\href{https://www.math.okayama-u.ac.jp/mjou/mjou63/_11_Chinen.pdf}{Publisher PDF}.
\bibitem{ci} K. Chinen and Y. Imamura,
\emph{On the Riemann hypothesis for self-dual weight enumerators of
genera three and four}, SUT J. Math. 57 (2021), 55--75.
\href{https://doi.org/10.55937/sut/1622825731}{doi:10.55937/sut/1622825731}.
\bibitem{duursma} I. Duursma,
\emph{From weight enumerators to zeta functions},
Discrete Appl. Math. 111 (2001), 55--73.
\href{https://doi.org/10.1016/S0166-218X(00)00344-9}{doi:10.1016/S0166-218X(00)00344-9}.
\bibitem{ky} N. Kaneko and M. Yamagishi,
\emph{On the Riemann hypothesis for a certain family of formal weight enumerators},
Kyushu J. Math. 76 (2022), 441--450.
\href{https://doi.org/10.2206/kyushujm.76.441}{doi:10.2206/kyushujm.76.441}.
\bibitem{long} C. D. Long,
\emph{Duursma's Riemann hypothesis for extremal weight enumerators in
the four classical Gleason rings},
\href{https://hexagonmath.org/2612.00495v1}{Hexagon 2612.00495v1} (2026).
Source: \url{https://github.com/long-mathematics/duursma-extremal-enumerators}.
\bibitem{repo} C. D. Long,
\emph{Chinen's zeta conjectures for weight enumerators}, repository
at commit \texttt{a126cee}, examined December 5, 2026.
\url{https://github.com/long-mathematics/chinen-zeta-conjectures}.
\end{thebibliography}
\end{document}
"""

parts = [
    PREAMBLE,
    r"\clearpage\part{The signed classical families}\label{part:signed}",
    body("signed-classical/signed-classical.tex", "signed"),
    r"\clearpage\part{Extremal invariants at \(q=4/3\)}\label{part:q43}",
    body("q-4-3/chinen.tex", "q43", {"chinen": "chinen17"}),
    r"\clearpage\part{The Chinen--Imamura conjectures}\label{part:parameter}",
    body("chinen-imamura/chinen-imamura.tex", "parameter"),
    REMAINING,
    BIBLIOGRAPHY,
]

target = OUT / "chinen-conjectures-audit.tex"
target.write_text("\n".join(parts))
print(target)
