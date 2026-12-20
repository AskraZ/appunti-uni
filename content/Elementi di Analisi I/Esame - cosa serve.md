---
title: "Esame di Analisi I: cosa serve"
---

Analisi di 12 compiti (scritti e simulazioni da giugno 2024 ad aprile 2025). Gli argomenti si ripetono quasi identici: cambiano solo i numeri.

## Com'è fatto il compito
- **90 minuti**, niente appunti né calcolatrice.
- **Parte T** (teoria), con due domande:
	- **T1:** enunciare e **dimostrare** un teorema
	- **T2:** una definizione con degli esempi, oppure due affermazioni di cui una è falsa, da smontare con un **controesempio**
- **Parte E** (esercizi): due esercizi, E1 ed E2.
- Bisogna risolvere **almeno un esercizio della parte T e uno della parte E**: si può scegliere quello che si sa fare meglio.

## Frequenza degli argomenti
| Argomento | Volte su 12 | Parte |
|---|---|---|
| Vero/falso con controesempio | 8 | T2 |
| Massimi e minimi assoluti (spesso con $\lvert\cdot\rvert$) | 5 | E |
| Asintoti (dominio + asintoti) | 4 | E |
| Continuità e derivabilità con parametro $k$ | 4 | E |
| Numeri complessi | 4 | E |
| Definizione + esempi (asintoto obliquo, Weierstrass, sup, inf) | 4 | T2 |
| Teorema degli zeri / dei valori intermedi | 3 | T1 |
| Rolle | 2 | T1 |
| Lagrange | 2 | T1 |
| Derivabilità ⇒ continuità | 2 | T1 |
| Rette tangenti (con $\lvert\cdot\rvert$) | 2 | E |
| Successioni (limiti, ricorrenza) | 2 | E |
| Unicità del limite di successioni | 1 | T1 |
| Successioni monotone hanno limite | 1 | T1 |
| Funzioni a derivata nulla sono costanti | 1 | T1 |
| Limiti di funzioni | 1 | E |
| Derivate prima e seconda in un punto | 1 | E |
| Funzione inversa | 1 | E |

Taylor e de l'Hôpital non compaiono mai come esercizio a sé. Servono però per calcolare i limiti dentro gli altri esercizi, soprattutto gli **asintotici** (equivalenze del tipo $\sin x\sim x$).

---
## Parte T1: teoremi da saper dimostrare
In ordine di priorità. Per ognuno: enunciato preciso, con **tutte** le ipotesi, e dimostrazione.

1. **Teorema di esistenza degli zeri** (Bolzano): $f$ continua su $[a,b]$ con $f(a)\cdot f(b)<0$ ⇒ esiste $c\in(a,b)$ con $f(c)=0$.
	- dimostrazione per **bisezione**: si dimezza l'intervallo tenendo la metà in cui $f$ cambia segno; gli estremi formano due successioni monotone e limitate che convergono allo stesso $c$; per continuità $f(c)^2\leq0$, quindi $f(c)=0$
2. **Teorema dei valori intermedi:** $f$ continua su $[a,b]$ assume tutti i valori tra $f(a)$ e $f(b)$.
	- dimostrazione: si applica il teorema degli zeri a $g(x)=f(x)-y_0$
