---
title: "Elementi di Analisi I"
---

**Stato:** Non iniziato · **Esame:** 2026-12-17 · [Originale su Notion](https://app.notion.com/p/3b1479f394d480548e3ef784e6ed912d)

- [[Analisi 1]] (appunti completi)

- [[Esame - cosa serve]]

- [[TIPS ESERCIZI]]

- [[Esami - Analisi I]]

# Numeri reali

**Estremo superiore.** $\sup A$ è il minimo dei maggioranti di $A$: $M=\sup A \iff$ (i) $a\leq M\ \forall a\in A$; (ii) $\forall \varepsilon>0\ \exists a\in A: a>M-\varepsilon$. Se $\sup A\in A$ è il massimo. Analogo per $\inf$. Assioma di completezza: ogni insieme non vuoto e limitato superiormente ha $\sup$ in $\mathbb R$.

**Punto di accumulazione.** $x_0$ è di accumulazione per $A$ se ogni intorno di $x_0$ contiene punti di $A$ diversi da $x_0$. Un punto di $A$ non di accumulazione è *isolato*.

# Numeri complessi

- **Forma algebrica**: $z=a+ib$, $\bar z=a-ib$, $|z|=\sqrt{a^2+b^2}$, $z\bar z=|z|^2$, $\frac 1z=\frac{\bar z}{|z|^2}$.
- **Forma trigonometrica/esponenziale**: $z=\rho(\cos\theta+i\sin\theta)=\rho e^{i\theta}$, con $\rho=|z|$ e $\theta=\arg z$ (attenzione al quadrante: $\theta=\arctan\frac ba$ se $a>0$, $+\pi$ se $a<0$).
- **Prodotto**: si moltiplicano i moduli e si sommano gli argomenti.
- **De Moivre**: $z^n=\rho^n e^{in\theta}$.
- **Radici $n$-esime**: $w_k=\sqrt[n]\rho\, e^{i\frac{\theta+2k\pi}{n}}$, $k=0,\dots,n-1$; sono i vertici di un $n$-agono regolare.

**Equazioni**: si porta in forma $z^n=w$, oppure si pone $z=x+iy$ e si uguagliano parte reale e immaginaria. Per le equazioni di secondo grado vale la formula risolutiva con $\sqrt\Delta$ complessa (due radici).

# Successioni

$\lim a_n=\ell \iff \forall\varepsilon>0\ \exists \nu: |a_n-\ell|<\varepsilon\ \forall n>\nu$.

- **Unicità del limite**; **limitatezza** delle convergenti; **permanenza del segno**; **confronto** (carabinieri).
- **Successioni monotone**: ammettono sempre limite, $\lim a_n=\sup a_n$ (crescenti) o $\inf a_n$ (decrescenti). Da qui $\left(1+\frac 1n\right)^n\to e$.
- **Gerarchia**: $\log n \ll n^\alpha \ll a^n \ll n! \ll n^n$ ($a>1$).
- **Criterio del rapporto**: se $\frac{a_{n+1}}{a_n}\to L<1$ allora $a_n\to 0$; se $L>1$, $a_n\to+\infty$.
- **Per ricorrenza** $a_{n+1}=f(a_n)$: si studia la monotonia (per induzione), la limitatezza, poi il limite $\ell$ risolve $\ell=f(\ell)$.

# Limiti

$\lim_{x\to x_0}f(x)=\ell\iff \forall\varepsilon>0\ \exists\delta>0: 0<|x-x_0|<\delta \implies |f(x)-\ell|<\varepsilon$.

Il limite esiste se e solo se esistono e coincidono limite destro e sinistro. $f$ è **continua** in $x_0$ se $\lim_{x\to x_0}f(x)=f(x_0)$.

**Forme indeterminate**: $\infty-\infty,\ 0\cdot\infty,\ \frac 00,\ \frac\infty\infty,\ 1^\infty,\ 0^0,\ \infty^0$.

## Tecniche

- **Razionali** a $\infty$: conta il grado massimo di numeratore e denominatore.
- **Razionalizzazione** per $\sqrt{\cdot}-\sqrt{\cdot}$.
- **Confronto**: es. $\frac{\sin x}{x}\to 0$ a $\infty$ perché $|\sin x|\leq 1$.
- **Forme esponenziali**: $f^g=e^{g\ln f}$.

## Limiti notevoli ($x\to 0$)

$$
\frac{\sin x}{x}\to 1 \quad \frac{1-\cos x}{x^2}\to\frac 12 \quad \frac{e^x-1}{x}\to 1 \quad \frac{\ln(1+x)}{x}\to 1 \quad \frac{(1+x)^\alpha-1}{x}\to\alpha \quad \frac{\tan x}{x}\to 1
$$

e $\left(1+\frac ax\right)^x\to e^a$ per $x\to\infty$.

## Asintotici e o-piccolo

$f\sim g$ se $f/g\to 1$; $f=o(g)$ se $f/g\to 0$. Nei prodotti e quozienti si sostituisce un fattore con un suo asintotico; **nelle somme no** (servono gli o-piccoli o Taylor).

# Funzioni continue

**Discontinuità**: eliminabile (il limite esiste ma $\neq f(x_0)$), di prima specie (salto: limiti destro e sinistro finiti e diversi), di seconda specie (almeno uno non esiste o è infinito).

> ❗ **Teoremi**
>
> - **Permanenza del segno**: se $\lim_{x\to x_0} f(x)=\ell>0$, allora $f>0$ in un intorno di $x_0$.
> - **Esistenza degli zeri**: $f$ continua su $[a,b]$ e $f(a)f(b)<0 \implies \exists c\in(a,b): f(c)=0$.
> - **Valori intermedi**: $f$ continua su un intervallo assume tutti i valori tra $\inf f$ e $\sup f$.
> - **Weierstrass**: $f$ continua su $[a,b]$ chiuso e limitato ammette massimo e minimo assoluti.

# Derivate

$$
f'(x_0)=\lim_{h\to 0}\frac{f(x_0+h)-f(x_0)}{h}
$$

Retta tangente: $y=f(x_0)+f'(x_0)(x-x_0)$. **Derivabile $\implies$ continua** (non viceversa: $|x|$ in $0$).

**Derivate elementari**: $(x^\alpha)'=\alpha x^{\alpha-1}$, $(e^x)'=e^x$, $(a^x)'=a^x\ln a$, $(\ln x)'=\frac 1x$, $(\sin x)'=\cos x$, $(\cos x)'=-\sin x$, $(\tan x)'=1+\tan^2x$, $(\arctan x)'=\frac 1{1+x^2}$, $(\arcsin x)'=\frac 1{\sqrt{1-x^2}}$.

**Regole**: $(fg)'=f'g+fg'$, $\left(\frac fg\right)'=\frac{f'g-fg'}{g^2}$, $(f\circ g)'=f'(g)\,g'$, $(f^g)'=f^g\left(g'\ln f+g\frac{f'}f\right)$, inversa $(f^{-1})'(y)=\frac 1{f'(x)}$ con $y=f(x)$.

