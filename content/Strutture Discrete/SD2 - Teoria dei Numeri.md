---
title: "SD2 - Teoria dei Numeri"
---

[Originale su Notion](https://app.notion.com/p/433479f394d48121b8e4fbbd16f6aa9b)

Fonte: slide del prof. Cutello, `02_Parte2.pdf` (175 slide). Il numero tra parentesi, es. (s. 53), è la slide.

Parti: SD1 - Logica, Insiemi e Relazioni · **2. Teoria dei Numeri** · SD3 - Combinatoria e Probabilità · [[SD4 - Grafi e Alberi]]

Definizioni ed enunciati nei riquadri sono **con le parole del professore**. Da questa parte escono la **terza e la quarta domanda**: di solito un calcolo modulare e una dimostrazione breve. Conteggi come spiegato in SD1: 38 compiti in 20 appelli.

| Argomento | Compiti (su 38) | Appelli (su 20) | Paragrafo |
| --- | --- | --- | --- |
| **Inverso modulare** | **23** | 16 | 2.5 e 3.5 |
| **Potenze modulo $n$** | **14** | 10 | 2.3 e 3.4 |
| Induzione (principio e uso) | **9** | 7 | 1.4 |
| Funzione φ di Eulero | 8 | 7 | 3.2 |
| Algoritmo di Euclide e MCD | 4 | 4 | 1.8 |
| Divisione con resto, dividendo negativo | 3 | 3 | 1.6 |
| Dimostrare che due numeri sono coprimi | 3 | 3 | 1.9 |
| $\sqrt 2$ è irrazionale | 3 | 3 | 1.11 |
| Numeri perfetti | 3 | 3 | 5.2 |
| I primi sono infiniti | 2 | 2 | 1.10 |
| Criterio di divisibilità per 7 | 2 | 2 | 1.12 |
| $n$ meno la somma delle cifre è divisibile per 9 | 2 | 2 | 1.12 |
| Interi consecutivi | 2 | 2 | 2.4 |
| Classi di congruenza (definizione) | 2 | 2 | 2.2 |
| Traiettorie di Collatz | 2 | 2 | 6 |
| Divisibilità della somma · Goldbach | 1 ciascuno | 1 | 1.7 · 5.4 |
| ISBN, Luhn, cifrari, hashing, crivello | mai | – | 4 · 1.10 |

> ❗ **La cosa da sapere fare a occhi chiusi**
>
> In **37 compiti su 38** c'è un inverso modulare o una potenza modulo $n$ (l'unica eccezione è il 21/7/2026). Sono lo stesso esercizio, perché entrambi si risolvono con il teorema di Eulero: paragrafi 3.4 e 3.5.

---

# 1. Numeri interi

## 1.1 Insiemi numerici e operazioni

$\mathbb N \subset \mathbb Z \subset \mathbb Q \subset \mathbb R \subset \mathbb C$, tutte inclusioni strette: $\frac 12 \in \mathbb Q \setminus \mathbb Z$, $\sqrt 2 \in \mathbb R \setminus \mathbb Q$ (costante di Pitagora), $i \in \mathbb C \setminus \mathbb R$ con $i^2=-1$. (s. 5-8)

Su $\mathbb N$ sono definite 2 operazioni, somma e prodotto; su $\mathbb Z$ sono 3: somma, prodotto e differenza. (s. 9) Proprietà (s. 13-14), per ogni $a,b,c \in \mathbb Z$:

- commutatività e associatività di $+$ e $\cdot$; distributività $a \cdot (b+c)=(a \cdot b)+(a \cdot c)$
- elementi neutri: $a+0=a$, $a \cdot 1=a$
- elemento zero: $a \cdot 0=0$; se $a \cdot b=0$ allora $a=0$ oppure $b=0$
- la differenza si associa a sinistra: $a-b-c=(a-b)-c$

> 📝 **Definizione: valore assoluto (s. 10)**
>
> Il **valore assoluto** (o modulo) di un intero relativo $n \in \mathbb Z$ è l'intero $|n| \geq 0$ definito come $|n|=n$ se $n \geq 0$, $|n|=-n$ se $n<0$.

$|n|=0 \iff n=0$; $\ |n \cdot m|=|n| \cdot |m|$; $\ n+|n| \geq 0$, con $n+|n|=0 \iff n \leq 0$.

## 1.2 Assiomi di Peano

(s. 11)

1. Esiste un numero naturale $0$.
2. Ogni numero naturale $a$ ha un numero naturale successore, denotato come $S(a)$.
3. Non esiste un numero naturale il cui successore è 0.
4. Numeri naturali distinti hanno successori distinti: se $a \neq b$, allora $S(a) \neq S(b)$.
5. Principio di induzione (paragrafo 1.4).

Con la somma: $S(a)=a+1$. Ogni $n \neq 0$ ha un predecessore, $n-1$.

## 1.3 Assioma del buon ordinamento

> ❗ **Assioma del buon ordinamento (s. 12)**
>
> Se $S$ è un qualunque insieme non vuoto di numeri naturali, allora in $S$ esiste un elemento minimo, ovvero esiste $s \in S$ tale che $s \leq t$ per ogni $t \in S$.

In $\mathbb Z$ è falso (i negativi non hanno minimo). Si usa così: se una proprietà è falsa per qualche naturale, si prende **il più piccolo** per cui è falsa e si cerca una contraddizione.

## 1.4 Principio di induzione

> ❓ **📝 All'esame: 9 volte, 7 appelli**
>
> - **enunciato**: 19/2/21, 20/2/24 C, 4/12/24 A ("completare la definizione"), 21/7/26
> - **enunciato e dimostrazione**: 12/9/24, 4/7/25 C, 24/2/26 A
> - **usarlo**: la somma dei primi $n$ dispari è $n^2$ (20/2/24 A, 21/7/26); $|pow(A)|=2^{|A|}$ (24/2/26 B)

> ❗ **Principio di induzione (s. 15-16)**
>
> Se una proprietà $P$ è posseduta dal numero 0 e la proprietà $P$ è posseduta anche dal successore di ogni numero naturale che possiede la proprietà $P$, allora la proprietà $P$ è posseduta da tutti i numeri naturali.
>
> **Teorema.** Sia $P$ una affermazione riguardante i numeri naturali. Se
>
> - (a) $P(0)$ è vera, ed inoltre
> - (b) per ogni numero naturale $n$ se $P(n)$ è vera allora è vera anche $P(n+1)$
>
> possiamo concludere che $P$ è vera per ogni numero naturale.

**Dimostrazione** (s. 17). Per assurdo esista almeno un naturale $n$ per cui $P(n)$ è falsa. Sia

$$
S=\{n : n \in \mathbb N \text{ e } P(n) \text{ è falsa}\} \neq \emptyset.
$$

1. Per l'assioma del buon ordinamento esiste in $S$ un elemento minimo $s$, e $P(s)$ è falsa.
2. $s \neq 0$ poiché $P(0)$ è vera per (a). Quindi $s>0$ ed esiste il suo predecessore $s-1 \in \mathbb N$.
3. $s-1<s \implies s-1 \notin S \implies P(s-1)$ è vera.
4. Per (b), $P(s-1)$ vera $\implies P(s)$ vera. Contraddizione. ∎

Il primo caso si chiama **caso base**; per gli interi positivi si usa 1 al posto di 0.

> ❗ **Seconda forma (s. 18)**
>
> Se una proprietà $P$ è posseduta dal numero 0 e se, fissato un numero $n$, dal fatto che $P$ è vera per tutti i numeri che precedono $n$ segue che è vera per $n$, allora la proprietà $P$ è posseduta da tutti i numeri naturali.

(Nella slide manca "segue che è vera per $n$".) La dimostrazione è analoga, e le due forme sono equivalenti (19/2/21).

**1 (20/2/2024 A, 21/7/2026; s. 41): la somma dei primi $n$ numeri dispari è $n^2$.** I primi $n$ dispari sono $2k+1$ con $0 \leq k \leq n-1$.

- *Caso base* $n=1$: $1=1^2$.
- *Passo induttivo*: supponiamo che la somma dei primi $n-1$ dispari sia $(n-1)^2$. L'ennesimo dispari è $2(n-1)+1$, quindi

$$
(n-1)^2+2(n-1)+1=n^2-2n+1+2n-2+1=n^2. \qquad ∎
$$

**2 (24/2/2026 B; s. 20): dato un insieme finito $A$, $|\mathcal P(A)|=2^{|A|}$.** Induzione sulla cardinalità di $A$.

