---
title: "Strutture Discrete"
---

**Stato:** Non iniziato · **Esame:** 2026-12-18 · [Originale su Notion](https://app.notion.com/p/3b1479f394d480859d70c43855225a57)

> 📚 **Parti:** [[SD1 - Logica, Insiemi e Relazioni]] · [[SD2 - Teoria dei Numeri]] · [[SD3 - Combinatoria e Probabilità]] · [[SD4 - Grafi e Alberi]]

[[Strutture Discrete/immagini/Riassunto.pdf|Riassunto.pdf]]

[[Strutture Discrete/immagini/Guida_Esercizi.pdf|Guida_Esercizi.pdf]]

# Parte I

## Logica Proposizionale

### Forme Normali

CNF $\to$ Congiunzione di disgiunzioni

$$
(a\vee b)\wedge(b\vee q)\wedge(q\vee p)
$$

in questo caso abbiamo una formula proposizionale scritta in CNF.

DNF $\to$ Disgiunzione di congiunzioni

$$
(a\wedge b)\vee(b\wedge q)\vee(q\wedge p)
$$

in questo caso abbiamo una formula proposizionale scritta in DNF.

> 💡 **Algoritmo di Trasformazione**
>
> 1. Eliminare $p\iff q$ con $(p\implies q)\wedge (q \implies p)$
> 2. Eliminare $p\implies q$ con $\neg p\vee q$
> 3. Usare de Morgan per spostare la negazione sulle variabili

## Insiemi

### Operazioni Tra Insiemi

- Unione $A\cup B=\{x:x\in A\vee x\in B\}$
- Intersezione $A\cap B=\{x:x\in A \wedge x\in B\}$
- Differenza: $A\setminus B=\{x:x\in A\wedge x\not\in B\}$
- Complemento: dato $A\subseteq U$ "Insieme universo", $A^{c}=U\setminus A$
- Differenza Simmetrica: $A\triangle B=(A\setminus B)\cup(B\setminus A)$

#### Cardinalità

- $|A\cup B|=|A|+|B|-|A\cap B|$
- $|A\setminus B|=|A|-|A\cap B|$
- $|A^{c}|=|U|-|A|$
- $|A\triangle B|=|A|+|B|-2|A\cap B|$

### Insieme delle Parti

Dato un insieme $T$, consideriamo un insieme i cui elementi sono tutte le parti o sottoinsiemi di $T$.\
Questo insieme sara' detto insieme delle parti $T$, e si indica con $pow(T)$.

$$
T=\{1,2,3\}
$$

$$
pow(T)=\{\emptyset, (1),(2),(3),(1,2),(1,3),(2,3),(1,2,3)\}
$$

$|T|=n$ e quindi $|pow(T)|=2^{n}$

### Chiusura di un Insieme

Sia dato un insieme $U$ ed un operazione definita su uno o piu' elementi di $U$.\
Se l'operazione puo' essere definita o completata all'interno di $U$ allora diciamo che $U$ e' chiuso rispetto a tale operazione.

> 📝 **Chiusura di** $\mathbb N$
>
> - e' chiuso rispetto alla somma
> - non e' chiuso rispetto alla sottrazione

## Paradosso di Russell

Costruiamo un insieme $S$ con le seguenti proprieta':

$$
S=\{A:A\text{ e' un insieme}\mid A\not\in A\}
$$

Se ci poniamo la domanda

$$
S\in S?=\begin{cases}S\in S\implies S\not\in S\\ S\not\in S\implies S\in S\end{cases}
$$

quindi arriviamo ad una contraddizione.

### Come si evita il Paradosso

Si impone che l'insieme abbia un ulteriore proprieta':

$$
S=\{A:A\subseteq U, A\not\in A\}
$$

quindi evitiamo il paradosso imponendo $S\not\subseteq U$.

## Relazioni e Funzioni

### Relazioni Binarie

> 📘 **Definizione**\
Sia $U$ un insieme non vuoto. Con il termine relazione (binaria) indichiamo un predicato in 2 variabili definito sugli elementi di $U\times U$, ovvero un insieme $R\subseteq U\times U$.\
L'insieme $\{(x,y):(x,y)\in U\times U\wedge R(x,y)\}$ viene detto grafico della relazione.

Scriviamo indifferentemente $R(x,y)$ oppure $(x,y)\in R$.

> 📝 **Esempio**
>
> $<$ su $\{1,2,3\}$ sarebbe $\{(1,2),(1,3),(2,3)\}$\
> $>$ su $\{1,2,3\}$ sarebbe $\{(3,1),(3,2),(2,1)\}$

### Funzioni

> 📘 **Definizione**\
Una relazione $f$ definita su $A\times B$ si dice funzione di $A$ (dominio) in $B$ (codominio), se per ogni $x\in A$ esiste uno ed uno solo $y\in B$ tale che $(x,y)\in f$. Tale $y$ si indica con $f(x)$.\
Dato $X\subseteq A$ si dice immagine di $X:f(X)=\{y:y\in B\wedge(\exists x\in X)\mid f(x)=y\}$

- Applicazione Identica $I_{A}:A\to A \ \ \ f(x)=x$
- Proiezioni canoniche: $A\times B\to A,f(x,y)=x$ o $A\times B\to B, f(x,y)=y$
- Funzione costante: $\forall x,y\in A, f(x)=f(y)$

> 📘 **Definizione**\
> Data un applicazione $f:A\to B$
>
> - Se l'immagine $f(A)=B$ allora la funzione si dice suriettiva
> - Se porta punti distinti su punti distinti allora si dice iniettiva. $\forall x,y\in A$, se $x\neq y$ allora $f(x)\neq f(y)$
> - si dice biettiva se e' sia iniettiva che suriettiva

### Relazioni di equivalenza

> 📘 **Definizione**\
> Sia dato un insieme $U$. Diremo che una relazione $R(x,y)$ definita in $U\times U$ e':
>
> - **Riflessiva**: se $\forall x\in U$ risulta vero $R(x,x)$
> - **Simmetrica**: se $\forall x,y\in U$ se $R(x,y)$ e' vero allora anche $R(y,x)$ e' vero
> - **Transitiva**: se $\forall x,y,z\in U$ se $R(x,y)$ e $R(y,z)$ sono vere, allora $R(x,z)$ e' vero.
> - **Antisimmetrica**: Se valgono $R(x,y)$ e $R(y,x)$ solo se $x=y$

### Classi di Equivalenza

Data una relazione di equivalenza in $U$ e preso un $x\in U$, indichiamo con $[x]$ l'insieme di tutti gli elementi di $U$ equivalenti a $x$, ovvero $[x]=\{y\in U:x \approx y\}$

> 📌 Prendiamo l'insieme dei numeri interi $A=\mathbb{Z}$ e definiamo la relazione:

$$
x\approx y\iff(x-y) \text{ è un multiplo di } 3
$$

**Passo 1 — Verifichiamo che sia una relazione di equivalenza:**

- *Riflessiva:* per ogni $x\in \mathbb{Z}, x-x=0=3\cdot 0$, che è multiplo di 3.
- *Simmetrica:* se $x-y=3k$ con $k\in \mathbb{Z}$, allora $y-x=3(-k)$, ancora multiplo di 3
- *Transitiva:* se $x-y=3k_{1}$ e $y-z=3k_{2}$, sommandole membro a membro ottieni $(x-y)+(y-z)=x-z=3(k_{1}+k_{2})$, multiplo di 3

**Passo 2 — Costruiamo le classi di equivalenza:** Dividere per 3 può dare solo resto 0, 1 o 2. Otteniamo quindi esattamente 3 classi:

- **Classe del resto 0:**

$$
[0]=\{\dots,-6,-3,0,3,6,\dots\}=\{3k\mid k\in \mathbb{Z}\}
$$

Qui $[-3]=[0]=[6]$: scegliere 0 o 6 come rappresentante non cambia l'insieme.

- **Classe del resto 1:**

$$
[1]=\{\dots,-5,-2,1,4,7,\dots\}=\{3k+1\mid k\in \mathbb{Z}\}
$$

- **Classe del resto 2:**

$$
[2]=\{\dots,-4,-1,2,5,8,\dots\}=\{3k+2\mid k\in \mathbb{Z}\}
$$

### Insieme Quoziente

Una relazione di equivalenza $R$ individua una partizione $\mathcal{F}$ su $U$ (la famiglia di tutte le classi di equivalenza) che viene detto Insieme quoziente di $U$ rispetto alla relazione $R$ e viene indicata con il simbolo $U/R$

> 📝 **Esempio**\
Usiamo l'esempio di prima, avendo definito le tre classi di resto $[0],[1],[2]$, l'insieme quoziente sara' $\mathbb{Z}/R=\{[0],[1],[2]\}$

#### Teorema

> ℹ️ **Enunciato**\
Due classi di equivalenza o sono disgiunte o coincidono

**Dimostrazione**\
Siano $[x]$ e $[z]$ due classi di equivalenza e supponiamo che esse abbiano un elemento $w$ in comune: allora abbiamo che $w\approx x$ e $w\approx z$ per le proprieta' principali $x\approx z$.\
Sia ora $y\in [x]$, cioe' $y\approx x$. Per la proprieta' transitiva allora $y\approx z$, cioe' $y\in [z]$. Quindi $[x]\subseteq[z]$.\
Analogamente si dimostra che $[z]\subseteq [x]$: se $y\approx z$, da $z\approx x$ segue che $y\approx x$. Quindi $[x]=[z]$.

#### Relazioni D'ordine

Si dice preordinamento una relazione binaria assegnata in un insieme che goda della proprieta' riflessiva e transitiva.\
Si dice ordinamento un preordinamento che goda anche della proprieta' antisimmetrica.

- Pertanto un ordinamento e' una relazione che gode della proprieta' riflessiva, antisimmetrica e transitiva.

Un insieme su cui e' definita una relazione di preordine si dice preordinato; se e' definita una relazione d'ordine si dice ordinato. Si pone $x<y$ se $x\leq y$ e $x\neq y$

### Massimale e Minimale

Un elemento $M$ si dice massimo se per ogni $x\in U$ si ha $x\leq M$.\
Si dice massimale se $x<M$.\
Stesso discorso per il minimale.

# Parte II

## Numeri Interi

### Il Valore assoluto

Il valore assoluto di un intero relativo $n\in \mathbb{Z}$ e' l'intero $|n|\geq 0$ definito come:

$$
|n|=\begin{cases}n, & se \ n\geq 0 \\  -n & se \ n<0\end{cases}
$$

### Principio di induzione

> 📘 **Tesi**\
Se una proprieta' $P$ e' posseduta dal numero 0 ed e' posseduta anche dal successore di ogni numero naturale che possiede $P$, allora e' posseduta da tutti i numeri naturali $\geq 0$

> ✅ **Dimostrazione**\
Ragioniamo per assurdo e supponiamo che esiste almeno un numero naturale $n$ che renda la proprieta' $P$ falsa, possiamo costruire il seguente insieme: $S=\{n:n\in \mathbb{N}:P(n)=F\}$\
Per la nostra ipotesi d'assurdo, $S\neq \emptyset$. Per l'assioma del buon ordinamento esiste un minimo $s\in S$, che per definizione $P(s)=F$ e che $s\neq 0$ perche' $P(0)=V$.\
Quindi trovandoci nei naturali abbiamo che $s>0$ e quindi esiste il suo predecessore $s-1$.\
Ma dal momento che $s$ e' il minimo dell'insieme, $s-1\not\in S$, e quindi $P(s-1)=V$, ma dalla tesi se $P(s-1)$ e' vera lo deve essere anche $P(s)$, andando in contraddizione.

> 💡 **Consiglio**\
In base alla situazione vedere se conviene usare $s$ nel passo induttivo o usare $s+1$ per provare $s$

### Divisione tra Interi

> 📘 **Teorema**\
Dati due interi $a,b\in \mathbb{Z}$ con $b\neq 0$, chiamati rispettivamente dividendo e divisore, esistono unici due interi relativi $q,r$, denominati rispettivamente quoziente e resto, tali che $a=q\cdot b+r$ con $0\leq r<b$

### Divisibilità

> ℹ️ **Definizione**\
Dati due interi relativi $n,m\in \mathbb{Z}$ si dice che $m$ e' un divisore di $n$ se esiste un intero relativo $k\in \mathbb{Z}$ tale che $n=k\cdot m$.\
In altre parole $m$ e' un divisore di $n$ se il resto della divisione di $n$ per $m$ e' uguale a zero

> 💡 **Numeri pari e dispari**\
I numeri pari si identificano con $n=2k$\
I numeri dispari si identificano con $n=2k+1$

### MCM

> ℹ️ **Definizione**\
> Siano $a,b\in \mathbb{Z}$ non entrambi nulli, si chiama Minimo comune multiplo fra $a,b$ un terzo intero $m\in \mathbb{N}$ tale che $m$ e' il piu' piccolo multiplo sia di $a$ che di $b$, ovvero:
>
> - $a\mid m$ e $b\mid m$, cioe' $a,b$ sono entrambi divisori di $m$
> - Se $x$ e' un multiplo comune di $a,b$ ovvero $a\mid x$ e $b\mid x$ allora $m\mid x$ cioe' $m$ divide ogni altro multiplo comune di $a$ e $b$

### MCD

> ℹ️ **Definizione**\
> Siano $a,b\in\mathbb{Z}$ non entrambi nulli, si chiama massimo comune divisore fra $a$ e $b$ un terzo intero $d\in\mathbb{Z}$ tale che:
>
> - $d\mid a$ e $d\mid b$ cioe' $d$ e' un divisore sia di $a$ che di $b$
> - Se $x$ e' un divisore comune di $a$ e $b$, ovvero $x\mid a$ e $x\mid b$ allora $x\mid d$

#### Algoritmo di Euclide

Siano $a,b\in\mathbb{N}$ e sia $b\leq a$ allora:

- Caso base: se $b=0$ allora $MCD(a,b)=a$
- Passo induttivo: visto che $a=qb+r$ con $0\leq r<b$ allora si pone

$$
MCD(a,b)=MCD(b,r)
$$

```c++
int euclide(int a,int b){
    if (b == 0) return a;
    return euclide(b, a%b);
}
```

![[Strutture Discrete/immagini/Screenshot_2026-12-09_alle_17.02.16.png]]

### Numeri Primi

Si definisce Numero Primo un intero relativo $p\in \mathbb{Z}$, tale che $p$ ha come unici divisori $1$ e se stesso.

### Numeri Coprimi

Due numeri $a,b\in\mathbb{Z}$ si dicono coprimi se $MCD(a,b)=1$

### Fattorizzazione degli Interi

Ogni intero $n>1$ si puo' esprimere come prodotto di numeri primi positivi ed in modo unico a meno dell'ordine dei fattori.

### Criteri di Divisibilità

Regole semplici per verificare, in alcuni casi speciali, se un numero $a$ divide un numero $b$. Riguardano i numeri primi ed un numero "speciale", il 9. (s. 73)

Notazione: dividendo $n$ per $10$ si ha $n=10q+r$, dove $q$ e' il numero ottenuto da $n$ omettendo la cifra delle unita' ed $r$ e' la cifra delle unita'. Es. $n=2247 \to q=224,\ r=7$.

#### Divisibilità per 2, 3, 5

> 📘 **Criteri (s. 73)**
>
> - **Div. per 2**: un numero $n$ e' divisibile per 2 se e solo se e' pari, ovvero se la sua cifra delle unita' e' una tra $0,2,4,6,8$.
> - **Div. per 3**: un numero $n$ e' divisibile per 3 se e solo se la somma delle sue cifre e' un numero divisibile per 3. Iterando la somma delle cifre si arriva ad uno tra $3,6,9$.
> - **Div. per 5**: un numero $n$ e' divisibile per 5 se e solo se la sua cifra delle unita' e' $0$ oppure $5$.

> 📝 **Esempi per 3**
>
> - $1590$: $1+5+9+0=15 \to 1+5=6$ ✓
> - $283197$: $2+8+3+1+9+7=30 \to 3+0=3$ ✓
> - $12342222$: $1+2+3+4+2+2+2+2=18 \to 1+8=9$ ✓

#### Divisibilità per 7

> 📘 **Teorema (s. 74)**$n=10q+r$ e' divisibile per 7 se e solo se $q-2r$ e' divisibile per 7.

> ✅ **Dimostrazione (s. 74-75)**\
> ($\Rightarrow$) Supponiamo $n$ divisibile per 7, allora esiste $h$ tale che $n=7h$. Dividendo $n$ per 10 otteniamo $n=10q+r$, quindi:
>
> $$
> \begin{aligned} 7h &= 10q+r && \text{sottraendo } 21r \text{ da entrambi i membri} \\ 7h-21r &= 10q-20r \\ 7(h-3r) &= 10(q-2r) \end{aligned}
> $$
>
> Quindi il numero primo 7 divide il prodotto $10(q-2r)$ e, dal momento che non divide 10, allora divide $q-2r$.
>
> ($\Leftarrow$) Supponiamo $q-2r$ divisibile per 7, allora esiste $k$ tale che $q-2r=7k$, cioe' $q=7k+2r$. Allora
>
> $$
> n=10q+r=10(7k+2r)+r=70k+21r=7(10k+3r) \qquad ∎
> $$

> 📝 **Esempi (s. 75)**
>
> - $84$: $8-2\cdot 4=0$ ✓
> - $161$: $16-2\cdot 1=14=7\cdot 2$ ✓
> - $581$: $58-2\cdot 1=56=7\cdot 8$ ✓
> - $2247$: $224-2\cdot 7=210=7\cdot 30$ ✓
>
> Se il numero ottenuto e' ancora grande si **reitera**: $2247 \to 210 \to 21-0=21=7\cdot 3$ ✓

Perche' si sottrae proprio $21r$: serve un multiplo di 7 che renda il membro destro multiplo di 10, cosi' che $10q+r-21r=10q-20r=10(q-2r)$.

#### Divisibilità per 13, 17, 19, 23

> 📘 **Teorema (s. 76)**\
Un numero intero $n=10\cdot q+r$ e' divisibile per $p$ se e solo se $q+a\cdot r$ e' divisibile per $p$, dati i seguenti valori combinati di $p$ e $a$ (vedi tabella sotto).

| $p$ | 7 | 13 | 17 | 19 | 23 |
| --- | --- | --- | --- | --- | --- |
| $a$ | $-2$ | $4$ | $-5$ | $2$ | $7$ |
| criterio | $q-2r$ | $q+4r$ | $q-5r$ | $q+2r$ | $q+7r$ |

La slide dice che la dimostrazione per gli altri casi e' "analoga al caso 7". Una dimostrazione unica per tutti:

> ✅ **Dimostrazione (caso generale)**\
> In ogni riga della tabella $p$ divide $10a-1$:
>
> $$
> 10\cdot(-2)-1=-21=7\cdot(-3) \quad 10\cdot 4-1=39=13\cdot 3 \quad 10\cdot(-5)-1=-51=17\cdot(-3)
> $$
>
> $$
> 10\cdot 2-1=19=19\cdot 1 \quad 10\cdot 7-1=69=23\cdot 3
> $$
>
> Quindi esiste $t$ tale che $10a-1=p\cdot t$. Moltiplicando $q+ar$ per 10:
>
> $$
> 10(q+ar)=10q+10ar=\underbrace{10q+r}_{n}+(10a-1)r=n+p\cdot t\cdot r
> $$
>
> - ($\Rightarrow$) se $p\mid n$ allora $p$ divide il membro destro, quindi $p\mid 10(q+ar)$; $p$ e' primo e non divide 10, allora $p\mid q+ar$.
> - ($\Leftarrow$) se $p\mid q+ar$ allora $p\mid 10(q+ar)$, quindi $p\mid 10(q+ar)-ptr=n$. ∎

(Con $p=7$, $a=-2$ e $t=-3$ si ritrova esattamente la dimostrazione di prima: $10a-1=-21$ e' il $21r$ sottratto.)

> 📝 **Esempio (s. 77):** $96577=13\cdot 17\cdot 19\cdot 23$, con $q=9657$ e $r=7$
>
> - **13** ($q+4r$): $9657+28=9685 \to 968+20=988 \to 98+32=130 \to 13+0=13$ ✓
> - **17** ($q-5r$): $9657-35=9622 \to 962-10=952 \to 95-10=85 \to 8-25=-17$ ✓
> - **19** ($q+2r$): $9657+14=9671 \to 967+2=969 \to 96+18=114 \to 11+8=19$ ✓
> - **23** ($q+7r$): $9657+49=9706 \to 970+42=1012 \to 101+14=115 \to 11+35=46=2\cdot 23$ ✓

#### Divisibilità per 11

> 📘 **Criterio (s. 78)**$n=10q+r$ e' divisibile per 11 se e solo se $q-r$ e' divisibile per 11 (e' la tabella con $a=-1$: $10\cdot(-1)-1=-11$).
>
> Regola equivalente, piu' facile da usare: se $a$ e' la somma delle cifre di **posto dispari** e $b$ la somma delle cifre di **posto pari**, $n$ e' divisibile per 11 se e solo se $a-b$ e' divisibile per 11.

Perche' sono equivalenti: $10\equiv -1 \pmod{11}$, quindi $10^{i}\equiv(-1)^{i}$ e le cifre contano alternativamente con il $+$ e con il $-$. Le posizioni si contano da sinistra, come negli esempi; contandole da destra cambia solo il segno di $a-b$, e il risultato non cambia.

> 📝 **Esempi (s. 78)**
>
> - $2805$: $a=2+0=2$, $b=8+5=13$, $a-b=-11$ ✓
> - $14894$: $a=1+8+4=13$, $b=4+9=13$, $a-b=0$ ✓
> - multipli di 11: $11,22,\dots,99$; $110,121,132,\dots$; $1001,1012,1023,\dots$
>
> **Casi particolari** con un numero **pari** di cifre, sempre divisibili per 11:
>
> - cifre che si susseguono a coppie uguali, es. $112233$
> - numeri palindromi, es. $12344321$

#### Radice numerica e divisibilità per 9

> 📘 **Definizione: Radice Numerica (s. 79)**\
Dato $n\in\mathbb{N}$ la radice numerica di $n$, denotata con $\rho(n)$, e' la somma delle sue cifre reiterata sino ad ottenere una sola cifra.

> 📝 **Esempi (s. 79)**
>
> - $198$: $1+9+8=18 \to 1+8=9$, quindi $\rho(198)=9$
> - $239$: $2+3+9=14 \to 1+4=5$, quindi $\rho(239)=5$
> - $1137$: $1+1+3+7=12 \to 1+2=3$, quindi $\rho(1137)=3$

> 📘 **Criteri con la radice numerica (s. 79-80)**
>
> - $n$ e' divisibile per **3** se e solo se $\rho(n)\in\{3,6,9\}$.
> - $n$ e' divisibile per **9** se e solo se la somma delle sue cifre e' divisibile per 9, ossia se e solo se $\rho(n)=9$.
>
> Negli esempi sopra solo $198$ e' divisibile per 9, mentre $198$ e $1137$ sono divisibili per 3.

Perche' il 9 e' speciale: e' la cifra piu' alta in base 10, e $10^{i}-1$ e' il numero composto da $i$ cifre tutte uguali a 9 ($9,\ 99,\ 999,\dots$). Se $b_i$ e' il numero con $i$ cifre tutte uguali ad 1, allora

$$
10^{i}-1=9\cdot b_i \qquad (b_0=0,\ b_1=1,\ b_2=11,\ b_3=111,\dots)
$$

> 📘 **Teorema: Divisibilita' per 9 (s. 80)**\
Sia $n$ un numero naturale e sia $m$ la somma delle sue cifre. Allora $n-m$ e' divisibile per 9.

> ✅ **Dimostrazione (s. 81)**\
> Il numero $n$ e' caratterizzato da $\displaystyle n=\sum_{i=0}^{k}a_i\cdot 10^{i}$, dove $a_0$ sono le unita', $a_1$ le decine, ed in generale $a_i$ e' il coefficiente della potenza $10^{i}$: $a_0,\dots,a_k$ sono le cifre di $n$ e $m=\sum_{i=0}^{k}a_i$. Allora
>
> $$
> n-m=\sum_{i=0}^{k}a_i\cdot 10^{i}-\sum_{i=0}^{k}a_i=\sum_{i=0}^{k}a_i\cdot(10^{i}-1)=\sum_{i=0}^{k}a_i\cdot 9\cdot b_i=9\cdot\sum_{i=0}^{k}a_i\cdot b_i \qquad ∎
> $$

> 📝 **Esempi (s. 81)**
>
> - $199$ non e' divisibile per 9, pero' $199-19=180=9\cdot 20$
> - $640$ non e' divisibile per 9, pero' $640-10=630=9\cdot 70$
> - $1129$ non e' divisibile per 9, pero' $1129-13=1116=9\cdot 124$

**Conseguenza** (i criteri per 3 e per 9): $n=m+9k$, quindi $n$ e la somma delle sue cifre $m$ hanno lo stesso resto nella divisione per 9 e per 3. In particolare $9\mid n \iff 9\mid m$ e $3\mid n\iff 3\mid m$.

#### Riepilogo

| Divisore | Cosa controllare | Esempio |
| --- | --- | --- |
| 2 | ultima cifra in $\{0,2,4,6,8\}$ | $1594$ ✓ |
| 3 | somma delle cifre divisibile per 3, cioe' $\rho(n)\in\{3,6,9\}$ | $1137\to 12$ ✓ |
| 5 | ultima cifra $0$ o $5$ | $525$ ✓ |
| 7 | $q-2r$ | $581\to 56$ ✓ |
| 9 | somma delle cifre divisibile per 9, cioe' $\rho(n)=9$ | $198\to 18$ ✓ |
| 11 | cifre di posto dispari meno cifre di posto pari | $2805\to -11$ ✓ |
| 13 | $q+4r$ | $988\to 130$ ✓ |
| 17 | $q-5r$ | $85\to -17$ ✓ |
| 19 | $q+2r$ | $969\to 114$ ✓ |
| 23 | $q+7r$ | $115\to 46$ ✓ |

## Aritmetica Modulare

### Congruenza modulo m

Fissiamo un intero relativo $m$, definiamo una relazione detta congruenza modulo $m$:

- un intero $a\in \mathbb{Z}$ e' in relazione con $b$ se $m\mid(a-b)$ ovvero $(a-b)$ e' un multiplo di $m$
- Equivalentemente $a$ e' in relazione con $b$ se $a \bmod m=b \bmod m$.

Infatti, se $a \bmod m = b \bmod m=r$ abbiamo $a=q_{1}m+r$ e $b=q_{2}m+r$ per qualche $q_{1},q_{2}\in \mathbb{Z}$ e quindi $a-b=m(q_{1}-q_{2})$ e' un multiplo di $m$.\
Se cio' si verifica abbiamo che

$$
a\equiv b \pmod m
$$

e si dice che $a$ e' congruo $b$ modulo $m$.

#### Congruenza modulo m come relazione d'equivalenza

- **Riflessiva**: $\forall a\in \mathbb{Z}$ e' vero che $a\equiv a \pmod m$
- **Simmetrica**: Se $a\equiv b \pmod m$ allora $a-b=km$ per qualche $k\in \mathbb{Z}$ e quindi, moltiplicando per $-1$ otteniamo $b-a=(-k)m$ ossia $b\equiv a \pmod m$
- **Transitiva**: Se $a\equiv b \pmod m$ e $b\equiv c \pmod m$ abbiamo che esistono $h,k\in\mathbb{Z}$ tali che $a-b=hm$ e $b-c=km$.\
  Sommando membro a membro le ultime due uguaglianze otteniamo: $a-c=(h+k)m$ e quindi $a\equiv c \pmod m$

### Divisione Modulare

Siano $a,b\in\mathbb{N}$ entrambi maggiori di zero. Allora esiste un elemento $x\in \mathbb{N}$ tale che $a\cdot x\equiv 1 \pmod b$ se e solo se $a$ e $b$ sono coprimi.

> ℹ️ L'elemento $x$ viene denotato con $a^{-1}$ e viene detto inverso modulare

### Funzione di Eulero

Sia $n>0$, vogliamo contare i numeri che precedono $n$ e che siano coprimi con esso.

$$
\phi(n)=|\{x:x\in\mathbb{N},0<x\leq n\mid MCD(n,x)=1\}|
$$

#### Casi

1. $n$ e' primo

$$
\phi(n)=n-1
$$

1. $n$ potenza di numero primo $p^{k}$

$$
\phi(n)=p^{k}-p^{k-1}
$$

1. $n$ prodotto di due numeri primi distinti $p_{1},p_{2}$

$$
\phi(n)=(p_{1}-1)(p_{2}-1)
$$

1. Formula generalizzata: sia $n=h\cdot k$ con $h,k\in\mathbb{N}$ e $MCD(h,k)=1$

$$
\phi(n)=\phi(h)\cdot \phi(k)
$$

### Teorema di Eulero

Siano $n,m>0$, se $MCD(n,m)=1$ allora

$$
n^{\phi(m)}\equiv 1 \pmod m
$$

### Piccolo Teorema di Fermat

Se $p$ e' primo e $MCD(a,p)=1$, ovvero $a$ non e' un multiplo di $p$, allora $a^{p-1}\equiv 1 \pmod p$

### Calcolo Modulare

- Teorema di Eulero

$$
n^{\phi(m)-1}\equiv n^{-1} \pmod m
$$

# Parte III