3. **Rolle:** dimostrazione con Weierstrass + Fermat (c'è negli appunti).
4. **Lagrange:** dimostrazione con la funzione ausiliaria e Rolle (c'è negli appunti).
5. **Derivabilità ⇒ continuità:** $f(x_0+h)-f(x_0)=\frac{f(x_0+h)-f(x_0)}{h}\cdot h\to f'(x_0)\cdot0$ (c'è negli appunti). Va saputo anche il controesempio al viceversa: $\lvert x\rvert$ in 0.
6. **Caratterizzazione delle funzioni a derivata nulla:** $f'=0$ su un **intervallo** ⇒ $f$ costante.
	- dimostrazione con Lagrange
	- serve anche il controesempio se il dominio non è un intervallo: su $(-\infty,0)\cup(0,+\infty)$ la funzione che vale $-1$ a sinistra e $1$ a destra ha derivata nulla ma non è costante
7. **Unicità del limite di successioni:** per assurdo, con $\varepsilon=\frac{\lvert\ell_1-\ell_2\rvert}{2}$.
8. **Successioni monotone ammettono limite:** se crescente e limitata, il limite è $\sup a_n$ (si usa la caratterizzazione del sup con $\varepsilon$); se crescente e non limitata, tende a $+\infty$.

Gli enunciati da sapere anche senza dimostrazione: **Weierstrass**, **Fermat**, **teorema del confronto** (carabinieri).

---
## Parte T2: definizioni ed esempi
Definizioni richieste finora, con un esempio pronto per ciascuna:
- **Asintoto obliquo destro:** $y=mx+q$ con $\lim_{x\to+\infty}\big(f(x)-mx-q\big)=0$.
	- esempio con asintoto $y=x+1$: $f(x)=x+1+\frac{1}{x^2+1}$ (definita su tutto $\mathbb{R}$)
	- esempio con $f\to+\infty$ ma senza asintoto obliquo: $f(x)=x^2$ ($m=+\infty$), oppure $f(x)=x+\sqrt{\lvert x\rvert}$ ($m=1$, ma $q=+\infty$)
	- versione "sinistra": stessa cosa per $x\to-\infty$, ad esempio con l'asintoto $y=1-x$
- **Teorema di Weierstrass**, con una funzione continua e limitata su $\mathbb{R}$ senza massimo né minimo: $f(x)=\arctan x$ (sup $\frac{\pi}{2}$ e inf $-\frac{\pi}{2}$ non raggiunti). Mostra perché serve l'intervallo **chiuso e limitato**.
- **Estremo superiore:** il più piccolo dei maggioranti. Caratterizzazione: $s=\sup A$ se e solo se $a\leq s$ per ogni $a\in A$, e per ogni $\varepsilon>0$ esiste $a\in A$ con $a>s-\varepsilon$.
	- esempio di insieme non limitato, con sup finito ma senza massimo: $A=(-\infty,0)$
- **Insieme derivato $D(X)$** (punti di accumulazione) e inf:
	- $\inf X\in X$ ma $\notin D(X)$: $X=\{0\}\cup[1,2]$ (0 è un punto isolato)
	- $\inf X\in D(X)$ ma $\notin X$: $X=(0,1]$

### Vero o falso: controesempi già visti
Tutte le affermazioni uscite, con la risposta. Il ragionamento si ripete.

**Somme e prodotti**
- $f,g$ derivabili ⇒ $f+g$ derivabile: **vera**.
- $f+g$ derivabile ⇒ $f,g$ derivabili: **falsa**. Controesempio: $f=\lvert x\rvert$, $g=-\lvert x\rvert$.
- $f,g$ derivabili ⇒ $f\cdot g$ derivabile: **vera**.
- $f\cdot g$ derivabile ⇒ $f,g$ derivabili: **falsa**. Controesempio: $f=g=\lvert x\rvert$, con $f\cdot g=x^2$.
- $f,g$ continue ⇒ $f+g$ continua: **vera**.
- $f+g$ continua ⇒ $f,g$ continue: **falsa**. Controesempio: $f(x)=1$ per $x\geq0$ e $0$ per $x<0$, $g=-f$.
- $f\cdot g$ continua ⇒ $f,g$ continue: **falsa**. Controesempio: $f=g=$ segno di $x$ (1 per $x\geq0$, $-1$ per $x<0$), con $f\cdot g=1$.

**Successioni**
- Una successione crescente può tendere a $-1$: **vera**, ad esempio $-1-\frac{1}{n}$.
- Una successione crescente può tendere a $-\infty$: **falsa**, perché è limitata dal basso dal primo termine.
- Una successione decrescente può tendere a $-1$: **vera**, ad esempio $-1+\frac{1}{n}$.
- Una successione decrescente può tendere a $-\infty$: **vera**, ad esempio $-n$.
- Non limitata ⇒ tende a $+\infty$: **falsa**. Controesempio: $(-1)^n n$, che oscilla.
- Tende a $+\infty$ ⇒ non limitata: **vera**.
- Convergente ⇒ monotona: **falsa**. Controesempio: $\frac{(-1)^n}{n}$.
- Limitata e monotona ⇒ convergente: **vera** (teorema delle successioni monotone).

**Zeri, Lagrange, Rolle** (si individua il teorema giusto e si controllano le ipotesi)
- $f(0)=3$, $f(2)=-2$ ⇒ $f(x)=-1$ ha una soluzione positiva: **vera**, per i valori intermedi su $[0,2]$, perché $-1$ è tra $-2$ e $3$.
- $f(0)=0$, $f(2)=2$ ⇒ $f(x)=-1$ ha una soluzione positiva: **falsa**. Controesempio: $f(x)=x$.
- $f(4)=3$, $f(2)=2$ ⇒ $f'(x)=\frac{1}{2}$ ha soluzione: **vera**, per Lagrange: $\frac{3-2}{4-2}=\frac{1}{2}$.
- $f(2)=2$, $f(0)=0$ ⇒ $f'(x)=2$ ha soluzione: **falsa**. Lagrange dà solo $f'(c)=1$; controesempio $f(x)=x$.
- $f(3)=f(0)$ ⇒ $f'(x)=0$ ha una soluzione positiva: **vera**, per Rolle su $[0,3]$ con $c\in(0,3)$.
- $f(1)=f(-1)$ ⇒ $f'(x)=0$ ha una soluzione negativa: **falsa**. Controesempio: $f(x)=x^2$, che ha $c=0$.

---
## Parte E: tipi di esercizio
### 1. Massimi e minimi assoluti su $[a,b]$ (5 volte)
Esempi d'esame: $x^2-\lvert x\rvert+1$ su $[-1,2]$; $\lvert x^2-4\rvert-2x^2+x+3$ su $[0,3]$; $\sqrt{\lvert4x-1\rvert+4x^2}$ su $[0,2]$; $\log(x^2+\lvert x-1\rvert)$ su $[0,2]$; estremi di $\frac{\log x}{x^2+1}$ su tutto il dominio.

Cosa serve:
- **togliere il valore assoluto:** si studia il segno dell'argomento e si scrive $f$ a tratti
- i **candidati**: estremi dell'intervallo, punti stazionari di ciascun tratto (solo quelli **dentro** l'intervallo e dentro il tratto giusto), punti dove l'argomento del valore assoluto si annulla (possibili punti angolosi)
- si calcola $f$ in tutti i candidati e si confrontano i valori
- con $\sqrt{\cdot}$ e $\log$, che sono crescenti, conviene studiare l'argomento: il massimo dell'argomento è il massimo della funzione