## Teoremi fondamentali

> ❗ **Fermat, Rolle, Lagrange**
>
> - **Fermat**: se $x_0$ è punto di estremo interno e $f$ è derivabile in $x_0$, allora $f'(x_0)=0$.
> - **Rolle**: $f$ continua su $[a,b]$, derivabile in $(a,b)$, $f(a)=f(b)\implies\exists c: f'(c)=0$.
> - **Lagrange**: $f$ continua su $[a,b]$, derivabile in $(a,b)\implies \exists c: f'(c)=\frac{f(b)-f(a)}{b-a}$.

**Dimostrazione di Lagrange.** $g(x)=f(x)-\frac{f(b)-f(a)}{b-a}(x-a)$ soddisfa $g(a)=g(b)=f(a)$; per Rolle $\exists c: g'(c)=0$, cioè la tesi. ∎

**Conseguenze**

- $f'\geq 0$ su un intervallo $\iff$ $f$ crescente.
- $f'=0$ su un intervallo $\implies$ $f$ costante.
- $f''\geq 0\iff f$ convessa.

**Funzioni a tratti / con modulo**: si controlla la continuità nel punto di raccordo, poi il limite della derivata: se $\lim_{x\to x_0^\pm}f'(x)$ esistono finiti e uguali, $f$ è derivabile in $x_0$. Se sono diversi è un *punto angoloso*; se infiniti di segno opposto è una *cuspide*; se infiniti dello stesso segno è un *flesso a tangente verticale*.

