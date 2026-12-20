---
title: "SD3 - Combinatoria e Probabilità"
---

[Originale su Notion](https://app.notion.com/p/433479f394d48129b0d6eee5d5d20407)

Fonte: slide del prof. Cutello, `03_Parte3.pdf` (111 slide). Il numero tra parentesi, es. (s. 32), è la slide.

Parti: SD1 - Logica, Insiemi e Relazioni · SD2 - Teoria dei Numeri · **3. Combinatoria e Probabilità** · [[SD4 - Grafi e Alberi]]

Definizioni ed enunciati nei riquadri sono **con le parole del professore**. Da questa parte escono la **quinta e la sesta domanda**: un conteggio (o un principio dei cassetti) e un esercizio di probabilità, presente in **35 compiti su 38**. Conteggi come spiegato in SD1: 38 compiti in 20 appelli.

| Argomento | Compiti (su 38) | Appelli (su 20) | Paragrafo |
| --- | --- | --- | --- |
| **Estrazioni da un'urna** | **14** | 11 | 2.8 |
| **Lanci di dadi** | **11** | 8 | 2.8 |
| **Combinazioni e conteggio di sottoinsiemi** | **11** | 9 | 1.5 |
| Disposizioni: funzioni, funzioni iniettive, PIN | 8 | 8 | 1.3 – 1.4 |
| Principio dei cassetti | 7 | 6 | 1.9 |
| Pescate da un mazzo di carte | 7 | 5 | 2.8 |
| Teorema binomiale e identità sui coefficienti | 7 | 6 | 1.5 – 1.6 |
| Monomi (combinazioni con ripetizione) | 4 | 4 | 1.7 |
| Valore atteso | 4 | 4 | 2.10 |
| Eventi indipendenti (definizione) | 3 | 3 | 2.5 |
| Regola di Bayes | 3 | 3 | 2.6 |
| Probabilità condizionata (definizione) | 2 | 2 | 2.5 |
| Probabilità totale | 2 | 2 | 2.7 |
| Prova di Bernoulli | 2 | 2 | 2.11 |
| Gruppi di persone scelti a caso | 2 | 2 | 2.8 |
| PIN in tre tentativi | 1 | 1 | 2.8 |
| Compleanno, legge dei grandi numeri, paradossi (Monty Hall…) | mai | – | 2.8 · 2.12 · 3 |

---

# 1. Calcolo combinatorio

Si vuole contare il numero di oggetti o casi che interessano senza doverli esplicitare uno per uno. (s. 4)

## 1.1 Regola della somma e del prodotto

> ❗ **Regole (s. 6-8)**
>
> - **Somma**: se $A$ e $B$ sono insiemi **disgiunti**, $|A \cup B|=|A|+|B|$.
> - **Prodotto**: $|A \times B|=|A| \cdot |B|$.
> - **Prodotto, caso generale**: se dobbiamo fare $k$ operazioni di scelta, tali che la $i$-esima operazione si può fare in $n_i$ modi, numero costante e indipendente dalle scelte precedenti, allora il numero di scelte totali è $n_1 \cdot n_2 \cdots n_k$.

In pratica "**e poi**" è un prodotto, "**oppure**" (casi disgiunti) è una somma. Deve essere costante il *numero* delle possibilità, non le possibilità: due carte senza rimetterle si pescano in $52 \cdot 51$ modi.

**Esempi.** Lettere minuscole e maiuscole $26+26=52$; caratteri alfanumerici $52+10=62$; coppie di alfanumerici $62 \cdot 62=3844$.

**Password** (s. 9): PIN di 5 cifre $10^5=100000$; 8 caratteri alfanumerici senza distinguere maiuscole e minuscole $36^8 \approx 2{,}8 \cdot 10^{12}$ (circa 47 minuti a un miliardo di tentativi al secondo); distinguendole $62^8 \approx 2{,}18 \cdot 10^{14}$ (circa 61 ore). (La slide scrive 66 per 36, e 77 ore per l'arrotondamento di 47 minuti a un'ora.)

## 1.2 Le quattro domande

> 📝 **Definizioni (s. 10-11)**
>
> 1. Dati due insiemi $A$ e $B$, con $|A|=k$, $|B|=n$, quante sono le applicazioni di $A$ in $B$? Numero delle **disposizioni con ripetizione** di $n$ elementi di classe $k$, denotato con $D^r_{n,k}$.
> 2. Quante sono le applicazioni **iniettive** di $A$ in $B$? Numero delle **disposizioni semplici** di $n$ elementi di classe $k$, denotato con $D_{n,k}$.
> 3. Dato un insieme $B$, con $|B|=n$, e preso un intero $k \leq n$, quanti sono i sottoinsiemi di $B$ composti di $k$ elementi? Numero delle **combinazioni** di $n$ elementi di classe $k$, denotato con $C_{n,k}$.
> 4. Dato un insieme di $n$ variabili $\{x_1,\dots,x_n\}$, quanti sono i monomi, con coefficiente 1, di grado $k$ definiti sulle $n$ variabili date? Numero delle **combinazioni con ripetizione** di $n$ elementi di classe $k$, denotato con $C^r_{n,k}$.

(Nella 4 la slide scrive anche $k \leq n$, ma non serve: il suo esempio $x_1^2x_3x_4^3$ ha grado 6.)

|  | Senza ripetizione | Con ripetizione |
| --- | --- | --- |
| **L'ordine conta** | $D_{n,k}=\dfrac{n!}{(n-k)!}$ | $D^r_{n,k}=n^k$ |
| **L'ordine non conta** | $C_{n,k}=\dbinom nk$ | $C^r_{n,k}=\dbinom{n+k-1}k$ |

$n$ = da quanti oggetti si sceglie, $k$ = quante scelte si fanno.

## 1.3 Disposizioni con ripetizione

> ❓ **📝 All'esame: disposizioni (1.3 e 1.4), 8 volte, 8 appelli**
>
> - **funzioni iniettive** da $A$ a $B$: 17/2/21, 20/2/24 A, 3/2/26 A
> - **tutte le funzioni** da $I$ a $J$: 20/2/25 A
> - **PIN e numeri a cifre**: 19/2/21, 29/6/22 B, 31/1/25 B, 4/7/25 B

> ❗ **Formula (s. 12)**
>
> $$
> D^r_{n,k}=n^k
> $$

**Dimostrazione.** Regola del prodotto: per ognuno dei $k$ elementi di $A$ dobbiamo scegliere uno tra gli $n$ elementi di $B$, e ogni scelta è indipendente dalle scelte fatte precedentemente. ∎

In breve $|B|^{|A|}$. Con $B=\{a,b\}$, $k=2$: $(a,a),(a,b),(b,a),(b,b)$. (s. 13)

**Esempio (20/2/2025 A): funzioni da $I=\{0,\dots,9\}$ a $J=\{1,\dots,9\}$.** $|I|=10$, $|J|=9$: $\mathbf{9^{10}}$.

**Esempio (4/7/2025 B): PIN di 5 cifre formati solo da cifre prime.** Cifre $\{2,3,5,7\}$: $4^5=\mathbf{1024}$.

**Funzioni booleane** (s. 12). La slide conta le $f: A \to \{0,1\}$ con $|A|=k$ variabili: $D^r_{2,k}=2^k$. Sono le *assegnazioni* di valori alle variabili, cioè le righe della tavola di verità; le funzioni $\{0,1\}^k \to \{0,1\}$ sono invece $2^{2^k}$.

## 1.4 Disposizioni semplici

> ❗ **Formula (s. 14)**
>
> Affinché esista un'applicazione iniettiva da $A$ in $B$, con $|A|=k$ e $|B|=n$, deve essere $n \geq k$. Allora
>
> $$
> D_{n,k}=n \cdot (n-1) \cdots (n-k+1)=\frac{n!}{(n-k)!}
> $$

**Dimostrazione.** Regola del prodotto, con $k$ operazioni di scelta: la prima si può fare in $n$ modi, la seconda in $n-1$ modi, numero costante, …, la $k$-esima in $n-k+1$ modi, numero costante. ∎

Con $B=\{a,b,c\}$, $k=2$: $(a,b),(a,c),(b,a),(b,c),(c,a),(c,b)$. (s. 15)

> 📝 **Permutazioni o sostituzioni (s. 17-18)**
>
> Il numero di **permutazioni semplici** o **sostituzioni** è il numero di disposizioni semplici $D_{n,n}=n!$, ossia il numero delle biezioni di un insieme in un altro della stessa cardinalità. Se $B=A$ si indicano con $P_n$ (o $S_n$): una permutazione è un ri-ordinamento di $n$ elementi.

$P_3=\{(1,2,3),(1,3,2),(2,1,3),(2,3,1),(3,1,2),(3,2,1)\}$, $|P_3|=3!=6$.

**Esempi d'esame**

- *20/2/2024 A*, $|A|=8$, $|B|=10$, iniettive da $A$ a $B$: $D_{10,8}=\frac{10!}{2!}=\mathbf{1\,814\,400}$. (Da $B$ a $A$: zero.)
- *3/2/2026 A*, da $\{1,2,3,5,7\}$ a $\{0,4,6,8,9\}$: $D_{5,5}=5!=\mathbf{120}$. Con 4 elementi (17/2/2021): $4!=\mathbf{24}$.
- *29/6/2022 B; s. 39*, PIN di 4 cifre che non cominciano con 0 e senza ripetizioni: prima cifra 9 modi (non 0), seconda 9 (non la prima, ma lo 0 sì), poi 8 e 7: $9 \cdot 9 \cdot 8 \cdot 7=\mathbf{4536}$.
- *31/1/2025 B*, PIN di 5 cifre tutte diverse: $D_{10,5}=10 \cdot 9 \cdot 8 \cdot 7 \cdot 6=\mathbf{30240}$.
- *19/2/2021*, numeri di 3 cifre diverse con le sole cifre 2, 3, 5, 7: $D_{4,3}=4 \cdot 3 \cdot 2=\mathbf{24}$.

**Squadre** (s. 16): 11 studenti da 50. Con i ruoli $D_{50,11}=50 \cdot 49 \cdots 40 \approx 1{,}5 \cdot 10^{18}$; senza ruoli $\frac{D_{50,11}}{11!}=37\,353\,738\,800$.

## 1.5 Combinazioni

> ❗ **Formula (s. 19-20)**
>
> $$
> C_{n,k}=\binom nk=\frac{n \cdot (n-1) \cdots (n-k+1)}{k!}=\frac{n!}{k!\,(n-k)!}
> $$
>
> I valori $C_{n,k}$ sono anche detti **coefficienti binomiali**. $C_{n,0}=1$, dal momento che esiste un solo insieme vuoto.

**Dimostrazione** (s. 19). Consideriamo l'insieme di tutte le $D_{n,k}$ applicazioni iniettive di un insieme $A$ di $k>0$ elementi in un insieme $B$ di $n$ elementi ($k \leq n$), e la relazione di equivalenza

$$
f \approx g \iff f(A)=g(A).
$$

1. L'immagine $f(A)$ è un sottoinsieme di $B$ che contiene $k$ elementi. Quindi le classi di equivalenza sono tante quanti i sottoinsiemi di $B$ costituiti da $k$ elementi, cioè $C_{n,k}$.
2. In ogni classe ci sono tanti elementi quante sono le applicazioni biiettive di un insieme di $k$ elementi in un insieme di $k$ elementi, ovvero $k!$.
3. Quindi $D_{n,k}=C_{n,k} \cdot k!$, da cui $C_{n,k}=\frac{n(n-1)\cdots(n-k+1)}{k!}$. Moltiplicando e dividendo per $(n-k)!$ si ha $\frac{n!}{k!(n-k)!}$; poiché $0!=1$, vale anche per $k=0$ e $k=n$. ∎

Con $n=6$ (s. 21): $1,6,15,20,15,6,1$, somma $64=2^6$.

> ❓ **📝 All'esame: contare sottoinsiemi e gruppi, 11 volte, 9 appelli**
>
> 8 volte qui e 3 nella prima parte del compito. Dirette (29/4/26), con una condizione da rispettare ("esattamente un pari", "almeno un primo", "che contengono 1, 2 e 3"), o con gruppi presi da insiemi diversi (29/6/22 A, 16/4/25).

**1. Gruppo costruito a pezzi: si moltiplica.**

- *29/6/2022 A*: $|A|=4$, $|B|=6$ disgiunti, insiemi di 5 elementi con 2 da $A$ e 3 da $B$: $\binom 42\binom 63=6 \cdot 20=\mathbf{120}$.
- *3/2/2026 D*: sottoinsiemi di 3 elementi di $\{1,\dots,10\}$ con **esattamente un** pari: $\binom 51\binom 52=5 \cdot 10=\mathbf{50}$.
- *16/4/2025*: 2 studenti per provincia, da 12 SR, 18 RG, 10 EN, 20 CT: $\binom{12}2\binom{18}2\binom{10}2\binom{20}2=66 \cdot 153 \cdot 45 \cdot 190$.

**2. Casi disgiunti: si somma.**

- *19/6/2025 B*: sottoinsiemi di 4 elementi di $\{1,\dots,10\}$ con **almeno 3** primi ($2,3,5,7$): $\binom 44+\binom 43\binom 61=1+24=\mathbf{25}$.
- *20/2/2024 B*: $|A|=10$, i sottoinsiemi di cardinalità prima sono più della metà? $\binom{10}2+\binom{10}3+\binom{10}5+\binom{10}7=45+120+252+120=537>512=\frac{2^{10}}2$: **sì**.

**3. "Almeno uno": complementare.**

- *4/12/2024 A*: sottoinsiemi di 5 elementi di $\{1,\dots,10\}$ con **almeno un** primo: $\binom{10}5-\binom 65=252-6=\mathbf{246}$. ($4 \cdot \binom 94=504$ è sbagliato: conta più volte lo stesso insieme.)

**4. Elementi obbligati o vietati: si sceglie solo sul resto.**

- *27/3/2024 B*: sottoinsiemi di $\{1,\dots,9\}$ che contengono 1, 2 e 3: $2^6=\mathbf{64}$.
- *19/6/2025 C*: sottoinsiemi di $\{1,\dots,9\}$ che non contengono né 1 né 9: $2^7=\mathbf{128}$; che contengono sia 1 sia 9: $2^7=\mathbf{128}$.

**5. Ordine imposto.**

- *27/3/2024 C*: PIN di 5 cifre diverse in ordine crescente (01234, 13578): per ogni sottoinsieme di 5 cifre c'è un solo ordine crescente, $\binom{10}5=\mathbf{252}$.

### Due identità sui coefficienti binomiali

> ❓ **📝 All'esame: 4 volte, 4 appelli**
>
> **Identità ricorsiva**: a crocette il 17/2/21, *con dimostrazione* il 31/1/25 C e il 4/7/25 C. Un'altra identità da verificare con i fattoriali il 21/7/26.

**Simmetria** (s. 21): $\displaystyle\binom nk=\binom n{n-k}$. Scegliere i $k$ elementi dentro equivale a scegliere gli $n-k$ fuori.

> ❗ **Identità ricorsiva (s. 22)**
>
> $$
> \binom nk=\binom{n-1}{k-1}+\binom{n-1}k \qquad (1 \leq k \leq n-1)
> $$

**Dimostrazione.** Dato un insieme $A$ con $n$ elementi, fissiamo un elemento $x \in A$. I sottoinsiemi di $k$ elementi, che sono $\binom nk$, si possono ripartire tra

- i sottoinsiemi che **contengono** $x$, che sono tanti quanti sono i sottoinsiemi di $k-1$ elementi di $A \setminus \{x\}$, ovvero $\binom{n-1}{k-1}$;
- i sottoinsiemi che **non contengono** $x$, che sono tanti quanti sono i sottoinsiemi di $k$ elementi di $A \setminus \{x\}$, ovvero $\binom{n-1}k$.

Sono due casi disgiunti: si sommano. ∎

*Con i fattoriali* (soluzione del 17/2/21):

$$
\frac{(n-1)!}{(k-1)!\,(n-k)!}+\frac{(n-1)!}{k!\,(n-1-k)!}=\frac{k\,(n-1)!+(n-k)\,(n-1)!}{k!\,(n-k)!}=\frac{n\,(n-1)!}{k!\,(n-k)!}=\binom nk
$$

**Esempio (21/7/2026): $\binom n{n-2} \Big/ \binom{n-1}{n-3}=\frac n{n-2}$?** Per la simmetria, con $n \geq 3$:

$$
\binom n2 \Big/ \binom{n-1}2=\frac{n(n-1)}2 \cdot \frac 2{(n-1)(n-2)}=\frac n{n-2} \qquad \textbf{vera}
$$

## 1.6 Teorema binomiale

> ❓ **📝 All'esame: 3 volte, 3 appelli**
>
> *Enunciare e dimostrare il teorema binomiale*: 4/7/25 A, 3/2/26 D. Come applicazione, dimostrare che $\sum_k \binom nk=2^n$: 4/12/24 B.

> ❗ **Teorema binomiale, formula di Newton (s. 23)**
>
> Siano $a$ e $b$ numeri reali. Allora vale l'uguaglianza:
>
> $$
> (a+b)^n=\sum_{k=0}^n \binom nk a^{n-k} \cdot b^k
> $$

**Dimostrazione** (s. 24). La potenza $(a+b)^n$ è il prodotto di $n$ fattori tutti uguali a $(a+b)$.

1. Sviluppando il prodotto otteniamo una somma di monomi tutti di grado $n$ in $a$ e $b$, del tipo $a^{n-k}b^k$ con $0 \leq k \leq n$.
2. I monomi $a^nb^0=a^n$ e $a^0b^n=b^n$ compaiono una sola volta, quando da ogni fattore prendiamo rispettivamente $a$ o $b$.
3. In generale, il monomio $a^{n-k}b^k$ compare tante volte quanti sono i modi di scegliere $n-k$ degli $n$ fattori da cui scegliere $a$ per sviluppare il prodotto, ovvero $\binom n{n-k}=\binom nk$. ∎

(La slide scrive $\binom n{n-1}=n-1$: vale $n$. Infatti $(a+b)^2$ contiene $2ab$.) Con $n=3$: $aaa,aab,aba,baa,abb,bab,bba,bbb$, cioè $a^3+3a^2b+3ab^2+b^3$.

**Conseguenze** (s. 25)

$$
a=b=1: \quad 2^n=(1+1)^n=\sum_{k=0}^n \binom nk 1^{n-k} \cdot 1^k=\sum_{k=0}^n \binom nk \qquad \text{(4/12/24 B)}
$$

$$
a=1,\ b=10: \quad \sum_{k=0}^n \binom nk 10^k=11^n
$$

## 1.7 Combinazioni con ripetizione

> ❓ **📝 All'esame: 4 volte, 4 appelli**
>
> *Quanti sono i monomi di grado $k$ in $n$ variabili?* 10 variabili e grado 3 (20/2/24 C), 6 e 4 (20/2/25 B), 6 e 3 (19/6/25 A), 3 e 6 (3/2/26 B).

> ❗ **Formula (s. 26)**
>
> Dato un insieme di $n>1$ variabili $\{x_0,x_1,\dots,x_{n-1}\}$ e preso un intero $k$, i monomi di grado $k$ sono
>
> $$
> C^r_{n,k}=\binom{n+k-1}k
> $$

**Dimostrazione** (non nelle slide). Un monomio si codifica con $k$ stelle (il grado) e $n-1$ barre (il passaggio alla variabile successiva): con $x,y,z$, $\ x^2yz \to \star\star|\star|\star$, $\ x^4 \to \star\star\star\star||$. La codifica è una corrispondenza biunivoca, e le file si contano scegliendo i $k$ posti delle stelle tra $n+k-1$. ∎

Esempi (s. 26-27): $x,y,z$ e grado 2: $\binom 42=6$, cioè $xy,xz,yz,x^2,y^2,z^2$. 5 variabili e grado 3: $\binom 73=35$.

| Compito | $n$ variabili | grado $k$ |  |
| --- | --- | --- | --- |
| 20/2/24 C | 10 | 3 | $\binom{12}3=\mathbf{220}$ |
| 20/2/25 B | 6 | 4 | $\binom 94=\mathbf{126}$ |
| 19/6/25 A | 6 | 3 | $\binom 83=\mathbf{56}$ |
| 3/2/26 B | 3 | 6 | $\binom 86=\mathbf{28}$ |

## 1.8 Esercizi svolti nelle slide

- **Domino** (s. 28), tavolette $[x,y]$ con $x,y \in \{0,\dots,6\}$: $\binom 72+7=\mathbf{28}=C^r_{7,2}$.
- **Assunzioni** (s. 29), 4 su 8 candidati (5 uomini, 3 donne): $\binom 84=70$ gruppi; di soli uomini $\binom 54=5$; con tutte e tre le donne $\binom 33\binom 51=5$.
- **CATANIA** (s. 30), parole di 4 lettere distinte: lettere C, A, T, N, I, $D_{5,4}=\mathbf{120}$.
- **Gelati** (s. 31), 8 gusti, 3 porzioni anche uguali e senza ordine: $C^r_{8,3}=\binom{10}3=\mathbf{120}$.

## 1.9 Principio dei cassetti (Pigeonhole)

> ❗ **Principio dei cassetti (s. 32)**
>
> Se dobbiamo fare entrare $n+1$ piccioni in una piccionaia che contiene $n$ cassette, allora almeno una cassetta dovrà contenere più di un piccione.
>
> Più in generale, se abbiamo $n=km+1$ oggetti da sistemare in $m$ contenitori, allora almeno un contenitore dovrà contenere $k+1$ oggetti.

**Dimostrazione.** Se ogni contenitore avesse al più $k$ oggetti, in totale sarebbero al più $km<km+1$. ∎

Nei conti: con $N$ oggetti e $m$ contenitori, almeno uno ne contiene $\geq \lceil \frac Nm \rceil$.

> ❓ **📝 All'esame: 7 volte, 6 appelli**
>
> Quasi sempre *quanti degli $N$ studenti prenotati, con certezza, sono nati lo stesso mese?* Bisogna dire chi sono gli oggetti, chi sono i cassetti e quanti sono.

| Compito | Oggetti | Cassetti | Conto | Risposta |
| --- | --- | --- | --- | --- |
| 12/9/24 | 73 studenti | 12 mesi | $73=6 \cdot 12+1$ | almeno **7** |
| 31/1/25 A | 177 studenti | 12 mesi | $177=14 \cdot 12+9$ | almeno **15** (quindi *non* 16) |
| 19/6/25 B | 99 studenti | 12 mesi | $99=8 \cdot 12+3$ | almeno **9** (quindi *non* 10) |
| 24/2/26 A | 141 studenti | 9 province siciliane | $141=15 \cdot 9+6$ | almeno **16** |
| 24/2/26 B | 141 studenti | 32 voti (da 0 a 30, più la lode) | $141=4 \cdot 32+13$ | almeno **5** |
| 9/9/26 | 49 studenti | 12 mesi | $49=4 \cdot 12+1$ | almeno 5 **con probabilità 1** |

- Se chiedono "almeno 16?" e la risposta è no, si dà il controesempio: 177 studenti possono essere 15 in nove mesi e 14 negli altri tre.
- *19/6/25 B*: quanti sono *sicuramente* nati in un giorno che è un numero primo? **Nessuno**: possono essere nati tutti il giorno 1.

**Esempio (19/2/2021): urna con palline da 1 a 20, se ne estraggono 6; probabilità che la differenza tra due sia multipla di 5.** 6 numeri, 5 resti modulo 5: due hanno lo stesso resto. Probabilità $\mathbf 1$.

**Insieme di interi** (s. 35). *Sia $S$ un insieme di $n+1$ interi diversi. Esistono 2 interi $a,b \in S$ tali che $a-b$ è un multiplo di $n$.*\
**Dimostrazione.** Sia $M=\{a \bmod n : a \in S\}$. I resti modulo $n$ sono esattamente $n$, quindi $|M| \leq n$. Ma gli interi in $S$ sono $n+1$, quindi esistono $a,b \in S$ diversi tali che $a \bmod n=b \bmod n$, e quindi $a-b \equiv 0 \pmod n$. ∎

**Numero di amici** (s. 36). *Tra $n$ persone in una stanza, almeno 2 hanno lo stesso numero di amici tra le persone nella stanza.*

- *Caso 1: esiste una persona $x$ che non ha amici.* Le altre $n-1$ possono avere al massimo $n-2$ amici. Se esiste $y$ che non ha amici, $x$ e $y$ hanno entrambi 0 amici. Altrimenti il numero di amici delle $n-1$ persone è compreso tra 1 e $n-2$: $n-2$ valori per $n-1$ persone.
- *Caso 2: tutte le $n$ persone hanno almeno un amico.* Il numero varia da 1 a $n-1$: $n-1$ valori per $n$ persone.

In entrambi i casi si conclude per il Pigeonhole principle. ∎ (In termini di grafi, SD4 - Grafi e Alberi: due vertici hanno lo stesso grado.)

**Classi modulo $n$** (s. 37-38). *Sia $S$ un insieme di $m$ interi positivi, $0<n<m$, $q$ ed $r$ quoziente e resto di $m$ diviso $n$. Se $r=0$ esistono almeno $q$ interi in $S$ tutti congrui modulo $n$; se $r \neq 0$, almeno $q+1$.*\
**Dimostrazione.** I cassetti sono gli $n$ resti.

- *$r=0$*: se ogni cassetto avesse al più $q-1$ numeri, sarebbero al più $n(q-1)<nq=m$. Assurdo.
- *$r \neq 0$*: se ogni cassetto avesse al più $q$ numeri, sarebbero al più $nq<nq+r=m$. Assurdo. ∎

Con $m=100$: 15 per $n=7$, 20 per $n=5$, 10 per $n=11$. (Alla s. 38 "ognuno dei $n-1$ cassetti" va letto "degli $n$".)

**Altri esempi** (s. 33-34): 3 calzini presi al buio tra neri e blu ne contengono 2 dello stesso colore. A Catania (più di 300000 abitanti, al massimo 200000 capelli a testa) almeno 2 abitanti hanno lo stesso numero di capelli.

## 1.10 Esercizi di riepilogo

(s. 39-40)

1. Dai primi 15 interi positivi, quanti sottoinsiemi di 3 elementi contengono esattamente un primo?
2. Con 50 studenti, almeno 2 sono nati (a) lo stesso giorno del mese? (b) lo stesso mese? (c) lo stesso giorno e lo stesso mese?
3. $|A|=4$, $|B|=10$: quante funzioni iniettive da $A$ a $B$?
4. Tra 90 interi, quanti hanno sicuramente lo stesso resto modulo 13?
5. Quanti monomi di grado 4 in 5 variabili?
6. $|A|=4$, $|B|=6$: quanti insiemi di 5 elementi, 2 da $A$ e 3 da $B$?
7. Quanti PIN di 4 cifre non cominciano con 0 e non hanno ripetizioni?
8. 40 studenti di Catania, Siracusa, Messina e Ragusa. Se quelli di Catania sono meno di 10, almeno 11 provengono da una stessa altra provincia.
9. Quanti sottoinsiemi di 5 elementi di $\{1,\dots,10\}$ contengono almeno un pari?
10. $A=\{1,\dots,9\}$, $B=\{1,\dots,10\}$: esiste una funzione iniettiva dai sottoinsiemi di cardinalità 5 di $A$ a quelli di cardinalità 7 di $B$?

> ✅ **✏️ Soluzione**
>
> 1. I primi fino a 15 sono $2,3,5,7,11,13$ (6) e i non primi 9. $\binom 61\binom 92=6 \cdot 36=\mathbf{216}$.
> 2. (a) **Sì**: 31 giorni \< 50. (b) **Sì**: 12 mesi \< 50, anzi almeno 5 nello stesso mese. (c) **No**, non è garantito: le date sono 366 > 50.
> 3. $D_{10,4}=10 \cdot 9 \cdot 8 \cdot 7=\mathbf{5040}$.
> 4. $90=6 \cdot 13+12$: almeno **7**.
> 5. $C^r_{5,4}=\binom 84=\mathbf{70}$.
> 6. Se $A$ e $B$ sono disgiunti, $\binom 42\binom 63=\mathbf{120}$. (Uscito il 29/6/22.)
> 7. $9 \cdot 9 \cdot 8 \cdot 7=\mathbf{4536}$. (Uscito il 29/6/22.)
> 8. Quelli di Catania sono al massimo 9, quindi gli altri sono almeno $31=3 \cdot 10+1$, distribuiti in 3 province. Per la forma generale con $k=10$ e $m=3$ una provincia ne ha almeno 11. ∎
> 9. Complementare: $\binom{10}5-\binom 55=252-1=\mathbf{251}$.
> 10. $\binom 95=126$ e $\binom{10}7=120$. Il dominio è più grande, quindi **no**, per il principio dei cassetti.

---

# 2. Probabilità discreta

## 2.1 Origini

(s. 42-44) Cardano (*De Ludo Aleae*), Galileo (le somme 9 e 10 con 3 dadi, paragrafo 2.8), Pascal e Fermat: è più probabile almeno un 6 in 4 lanci di un dado o almeno un doppio 6 in 24 lanci di due dadi?

$$
1-\left(\tfrac 56\right)^4 \approx 0{,}518 \qquad > \qquad 1-\left(\tfrac{35}{36}\right)^{24} \approx 0{,}491
$$

## 2.2 Spazio dei campioni ed eventi

> 📝 **Definizione (s. 45)**
>
> Le probabilità sono definite su uno **spazio di campioni** $S$, i cui elementi sono detti **eventi elementari**. Ogni evento elementare è l'esito di un esperimento. Un **evento** è un sottoinsieme dello spazio dei campioni.
>
> $S$ stesso è l'**evento certo**, mentre $\emptyset$ è l'**evento nullo**. Due eventi $E_1$ e $E_2$ sono **mutuamente esclusivi** se $E_1 \cap E_2=\emptyset$.

Lancio di 2 monete: $S=\{TT,TC,CT,CC\}$; "si ottiene una testa ed una croce" è $E=\{TC,CT\}$.

## 2.3 Le definizioni di probabilità

(s. 46-50)

- **Classica**: rapporto tra il numero di casi favorevoli $f_A$ ed il numero di casi totali $n$, $\ P(A)=\frac{f_A}n$. Assume che tutti gli eventi possano accadere con la stessa probabilità: è *circolare*. Es.: con un dado, "esce un numero inferiore a 3": $\frac 26=\frac 13$.
- **Frequentista** (von Mises): $\ P(A)=\lim_{n \to \infty}\frac{f_A}n$, con $n$ il numero degli esperimenti. Non tutti gli esperimenti sono ripetibili.
- **Soggettiva** (De Finetti): probabilità attribuite con un criterio di **coerenza**, ovvero in modo tale che non sia possibile ottenere una vincita o una perdita certa.
- **Assiomatica** (Kolmogorov, 1933): non è una definizione operativa; vale sia in un approccio oggettivista sia in uno soggettivista.

## 2.4 Assiomi

> ❗ **Assiomi della Teoria della Probabilità (s. 51)**
>
> Una **distribuzione di probabilità** $P$ in uno spazio di campioni $S$ associa agli eventi numeri reali, soddisfacendo i seguenti assiomi. Siano $A$ e $B$ due eventi qualsiasi (sottoinsiemi di $S$):
>
> - **(A1)** $0 \leq P(A) \leq 1$
> - **(A2)** $P(S)=1$ e $P(\emptyset)=0$
> - **(A3)** $P(A \cup B)=P(A)+P(B)-P(A \cap B)$

**In forma logica** (s. 52)

- $P(A \vee B)=P(A)+P(B)-P(A \wedge B)$
- $A,B$ mutuamente esclusivi $\implies P(A \vee B)=P(A)+P(B)$
- $P(A \vee \neg A)=P(S)=1 \implies P(\neg A)=1-P(A)$
- La distribuzione è **uniforme** se tutti gli eventi (elementari) sono equiprobabili: $P(A)=\frac{|A|}{|S|}$

Es.: una carta da 52, asso o cuori: $\frac 4{52}+\frac{13}{52}-\frac 1{52}=\frac{16}{52}$.

## 2.5 Probabilità condizionata e indipendenza

Condizionare a $B$ significa restringersi agli esiti in cui $B$ si è verificato.

> ❓ **📝 All'esame: 5 volte, 5 appelli**
>
> *Definizione di probabilità condizionata*: 26/9/24, 29/9/26. *Definizione di eventi indipendenti*: 19/2/21, 20/2/25 C, 3/2/26 C. Sono definizioni pure: si prendono i punti pieni scrivendole con le ipotesi.

> 📝 **Definizione (s. 53)**
>
> La probabilità di un evento $A$, **condizionata** al verificarsi di un evento $B$ (non nullo) è definita come
>
> $$
> P(A|B)=\frac{P(A \wedge B)}{P(B)}
> $$
>
> Due eventi si dicono **indipendenti** se
>
> $$
> P(A|B)=P(A) \qquad P(B|A)=P(B)
> $$
>
> Quindi, se $A$ e $B$ sono indipendenti, $\ P(A \wedge B)=P(A) \cdot P(B)$.

*L'ultima formula*: $P(A)=P(A|B)=\frac{P(A \wedge B)}{P(B)} \implies P(A \wedge B)=P(A) \cdot P(B)$.

- Con un dado: $P(\text{2}|\text{pari})=\frac{1/6}{1/2}=\frac 13$, mentre $P(\text{pari}|\text{2})=1$.
- *21/7/2026*: due amici lanciano un dado a testa; stesso valore $\frac 16$; stesso valore due volte di seguito $\frac 16 \cdot \frac 16=\mathbf{\frac 1{36}}$.
- Indipendenti $\neq$ mutuamente esclusivi: se $A \cap B=\emptyset$ e $P(A),P(B)>0$ allora $P(A|B)=0 \neq P(A)$.
- **Lotto** (s. 54): un numero ritardatario non è più probabile. Con un dado $P([2,1,6])=P([3,3,3])=\frac 1{216}$.

## 2.6 Regola di Bayes

> ❓ **📝 All'esame: 3 volte, 3 appelli**
>
> Esercizio (17/2/21), *enunciare e dimostrare* (19/6/25 C), *descrivere formalmente* (29/9/26).

> ❗ **Regola di Bayes (s. 56)**
>
> $$
> P(B|A)=\frac{P(A|B) \cdot P(B)}{P(A)} \qquad (P(A),P(B) \neq 0)
> $$

**Dimostrazione.** Per definizione di probabilità condizionata

$$
P(A|B) \cdot P(B)=P(A \wedge B) \qquad P(B|A) \cdot P(A)=P(B \wedge A).
$$

Dal momento che $P(A \wedge B)=P(B \wedge A)$, $\ P(B|A) \cdot P(A)=P(A|B) \cdot P(B)$. Si divide per $P(A)$. ∎

**Diagnosi** (s. 57): dall'effetto $S$ si risale alla causa $E$. Con $P(E)=\frac 1{10}$, $P(S)=\frac 4{10}$, $P(S|E)=\frac 7{10}$:

$$
P(E|S)=\frac{P(S|E) \cdot P(E)}{P(S)}=\frac{\frac 7{10} \cdot \frac 1{10}}{\frac 4{10}}=\frac 7{40}
$$

**Esempio (17/2/2021; s. 94).** *Tra chi ha un portatile, 1 su 10 è informatico e 1 su 20 usa Linux; tra gli informatici 4 su 10 usano Linux. Giovanni usa Linux: è informatico?* Dati: $P(I)=\frac 1{10}$, $P(L)=\frac 1{20}$, $P(L|I)=\frac 4{10}$.

$$
P(I|L)=\frac{P(L|I) \cdot P(I)}{P(L)}=\frac{\frac 4{10} \cdot \frac 1{10}}{\frac 1{20}}=\mathbf{\frac 8{10}}
$$

## 2.7 Teorema della probabilità totale

> ❓ **📝 All'esame: 2 volte (20/2/24 B, 19/6/25 B)**
>
> Sempre *scelgo a caso una di due urne (o mazzi) e poi estraggo da quella*.

> ❗ **Teorema (Probabilità Totale) (s. 58)**
>
> Sia $A$ un evento e siano $B_1,B_2,\dots,B_n$ $n$ eventi **mutuamente esclusivi**, tali che $P(B_i) \neq 0$ per ogni $i$ ed inoltre $P(B_1 \vee B_2 \vee \dots \vee B_n)=1$, ovvero gli eventi sono **esaustivi**. Allora
>
> $$
> P(A)=P(A|B_1)P(B_1)+\dots+P(A|B_n)P(B_n)=\sum_{i=1}^n P(A|B_i)P(B_i)
> $$

**Dimostrazione** (s. 59).

1. Gli eventi $B_i$ sono esaustivi, quindi almeno uno di loro si deve verificare: se $A$ si verifica, ci sarà un evento $B_j$ che anche si verifica.
2. Gli eventi $B_i$ sono mutuamente esclusivi, quindi $P(A)=P(A \wedge B_1)+\dots+P(A \wedge B_n)$.
3. Dalla definizione di probabilità condizionata, per ogni $i$, $P(A \wedge B_i)=P(A|B_i) \cdot P(B_i)$. Si sostituisce nella 2. ∎

**Esempi**

- *20/2/2024 B*, dispari da 1 a 9 in un'urna, pari da 2 a 10 nell'altra; urna a caso, pallina a caso: prima? $\ \frac 35 \cdot \frac 12+\frac 15 \cdot \frac 12=\mathbf{\frac 25}$.
- *19/6/2025 B*, 40 carte in due mazzi da 20, con 8 e 4 figure: figura? $\ \frac 8{20} \cdot \frac 12+\frac 4{20} \cdot \frac 12=\mathbf{\frac 3{10}}$.
- *s. 60*, $M_1$ con 30 carte e 3 assi, $M_2$ con 22 carte e 1 asso: $\ \frac 1{10} \cdot \frac 12+\frac 1{22} \cdot \frac 12=\frac 1{20}+\frac 1{44}=\mathbf{\frac 4{55}}$, e **non** $\frac 4{52}$: i mazzi hanno dimensioni diverse e le carte non sono equiprobabili.

## 2.8 Problemi d'urna

> 📝 **Definizione (s. 61-62)**
>
> Tutti gli eventi che si possono formalizzare come "Estraiamo una o più palline numerate, da una o più urne" vengono detti **problemi d'urna** (lancio di dadi, numeri del lotto). Si classificano con 2 criteri:
>
> - estrazioni **ordinate** oppure no;
> - estrazione **con reinserimento** oppure no.

> ❓ **📝 All'esame: 14 volte urne, 11 volte dadi, 7 volte carte**
>
> Insieme coprono quasi tutti gli esercizi di probabilità. Le varianti più frequenti sono "due numeri primi", "colori tutti diversi", "stesso colore" per le urne; "somma prima", "primo lancio maggiore del secondo", "valori tutti diversi" per i dadi; "uno per seme", "almeno un asso" per le carte.

Casi totali estraendo $k$ palline da un'urna che ne contiene $n$ (s. 63):

|  | Con reinserimento | Senza reinserimento |
| --- | --- | --- |
| **Ordine importante** | $D^r_{n,k}=n^k$ | $D_{n,k}=\frac{n!}{(n-k)!}$ |
| **Ordine non importante** | $C^r_{n,k}=\frac{(n+k-1)!}{k!\,(n-1)!}$ | $C_{n,k}=\binom nk$ |

Le estrazioni sono indipendenti solo **con** reinserimento (la s. 61 lo dice in generale).

> ⚠️ **⚠️ Il caso in basso a sinistra non va usato per le probabilità**
>
> Con reinserimento e senza ordine i risultati **non sono equiprobabili**. Con due dadi le coppie non ordinate sono 21, ma $\{1,1\}$ ha probabilità $\frac 1{36}$ e $\{1,2\}$ ha $\frac 2{36}$. Con i dadi si contano sempre i casi **ordinati**: 36 con due, 216 con tre. Senza reinserimento invece vanno bene sia le disposizioni sia le combinazioni, purché si usi lo stesso conteggio **sopra e sotto**.

### Urne

Due metodi: contare (favorevoli su totali) o moltiplicare estrazione per estrazione. Usate l'uno per verificare l'altro.

**Senza reinserimento**

- *31/1/2025 B*, da 1 a 20, 2 estratte, entrambe prime (8 primi): $\ \frac{\binom 82}{\binom{20}2}=\frac{28}{190}=\mathbf{\frac{14}{95}}$. Oppure $\frac 8{20} \cdot \frac 7{19}$.
- *16/4/2025*, 5 bianche, 5 blu, 5 nere, 3 estratte, una per colore: $\ \frac{5 \cdot 5 \cdot 5}{\binom{15}3}=\frac{125}{455}=\mathbf{\frac{25}{91}}$. Oppure $\frac{10}{14} \cdot \frac 5{13}$.
- *3/2/2026 A*, 5 bianche e 5 nere, 2 estratte, stesso colore: $\ 1-\frac 59=\mathbf{\frac 49}$. Oppure $\frac{\binom 52+\binom 52}{\binom{10}2}=\frac{20}{45}$.
- *20/2/2025 A*, 10 bianche e 10 nere, 5 estratte, 2 bianche e 3 nere: $\ \frac{\binom{10}2\binom{10}3}{\binom{20}5}=\frac{45 \cdot 120}{15504} \approx \mathbf{0{,}35}$.
- *24/2/2026 B*, da 1 a 10, 2 estratte, entrambe prime o entrambe non prime: $\ \frac{\binom 42+\binom 62}{\binom{10}2}=\frac{6+15}{45}=\mathbf{\frac 7{15}}$.
- *20/2/2024 C*, da 1 a 7, 2 estratte, una è la 1: $\ \frac 6{\binom 72}=\mathbf{\frac 27}$. Oppure $\frac 17+\frac 67 \cdot \frac 16$.
- *3/2/2026 B*, da 1 a 8, 3 estratte, c'è la 1 ma non la 8: $\ \frac{\binom 62}{\binom 83}=\mathbf{\frac{15}{56}}$.
- *20/2/2025 B*, da 1 a 8 tutte estratte, la 8 tra le prime quattro e la 1 tra le ultime quattro: $\ \frac{\binom 63}{\binom 84}=\frac{20}{70}=\mathbf{\frac 27}$.
- *12/9/2024*, 14 numeri $5,7,11,13,17,19,29,31,41,43,59,61,71,73$, 2 estratti, primi gemelli: $\ \frac 7{\binom{14}2}=\mathbf{\frac 1{13}}$.

**Con reinserimento**

- *29/6/2022 A*, 20 palline di cui 4 bianche, 2 estrazioni. Con $p=\frac 15$: due bianche $\frac 15 \cdot \frac 15=\mathbf{\frac 1{25}}$; nessuna $\frac 45 \cdot \frac 45=\mathbf{\frac{16}{25}}$; una sola $\mathbf 2 \cdot \frac 15 \cdot \frac 45=\mathbf{\frac 8{25}}$ (i due ordini). Somma 1 ✓
- *29/4/2026*, da 1 a 10, 5 estrazioni, mai un primo: $\ \left(\frac 6{10}\right)^5=\frac{243}{3125} \approx \mathbf{0{,}078}$.

**Due urne**

- *30/3/2026*, una con 1, 2, 3 e una con 4, 5, 6, 7, una pallina da ciascuna, somma prima: $(1,4),(1,6),(2,5),(3,4)$, $\ \frac 4{12}=\mathbf{\frac 13}$.

### Dadi

Due dadi: 36 casi **ordinati**; tre dadi: 216.

| Somma | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coppie su 36 | 1 | 2 | 3 | 4 | 5 | 6 | 5 | 4 | 3 | 2 | 1 |

- *17/2/2021, 27/3/2024 C, 4/12/2024 A*, il primo maggiore del secondo: $\ \frac{0+1+2+3+4+5}{36}=\frac{15}{36}=\mathbf{\frac 5{12}}$.
- *4/7/2025 C; s. 95*, somma prima (2, 3, 5, 7, 11): $\ \frac{1+2+4+6+2}{36}=\mathbf{\frac 5{12}}$.
- *9/9/2026*, somma 6 e somma 8: entrambe $\mathbf{\frac 5{36}}$.
- *27/3/2024 B*, somma potenza di 2 (2, 4, 8): $\ \frac{1+3+5}{36}=\mathbf{\frac 14}$.
- *27/3/2024 A*, un dado normale e uno con facce da 11 a 16, somma prima (13, 17, 19): per ogni valore $x$ del primo le somme $x+11,\dots,x+16$ contengono esattamente 2 primi, $\ \frac{12}{36}=\mathbf{\frac 13}$.
- *20/2/2024 A, 29/9/2026*, tre dadi tutti diversi: $\ \frac{6 \cdot 5 \cdot 4}{216}=\mathbf{\frac 59}$. Almeno due uguali: $1-\frac 59=\frac 49$.
- *4/7/2025 A*, tre lanci, l'insieme dei valori è $\{2,3,5\}$: $\ \frac{3!}{6^3}=\mathbf{\frac 1{36}}$.

### Carte

Mazzo **siciliano**: 40 carte, 4 semi da 10, 3 figure per seme.

- *20/2/2025 C*, 4 carte di semi diversi: $\ \frac{10^4}{\binom{40}4}=\frac{10000}{91390} \approx \mathbf{0{,}109}$. Oppure $\frac{30}{39} \cdot \frac{20}{38} \cdot \frac{10}{37}$.
- *19/6/2025 A*, 12 carte, 3 per seme, 4 di semi diversi: $\ \frac{3^4}{\binom{12}4}=\frac{81}{495}=\mathbf{\frac 9{55}}$.
- *31/1/2025 C*, 4 carte dello stesso valore: $\ \frac{10}{\binom{40}4}=\mathbf{\frac 1{9139}}$.
- *3/2/2026 C*, **almeno** un asso in 4 carte: $\ 1-\frac{\binom{36}4}{\binom{40}4} \approx \mathbf{0{,}355}$.
- *29/6/2022 B*, re e donna dello stesso seme in 2 carte: $\ \frac 4{\binom{40}2}=\mathbf{\frac 1{195}}$.
- *31/1/2025 A*, la stessa carta da due mazzi: $\ \frac{40}{40 \cdot 40}=\mathbf{\frac 1{40}}$.

### Gruppi di persone

- *19/6/2025 C*, 5 nate in Sicilia, 4 nel resto d'Italia, 3 all'estero, 3 scelte, stessa caratteristica: $\ \frac{\binom 53+\binom 43+\binom 33}{\binom{12}3}=\frac{15}{220}=\mathbf{\frac 3{44}}$.
- *4/12/2024 B*, 10 scelti su 57 prenotati, ci sono anch'io: $\ \frac{\binom{56}9}{\binom{57}{10}}=\mathbf{\frac{10}{57}}$.

### Codice PIN in tre tentativi

(s. 64; uscito il **26/9/2024**) PIN di 5 cifre: $10^5$ codici. Probabilità di sbagliare tutti e 3 i tentativi (senza ripetere codici già provati):

$$
\frac{10^5-1}{10^5} \cdot \frac{10^5-2}{10^5-1} \cdot \frac{10^5-3}{10^5-2}=\frac{10^5-3}{10^5}
$$

Probabilità di indovinare entro i primi tre: $\ 1-\frac{10^5-3}{10^5}=\mathbf{\frac 3{10^5}}$.

### Galileo e il Granduca

(s. 65-67) Con 3 dadi 9 e 10 si ottengono entrambi in 6 modi, ma i modi non sono equiprobabili: tre numeri diversi danno $3!=6$ triple, due uguali 3, tre uguali 1.

| Somma | Modi | Triple | Probabilità |
| --- | --- | --- | --- |
| 10 | 1+3+6, 1+4+5, 2+3+5; 2+2+6, 2+4+4, 3+3+4 | $3 \cdot 6+3 \cdot 3=27$ | $\frac{27}{216}=\frac 18$ |
| 9 | 1+2+6, 1+3+5, 2+3+4; 1+4+4, 2+2+5; 3+3+3 | $3 \cdot 6+2 \cdot 3+1=25$ | $\frac{25}{216}$ |

(La s. 66 scrive $\frac{27}{216}=\frac 16$: è $\frac 18$.)

### Il paradosso del compleanno

*(Mai uscito.)* Quante persone servono perché la probabilità che 2 facciano il compleanno lo stesso giorno superi $\frac 12$? Con più di 366 è certo (Pigeonhole); ne bastano **23**. (s. 68)

**Con i mesi** (s. 69-71): 3 persone in mesi diversi $\frac{12 \cdot 11 \cdot 10}{12^3} \approx 0{,}76$; 4 persone $0{,}57$; 5 persone $0{,}38$. Da 5 in poi conviene scommettere sulla coincidenza.

**Con i giorni** (s. 73-75): probabilità che $p$ persone siano nate tutte in giorni diversi

$$
P_d(p)=\frac{p!\,\binom{366}p}{366^p}=\frac{365 \cdot 364 \cdots (366-p+1)}{366^{p-1}} \qquad P_d(p+1)=\frac{366-p}{366} \cdot P_d(p)
$$

e di almeno una coincidenza $P(p)=1-P_d(p)$: $0{,}12$ per $p=10$, $0{,}41$ per $p=20$, $0{,}51$ per $p=23$ (la slide ha 0,52 per gli arrotondamenti).

## 2.9 Esercizi svolti

- **Monete** (s. 76), $A$ ne lancia una, $B$ due; $A$ ottiene più teste solo con $T$ e $CC$: $\ \frac 12 \cdot \frac 14=\mathbf{\frac 18}$.
- **Tre carte crescenti** (s. 77), 3 carte in sequenza da 10 numerate: $3!$ ordini equiprobabili, uno crescente, $\mathbf{\frac 16}$.
- **Da moneta truccata a moneta equa** (s. 78-80), $P(T)=p$ con $0<p<1$:

```javascript
Moneta_non_truccata
while (1) do
    x = Lancio_moneta_falsa;
    y = Lancio_moneta_falsa;
    if x ≠ y return x;
end_while
```

$P(x=T,y=C)=p(1-p)=(1-p)p=P(x=C,y=T)$, quindi, dato che il ciclo termina, $P(T)=\frac{p(1-p)}{2p(1-p)}=\frac 12$.

## 2.10 Variabili casuali e valore atteso

> ❓ **📝 All'esame: 4 volte, 4 appelli**
>
> Dado con facce $2,4,8,16,32,64$ (17/2/21); somma di due dadi, uno con facce da 11 a 16 (27/3/24 A); **massimo** di due dadi (4/7/25 B); somma di 6 dadi (24/2/26 A).

> 📝 **Definizione (s. 81)**
>
> Una **variabile casuale** è una funzione $X$ che associa un numero reale ad un evento. Definiamo quindi un evento come il fatto che la variabile $X$ assume un valore $x$, ovvero $X=x$. Il **valore medio** o **valore atteso** di una variabile casuale $X$ è
>
> $$
> E[X]=\sum_x x \cdot P[X=x]
> $$

Un dado: $E[X]=\frac{1+2+3+4+5+6}6=3{,}5$. *17/2/2021*: $\frac{2+4+8+16+32+64}6=\mathbf{21}$.

> ❗ **Linearità (s. 82)**
>
> Se abbiamo due variabili casuali $X$ e $Y$ e consideriamo la variabile casuale "somma" $X+Y$ allora $\ E[X+Y]=E[X]+E[Y]$. (Anche se non sono indipendenti.)

- Due dadi: $3{,}5+3{,}5=7$.
- *24/2/2026 A*, somma di 6 dadi: $6 \cdot 3{,}5=\mathbf{21}$.
- *27/3/2024 A*, un dado normale e uno da 11 a 16: $3{,}5+13{,}5=\mathbf{17}$.

**Massimo di due dadi (4/7/2025 B; s. 83).** Massimo $\leq m$: $m^2$ coppie. Massimo $=m$: $m^2-(m-1)^2=2m-1$.

| Massimo | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Coppie su 36 | 1 | 3 | 5 | 7 | 9 | 11 |

$$
E[X]=\frac{6 \cdot 11+5 \cdot 9+4 \cdot 7+3 \cdot 5+2 \cdot 3+1}{36}=\frac{161}{36} \approx \mathbf{4{,}47}
$$

*Conviene scommettere che il massimo sia maggiore di 4?* Sì, perché $P(X>4)=\frac{9+11}{36}=\frac 59>\frac 12$ (conta questa probabilità, non il valore atteso).

## 2.11 Prova di Bernoulli

> ❓ **📝 All'esame: 2 volte (19/2/21, 30/3/26)**
>
> *Descrivere la prova di Bernoulli* (2026: definizione, indipendenza e $E[X]=\frac 1p$). Nel 2021: con probabilità di vincita 1 su 100000, quanti biglietti in media per vincere? **100000**.

> 📝 **Definizione (s. 84-85)**
>
> Una **prova di Bernoulli** (o prova binomiale) è un esperimento probabilistico che ha esattamente due risultati: successo o fallimento. **Successo** con probabilità $p$, **insuccesso** con probabilità $q=1-p$. Tutti i tentativi sono indipendenti l'uno dall'altro e la probabilità di successo rimane costante $p$.

> ❗ **Teorema (s. 85-86)**
>
> Se $X$ è la variabile casuale che tiene conto del numero di tentativi di una prova di Bernoulli per ottenere un successo, il valore atteso è $\displaystyle E[X]=\frac 1p$.

**Dimostrazione.** $P[X=k]=q^{k-1}p$: i primi $k-1$ falliscono e il $k$-esimo riesce. Quindi

$$
E[X]=1 \cdot p+2qp+3q^2p+\dots=\sum_{k=1}^\infty kq^{k-1}p=\frac pq\sum_{k=0}^\infty kq^k.
$$

Per $q<1$, $\ \sum_{k=0}^\infty q^k=\frac 1{1-q}$, da cui (derivando e moltiplicando per $q$) $\ \sum_{k=0}^\infty kq^k=\frac q{(1-q)^2}$. Allora

$$
E[X]=\frac pq \cdot \frac q{(1-q)^2}=\frac p{p^2}=\frac 1p. \qquad ∎
$$

Esempi (s. 86): testa 2 lanci; un 6 con un dado 6 lanci; un asso da un mazzo siciliano rimettendo la carta $\frac{40}4=10$ estrazioni. Moneta truccata (s. 87): cicli attesi $\frac 1{2p(1-p)}$.

## 2.12 Legge dei Grandi Numeri

> ❗ **Legge dei Grandi Numeri, o teorema di Bernoulli (s. 88)**
>
> La media dei risultati ottenuti dopo un grande numero di tentativi si avvicina al valore medio atteso e, in effetti, lo eguaglia "al limite".

Vale solo su "grandi numeri": "il 6 non è uscito dopo 100 lanci, è più probabile che esca al lancio 101" è un ragionamento **sbagliato**.

## 2.13 Problemi risolti

- **Tre assi da 52 carte** (s. 89): $\ \frac{\binom 43}{\binom{52}3}=\frac 4{22100}=\frac 1{5525}$, oppure $\frac 4{52} \cdot \frac 3{51} \cdot \frac 2{50}$; tentativi attesi 5525.
- **Poker d'assi servito** (s. 90): $\ \frac{48}{\binom{52}5}=\frac{48}{2\,598\,960}$, in media 54145 mani.
- **Scala reale servita** (s. 91): 10 scale per seme, $\frac{40}{2\,598\,960}$, in media 64974 mani. (Le slide: 55 e 66 mila, da probabilità arrotondate.)
- **Due palline di colore diverso con reinserimento** (s. 92), 3 bianche e 2 nere: $\ \frac 35 \cdot \frac 25+\frac 25 \cdot \frac 35=\frac{12}{25}$; prove attese $\frac{25}{12}$.
- **Lotto** (s. 93), 5 palline da 90, esce l'1: $\ \frac{\binom{89}4}{\binom{90}5}=\frac 5{90}=\frac 1{18}$; in media 18 estrazioni.

## 2.14 Esercizi

**Gruppo I** (s. 94)

1. 2 rosse, 3 verdi, 2 bianche; 2 estratte senza reimmissione: nessuna bianca? *(uscito il 19/2/21)*
2. Dado con facce 2, 4, 8, 16, 32, 64: valore atteso? *(uscito il 17/2/21)*
3. Tra chi ha un portatile, 1 su 10 è informatico e 1 su 20 ha Linux. Tra gli informatici, 4 su 10 hanno Linux. Giovanni ha Linux: probabilità che sia informatico? *(uscito il 17/2/21)*
4. 6 rosse, 5 verdi, 4 bianche; 3 estratte senza reintroduzione: tutte dello stesso colore?
5. 3 rosse, 3 bianche, 4 verdi; 3 estratte: almeno 2 dello stesso colore?
6. 15 studenti, 8 nati in Italia e 7 all'estero; ne scelgo 3: almeno uno per tipo?

> ✅ **✏️ Soluzione**
>
> 1. Le due palline vanno scelte tra le 5 non bianche: $\frac{\binom 52}{\binom 72}=\mathbf{\frac{10}{21}}$.
> 2. $\frac{126}6=\mathbf{21}$.
> 3. Bayes: $\frac{0{,}4 \cdot 0{,}1}{0{,}05}=\mathbf{\frac 45}$ (paragrafo 2.6).
> 4. $\frac{\binom 63+\binom 53+\binom 43}{\binom{15}3}=\frac{20+10+4}{455}=\mathbf{\frac{34}{455}}$.
> 5. Complementare, tutte diverse: $\frac{3 \cdot 3 \cdot 4}{\binom{10}3}=\frac{36}{120}$. Risposta $1-\frac 3{10}=\mathbf{\frac 7{10}}$.
> 6. Complementare, tutti dello stesso tipo: $\frac{\binom 83+\binom 73}{455}=\frac{56+35}{455}=\frac 15$. Risposta $\mathbf{\frac 45}$.

**Gruppo II** (s. 95)

1. 70% ragazzi, 30% ragazze. Voto massimo: 20% dei ragazzi, 40% delle ragazze. Dato un esame col voto massimo, probabilità che sia di una ragazza ($x$) o di un ragazzo ($y$)?
2. Due dadi: la somma è un primo? *(uscito il 4/7/25 C)*
3. 10 palline numerate da 1 a 10, 3 estratte: almeno 2 numeri primi?
4. 8 bianche, 3 rosse, 1 verde; 3 estratte: tutte bianche? Nessuna bianca?
5. 9 palline numerate da 1 a 9, 2 estratte: numeri coprimi?
6. 12 persone: 3 di Siracusa, 4 di Messina, 5 di Catania; ne scelgo 2: stessa provincia?

> ✅ **✏️ Soluzione**
>
> 1. Probabilità totale: $0{,}2 \cdot 0{,}7+0{,}4 \cdot 0{,}3=0{,}26$. Bayes: $x=\frac{0{,}12}{0{,}26}=\mathbf{\frac 6{13}}$, $y=\frac{0{,}14}{0{,}26}=\mathbf{\frac 7{13}}$.
> 2. $\mathbf{\frac 5{12}}$ (paragrafo 2.8).
> 3. Primi: $2,3,5,7$. $\frac{\binom 42 \cdot 6+\binom 43}{\binom{10}3}=\frac{36+4}{120}=\mathbf{\frac 13}$.
> 4. Tutte bianche: $\frac{\binom 83}{\binom{12}3}=\frac{56}{220}=\mathbf{\frac{14}{55}}$. Nessuna: $\frac{\binom 43}{220}=\mathbf{\frac 1{55}}$. Non sono complementari.
> 5. Le coppie sono $\binom 92=36$. Non coprime: le 6 tra i pari $\{2,4,6,8\}$, più $\{3,6\},\{3,9\},\{6,9\}$, in tutto 9. Risposta $\frac{27}{36}=\mathbf{\frac 34}$.
> 6. $\frac{\binom 32+\binom 42+\binom 52}{\binom{12}2}=\frac{3+6+10}{66}=\mathbf{\frac{19}{66}}$.

**Gruppo III** (s. 96)

1. 11 persone: 3 mancini, 2 ambidestri, gli altri destrorsi. Ne scelgo 2: stessa caratteristica?
2. 2 bianche, 2 verdi, 2 rosse, 2 nere; 4 estratte: 4 colori diversi?
3. 10 carte: 2 cuori, 2 quadri, 3 picche, 3 fiori; 2 a caso: stesso seme?
4. 3 dadi: tutti uguali?
5. 9 palline da 1 a 9, 2 estratte in ordine $x_1$, $x_2$: $10x_1+x_2$ è multiplo di 9?
6. $\frac 12$ degli studenti UNICT risiede in provincia di CT e $\frac 13$ di questi a Catania: probabilità che uno studente a caso risieda a Catania?

> ✅ **✏️ Soluzione**
>
> 1. I destrorsi sono 6. $\frac{3+1+15}{\binom{11}2}=\mathbf{\frac{19}{55}}$.
> 2. Uno per colore: $\frac{2^4}{\binom 84}=\frac{16}{70}=\mathbf{\frac 8{35}}$.
> 3. $\frac{1+1+3+3}{\binom{10}2}=\mathbf{\frac 8{45}}$.
> 4. $\frac 6{216}=\mathbf{\frac 1{36}}$.
> 5. Per il criterio del 9 serve $9 \mid (x_1+x_2)$. La somma va da 3 a 17, quindi deve essere 9: $(1,8),(2,7),\dots,(8,1)$, 8 coppie ordinate su $9 \cdot 8=72$. $\mathbf{\frac 19}$.
> 6. $P(\text{Catania})=P(\text{Catania}|\text{prov.}) \cdot P(\text{prov.})=\frac 13 \cdot \frac 12=\mathbf{\frac 16}$.

---

# 3. Caso studio: paradossi probabilistici

*(Mai usciti nei 38 compiti.)* Il calcolo corretto contraddice l'intuizione. (s. 98-99) L'errore comune è "restano due possibilità, quindi 50 e 50": due possibilità non sono per forza equiprobabili.

## 3.1 I due bambini

Il professore ha due bambini; **non sono due femmine**. Probabilità che siano entrambi maschi? (s. 100-101)

$$
S=\{FF,FM,MF,MM\} \to \{FM,MF,MM\} \implies P=\mathbf{\tfrac 13}
$$

(La slide dichiara equivalente *incontrare* il professore con un figlio maschio. Se il figlio è scelto a caso tra i due, Bayes dà invece $\frac 12$. La risposta attesa è $\frac 13$.)

## 3.2 Le tre carte (o le tre scatole)

Carte: $R$ rossa su entrambi i lati, $B$ bianca su entrambi, $M$ mista. Ne pesco una e vedo un lato rosso: è rosso anche il lato nascosto? (s. 102-103) Gli esiti equiprobabili sono i **6 lati**. Quelli rossi sono $R_a,R_b,M_a$, e in 2 casi su 3 il lato nascosto è rosso: $\mathbf{\frac 23}$. Identico con tre scatole oro-oro, argento-argento, oro-argento.

## 3.3 I tre prigionieri

Uno tra $A$, $B$, $C$ è graziato a caso. $A$ chiede al carceriere il nome di uno tra $B$ e $C$ che sarà giustiziato; risponde "$B$" (evento $b$). (s. 104-106)

$$
P(b|A)=\tfrac 12,\quad P(b|B)=0,\quad P(b|C)=1 \implies P(b)=\tfrac 12 \cdot \tfrac 13+0+1 \cdot \tfrac 13=\tfrac 12
$$

$$
P(A|b)=\frac{\frac 12 \cdot \frac 13}{\frac 12}=\mathbf{\tfrac 13} \qquad P(C|b)=\frac{1 \cdot \frac 13}{\frac 12}=\mathbf{\tfrac 23}
$$

$A$ non guadagna nulla; $C$ passa a $\frac 23$.

## 3.4 Monty Hall

Tre porte, un'automobile e due capre. Scelgo la porta 1; il presentatore, che **sa** dov'è l'auto, apre la 3 e mostra una capra. Conviene cambiare? (s. 107-108) **Sì**: cambiando si vince esattamente quando la prima scelta era sbagliata, cioè con probabilità $\frac 23$.

| Auto dietro | Il presentatore apre | Se resti | Se cambi |
| --- | --- | --- | --- |
| 1 | 2 o 3 | vinci | perdi |
| 2 | 3 | perdi | vinci |
| 3 | 2 | perdi | vinci |

**Se il presentatore apre a caso** (s. 109) e trova una capra dietro la 3, con $A_i$ = "l'auto è dietro la porta $i$":

$$
P(A_1|\neg A_3)=\frac{P(\neg A_3|A_1) \cdot P(A_1)}{P(\neg A_3)}=\frac{1 \cdot \frac 13}{\frac 23}=\frac 12 \quad \text{: cambiare è indifferente}
$$

(Nella simulazione della s. 108 si deve contare in quante delle 300 partite l'**automobile**, non "la capra", non si trova dietro la porta 1: circa 200.)

> 📝 **Simulazione in C**
>
> ```c
> #include <stdio.h>
> #include <stdlib.h>
> #include <time.h>
>
> int main(void) {
>     int n = 300000, vinceCambiando = 0;
>     srand(time(NULL));
>     for (int i = 0; i < n; i++) {
>         int auto_ = rand() % 3 + 1;            // porta con l'automobile
>         int aperta;                            // scelta iniziale: porta 1
>         if (auto_ == 2)      aperta = 3;
>         else if (auto_ == 3) aperta = 2;
>         else                 aperta = rand() % 2 + 2;
>         int nuova = 5 - aperta;                // la porta rimasta tra 2 e 3
>         if (nuova == auto_) vinceCambiando++;
>     }
>     printf("%f\n", (double) vinceCambiando / n);   // circa 0.667
>     return 0;
> }
> ```

## 3.5 Domanda finale: le 10 buste

(s. 110) 10 buste, una con il premio, io ho la 1.

1. La scambio con tutte le altre 9? Sì: $\frac 9{10}$ contro $\frac 1{10}$.
2. Chi sa dov'è il premio apre 8 delle altre 9, tutte vuote. Scambio con quella rimasta? **Sì**, ancora $\frac 9{10}$: è il Monty Hall con 10 porte. Se fossero state aperte a caso, $\frac 12$ e $\frac 12$.

---

Prossima parte: SD4 - Grafi e Alberi