Esempio svolto: $f(x)=x^2-\lvert x\rvert+1$ su $[-1,2]$.
- per $x\geq0$: $f=x^2-x+1$, $f'=2x-1=0$ in $x=\frac{1}{2}$
- per $x<0$: $f=x^2+x+1$, $f'=2x+1=0$ in $x=-\frac{1}{2}$
- candidati: $f(-1)=1$, $f\left(-\frac{1}{2}\right)=\frac{3}{4}$, $f(0)=1$, $f\left(\frac{1}{2}\right)=\frac{3}{4}$, $f(2)=3$
- massimo $3$ in $x=2$; minimo $\frac{3}{4}$ in $x=\pm\frac{1}{2}$

Risultati per controllarsi: per $\lvert x^2-4\rvert-2x^2+x+3$ su $[0,3]$ il massimo è $\frac{85}{12}$ in $x=\frac{1}{6}$ e il minimo $-7$ in $x=3$; per $\sqrt{\lvert4x-1\rvert+4x^2}$ su $[0,2]$ il minimo è $\frac{1}{2}$ in $x=\frac{1}{4}$ e il massimo $\sqrt{23}$ in $x=2$; per $\log(x^2+\lvert x-1\rvert)$ su $[0,2]$ il minimo è $\log\frac{3}{4}$ in $x=\frac{1}{2}$ e il massimo $\log5$ in $x=2$.

### 2. Dominio e asintoti (4 volte)
Esempi d'esame: $x\,\frac{2\sqrt x+1}{\sqrt x-1}$; $x\,\frac{2\log x-3}{\log x-2}$; $\sqrt{\lvert4x-1\rvert+4x^2}$; asintoti della **derivata** di $\frac{x-1}{\arctan x}$.

Cosa serve:
- dominio con radici, logaritmi e denominatori ($\sqrt x-1\neq0\Rightarrow x\neq1$, $\log x-2\neq0\Rightarrow x\neq e^2$)
- **asintoti verticali:** limiti nei punti esclusi, ma anche nel **bordo del dominio** (es. $x\to0^+$). Attenzione: in $x\to0^+$ il limite può essere finito, e allora non c'è asintoto.
- **asintoto obliquo:** $m=\lim\frac{f(x)}{x}$, $q=\lim\big(f(x)-mx\big)$
- **la trappola che esce sempre:** $m$ esce finito, ma $q$ è infinito, quindi **l'asintoto obliquo non c'è**. Succede in entrambi i primi due esempi: $m=2$, ma $f(x)-2x=\frac{3x}{\sqrt x-1}\to+\infty$ (e analogamente $\frac{x}{\log x-2}\to+\infty$).
- con $\sqrt{\text{polinomio di grado 2}}$: si raccoglie $x^2$ e si usa $\sqrt{1+t}\approx1+\frac{t}{2}$. Per $\sqrt{\lvert4x-1\rvert+4x^2}$ gli asintoti sono $y=2x+1$ a $+\infty$ e $y=1-2x$ a $-\infty$ (a $-\infty$ la radice è esattamente $\lvert2x-1\rvert$).
- "asintoti della derivata": si calcola prima $f'$, poi se ne cercano gli asintoti. Per $\frac{x-1}{\arctan x}$ si trova verticale $x=0$, orizzontale $y=\frac{2}{\pi}$ a $+\infty$ e $y=-\frac{2}{\pi}$ a $-\infty$.