# Limiti e derivate

**Cauchy**: $f,g$ continue su $[a,b]$ e derivabili in $(a,b)$ $\implies\exists c: (f(b)-f(a))g'(c)=(g(b)-g(a))f'(c)$.

**De l'Hôpital**: per forme $\frac 00$ o $\frac\infty\infty$, se $\lim\frac{f'}{g'}=\ell$ allora $\lim\frac fg=\ell$. Le forme $0\cdot\infty$ e $\infty-\infty$ si riportano a quoziente; le esponenziali con $e^{g\ln f}$. Se $\lim\frac{f'}{g'}$ non esiste non si conclude nulla (es. $\frac{x+\sin x}{x}$).

## Taylor (Peano)

$$
f(x)=\sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k+o((x-x_0)^n)
$$

Sviluppi di Mac Laurin:

$$
e^x=1+x+\frac{x^2}2+\frac{x^3}6+o(x^3) \qquad \sin x=x-\frac{x^3}6+o(x^4) \qquad \cos x=1-\frac{x^2}2+\frac{x^4}{24}+o(x^5)
$$

$$
\ln(1+x)=x-\frac{x^2}2+\frac{x^3}3+o(x^3) \qquad (1+x)^\alpha=1+\alpha x+\binom\alpha2x^2+o(x^2) \qquad \arctan x=x-\frac{x^3}3+o(x^3)
$$

Nei limiti si sviluppa numeratore e denominatore fino al primo termine non nullo.

# Studio di funzione

1. **Dominio**.
2. **Simmetrie**: pari $f(-x)=f(x)$, dispari $f(-x)=-f(x)$, periodicità.
3. **Intersezioni con gli assi e segno**.
4. **Limiti agli estremi e asintoti**:
   - verticale se $f\to\pm\infty$ per $x\to x_0$;
   - orizzontale se $f\to\ell$ per $x\to\pm\infty$;
   - obliquo $y=mx+q$ con $m=\lim\frac{f(x)}x$ e $q=\lim(f(x)-mx)$.
5. **Derivata prima**: crescenza, massimi e minimi, punti di non derivabilità.
6. **Derivata seconda**: concavità e flessi.
7. **Grafico**.

> ✅ **Esempio: $f(x)=\frac{x^2}{x-1}$**
>
> - **Dominio** $x\neq 1$. Asintoto verticale $x=1$.
> - **Asintoto obliquo**: $m=1$, $q=\lim\left(\frac{x^2}{x-1}-x\right)=\lim\frac{x}{x-1}=1$, quindi $y=x+1$.
> - **Derivata prima**: $f'(x)=\frac{x(x-2)}{(x-1)^2}$, quindi massimo relativo in $(0,0)$ e minimo relativo in $(2,4)$.
> - **Derivata seconda**: $f''(x)=\frac 2{(x-1)^3}$, quindi concava per $x<1$ e convessa per $x>1$; nessun flesso.

> ✅ **Esempio: $f(x)=\frac{\ln x}{x}$**
>
> - **Dominio** $x>0$.
> - **Limiti**: $f\to-\infty$ per $x\to 0^+$ (asintoto verticale $x=0$); $f\to 0$ per $x\to+\infty$ (asintoto orizzontale $y=0$).
> - **Derivata prima**: $f'(x)=\frac{1-\ln x}{x^2}$, massimo in $(e,\frac 1e)$.
> - **Derivata seconda**: $f''(x)=\frac{2\ln x-3}{x^3}$, flesso in $x=e^{3/2}$.