- *Caso base* $|A|=0$: $A=\emptyset$, $\mathcal P(A)=\{\emptyset\}$, $|\mathcal P(A)|=1=2^0$.
- *Passo induttivo*: supponiamo vero l'asserto per gli insiemi con $n-1$ elementi, $n \geq 1$. Sia $|A|=n$, $a \in A$ e $A'=A \setminus \{a\}$. Allora $|A'|=n-1$ e $|\mathcal P(A')|=2^{n-1}$. Gli elementi di $\mathcal P(A) \setminus \mathcal P(A')$ sono i sottoinsiemi di $A$ che contengono $a$, e la funzione

$$
f_a : \mathcal P(A') \to \mathcal P(A) \setminus \mathcal P(A'), \qquad f_a(X)=X \cup \{a\}
$$

è una corrispondenza biunivoca. Quindi

$$
|\mathcal P(A)|=2 \cdot |\mathcal P(A')|=2 \cdot 2^{n-1}=2^n. \qquad ∎
$$

(La base va fatta con $|A|=0$: partendo da $|A|=1$, come nella soluzione del 24/2/26, resta fuori $\emptyset$.)

**3, formula di Gauss (s. 21): per $n \geq 1$, $\ \sum_{i=1}^n i=\frac{n(n+1)}2$.**

- *Caso base*: $1=\frac{1(1+1)}2$.
- *Passo induttivo*: $\displaystyle\sum_{i=1}^{n+1} i=\frac{n(n+1)}2+(n+1)=\frac{n(n+1)+2(n+1)}2=\frac{(n+1)(n+2)}2$. ∎

**Esercizi** (s. 19): per induzione, (1) $n!>2^n$ per ogni $n \geq 4$; (2) dato $x \neq 1$, per ogni $n \geq 0$, $\ \sum_{i=0}^n x^i=\frac{1-x^{n+1}}{1-x}$ (progressione geometrica).

> ✅ **✏️ Soluzione**
>
> **1.** *Base* $n=4$: $4!=24>16=2^4$. (Si parte da 4 perché per $n=3$ è falsa: $6<8$.)\
> *Passo*: sia $n \geq 4$ e supponiamo $n!>2^n$. Allora
>
> $$
> (n+1)!=(n+1) \cdot n!>(n+1) \cdot 2^n>2 \cdot 2^n=2^{n+1}.
> $$
>
> La prima disuguaglianza è l'ipotesi induttiva moltiplicata per $n+1>0$, la seconda vale perché $n+1 \geq 5>2$. ∎
>
> **2.** *Base* $n=0$: a sinistra c'è $x^0=1$, a destra $\frac{1-x}{1-x}=1$ (lecito perché $x \neq 1$).\
> *Passo*: supposta vera per $n$,
>
> $$
> \sum_{i=0}^{n+1} x^i=\frac{1-x^{n+1}}{1-x}+x^{n+1}=\frac{1-x^{n+1}+x^{n+1}-x^{n+2}}{1-x}=\frac{1-x^{n+2}}{1-x}. \qquad ∎
> $$

## 1.5 Floor e ceiling

> 📝 **Definizione (s. 22)**
>
> Sia $x$ un numero reale. Il più grande numero intero minore o uguale ad $x$ è detto **floor**, $\lfloor x \rfloor$. Il più piccolo numero intero maggiore o uguale ad $x$ è detto **ceiling**, $\lceil x \rceil$.

$\lfloor 3{,}8 \rfloor=3$, $\lceil 3{,}8 \rceil=4$, $\lfloor -3{,}8 \rfloor=-4$, $\lceil -3{,}8 \rceil=-3$, $\lfloor -3 \rfloor=\lceil -3 \rceil=-3$.

## 1.6 Divisione tra interi

> ❗ **Teorema (s. 23)**
>
> Dati due interi $a,b \in \mathbb Z$ con $b \neq 0$, chiamati rispettivamente **dividendo** e **divisore**, esistono unici due interi relativi $q,r$, denominati rispettivamente **quoziente** e **resto**, tali che
>
> $$
> a=q \cdot b+r \quad \text{con} \quad 0 \leq r<|b|.
> $$
>
> Il resto $r$ è anche detto **modulo** della divisione e viene denotato con $a \bmod b$. Se $a$ e $b$ sono positivi, $q=\lfloor \frac ab \rfloor$.

> ❓ **📝 All'esame: 3 volte (19/2/21, 26/9/24, 31/1/25 A)**
>
> Sempre con il **dividendo negativo**: il resto di $-33:7$, quoziente e resto di $-18:5$ e di $-27:5$.

Il resto **non è mai negativo**. Per $b>0$, $q$ è il massimo intero con $qb \leq a$:

- $-33=(-5) \cdot 7+2$
- $-18=(-4) \cdot 5+2$
- $-27=(-6) \cdot 5+3$ (non $(-5) \cdot 5-2$: $-2$ non è un resto ammesso)

**Riepilogo** (s. 36), con $q'=\lfloor \frac{|a|}{|b|} \rfloor$ e $r'=|a|-q'|b|$:

| Caso | Segni | $q$ | $r$ | Con $\lvert a\rvert=13$, $\lvert b\rvert=10$ |
| --- | --- | --- | --- | --- |
| 1 | $a \geq 0,\ b>0$ | $q'$ | $r'$ | $13=1 \cdot 10+3$ |
| 2 | $a<0,\ b>0$ | $-q'-1$ | $b-r'$ | $-13=-2 \cdot 10+7$ |
| 3 | $a>0,\ b<0$ | $-q'$ | $r'$ | $13=-1 \cdot (-10)+3$ |
| 4 | $a<0,\ b<0$ | $q'+1$ | $-b-r'$ | $-13=2 \cdot (-10)+7$ |

> ⚠️ ⚠️ Se $r'=0$ la tabella della s. 36 non vale nei casi 2 e 4
>
> Darebbe $r=|b|$. Se $r'=0$ si prende $r=0$ e $q=-q'$ (caso 2) o $q=q'$ (caso 4), come fa la dimostrazione della s. 28. Es.: $-20=(-2) \cdot 10+0$.

Altri esempi (s. 27-33):

| $a$ | $b$ | $q$ | $r$ |  | $a$ | $b$ | $q$ | $r$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 19 | 10 | 1 | 9 |  | 19 | −10 | −1 | 9 |
| −19 | 10 | −2 | 1 |  | −19 | −10 | 2 | 1 |
| 14 | 4 | 3 | 2 |  | −14 | 4 | −4 | 2 |
| 23 | 5 | 4 | 3 |  | −23 | 5 | −5 | 2 |
| 23 | −5 | −4 | 3 |  | −23 | −5 | 5 | 2 |
| 29 | 7 | 4 | 1 |  | −29 | 7 | −5 | 6 |

(Refusi: s. 27, $a=29,\ b=7$: $\lfloor \frac{29}7 \rfloor$ e non $\lfloor \frac{23}5 \rfloor$; s. 33: $-23=5 \cdot (-5)+2$.) Per $0<n<m$ (s. 37): $n \bmod m=n$, $\ -n \bmod m=m-n$. Es. $-1 \bmod 10=9$.

**Dimostrazione: esistenza.**

*Primo caso*, $a \geq 0$, $b>0$ (s. 25-26). Sia $S=\{a-kb : k \in \mathbb N,\ a-kb \geq 0\}$.

- $S \neq \emptyset$, perché per $k=0$ si ha $a \in S$. Per il buon ordinamento $S$ ha un minimo $r \geq 0$; sia $q$ tale che $r=a-qb$, da cui $a=qb+r$.
- $r<b$: per assurdo sia $b \leq r$, cioè $r=b+h$ con $h \geq 0$. Allora $a=qb+b+h=(q+1)b+h$, quindi $h=a-(q+1)b \in S$ e $h<r$. Contraddizione con la minimalità di $r$.
- $q$ è il massimo intero tale che $a-qb \geq 0$, ossia $q=\lfloor \frac ab \rfloor$.

*Secondo caso*, $a<0$, $b>0$ (s. 28). $|a|=-a=q'b+r'$ con $0 \leq r'<b$, quindi $a=(-q')b+(-r')$. Se $r'=0$ abbiamo finito. Se $r'>0$ allora $0<b-r'<b$ e

$$
a=(-q')b-b+b-r'=(-q'-1)b+(b-r').
$$

*Terzo caso*, $a>0$, $b<0$ (s. 30). $a=q'|b|+r'=q'(-b)+r'=(-q')b+r'$.

*Quarto caso*, $a<0$, $b<0$ (s. 32). Come il secondo con $|b|$: $a=(-q'-1)|b|+|b|-r'=(q'+1)b+(-b-r')$.

**Unicità** (s. 34-35). Sia $a=bq_1+r_1=bq_2+r_2$ con $0 \leq r_1,r_2<|b|$. Sottraendo, $b(q_2-q_1)=r_1-r_2$, da cui $|b||q_2-q_1|=|r_1-r_2|$. Se $r_1 \geq r_2$:

$$
|b||q_2-q_1|=r_1-r_2 \leq r_1<|b| \implies 0 \leq |q_2-q_1|<1 \implies q_1=q_2 \implies r_1=r_2.
$$

Il caso $r_1<r_2$ è analogo. ∎

**In programmazione** (s. 38): tra interi `x/y` è il quoziente e `x%y` il resto. (In C con dividendo negativo il resto è negativo: `-13 % 10` vale −3. Per $b>0$ il resto del teorema è `((a % b) + b) % b`.)

## 1.7 Divisibilità

> 📝 **Definizione di divisibilità (s. 39)**
>
> Dati due interi relativi $n,m \in \mathbb Z$ si dice che $m$ è un **divisore** di $n$ se esiste un intero relativo $k \in \mathbb Z$ tale che $n=k \cdot m$. In altre parole, $m$ è un divisore di $n$ se il resto della divisione di $n$ per $m$ è uguale a zero. In tale caso useremo la notazione $m \mid n$, altrimenti $m \nmid n$.

$2 \mid 8$, $-5 \mid 15$, $5 \nmid 16$, $3 \nmid -7$. Sinonimo: $n$ è un multiplo di $m$. **Pari**: $n=2k$; **dispari**: $n=2k+1$. (s. 40)

> ❗ **Teorema (s. 42) — la somma è stata chiesta il 31/1/2025 A**
>
> Siano $a,b,c \in \mathbb Z$, allora
>
> - (Somma) Se $a \mid b$ e $a \mid c$ allora $a \mid (b+c)$.
> - (Prodotto) Se $a \mid b$ allora $a \mid bc$.
> - (Transitività) Se $a \mid b$ e $b \mid c$ allora $a \mid c$.

**Dimostrazione.**

- *Somma*: esistono $x,y$ tali che $b=ax$ e $c=ay$. Quindi $b+c=a(x+y)$.
- *Prodotto*: $b=ax \implies bc=a(xc)$.
- *Transitività*: $b=ax$, $c=by \implies c=a(xy)$. ∎

**Corollario** (s. 43). Se $a \mid b$ allora $a \mid b^2$. Se $a \mid b$ e $a \mid c$ allora $a \mid (hb+kc)$ per ogni $h,k \in \mathbb Z$ (**combinazione lineare**): per il prodotto $a \mid hb$ e $a \mid kc$, poi la somma. ∎

**Casi particolari** (s. 44-46)

- $a \mid 0$ per ogni $a$, perché $a \cdot 0=0$. 0 è divisore solo di se stesso: $0 \cdot x=a \implies a=0$.
- Se $a \mid b$ e $b \mid a$ allora $|a|=|b|$, ossia $a=\pm b$. *Dim.*: $b=ax$, $a=by \implies a(xy-1)=0$. Se $a=0$ allora $b=0$; se $xy=1$ allora $x=y=\pm 1$. ∎
- $\pm a \mid a$ e $\pm 1 \mid a$: sono i **divisori banali** di $a$.

## 1.8 MCM e MCD

> 📝 **Definizione: MCD (s. 48)**
>
> Siano $a,b \in \mathbb Z$ non entrambi nulli, si chiama **Massimo Comune Divisore** fra $a$ e $b$ un terzo intero $d \in \mathbb Z$ tale che:
>
> - $d \mid a$ e $d \mid b$, cioè $d$ è un divisore sia di $a$ che di $b$;
> - se $x$ è un divisore comune di $a$ e $b$, ovvero $x \mid a$ e $x \mid b$, allora $x \mid d$, cioè $d$ è multiplo di ogni altro divisore comune di $a$ e $b$.
>
> È unico a meno del segno; per convenzione si prende quello positivo.

> 📝 **Definizione: MCM (s. 47)**
>
> Si chiama **Minimo Comune Multiplo** fra $a$ e $b$ un terzo intero $m \in \mathbb N$ tale che $m$ è il più piccolo multiplo sia di $a$ che di $b$. Ovvero $a \mid m$ e $b \mid m$ e, se $x$ è un multiplo comune di $a$ e $b$, allora $m \mid x$.

(Per il MCM servono $a,b$ entrambi non nulli.)

### Algoritmo di Euclide

> ❓ **📝 All'esame: 4 volte, 4 appelli**
>
> - calcolare: $MCD(153,72)=MCD(72,\,?)$ (17/2/21), $MCD(342,126)$ (16/4/25)
> - *descrivere l'algoritmo* (29/6/22 A)
> - *dimostrarne la correttezza* (31/1/25 C)

> ❗ **Algoritmo di Euclide (s. 49)**
>
> Siano $a,b \in \mathbb N$ e sia $b \leq a$.
>
> - (Caso Base) se $b=0$ allora $MCD(a,b)=a$.
> - (Passo Induttivo) altrimenti, visto che $a=qb+r$ con $0 \leq r<b$, allora $MCD(a,b)=MCD(b,r)$.

**Dimostrazione della correttezza** (s. 50). Dimostriamo che, se $a=qb+r$, i divisori comuni di $a,b$ sono gli stessi di $b,r$.

- Se $d \mid a$ e $d \mid b$, esistono $h,k$ tali che $a=hd$, $b=kd$. Quindi $hd=qkd+r \implies r=d(h-qk) \implies d \mid r$.
- Viceversa, se $d \mid b$ e $d \mid r$, esistono $h,k$ tali che $b=kd$, $r=hd$. Quindi $a=qkd+hd=d(qk+h) \implies d \mid a$.

Avendo gli stessi divisori comuni, $MCD(a,b)=MCD(b,r)$. Se $b=0$, i divisori comuni di $a$ e 0 sono i divisori di $a$, quindi $MCD(a,0)=a$. L'algoritmo termina perché i resti sono naturali strettamente decrescenti. ∎

```c
// Versione iterativa (s. 51), con a >= b
int Euclide(int a, int b) {
    int r;
    while (b != 0) {
        r = a % b;
        a = b;
        b = r;
    }
    return a;
}

// Versione ricorsiva
int Euclide(int a, int b) {
    if (b == 0) return a;
    else return Euclide(b, a % b);
}
```

**$MCD(342,126)$ (16/4/2025):**

$$
342=2 \cdot 126+90,\quad 126=1 \cdot 90+36,\quad 90=2 \cdot 36+\mathbf{18},\quad 36=2 \cdot 18+0 \implies MCD=\mathbf{18}
$$

**$MCD(330,156)$ (s. 52):**

$$
330=2 \cdot 156+18,\quad 156=8 \cdot 18+12,\quad 18=1 \cdot 12+\mathbf 6,\quad 12=2 \cdot 6+0 \implies MCD=\mathbf 6
$$

**Costo** (s. 54): al più circa $2\log_2 a$ iterazioni, perché ogni due passi il primo numero almeno si dimezza. Se $b \leq \frac a2$ è immediato; se $b>\frac a2$ allora $r=a-b<\frac a2$.

### Il MCD come combinazione lineare

> ❗ **Teorema (s. 53)**
>
> Siano $a,b \in \mathbb N$ non entrambi uguali a 0, allora esistono $h,k \in \mathbb Z$ tali che $\ MCD(a,b)=a \cdot h+b \cdot k$.

**Dimostrazione** (costruttiva, risalendo Euclide). Induzione sul numero di passi. Se $b=0$: $MCD(a,0)=a \cdot 1+b \cdot 0$. Altrimenti $a=qb+r$ e per ipotesi induttiva $MCD(b,r)=h'b+k'r$. Quindi

$$
MCD(a,b)=h'b+k'(a-qb)=a \cdot k'+b \cdot (h'-qk'). \qquad ∎
$$

**Esempi a ritroso.**

$$
6=18-12=18-(156-8 \cdot 18)=-156+9 \cdot 18=-156+9(330-2 \cdot 156)=9 \cdot 330-19 \cdot 156
$$

$$
18=90-2 \cdot 36=90-2(126-90)=3 \cdot 90-2 \cdot 126=3(342-2 \cdot 126)-2 \cdot 126=3 \cdot 342-8 \cdot 126
$$

## 1.9 Numeri primi e coprimi

> 📝 **Definizione: numero primo (s. 55)**
>
> Si definisce **Numero Primo** un intero relativo $p \in \mathbb Z$, tale che $p$ ha come unici divisori quelli banali e tale che $p \neq \pm 1$. (Tradizionalmente ci si limita ai naturali: $2,3,5,7,11,\dots$)

> 📝 **Definizione: numeri coprimi (s. 56)**
>
> Due numeri $a,b \in \mathbb Z$ si dicono **coprimi** se $MCD(a,b)=1$.

> ❗ **Teorema (s. 56)**
>
> Siano $a,b \in \mathbb N$ non entrambi uguali a 0, se esistono $h,k \in \mathbb Z$ tali che $a \cdot h+b \cdot k=1$ allora $MCD(a,b)=1$. (Il viceversa è il teorema della s. 53.)

**Dimostrazione.** Sia $d=MCD(a,b)$. Quindi $d \mid a$ e $d \mid b$, ma allora $d \mid (a \cdot h+b \cdot k)=1$. L'unico divisore positivo di 1 è 1 stesso, quindi $d=1$. ∎

(Vale solo con 1: $1 \cdot 4+1 \cdot 2=6$ ma $MCD(4,2)=2$.)

> ❓ **📝 All'esame: dimostrare che due numeri sono coprimi, 3 volte**
>
> - due interi consecutivi sono coprimi (31/1/25 B)
> - se $n>m$ sono coprimi, allora $n-m$ è coprimo con $n$ (3/2/26 A, 29/4/26)

> ❗ **Proprietà (s. 57)**
>
> - **(P1)** Due numeri interi consecutivi sono coprimi.
> - **(P2)** Se $c \mid a \cdot b$ e $c,a$ sono coprimi, allora $c \mid b$.
> - **(P3)** Se $a \mid c$ e $b \mid c$, ed $a,b$ sono coprimi, allora $ab \mid c$.

**Dimostrazione** (s. 58).

*(P1)* Per $h=1$ e $k=-1$ abbiamo $1=h \cdot (n+1)+k \cdot n$. ∎

*(P2)* Esiste $h$ tale che $hc=ab$ ed esistono $k,k'$ tali che $1=ka+k'c$. Moltiplicando per $b$:

$$
b=kab+k'cb=khc+k'cb=c(kh+k'b) \implies c \mid b. \qquad ∎
$$

*(P3)* Esistono $h,k,h',k'$ tali che $c=ah$, $c=bk$, $1=ah'+bk'$. Moltiplicando l'ultima per $c$:

$$
c=ah'c+bk'c=ah'bk+bk'ah=ab(h'k+k'h) \implies ab \mid c. \qquad ∎
$$

La coprimalità è necessaria: $9 \mid 3 \cdot 6$ ma $9 \nmid 3$ e $9 \nmid 6$; $4 \mid 12$ e $6 \mid 12$ ma $24 \nmid 12$.

**Corollario** (s. 59): se un numero primo $p$ divide un prodotto $a \cdot b$ allora divide almeno uno dei due fattori. (Se $p \nmid a$ allora $p,a$ sono coprimi, e per P2 $p \mid b$.)

**Esempio (3/2/2026 A, 29/4/2026): se $n>m$ sono coprimi, $n-m$ è coprimo con $n$.**\
**Dimostrazione.** Per assurdo esista un primo $p$ con $n-m=ph$ e $n=pk$. Allora $m=n-(n-m)=p(k-h)$, quindi $p \mid m$ e $p \mid n$: contraddizione. ∎\
*In alternativa*: da $hn+km=1$ e $m=n-(n-m)$ segue $(h+k) \cdot n+(-k) \cdot (n-m)=1$. ∎

## 1.10 Fattorizzazione e infinità dei primi

> ❗ **Teorema: fattorizzazione degli interi (s. 59)**
>
> Ogni intero $n>1$ si può esprimere come prodotto di numeri primi positivi ed in modo unico a meno dell'ordine dei fattori.

**Dimostrazione, esistenza** (s. 60). Per assurdo sia $S=\{n : n \in \mathbb N,\ n>1,\ n \text{ non prodotto di numeri primi}\} \neq \emptyset$ e sia $s$ il suo minimo (buon ordinamento).

- $s$ non è primo, altrimenti sarebbe prodotto (con un solo fattore) di primi.
- Quindi ha un divisore $1<d<s$, ed esiste $c$ tale che $s=d \cdot c$, con $1<c<s$.
- $c,d<s \implies c,d \notin S \implies$ sono prodotti di primi positivi $\implies$ anche $s$ lo è. Contraddizione. ∎

**Unicità** (s. 61-62). Sia $n=p_1 \cdots p_r=q_1 \cdots q_s$. Induzione su $r$.

- *Caso base* $r=1$: $n=p_1$ è primo, quindi $s=1$ e $q_1=p_1$.
- *Passo induttivo*: vera per $r$, sia $p_1 \cdots p_r \cdot p_{r+1}=q_1 \cdots q_s$. $q_1$ divide il primo membro, quindi divide almeno uno dei fattori; essendo primi, è uguale a uno di essi, e riordinando $q_1=p_1$. Dividendo per $p_1$:

$$
p_2 \cdots p_{r+1}=q_2 \cdots q_s.
$$

A primo membro ci sono $r$ fattori: per ipotesi induttiva $r=s-1$ e i fattori coincidono a meno dell'ordine. Quindi $r+1=s$. ∎

> ❓ **📝 All'esame: i primi sono infiniti, 2 volte (20/2/24 B, 3/2/26 D)**
>
> *Dimostrare che i numeri primi sono infiniti (Teorema di Euclide)*, dimostrazione completa.

> ❗ **Teorema (Euclide) (s. 63)**
>
> I numeri primi sono infiniti.

**Dimostrazione.** Supponiamo per assurdo che i primi positivi siano finiti: $p_1=2,\ p_2=3,\dots,p_n$. Siano

$$
h=p_1 \cdot p_2 \cdots p_n \qquad k=p_1 \cdot p_2 \cdots p_n+1.
$$

- $h$ e $k$ sono consecutivi, quindi **coprimi** (P1).
- $k$ non è primo, perché è diverso da $p_1,\dots,p_n$ (è maggiore di tutti).
- Per il teorema di fattorizzazione $k$ è prodotto di primi, che devono essere tra $p_1,\dots,p_n$. Ma allora $k$ non sarebbe coprimo con $h$. Contraddizione. ∎

($k$ non è necessariamente primo: $2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13+1=30031=59 \cdot 509$.)

**Densità** (s. 64). Se $\pi(n)$ è il numero di primi $\leq n$: $\displaystyle\lim_{n \to \infty}\frac{\pi(n)}{n/\ln n}=1$, cioè $\pi(n) \approx \frac n{\ln n}$.

| $n$ | stimati | effettivi |
| --- | --- | --- |
| 100 | 22 | 25 |
| 1000 | 145 | 168 |
| 10000 | 1085 | 1229 |

**Postulato di Bertrand** (s. 65): per ogni $n \geq 2$ esiste un numero primo $p$ tale che $n<p<2n$.

**Test di primalità** (s. 66): basta cercare divisori fino a $\sqrt n$. Infatti, se $h$ è il più piccolo divisore non banale e $n=hq$, allora $q \geq h$; se $h>\sqrt n$ si avrebbe $n=hq \geq h^2>n$, assurdo.

**Crivello di Eratostene** (s. 67-72): si scrivono i numeri da 2 a $n$ e, per ogni numero rimasto $\leq \sqrt n$, si cancellano i suoi multipli. Primi fino a 100 (25): 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97. **1 non è primo.**

**Esercizi di programmazione** (s. 82): `bool Primo(int x)` e il crivello con array dinamico.

> ✅ **✏️ Soluzione in C**
>
> ```c
> #include <stdio.h>
> #include <stdlib.h>
> #include <stdbool.h>
>
> bool Primo(int x) {
>     if (x <= 1) return false;
>     for (int d = 2; d <= x / d; d++)     // d <= x/d equivale a d*d <= x, senza overflow
>         if (x % d == 0) return false;
>     return true;
> }
>
> // array dinamico con i primi minori di n; in *quanti il loro numero
> int *Crivello(int n, int *quanti) {
>     *quanti = 0;
>     if (n <= 2) return NULL;
>     bool *cancellato = calloc(n, sizeof(bool));
>     for (int p = 2; p <= (n - 1) / p; p++)
>         if (!cancellato[p])
>             for (int m = p * p; m < n; m += p) cancellato[m] = true;
>     for (int i = 2; i < n; i++) if (!cancellato[i]) (*quanti)++;
>     int *primi = malloc(*quanti * sizeof(int));
>     for (int i = 2, k = 0; i < n; i++) if (!cancellato[i]) primi[k++] = i;
>     free(cancellato);
>     return primi;
> }
> ```
>
> Nel crivello si può partire a cancellare da $p^2$: i multipli più piccoli di $p$ hanno un fattore minore di $p$ e sono già stati cancellati.

## 1.11 $\sqrt 2$ non è razionale

> ❓ **📝 All'esame: 3 volte (27/3/24 A, 4/7/25 B, 21/7/26)**
>
> *Dimostrare che $\sqrt 2$ non è un numero razionale.* È una dimostrazione da sapere a memoria, parola per parola.

**Dimostrazione** (s. 83). Per assurdo esistano 2 numeri naturali $a$ e $b$ tali che $\sqrt 2=\frac ab$. Assumiamo che la frazione sia **ridotta**, ovvero $MCD(a,b)=1$. Allora almeno uno dei 2 numeri deve essere dispari.

1. Elevando al quadrato, $2b^2=a^2$. Quindi $a^2$ è pari, ed allora anche $a$ è pari (se $a=2j+1$, $a^2=4j^2+4j+1$ è dispari): $a=2k$.
2. Sostituendo, $2b^2=4k^2$, cioè $b^2=2k^2$. Allora anche $b$ è pari.

$a$ e $b$ entrambi pari contraddice $MCD(a,b)=1$. ∎

## 1.12 Criteri di divisibilità

(s. 73-80)

| Per | Criterio |
| --- | --- |
| 2, 5 | guardo l'ultima cifra |
| 3, 9 | somma delle cifre divisibile per 3, 9 |
| 11 | somma delle cifre di posto dispari meno somma di quelle di posto pari, divisibile per 11 |
| 7, 13, 17, 19, 23 | teorema qui sotto |

Per 11 (s. 78): $2805 \to (2+0)-(8+5)=-11$ ✓, $14894 \to (1+8+4)-(4+9)=0$ ✓. Sono sempre divisibili per 11 i numeri a coppie di cifre uguali (112233) e i palindromi con un numero pari di cifre.

> ❗ **Teorema (s. 74-77)**
>
> Un numero intero $n=10 \cdot q+r$ è divisibile per $p$ se e solo se $q+a \cdot r$ è divisibile per $p$, dati i seguenti valori combinati di $p$ e $a$

| $p$ | 7 | 13 | 17 | 19 | 23 | 11 |
| --- | --- | --- | --- | --- | --- | --- |
| $a$ | −2 | 4 | −5 | 2 | 7 | −1 |

> ❓ **📝 All'esame: il criterio del 7, 2 volte (27/3/24 C, 4/7/25 A)**
>
> *Dimostrare che un intero $n=10q+r$ è divisibile per 7 se e solo se $q-2r$ è divisibile per 7.* Servono **tutti e due i versi**.

**Dimostrazione per 7** ($n$ è divisibile per 7 se e solo se $q-2r$ è divisibile per 7).

($\Rightarrow$) Sia $n=7h$. Da $n=10q+r$ segue $7h=10q+r$. Sottraendo $21r$ da entrambi i membri:

$$
7h-21r=10q-20r \implies 7(h-3r)=10(q-2r).
$$

Il numero primo 7 divide il prodotto $10(q-2r)$ e non divide 10, allora divide $q-2r$.

($\Leftarrow$) Sia $q-2r=7k$, quindi $q=7k+2r$. Allora

$$
n=10q+r=10(7k+2r)+r=70k+21r=7(10k+3r). \qquad ∎
$$

Per gli altri primi è analoga: $a$ è l'inverso di 10 modulo $p$ ($10 \cdot 4=39+1$, $10 \cdot (-5)=-51+1$, $10 \cdot 2=19+1$, $10 \cdot 7=69+1$).

**Esempio** (s. 77), $96577=13 \cdot 17 \cdot 19 \cdot 23$:

- 13: $9657+28=9685 \to 968+20=988 \to 98+32=130 \to 13$ ✓
- 17: $9657-35=9622 \to 962-10=952 \to 95-10=85 \to 8-25=-17$ ✓
- 19: $9657+14=9671 \to 967+2=969 \to 96+18=114 \to 11+8=19$ ✓
- 23: $9657+49=9706 \to 970+42=1012 \to 101+14=115 \to 11+35=46$ ✓

### Radice numerica e proprietà del 9

> 📝 **Definizione: radice numerica (s. 79)**
>
> Dato $n \in \mathbb N$ la **radice numerica** di $n$, denotiamola con $\rho(n)$, è la somma delle sue cifre reiterata sino ad ottenere una sola cifra.

$\rho(198)=9$, $\rho(239)=5$, $\rho(1137)=3$. Per $n>0$: $9 \mid n \iff \rho(n)=9$; $\ 3 \mid n \iff \rho(n) \in \{3,6,9\}$.

> ❓ **📝 All'esame: 2 volte (19/2/21, 27/3/24 B)**
>
> Nel 2024 la dimostrazione del teorema qui sotto; nel 2021 a crocette la sua conseguenza $n \equiv \rho(n) \pmod 9$.

> ❗ **Teorema: divisibilità per 9 (s. 80)**
>
> Sia $n$ un numero naturale e sia $m$ la somma delle sue cifre. Allora $n-m$ è divisibile per 9.

**Dimostrazione** (s. 81). Sia $n=\sum_{i=0}^k a_i \cdot 10^i$, con $a_0,\dots,a_k$ le cifre, e $m=\sum_{i=0}^k a_i$. Sia $b_i$ il numero con $i$ cifre tutte uguali ad 1 ($b_0=0$), così che $10^i-1=9 \cdot b_i$. Allora

$$
n-m=\sum_{i=0}^k a_i \cdot 10^i-\sum_{i=0}^k a_i=\sum_{i=0}^k a_i(10^i-1)=\sum_{i=0}^k a_i \cdot 9 \cdot b_i=9\sum_{i=0}^k a_i \cdot b_i. \qquad ∎
$$

Es.: $640-10=630=9 \cdot 70$; $\ 199-19=180=9 \cdot 20$.

**Esempio completo: $525$** (s. 84). 3: $12$ ✓; 9: no; 5 ✓; 7: $52-10=42$ ✓; 11: $(5+5)-2=8$ no; 13: $52+20=72$ no; 17: $52-25=27$ no; 19: $52+10=62$ no; 23: $52+35=87$ no. Infatti $525=3 \cdot 5^2 \cdot 7$.

**Esercizi** (s. 85): applicare i criteri (2, 3, 5, 7, 9, 11, 13, 17, 19, 23) e verificare che i consecutivi sono coprimi: 119, 120 · 195, 196 · 231, 232 · 399, 400 · 437, 438 · 532, 533.

> ✅ **✏️ Soluzione**

| $n$ | Divisibile per |  | $n$ | Divisibile per |
| --- | --- | --- | --- | --- |
| 119 | 7, 17 |  | 120 | 2, 3, 5 |
| 195 | 3, 5, 13 |  | 196 | 2, 7 |
| 231 | 3, 7, 11 |  | 232 | 2 |
| 399 | 3, 7, 19 |  | 400 | 2, 5 |
| 437 | 19, 23 |  | 438 | 2, 3 |
| 532 | 2, 7, 19 |  | 533 | 13 |

Nessuna coppia ha divisori in comune, come garantisce P1. Esempi di calcolo: $119$ per 17, $11-5 \cdot 9=-34=-2 \cdot 17$ ✓; $437$ per 23, $43+7 \cdot 7=92=4 \cdot 23$ ✓.

---

# 2. Aritmetica modulare

## 2.1 Congruenze

Si considerano "equivalenti" gli interi che hanno lo stesso resto rispetto a un divisore fissato, come le ore sull'orologio.

> 📝 Definizione: congruenza modulo $m$ (s. 88)
>
> Fissiamo un intero relativo $m$. Nell'insieme $\mathbb Z$ definiamo una relazione, detta **congruenza modulo $m$**, in questo modo: un intero $a \in \mathbb Z$ è in relazione con $b \in \mathbb Z$ se $m \mid (a-b)$, ovvero $a-b$ è un multiplo di $m$. Equivalentemente, $a$ è in relazione con $b$ se $a \bmod m=b \bmod m$. Si scrive $a \equiv b \pmod m$ e si dice che $a$ è congruo $b$ modulo $m$.

**Equivalenza delle due condizioni** ($m \neq 0$).

- $a=q_1m+r$, $b=q_2m+r \implies a-b=(q_1-q_2)m$.
- $a-b=km$, $b=qm+r \implies a=(q+k)m+r$, e per l'unicità del resto $a \bmod m=r$. ∎

Esempi (s. 89-90): $12 \equiv 9 \pmod 3$, $-15 \equiv 9 \pmod 4$, $-7 \equiv 1 \pmod 4$, $7 \not\equiv 1 \pmod 4$. Sempre $a \equiv (a \bmod m) \pmod m$.

> ❗ La congruenza modulo $m$ è una relazione di equivalenza (s. 91)
>
> - **Riflessiva**: $a \equiv a \pmod m$, perché $0=a-a$ è multiplo di $m$.
> - **Simmetrica**: $a \equiv b \implies a-b=km \implies b-a=(-k)m \implies b \equiv a \pmod m$.
> - **Transitiva**: $a \equiv b$, $b \equiv c \implies a-b=hm$, $b-c=km \implies a-c=(h+k)m \implies a \equiv c \pmod m$.

La congruenza modulo $m$ coincide con quella modulo $-m$: ci si limita a $m \geq 0$.

## 2.2 Classi resto

> 📝 **Definizione (s. 94)**
>
> Dato un intero $m \geq 0$, indicheremo con $[a]_m$ la classe rappresentata dall'intero $a$ nella relazione di congruenza modulo $m$, cioè
>
> $$
> [a]_m=\{b \in \mathbb Z : a \equiv b \pmod m\}.
> $$

Modulo 2 le classi sono pari e dispari; modulo 1 una sola; modulo 0 infinite, ciascuna con un elemento. (s. 92-93)

> ❗ **Teorema (s. 94)**
>
> Fissato un intero $m>1$, le classi di equivalenza della relazione di congruenza modulo $m$ sono in numero di $m$ e sono esattamente: $[0]_m,[1]_m,[2]_m,\dots,[m-1]_m$. Si chiamano anche **classi resto modulo $m$**.

**Dimostrazione** (s. 94-95).

- *Sono solo queste*: sia $a \in \mathbb Z$, $a=qm+r$ con $0 \leq r<m$. Poiché $a-r=qm$, $a \equiv r \pmod m$ e $[a]_m=[r]_m$.
- *Sono distinte*: per assurdo $[x]_m=[y]_m$ con $0 \leq y<x \leq m-1$. Allora $x-y=km$, ma $0<x-y \leq m-1$ e non esistono multipli di $m$ tra 0 ed $m$. Contraddizione. ∎

(La slide scrive $x,y<m-1$: deve essere $\leq$.) Modulo 5 (s. 95-96): $[0]_5,[1]_5,[2]_5,[3]_5,[4]_5$; per esempio $[22]_5=[2]_5=\{\dots,-8,-3,2,7,12,\dots\}$.

> ❓ **📝 All'esame: 2 volte (20/2/25 C, 3/2/26 C)**
>
> *Dare la definizione formale di classe di congruenza.* Una risposta completa: la congruenza modulo $m$ (due interi sono in relazione se hanno lo stesso resto, cioè se $m$ divide la differenza) è una relazione di equivalenza su $\mathbb Z$; la classe di congruenza di $a$ è $[a]_m=\{b \in \mathbb Z : a \equiv b \pmod m\}$; per $m>1$ le classi sono esattamente $m$ e formano una partizione di $\mathbb Z$.

## 2.3 Invarianza rispetto a somma e prodotto

> ❗ **Teorema (s. 97)**
>
> Dato $m \in \mathbb N$ e dati $a,b \in \mathbb Z$ tali che $a \equiv b \pmod m$, allora comunque prendiamo $c,d \in \mathbb Z$ tali che $c \equiv d \pmod m$ abbiamo
>
> 1. $a+c \equiv b+d \pmod m$
> 2. $a \cdot c \equiv b \cdot d \pmod m$

**Dimostrazione.** Esistono $k_1,k_2 \in \mathbb Z$ tali che $a-b=k_1m$ e $c-d=k_2m$.

1. $(a+c)-(b+d)=(a-b)+(c-d)=(k_1+k_2)m$.
2. $ac-bd=(b+k_1m)(d+k_2m)-bd=bk_2m+dk_1m+k_1k_2m^2=(bk_2+dk_1+k_1k_2m)m$. ∎

**Conseguenze** (s. 99): ogni numero si può sostituire con il suo resto.

$$
(a+b) \bmod m=\big((a \bmod m)+(b \bmod m)\big) \bmod m \qquad (ab) \bmod m=\big((a \bmod m)(b \bmod m)\big) \bmod m
$$

$$
a^n \equiv (a \bmod m)^n \pmod m \qquad a^h b^k \equiv (a \bmod m)^h(b \bmod m)^k \pmod m
$$

**Esempi** (s. 100-101, 106)

- $13^2 \bmod 10=3^2 \bmod 10=9$
- $3^{10}=3^4 \cdot 3^3 \cdot 3^3 \equiv 4 \cdot 5 \cdot 5=100 \equiv 1 \pmod{11}$
- $2^{20}=(2^5)^4 \equiv (-1)^4=1 \pmod{11}$
- $41503=11^2 \cdot 7^3 \equiv 1^2 \cdot 2^3=8 \equiv 3 \pmod 5$
- con resti negativi, modulo 10: $9^{333} \equiv (-1)^{333} \equiv 9$; $\ 48^{10} \equiv (-2)^{10}=1024 \equiv 4$; $\ 11^{333} \equiv 1$

> ⚠️ **Due cose che non si possono fare**
>
> **Ridurre l'esponente modulo $m$.** $2^5=32 \equiv 2 \pmod 5$, ma riducendo l'esponente verrebbe $2^{5 \bmod 5}=2^0=1$. L'esponente si riduce modulo $\varphi(m)$, e solo se base e modulo sono coprimi (paragrafo 3.4).
>
> **Dividere** (s. 102). $2 \cdot 3 \equiv 2 \cdot 1 \pmod 4$, ma $3 \not\equiv 1 \pmod 4$. Si può semplificare un fattore $c$ solo se è coprimo con $m$: da $m \mid c(a-b)$ segue allora $m \mid (a-b)$, per P2.

## 2.4 Interi consecutivi

> ❗ **Teorema (s. 103)**
>
> Per ogni $m \in \mathbb N$, $m>1$, una qualunque sequenza di $m$ interi consecutivi contiene esattamente un intero divisibile per $m$.

**Dimostrazione** (s. 103-104). Siano $n,n+1,\dots,n+m-1$ e sia $n \in [i]_m$ con $0 \leq i \leq m-1$.

- Se $i=0$, $n$ è divisibile per $m$.
- Se $i>0$, $n+(m-i) \equiv i+(m-i)=m \equiv 0 \pmod m$, e $0<m-i<m$, quindi è nella sequenza.

È unico: la differenza tra due multipli di $m$ distinti è almeno $m$, mentre qui è al più $m-1$. ∎

**Conseguenze**: il prodotto di 3 consecutivi è divisibile per **6**; quello di 5 consecutivi per **60** (s. 104; in realtà anche per 120).

> ❓ **📝 All'esame: 2 volte (20/2/25 B, 3/2/26 B)**
>
> Domande di ragionamento su 5 interi consecutivi, risolte qui sotto.

**Esempio (3/2/2026 B): tra 5 interi consecutivi** i pari sono 2 o 3 (e i dispari 3 o 2); divisibili per 5 **esattamente 1** (teorema); divisibili per 7 **al più 1** (in $8,\dots,12$ nessuno).

**Esempio (20/2/2025 B): $n_1,\dots,n_5$ consecutivi, $n_1,n_5$ primi e gli altri no. Che cosa si può dire di $n_2,n_3,n_4$?**

- $n_1>3$: $n_1=2 \implies n_5=6$ non primo; $n_1=3 \implies n_3=5$ primo.
- *Per 2*: $n_1$ dispari $\implies n_2,n_4$ pari.
- *Per 3*: uno tra $n_1,n_2,n_3$ è multiplo di 3. Non $n_1$ (primo $>3$); non $n_2$, altrimenti $3 \mid n_2+3=n_5$. Quindi $3 \mid n_3$.
- *Per 5*: esattamente uno dei cinque, e non $n_1$ né $n_5$. Quindi uno tra $n_2,n_3,n_4$.

Es.: $7,8,9,10,11$ e $13,14,15,16,17$.

**Esercizi svolti** (s. 105)

- *Per ogni $n>1$, $6 \mid n^3-n$*: $n^3-n=n(n^2-1)=(n-1)n(n+1)$, tre consecutivi. ∎
- *Se $n>3$ e $n+2$ sono primi, $6 \mid n+1$*: tra $n,n+1,n+2$ uno è multiplo di 3 e almeno uno di 2; non sono $n$ né $n+2$, quindi $2 \mid n+1$ e $3 \mid n+1$, e per P3 $6 \mid n+1$. ∎

## 2.5 Inverso modulare

È l'analogo di $a^{-1}$ nei razionali: un intero che moltiplicato per $a$ dà 1 modulo $b$.

> ❗ **Teorema: esistenza dell'inverso modulare (s. 107)**
>
> Siano $a,b \in \mathbb N$ entrambi maggiori di zero. Allora, esiste un elemento $x \in \mathbb N$ tale che $a \cdot x \equiv 1 \pmod b$ se e solo se $a$ e $b$ sono coprimi. L'elemento $x$, denotato con $a^{-1} \bmod b$ o semplicemente $a^{-1}$, viene detto **inverso di $a$ modulo $b$**.

**Dimostrazione** (s. 108).

- *Coprimi $\implies$ esiste l'inverso.* Esistono $h,k$ tali che $ha+kb=1$. Quindi $ha=1-kb \equiv 1 \pmod b$ e $h=a^{-1}$ modulo $b$ (se $h<0$ si prende $h \bmod b$).
- *Esiste l'inverso $\implies$ coprimi.* Se $xa \equiv 1 \pmod b$ esiste $k$ tale che $xa-1=kb$, quindi $xa+(-k)b=1$, ovvero $MCD(a,b)=1$. ∎

Esempi: $5^{-1} \bmod 3=2$ ($10 \equiv 1$); $9^{-1} \bmod 7=4$ ($36 \equiv 1$); $9^{-1} \bmod 11=5$ ($45 \equiv 1$); $14^{-1} \bmod 6$ non esiste: i multipli di 14 hanno resti $2,4,0,2,4,0,\dots$ Il calcolo è nel paragrafo 3.5.

---

# 3. Funzione φ di Eulero

## 3.1 Definizione

> 📝 **Definizione (s. 110)**
>
> Sia $n$ un intero positivo, cioè $n>0$. Vogliamo contare quanti sono i numeri che precedono $n$ e che siano coprimi con $n$. Definiamo allora la funzione
>
> $$
> \varphi(n)=|\{x : x \in \mathbb N,\ 0<x \leq n \text{ e } MCD(n,x)=1\}|.
> $$

$\varphi(1)=1$, $\varphi(2)=1$, $\varphi(3)=2$, $\varphi(4)=2$, $\varphi(5)=4$, $\varphi(10)=4$ (1, 3, 7, 9).

## 3.2 Come si calcola

> ❓ **📝 All'esame: 8 volte, 7 appelli**
>
> - valori: $\varphi(671)$ (17/2/21), $\varphi(800)$ e $\varphi(900)$ (20/2/25 A), $\varphi(1025)$ (29/9/26), e come primo passo di un inverso $\varphi(35)$ e $\varphi(16)$ (31/1/25 B e C)
> - $\varphi(2n)=\varphi(n)$ se $n$ è dispari (4/12/24 B, 9/9/26)
> - *produrre la formula generale* (19/6/25 C)

**Caso 1: $n=p$ primo** (s. 111). Tutti i predecessori sono coprimi con $p$: $\ \varphi(p)=p-1$.

**Caso 2: $n=p^k$, $k \geq 2$** (s. 112). $x$ non è coprimo con $n$ se e solo se è multiplo di $p$. I multipli sono $p,2p,3p,\dots,p^{k-1}p$, cioè $p^{k-1}$:

$$
\varphi(p^k)=p^k-p^{k-1}
$$

**Caso 3: $n=p_1 \cdot p_2$ primi distinti** (s. 113). Ci sono $p_2$ multipli di $p_1$ e $p_1$ multipli di $p_2$, con $p_1p_2$ contato due volte:

$$
\varphi(n)=p_1p_2-(p_1+p_2-1)=(p_1-1)(p_2-1)
$$

**Teorema** (s. 114, non dimostrato nelle slide). Sia $n=h \cdot k$ dove $h$ e $k$ sono interi maggiori di zero e coprimi tra di loro. Allora $\varphi(n)=\varphi(h) \cdot \varphi(k)$.

> ❗ **Teorema: formula generale (s. 115)**
>
> Sia $n>1$, consideriamo la sua fattorizzazione $n=p_1^{k_1} \cdot p_2^{k_2} \cdots p_m^{k_m}$. Allora
>
> $$
> \varphi(n)=(p_1^{k_1}-p_1^{k_1-1}) \cdot (p_2^{k_2}-p_2^{k_2-1}) \cdots (p_m^{k_m}-p_m^{k_m-1}).
> $$

**Dimostrazione** (s. 115-116). Induzione sul numero $m$ di fattori primi.

- *Caso base* $m=1$: $n=p_1^{k_1}$, è il Caso 2.
- *Passo induttivo*: sia $n'=p_1^{k_1} \cdots p_{m-1}^{k_{m-1}}$, così $n=n' \cdot p_m^{k_m}$. $n'$ e $p_m^{k_m}$ sono coprimi, quindi $\varphi(n)=\varphi(n') \cdot \varphi(p_m^{k_m})$. Si conclude con l'ipotesi induttiva su $n'$ e il Caso 2 su $p_m^{k_m}$. ∎

**Esempi**

- $\varphi(42)=\varphi(2 \cdot 3 \cdot 7)=1 \cdot 2 \cdot 6=12$; $\ \varphi(220)=\varphi(2^2 \cdot 5 \cdot 11)=2 \cdot 4 \cdot 10=80$ (s. 116)
- $\varphi(671)=\varphi(11 \cdot 61)=10 \cdot 60=\mathbf{600}$ (17/2/21)
- $\varphi(800)=\varphi(2^5 \cdot 5^2)=16 \cdot 20=\mathbf{320}$; $\ \varphi(900)=\varphi(2^2 \cdot 3^2 \cdot 5^2)=2 \cdot 6 \cdot 20=\mathbf{240}$ (20/2/25 A)
- $\varphi(1025)=\varphi(5^2 \cdot 41)=20 \cdot 40=\mathbf{800}$ (29/9/26)
- attenzione: $\varphi(4)=2 \neq \varphi(2)\varphi(2)=1$, perché 2 e 2 non sono coprimi

**Esempio (4/12/2024 B, 9/9/2026): $n$ dispari $\implies \varphi(2n)=\varphi(n)$.** $MCD(2,n)=1 \implies \varphi(2n)=\varphi(2) \cdot \varphi(n)=1 \cdot \varphi(n)$. ∎ Con $n$ pari è falso: $\varphi(4)=2 \neq \varphi(2)=1$.

## 3.3 Teorema di Eulero

> ❗ **Teorema di Eulero (s. 117)**
>
> Siano $n,m>0$, se $MCD(n,m)=1$ allora $\ n^{\varphi(m)} \equiv 1 \pmod m$.

Es.: $12^4 \equiv 1 \pmod 5$; $\ 21^8 \equiv 1 \pmod{20}$, perché $\varphi(20)=8$. *(La dimostrazione non è mai uscita nei 38 compiti.)*

**Idea.** Sia $C_m=\{x : 0<x<m,\ MCD(x,m)=1\}$, con $|C_m|=\varphi(m)$. Moltiplicare gli elementi di $C_m$ per $n$ li riordina soltanto, quindi il loro prodotto non cambia, ma compare un fattore $n^{\varphi(m)}$. Es. $m=10$, $n=13$: $\{1,3,7,9\} \to \{3,9,1,7\}$.

**Lemma E1** (s. 118). Sia $m>1$. Allora (a) per ogni $x \in C_m$ esiste $y \in C_m$ tale che $x \cdot y \equiv 1 \pmod m$; (b) $C_m^{-1}=\{x^{-1} \bmod m : x \in C_m\}=C_m$.

**Dimostrazione** (s. 118-119).

- *(a)* $x$ è coprimo con $m$, quindi esiste $y'$ con $xy' \equiv 1 \pmod m$. Posto $y=y' \bmod m$, anche $xy \equiv 1 \pmod m$. Quindi $y<m$ ha un inverso, cioè $x$, dunque è coprimo con $m$: $y \in C_m$.
- *(b)* Per (a) $C_m^{-1} \subseteq C_m$. Elementi diversi hanno inversi diversi: se $xz \equiv yz \equiv 1$ con $x>y$, allora $m \mid z(x-y)$; $z$ e $m$ sono coprimi, quindi $m \mid (x-y)$, ma $0<x-y<m$: assurdo. Quindi $|C_m^{-1}|=|C_m|$ e $C_m^{-1}=C_m$. ∎

Es. (s. 120): in $C_{10}=\{1,3,7,9\}$ gli inversi sono $1,7,3,9$.

**Lemma E2** (s. 121). Siano $n,m>1$ tali che $MCD(n,m)=1$ e sia $C_{n,m}=\{(n \cdot x) \bmod m : x \in C_m\}$. Allora $C_{n,m}=C_m$.

**Dimostrazione.** ($\subseteq$) Per $x \in C_m$ esistono $n^{-1}$ e $x^{-1}$ modulo $m$, quindi $nx$ ha inverso $n^{-1}x^{-1}$. Allora $(nx) \bmod m$ è coprimo con $m$ e minore di $m$, cioè sta in $C_m$. ($\supseteq$) Dato $x \in C_m$, $y=(n^{-1}x) \bmod m \in C_m$ per lo stesso motivo, e $x=(ny) \bmod m \in C_{n,m}$. ∎

(Alla s. 122 con $m=12$, $n=13$ si legge $\{1,5,7,9\}$: l'ultimo è 11, $143=11 \cdot 12+11$.)

**Dimostrazione del Teorema di Eulero** (s. 123-125).

1. Per E1: $\displaystyle\prod_{x \in C_m} x \cdot \prod_{x \in C_m} x \equiv \prod_{x \in C_m} x \cdot x^{-1} \equiv 1 \pmod m$.
2. Per E2: $\displaystyle\prod_{x \in C_m} x \equiv \prod_{x \in C_m}(n \cdot x)=n^{\varphi(m)} \cdot \prod_{x \in C_m} x \pmod m$.
3. Moltiplicando entrambi i membri della 2 per $\prod_{x \in C_m} x$ e usando la 1: $\ 1 \equiv n^{\varphi(m)} \pmod m$. ∎

## 3.4 Conseguenze: le potenze modulo $n$

> ❗ **Piccolo teorema di Fermat (s. 127)**
>
> Se $p$ è primo e $MCD(a,p)=1$, ovvero $a$ non è un multiplo di $p$, allora $\ a^{p-1} \equiv 1 \pmod p$.

È Eulero con $\varphi(p)=p-1$. Es.: $12^4 \equiv 1 \pmod 5$, $40^{16} \equiv 1 \pmod{17}$. (Da non confondere con l'*Ultimo* Teorema di Fermat, $a^n+b^n=c^n$, dimostrato da Wiles: s. 126.)

> ❗ **Teorema (s. 128)**
>
> Se $MCD(a,n)=1$, allora per ogni $x>0$ $\ \ a^x \equiv a^{x \bmod \varphi(n)} \pmod n$.

**Dimostrazione.** Sia $x=q \cdot \varphi(n)+x \bmod \varphi(n)$. Allora, per il teorema di Eulero,

$$
a^x=(a^{\varphi(n)})^q \cdot a^{x \bmod \varphi(n)} \equiv 1^q \cdot a^{x \bmod \varphi(n)} \pmod n. \qquad ∎
$$

> ❓ **📝 All'esame: 14 volte, 10 appelli**
>
> *Calcolare $a^x \bmod n$.* Il modulo è quasi sempre un primo piccolo (7, 11, 13, 17, 19, 23), qualche volta 5, 15 o 32. Nelle ultime tornate: 4/7/25 in tutte e tre le versioni, 3/2/26 A, 24/2/26 A e B.

**Procedimento**: (1) riduci la base modulo $n$; (2) controlla che base e modulo siano coprimi; (3) riduci l'esponente modulo $\varphi(n)$; (4) calcola riducendo a ogni passo.

1. **$15^{15} \bmod 13$ (24/2/2026 A).** $15 \equiv 2$, $\varphi(13)=12$, $15 \bmod 12=3$: $\ 2^3=\mathbf 8$.
2. **$21^{50} \bmod 19$ (27/3/2024 A).** $21 \equiv 2$, $\varphi(19)=18$, $50 \bmod 18=14$: $\ 2^{14}=(2^7)^2=128^2 \equiv (-5)^2=25 \equiv \mathbf 6$.
3. **$18^{30} \bmod 13$ (29/6/2022 A).** $18 \equiv 5$, $30 \bmod 12=6$: $\ 5^6=(5^2)^3=25^3 \equiv (-1)^3 \equiv \mathbf{12}$.
4. **$17^{13} \bmod 15$ (24/2/2026 B)**, modulo non primo. $17 \equiv 2$, $\varphi(15)=2 \cdot 4=8$, $13 \bmod 8=5$: $\ 2^5=32 \equiv \mathbf 2$.
5. **$31^{29} \bmod 23$ (4/7/2025 A).** $31 \equiv 8$, $29 \bmod 22=7$: $\ 8^7=(2^7)^3 \equiv 13^3=169 \cdot 13 \equiv 8 \cdot 13=104 \equiv \mathbf{12}$.
6. **$31^{33} \bmod 32$ (17/2/2021).** $31 \equiv -1$: $\ (-1)^{33}=-1 \equiv \mathbf{31}$.
7. **$17^{18} \cdot 19^{18} \bmod 5$ (19/2/2021).** $\varphi(5)=4$, $18 \bmod 4=2$: $\ 2^2 \cdot (-1)^2=\mathbf 4$.

Dalla s. 129: $12^{50} \equiv 2^2=4 \pmod 5$; $\ 3^{100} \cdot 7^{200} \equiv 3^0 \cdot 7^0=1 \pmod{10}$.

**Se non sono coprimi non vale**: $6^{10} \bmod 8=0$ (già $6^3=216=27 \cdot 8$), mentre riducendo l'esponente verrebbe $6^2 \bmod 8=4$.

> ✅ **✏️ Le altre potenze uscite, per esercitarsi**

| Compito | Potenza | Riduzione | Risultato |
| --- | --- | --- | --- |
| 4/12/24 B | $13^{12} \bmod 11$ | $2^{2}$ | **4** |
| 20/2/25 A | $19^{19} \bmod 17$ | $2^{3}$ | **8** |
| 19/6/25 A | $30^{20} \bmod 7$ | $2^{2}$ | **4** |
| 19/6/25 C | $30^{11} \bmod 19$ | $11^{11}$, con $11^2 \equiv 7$, $11^4 \equiv 49 \equiv 11$, $11^8 \equiv 7$; $11^{11}=11^8 \cdot 11^2 \cdot 11 \equiv 49 \cdot 11 \equiv 121$ | **7** |
| 4/7/25 B | $29^{23} \bmod 19$ | $10^5$, con $10^2 \equiv 5$: $25 \cdot 10 \equiv 60$ | **3** |
| 4/7/25 C | $23^{19} \bmod 17$ | $6^3$, con $36 \equiv 2$ | **12** |
| 3/2/26 A | $11^{11} \bmod 13$ | $(-2)^{11}=-2^6 \cdot 2^5 \equiv 1 \cdot 32$ (perché $2^6 \equiv -1$) | **6** |

## 3.5 Calcolo dell'inverso modulare

> ❗ **Formula per l'inverso (s. 130)**
>
> Se $n$ ed $m$ sono coprimi, dal teorema di Eulero $n \cdot n^{\varphi(m)-1} \equiv 1 \pmod m$. Quindi l'inverso di $n$ modulo $m$, compreso tra $0$ e $m-1$, è
>
> $$
> (n \bmod m)^{\varphi(m)-1} \bmod m.
> $$

> ❓ **📝 All'esame: 23 volte, 16 appelli. È la domanda più frequente del corso**
>
> *Calcolare, se esiste, l'inverso modulare di $a$ mod $b$.* Le parole **"se esiste"** sono parte della domanda: la risposta comincia giustificando che i due numeri sono coprimi. Due varianti: il 26/9/24 uno dei due inversi richiesti non esisteva, e il 29/4/26 si chiedeva se $11^{-1} \bmod 13=13^{-1} \bmod 11$.

**Risposta completa**: (1) giustifica che sono coprimi; (2) riduci la base; (3) calcola l'inverso; (4) **verifica** moltiplicando. Per il passo 3:

- **Eulero**, il metodo delle slide: usatelo sempre nella risposta scritta;
- **a occhio**, per trovare o controllare il risultato ($9 \cdot 4=36 \equiv 1 \pmod{35}$);
- **Euclide a ritroso**, comodo se il modulo è grande: $h \cdot n+k \cdot m=1 \implies n^{-1}=h \bmod m$.

**1. 238 modulo 9 (27/3/2024 B).** $2+3+8=13$ non è multiplo di 3 $\implies$ coprimi. $238 \equiv 4$, $\varphi(9)=6$.

$$
4^5=4^3 \cdot 4^2=64 \cdot 16 \equiv 1 \cdot 7=\mathbf 7 \qquad \text{verifica: } 4 \cdot 7=28=3 \cdot 9+1
$$

**2. 101 modulo 16 (31/1/2025 C).** 101 è dispari $\implies$ coprimi. $101 \equiv 5$, $\varphi(16)=8$.

$$
5^7=5^4 \cdot 5^3 \equiv 9^2 \cdot 125 \equiv 1 \cdot 13=\mathbf{13} \qquad \text{verifica: } 5 \cdot 13=65=4 \cdot 16+1
$$

**3. 100 modulo 13 (19/6/2025 B).** 13 primo, $13 \nmid 100$. $100 \equiv 9$, $\varphi(13)=12$.

$$
9^{11}=3^{22}=(3^3)^7 \cdot 3 \equiv 1^7 \cdot 3=\mathbf 3 \qquad \text{verifica: } 9 \cdot 3=27=2 \cdot 13+1
$$

**4. 117 modulo 11 e modulo 13 (26/9/2024).** $117=9 \cdot 13$: modulo 13 **non esiste**. Modulo 11: $117 \equiv 7$, $\varphi(11)=10$.

$$
7^9=7^8 \cdot 7,\quad 7^2 \equiv 5,\ 7^4 \equiv 3,\ 7^8 \equiv 9 \implies 63 \equiv \mathbf 8 \qquad \text{verifica: } 7 \cdot 8=56=5 \cdot 11+1
$$

**5. 11 modulo 39 (20/2/2025 B), con Euclide.** $39=3 \cdot 11+6$, $11=6+5$, $6=5+1$.

$$
1=6-5=2 \cdot 6-11=2 \cdot 39-7 \cdot 11 \implies -7 \equiv \mathbf{32} \qquad \text{verifica: } 11 \cdot 32=352=9 \cdot 39+1
$$

**6. 17 modulo 21 (16/4/2025).** $17 \equiv -4$ e $(-4) \cdot 5=-20 \equiv 1$: $\ \mathbf 5$. Verifica: $85=4 \cdot 21+1$.

**7. $11^{-1} \bmod 13=13^{-1} \bmod 11$? (29/4/2026).** $11 \cdot 6=66=5 \cdot 13+1$ e $13 \cdot 6=78=7 \cdot 11+1$: sono entrambi 6, **sì**.

> ✅ **✏️ Gli altri inversi usciti, per esercitarsi**

| Compito | Inverso di | Base ridotta | $\varphi$ | Risultato | Verifica |
| --- | --- | --- | --- | --- | --- |
| 19/2/21 | 5 mod 21 | 5 | 12 | **17** | $85=4 \cdot 21+1$ |
| 29/6/22 B | 250 mod 11 | 8 | 10 | **7** | $56=5 \cdot 11+1$ |
| 20/2/24 A | 41 mod 16 | 9 | 8 | **9** | $81=5 \cdot 16+1$ |
| 20/2/24 B | 35 mod 9 | $8 \equiv -1$ | 6 | **8** | $64=7 \cdot 9+1$ |
| 20/2/24 C | 25 mod 17 | 8 | 16 | **15** | $120=7 \cdot 17+1$ |
| 27/3/24 C | 127 mod 13 | 10 | 12 | **4** | $40=3 \cdot 13+1$ |
| 12/9/24 | 70 mod 11 | 4 | 10 | **3** | $12=11+1$ |
| 4/12/24 A | 211 mod 11 | 2 | 10 | **6** | $12=11+1$ |
| 31/1/25 B | 9 mod 35 | 9 | 24 | **4** | $36=35+1$ |
| 20/2/25 C | 42 mod 13 | 3 | 12 | **9** | $27=2 \cdot 13+1$ |
| 3/2/26 B | 39 mod 11 | 6 | 10 | **2** | $12=11+1$ |
| 3/2/26 C | 45 mod 13 | 6 | 12 | **11** | $66=5 \cdot 13+1$ |
| 3/2/26 D | 50 mod 11 | 6 | 10 | **2** | $12=11+1$ |
| 30/3/26 | 23 mod 13 | 10 | 12 | **4** | $40=3 \cdot 13+1$ |
| 9/9/26 | 11 mod 14 | $11 \equiv -3$ | 6 | **9** | $99=7 \cdot 14+1$ |
| 29/9/26 | 21 mod 13 | 8 | 12 | **5** | $40=3 \cdot 13+1$ |

**Esempi delle slide** (s. 131-132)

- 11 modulo 7: $4^5=(4^2)^2 \cdot 4 \equiv 2^2 \cdot 4=16 \equiv 2$
- 30 modulo 11: $8^9=(8^2)^4 \cdot 8 \equiv 9^4 \cdot 8 \equiv 4^2 \cdot 8 \equiv 5 \cdot 8 \equiv 7$
- 45 modulo 16: $13^7=(13^2)^3 \cdot 13 \equiv 9^3 \cdot 13=81 \cdot 117 \equiv 117 \equiv 5$
- 70 modulo 9: $7^5=49^2 \cdot 7 \equiv 4^2 \cdot 7 \equiv 49 \equiv 4$

**Esercizi** (s. 133): inverso di 49 mod 23 · 51 mod 16 · 63 mod 10 · 72 mod 5 · 83 mod 10 · 97 mod 11 · 100 mod 23.\
**Esercizi** (s. 134, risultati dati dalla slide): $9^{100} \bmod 8=1$ · $15^{80} \bmod 16=1$ · $13^{40} \bmod 19=4$ · $11^{57} \bmod 23=17$ · $7^{50} \bmod 11=1$ · $40^{60} \cdot 60^{40} \bmod 31=1$ · $29^{101} \bmod 31=29$.

> ✅ **✏️ Soluzione**
>
> **Inversi.** $49 \equiv 3 \pmod{23}$: **8** ($24$). $51 \equiv 3 \pmod{16}$: **11** ($33$). $63 \equiv 3 \pmod{10}$: **7** ($21$). $72 \equiv 2 \pmod 5$: **3** ($6$). $83 \equiv 3 \pmod{10}$: **7**. $97 \equiv 9 \pmod{11}$: **5** ($45$). $100 \equiv 8 \pmod{23}$: **3** ($24$).
>
> **Potenze.**
>
> 1. $9 \equiv 1 \pmod 8$, quindi $1^{100}=1$.
> 2. $15 \equiv -1 \pmod{16}$, quindi $(-1)^{80}=1$.
> 3. $\varphi(19)=18$, $40 \bmod 18=4$. $13 \equiv -6$, $(-6)^2=36 \equiv -2$, $(-2)^2=4$.
> 4. $\varphi(23)=22$, $57 \bmod 22=13$. $11^2=121 \equiv 6$; $11^4 \equiv 36 \equiv 13$; $11^8 \equiv 169 \equiv 8$. $11^{13}=11^8 \cdot 11^4 \cdot 11 \equiv 8 \cdot 13 \cdot 11 \equiv 12 \cdot 11=132 \equiv 17$.
> 5. $\varphi(11)=10$, $50 \bmod 10=0$, quindi $7^0=1$.
> 6. $\varphi(31)=30$. $40^{60} \equiv 40^0=1$. $60 \equiv -2$ e $40 \bmod 30=10$: $(-2)^{10}=1024=33 \cdot 31+1 \equiv 1$.
> 7. $101 \bmod 30=11$ e $29 \equiv -2$: $(-2)^{11}=-2 \cdot 1024 \equiv -2 \equiv 29$.

---

# 4. Applicazioni dell'aritmetica modulare

*(Mai chieste nei 38 compiti.)*

## 4.1 La prova del 9

> ❗ **Teoremi (s. 136-137)**
>
> Dato $n \in \mathbb N$, $\ n \equiv \rho(n) \pmod 9$. Dati $n,m \in \mathbb N$:
>
> $$
> \rho(n \cdot m)=\rho(\rho(n) \cdot \rho(m)) \qquad \rho(n+m)=\rho(\rho(n)+\rho(m))
> $$

**Dimostrazione della prima** (s. 138). Se $m$ è la somma delle cifre di $n$, $n-m=9k$, quindi $n \equiv m \pmod 9$. Reiterando fino ad avere una sola cifra, $n \equiv \rho(n) \pmod 9$. ∎

**Regola**: se i due valori sono diversi il risultato è **errato**; se sono uguali **può** essere corretto. Per $123 \cdot 347$: $\rho(6 \cdot 5)=3$. $42671$ ha $\rho=2$: errato. $42681$ ha $\rho=3$: è quello giusto. Anche $42771$ ha $\rho=3$, ma è sbagliato (errore 90, multiplo di 9). La radice numerica si ripete con periodo 9. (s. 139)

## 4.2 Codici ISBN

- **ISBN-10** (s. 140), cifre $a_{10},\dots,a_1$ (X = 10): $\ \sum_{i=1}^{10} i \cdot a_i \equiv 0 \pmod{11}$. $2468864212$ dà $264=24 \cdot 11$ ✓; $2468864211$ dà 263 ✗.
- **ISBN-13** (s. 141): $\ a_1+3a_2+a_3+3a_4+\dots+3a_{12}+a_{13} \equiv 0 \pmod{10}$. $2468864211129$ dà 100 ✓; $2468864211128$ dà 99 ✗.

## 4.3 Carte di credito: formula di Luhn

Cifre $a_1b_1a_2b_2 \dots a_8b_8$ (s. 142). Il numero è formalmente corretto se

$$
S=\sum_{i=1}^8 \rho(2a_i)+\sum_{i=1}^8 b_i \equiv 0 \pmod{10}.
$$

`1234-5678-8765-4321` (s. 143): $36+36=72$ ✗. `1111-1212-1212-1212`: $16+14=30$ ✓.

## 4.4 Cifrari

**Cesare**: ogni lettera avanza di 3 posti; **ROT-13**: di 13, e cifrare e decifrare coincidono ($13+13 \equiv 0 \pmod{26}$). (s. 144-145) Con $a=0,\dots,z=25$ e chiave $0<k<26$ (s. 146):

$$
f(m_i)=(m_i+k) \bmod 26 \qquad g(m_i)=(m_i-k) \bmod 26
$$

("ce la faremo" con Cesare diventa **fhodiduhpr**, non "fhldiduhpr". Sono cifrari a **sostituzione**, s. 145, non a trasposizione come scrive la s. 146.)

## 4.5 Hashing

Targhe possibili $26^4 \cdot 10^3 \approx 456$ milioni, auto circa 50 milioni. (s. 147) **Funzione di hashing**: $h(a)=a \bmod n$ dà la posizione in una tabella di $n$ posti. Se due valori hanno la stessa posizione si ha una **collisione**.

---

# 5. Teoria dei numeri e problemi aperti

Le sequenze numeriche sono catalogate nell'enciclopedia OEIS. (s. 148-149)

## 5.1 Primi di Mersenne

Sono i primi della forma $M_p=2^p-1$: $3,7,31,127,8191$ per $p=2,3,5,7,13$. (s. 150)

**Se $2^n-1$ è primo allora $n$ è primo** (s. 151). **Dimostrazione** (contrapposta). Sia $n=hk$ con $h,k \geq 2$. Allora

$$
2^{hk}-1=(2^h-1)(1+2^h+2^{2h}+\dots+2^{h(k-1)}),
$$

con entrambi i fattori $>1$: $2^n-1$ non è primo. ∎ Il viceversa è falso: $2^{11}-1=2047=23 \cdot 89$.

Non si sa se siano infiniti. Le slide (s. 151, 154) ne contano 51, il più grande $2^{82589933}-1$ (nel 2024 è stato annunciato il 52°, $2^{136279841}-1$).

## 5.2 Numeri perfetti

> ❓ **📝 All'esame: 3 volte (17/2/21, 19/6/25 B, 30/3/26)**
>
> Due volte *definizione ed esempio*; nel 2021, a crocette, riconoscere un numero perfetto tra $255 \cdot 128$, $127 \cdot 64$ e $63 \cdot 32$.

> 📝 **Definizione (s. 153)**
>
> Un numero $n \in \mathbb N$ si dice **perfetto** se $\sigma(n)=2n$, ovvero, visto che $n$ è un divisore di se stesso, se il numero $n$ è uguale alla somma di tutti i suoi divisori propri. ($\sigma(n)$ è la somma di tutti i divisori positivi di $n$, s. 152.)

$6=1+2+3$, $\ 28=1+2+4+7+14$, $\ 496$. Nessun primo è perfetto: $\sigma(p)=p+1$.

> ❗ **Euclide ed Eulero (s. 153)**
>
> - **Euclide**: se $2^n-1$ è un numero primo, allora $2^{n-1} \cdot (2^n-1)$ è perfetto.
> - **Eulero**: tutti i numeri perfetti pari devono essere di tale forma.

*Euclide, dimostrazione* (non nelle slide): se $p=2^n-1$ è primo, $\sigma(2^{n-1}p)=(1+2+\dots+2^{n-1})(1+p)=(2^n-1) \cdot 2^n=2 \cdot 2^{n-1}p$. ∎

**Esempio (17/2/2021).** $127 \cdot 64=(2^7-1) \cdot 2^6$, 127 primo: **perfetto**. $255 \cdot 128=(2^8-1) \cdot 2^7$ con $5 \mid 255$, e $63 \cdot 32=(2^6-1) \cdot 2^5$ con $3 \mid 63$: no.

I perfetti pari terminano con 6 o 8 (s. 155). Problemi aperti: sono infiniti? ne esistono di dispari?

## 5.3 Primi gemelli

Due primi sono **gemelli** se differiscono di 2: $(3,5),(5,7),(11,13),(17,19)$. Il numero in mezzo è il **separatore** e, se $p_1>3$, è multiplo di 6 (paragrafo 2.4). Primi consecutivi a distanza 4: **cugini**. (s. 156-157) Non si sa se i gemelli siano infiniti. **Congettura di de Polignac**: per ogni $k \geq 1$ esistono infinite coppie di primi consecutivi a distanza $2k$.

## 5.4 Congettura di Goldbach

> ❓ **📝 All'esame: 1 volta (29/6/22 B,** ***enunciare la congettura*****)**
>
> **Congettura di Goldbach** (s. 158): ogni numero pari maggiore di 4 può essere scritto come somma di due numeri primi (dispari).

$10=3+7=5+5$, $\ 16=3+13=5+11$.

- **Forma equivalente** (s. 159): per ogni $x \geq 2$ esiste $d \geq 0$ tale che $x-d$ e $x+d$ sono entrambi primi (infatti $2x=(x-d)+(x+d)$).
- **Interprimi** (s. 160): punti medi di due primi dispari consecutivi, $4,6,9,12,15,18,21,\dots$ La soddisfano per costruzione.
- È verificata fino a circa $10^{17}$. Le coppie di primi fino a $n$ sono circa $\frac 12 \cdot \frac n{\ln n}(\frac n{\ln n}+1)$, molte più di $n$ (s. 161): è plausibilità, non dimostrazione.
- **Distanza di Goldbach** $d(n)$ (s. 162-164): minimo $d$ tale che $n-d$ e $n+d$ sono primi. $d(2)=0$, $d(4)=1$, $d(8)=3$, $d(9)=2$. $G_k$ = interi con distanza $k$: $G_0$ i primi, $G_1$ i separatori dei gemelli. Se $n$ non è primo, $MCD(n,d(n))=1$: un divisore comune $h>1$ dividerebbe i due primi diversi $n \pm d(n)$.

---

# 6. Caso studio: la congettura di Collatz

> ❓ **📝 All'esame: 2 volte (17/2/21, 19/6/25 A)**
>
> *Scrivere la traiettoria*: di 9 (quale numero non vi compare?) e di 11.

Dato un intero $x \geq 1$ (s. 165-166):

$$
f(n)=\begin{cases} 1 & n=1 \\ n/2 & n \text{ pari} \\ 3n+1 & n \text{ dispari},\ n>1 \end{cases}
$$

```javascript
Leggi un intero x ≥ 1
while (x > 1) do
    if x mod 2 == 0  x = x/2;
    else             x = 3*x + 1;
end_while
```

**Congettura** ($3x+1$): da qualunque $x$ si arriva a 1. La sequenza generata è la **traiettoria** di $x$ (s. 167).

- da 11: $11,34,17,52,26,13,40,20,10,5,16,8,4,2,1$
- da 9: $9,28,14,7,22,11$ e poi come sopra

$c(n)$ conta le **iterazioni**: $0,1,7,2,5,8,16,\dots$ (La slide dice "elementi della traiettoria", che sono uno in più: $3,10,5,16,8,4,2,1$ ha 8 elementi e $c(3)=7$.)

- Da 27 si sale fino a 9232. Dopo un dispari viene un pari, quindi si possono fondere due passi: $x \to \frac{3x+1}2$. (s. 168-171)
- La congettura equivale a raggiungere sempre una **potenza di 2**. Di solito è 16, ma non sempre: $21 \to 64$, $85 \to 256$. (s. 172)
- **Se $h$ è pari allora $2^h \equiv 1 \pmod 3$** (s. 173). *Dim.*: $2 \equiv -1 \pmod 3 \implies 2^h \equiv (-1)^h=1$. ∎ Quindi $2^h=3k+1$ con $k$ dispari, e da $k$ si va subito in $2^h$: $h=6 \to k=21$, $h=8 \to k=85$.

La congettura è del 1937 ed è verificata per $n<10^{18}$. (s. 174)

---

Prossima parte: SD3 - Combinatoria e Probabilità