### 3. Continuità e derivabilità con parametro $k$ (4 volte)
La funzione è definita a tratti, e su un tratto è a sua volta il **limite di una successione** in $n$, con $x$ fisso. Esempi d'esame:
- $\lim_n\left(1+\frac{x+1}{2n}\right)^{2n}=e^{x+1}$
- $\lim_n n^2\log\left(\cos\frac{x}{n}\right)=-\frac{x^2}{2}$
- $\lim_n\dfrac{\left(1+\frac{1}{n^2+2}\right)^{3x}-1}{\sin^2\frac{2}{n+4}}=\dfrac{3x}{4}$
- $\lim_n\dfrac{\sqrt{n^4+1}-n^2}{\left(1+\frac{1}{n^2+3n}\right)^{2/x}-1}=\dfrac{x}{4}$

Cosa serve:
1. **Calcolare il limite in $n$** trattando $x$ come una costante. Gli strumenti:
	- $\left(1+\frac{a}{n}\right)^n\to e^a$
	- asintotici per $t\to0$, con $t$ che dipende da $n$: $(1+t)^\alpha-1\sim\alpha t$, $\sin t\sim t$, $\log(1+t)\sim t$, $\log(\cos t)\sim-\frac{t^2}{2}$
	- razionalizzazione: $\sqrt{n^4+1}-n^2=\frac{1}{\sqrt{n^4+1}+n^2}\sim\frac{1}{2n^2}$
2. **Continuità nel punto di raccordo:** limite sinistro = limite destro = $k$. Spesso compare $e^{1/x}$ per $x\to0^-$, che tende a $0$ (l'esponente va a $-\infty$).
3. **Derivabilità:** si confrontano la derivata sinistra e destra nel punto (limite di $f'$ da ciascun lato, oppure rapporto incrementale). Ad esempio $\left(e^{1/x}\right)'=-\frac{e^{1/x}}{x^2}\to0$ per $x\to0^-$ (l'esponenziale batte la potenza), mentre $(x\log x)'=\log x+1\to-\infty$ per $x\to0^+$.

Esempio svolto (simulazione O-Z): $f(x)=-\frac{x^2}{2}$ per $x>0$, $k$ in $0$, $e^{1/x}$ per $x<0$.
- continuità: entrambi i limiti valgono 0, quindi $k=0$
- derivabilità: a destra $f'=-x\to0$, a sinistra $f'=-\frac{e^{1/x}}{x^2}\to0$: è derivabile in 0

Nelle altre versioni di solito è continua ma **non** derivabile: ad esempio con $\frac{3x}{4}$ a destra e $e^{1/x}$ a sinistra, la derivata destra vale $\frac{3}{4}$ e quella sinistra $0$, quindi c'è un punto angoloso.

### 4. Numeri complessi (4 volte)
Esempi d'esame: risolvere $z^2+1=\frac{\bar z}{i}$; risolvere un'equazione con $\bar z$ e $i$; radici quadrate di $\frac{\sqrt3-i}{2i(1+i)^8}$; forma algebrica, modulo e argomento di $\frac{1}{z}$ con $z$ assegnato da parte reale e argomento.

Cosa serve (**non c'è ancora negli appunti**):
- forma algebrica $a+ib$, coniugato $\bar z=a-ib$, modulo $\lvert z\rvert=\sqrt{a^2+b^2}$, e $\frac{1}{i}=-i$
- forma trigonometrica/esponenziale $z=\rho(\cos\theta+i\sin\theta)=\rho e^{i\theta}$, e come trovare l'argomento guardando il quadrante
- prodotto e quoziente in forma esponenziale (i moduli si moltiplicano, gli argomenti si sommano), e $\frac{1}{z}=\frac{\bar z}{\lvert z\rvert^2}$
- **De Moivre** per le potenze: ad esempio $(1+i)^8=\left(\sqrt2\right)^8e^{i\,8\pi/4}=16$
- **radici $n$-esime:** $\sqrt[n]{\rho}\,e^{i\frac{\theta+2k\pi}{n}}$, con $k=0,\dots,n-1$
- **equazioni con $\bar z$:** si pone $z=a+ib$, si separano parte reale e parte immaginaria, e si risolve il sistema

Esempio svolto: parte reale $-2$ e argomento $\frac{4}{3}\pi$. Allora $z=\rho\left(-\frac{1}{2}-i\frac{\sqrt3}{2}\right)$, e da $-\frac{\rho}{2}=-2$ si ha $\rho=4$, quindi $z=-2-2\sqrt3\,i$. Infine $\frac{1}{z}$ ha modulo $\frac{1}{4}$, argomento $-\frac{4}{3}\pi\equiv\frac{2}{3}\pi$, e forma algebrica $-\frac{1}{8}+\frac{\sqrt3}{8}i$.

### 5. Rette tangenti con valore assoluto (2 volte)
Esempi d'esame: $\frac{\lvert x^2-4\rvert}{x^2-x}$ nei punti $-1$, $1$, $2$; $\lvert x^2-9\rvert-2x+1$ nei punti $-1$, $3$, $4$.

I tre punti sono scelti apposta, uno per caso:
- **un punto normale:** si toglie il modulo con il segno giusto e si usa $y=f(x_0)+f'(x_0)(x-x_0)$. Ad esempio in $x_0=-1$ per il primo: $f(-1)=\frac{3}{2}$, $f'(-1)=\frac{13}{4}$.
- **un punto fuori dal dominio** (in $x_0=1$ il denominatore si annulla): la tangente **non esiste**
- **un punto in cui l'argomento del modulo si annulla** ($x_0=2$ o $x_0=3$): si calcolano derivata destra e sinistra. Se sono diverse è un **punto angoloso** e la tangente non esiste (per il primo esercizio, in $x=2$ si trova $+2$ e $-2$).

### 6. Successioni (2 volte)
Cosa serve (**non c'è ancora negli appunti**):
- limiti di successioni con asintotici e con $(-1)^n$: se la parte senza $(-1)^n$ tende a 0, la successione tende a 0; altrimenti oscilla e il limite non esiste
- **successioni per ricorrenza**, ad esempio $a_{n+1}=\sqrt{2+a_n}-1$ con $a_0=2$:
	1. si trova il candidato limite risolvendo $L=\sqrt{2+L}-1$, cioè $L^2+L-1=0$, e si tiene la radice accettabile: $L=\frac{\sqrt5-1}{2}$
	2. si dimostra **per induzione** che la successione è monotona (qui decrescente: $a_0=2$, $a_1=1$, $a_2=\sqrt3-1$…) e limitata (qui $a_n\geq L$)
	3. per il teorema delle successioni monotone converge, e il limite è $L$

### 7. Limiti, derivate in un punto, funzione inversa (1 volta ciascuno)
- **Limiti:** $\lim\frac{e^x-1+\cos x}{x-\log x}$ per $x\to0^+$ e per $x\to+\infty$. Il primo **non è nemmeno indeterminato** (numeratore $\to1$, denominatore $\to+\infty$, quindi il limite è 0). Il secondo si fa con la gerarchia degli infiniti: domina $e^x$, quindi $+\infty$. Lezione: prima di usare tecniche, sostituire e vedere se è davvero una forma indeterminata.
- **Derivate prima e seconda in un punto:** $f(x)=e^{1/x^2}$ in $c=-1$. Si ha $f'(-1)=2e>0$ (crescente) e $f''(-1)=10e>0$ (convessa); poiché $f'(-1)\neq0$, il punto non è né un massimo né un minimo. Serve la **regola della catena** fatta bene.
- **Funzione inversa:** $f(x)=e^{\frac{1}{x^2-4}}$ su $(2,+\infty)$.
	1. invertibile perché **strettamente monotona**: $f'<0$
	2. dominio dell'inversa = **immagine** di $f$ = $(1,+\infty)$ (limiti agli estremi: $+\infty$ per $x\to2^+$, $1$ per $x\to+\infty$)
	3. $(f^{-1})'(\sqrt[5]{e})=\frac{1}{f'(3)}$, perché $f(3)=e^{1/5}$. Risultato: $-\frac{25}{6\,e^{1/5}}$

---
## Dove trovare tutto negli appunti
Tutti gli argomenti di questa lista sono in [[Analisi 1]]:
- **Numeri reali:** sup, inf, punti di accumulazione
- **Numeri complessi:** forma algebrica ed esponenziale, De Moivre, radici, equazioni con $\bar z$
- **Successioni:** unicità del limite, successioni monotone, ricorrenza
- **Funzioni continue:** teorema degli zeri, valori intermedi, Weierstrass con i controesempi
- **Derivate:** Rolle, Lagrange, derivata nulla, valore assoluto e rette tangenti, funzioni a tratti con parametro, funzione inversa
- **Studio di funzione:** asintoti, massimi e minimi assoluti
