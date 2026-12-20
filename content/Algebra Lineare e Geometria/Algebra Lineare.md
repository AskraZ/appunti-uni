---
title: "Algebra Lineare"
---

*Importata dal vault Obsidian.*

# Strutture algebriche

## Operazioni e strutture
Sugli insiemi numerici $\mathbb{Z}$ (interi), $\mathbb{Q}$ (razionali) e $\mathbb{R}$ (reali) sappiamo eseguire delle operazioni, come l'addizione e la moltiplicazione: a una coppia di numeri associano un altro numero. L'algebra lineare parte proprio dall'astrarre questa idea, per poterla applicare a oggetti diversi dai numeri, come le matrici e i vettori.

Per parlare di coppie serve il **prodotto cartesiano**: dati due insiemi $A$ e $B$,
$$A\times B=\{(a,b)\mid a\in A,\ b\in B\}$$
è l'insieme delle coppie ordinate con il primo elemento in $A$ e il secondo in $B$. Ad esempio, se $A=\{1,2\}$ e $B=\{2,3,4\}$, allora $A\times B=\{(1,2),(1,3),(1,4),(2,2),(2,3),(2,4)\}$.

Si chiama **operazione binaria interna** su un insieme $A$ una funzione $A\times A\to A$, che a ogni coppia di elementi di $A$ associa un elemento di $A$. Invece di scrivere $f((a,b))$ si usa una notazione come $a*b$. Un insieme dotato di una o più operazioni si chiama **struttura algebrica**; un insieme con una sola operazione binaria interna si chiama **gruppoide** e si indica con $(A,*)$.

## Semigruppi, monoidi, gruppi
Le strutture algebriche si classificano in base alle proprietà di cui godono le loro operazioni.

L'operazione $*$ gode della **proprietà associativa** se
$$(a*b)*c=a*(b*c)\qquad\forall a,b,c\in A$$
cioè se, operando su tre elementi, non conta da quali due si comincia. Ad esempio $(2\cdot3)\cdot4=2\cdot(3\cdot4)=24$. Un gruppoide con operazione associativa si chiama **semigruppo**.

Un elemento $e\in A$ si dice **elemento neutro** se
$$a*e=e*a=a\qquad\forall a\in A$$
cioè se operando con $e$ non cambia nulla. Per l'addizione tra interi è lo 0, per la moltiplicazione è l'1.

**Proposizione.** L'elemento neutro, se esiste, è unico.

**Dimostrazione.** Siano $e$ ed $e'$ due elementi neutri, e consideriamo $e*e'$. Poiché $e'$ è neutro, $e*e'=e$; poiché $e$ è neutro, $e*e'=e'$. Quindi $e=e'$. $\square$

Un semigruppo dotato di elemento neutro si chiama **monoide**. Ad esempio $(\mathbb{Z},+)$ è un monoide con elemento neutro 0, e $(\mathbb{Z},\cdot)$ è un monoide con elemento neutro 1.

In un monoide con elemento neutro $e$, un elemento $a$ si dice **invertibile** se esiste $\bar a\in A$ tale che
$$a*\bar a=\bar a*a=e$$
e $\bar a$ si chiama **inverso** di $a$. Nel monoide $(\mathbb{Z},+)$ il numero 2 è invertibile, con inverso $-2$, perché $2+(-2)=0$. Nel monoide $(\mathbb{Z},\cdot)$, invece, 2 non è invertibile, perché non esiste un intero $x$ con $2x=1$; lo diventa nel monoide $(\mathbb{Q},\cdot)$, dove il suo inverso è $\frac{1}{2}$.

**Proposizione.** In un monoide, se un elemento è invertibile, il suo inverso è unico.

**Dimostrazione.** Siano $\bar a$ e $\bar{\bar a}$ due inversi di $a$. Per la proprietà associativa
$$(\bar a*a)*\bar{\bar a}=\bar a*(a*\bar{\bar a})$$
Il primo membro vale $e*\bar{\bar a}=\bar{\bar a}$, il secondo $\bar a*e=\bar a$. Quindi $\bar a=\bar{\bar a}$. $\square$

Grazie all'unicità si può usare il simbolo $a^{-1}$ per l'inverso di $a$.

**Proposizione.** In un monoide, se $a$ e $b$ sono invertibili, anche $a*b$ lo è, e
$$(a*b)^{-1}=b^{-1}*a^{-1}$$

**Dimostrazione.** Basta verificare che $b^{-1}*a^{-1}$ soddisfa la definizione di inverso di $a*b$. Usando l'associatività,
$$(a*b)*(b^{-1}*a^{-1})=a*(b*b^{-1})*a^{-1}=a*e*a^{-1}=a*a^{-1}=e$$
e analogamente $(b^{-1}*a^{-1})*(a*b)=b^{-1}*(a^{-1}*a)*b=b^{-1}*b=e$. $\square$

Si noti l'inversione dell'ordine: è come togliersi calze e scarpe, che si tolgono nell'ordine opposto a quello in cui si sono messe. L'ordine conta quando l'operazione non è commutativa, come accadrà per il prodotto tra matrici.

Un monoide in cui **ogni** elemento è invertibile si chiama **gruppo**. L'operazione si dice **commutativa** se $a*b=b*a$ per ogni $a,b$, e un gruppo con operazione commutativa si chiama **gruppo abeliano**.

Ad esempio $(\mathbb{Z},+)$, $(\mathbb{Q},+)$ e $(\mathbb{R},+)$ sono gruppi abeliani. $(\mathbb{Z},\cdot)$ e $(\mathbb{Q},\cdot)$ sono monoidi ma non gruppi (in $\mathbb{Q}$ lo 0 non è invertibile rispetto al prodotto), mentre $(\mathbb{Q}\setminus\{0\},\cdot)$ e $(\mathbb{R}\setminus\{0\},\cdot)$ sono gruppi abeliani.

## Anelli, corpi e campi
Consideriamo ora una struttura con **due** operazioni, $(A,+,\cdot)$, che chiamiamo somma e prodotto. Si dice che è un **anello** se:
1. $(A,+)$ è un gruppo abeliano
2. $(A,\cdot)$ è un semigruppo
3. valgono le proprietà distributive del prodotto rispetto alla somma:
$$a\cdot(b+c)=a\cdot b+a\cdot c\qquad(a+b)\cdot c=a\cdot c+b\cdot c$$

L'elemento neutro della somma si indica con $0$ e si chiama **zero**; l'inverso di $a$ rispetto alla somma si indica con $-a$ e si chiama **opposto**. Se esiste l'elemento neutro del prodotto, lo si indica con $1$ e lo si chiama **unità**, e l'anello si dice **unitario**; l'inverso di $a$ rispetto al prodotto, se esiste, si indica con $a^{-1}$.

**Proposizione.** In un anello, $a\cdot0=0\cdot a=0$ per ogni $a$.

**Dimostrazione.** Poiché $0=0+0$, per la proprietà distributiva $a\cdot0=a\cdot(0+0)=a\cdot0+a\cdot0$. Sommando a entrambi i membri l'opposto di $a\cdot0$ si ottiene $0=a\cdot0$. Analogamente si prova $0\cdot a=0$. $\square$

Di conseguenza, in un anello unitario lo zero non è mai invertibile rispetto al prodotto, tranne nel caso banale $A=\{0\}$: se lo fosse, si avrebbe $0\cdot x=1$, cioè $0=1$, e allora per ogni $a$ si avrebbe $a=a\cdot1=a\cdot0=0$.

Un anello unitario si chiama **corpo** se tutti i suoi elementi non nulli sono invertibili rispetto al prodotto, e un corpo si chiama **campo** se il prodotto è commutativo. Sono campi $(\mathbb{Q},+,\cdot)$ e $(\mathbb{R},+,\cdot)$, mentre $(\mathbb{Z},+,\cdot)$ è un anello unitario ma non un corpo: gli unici interi invertibili rispetto al prodotto sono $1$ e $-1$.

I campi sono le strutture in cui si possono fare le "quattro operazioni" come con i numeri reali, ed è su un campo che si costruirà tutta l'algebra lineare.

---
# Il campo dei numeri complessi
## Definizione
Sia $\mathbb{C}=\mathbb{R}^2=\mathbb{R}\times\mathbb{R}$, l'insieme delle coppie di numeri reali. Definiamo su di esso due operazioni:
$$(a,b)+(c,d)=(a+c,\ b+d)\qquad(a,b)\cdot(c,d)=(ac-bd,\ ad+bc)$$
Ad esempio $(1,3)+(2,5)=(3,8)$ e $(1,3)\cdot(2,5)=(2-15,\ 5+6)=(-13,11)$.

La somma è definita componente per componente, mentre il prodotto ha una forma che a prima vista sembra strana; la sua giustificazione apparirà chiara con la forma algebrica. Si verifica che con queste operazioni $(\mathbb{C},+,\cdot)$ è un **campo**, detto **campo dei numeri complessi**:
- $(\mathbb{C},+)$ è un gruppo abeliano, con elemento neutro $(0,0)$ e opposto $-(a,b)=(-a,-b)$
- il prodotto è associativo, commutativo e distributivo rispetto alla somma
- l'elemento neutro del prodotto è $(1,0)$: infatti $(a,b)\cdot(1,0)=(a\cdot1-b\cdot0,\ a\cdot0+b\cdot1)=(a,b)$
- ogni $(a,b)\neq(0,0)$ è invertibile, con inverso
$$(a,b)^{-1}=\left(\frac{a}{a^2+b^2},\ -\frac{b}{a^2+b^2}\right)$$

Quest'ultima formula si ricava risolvendo l'equazione $(a,b)\cdot(x,y)=(1,0)$, cioè il sistema $ax-by=1$, $bx+ay=0$: se $a\neq0$, dalla seconda equazione $y=-\frac{b}{a}x$, e sostituendo nella prima $(a^2+b^2)x=a$. La formula finale vale anche nel caso $a=0$.

## La forma algebrica
I numeri complessi della forma $(a,0)$ si comportano esattamente come i numeri reali: $(a,0)+(c,0)=(a+c,0)$ e $(a,0)\cdot(c,0)=(ac,0)$. Si identifica quindi $(a,0)$ con il numero reale $a$, e in questo senso $\mathbb{R}\subset\mathbb{C}$: un numero complesso $(a,b)$ è reale se e solo se $b=0$. Geometricamente, rappresentando $(a,b)$ come punto del piano cartesiano, i numeri reali sono i punti dell'asse $x$, detto **asse reale**.

Poniamo ora
$$i=(0,1)$$
Calcolando con la definizione di prodotto,
$$i^2=(0,1)\cdot(0,1)=(0\cdot0-1\cdot1,\ 0\cdot1+1\cdot0)=(-1,0)=-1$$
Il numero $i$, detto **unità immaginaria**, ha quindi quadrato $-1$. Inoltre ogni numero complesso si scrive come
$$(a,b)=(a,0)\cdot(1,0)+(b,0)\cdot(0,1)=a+b\,i$$
Questa scrittura si chiama **forma algebrica** del numero complesso. Con la forma algebrica la regola del prodotto diventa naturale: basta moltiplicare come con i polinomi e ricordare che $i^2=-1$,
$$(a+bi)(c+di)=ac+adi+bci+bd\,i^2=(ac-bd)+(ad+bc)i$$

Dato $z=a+bi$:
- il **coniugato** è $\bar z=a-bi$ (geometricamente il simmetrico rispetto all'asse reale)
- il **modulo** è il numero reale non negativo $\lvert z\rvert=\sqrt{a^2+b^2}$ (la distanza dall'origine)
- la **parte reale** è $\text{Re}\,z=a$ e la **parte immaginaria** è $\text{Im}\,z=b$

**Proposizione.** $z\in\mathbb{R}$ se e solo se $z=\bar z$.

Infatti, se $z=a+bi$, si ha $z=\bar z$ se e solo se $b=-b$, cioè $b=0$.

**Proposizione.** Per ogni $z\in\mathbb{C}$ si ha $z\bar z=\lvert z\rvert^2$, e se $z\neq0$
$$z^{-1}=\frac{\bar z}{\lvert z\rvert^2}$$

**Dimostrazione.** $z\bar z=(a+bi)(a-bi)=a^2-abi+abi-b^2i^2=a^2+b^2=\lvert z\rvert^2$. Di conseguenza $z\cdot\frac{\bar z}{\lvert z\rvert^2}=\frac{\lvert z\rvert^2}{\lvert z\rvert^2}=1$. $\square$

Questa formula è il modo pratico di calcolare gli inversi. Ad esempio, per $z=2+3i$:
$$(2+3i)^{-1}=\frac{2-3i}{2^2+3^2}=\frac{2}{13}-\frac{3}{13}i$$

**Proposizione.** Se $z\in\mathbb{C}\setminus\mathbb{R}$, allora $z$ e $\bar z$ sono le soluzioni di un'equazione di secondo grado a coefficienti reali.

**Dimostrazione.** Basta considerare
$$(x-z)(x-\bar z)=x^2-(z+\bar z)x+z\bar z=x^2-2(\text{Re}\,z)x+\lvert z\rvert^2$$
i cui coefficienti $2\,\text{Re}\,z$ e $\lvert z\rvert^2$ sono reali. $\square$

Ad esempio $z=2+3i$ ha $\text{Re}\,z=2$ e $\lvert z\rvert^2=13$, ed è soluzione di $x^2-4x+13=0$. Infatti $\frac{\Delta}{4}=4-13=-9$, le cui radici quadrate sono $\pm3i$, e le soluzioni sono $x=2\pm3i$.

---
# Matrici
## Definizione
Sia $K$ un campo (ad esempio $\mathbb{R}$ o $\mathbb{C}$) e siano $m,n$ interi positivi. Una **matrice** con $m$ righe e $n$ colonne ad elementi in $K$ è una funzione
$$\{1,\dots,m\}\times\{1,\dots,n\}\to K$$
che a ogni coppia (riga, colonna) associa un elemento di $K$. In pratica si rappresenta come una tabella:
$$M=\begin{pmatrix}a_{11}&a_{12}&a_{13}&a_{14}\\a_{21}&a_{22}&a_{23}&a_{24}\\a_{31}&a_{32}&a_{33}&a_{34}\end{pmatrix}$$
L'elemento sulla riga $i$ e colonna $j$ si indica con $a_{ij}$ oppure $\text{ent}_{ij}(M)$. L'insieme delle matrici con $m$ righe e $n$ colonne ad elementi in $K$ si indica con $K^{m,n}$. Gli elementi del campo $K$ si chiamano **scalari**.

Ad esempio, se
$$M=\begin{pmatrix}3&8&9&6&3\\2&-1&4&1&0\\5&6&2&1&2\end{pmatrix}\in\mathbb{R}^{3,5}$$
allora $\text{ent}_{2,4}(M)=1$.

## Somma e prodotto per uno scalare
Due matrici dello stesso tipo si sommano **elemento per elemento**:
$$\text{ent}_{ij}(A+B)=\text{ent}_{ij}(A)+\text{ent}_{ij}(B)$$
$$\begin{pmatrix}1&0&3\\2&4&5\end{pmatrix}+\begin{pmatrix}4&6&-1\\3&1&8\end{pmatrix}=\begin{pmatrix}5&6&2\\5&5&13\end{pmatrix}$$

**Proposizione.** $(K^{m,n},+)$ è un gruppo abeliano.

La somma è un'operazione interna, associativa e commutativa, perché lo è la somma in $K$ elemento per elemento. L'elemento neutro è la **matrice nulla** $O$, con tutti gli elementi uguali a 0, e l'opposta di $A$ è la matrice $-A$ con $\text{ent}_{ij}(-A)=-\text{ent}_{ij}(A)$.

Il **prodotto di uno scalare per una matrice** moltiplica ogni elemento per lo scalare: $\text{ent}_{ij}(aM)=a\,\text{ent}_{ij}(M)$. Ad esempio
$$3\begin{pmatrix}5&1&-6\\-3&2&0\end{pmatrix}=\begin{pmatrix}15&3&-18\\-9&6&0\end{pmatrix}$$
Si noti che non è un'operazione interna, ma del tipo $K\times K^{m,n}\to K^{m,n}$. Valgono le proprietà
$$(a+b)M=aM+bM\qquad a(M+N)=aM+aN\qquad a(bM)=(ab)M\qquad1M=M$$

## Il prodotto tra matrici
Il prodotto tra matrici è definito in un modo meno ovvio, **righe per colonne**. Se $A\in K^{m,n}$ e $B\in K^{n,p}$ (il numero di colonne di $A$ deve essere uguale al numero di righe di $B$), il prodotto $AB\in K^{m,p}$ è definito da
$$\text{ent}_{ij}(AB)=\sum_{r=1}^n\text{ent}_{ir}(A)\,\text{ent}_{rj}(B)$$
cioè l'elemento di posto $(i,j)$ si ottiene moltiplicando la riga $i$ di $A$ per la colonna $j$ di $B$, elemento per elemento, e sommando.

Ad esempio
$$\begin{pmatrix}2&3&1\\4&1&2\end{pmatrix}\begin{pmatrix}1&-1&2&1\\3&2&1&0\\2&1&4&1\end{pmatrix}=\begin{pmatrix}13&5&11&3\\11&0&17&6\end{pmatrix}$$
dove ad esempio $\text{ent}_{11}=2\cdot1+3\cdot3+1\cdot2=13$ e $\text{ent}_{23}=4\cdot2+1\cdot1+2\cdot4=17$.

Il prodotto è associativo, $(AB)C=A(BC)$, distributivo rispetto alla somma, $(A+B)C=AC+BC$ e $A(B+C)=AB+AC$, e compatibile con il prodotto per scalari, $(aM)N=a(MN)=M(aN)$.

**Non è invece commutativo**, anche quando entrambi i prodotti hanno senso. Ad esempio, con
$$A=\begin{pmatrix}1&0\\0&0\end{pmatrix}\qquad B=\begin{pmatrix}0&1\\0&0\end{pmatrix}$$
si ha $AB=B$ ma $BA=O$. Ci si può chiedere quali matrici **commutino** con una matrice data. Con la stessa $A$ e una generica $X=\begin{pmatrix}x&y\\z&t\end{pmatrix}$:
$$AX=\begin{pmatrix}x&y\\0&0\end{pmatrix}\qquad XA=\begin{pmatrix}x&0\\z&0\end{pmatrix}$$
e queste sono uguali se e solo se $y=z=0$. Le matrici che commutano con $A$ sono quindi le matrici diagonali $X=x\begin{pmatrix}1&0\\0&0\end{pmatrix}+t\begin{pmatrix}0&0\\0&1\end{pmatrix}$.

## Matrici quadrate
Una matrice si dice **quadrata** se ha lo stesso numero di righe e colonne. Per le matrici quadrate di ordine $n$ il prodotto è un'operazione interna su $K^{n,n}$.

**Proposizione.** $(K^{n,n},+,\cdot)$ è un anello unitario.

L'elemento neutro del prodotto è la **matrice identica**
$$I=\begin{pmatrix}1&0&\cdots&0\\0&1&\cdots&0\\\vdots&&\ddots&\vdots\\0&0&\cdots&1\end{pmatrix}\qquad\text{ent}_{ij}(I)=\begin{cases}1&\text{se }i=j\\0&\text{se }i\neq j\end{cases}$$
Infatti nella somma $\text{ent}_{ij}(AI)=\sum_r\text{ent}_{ir}(A)\,\text{ent}_{rj}(I)$ l'unico termine non nullo è quello con $r=j$, che vale $\text{ent}_{ij}(A)\cdot1$; quindi $AI=A$, e analogamente $IA=A$.

Ci si chiede allora quali matrici siano **invertibili**, cioè quali $A$ ammettano una matrice $A^{-1}$ con $AA^{-1}=A^{-1}A=I$. A differenza di quanto accade nei campi, **non tutte le matrici non nulle sono invertibili**. Ad esempio $A=\begin{pmatrix}1&0\\0&0\end{pmatrix}$ non lo è: con la $B$ di prima si ha $BA=O$, e se esistesse $A^{-1}$ si avrebbe $(BA)A^{-1}=OA^{-1}$, cioè $B(AA^{-1})=O$, cioè $B=O$, che è falso. Quindi $K^{n,n}$ è un anello ma non un corpo. Il criterio per riconoscere le matrici invertibili è il determinante, che vedremo nel prossimo capitolo.

## Matrici quadrate particolari
In una matrice quadrata $A\in K^{n,n}$ gli elementi $a_{11},a_{22},\dots,a_{nn}$ formano la **diagonale principale**, mentre $a_{1n},a_{2,n-1},\dots,a_{n1}$ formano la **diagonale secondaria**.

Una matrice quadrata si dice **triangolare superiore** se tutti gli elementi sotto la diagonale principale sono nulli ($a_{ij}=0$ per $i>j$), e **triangolare inferiore** se sono nulli tutti quelli sopra ($a_{ij}=0$ per $i<j$):
$$T=\begin{pmatrix}a_{11}&a_{12}&a_{13}\\0&a_{22}&a_{23}\\0&0&a_{33}\end{pmatrix}\qquad U=\begin{pmatrix}a_{11}&0&0\\a_{21}&a_{22}&0\\a_{31}&a_{32}&a_{33}\end{pmatrix}$$
Una matrice che è sia triangolare superiore sia inferiore, cioè che ha elementi non nulli solo sulla diagonale principale, si dice **diagonale**. Una matrice della forma $aI$, cioè diagonale con tutti gli elementi diagonali uguali, si dice **scalare**. Si ha quindi la catena: matrice scalare ⇒ matrice diagonale ⇒ matrice triangolare.

## La matrice trasposta
La **trasposta** di $A\in K^{m,n}$ è la matrice ${}^tA\in K^{n,m}$ che si ottiene scambiando le righe con le colonne:
$$\text{ent}_{ij}({}^tA)=\text{ent}_{ji}(A)\qquad\text{ad esempio}\quad A=\begin{pmatrix}a&b&c\\d&e&f\end{pmatrix}\ \Rightarrow\ {}^tA=\begin{pmatrix}a&d\\b&e\\c&f\end{pmatrix}$$
Valgono le proprietà
$${}^t(A+B)={}^tA+{}^tB\qquad{}^t(aM)=a\,{}^tM\qquad{}^t(AB)={}^tB\,{}^tA\qquad{}^t({}^tA)=A$$
Si noti che nella trasposta di un prodotto l'ordine dei fattori si inverte, come per l'inverso di un prodotto.

## La traccia
La **traccia** di una matrice quadrata è la somma degli elementi della diagonale principale:
$$\text{tr}(A)=\sum_{r=1}^n\text{ent}_{rr}(A)\qquad\text{ad esempio}\quad\text{tr}\begin{pmatrix}9&1&6\\3&4&8\\2&5&1\end{pmatrix}=9+4+1=14$$
La traccia è lineare, $\text{tr}(A+B)=\text{tr}(A)+\text{tr}(B)$ e $\text{tr}(aM)=a\,\text{tr}(M)$, e soddisfa la proprietà notevole
$$\text{tr}(AB)=\text{tr}(BA)$$
anche se in generale $AB\neq BA$. Per matrici $2\times2$ lo si verifica direttamente: con $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ e $B=\begin{pmatrix}e&f\\g&h\end{pmatrix}$, entrambe le tracce valgono $ae+bg+cf+dh$.

---
# Determinanti
## Funzioni e permutazioni
Per definire il determinante servono le permutazioni, e quindi alcune nozioni sulle funzioni. Una funzione $f:A\to B$ si dice:
- **iniettiva** se elementi diversi hanno immagini diverse: $f(a_1)=f(a_2)\Rightarrow a_1=a_2$
- **suriettiva** se ogni elemento di $B$ è immagine di qualche elemento di $A$, cioè se l'immagine $\text{Im}\,f=\{f(a)\mid a\in A\}$ coincide con $B$
- **biettiva** se è sia iniettiva sia suriettiva

Ad esempio $f(x)=x^2$, come funzione da $\mathbb{R}$ in $\mathbb{R}$, non è iniettiva ($f(-1)=f(1)=1$) e non è suriettiva (la sua immagine è $[0,+\infty)$). Considerata invece come funzione da $[0,+\infty)$ in $[0,+\infty)$, è biettiva: la stessa legge può dare funzioni con proprietà diverse a seconda del dominio e del codominio.

Una **permutazione** di un insieme $A$ è una funzione biettiva da $A$ in sé. L'insieme delle permutazioni di $\{1,2,\dots,n\}$ si indica con $S_n$. Una permutazione si scrive elencando le immagini nell'ordine: ad esempio $(3,1,2)$ è la permutazione che manda $1\mapsto3$, $2\mapsto1$, $3\mapsto2$. Gli elementi di $S_3$ sono
$$(1,2,3),\ (1,3,2),\ (3,2,1),\ (2,1,3),\ (2,3,1),\ (3,1,2)$$
In generale $S_n$ contiene $n!=1\cdot2\cdots n$ permutazioni: per l'immagine di 1 ci sono $n$ scelte, per quella di 2 ne restano $n-1$, e così via. Ad esempio $3!=6$, $4!=24$, $5!=120$.

Ogni permutazione si può riportare alla **permutazione fondamentale** $(1,2,\dots,n)$ con una successione di **scambi** di due elementi. Ad esempio
$$(5,1,3,6,4,2)\to(1,5,3,6,4,2)\to(1,2,3,6,4,5)\to(1,2,3,4,6,5)\to(1,2,3,4,5,6)$$
con 4 scambi. Si dimostra che, anche cambiando la sequenza di scambi, la **parità** del loro numero non cambia. Una permutazione si dice allora **di classe pari** se servono un numero pari di scambi per riportarla alla fondamentale, **di classe dispari** altrimenti, e il suo **segno** è
$$\text{sgn}(\sigma)=\begin{cases}1&\text{se }\sigma\text{ è di classe pari}\\-1&\text{se }\sigma\text{ è di classe dispari}\end{cases}$$
In $S_3$ le permutazioni pari sono $(1,2,3)$, $(2,3,1)$, $(3,1,2)$, e quelle dispari $(1,3,2)$, $(3,2,1)$, $(2,1,3)$.

## La definizione di determinante
Data $A\in K^{n,n}$ e una permutazione $\sigma\in S_n$, si chiama **prodotto dedotto** associato a $\sigma$ il prodotto
$$p_\sigma=a_{1\sigma(1)}\,a_{2\sigma(2)}\cdots a_{n\sigma(n)}$$
che contiene esattamente un elemento per ogni riga e uno per ogni colonna. Ad esempio, in una matrice $4\times4$, la permutazione $(3,1,4,2)$ dà il prodotto $a_{13}a_{21}a_{34}a_{42}$.

**Definizione.** Il **determinante** di $A\in K^{n,n}$ è lo scalare
$$\det A=\sum_{\sigma\in S_n}\text{sgn}(\sigma)\,p_\sigma$$
cioè la somma di tutti i prodotti dedotti, ciascuno con il segno della sua permutazione.

Per $n=1$ si ha semplicemente $\det(a_{11})=a_{11}$. Per $n=2$, poiché $S_2=\{(1,2),(2,1)\}$ con segni $+$ e $-$,
$$\det\begin{pmatrix}a_{11}&a_{12}\\a_{21}&a_{22}\end{pmatrix}=a_{11}a_{22}-a_{12}a_{21}$$
Ad esempio $\det\begin{pmatrix}2&3\\4&5\end{pmatrix}=10-12=-2$. Per $n=3$, usando i segni delle sei permutazioni di $S_3$, si ottiene la **regola di Sarrus**:
$$\det A=a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-a_{13}a_{22}a_{31}-a_{11}a_{23}a_{32}-a_{12}a_{21}a_{33}$$
I primi tre prodotti seguono la diagonale principale e le sue "parallele", gli ultimi tre la diagonale secondaria e le sue parallele. Ad esempio
$$\det\begin{pmatrix}2&1&1\\1&3&5\\3&2&1\end{pmatrix}=6+15+2-9-20-1=-7$$

## Proprietà del determinante
Conviene pensare una matrice come l'insieme delle sue colonne, $A=(C_1,\dots,C_n)$. Due matrici si possono combinare con una **combinazione lineare** $aM+bN$; le proprietà del determinante descrivono come si comporta rispetto a queste operazioni sulle colonne.

**Multilinearità.** Il determinante è lineare in ciascuna colonna:
$$\det(C_1,\dots,aD+bE,\dots,C_n)=a\det(C_1,\dots,D,\dots,C_n)+b\det(C_1,\dots,E,\dots,C_n)$$
Ad esempio, poiché $\begin{pmatrix}12\\17\end{pmatrix}=2\begin{pmatrix}3\\1\end{pmatrix}+3\begin{pmatrix}2\\5\end{pmatrix}$,
$$\det\begin{pmatrix}1&12\\4&17\end{pmatrix}=2\det\begin{pmatrix}1&3\\4&1\end{pmatrix}+3\det\begin{pmatrix}1&2\\4&5\end{pmatrix}=2(-11)+3(-3)=-31$$
che coincide con il calcolo diretto $17-48=-31$.

**Alternanza.** Se due colonne sono uguali, il determinante è nullo.

Da queste due proprietà seguono tutte le altre:
- se si **scambiano due colonne**, il determinante **cambia segno** (ad esempio $\det\begin{pmatrix}2&5\\3&8\end{pmatrix}=1$ e $\det\begin{pmatrix}5&2\\8&3\end{pmatrix}=-1$)
- se una colonna è **nulla**, il determinante è nullo
- se una colonna è **combinazione lineare delle altre**, il determinante è nullo
- se a una colonna si **somma un multiplo di un'altra**, il determinante **non cambia**: $\det(\dots,C_i+aC_j,\dots)=\det(\dots,C_i,\dots)$

L'ultima proprietà è molto utile nei calcoli, perché permette di creare degli zeri. Ad esempio, in
$$A=\begin{pmatrix}1&2&1\\2&4&3\\3&1&-1\end{pmatrix}$$
sostituendo $C_2$ con $C_2-2C_1$ si ottiene $\begin{pmatrix}1&0&1\\2&0&3\\3&-5&-1\end{pmatrix}$, con lo stesso determinante (5) ma una colonna quasi tutta nulla.

Valgono inoltre:
- il determinante di una matrice **triangolare** è il prodotto degli elementi della diagonale principale
- $\det A=\det{}^tA$; di conseguenza tutte le proprietà enunciate per le colonne valgono anche per le righe

**Teorema (di Binet).** Per ogni $A,B\in K^{n,n}$,
$$\det(AB)=\det A\cdot\det B$$

## I teoremi di Laplace
Per le matrici grandi la definizione è impraticabile: per $n=5$ servirebbero 120 prodotti. Il metodo di calcolo più usato è lo sviluppo di Laplace, che riduce il determinante di ordine $n$ a determinanti di ordine $n-1$.

Sia $A_{(i,j)}$ la matrice di ordine $n-1$ ottenuta da $A$ eliminando la riga $i$ e la colonna $j$. Si chiama **complemento algebrico** (o **cofattore**) di posto $(i,j)$ il numero
$$\text{cof}_{ij}(A)=(-1)^{i+j}\det A_{(i,j)}$$
Il segno $(-1)^{i+j}$ si alterna a scacchiera, partendo da $+$ in alto a sinistra.

**Primo teorema di Laplace.** Il determinante è uguale alla somma dei prodotti degli elementi di una qualsiasi riga (o colonna) per i rispettivi complementi algebrici:
$$\det A=\sum_{r=1}^na_{ir}\,\text{cof}_{ir}(A)=\sum_{r=1}^na_{rj}\,\text{cof}_{rj}(A)$$

Calcoliamo ad esempio il determinante della matrice $A$ precedente sviluppando lungo la seconda riga, $(2,4,3)$, con segni $-,+,-$:
$$\det A=-2\det\begin{pmatrix}2&1\\1&-1\end{pmatrix}+4\det\begin{pmatrix}1&1\\3&-1\end{pmatrix}-3\det\begin{pmatrix}1&2\\3&1\end{pmatrix}=-2(-3)+4(-4)-3(-5)=5$$
Sviluppando lungo la prima colonna si ottiene lo stesso risultato. In pratica conviene scegliere la riga o la colonna con più zeri, magari creati prima con le proprietà precedenti.

**Secondo teorema di Laplace.** La somma dei prodotti degli elementi di una riga (o colonna) per i complementi algebrici di un'**altra** riga (o colonna) è nulla:
$$\sum_{r=1}^na_{ir}\,\text{cof}_{hr}(A)=0\quad\text{se }h\neq i$$
Infatti questa somma è lo sviluppo di Laplace del determinante di una matrice in cui la riga $h$ è stata sostituita con la riga $i$, e che ha quindi due righe uguali.

## La matrice inversa
Si chiama **matrice dei cofattori** di $A$ la matrice $A_{cof}$ con $\text{ent}_{ij}(A_{cof})=\text{cof}_{ij}(A)$, e **matrice aggiunta** la sua trasposta, $A_{agg}={}^tA_{cof}$.

**Proposizione.** $A\,A_{agg}=A_{agg}\,A=\det A\cdot I$.

Infatti l'elemento di posto $(i,h)$ di $A\,A_{agg}$ è $\sum_ra_{ir}\,\text{cof}_{hr}(A)$, che per il primo teorema di Laplace vale $\det A$ se $h=i$ e per il secondo vale 0 se $h\neq i$.

Per una matrice $2\times2$, ad esempio, $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ ha $A_{cof}=\begin{pmatrix}d&-c\\-b&a\end{pmatrix}$, $A_{agg}=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$, e si verifica direttamente che $A\,A_{agg}=\begin{pmatrix}ad-bc&0\\0&ad-bc\end{pmatrix}$.

**Teorema.** Una matrice $A\in K^{n,n}$ è invertibile se e solo se $\det A\neq0$, e in tal caso
$$A^{-1}=\frac{1}{\det A}\,A_{agg}$$

**Dimostrazione.** Se $A$ è invertibile, esiste $B$ con $AB=I$, e per il teorema di Binet $\det A\cdot\det B=\det I=1$, quindi $\det A\neq0$. Viceversa, se $\det A\neq0$, dividendo per $\det A$ l'uguaglianza della proposizione precedente si ottiene
$$A\left(\frac{1}{\det A}A_{agg}\right)=\left(\frac{1}{\det A}A_{agg}\right)A=I$$
quindi $A$ è invertibile e la sua inversa è $\frac{1}{\det A}A_{agg}$. $\square$

Il determinante risponde quindi alla domanda lasciata aperta: le matrici invertibili sono esattamente quelle con determinante non nullo. Per una matrice $2\times2$ con $ad-bc\neq0$ la formula diventa
$$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$
Ad esempio $A=\begin{pmatrix}1&2\\3&9\end{pmatrix}$ ha $\det A=3$, e
$$A^{-1}=\frac{1}{3}\begin{pmatrix}9&-2\\-3&1\end{pmatrix}=\begin{pmatrix}3&-\frac{2}{3}\\-1&\frac{1}{3}\end{pmatrix}$$
e si verifica che $AA^{-1}=A^{-1}A=I$. Per una matrice $3\times3$, ad esempio
$$A=\begin{pmatrix}1&2&3\\0&1&4\\0&0&1\end{pmatrix}$$
che è triangolare con $\det A=1$, si calcolano i nove cofattori, si traspone, e si trova
$$A_{cof}=\begin{pmatrix}1&0&0\\-2&1&0\\5&-4&1\end{pmatrix}\qquad A^{-1}=A_{agg}=\begin{pmatrix}1&-2&5\\0&1&-4\\0&0&1\end{pmatrix}$$

---
# Sistemi lineari
## Definizioni
Un **sistema lineare** di $m$ equazioni in $n$ incognite $x_1,\dots,x_n$ è un sistema della forma
$$\begin{cases}a_{11}x_1+a_{12}x_2+\dots+a_{1n}x_n=b_1\\a_{21}x_1+a_{22}x_2+\dots+a_{2n}x_n=b_2\\\quad\vdots\\a_{m1}x_1+a_{m2}x_2+\dots+a_{mn}x_n=b_m\end{cases}$$
con coefficienti $a_{ij}$ e termini noti $b_i$ in un campo $K$. Raccogliendo i coefficienti nella matrice $A=(a_{ij})\in K^{m,n}$, le incognite nella colonna $X$ e i termini noti nella colonna $B\in K^{m,1}$, il sistema si scrive in forma compatta come
$$AX=B$$
$A$ si chiama **matrice dei coefficienti** (o **matrice incompleta**), e la matrice $(A\mid B)\in K^{m,n+1}$, ottenuta affiancando ad $A$ la colonna dei termini noti, si chiama **matrice completa**.

Una **soluzione** è una colonna $S\in K^{n,1}$ tale che $AS=B$. Il sistema si dice **risolubile** se ha almeno una soluzione, e **risolverlo** significa trovarle **tutte**. Non tutti i sistemi sono risolubili: il sistema $x_1+x_2=1$, $x_1+x_2=2$ ovviamente non lo è.

## Sistemi di Cramer
Un sistema $AX=B$ si dice **di Cramer** se $A$ è quadrata (tante equazioni quante incognite) e $\det A\neq0$.

**Teorema (di Cramer).** Un sistema di Cramer ha una e una sola soluzione, data da $X=A^{-1}B$.

**Dimostrazione.** Poiché $\det A\neq0$, la matrice $A$ è invertibile. Se $X$ è una soluzione, moltiplicando a sinistra entrambi i membri di $AX=B$ per $A^{-1}$ si ottiene $(A^{-1}A)X=A^{-1}B$, cioè $X=A^{-1}B$: quindi, se una soluzione esiste, è necessariamente questa. D'altra parte $A^{-1}B$ è effettivamente una soluzione, perché $A(A^{-1}B)=(AA^{-1})B=B$. $\square$

In pratica la soluzione si calcola con la **regola di Cramer**. Scrivendo $A=(C_1,\dots,C_n)$ per colonne, sia $A_{(i)}$ la matrice ottenuta sostituendo la colonna $i$-esima con la colonna $B$ dei termini noti. Allora la soluzione ha componenti
$$x_i=\frac{\det A_{(i)}}{\det A}\qquad1\leq i\leq n$$

Risolviamo ad esempio
$$\begin{cases}x+2y+3z=1\\2x+3y+z=3\\x+y+4z=2\end{cases}\qquad A=\begin{pmatrix}1&2&3\\2&3&1\\1&1&4\end{pmatrix},\ \det A=-6\neq0$$
Il sistema è di Cramer, e
$$x=\frac{1}{-6}\det\begin{pmatrix}1&2&3\\3&3&1\\2&1&4\end{pmatrix}=\frac{-18}{-6}=3\qquad y=\frac{1}{-6}\det\begin{pmatrix}1&1&3\\2&3&1\\1&2&4\end{pmatrix}=\frac{6}{-6}=-1\qquad z=\frac{1}{-6}\det\begin{pmatrix}1&2&1\\2&3&3\\1&1&2\end{pmatrix}=0$$

Con un parametro, bisogna distinguere i valori per cui il sistema è di Cramer. Nel sistema
$$\begin{cases}hx+hy=2\\3x+hy=5\end{cases}$$
si ha $\det A=h^2-3h=h(h-3)$, che si annulla per $h=0$ e $h=3$. Per $h\neq0,3$ il sistema è di Cramer e
$$x=\frac{1}{h(h-3)}\det\begin{pmatrix}2&h\\5&h\end{pmatrix}=\frac{-3h}{h(h-3)}=\frac{3}{3-h}\qquad y=\frac{1}{h(h-3)}\det\begin{pmatrix}h&2\\3&5\end{pmatrix}=\frac{5h-6}{h(h-3)}$$
Per $h=0$ e $h=3$ il sistema non è di Cramer, e va studiato con il teorema di Rouché-Capelli.

## Il rango di una matrice
Per i sistemi che non sono di Cramer serve un altro strumento: il rango.

Data $A\in K^{m,n}$ e due sottoinsiemi $I\subseteq\{1,\dots,m\}$ e $J\subseteq\{1,\dots,n\}$, la matrice $A_{I,J}$ formata dagli elementi $a_{ij}$ con $i\in I$ e $j\in J$ si chiama **sottomatrice** di $A$: si ottiene scegliendo alcune righe e alcune colonne. Si chiama **minore di ordine $r$** il determinante di una sottomatrice quadrata di ordine $r$. Ad esempio, nella matrice
$$A=\begin{pmatrix}1&2&3&4&5\\3&8&6&1&3\\5&1&9&2&4\end{pmatrix}$$
scegliendo le righe $\{1,2\}$ e le colonne $\{3,5\}$ si ottiene il minore di ordine 2 $\det\begin{pmatrix}3&5\\6&3\end{pmatrix}=-21$.

**Definizione.** Il **rango** di $A$, indicato con $\text{rk}\,A$, è l'ordine massimo di un minore non nullo di $A$.

Ad esempio, nella matrice
$$A=\begin{pmatrix}2&3&4&2&1\\5&1&3&1&4\\7&4&7&3&5\end{pmatrix}$$
il minore $\det\begin{pmatrix}2&3\\5&1\end{pmatrix}=-13$ è non nullo, quindi $\text{rk}\,A\geq2$. D'altra parte la terza riga è la somma delle prime due, quindi tutti i minori di ordine 3 hanno una riga combinazione lineare delle altre e sono nulli. Dunque $\text{rk}\,A=2$.

### Il metodo di riduzione
Calcolare tutti i minori è lungo. Il metodo pratico consiste nel trasformare la matrice in una forma in cui il rango si legge subito.

Una matrice si dice **ridotta per righe** se in ogni riga non nulla esiste un elemento non nullo, detto **elemento speciale**, al di sotto del quale ci sono solo zeri. Ad esempio
$$\begin{pmatrix}4&7&5&\boxed9&1&3\\0&0&0&0&0&0\\3&\boxed4&2&0&5&1\\6&0&9&0&2&\boxed3\\\boxed7&0&2&0&5&0\end{pmatrix}$$
è ridotta per righe (gli elementi speciali sono quelli nel riquadro).

**Proposizione.** Il rango di una matrice ridotta per righe è uguale al numero delle sue righe non nulle.

Infatti il minore formato dalle righe non nulle e dalle colonne degli elementi speciali è, a meno dell'ordine delle colonne, il determinante di una matrice triangolare con gli elementi speciali sulla diagonale, ed è quindi non nullo. Nell'esempio il rango è 4.

**Metodo di riduzione.** Ogni matrice si può trasformare in una matrice ridotta per righe senza alterarne il rango, usando trasformazioni del tipo
$$R_i\mapsto R_i+aR_j\qquad(j\neq i,\ a\in K)$$
cioè sommando a una riga un multiplo di un'altra.

Riprendiamo la matrice precedente. Scegliendo come elemento speciale l'1 nella prima riga (ultima colonna) e annullando gli elementi sotto di esso:
$$\begin{pmatrix}2&3&4&2&1\\5&1&3&1&4\\7&4&7&3&5\end{pmatrix}\xrightarrow[R_3\mapsto R_3-5R_1]{R_2\mapsto R_2-4R_1}\begin{pmatrix}2&3&4&2&1\\-3&-11&-13&-7&0\\-3&-11&-13&-7&0\end{pmatrix}\xrightarrow{R_3\mapsto R_3-R_2}\begin{pmatrix}2&3&4&2&1\\-3&-11&-13&-7&0\\0&0&0&0&0\end{pmatrix}$$
La matrice è ridotta con due righe non nulle, quindi $\text{rk}\,A=2$, come già trovato.

## Il teorema di Rouché-Capelli
**Teorema (di Rouché-Capelli).** Un sistema lineare $AX=B$ è risolubile se e solo se
$$\text{rk}\,A=\text{rk}(A\mid B)$$

Il significato è che aggiungere la colonna dei termini noti non deve "creare" nuova indipendenza: se il rango aumenta, il termine noto è incompatibile con le equazioni.

Se il sistema è risolubile e $r=\text{rk}\,A=\text{rk}(A\mid B)$, con $n$ incognite, il sistema ha $n-r$ **variabili libere** (parametri da cui dipendono le soluzioni), e si dice che ha $\infty^{n-r}$ soluzioni. Nel caso $n=r$ la soluzione è unica.

Il procedimento per risolvere un sistema è quindi:
1. si calcolano $\text{rk}\,A$ e $\text{rk}(A\mid B)$ (di solito riducendo per righe la matrice completa)
2. se sono diversi, il sistema non ha soluzioni
3. se sono uguali a $r$, si sceglie un minore non nullo di ordine $r$: le equazioni che lo contengono si tengono, le altre si scartano, e le incognite fuori dal minore diventano parametri liberi, da portare al secondo membro

Risolviamo ad esempio
$$\begin{cases}2x+3y+5z=1\\x+4y+2z=3\end{cases}\qquad(A\mid B)=\left(\begin{array}{ccc|c}2&3&5&1\\1&4&2&3\end{array}\right)$$
Il minore $\det\begin{pmatrix}2&3\\1&4\end{pmatrix}=5$ è non nullo, quindi $\text{rk}\,A=\text{rk}(A\mid B)=2$ e il sistema è risolubile, con $3-2=1$ variabile libera, la $z$. Portandola al secondo membro si ottiene un sistema di Cramer in $x,y$:
$$\begin{cases}2x+3y=1-5z\\x+4y=3-2z\end{cases}\Rightarrow x=\frac{1}{5}\det\begin{pmatrix}1-5z&3\\3-2z&4\end{pmatrix}=\frac{-5-14z}{5}\qquad y=\frac{1}{5}\det\begin{pmatrix}2&1-5z\\1&3-2z\end{pmatrix}=\frac{5+z}{5}$$
L'insieme delle soluzioni è
$$\mathcal{S}=\left\{\left(\frac{-5-14z}{5},\ \frac{5+z}{5},\ z\right)\ \middle|\ z\in\mathbb{R}\right\}$$
e il sistema ha $\infty^1$ soluzioni.

Con un parametro, consideriamo
$$\begin{cases}2x+y=5\\x+y=3\\3x-y=h\end{cases}$$
Qui $A$ ha 3 righe e 2 colonne, quindi $\text{rk}\,A\leq2$, e infatti $\text{rk}\,A=2$. La matrice completa è quadrata, con $\det(A\mid B)=h-5$. Per $h\neq5$ si ha $\text{rk}(A\mid B)=3>\text{rk}\,A$, e il sistema non è risolubile. Per $h=5$ i due ranghi valgono 2, e il sistema ha $2-2=0$ variabili libere, cioè una sola soluzione: dalle prime due equazioni (la terza è conseguenza delle altre) si trova $x=2$, $y=1$.

Infine un sistema con più variabili libere:
$$\begin{cases}x+3y+2z-2t=1\\x+y+5z+t=0\end{cases}\ \xrightarrow{R_2\mapsto R_2-R_1}\ \left(\begin{array}{cccc|c}1&3&2&-2&1\\0&-2&3&3&-1\end{array}\right)$$
I due ranghi valgono 2, con $n=4$ incognite: ci sono $4-2=2$ variabili libere, $z$ e $t$, e $\infty^2$ soluzioni. Risolvendo in $x$ e $y$:
$$\mathcal{S}=\left\{\left(\frac{-13z-5t-1}{2},\ \frac{3z+3t+1}{2},\ z,\ t\right)\ \middle|\ z,t\in\mathbb{R}\right\}$$

---
# Spazi vettoriali
## Definizione
Abbiamo visto che le matrici di $K^{m,n}$ si possono sommare tra loro e moltiplicare per uno scalare, e che queste operazioni hanno buone proprietà. Lo stesso accade per molti altri oggetti: i vettori del piano, i polinomi, le funzioni, le soluzioni di un sistema omogeneo. Lo spazio vettoriale è la struttura che astrae tutte queste situazioni.

**Definizione.** Sia $K$ un campo, i cui elementi chiamiamo **scalari**, e sia $(V,+)$ un gruppo abeliano, i cui elementi chiamiamo **vettori**. Si dice che $V$ è un **$K$-spazio vettoriale** se è definito un prodotto $K\times V\to V$ tra uno scalare e un vettore, con le proprietà
$$(a+b)v=av+bv\qquad a(u+v)=au+av\qquad a(bv)=(ab)v\qquad1v=v$$
per ogni $a,b\in K$ e $u,v\in V$.

L'elemento neutro di $V$ si indica con $\underline0$ e si chiama **vettore nullo**, da non confondere con lo scalare $0$. L'esempio fondamentale è $K^{m,n}$, e in particolare lo spazio $K^n=K^{1,n}$ delle $n$-uple di scalari, come $\mathbb{R}^2$ e $\mathbb{R}^3$.

**Proposizione (legge di annullamento del prodotto).** Se $a\in K$ e $v\in V$, si ha $av=\underline0$ se e solo se $a=0$ oppure $v=\underline0$.

**Dimostrazione.** Se $a=0$, per la prima proprietà $0v=(0+0)v=0v+0v$, e sommando l'opposto di $0v$ si ottiene $\underline0=0v$. Se $v=\underline0$, analogamente $a\underline0=a(\underline0+\underline0)=a\underline0+a\underline0$, quindi $a\underline0=\underline0$. Viceversa, supponiamo $av=\underline0$ con $a\neq0$. Allora $a$ è invertibile in $K$, e
$$v=1v=(a^{-1}a)v=a^{-1}(av)=a^{-1}\underline0=\underline0\qquad\square$$

## Sottospazi
Un sottoinsieme $S\subseteq V$ si dice **sottospazio** di $V$ se è a sua volta uno spazio vettoriale con le stesse operazioni di $V$. Non serve verificare tutti gli assiomi: basta controllare che $S$ contenga il vettore nullo e sia "chiuso" rispetto alle operazioni.

**Proposizione.** $S\subseteq V$ è un sottospazio se e solo se
1. $\underline0\in S$
2. per ogni $a,b\in K$ e $u,v\in S$ si ha $au+bv\in S$ (cioè $S$ è chiuso rispetto alle combinazioni lineari)

Vediamo due sottoinsiemi di $\mathbb{R}^2$ che **non** sono sottospazi. La retta $S=\{(x,y)\mid x+2y=1\}$ non contiene l'origine. L'insieme $S=\{(x,y)\mid x^2-y^2=0\}$, formato dalle due bisettrici, contiene l'origine e i vettori $(1,1)$ e $(1,-1)$, ma non la loro somma $(2,0)$. I sottospazi di $\mathbb{R}^2$ sono in effetti solo $\{\underline0\}$, $\mathbb{R}^2$ stesso e le rette passanti per l'origine.

L'esempio più importante di sottospazio è l'insieme delle soluzioni di un sistema **omogeneo**.

**Proposizione.** Se $A\in K^{m,n}$, l'insieme $S=\{X\in K^n\mid AX=\underline0\}$ è un sottospazio di $K^n$.

**Dimostrazione.** $A\underline0=\underline0$, quindi $\underline0\in S$. Se $X,Y\in S$, cioè $AX=AY=\underline0$, allora $A(aX+bY)=a(AX)+b(AY)=\underline0$, quindi $aX+bY\in S$. $\square$

Ad esempio, le soluzioni del sistema
$$\begin{cases}x+2y+3z=0\\4x+5y+6z=0\end{cases}$$
riducendo si trovano essere $x=z$, $y=-2z$, cioè $W=\{z(1,-2,1)\mid z\in\mathbb{R}\}$: una retta per l'origine in $\mathbb{R}^3$.

## Intersezione e somma di sottospazi
**Proposizione.** L'intersezione $U\cap W$ di due sottospazi è un sottospazio.

Infatti $\underline0$ sta in entrambi, e se $v,z\in U\cap W$, ogni loro combinazione lineare sta sia in $U$ sia in $W$, perché entrambi sono sottospazi.

L'unione di due sottospazi invece in generale non è un sottospazio (si pensi alle due bisettrici di prima). Il "più piccolo sottospazio che li contiene entrambi" è la **somma**
$$U+W=\{u+w\mid u\in U,\ w\in W\}$$

**Proposizione.** La somma di due sottospazi è un sottospazio.

**Dimostrazione.** $\underline0=\underline0+\underline0\in U+W$. Se $v_1=u_1+w_1$ e $v_2=u_2+w_2$ sono in $U+W$, allora
$$av_1+bv_2=(au_1+bu_2)+(aw_1+bw_2)$$
dove il primo addendo sta in $U$ e il secondo in $W$, quindi $av_1+bv_2\in U+W$. $\square$

## Combinazioni lineari e generatori
Dati dei vettori $v_1,\dots,v_n\in V$ e degli scalari $a_1,\dots,a_n$, il vettore
$$a_1v_1+\dots+a_nv_n=\sum_{i=1}^na_iv_i$$
si chiama **combinazione lineare** di $v_1,\dots,v_n$. Dato un sottoinsieme non vuoto $S\subseteq V$, si indica con $\mathcal{L}(S)$ l'insieme di tutte le combinazioni lineari di vettori di $S$.

**Proposizione.** $\mathcal{L}(S)$ è un sottospazio di $V$.

$S$ si chiama **insieme di generatori** di $\mathcal{L}(S)$, e $\mathcal{L}(S)$ **sottospazio generato** da $S$. Ad esempio $\mathcal{L}(\{v\})=\{av\mid a\in K\}$ e $\mathcal{L}(\{u,v\})=\{au+bv\mid a,b\in K\}$. Il sottospazio $W$ dell'esempio precedente è $\mathcal{L}((1,-2,1))$.

In $\mathbb{R}^3$, con $u=(1,1,0)$ e $v=(0,1,1)$:
$$\mathcal{L}(\{u,v\})=\{a(1,1,0)+b(0,1,1)\}=\{(a,\ a+b,\ b)\mid a,b\in\mathbb{R}\}$$
Ponendo $x=a$, $y=a+b$, $z=b$ si vede che i vettori di questo sottospazio sono esattamente quelli con $y=x+z$: quindi $\mathcal{L}(\{u,v\})=\{(x,y,z)\mid x-y+z=0\}$, un piano per l'origine. Lo stesso sottospazio è descritto in due modi: con dei generatori (forma **parametrica**) o con delle equazioni (forma **cartesiana**).

## Spazi finitamente generati
Ogni spazio vettoriale è generato da sé stesso, $V=\mathcal{L}(V)$, ma questo non è molto utile. Interessano gli spazi che si possono generare con un numero **finito** di vettori: $V$ si dice **finitamente generato** se esiste un insieme finito $S$ tale che $V=\mathcal{L}(S)$.

Lo spazio $K^3$ è finitamente generato: ogni vettore si scrive come
$$(x,y,z)=x(1,0,0)+y(0,1,0)+z(0,0,1)=xe_1+ye_2+ze_3$$
Più in generale $K^{m,n}$ è generato dalle $mn$ matrici $E_{ij}$ che hanno 1 nel posto $(i,j)$ e 0 altrove.

## Indipendenza lineare
Un insieme di generatori può contenere vettori "superflui", che sono già combinazioni lineari degli altri. Per riconoscerli serve il concetto di indipendenza.

**Definizione.** I vettori $v_1,\dots,v_n$ si dicono **linearmente dipendenti** se esistono scalari $a_1,\dots,a_n$, **non tutti nulli**, tali che
$$a_1v_1+\dots+a_nv_n=\underline0$$
Altrimenti si dicono **linearmente indipendenti**: l'unica combinazione lineare che dà il vettore nullo è quella con tutti i coefficienti nulli.

Ad esempio $v_1=(1,2,3)$, $v_2=(3,2,1)$, $v_3=(1,1,1)$ sono dipendenti, perché $v_1+v_2=(4,4,4)=4v_3$, cioè $1v_1+1v_2-4v_3=\underline0$. In questo caso uno dei vettori è combinazione lineare degli altri, ad esempio $v_3=\frac{1}{4}(v_1+v_2)$, ed è quindi superfluo come generatore.

**Criterio di indipendenza lineare.** I vettori $v_1,\dots,v_n$ sono linearmente indipendenti se e solo se
1. $v_1\neq\underline0$
2. $v_i\notin\mathcal{L}(v_1,\dots,v_{i-1})$ per $2\leq i\leq n$

cioè se nessun vettore della lista è combinazione lineare dei precedenti.

Verifichiamo ad esempio che $v_1=(1,1,0)$, $v_2=(0,1,1)$, $v_3=(1,2,3)$ sono indipendenti. Intanto $v_1\neq\underline0$. Poi $v_2=xv_1$ diventerebbe $(0,1,1)=(x,x,0)$, impossibile. Infine $v_3=xv_1+yv_2$ diventerebbe $(1,2,3)=(x,\ x+y,\ y)$, che dà $x=1$, $y=3$ e $x+y=4\neq2$: impossibile. Quindi i tre vettori sono indipendenti.

## Basi e dimensione
Un insieme finito di vettori linearmente indipendenti si chiama **insieme libero**. Una **base** di $V$ è un insieme libero di generatori di $V$: contiene abbastanza vettori per generare tutto lo spazio, e nessuno superfluo. Ogni vettore di $V$ si scrive allora **in modo unico** come combinazione lineare dei vettori della base, e i coefficienti si chiamano le sue **componenti** rispetto alla base.

Le basi si possono ottenere in due modi: togliendo vettori da un insieme di generatori, o aggiungendone a un insieme libero.

**Proposizione (metodo degli scarti successivi).** Se $V$ è finitamente generato e $G=\{v_1,\dots,v_s\}$ è un insieme di generatori, esiste una base $\mathcal{B}$ di $V$ contenuta in $G$.

**Dimostrazione.** Si esaminano i vettori uno alla volta: $v_1$ si scarta se è nullo e si tiene altrimenti; ogni vettore successivo si scarta se è combinazione lineare di quelli tenuti finora, e si tiene altrimenti. I vettori scartati sono combinazioni lineari di quelli tenuti, quindi i vettori rimasti generano ancora $V$; per il criterio di indipendenza sono linearmente indipendenti. Formano dunque una base. $\square$

**Proposizione (estensione di un insieme libero a una base).** Se $V$ è finitamente generato e $L=\{u_1,\dots,u_r\}$ è un insieme libero, esiste una base $\mathcal{B}$ di $V$ che contiene $L$.

**Dimostrazione.** Sia $G=\{v_1,\dots,v_s\}$ un insieme finito di generatori. Si applica il metodo degli scarti successivi alla lista $u_1,\dots,u_r,v_1,\dots,v_s$, che genera $V$. Nessuno degli $u_i$ viene scartato, perché sono indipendenti; quindi la base ottenuta contiene $L$. $\square$

Ad esempio $L=\{(2,1,0),(1,1,0)\}$ è libero in $\mathbb{R}^3$ (il secondo vettore non è multiplo del primo). Per estenderlo a una base si applica il metodo alla lista $v_1,v_2,e_1,e_2,e_3$. Si trova che $e_1=v_1-v_2$ ed $e_2=-v_1+2v_2$ si scartano, mentre $e_3=(0,0,1)$ non è combinazione di $v_1,v_2$ (che hanno terza componente nulla) e si tiene. La base è $\{(2,1,0),(1,1,0),(0,0,1)\}$.

Il risultato chiave è che tutte le basi hanno lo stesso numero di elementi.

**Lemma (di Steinitz).** Se $V$ è finitamente generato, $G$ è un insieme finito di generatori e $L$ un insieme libero, allora $\lvert L\rvert\leq\lvert G\rvert$.

In parole: un insieme libero non può avere più elementi di un insieme di generatori.

**Corollario.** Due basi $\mathcal{B}_1$ e $\mathcal{B}_2$ di uno stesso spazio hanno lo stesso numero di elementi.

**Dimostrazione.** $\mathcal{B}_1$ è libero e $\mathcal{B}_2$ genera, quindi per Steinitz $\lvert\mathcal{B}_1\rvert\leq\lvert\mathcal{B}_2\rvert$. Scambiando i ruoli, $\lvert\mathcal{B}_2\rvert\leq\lvert\mathcal{B}_1\rvert$. $\square$

**Definizione.** La **dimensione** di uno spazio vettoriale finitamente generato $V$, indicata con $\dim_KV$, è il numero di elementi di una sua base.

L'insieme $\{E_{ij}\}$ è una base di $K^{m,n}$, detta **base canonica**, e quindi
$$\dim_KK^{m,n}=mn\qquad\dim_KK^n=n$$
Lo spazio $\mathbb{R}^3$ ha dimensione 3, con base canonica $\{e_1,e_2,e_3\}$.

**Proposizione.** Se $W$ è un sottospazio di $V$, allora $\dim W\leq\dim V$, e $\dim W=\dim V$ se e solo se $W=V$.

**Dimostrazione.** Una base $\mathcal{B}_W$ di $W$ è un insieme libero anche in $V$, e si estende a una base $\mathcal{B}_V$ di $V$; quindi $\lvert\mathcal{B}_W\rvert\leq\lvert\mathcal{B}_V\rvert$. Se le dimensioni sono uguali, l'estensione non aggiunge nulla: $\mathcal{B}_W=\mathcal{B}_V$, e quindi $W=\mathcal{L}(\mathcal{B}_W)=\mathcal{L}(\mathcal{B}_V)=V$. $\square$

Questo dà un criterio molto comodo: per verificare che $n$ vettori formano una base di uno spazio di dimensione $n$, basta verificare che siano **indipendenti** (oppure che **generino**), senza controllare entrambe le cose.

**Formula di Grassmann.** Se $U$ e $W$ sono sottospazi di $V$,
$$\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$$
È l'analogo della formula per contare gli elementi di un'unione di insiemi: sommando le dimensioni, la parte comune viene contata due volte.

## Rango e spazi delle righe e delle colonne
Data $A\in K^{m,n}$, le sue righe $R_1,\dots,R_m$ sono vettori di $K^n$ e le sue colonne $C_1,\dots,C_n$ sono vettori di $K^m$. Si chiamano **spazio delle righe** e **spazio delle colonne** i sottospazi
$$\mathcal{L}_R(A)=\mathcal{L}(R_1,\dots,R_m)\subseteq K^n\qquad\mathcal{L}_C(A)=\mathcal{L}(C_1,\dots,C_n)\subseteq K^m$$

**Teorema (di Kronecker).** Per ogni matrice $A$,
$$\dim\mathcal{L}_R(A)=\dim\mathcal{L}_C(A)=\text{rk}\,A$$

Il rango, definito tramite i minori, ha quindi un significato geometrico: è il numero massimo di righe (o di colonne) linearmente indipendenti.

Ad esempio, per
$$A=\begin{pmatrix}1&2&3&4\\3&1&5&2\\4&3&8&6\end{pmatrix}$$
la terza riga è la somma delle prime due, e il minore $\det\begin{pmatrix}1&2\\3&1\end{pmatrix}=-5$ è non nullo: $\text{rk}\,A=2$. Una base dello spazio delle righe è $\{(1,2,3,4),(3,1,5,2)\}$. Per lo spazio delle colonne, applicando gli scarti successivi alle colonne $(1,3,4)$, $(2,1,3)$, $(3,5,8)$, $(4,2,6)$, si tengono le prime due e si scartano le altre (ad esempio $(3,5,8)=\frac{7}{5}C_1+\frac{4}{5}C_2$ e $(4,2,6)=2C_2$): anche lo spazio delle colonne ha dimensione 2.

### Dimostrazione del teorema di Rouché-Capelli
Il teorema di Kronecker permette di dimostrare il teorema di Rouché-Capelli. Il sistema $AX=B$ si può scrivere come
$$x_1C_1+\dots+x_nC_n=B$$
quindi risolvere il sistema significa scrivere $B$ come combinazione lineare delle colonne di $A$, con coefficienti $x_1,\dots,x_n$.

Se il sistema è risolubile, $B\in\mathcal{L}(C_1,\dots,C_n)$, e quindi aggiungere $B$ ai generatori non cambia lo spazio: $\mathcal{L}(C_1,\dots,C_n)=\mathcal{L}(C_1,\dots,C_n,B)$. Le dimensioni sono uguali, e per Kronecker $\text{rk}\,A=\text{rk}(A\mid B)$.

Viceversa, se $\text{rk}\,A=\text{rk}(A\mid B)$, per Kronecker i due spazi $\mathcal{L}(C_1,\dots,C_n)\subseteq\mathcal{L}(C_1,\dots,C_n,B)$ hanno la stessa dimensione, quindi coincidono. Allora $B\in\mathcal{L}(C_1,\dots,C_n)$: esistono $h_1,\dots,h_n$ con $B=h_1C_1+\dots+h_nC_n$, e la colonna $(h_1,\dots,h_n)$ è una soluzione. $\square$

## Lo spazio delle soluzioni di un sistema omogeneo
**Proposizione.** Se $A\in K^{m,n}$ e $W=\{X\in K^n\mid AX=\underline0\}$, allora
$$\dim W=n-\text{rk}\,A$$

È la versione precisa dell'affermazione "il sistema ha $\infty^{n-r}$ soluzioni": le variabili libere sono le coordinate rispetto a una base di $W$.

Ad esempio, per $A=\begin{pmatrix}1&2&5\\3&1&7\end{pmatrix}$ si ha $\text{rk}\,A=2$, quindi $\dim W=3-2=1$. Risolvendo $x+2y+5z=0$, $3x+y+7z=0$ si trova $x=-\frac{9}{5}z$, $y=-\frac{8}{5}z$, cioè
$$W=\left\{z\left(-\tfrac{9}{5},-\tfrac{8}{5},1\right)\right\}=\mathcal{L}\big((9,8,-5)\big)$$
e $\{(9,8,-5)\}$ è una base di $W$.

**Proposizione.** Se $A\in K^{n-1,n}$ ha rango $n-1$, lo spazio $W$ delle soluzioni di $AX=\underline0$ ha dimensione 1, e una sua base è data dal vettore le cui componenti sono i **minori di ordine $n-1$ di $A$ presi a segno alterno**: il primo si ottiene cancellando la prima colonna, il secondo (con segno meno) cancellando la seconda, e così via.

Nell'esempio precedente, cancellando una colonna alla volta:
$$x=\det\begin{pmatrix}2&5\\1&7\end{pmatrix}=9\qquad y=-\det\begin{pmatrix}1&5\\3&7\end{pmatrix}=8\qquad z=\det\begin{pmatrix}1&2\\3&1\end{pmatrix}=-5$$
e si ritrova subito la base $\{(9,8,-5)\}$.

## Esercizi sui sottospazi
### Dimensione e base di un sottospazio dato da equazioni
Quando un sottospazio è dato come insieme delle soluzioni di un sistema omogeneo, la sua dimensione è $n-\text{rk}\,A$, e una base si trova risolvendo il sistema ed esprimendo le soluzioni in funzione delle variabili libere.

Consideriamo
$$W=\{(x,y,z,t,u)\in\mathbb{R}^5\mid x+y+z-3t-6u=0,\ x+3y-2z-2t-u=0,\ 2x+y-z-2t-u=0\}$$
Riducendo la matrice dei coefficienti per righe:
$$\begin{pmatrix}1&1&1&-3&-6\\1&3&-2&-2&-1\\2&1&-1&-2&-1\end{pmatrix}\xrightarrow[R_3\mapsto R_3-2R_1]{R_2\mapsto R_2-R_1}\begin{pmatrix}1&1&1&-3&-6\\0&2&-3&1&5\\0&-1&-3&4&11\end{pmatrix}\xrightarrow{R_3\mapsto2R_3+R_2}\begin{pmatrix}1&1&1&-3&-6\\0&2&-3&1&5\\0&0&-9&9&27\end{pmatrix}$$
Il rango è 3, quindi $\dim W=5-3=2$, con variabili libere $t$ e $u$. Risolvendo dal basso: $z=t+3u$, poi $y=t+2u$, poi $x=t+u$. Ogni vettore di $W$ è quindi
$$(t+u,\ t+2u,\ t+3u,\ t,\ u)=t(1,1,1,1,0)+u(1,2,3,0,1)$$
e una base di $W$ è $\{(1,1,1,1,0),(1,2,3,0,1)\}$. Si noti il procedimento: si separano i termini con $t$ da quelli con $u$, e i vettori che moltiplicano i parametri formano la base.

### Dalle equazioni ai generatori e viceversa
Il problema inverso è: dati i generatori di un sottospazio, trovarne le equazioni. Serve il seguente strumento per calcolare il rango.

Dato un minore $M$ di ordine $r$ di una matrice, si chiama **orlato** di $M$ un minore di ordine $r+1$ che contiene $M$ (si ottiene aggiungendo a $M$ una riga e una colonna).

**Teorema (degli orlati, di Kronecker).** $\text{rk}\,A=r$ se e solo se $A$ contiene un minore $M$ di ordine $r$ non nullo e tutti gli orlati di $M$ sono nulli.

Il vantaggio è che non serve controllare tutti i minori di ordine $r+1$, ma solo quelli che contengono $M$.

Sia ora $W=\mathcal{L}\big((1,2,1,2),(2,3,4,0)\big)\subseteq\mathbb{R}^4$. Per Kronecker $\dim W=\text{rk}\begin{pmatrix}1&2&1&2\\2&3&4&0\end{pmatrix}=2$. Un vettore $v=(x,y,z,t)$ appartiene a $W$ se e solo se è combinazione lineare dei due generatori, cioè se e solo se aggiungendolo come riga il rango resta 2:
$$\text{rk}\begin{pmatrix}x&y&z&t\\1&2&1&2\\2&3&4&0\end{pmatrix}=2$$
Scegliendo il minore non nullo $M=\det\begin{pmatrix}1&2\\4&0\end{pmatrix}=-8$ (colonne 3 e 4), per il teorema degli orlati basta imporre che si annullino i suoi due orlati:
$$\det\begin{pmatrix}x&z&t\\1&1&2\\2&4&0\end{pmatrix}=0\qquad\det\begin{pmatrix}y&z&t\\2&1&2\\3&4&0\end{pmatrix}=0$$
che, sviluppati, danno il sistema di equazioni di $W$:
$$\begin{cases}4x-2z-t=0\\8y-6z-5t=0\end{cases}$$
Due equazioni indipendenti in $\mathbb{R}^4$ danno infatti un sottospazio di dimensione $4-2=2$.

### Somma e intersezione
Siano $U=\mathcal{L}\big((1,2,3),(0,1,1)\big)$ e $W=\mathcal{L}\big((0,1,3),(2,2,1)\big)$ in $\mathbb{R}^3$. Entrambi hanno dimensione 2 (sono piani per l'origine). La somma $U+W$ è generata dall'unione dei generatori, e
$$\dim(U+W)=\text{rk}\begin{pmatrix}1&2&3\\0&1&1\\0&1&3\\2&2&1\end{pmatrix}=3$$
quindi $U+W=\mathbb{R}^3$. Per la formula di Grassmann
$$\dim(U\cap W)=2+2-3=1$$
Per trovare l'intersezione servono le equazioni dei due piani. Un vettore $(x,y,z)$ sta in $U$ se e solo se $\det\begin{pmatrix}x&y&z\\1&2&3\\0&1&1\end{pmatrix}=0$, cioè $x+y-z=0$; analogamente $W$ ha equazione $5x-6y+2z=0$. L'intersezione è data dal sistema delle due equazioni, che ha rango 2 in 3 incognite; con i minori a segno alterno della matrice $\begin{pmatrix}1&1&-1\\5&-6&2\end{pmatrix}$ si trova il vettore $(-4,-7,-11)$, quindi
$$U\cap W=\mathcal{L}\big((4,7,11)\big)$$
Si verifica: $4+7-11=0$ e $20-42+22=0$.

Infine un caso in cui l'intersezione è banale. In $\mathbb{R}^4$ siano $U=\mathcal{L}\big((1,1,1,0),(1,2,0,1)\big)$ e $W$ il sottospazio di equazioni $x+y+z=0$, $x+2y+t=0$. Entrambi hanno dimensione 2; una base di $W$ si trova ricavando $z=-x-y$ e $t=-x-2y$, e risulta $\{(1,0,-1,-1),(0,1,-1,-2)\}$. La matrice dei quattro generatori di $U+W$ ha rango 4, quindi $U+W=\mathbb{R}^4$, e per Grassmann $\dim(U\cap W)=2+2-4=0$, cioè $U\cap W=\{\underline0\}$.

---
# Applicazioni lineari
## Definizione
Tra spazi vettoriali interessano le funzioni che rispettano la loro struttura, cioè che "conservano" le combinazioni lineari.

**Definizione.** Siano $U$ e $V$ due $K$-spazi vettoriali. Una funzione $f:U\to V$ si dice **applicazione lineare** se
$$f(a_1u_1+a_2u_2)=a_1f(u_1)+a_2f(u_2)\qquad\forall a_1,a_2\in K,\ \forall u_1,u_2\in U$$

L'esempio fondamentale è dato dalle matrici. Ogni $A\in K^{m,n}$ definisce un'applicazione lineare
$$f_A:K^n\to K^m\qquad f_A(X)=AX$$
che è lineare per le proprietà del prodotto tra matrici: $A(b_1X_1+b_2X_2)=b_1AX_1+b_2AX_2$. Ad esempio, con $A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix}$ si ha $f_A:\mathbb{R}^3\to\mathbb{R}^2$, e sui vettori della base canonica
$$f_A(e_1)=\begin{pmatrix}1\\2\end{pmatrix}=C_1\qquad f_A(e_2)=\begin{pmatrix}2\\4\end{pmatrix}=C_2\qquad f_A(e_3)=\begin{pmatrix}3\\6\end{pmatrix}=C_3$$
cioè l'immagine dell'$i$-esimo vettore della base canonica è l'$i$-esima colonna di $A$. Vedremo che, viceversa, ogni applicazione lineare tra spazi di dimensione finita si rappresenta con una matrice.

**Proposizione.** Se $f$ è lineare, $f(\underline0_U)=\underline0_V$.

Infatti $f(\underline0_U)=f(\underline0_U+\underline0_U)=f(\underline0_U)+f(\underline0_U)$, e sommando l'opposto si ottiene $\underline0_V=f(\underline0_U)$. In particolare, una funzione che non manda il vettore nullo nel vettore nullo non è lineare.

## Immagine e controimmagine
Data una funzione $f:A\to B$, si chiama **immagine** di un sottoinsieme $X\subseteq A$ l'insieme $f(X)=\{f(x)\mid x\in X\}$, e **controimmagine** di $Y\subseteq B$ l'insieme
$$f^{-1}(Y)=\{a\in A\mid f(a)\in Y\}$$
degli elementi che vengono mandati in $Y$. L'immagine di tutto $A$ si indica con $\text{Im}\,f$. Ad esempio, per $f(x)=x^3-x$ su $\mathbb{R}$, si ha $f^{-1}(\{0\})=\{-1,0,1\}$ (le soluzioni di $x^3-x=0$) e $f^{-1}\big([0,+\infty)\big)=[-1,0]\cup[1,+\infty)$ (le soluzioni di $x^3-x\geq0$). Si noti che il simbolo $f^{-1}(Y)$ ha senso anche se $f$ non è invertibile.

**Proposizione.** Sia $f:U\to V$ lineare.
1. Se $W$ è un sottospazio di $U$, allora $f(W)$ è un sottospazio di $V$.
2. Se $Z$ è un sottospazio di $V$, allora $f^{-1}(Z)$ è un sottospazio di $U$.

**Dimostrazione.** (1) $\underline0_V=f(\underline0_U)\in f(W)$. Se $v_1=f(w_1)$ e $v_2=f(w_2)$ con $w_1,w_2\in W$, allora $av_1+bv_2=f(aw_1+bw_2)$, e $aw_1+bw_2\in W$ perché $W$ è un sottospazio. (2) $f(\underline0_U)=\underline0_V\in Z$, quindi $\underline0_U\in f^{-1}(Z)$. Se $u_1,u_2\in f^{-1}(Z)$, cioè $f(u_1),f(u_2)\in Z$, allora $f(au_1+bu_2)=af(u_1)+bf(u_2)\in Z$, quindi $au_1+bu_2\in f^{-1}(Z)$. $\square$

## Nucleo e immagine
Due casi particolari sono fondamentali:
- l'**immagine** $\text{Im}\,f=f(U)$, che è un sottospazio di $V$
- il **nucleo** $\text{Ker}\,f=f^{-1}(\{\underline0_V\})=\{u\in U\mid f(u)=\underline0_V\}$, l'insieme dei vettori che vengono mandati nel vettore nullo, che è un sottospazio di $U$

L'immagine misura la suriettività: $f$ è suriettiva se e solo se $\text{Im}\,f=V$. Il nucleo misura l'iniettività.

**Proposizione.** Un'applicazione lineare $f$ è iniettiva se e solo se $\text{Ker}\,f=\{\underline0_U\}$.

**Dimostrazione.** Se $f$ è iniettiva e $u\in\text{Ker}\,f$, allora $f(u)=\underline0_V=f(\underline0_U)$, e per l'iniettività $u=\underline0_U$. Viceversa, se $\text{Ker}\,f=\{\underline0_U\}$ e $f(u_1)=f(u_2)$, per la linearità $f(u_1-u_2)=\underline0_V$, quindi $u_1-u_2\in\text{Ker}\,f$, cioè $u_1=u_2$. $\square$

Per una funzione qualsiasi, verificare l'iniettività richiede di confrontare tutte le coppie di punti; per un'applicazione lineare basta controllare quali vettori vanno in $\underline0$.

### Il caso delle matrici
Per $f_A(X)=AX$, con $A=(C_1,\dots,C_n)\in K^{m,n}$:
- $\text{Im}\,f_A=\mathcal{L}(C_1,\dots,C_n)$, perché $AX=x_1C_1+\dots+x_nC_n$; quindi $\dim\text{Im}\,f_A=\text{rk}\,A$ (per Kronecker)
- $\text{Ker}\,f_A=\{X\mid AX=\underline0\}$ è lo spazio delle soluzioni del sistema omogeneo; quindi $\dim\text{Ker}\,f_A=n-\text{rk}\,A$

Sommando si ottiene $\dim\text{Ker}\,f_A+\dim\text{Im}\,f_A=n$, la dimensione dello spazio di partenza.

Calcoliamo nucleo e immagine di $f_A:\mathbb{R}^3\to\mathbb{R}^2$ con $A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix}$. La seconda riga è il doppio della prima, quindi $\text{rk}\,A=1$. Il nucleo ha dimensione $3-1=2$, e $f_A$ non è iniettiva: è il piano $x+2y+3z=0$, cioè
$$\text{Ker}\,f_A=\{(-2y-3z,y,z)\}=\mathcal{L}\big((-2,1,0),(-3,0,1)\big)$$
L'immagine ha dimensione 1, quindi $f_A$ non è suriettiva (lo spazio di arrivo ha dimensione 2): è generata dalle colonne $(1,2)$, $(2,4)=2(1,2)$, $(3,6)=3(1,2)$, cioè $\text{Im}\,f_A=\mathcal{L}\big((1,2)\big)$.

Come secondo esempio consideriamo $f_A:\mathbb{R}^3\to\mathbb{R}^4$ con
$$A=\begin{pmatrix}1&3&4\\1&5&6\\1&0&1\\0&1&1\end{pmatrix}$$
La terza colonna è la somma delle prime due, e le prime due sono indipendenti, quindi $\text{rk}\,A=2$. L'immagine ha dimensione 2 ed è generata dalle prime due colonne; il nucleo ha dimensione $3-2=1$, e dalle ultime due equazioni $x+z=0$, $y+z=0$ si trova $\text{Ker}\,f_A=\mathcal{L}\big((1,1,-1)\big)$. L'applicazione non è né iniettiva né suriettiva.

Calcolare una controimmagine significa risolvere un sistema. La controimmagine del vettore $(2,4,-1,1)$ è l'insieme delle soluzioni di $AX=(2,4,-1,1)^t$: riducendo la matrice completa si trova che entrambi i ranghi valgono 2, e le soluzioni sono
$$f_A^{-1}\big(\{(2,4,-1,1)\}\big)=\{(-1-z,\ 1-z,\ z)\mid z\in\mathbb{R}\}=\{(-1,1,0)+z(-1,-1,1)\}$$
Si noti la struttura: una soluzione particolare più il nucleo. La controimmagine del sottospazio $Z=\{x+y+z+2t=0\}$ si ottiene invece imponendo che $AX$ soddisfi l'equazione di $Z$: sostituendo $AX=(a+3b+4c,\ a+5b+6c,\ a+c,\ b+c)$ si trova $f_A^{-1}(Z)=\{(a,b,c)\mid3a+10b+13c=0\}$.

Con un parametro: per $f_A:\mathbb{R}^4\to\mathbb{R}^3$ con $A=\begin{pmatrix}1&2&3&4\\1&1&2&2\\2&3&5&h\end{pmatrix}$, riducendo si trova una matrice con terza riga $(0,0,0,h-6)$. Per $h\neq6$ il rango è 3: l'immagine è tutto $\mathbb{R}^3$ (suriettiva), il nucleo ha dimensione 1 (non iniettiva). Per $h=6$ il rango scende a 2, e immagine e nucleo hanno entrambi dimensione 2.

## Il teorema sulle dimensioni
Per le applicazioni definite da matrici abbiamo visto che $\dim\text{Ker}+\dim\text{Im}$ è uguale alla dimensione dello spazio di partenza. Questo vale in generale.

**Teorema (sulle dimensioni, o del rango).** Se $f:U\to V$ è lineare e $U$ ha dimensione finita,
$$\dim U=\dim\text{Ker}\,f+\dim\text{Im}\,f$$

Intuitivamente: le dimensioni di $U$ si "distribuiscono" tra quelle che vengono schiacciate su $\underline0$ (il nucleo) e quelle che sopravvivono nell'immagine.

**Corollario.** Sia $f:U\to V$ lineare.
1. Se $f$ è iniettiva, $\dim U\leq\dim V$.
2. Se $f$ è suriettiva, $\dim U\geq\dim V$.
3. Se $f$ è biettiva, $\dim U=\dim V$.

**Dimostrazione.** (1) Se $f$ è iniettiva, $\text{Ker}\,f=\{\underline0\}$ ha dimensione 0, e quindi $\dim U=\dim\text{Im}\,f\leq\dim V$, perché l'immagine è un sottospazio di $V$. (2) Se $f$ è suriettiva, $\text{Im}\,f=V$, e quindi $\dim U=\dim\text{Ker}\,f+\dim V\geq\dim V$. (3) Segue da (1) e (2). $\square$

Ad esempio non esistono applicazioni lineari iniettive da $\mathbb{R}^3$ in $\mathbb{R}^2$, né suriettive da $\mathbb{R}^2$ in $\mathbb{R}^3$.

## Isomorfismi
Un'applicazione lineare biettiva si chiama **isomorfismo**. Essendo biettiva, è invertibile: esiste la funzione inversa $f^{-1}:V\to U$, definita da $f^{-1}(v)=u\iff f(u)=v$, con $f^{-1}\circ f=\text{id}_U$ e $f\circ f^{-1}=\text{id}_V$.

**Proposizione.** L'inversa di un isomorfismo è un isomorfismo.

**Dimostrazione.** $f^{-1}$ è biettiva; resta da provare che è lineare, cioè che $f^{-1}(a_1v_1+a_2v_2)=a_1f^{-1}(v_1)+a_2f^{-1}(v_2)$. Poiché $f$ è iniettiva, basta verificare che i due membri hanno la stessa immagine tramite $f$. Per la linearità di $f$,
$$f\big(a_1f^{-1}(v_1)+a_2f^{-1}(v_2)\big)=a_1f(f^{-1}(v_1))+a_2f(f^{-1}(v_2))=a_1v_1+a_2v_2$$
che è proprio l'immagine del primo membro. $\square$

Per le applicazioni $f_A:K^n\to K^n$ definite da una matrice quadrata, $f_A$ è un isomorfismo se e solo se $\text{rk}\,A=n$, cioè se e solo se $\det A\neq0$, e in tal caso $f_A^{-1}=f_{A^{-1}}$.

Ad esempio, per $A=\begin{pmatrix}3&2\\1&h\end{pmatrix}$, si ha $\det A=3h-2$. Per $h\neq\frac{2}{3}$ l'applicazione $f_A$ ha immagine di dimensione 2, quindi è suriettiva, e per il teorema sulle dimensioni il nucleo ha dimensione 0, quindi è anche iniettiva: è un isomorfismo, con inversa associata alla matrice
$$A^{-1}=\frac{1}{3h-2}\begin{pmatrix}h&-2\\-1&3\end{pmatrix}$$
Per $h=\frac{2}{3}$ non è né iniettiva né suriettiva.

## Composizione di applicazioni lineari
**Proposizione.** Se $f:U\to V$ e $g:V\to W$ sono lineari, anche $g\circ f:U\to W$ è lineare.

Infatti $g(f(a_1u_1+a_2u_2))=g(a_1f(u_1)+a_2f(u_2))=a_1g(f(u_1))+a_2g(f(u_2))$.

Per le applicazioni definite da matrici, se $A\in K^{n,m}$ e $B\in K^{p,n}$,
$$f_B\circ f_A(X)=B(AX)=(BA)X\qquad\text{cioè}\qquad f_B\circ f_A=f_{BA}$$
La composizione di applicazioni corrisponde al **prodotto** delle matrici (nell'ordine "rovesciato": prima si applica $A$, poi $B$, e la matrice è $BA$). È questa la vera ragione per cui il prodotto tra matrici è definito righe per colonne.

Ad esempio, con $f_A:\mathbb{R}^3\to\mathbb{R}^2$ e $f_B:\mathbb{R}^2\to\mathbb{R}^4$ date da
$$A=\begin{pmatrix}1&3&1\\2&5&4\end{pmatrix}\qquad B=\begin{pmatrix}2&1\\3&3\\4&1\\5&3\end{pmatrix}\qquad BA=\begin{pmatrix}4&11&6\\9&24&15\\6&17&8\\11&30&17\end{pmatrix}$$
la composizione $f_B\circ f_A:\mathbb{R}^3\to\mathbb{R}^4$ ha matrice $BA$, di rango 2: l'immagine ha dimensione 2 e il nucleo dimensione 1, e si trova $\text{Ker}(f_B\circ f_A)=\mathcal{L}\big((7,-2,-1)\big)$.

## Endomorfismi
Un'applicazione lineare da uno spazio in sé stesso, $f:V\to V$, si chiama **endomorfismo**.

**Proposizione.** Un endomorfismo di uno spazio di dimensione finita è iniettivo se e solo se è suriettivo.

**Dimostrazione.** Se $f$ è iniettivo, $\dim\text{Ker}\,f=0$, e per il teorema sulle dimensioni $\dim\text{Im}\,f=\dim V$, quindi $\text{Im}\,f=V$. Viceversa, se $f$ è suriettivo, $\dim\text{Im}\,f=\dim V$, e quindi $\dim\text{Ker}\,f=0$. $\square$

Per un endomorfismo, quindi, basta verificare una sola delle due proprietà per sapere che è un isomorfismo. Ad esempio, per $f_A:\mathbb{R}^3\to\mathbb{R}^3$ con
$$A=\begin{pmatrix}1&1&1\\2&3&1\\3&1&h\end{pmatrix}$$
si ha $\det A=h-5$. Per $h\neq5$ il rango è 3, $f_A$ è suriettivo e quindi anche iniettivo: è un isomorfismo, con $\text{Ker}\,f_A=\{\underline0\}$ e $\text{Im}\,f_A=\mathbb{R}^3$. Per $h=5$ il rango è 2: l'immagine è $\mathcal{L}\big((1,2,3),(1,3,1)\big)$, e con i minori a segno alterno delle prime due righe si trova $\text{Ker}\,f_A=\mathcal{L}\big((-2,1,1)\big)$.

---
# Matrice associata e diagonalizzazione
## Un'applicazione lineare è determinata dai valori su una base
**Proposizione.** Siano $U$ e $V$ due $K$-spazi vettoriali, $\mathcal{B}=\{u_1,\dots,u_n\}$ una base di $U$ e $v_1,\dots,v_n$ vettori qualsiasi di $V$. Allora esiste una e una sola applicazione lineare $f:U\to V$ tale che $f(u_i)=v_i$ per $1\leq i\leq n$.

Il motivo è che ogni vettore di $U$ si scrive in modo unico come $u=a_1u_1+\dots+a_nu_n$, e per la linearità deve essere $f(u)=a_1v_1+\dots+a_nv_n$. Per conoscere un'applicazione lineare basta quindi conoscerla sui vettori di una base.

In particolare, un'applicazione $f:K^n\to K^m$ è $f_M$ per un'unica matrice $M=M(f)$, la cui $i$-esima colonna è $f(e_i)$, immagine dell'$i$-esimo vettore della base canonica.

Consideriamo ad esempio l'applicazione lineare $f:\mathbb{R}^2\to\mathbb{R}^2$ tale che
$$f(3,1)=(5,13)\qquad f(1,3)=(7,15)$$
e cerchiamo $M(f)$. I vettori $u_1=(3,1)$ e $u_2=(1,3)$ formano una base, perché $\det\begin{pmatrix}3&1\\1&3\end{pmatrix}=8\neq0$, quindi $f$ è ben definita. Per trovare $f(e_1)$ e $f(e_2)$ bisogna esprimere $e_1$ ed $e_2$ come combinazioni lineari di $u_1,u_2$. Da $u_1=3e_1+e_2$ e $u_2=e_1+3e_2$ si ricava
$$e_1=\frac{3}{8}u_1-\frac{1}{8}u_2\qquad e_2=-\frac{1}{8}u_1+\frac{3}{8}u_2$$
e quindi, per la linearità,
$$f(e_1)=\frac{3}{8}(5,13)-\frac{1}{8}(7,15)=(1,3)\qquad f(e_2)=-\frac{1}{8}(5,13)+\frac{3}{8}(7,15)=(2,4)$$
Allora $M(f)=\begin{pmatrix}1&2\\3&4\end{pmatrix}$, e si verifica che $M(f)\begin{pmatrix}3\\1\end{pmatrix}=\begin{pmatrix}5\\13\end{pmatrix}$ e $M(f)\begin{pmatrix}1\\3\end{pmatrix}=\begin{pmatrix}7\\15\end{pmatrix}$.

## Matrici simili
**Definizione.** Due matrici $A,B\in K^{n,n}$ si dicono **simili** se esiste una matrice invertibile $P\in K^{n,n}$ tale che
$$A=P^{-1}BP$$

Il significato è che $A$ e $B$ rappresentano lo **stesso endomorfismo** rispetto a basi diverse: $P$ è la matrice del cambiamento di base. Matrici simili condividono quindi tutte le proprietà "intrinseche" dell'endomorfismo.

**Proposizione.** La similitudine è una relazione di equivalenza su $K^{n,n}$.

**Dimostrazione.** È **riflessiva**: $A=I^{-1}AI$. È **simmetrica**: se $A=P^{-1}BP$, moltiplicando a sinistra per $P$ e a destra per $P^{-1}$ si ottiene $B=PAP^{-1}=Q^{-1}AQ$ con $Q=P^{-1}$. È **transitiva**: se $A=P^{-1}BP$ e $B=Q^{-1}CQ$, allora
$$A=P^{-1}(Q^{-1}CQ)P=(QP)^{-1}C(QP)$$
quindi $A$ è simile a $C$, con matrice di passaggio $T=QP$. $\square$

Ad esempio, con $A=\begin{pmatrix}1&0\\0&3\end{pmatrix}$ e $P=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ (con $\det P=1$ e $P^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$), la matrice
$$B=P^{-1}AP=\begin{pmatrix}-1&-2\\4&5\end{pmatrix}$$
è simile ad $A$.

Una matrice **scalare** $S=hI$ è simile solo a sé stessa: se $A=P^{-1}(hI)P$, allora $A=hP^{-1}P=hI=S$.

## Il polinomio caratteristico
Per riconoscere matrici simili servono degli **invarianti**, quantità che non cambiano per similitudine. Il più importante è il polinomio caratteristico.

**Definizione.** Si chiama **polinomio caratteristico** di $A\in K^{n,n}$ il polinomio nell'indeterminata $x$
$$P_A(x)=\det(A-xI)$$

Per la matrice $B=\begin{pmatrix}-1&-2\\4&5\end{pmatrix}$ dell'esempio precedente:
$$P_B(x)=\det\begin{pmatrix}-1-x&-2\\4&5-x\end{pmatrix}=(-1-x)(5-x)+8=x^2-4x+3$$

Per una generica matrice $2\times2$ si ottiene
$$P_A(x)=\det\begin{pmatrix}a-x&b\\c&d-x\end{pmatrix}=x^2-(a+d)x+(ad-bc)=x^2-(\text{tr}\,A)\,x+\det A$$
e per una matrice $3\times3$
$$P_A(x)=-x^3+(\text{tr}\,A)\,x^2-(t_2A)\,x+\det A$$
dove $t_2A$ è la somma dei **minori principali di ordine 2**, quelli che hanno sulla diagonale elementi della diagonale di $A$:
$$t_2A=\det\begin{pmatrix}a_{11}&a_{12}\\a_{21}&a_{22}\end{pmatrix}+\det\begin{pmatrix}a_{11}&a_{13}\\a_{31}&a_{33}\end{pmatrix}+\det\begin{pmatrix}a_{22}&a_{23}\\a_{32}&a_{33}\end{pmatrix}$$
Ad esempio, per $A=\begin{pmatrix}1&1&1\\1&2&3\\2&3&4\end{pmatrix}$ si ha $\text{tr}\,A=7$, $t_2A=1+2-1=2$ e $\det A=0$, quindi $P_A(x)=-x^3+7x^2-2x$. Per la matrice con tutti gli elementi uguali a 1, $\text{tr}\,A=3$, $t_2A=0$, $\det A=0$, e $P_A(x)=-x^3+3x^2$.

**Proposizione.** Due matrici simili hanno lo stesso polinomio caratteristico.

**Dimostrazione.** Se $A=P^{-1}BP$, scrivendo $xI=P^{-1}(xI)P$ e usando il teorema di Binet:
$$P_A(x)=\det(P^{-1}BP-P^{-1}(xI)P)=\det\big(P^{-1}(B-xI)P\big)=\det P^{-1}\cdot\det(B-xI)\cdot\det P=\det(B-xI)=P_B(x)$$
perché $\det P^{-1}\cdot\det P=\det(P^{-1}P)=1$. $\square$

Di conseguenza anche traccia e determinante, che sono coefficienti del polinomio caratteristico, sono invarianti per similitudine. Il viceversa però è falso: $O=\begin{pmatrix}0&0\\0&0\end{pmatrix}$ e $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ hanno entrambe polinomio caratteristico $x^2$, ma non sono simili, perché $O$ è scalare e quindi è simile solo a sé stessa.

## Matrici diagonalizzabili
**Definizione.** Una matrice $A\in K^{n,n}$ si dice **diagonalizzabile** se è simile a una matrice diagonale.

Le matrici diagonali sono le più semplici possibili: le loro potenze, il loro determinante, il loro comportamento come applicazioni lineari si leggono subito. Diagonalizzare una matrice significa trovare una base in cui l'endomorfismo che rappresenta "agisce in modo semplice", moltiplicando ogni vettore della base per un numero.

Ad esempio la matrice $\begin{pmatrix}-1&-2\\4&5\end{pmatrix}$ è diagonalizzabile, perché è simile a $D=\begin{pmatrix}1&0\\0&3\end{pmatrix}$, come abbiamo visto. Si noti che gli elementi diagonali di $D$, cioè 1 e 3, sono esattamente le radici del polinomio caratteristico $x^2-4x+3=(x-1)(x-3)$: non è un caso, come vedremo.

## Autovalori e autovettori
Il problema centrale è stabilire **quando** una matrice è diagonalizzabile, e in tal caso come trovare la matrice diagonale e la matrice di passaggio. La chiave sono gli autovalori.

**Definizione.** Sia $f:V\to V$ un endomorfismo. Uno scalare $\lambda\in K$ si dice **autovalore** di $f$ se esiste un vettore $v\neq\underline0$ tale che
$$f(v)=\lambda v$$
Ogni vettore $v\neq\underline0$ con questa proprietà si chiama **autovettore** associato a $\lambda$.

Un autovettore è quindi un vettore che $f$ non "ruota", ma si limita a dilatare o contrarre (o ribaltare) del fattore $\lambda$. Per una matrice diagonale $A=\begin{pmatrix}\lambda_1&0\\0&\lambda_2\end{pmatrix}$ si ha $f_A(e_1)=\lambda_1e_1$ e $f_A(e_2)=\lambda_2e_2$: i vettori della base canonica sono autovettori, e gli elementi diagonali sono autovalori. In generale, per una matrice diagonale tutti gli elementi della diagonale principale sono autovalori.

Questa osservazione chiarisce il significato della diagonalizzazione: una matrice è diagonalizzabile se e solo se esiste una **base formata da autovettori**. In quella base l'endomorfismo agisce semplicemente moltiplicando ogni vettore per il suo autovalore.

**Proposizione.** $\lambda\in K$ è un autovalore di $f_A$ se e solo se $P_A(\lambda)=0$, cioè se e solo se $\lambda$ è una radice del polinomio caratteristico.

**Dimostrazione.** $\lambda$ è autovalore se e solo se esiste $X\neq\underline0$ con $AX=\lambda X$, cioè $(A-\lambda I)X=\underline0$. Un sistema omogeneo quadrato ha soluzioni non nulle se e solo se la sua matrice ha determinante nullo, cioè $\det(A-\lambda I)=P_A(\lambda)=0$. $\square$

## Autospazi e molteplicità
Se $\lambda$ è un autovalore di $A$, l'insieme
$$V_\lambda=\{X\in K^n\mid(A-\lambda I)X=\underline0\}$$
formato dagli autovettori associati a $\lambda$ e dal vettore nullo, è un sottospazio (lo spazio delle soluzioni di un sistema omogeneo), e si chiama **autospazio** associato a $\lambda$. La sua dimensione è
$$\dim V_\lambda=n-\text{rk}(A-\lambda I)$$

Ogni autovalore ha due "molteplicità":
- la **molteplicità geometrica** $g_\lambda=\dim V_\lambda$, cioè quanti autovettori indipendenti gli corrispondono
- la **molteplicità algebrica** $m_\lambda$, cioè la sua molteplicità come radice del polinomio caratteristico: il numero $m$ tale che $P_A(x)=(x-\lambda)^mQ(x)$ con $Q(\lambda)\neq0$ (per il teorema di Ruffini)

Entrambe sono almeno 1, e vale sempre
$$1\leq g_\lambda\leq m_\lambda$$

**Teorema (sulla diagonalizzazione).** Una matrice $A\in K^{n,n}$ è diagonalizzabile se e solo se:
1. tutte le radici del polinomio caratteristico appartengono al campo $K$
2. per ogni autovalore $\lambda$ si ha $g_\lambda=m_\lambda$

In tal caso, una matrice diagonale simile ad $A$ ha sulla diagonale gli autovalori, ciascuno ripetuto tante volte quanto la sua molteplicità, e la matrice di passaggio $P$ (detta **matrice diagonalizzante**) ha come colonne gli autovettori di una base di autovettori, nello stesso ordine.

Si noti che, se un autovalore ha molteplicità algebrica 1, la condizione 2 è automatica ($1\leq g\leq m=1$). In particolare: **se il polinomio caratteristico ha $n$ radici distinte nel campo, la matrice è diagonalizzabile**. La condizione va controllata solo per gli autovalori multipli.

## Esempi
**Radici non nel campo.** La matrice $A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ ha $P_A(x)=x^2+1$, che non ha radici reali: non è diagonalizzabile su $\mathbb{R}$. Su $\mathbb{C}$ invece $x^2+1=(x-i)(x+i)$ ha due radici distinte, e $A$ è diagonalizzabile. (Geometricamente, $A$ è una rotazione di 90°: nessun vettore reale viene mandato in un suo multiplo.)

**Molteplicità geometrica troppo bassa.** La matrice $A=\begin{pmatrix}3&1\\0&3\end{pmatrix}$ ha $P_A(x)=(x-3)^2$, con l'unico autovalore 3 di molteplicità algebrica 2. Ma
$$g_3=2-\text{rk}\begin{pmatrix}0&1\\0&0\end{pmatrix}=2-1=1<2=m_3$$
quindi $A$ non è diagonalizzabile. Lo stesso accade per $A=\begin{pmatrix}1&2&5\\0&1&4\\0&0&3\end{pmatrix}$, triangolare, con $P_A(x)=-(x-1)^2(x-3)$: l'autovalore 1 ha $m_1=2$ ma $g_1=3-\text{rk}\begin{pmatrix}0&2&5\\0&0&4\\0&0&2\end{pmatrix}=3-2=1$.

**Una diagonalizzazione completa ($2\times2$).** Sia $A=\begin{pmatrix}3&1\\2&4\end{pmatrix}$. Si ha $P_A(x)=x^2-7x+10=(x-2)(x-5)$: due autovalori distinti, quindi $A$ è diagonalizzabile. Per trovare la matrice diagonalizzante si calcolano gli autospazi:
- $V_2$: $(A-2I)X=\underline0$, cioè $\begin{pmatrix}1&1\\2&2\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\underline0$, cioè $a+b=0$; un autovettore è $v_1=(1,-1)$
- $V_5$: $\begin{pmatrix}-2&1\\2&-1\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\underline0$, cioè $2a-b=0$; un autovettore è $v_2=(1,2)$

Mettendo gli autovettori come colonne:
$$P=\begin{pmatrix}1&1\\-1&2\end{pmatrix}\qquad P^{-1}AP=\begin{pmatrix}2&0\\0&5\end{pmatrix}$$

**Un caso $3\times3$ non diagonalizzabile.** Sia $A=\begin{pmatrix}2&1&2\\1&2&3\\2&2&6\end{pmatrix}$. Si ha $\text{tr}\,A=10$, $t_2A=3+8+6=17$, $\det A=8$, quindi
$$P_A(x)=-x^3+10x^2-17x+8$$
Si cercano le radici tra i divisori del termine noto: $x=1$ è una radice, e con la regola di Ruffini $x^3-10x^2+17x-8=(x-1)(x^2-9x+8)=(x-1)^2(x-8)$. L'autovalore 8 è semplice; l'autovalore 1 ha $m_1=2$, ma
$$g_1=3-\text{rk}\begin{pmatrix}1&1&2\\1&1&3\\2&2&5\end{pmatrix}=3-2=1$$
quindi $A$ non è diagonalizzabile.

**Un caso $3\times3$ diagonalizzabile.** Sia $A=\begin{pmatrix}2&1&1\\1&2&1\\1&1&2\end{pmatrix}$. Si ha $\text{tr}\,A=6$, $t_2A=9$, $\det A=4$, quindi $P_A(x)=-x^3+6x^2-9x+4=-(x-1)^2(x-4)$. Per l'autovalore doppio:
$$g_1=3-\text{rk}\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}=3-1=2=m_1$$
quindi $A$ è diagonalizzabile. Gli autospazi:
- $V_1$: $a+b+c=0$, cioè $(a,b,-a-b)=a(1,0,-1)+b(0,1,-1)$; base $v_1=(1,0,-1)$, $v_2=(0,1,-1)$
- $V_4$: il sistema $-2a+b+c=0$, $a-2b+c=0$ ha, con i minori a segno alterno, la soluzione $(3,3,3)$; base $v_3=(1,1,1)$

$$P=\begin{pmatrix}1&0&1\\0&1&1\\-1&-1&1\end{pmatrix}\qquad P^{-1}AP=\begin{pmatrix}1&0&0\\0&1&0\\0&0&4\end{pmatrix}$$

---
## Esercizi d'esame
### Endomorfismo dato sui vettori della base (compito del 27/1/2025)
Siano $u=(-1,1,3,5)$, $v=(5,3,1,-1)$, $w=(0,0,1,2)$, e sia $f:\mathbb{R}^4\to\mathbb{R}^4$ l'endomorfismo tale che
$$f(e_1)=u+hw\qquad f(e_2)=-v\qquad f(e_3)=u+v\qquad f(e_4)=u-v$$
**Nucleo e immagine.** Le immagini dei vettori della base canonica sono le colonne della matrice associata:
$$M(f)=\begin{pmatrix}-1&-5&4&-6\\1&-3&4&-2\\h+3&-1&4&2\\2h+5&1&4&6\end{pmatrix}$$
L'immagine è generata da $u+hw$, $-v$, $u+v$, $u-v$. Dalla somma e dalla differenza degli ultimi due si ottengono $2u$ e $2v$, quindi $u,v\in\text{Im}\,f$; e da $u+hw$ si ottiene $hw$. Quindi:
- se $h=0$, $\text{Im}\,f=\mathcal{L}(u,v)$, di dimensione 2 ($u$ e $v$ sono indipendenti), e $\dim\text{Ker}\,f=2$, con base $\{(-1,1,1,0),(-1,-1,0,1)\}$
- se $h\neq0$, $\text{Im}\,f=\mathcal{L}(u,v,w)$, di dimensione 3, e $\dim\text{Ker}\,f=1$, con $\text{Ker}\,f=\mathcal{L}\big((0,2,1,-1)\big)$

**Diagonalizzabilità per $h=0$.** Il polinomio caratteristico di una matrice $4\times4$ è
$$P(x)=x^4-(\text{tr}\,M)x^3+(t_2M)x^2-(t_3M)x+\det M$$
dove $t_3M$ è la somma dei minori principali di ordine 3. Attenzione: per calcolare il polinomio caratteristico non si può ridurre la matrice per righe prima di sottrarre $x$ sulla diagonale, perché la riduzione non conserva il polinomio caratteristico.

Per $h=0$ il rango è 2, quindi $\det M=0$ e $t_3M=0$ (tutti i minori di ordine 3 sono nulli), e
$$P(x)=x^2\big(x^2-(\text{tr}\,M)x+t_2M\big)=x^2(x^2-6x+8)=x^2(x-2)(x-4)$$
Gli autovalori 2 e 4 sono semplici. Per l'autovalore 0, con $m_0=2$, si ha $g_0=4-\text{rk}\,M=4-2=2$. Quindi $f$ è diagonalizzabile.

### Endomorfismo con parametro (compito del 17/2/2025)
Sia $f:\mathbb{R}^3\to\mathbb{R}^3$, $f(x,y,z)=(x-y+hz,\ x-2y+z,\ hx+y+z)$. La matrice associata ha come colonne $f(e_1),f(e_2),f(e_3)$:
$$M=\begin{pmatrix}1&-1&h\\1&-2&1\\h&1&1\end{pmatrix}\qquad\det M=2(h^2-1)$$
**Nucleo e immagine.** Per $h\neq\pm1$ il rango è 3, $f$ è un isomorfismo, $\text{Ker}\,f=\{\underline0\}$ e $\text{Im}\,f=\mathbb{R}^3$. Per $h=\pm1$ il rango è 2: per $h=-1$ si trova $\text{Ker}\,f=\mathcal{L}\big((3,2,1)\big)$ e per $h=1$ $\text{Ker}\,f=\mathcal{L}\big((1,0,-1)\big)$, con immagine generata dalle prime due colonne.

**Diagonalizzabilità (semplicità).** Un endomorfismo diagonalizzabile si dice anche **semplice**. Sviluppando il determinante e raccogliendo,
$$P(x)=(-2-x)\big[(1-x)^2-h^2\big]=(-2-x)(1+h-x)(1-h-x)$$
con radici $-2$, $1+h$, $1-h$. Le radici sono tutte reali, e il problema sono i valori di $h$ per cui due coincidono:
- $1+h=-2$, cioè $h=-3$: l'autovalore $-2$ è doppio, e $g_{-2}=3-\text{rk}(M+2I)=3-2=1$, quindi $f$ **non** è diagonalizzabile
- $1-h=-2$, cioè $h=3$: anche qui $-2$ è doppio con $g_{-2}=1$, **non** diagonalizzabile
- $1+h=1-h$, cioè $h=0$: l'autovalore 1 è doppio, con $g_1=3-\text{rk}(M-I)=1$, **non** diagonalizzabile
- per tutti gli altri valori di $h$ le tre radici sono distinte, e $f$ è diagonalizzabile

### Controimmagine di un sottospazio (compito del 21/3/2025)
Sia $f:\mathbb{R}^5\to\mathbb{R}^2$ l'applicazione lineare con $f(e_1)=v$, $f(e_2)=2v$, $f(e_3)=-v$, dove $v=(2,3)$, e con $f(e_4)$ e $f(e_5)$ dipendenti da un parametro $h$. Quando un dato è assegnato su una somma di vettori, come $f(e_1+e_5)$, il valore sul singolo vettore si ricava per linearità: $f(e_5)=f(e_1+e_5)-f(e_1)$. Negli appunti la matrice che si ottiene è
$$M(f)=\begin{pmatrix}2&4&-2&2h&-2\\3&6&-3&9&-h\end{pmatrix}$$
Le prime tre colonne sono proporzionali a $v$, quindi il rango dipende dal minore $\det\begin{pmatrix}-2&2h\\-3&9\end{pmatrix}=6(h-3)$. Per $h\neq3$ il rango è 2: $f$ è suriettiva, $\text{Im}\,f=\mathbb{R}^2$ e $\dim\text{Ker}\,f=5-2=3$. Per $h=3$ tutte le colonne sono multiple di $v$: $\text{Im}\,f=\mathcal{L}(v)$ e $\dim\text{Ker}\,f=4$, con $\text{Ker}\,f$ di equazione $x_1+2x_2-x_3+3x_4-x_5=0$.

Per calcolare la controimmagine $f^{-1}\big(\mathcal{L}(v)\big)$ nel caso $h=0$ si scrive prima l'equazione della retta $\mathcal{L}(v)$, cioè $\det\begin{pmatrix}x&y\\2&3\end{pmatrix}=0$, ovvero $3x-2y=0$, e poi si impone che le componenti di
$$f(x_1,\dots,x_5)=(2x_1+4x_2-2x_3-2x_5,\ \ 3x_1+6x_2-3x_3+9x_4)$$
la soddisfino. Sostituendo, quasi tutti i termini si cancellano e resta $-18x_4-6x_5=0$, cioè
$$f^{-1}\big(\mathcal{L}(v)\big):\ 3x_4+x_5=0$$
un sottospazio di dimensione 4 in $\mathbb{R}^5$.

---
# Geometria
## Lo spazio affine
Con la geometria si passa dai vettori ai **punti**. Si chiama **spazio affine** di dimensione $n$ su un campo $K$ l'insieme $\mathbb{A}^n_K=K^n$, i cui elementi si chiamano **punti**; se $P=(a_1,\dots,a_n)$, i numeri $a_1,\dots,a_n$ sono le **coordinate** di $P$. Per $n=1,2,3$ si parla rispettivamente di **retta**, **piano** e **spazio affine tridimensionale**. Ad esempio il piano affine reale $\mathbb{A}^2_\mathbb{R}$ è il piano cartesiano, in cui il punto $P=(a_1,a_2)$ ha ascissa $a_1$ e ordinata $a_2$.

Come insiemi $\mathbb{A}^n_K$ e $K^n$ coincidono; la differenza è di punto di vista. Un punto rappresenta una **posizione**, un vettore uno **spostamento**: ha senso sommare due spostamenti, ma non due posizioni.

## Vettori geometrici
Dati due punti distinti $A$ e $B$ di $\mathbb{A}^n_\mathbb{R}$, il segmento $AB$ si può percorrere in due versi; scelto un verso, si ottiene un **segmento orientato** $\overrightarrow{AB}$, da $A$ verso $B$.

Due segmenti orientati $\overrightarrow{AB}$ e $\overrightarrow{CD}$ si dicono **equipollenti** se giacciono su rette parallele, hanno lo stesso verso e la stessa lunghezza: in pratica, se uno si ottiene dall'altro con una traslazione. L'equipollenza è una relazione di equivalenza, e le sue classi di equivalenza si chiamano **vettori geometrici**. Il vettore geometrico individuato da $\overrightarrow{AB}$ si indica con $[\overrightarrow{AB}]$.

Ogni vettore geometrico si può rappresentare con un segmento orientato che parte dall'origine $O$, e allora è individuato dalle coordinate del punto finale: $[\overrightarrow{OA}]$ corrisponde alle coordinate di $A$. In questo modo l'insieme dei vettori geometrici si identifica con lo spazio vettoriale $\mathbb{R}^n$, e i vettori geometrici si possono sommare e moltiplicare per scalari. Ad esempio il vettore $v=(3,2)\in\mathbb{R}^2$ è rappresentato dalla freccia che va dall'origine al punto $(3,2)$. In generale, se $A=(a_1,\dots,a_n)$ e $B=(b_1,\dots,b_n)$, il vettore $[\overrightarrow{AB}]$ ha componenti $B-A=(b_1-a_1,\dots,b_n-a_n)$.

Due vettori non nulli $u$ e $v$ sono **paralleli** se uno è multiplo dell'altro, $u=av$ con $a\neq0$, cioè se $\mathcal{L}(u)=\mathcal{L}(v)$. In termini di componenti, $u$ è parallelo a $v$ se e solo se
$$\text{rk}\begin{pmatrix}a_1&\cdots&a_n\\b_1&\cdots&b_n\end{pmatrix}=1$$
Ad esempio $u=(1,1,2,3)$ e $v=(2,2,4,h)$ sono paralleli se e solo se il minore $\det\begin{pmatrix}2&3\\4&h\end{pmatrix}=2h-12$ si annulla (gli altri sono già nulli), cioè per $h=6$; infatti allora $v=2u$.

## Prodotto scalare, norma e angoli
Per parlare di lunghezze e angoli serve un'operazione nuova.

**Definizione.** Il **prodotto scalare euclideo** di $u=(a_1,\dots,a_n)$ e $v=(b_1,\dots,b_n)$ è il numero reale
$$u\cdot v=a_1b_1+\dots+a_nb_n=\sum_{i=1}^na_ib_i$$

Il prodotto scalare è:
- **bilineare**: $(au+bv)\cdot w=a\,u\cdot w+b\,v\cdot w$, e analogamente nel secondo argomento
- **simmetrico**: $u\cdot v=v\cdot u$
- **definito positivo**: $u\cdot u\geq0$, e $u\cdot u=0$ se e solo se $u=\underline0$

La **norma** di $u$ è $\lVert u\rVert=\sqrt{u\cdot u}$, e rappresenta la lunghezza del vettore: se $u=[\overrightarrow{AB}]$, allora $\lVert u\rVert$ è la lunghezza del segmento $AB$. Ad esempio $\lVert(2,3)\rVert=\sqrt{4+9}=\sqrt{13}$, in accordo con il teorema di Pitagora.

**Teorema.** Se $\alpha$ è l'angolo formato da due vettori $u$ e $v$,
$$u\cdot v=\lVert u\rVert\,\lVert v\rVert\cos\alpha$$

**Dimostrazione.** I vettori $u$, $v$ e $u-v$ formano un triangolo, e per il teorema di Carnot
$$\lVert u-v\rVert^2=\lVert u\rVert^2+\lVert v\rVert^2-2\lVert u\rVert\lVert v\rVert\cos\alpha$$
D'altra parte, per la bilinearità e la simmetria,
$$\lVert u-v\rVert^2=(u-v)\cdot(u-v)=u\cdot u-2\,u\cdot v+v\cdot v=\lVert u\rVert^2-2\,u\cdot v+\lVert v\rVert^2$$
Confrontando le due espressioni si ottiene $-2\,u\cdot v=-2\lVert u\rVert\lVert v\rVert\cos\alpha$. $\square$

Ne segue la formula per l'angolo tra due vettori:
$$\cos\alpha=\frac{u\cdot v}{\lVert u\rVert\,\lVert v\rVert}$$
Ad esempio, per $u=(1,0)$ e $v=(2,2)$ si ha $u\cdot v=2$, $\lVert u\rVert=1$, $\lVert v\rVert=2\sqrt2$, quindi $\cos\alpha=\frac{1}{\sqrt2}$ e $\alpha=45°$. Per $u=(1,1,2)$ e $v=(2,1,3)$ si ha $u\cdot v=9$, e $\alpha=\arccos\frac{9}{\sqrt6\sqrt{14}}$.

**Condizione di ortogonalità.** Due vettori non nulli sono ortogonali se e solo se
$$u\cdot v=0$$
perché l'angolo è di 90° se e solo se il coseno è nullo.

## Ipersuperfici algebriche
Sia $f\in K[x_1,\dots,x_n]$ un polinomio di grado $d$ nelle indeterminate $x_1,\dots,x_n$. Si chiama **ipersuperficie di grado $d$** definita da $f$ l'insieme dei punti che annullano il polinomio:
$$S=\{P\in\mathbb{A}^n_K\mid f(P)=0\}$$
Per $n=2$ le ipersuperfici si chiamano **curve algebriche**: di grado 1 sono le **rette**, di grado 2 le **coniche**, di grado 3 le **cubiche**. Per $n=3$ si chiamano **superfici algebriche**: di grado 1 sono i **piani**, di grado 2 le **quadriche**.

---
# Geometria lineare nel piano
## La retta
Una retta del piano $\mathbb{A}^2$ è definita da un'equazione di primo grado
$$ax+by+c=0$$
detta **equazione cartesiana** della retta.

Il vettore $v=(a,b)$ dei coefficienti di $x$ e $y$ ha un significato geometrico preciso: è **ortogonale** alla retta. Infatti, se $P_1$ e $P_2$ sono due punti della retta, sottraendo le due equazioni si ottiene $a(x_2-x_1)+b(y_2-y_1)=0$, cioè $v\cdot[\overrightarrow{P_1P_2}]=0$.

Un vettore $u=(\alpha,\beta)$ parallelo alla retta deve quindi essere ortogonale a $(a,b)$, cioè $a\alpha+b\beta=0$; una soluzione è $\alpha=b$, $\beta=-a$. Ogni vettore parallelo alla retta è quindi proporzionale a
$$u=(b,-a)$$
detto **vettore direzionale** della retta. Ad esempio la retta $2x+3y-1=0$ ha vettore ortogonale $(2,3)$ e vettore direzionale $(3,-2)$.

## Parallelismo e perpendicolarità
Siano date due rette $r_1:a_1x+b_1y+c_1=0$ e $r_2:a_2x+b_2y+c_2=0$, con vettori direzionali $u_1=(b_1,-a_1)$ e $u_2=(b_2,-a_2)$.

Le rette sono **parallele** se e solo se i vettori direzionali sono paralleli, cioè $\det\begin{pmatrix}b_1&-a_1\\b_2&-a_2\end{pmatrix}=0$:
$$r_1\parallel r_2\iff a_1b_2-a_2b_1=0$$
In pratica, i coefficienti di $x$ e $y$ sono proporzionali. Ad esempio $2x+3y+1=0$ e $4x+6y-5=0$ sono parallele.

Le rette sono **perpendicolari** se e solo se i vettori direzionali sono ortogonali, cioè $(b_1,-a_1)\cdot(b_2,-a_2)=0$:
$$r_1\perp r_2\iff a_1a_2+b_1b_2=0$$
Ad esempio $2x+3y+1=0$ e $3x-2y+7=0$ sono perpendicolari, perché $2\cdot3+3\cdot(-2)=0$.

## Lo spazio proiettivo
Nel piano affine due rette parallele non si incontrano, e questo obbliga a distinguere continuamente casi. Lo spazio proiettivo aggiunge al piano dei "punti all'infinito", uno per ogni direzione, in modo che due rette si incontrino **sempre**: le rette parallele si incontrano nel punto all'infinito della loro direzione.

**Definizione.** Si chiama **spazio proiettivo** di dimensione $n$ su $K$ l'insieme
$$\mathbb{P}^n_K=\{\mathcal{L}(u)\mid u\in K^{n+1},\ u\neq\underline0\}$$
cioè l'insieme dei sottospazi di dimensione 1 (le rette per l'origine) di $K^{n+1}$. I suoi elementi si chiamano **punti**.

Se $P=\mathcal{L}(u)$ con $u=(a_1,\dots,a_{n+1})$, i numeri $(a_1,\dots,a_{n+1})$, non tutti nulli, si chiamano **coordinate omogenee** di $P$. Sono definite solo a meno di un fattore di proporzionalità: ad esempio $(1,3,4)$ e $(2,6,8)$ sono coordinate omogenee dello stesso punto di $\mathbb{P}^2_\mathbb{R}$, perché $\mathcal{L}\big((1,3,4)\big)=\mathcal{L}\big((2,6,8)\big)$.

### Il piano affine dentro il piano proiettivo
Lo spazio proiettivo si può pensare come un ampliamento dello spazio affine, tramite la funzione
$$\varphi:\mathbb{A}^n_K\to\mathbb{P}^n_K\qquad\varphi(a_1,\dots,a_n)=\mathcal{L}\big((a_1,\dots,a_n,1)\big)$$
che aggiunge una coordinata uguale a 1. La funzione $\varphi$ è iniettiva: se $\mathcal{L}\big((a_1,\dots,a_n,1)\big)=\mathcal{L}\big((b_1,\dots,b_n,1)\big)$, i due vettori sono proporzionali, e poiché l'ultima coordinata è 1 in entrambi, il fattore di proporzionalità è 1 e i vettori coincidono. Si identifica quindi $\mathbb{A}^n_K$ con l'immagine di $\varphi$.

**Proposizione.** Un punto $P=\mathcal{L}\big((b_1,\dots,b_{n+1})\big)$ appartiene all'immagine di $\varphi$ se e solo se $b_{n+1}\neq0$.

Infatti, se $b_{n+1}\neq0$, dividendo per $b_{n+1}$ si ottiene $P=\varphi\left(\frac{b_1}{b_{n+1}},\dots,\frac{b_n}{b_{n+1}}\right)$; viceversa, se $b_{n+1}=0$, $P$ non può essere proporzionale a un vettore con ultima coordinata 1.

I punti con $b_{n+1}\neq0$ si chiamano **punti propri**, e $\left(\frac{b_1}{b_{n+1}},\dots,\frac{b_n}{b_{n+1}}\right)$ sono le loro **coordinate non omogenee** (le coordinate del corrispondente punto affine). Ad esempio il punto di $\mathbb{P}^2$ di coordinate omogenee $(1,3,4)$ è proprio, e corrisponde al punto affine $\left(\frac{1}{4},\frac{3}{4}\right)$. I punti con $b_{n+1}=0$ si chiamano **punti impropri** o **punti all'infinito**.

### Ipersuperfici proiettive
Un polinomio si dice **omogeneo** se tutti i suoi monomi hanno lo stesso grado. Per avere un'equazione che abbia senso in coordinate omogenee (definite a meno di un fattore) serve un polinomio omogeneo: se lo è, il fatto che si annulli non dipende dal fattore di proporzionalità scelto. Un polinomio non omogeneo si **omogeneizza** aggiungendo una nuova variabile $t$ alla potenza necessaria a portare ogni monomio allo stesso grado. Ad esempio
$$f=2x^3+5x^2y+x+4\quad\longrightarrow\quad f^{om}=2x^3+5x^2y+xt^2+4t^3$$
Un'**ipersuperficie proiettiva** di grado $d$ è l'insieme dei punti di $\mathbb{P}^n$ in cui si annulla un polinomio omogeneo di grado $d$. La terminologia è la stessa del caso affine (rette, coniche, piani…).

## Rette nel piano proiettivo
Una retta di $\mathbb{P}^2_K$ ha equazione
$$ax+by+ct=0\qquad(a,b,c)\neq(0,0,0)$$
che si ottiene omogeneizzando l'equazione affine $ax+by+c=0$. Algebricamente, i punti di $\mathbb{P}^2$ sono i sottospazi di dimensione 1 di $K^3$, e le rette sono i sottospazi di dimensione 2.

La retta $t=0$ contiene tutti e soli i punti impropri, e si chiama **retta impropria**.

Una retta propria $ax+by+ct=0$ ha un solo punto improprio: intersecandola con $t=0$ si ottiene $ax+by=0$, cioè il punto di coordinate $(b,-a,0)$. Le sue prime due coordinate sono quelle del vettore direzionale $(b,-a)$: **il punto improprio di una retta individua la sua direzione**. Di conseguenza due rette parallele, che hanno la stessa direzione, si intersecano nel loro punto improprio comune.

### Intersezione di due rette
L'intersezione di due rette $a_1x+b_1y+c_1t=0$ e $a_2x+b_2y+c_2t=0$ è l'insieme delle soluzioni di un sistema omogeneo di due equazioni in tre incognite. Se le rette sono distinte, la matrice dei coefficienti ha rango 2, il sistema ha $\infty^1$ soluzioni (un sottospazio di dimensione 1 di $K^3$), e quindi le rette si incontrano in **un solo punto**, che si calcola con i minori a segno alterno. Se invece la matrice ha rango 1, le rette coincidono.

Ad esempio le rette $2x+3y+1=0$ e $x+5y+2=0$ hanno matrice $\begin{pmatrix}2&3&1\\1&5&2\end{pmatrix}$, e i minori a segno alterno sono
$$x=\det\begin{pmatrix}3&1\\5&2\end{pmatrix}=1\qquad y=-\det\begin{pmatrix}2&1\\1&2\end{pmatrix}=-3\qquad t=\det\begin{pmatrix}2&3\\1&5\end{pmatrix}=7$$
Il punto di intersezione ha coordinate omogenee $(1,-3,7)$, cioè è il punto affine $\left(\frac{1}{7},-\frac{3}{7}\right)$.

### Retta per due punti
Per due punti distinti $P_1=\mathcal{L}(u_1)$ e $P_2=\mathcal{L}(u_2)$ passa una e una sola retta, $\mathcal{L}(u_1,u_2)$. Un punto $(x,y,t)$ le appartiene se e solo se è combinazione lineare di $u_1$ e $u_2$, cioè se e solo se
$$\det\begin{pmatrix}x&y&t\\x_1&y_1&t_1\\x_2&y_2&t_2\end{pmatrix}=0$$
Ad esempio la retta per $P_1=(2,0)$ e $P_2=(0,1)$, cioè per $(2,0,1)$ e $(0,1,1)$, ha equazione $\det\begin{pmatrix}x&y&t\\2&0&1\\0&1&1\end{pmatrix}=-x-2y+2t=0$, cioè $x+2y-2=0$.

Questo metodo funziona anche quando uno dei due punti è improprio, ed è il modo più rapido per scrivere rette **parallele** o **perpendicolari** a una retta data. Sia $r:3x+2y+1=0$ e $P=(1,2)$. Il vettore direzionale di $r$ è $(2,-3)$, quindi il suo punto improprio è $P_\infty=(2,-3,0)$:
- la parallela a $r$ per $P$ è la retta $PP_\infty$: $\det\begin{pmatrix}x&y&t\\1&2&1\\2&-3&0\end{pmatrix}=0$, cioè $3x+2y-7=0$
- la perpendicolare a $r$ per $P$ passa per il punto improprio della direzione ortogonale, che è quella del vettore $(3,2)$: $\det\begin{pmatrix}x&y&t\\1&2&1\\3&2&0\end{pmatrix}=0$, cioè $2x-3y+4=0$

### Forma vettoriale e parametrica
I punti della retta $P_1P_2$ sono le combinazioni lineari $P=aP_1+bP_2$, cioè
$$\begin{pmatrix}x\\y\\t\end{pmatrix}=a\begin{pmatrix}x_1\\y_1\\t_1\end{pmatrix}+b\begin{pmatrix}x_2\\y_2\\t_2\end{pmatrix}$$
(forma **vettoriale**). Se si sceglie un punto improprio $P_\infty=(\alpha,\beta,0)$ e un punto proprio $P_0=(x_0,y_0,1)$, si ottengono tutti i punti propri con $P=hP_\infty+P_0$, cioè
$$\begin{cases}x=\alpha h+x_0\\y=\beta h+y_0\end{cases}\qquad h\in K$$
che è la forma **parametrica** della retta: si parte da $P_0$ e ci si muove nella direzione $(\alpha,\beta)$.

## Fasci
Date due ipersuperfici distinte $S_1:f_1=0$ e $S_2:f_2=0$ dello stesso grado, il **fascio** da esse generato è l'insieme delle ipersuperfici di equazione
$$\lambda f_1+\mu f_2=0\qquad(\lambda,\mu)\neq(0,0)$$
Il **luogo base** del fascio è l'insieme dei punti per cui passano tutte le ipersuperfici del fascio (cioè i punti comuni a $S_1$ e $S_2$). Per ogni punto che non sta nel luogo base passa una e una sola ipersuperficie del fascio: basta sostituire le sue coordinate e ricavare il rapporto tra $\lambda$ e $\mu$.

Per le rette del piano, se $r_1\neq r_2$, il luogo base è il loro unico punto di intersezione $P_0$, e il fascio è formato da tutte le rette per $P_0$. Si distinguono due casi:
- se $P_0$ è proprio, si ha un **fascio di rette per un punto** (fascio proprio)
- se $P_0$ è improprio, si ha un **fascio di rette parallele** (fascio improprio)

Ad esempio il fascio delle rette per $P=(2,3)$ si ottiene da due rette qualsiasi per $P$, come $x-2=0$ e $y-3=0$:
$$\lambda(x-2t)+\mu(y-3t)=0$$

---
# Geometria lineare nello spazio
## Punti, rette e piani
In $\mathbb{P}^3_K$ i punti sono i sottospazi di dimensione 1 di $K^4$, le rette quelli di dimensione 2 e i piani quelli di dimensione 3. Un **piano** ha un'equazione
$$ax+by+cz+dt=0$$
e una **retta** è l'intersezione di due piani distinti, cioè è descritta da un sistema
$$\begin{cases}a_1x+b_1y+c_1z+d_1t=0\\a_2x+b_2y+c_2z+d_2t=0\end{cases}\qquad\text{rk}\begin{pmatrix}a_1&b_1&c_1&d_1\\a_2&b_2&c_2&d_2\end{pmatrix}=2$$
Ad esempio l'asse $x$ è $\{y=0,\ z=0\}$, l'asse $y$ è $\{x=0,\ z=0\}$, l'asse $z$ è $\{x=0,\ y=0\}$.

Per due punti distinti passa una sola retta, e **per tre punti non allineati passa un solo piano**: se $P_1=\mathcal{L}(u_1)$, $P_2=\mathcal{L}(u_2)$, $P_3=\mathcal{L}(u_3)$ non sono allineati, i vettori $u_1,u_2,u_3$ sono indipendenti e generano un sottospazio di dimensione 3 di $K^4$, cioè un piano.

**Piano per tre punti.** Siano $P_1=(1,1,0)$, $P_2=(0,1,1)$, $P_3=(2,3,-1)$. Sono non allineati se e solo se la matrice delle loro coordinate omogenee ha rango 3, e infatti riducendo
$$\begin{pmatrix}1&1&0&1\\0&1&1&1\\2&3&-1&1\end{pmatrix}$$
si trova rango 3. Il piano è dato da $\det\begin{pmatrix}x&y&z&t\\1&1&0&1\\0&1&1&1\\2&3&-1&1\end{pmatrix}=0$, che sviluppato dà $x+z-t=0$, cioè $x+z=1$.

**Retta per due punti.** Siano $P=(2,0,1)$ e $Q=(1,1,3)$. Un punto $(x,y,z,t)$ sta sulla retta $PQ$ se e solo se $\text{rk}\begin{pmatrix}x&y&z&t\\2&0&1&1\\1&1&3&1\end{pmatrix}=2$. Scelto il minore non nullo $\det\begin{pmatrix}2&0\\1&1\end{pmatrix}$, basta annullarne i due orlati, e si ottiene
$$PQ:\begin{cases}x+5y-2z=0\\x+y-2t=0\end{cases}$$

## Retta in forma parametrica
Se una retta $r$ di $\mathbb{A}^3$ passa per $P_0=(x_0,y_0,z_0)$ e ha vettore direttivo $u_r=(\alpha,\beta,\gamma)$, le sue **equazioni parametriche** sono
$$r:\begin{cases}x=\alpha h+x_0\\y=\beta h+y_0\\z=\gamma h+z_0\end{cases}\qquad h\in K$$
Per passare alle equazioni cartesiane basta eliminare il parametro.

Ad esempio la retta per $P_1=(1,2,3)$ e $P_2=(2,1,4)$ ha vettore direttivo $P_2-P_1=(1,-1,1)$, quindi $x=h+1$, $y=-h+2$, $z=h+3$. Ricavando $h=x-1$ dalla prima e sostituendo:
$$r:\begin{cases}x+y-3=0\\x-z+2=0\end{cases}$$

## Piani e direzioni ortogonali
Come nel piano il vettore $(a,b)$ è ortogonale alla retta $ax+by+c=0$, nello spazio il vettore $v=(a,b,c)$ è **ortogonale al piano** $ax+by+cz+d=0$. Di conseguenza:
- il **piano per $P_0$ ortogonale a un vettore** $(a,b,c)$ è $a(x-x_0)+b(y-y_0)+c(z-z_0)=0$
- la **retta per $P_0$ ortogonale a un piano** ha come vettore direttivo i coefficienti $(a,b,c)$ del piano

La direzione di una retta data come intersezione di due piani si trova con i minori a segno alterno della matrice dei coefficienti di $x,y,z$ (cioè il vettore ortogonale a entrambe le normali).

**Esempio.** Sia $\pi:x+2y+5z+1=0$ e $P_0=(2,1,3)$. La retta $r$ per $P_0$ ortogonale a $\pi$ ha direzione $(1,2,5)$:
$$r:\begin{cases}x=h+2\\y=2h+1\\z=5h+3\end{cases}\qquad\text{cioè}\qquad r:\begin{cases}2x-y-3=0\\5x-z-7=0\end{cases}$$
Il punto $A=r\cap\pi$ si trova sostituendo le equazioni parametriche nel piano: $(h+2)+2(2h+1)+5(5h+3)+1=0$, cioè $30h+20=0$, cioè $h=-\frac{2}{3}$, che dà $A=\left(\frac{4}{3},-\frac{1}{3},-\frac{1}{3}\right)$. Viceversa, il piano per $A$ ortogonale a $r$ si ottiene dalla direzione di $r$, che dalle sue equazioni cartesiane, con i minori a segno alterno, è $(1,2,5)$: si ritrova il piano $x+2y+5z+1=0$.

## Fasci di piani
Il fascio generato da due piani distinti $\pi_1:f_1=0$ e $\pi_2:f_2=0$, cioè $\lambda f_1+\mu f_2=0$, ha come luogo base la retta $r=\pi_1\cap\pi_2$: è l'insieme di **tutti i piani che contengono la retta $r$**. È lo strumento più comodo per trovare un piano che contiene una retta data e soddisfa un'altra condizione.

Ad esempio, il piano che contiene l'asse $x$ e passa per $P=(1,2,4)$: l'asse $x$ è $\{y=0,\ z=0\}$, quindi il fascio dei piani che lo contengono è $\lambda y+\mu z=0$. Imponendo il passaggio per $P$ si ottiene $2\lambda+4\mu=0$, cioè $\lambda=2$, $\mu=-1$, e il piano è $2y-z=0$.

## Posizione reciproca di due rette
Due rette $r_1:\{f_1=0,\ f_2=0\}$ e $r_2:\{f_3=0,\ f_4=0\}$ di $\mathbb{P}^3$ si intersecano nelle soluzioni del sistema omogeneo di 4 equazioni in 4 incognite $f_1=f_2=f_3=f_4=0$. Detta $M$ la matrice $4\times4$ dei coefficienti, lo spazio delle soluzioni ha dimensione $4-\text{rk}\,M$:
- $\text{rk}\,M=2$: le soluzioni formano uno spazio di dimensione 2, cioè una retta: $r_1=r_2$ (**coincidenti**)
- $\text{rk}\,M=3$: le soluzioni formano uno spazio di dimensione 1, cioè un punto: le rette sono **incidenti**, e quindi **complanari** (se il punto è improprio, sono parallele)
- $\text{rk}\,M=4$: l'unica soluzione è quella nulla, quindi $r_1\cap r_2=\emptyset$: le rette sono **sghembe**

In particolare due rette sono complanari se e solo se $\det M=0$.

**Esempio.** Siano
$$r_1:\begin{cases}x+hy+z+2=0\\x+y+3=0\end{cases}\qquad r_2:\begin{cases}x+2z+2=0\\hx+y+1=0\end{cases}$$
Calcolando $\det M$ si trova che si annulla per $h(3h-2)=0$, cioè $h=0$ o $h=\frac{2}{3}$. Per gli altri valori le rette sono sghembe. Per $h=0$ il rango è 3, quindi le rette sono incidenti: risolvendo si trova il punto comune $P=(-2,-1,0)$. Per trovare il piano che le contiene si usa il fascio di piani per $r_1$, $\lambda(x+z+2)+\mu(x+y+3)=0$, e si impone il passaggio per un punto di $r_2$ diverso da $P$, ad esempio $A=(0,-1,-1)$ (intersezione di $r_2$ con il piano $x=0$). Si ottiene $\lambda+2\mu=0$, e il piano è
$$x-y+2z+1=0$$

**Retta perpendicolare comune.** Siano
$$r_1:\begin{cases}x+y+z+2=0\\x+y+3=0\end{cases}\qquad r_2:\begin{cases}x+2z+2=0\\x+y+1=0\end{cases}$$
Con i minori a segno alterno si trovano le direzioni $u_{r_1}=(1,-1,0)$ e $u_{r_2}=(2,-2,-1)$. La direzione $u=(\alpha,\beta,\gamma)$ ortogonale a entrambe deve soddisfare $\alpha-\beta=0$ e $2\alpha-2\beta-\gamma=0$, quindi $u=(1,1,0)$, con punto improprio $P_\infty=(1,1,0,0)$.

La retta cercata è l'intersezione di due piani: quello che contiene $r_1$ e la direzione $u$, e quello che contiene $r_2$ e la direzione $u$. Nel fascio per $r_1$, $\lambda(x+y+z+2t)+\mu(x+y+3t)=0$, il passaggio per $P_\infty$ dà $2\lambda+2\mu=0$, quindi il piano $z-t=0$. Nel fascio per $r_2$, $\lambda(x+2z+2t)+\mu(x+y+t)=0$, si ottiene $\lambda+2\mu=0$, quindi il piano $x-y+4z+3t=0$. La perpendicolare comune è
$$r:\begin{cases}z-1=0\\x-y+4z+3=0\end{cases}$$
Intersecandola con $r_1$ e con $r_2$ si trovano i "piedi" $A_1=(-5,2,1)$ e $A_2=(-4,3,1)$, e la **distanza** tra le due rette è la loro distanza: $d(r_1,r_2)=\lVert A_2-A_1\rVert=\sqrt{1+1+0}=\sqrt2$.

## Distanze e luoghi geometrici
**Distanza tra due punti.** Se $P_1=(x_1,\dots,x_n)$ e $P_2=(y_1,\dots,y_n)$,
$$d(P_1,P_2)=\lVert P_1-P_2\rVert=\sqrt{(x_1-y_1)^2+\dots+(x_n-y_n)^2}$$

**Distanza di un punto da un piano.** La distanza di $P_0=(x_0,y_0,z_0)$ dal piano $ax+by+cz+d=0$ è
$$d(P_0,\pi)=\frac{\lvert ax_0+by_0+cz_0+d\rvert}{\sqrt{a^2+b^2+c^2}}$$
e analogamente nel piano la distanza di $(x_0,y_0)$ dalla retta $ax+by+c=0$ è $\frac{\lvert ax_0+by_0+c\rvert}{\sqrt{a^2+b^2}}$.

**Punto medio.** Il punto medio $M$ del segmento $PQ$ è caratterizzato da $M-P=Q-M$, cioè $m_i=\frac{x_i+y_i}{2}$: le sue coordinate sono le medie delle coordinate degli estremi.

**Asse di un segmento.** È il luogo dei punti del piano equidistanti dagli estremi $P_1$ e $P_2$. Per $P_1=(2,3)$ e $P_2=(5,8)$, imponendo $d(P,P_1)^2=d(P,P_2)^2$:
$$(x-2)^2+(y-3)^2=(x-5)^2+(y-8)^2$$
I termini di secondo grado si cancellano, e resta la retta $6x+10y-76=0$, cioè $3x+5y-38=0$.

**Bisettrici.** Le bisettrici degli angoli formati da due rette incidenti $r_1$ e $r_2$ sono il luogo dei punti equidistanti dalle due rette: $d(P,r_1)=d(P,r_2)$. Ad esempio, per l'asse $x$ ($y=0$) e la retta $x-y=0$:
$$\frac{\lvert y\rvert}{1}=\frac{\lvert x-y\rvert}{\sqrt2}\iff\lvert\sqrt2\,y\rvert=\lvert x-y\rvert$$
che dà le due bisettrici $x-(\sqrt2+1)y=0$ e $x+(\sqrt2-1)y=0$.

---
# Coniche
## Definizione e matrice associata
Una **conica** è una curva algebrica di grado 2 in $\mathbb{P}^2_K$, cioè l'insieme dei punti che annullano un polinomio omogeneo di secondo grado:
$$F=ax^2+bxy+cy^2+dxt+eyt+ft^2=0$$
Questa è l'**equazione generale** di una conica. Ellissi, parabole, iperboli e circonferenze sono tutte coniche; l'obiettivo è classificarle a partire dai coefficienti.

Al polinomio $F$ si associa la matrice **simmetrica**
$$B=\begin{pmatrix}a&\frac{b}{2}&\frac{d}{2}\\\frac{b}{2}&c&\frac{e}{2}\\\frac{d}{2}&\frac{e}{2}&f\end{pmatrix}$$
detta **matrice associata** alla conica. I coefficienti dei quadrati vanno sulla diagonale, e quelli dei termini misti vengono divisi a metà tra le due posizioni simmetriche. Con $\underline x=(x,y,t)$ si ha
$$F={}^t\underline x\,B\,\underline x$$
e ${}^t\underline xB\underline x=0$ si chiama **forma matriciale** dell'equazione. Ad esempio la parabola $y=x^2$, omogeneizzata, diventa $x^2-yt=0$, con matrice
$$B=\begin{pmatrix}1&0&0\\0&0&-\frac{1}{2}\\0&-\frac{1}{2}&0\end{pmatrix}$$

## Coniche riducibili e punti singolari
Una conica si dice **spezzata** (o **riducibile**) se il polinomio $F$ si fattorizza nel prodotto di due polinomi di primo grado, $F=L_1L_2$: in questo caso la conica è l'unione di due rette. Ci sono due possibilità:
- se $L_1$ e $L_2$ non sono proporzionali, la conica è **spezzata in due rette distinte**, $r_1\cup r_2$
- se sono proporzionali, $F$ è proporzionale a un quadrato $L_1^2$, e la conica è **spezzata in due rette coincidenti**

Ad esempio $(x+y+t)(x+2y)=x^2+3xy+2y^2+xt+2yt$ definisce una conica spezzata nelle rette distinte $x+y+1=0$ e $x+2y=0$, che si incontrano nel punto $(-2,1)$; invece $(x+y+t)^2$ definisce una conica spezzata in due rette coincidenti.

Un punto $P_0$ di una conica si dice **singolare** se, per ogni altro punto $P$ della conica, l'intera retta $PP_0$ è contenuta nella conica. In una conica spezzata in due rette distinte l'unico punto singolare è il punto comune alle due rette; in una conica spezzata in due rette coincidenti tutti i punti sono singolari.

**Teorema.** Un punto $P_0$ di coordinate $\underline x_0$ è singolare per la conica ${}^t\underline xB\underline x=0$ se e solo se $B\underline x_0=\underline0$.

Per la conica $x^2+3xy+2y^2+xt+2yt=0$ di prima, risolvendo $B\underline x=\underline0$ con
$$B=\begin{pmatrix}1&\frac{3}{2}&\frac{1}{2}\\\frac{3}{2}&2&1\\\frac{1}{2}&1&0\end{pmatrix}$$
si trova che $\text{rk}\,B=2$ e che le soluzioni sono i multipli di $(-2,1,1)$: c'è un solo punto singolare, $(-2,1)$, che è proprio l'intersezione delle due rette.

**Teorema (classificazione col rango).** Per una conica ${}^t\underline xB\underline x=0$:
- è spezzata in due rette coincidenti se e solo se $\text{rk}\,B=1$
- è spezzata in due rette distinte se e solo se $\text{rk}\,B=2$
- è **irriducibile** se e solo se $\text{rk}\,B=3$, cioè $\det B\neq0$

Infatti nel primo caso i punti singolari formano una retta, cioè lo spazio delle soluzioni di $B\underline x=\underline0$ ha dimensione 2; nel secondo c'è un solo punto singolare, cioè dimensione 1; nel terzo non ce ne sono.

**Esempio.** Per quali $h$ la conica $x^2+3xy+2y^2+2x+h=0$ è spezzata? Si ha
$$B=\begin{pmatrix}1&\frac{3}{2}&1\\\frac{3}{2}&2&0\\1&0&h\end{pmatrix}\qquad\det B=-\frac{1}{4}(h+8)$$
quindi è spezzata solo per $h=-8$, con rango 2, cioè in due rette distinte. Per trovarle si risolve l'equazione come equazione di secondo grado in $x$: $x^2+(3y+2)x+2y^2-8=0$ ha discriminante $(y+6)^2$, e si ottiene
$$x^2+3xy+2y^2+2x-8=(x+2y+4)(x+y-2)$$

## Classificazione delle coniche irriducibili
Le coniche irriducibili reali si classificano in base ai loro **punti impropri**, cioè a come si comportano "all'infinito". Intersecando la conica con la retta impropria $t=0$ si ottiene
$$a_{11}x^2+2a_{12}xy+a_{22}y^2=0$$
che ha sempre due soluzioni (a meno di proporzionalità), reali o complesse. Una conica irriducibile reale si dice:
- **ellisse** se non ha punti impropri reali (non "arriva" all'infinito)
- **parabola** se ha due punti impropri reali e coincidenti (è tangente alla retta impropria)
- **iperbole** se ha due punti impropri reali e distinti (va all'infinito in due direzioni)

Ponendo $y=1$ si ottiene l'equazione $a_{11}x^2+2a_{12}x+a_{22}=0$, il cui discriminante è $\frac{\Delta}{4}=a_{12}^2-a_{11}a_{22}$. Il suo segno classifica la conica. Detta
$$A=\begin{pmatrix}a_{11}&a_{12}\\a_{12}&a_{22}\end{pmatrix}$$
la sottomatrice $2\times2$ in alto a sinistra di $B$ (quella dei termini di secondo grado), si ha $\det A=-\frac{\Delta}{4}$, e quindi:

**Teorema.** Sia ${}^t\underline xB\underline x=0$ una conica reale con $\det B\neq0$. Allora è:
- un'**ellisse** se e solo se $\det A>0$
- una **parabola** se e solo se $\det A=0$
- un'**iperbole** se e solo se $\det A<0$

**Esempi.** La conica $y=x^2$ ha $\det B=-\frac{1}{4}\neq0$ e $\det A=0$: è una parabola. La conica $xy=1$, cioè $xy-t^2=0$, ha $B=\begin{pmatrix}0&\frac{1}{2}&0\\\frac{1}{2}&0&0\\0&0&-1\end{pmatrix}$, $\det B=\frac{1}{4}$ e $\det A=-\frac{1}{4}<0$: è un'iperbole.

**Esempio con parametro.** Classifichiamo $(x+2y-2)^2+2hxy=0$, cioè $x^2+2(h+2)xy+4y^2-4x-8y+4=0$:
$$B=\begin{pmatrix}1&h+2&-2\\h+2&4&-4\\-2&-4&4\end{pmatrix}\qquad\det B=-4h^2\qquad\det A=4-(h+2)^2=-h(h+4)$$
- per $h=0$ si ha $\det B=0$ e $\text{rk}\,B=1$: la conica è $(x+2y-2)^2=0$, spezzata in due rette coincidenti
- per $h\neq0$ la conica è irriducibile, e: per $h=-4$ è una parabola; per $-4<h<0$ è un'ellisse; per $h<-4$ o $h>0$ è un'iperbole

## Rette tangenti
Per il **teorema di Bézout**, due curve algebriche di gradi $m$ e $n$ senza componenti comuni si intersecano in $mn$ punti di $\mathbb{P}^2_\mathbb{C}$, contati con la loro molteplicità. In particolare una retta e una conica si intersecano in **2 punti**: se sono distinti la retta si dice **secante**, se coincidono si dice **tangente**. Per ogni punto di una conica irriducibile passa una e una sola retta tangente.

**Proposizione.** La retta tangente alla conica ${}^t\underline xB\underline x=0$ nel suo punto $P_0$ di coordinate $\underline x_0$ ha equazione
$${}^t\underline x_0\,B\,\underline x=0$$

Ad esempio la tangente alla circonferenza $x^2+y^2=2$ nel punto $(1,1)$ è
$$(1,1,1)\begin{pmatrix}1&0&0\\0&1&0\\0&0&-2\end{pmatrix}\begin{pmatrix}x\\y\\t\end{pmatrix}=x+y-2t=0\qquad\text{cioè}\quad x+y-2=0$$

### Asintoti
Gli **asintoti** di una conica sono le rette tangenti nei suoi punti impropri. Un'iperbole ne ha due, una parabola nessuno (la sua tangente nel punto improprio è la retta impropria).

Calcoliamo gli asintoti di $x^2-3xy+2y^2+4x=0$. Si ha
$$B=\begin{pmatrix}1&-\frac{3}{2}&2\\-\frac{3}{2}&2&0\\2&0&0\end{pmatrix}\qquad\det B=-8\qquad\det A=-\frac{1}{4}<0$$
quindi è un'iperbole. I punti impropri risolvono $x^2-3xy+2y^2=0$: con $y=1$ si trova $x=1$ o $x=2$, cioè $P_\infty=(1,1,0)$ e $Q_\infty=(2,1,0)$. Gli asintoti sono le tangenti in questi punti:
$$(1,1,0)\,B\,\underline x=0\ \Rightarrow\ x-y-4=0\qquad(2,1,0)\,B\,\underline x=0\ \Rightarrow\ x-2y+8=0$$

## Fuoco, direttrice ed eccentricità
Le coniche si possono anche definire metricamente. Dati un punto $F$, una retta $r$ che non passa per $F$ e un numero $e>0$, l'insieme dei punti $P$ del piano tali che
$$\frac{d(P,F)}{d(P,r)}=e$$
è una conica irriducibile, e ogni conica irriducibile reale, esclusa la circonferenza, si ottiene in questo modo. $F$ si chiama **fuoco**, $r$ **direttrice** relativa al fuoco $F$, ed $e$ **eccentricità**. La conica è:
- un'**ellisse** se $0<e<1$
- una **parabola** se $e=1$
- un'**iperbole** se $e>1$

**Esempio.** L'ellisse con eccentricità $\frac{1}{\sqrt2}$, fuoco $F=(0,0)$ e direttrice $x+2y+1=0$ si trova imponendo $d(P,F)^2=e^2\,d(P,r)^2$:
$$x^2+y^2=\frac{1}{2}\cdot\frac{(x+2y+1)^2}{5}\iff9x^2-4xy+6y^2-2x-4y-1=0$$

**Esempio.** La parabola con fuoco $F=(1,0)$ e direttrice $3x+y+1=0$ ha $e=1$, cioè $d(P,F)=d(P,r)$:
$$(x-1)^2+y^2=\frac{(3x+y+1)^2}{10}\iff x^2-6xy+9y^2-26x-2y+9=0$$
cioè $(x-3y)^2-26x-2y+9=0$.

## Gli elementi di simmetria
**Ellisse.** Ha due **assi di simmetria** ortogonali, che si incontrano nel **centro** di simmetria $C$. I punti in cui gli assi incontrano l'ellisse sono i **vertici**; le distanze dal centro ai vertici sono i **semiassi** (maggiore e minore). Ha due fuochi simmetrici rispetto al centro, e quindi due direttrici. Se i due semiassi sono uguali si ha una **circonferenza**. L'eccentricità è $e=\frac{d(C,F)}{d(C,V)}$, rapporto tra la distanza centro-fuoco e il semiasse maggiore.

**Iperbole.** Ha due assi di simmetria e un centro; l'**asse trasverso** incontra l'iperbole nei due vertici reali. Gli assi di simmetria sono le **bisettrici degli asintoti**. Ha due fuochi e due direttrici. Se gli asintoti sono ortogonali, l'iperbole si dice **equilatera**: in tal caso i due semiassi sono uguali e l'eccentricità è $e=\sqrt2$.

**Parabola.** Ha un solo asse di simmetria, un solo vertice $V$, un solo fuoco $F$ e una sola direttrice $r$; il vertice è il punto medio tra il fuoco e il piede $H$ della perpendicolare dall'asse alla direttrice ($HV=VF$).

## La polarità
**Definizione.** Data una conica irriducibile ${}^t\underline xB\underline x=0$, la **polarità** associa a ogni punto $P_0$ di coordinate $\underline x_0$ la retta
$$p(P_0):\ {}^t\underline x\,B\,\underline x_0=0$$
detta **retta polare** di $P_0$; $P_0$ si chiama **polo** della retta. La polarità è una funzione biettiva tra i punti e le rette del piano, perché $B$ è invertibile ($\det B\neq0$).

Se $P_0$ sta sulla conica, la sua polare è la retta tangente in $P_0$. Se $P_0$ è esterno alla conica, da esso escono due tangenti, che toccano la conica nei punti $P_1$ e $P_2$, e la polare di $P_0$ è la retta $P_1P_2$.

**Teorema (di reciprocità).** Se $P_1\in p(P_0)$, allora $P_0\in p(P_1)$.

**Dimostrazione.** $P_1\in p(P_0)$ significa ${}^t\underline x_1B\underline x_0=0$. Si tratta di un numero, che è uguale al suo trasposto: ${}^t({}^t\underline x_1B\underline x_0)={}^t\underline x_0\,{}^tB\,\underline x_1={}^t\underline x_0B\underline x_1$, perché $B$ è simmetrica. Quindi ${}^t\underline x_0B\underline x_1=0$, cioè $P_0\in p(P_1)$. $\square$

### Assi e centro di simmetria
La polarità permette di calcolare gli elementi di simmetria.

**Assi di un'ellisse o di un'iperbole.** Le direzioni degli assi sono date dagli **autovettori** della sottomatrice $A$. Detti $P_\infty$ e $P_\infty^\perp$ i punti impropri delle due direzioni, ogni asse è la polare del punto improprio della direzione **ortogonale**.

Calcoliamo gli assi di $9x^2-4xy+6y^2+4x=0$. Si ha $\det B=-24\neq0$ e $\det A=50>0$: è un'ellisse. Gli autovalori di $A=\begin{pmatrix}9&-2\\-2&6\end{pmatrix}$ sono le radici di $\lambda^2-15\lambda+50$, cioè 5 e 10, con autovettori $(1,2)$ e $(2,-1)$. Gli assi sono quindi
$$p\big((1,2,0)\big):\ 5x+10y+2=0\qquad p\big((2,-1,0)\big):\ 10x-5y+2=0$$

**Centro.** Il centro di simmetria è il **polo della retta impropria** $t=0$. Se $C=(\alpha,\beta,1)$, la sua polare deve avere coefficienti proporzionali a $(0,0,1)$, quindi le prime due componenti di $B\begin{pmatrix}\alpha\\\beta\\1\end{pmatrix}$ devono annullarsi:
$$\begin{cases}a_{11}\alpha+a_{12}\beta+a_{13}=0\\a_{12}\alpha+a_{22}\beta+a_{23}=0\end{cases}$$
Per l'ellisse precedente: $9\alpha-2\beta+2=0$ e $-2\alpha+6\beta=0$, da cui $\alpha=3\beta$, $25\beta+2=0$, e $C=\left(-\frac{6}{25},-\frac{2}{25}\right)$. Si verifica che il centro sta su entrambi gli assi.

**Asse e vertice di una parabola.** La parabola è tangente alla retta impropria nel suo punto improprio $P_\infty$, e la tangente nel vertice è ortogonale all'asse. Ne segue che l'asse di simmetria è la polare del punto improprio della direzione ortogonale: $a=p(P_\infty^\perp)$.

Per la parabola $(x+2y)^2+2x+2y=0$, con $\det B=-1\neq0$ e $\det A=0$, il punto improprio risolve $(x+2y)^2=0$, quindi $P_\infty=(2,-1,0)$ e $P_\infty^\perp=(1,2,0)$. L'asse è
$$a:\ (x,y,t)\begin{pmatrix}1&2&1\\2&4&1\\1&1&0\end{pmatrix}\begin{pmatrix}1\\2\\0\end{pmatrix}=5x+10y+3t=0$$
Il vertice è l'intersezione della parabola con l'asse: dall'asse si ricava $x+2y=-\frac{3}{5}$, e sostituendo nella parabola $\frac{9}{25}+2x+2y=0$; risolvendo si trova
$$V=\left(\frac{6}{25},-\frac{21}{50}\right)$$

### Iperboli equilatere e circonferenze
**Proposizione.** Un'iperbole è equilatera se e solo se $\text{tr}\,A=0$.

Ad esempio $x^2+4xy+hy^2+2x+6y=0$ ha $\text{tr}\,A=1+h$, che si annulla per $h=-1$; per tale valore $\det B=4\neq0$ e $\det A=-5<0$, quindi è effettivamente un'iperbole equilatera.

La **circonferenza** di centro $C=(\alpha,\beta)$ e raggio $r$ è l'insieme dei punti a distanza $r$ da $C$: $(x-\alpha)^2+(y-\beta)^2=r^2$. Sviluppando si ottiene l'equazione
$$x^2+y^2+ax+by+c=0\qquad a=-2\alpha,\ b=-2\beta,\ c=\alpha^2+\beta^2-r^2$$
Una conica è quindi una circonferenza quando i coefficienti di $x^2$ e $y^2$ sono uguali e manca il termine in $xy$. Per la sua matrice si trova $\det B=c-\frac{a^2}{4}-\frac{b^2}{4}=-r^2$, e quindi:
- se $\det B<0$ si ha una **circonferenza reale**
- se $\det B=0$ la conica è spezzata in due rette immaginarie coniugate
- se $\det B>0$ si ha una **circonferenza immaginaria**, priva di punti reali (ad esempio $x^2+y^2+1=0$)

## Fasci di coniche
Date due coniche distinte $\mathcal{C}:f=0$ e $\mathcal{D}:g=0$, il **fascio** da esse generato è $\lambda f+\mu g=0$. Per Bézout, se non hanno componenti comuni, $\mathcal{C}$ e $\mathcal{D}$ si intersecano in 4 punti (non necessariamente distinti), che formano il **luogo base** del fascio: tutte le coniche del fascio passano per quei 4 punti.

La matrice della conica $\lambda f+\mu g=0$ è $\lambda B_f+\mu B_g$, quindi le coniche spezzate del fascio sono quelle con $\det(\lambda B_f+\mu B_g)=0$. Questo è un polinomio omogeneo di terzo grado in $\lambda,\mu$ (oppure è identicamente nullo): o tutte le coniche del fascio sono spezzate, oppure il fascio contiene esattamente **tre** coniche spezzate (contate con molteplicità).

I fasci si classificano in base a come sono disposti i 4 punti base $A,B,C,D$:
1. **4 punti distinti:** tre coniche spezzate distinte, $AB\cup CD$, $AD\cup BC$, $AC\cup BD$
2. **$C=D$ (fascio di coniche tangenti in un punto):** due coniche spezzate, $AB\cup r$ (con $r$ la tangente comune) e $AC\cup BC$
3. **$A=C$ e $B=D$ (coniche bitangenti):** due coniche spezzate, $r\cup s$ (le due tangenti) e $(AB)^2$
4. **$B=C=D$ (coniche che si osculano):** una sola conica spezzata, $r\cup AB$
5. **$A=B=C=D$ (coniche che si iperosculano):** una sola conica spezzata, $r^2$

Per scrivere un fascio basta conoscere due sue coniche, e le più comode sono quelle spezzate.

**Esempio.** Studiamo le coniche per $A=(0,0)$, $B=(1,0)$, $C=(0,1)$, $D=(1,2)$. Due coniche spezzate del fascio sono $AC\cup BD$, cioè $x(x-1)=0$, e $AB\cup CD$, cioè $y(x-y+1)=0$. Il fascio è $\lambda x(x-1)+\mu y(x-y+1)=0$; dividendo per $\mu$ (si perde solo la conica $x(x-1)=0$) e ponendo $h=\frac{\lambda}{\mu}$:
$$hx^2+xy-y^2-hx+y=0\qquad\det B=\frac{1}{4}h(h-2)\qquad\det A=-h-\frac{1}{4}\qquad\text{tr}\,A=h-1$$
- per $h=0$ e $h=2$ si hanno coniche spezzate (insieme a $x(x-1)=0$ sono le tre spezzate del fascio)
- per $h=-\frac{1}{4}$ si ha una parabola
- per $h<-\frac{1}{4}$ si hanno ellissi
- per $h>-\frac{1}{4}$ (con $h\neq0,2$) si hanno iperboli, equilatera per $h=1$
- non ci sono circonferenze, perché il termine $xy$ non si annulla mai

**Rette tangenti con un fascio.** Per trovare le tangenti all'ellisse $2x^2+4xy+5y^2+2x+2y=0$ parallele all'asse $x$, si calcola la polare del punto improprio dell'asse $x$, $X_\infty=(1,0,0)$: è la retta $2x+2y+1=0$, che passa per i due punti di tangenza. Le coniche bitangenti all'ellisse in quei punti formano il fascio
$$2x^2+4xy+5y^2+2x+2y+h(2x+2y+1)^2=0$$
che contiene, oltre a $(2x+2y+1)^2$, la conica spezzata nelle due tangenti cercate. Imponendo $\det B=0$ si trova $h=-\frac{1}{2}$, e la conica corrispondente è $3y^2-\frac{1}{2}=0$, cioè le rette
$$y=\pm\frac{1}{\sqrt6}$$

**Iperbole con asintoti dati.** L'iperbole con asintoti $x+y+1=0$ e $x+2y+1=0$ e passante per l'origine appartiene al fascio di coniche bitangenti alla retta impropria nei punti impropri dei due asintoti: $\lambda(x+y+1)(x+2y+1)+\mu t^2=0$. Il passaggio per l'origine dà $\lambda+\mu=0$, e l'iperbole è
$$(x+y+1)(x+2y+1)-1=0\iff x^2+3xy+2y^2+2x+3y=0$$

---
## Trasformazioni del piano e forma canonica
### Proiettività, affinità, rototraslazioni
Una **proiettività** di $\mathbb{P}^2_K$ è una trasformazione invertibile delle coordinate del tipo
$$\begin{cases}x=a_{11}X+a_{12}Y+a_{13}T\\y=a_{21}X+a_{22}Y+a_{23}T\\t=a_{31}X+a_{32}Y+a_{33}T\end{cases}\qquad\text{cioè}\quad\underline x=A\underline X$$
con $\det A\neq0$; la trasformazione inversa è $\underline X=A^{-1}\underline x$. Si chiama **affinità** una proiettività con ultima riga $(0,0,1)$, cioè con $t=T$: un'affinità manda punti propri in punti propri e punti impropri in punti impropri.

Due affinità particolarmente importanti sono:
- la **rotazione** di angolo $\vartheta$: $x=X\cos\vartheta-Y\sin\vartheta$, $y=X\sin\vartheta+Y\cos\vartheta$, con matrice $\begin{pmatrix}\cos\vartheta&-\sin\vartheta&0\\\sin\vartheta&\cos\vartheta&0\\0&0&1\end{pmatrix}$
- la **traslazione**: $x=X+a$, $y=Y+b$, con matrice $\begin{pmatrix}1&0&a\\0&1&b\\0&0&1\end{pmatrix}$, che sposta l'origine nel punto $(a,b)$

La loro composizione si chiama **rototraslazione** (o **trasformazione ortogonale**), e la sua matrice è
$$A=\begin{pmatrix}P&\begin{matrix}a\\b\end{matrix}\\\begin{matrix}0&0\end{matrix}&1\end{pmatrix}\qquad P=\begin{pmatrix}\cos\vartheta&-\sin\vartheta\\\sin\vartheta&\cos\vartheta\end{pmatrix}$$
Una matrice $P$ si dice **ortogonale** se $P^{-1}={}^tP$, e la matrice di rotazione lo è, perché $P\,{}^tP=I$ grazie a $\cos^2\vartheta+\sin^2\vartheta=1$. Se $P$ è ortogonale, da $P\,{}^tP=I$ e dal teorema di Binet segue $(\det P)^2=1$, cioè $\det P=\pm1$; si dice **ortogonale speciale** se $\det P=1$, come la matrice di rotazione.

Ad esempio la rotazione di 30° ha equazioni $x=\frac{\sqrt3}{2}X-\frac{1}{2}Y$, $y=\frac{1}{2}X+\frac{\sqrt3}{2}Y$. Sostituendo nelle equazioni di una curva si ottiene l'equazione della curva ruotata.

### Equazioni ridotte e canoniche
**Teorema.** Con un'opportuna rototraslazione, l'equazione di una conica irriducibile si può trasformare in uno dei due tipi:
- **ridotta del I tipo**: $\alpha X^2+\beta Y^2=\gamma T^2$, se la conica è un'ellisse o un'iperbole
- **ridotta del II tipo**: $\beta Y^2=2\gamma XT$, se la conica è una parabola

Da queste si ricavano le **equazioni canoniche**:
$$\text{ellisse: }\frac{X^2}{a^2}+\frac{Y^2}{b^2}=1\qquad\text{iperbole: }\frac{X^2}{a^2}-\frac{Y^2}{b^2}=\pm1\qquad\text{parabola: }Y^2=2pX$$
dove $a$ e $b$ sono i semiassi. ($\frac{X^2}{a^2}+\frac{Y^2}{b^2}=-1$ è l'ellisse immaginaria.) Per la parabola in forma canonica il vertice è nell'origine e il fuoco è $F=\left(\frac{p}{2},0\right)$, quindi $d(V,F)=\frac{p}{2}$. Per l'ellisse l'eccentricità è $e=\frac{c}{a}$ con $c^2=a^2-b^2$.

### Invarianti ortogonali
Per trovare la forma ridotta senza calcolare la rototraslazione si usano gli **invarianti ortogonali**: quantità calcolate dai coefficienti che non cambiano applicando una rototraslazione. Per una conica di matrice $B$ sono invarianti
$$\det B\qquad\det A\qquad\text{tr}\,A\qquad\text{rk}\,B$$
Basta quindi imporre che la forma ridotta abbia gli stessi invarianti della conica data.

**Esempio (ellisse).** Per $2x^2+4xy+5y^2+2x+2y=0$ si ha $\det B=-3$, $\det A=6>0$ (ellisse) e $\text{tr}\,A=7$. La forma ridotta $\alpha X^2+\beta Y^2=\gamma T^2$ ha matrice $\text{diag}(\alpha,\beta,-\gamma)$, e imponendo gli invarianti:
$$-\alpha\beta\gamma=-3\qquad\alpha\beta=6\qquad\alpha+\beta=7$$
da cui $\alpha=1$, $\beta=6$, $\gamma=\frac{1}{2}$. L'equazione ridotta è $X^2+6Y^2=\frac{1}{2}$, cioè in forma canonica
$$\frac{X^2}{1/2}+\frac{Y^2}{1/12}=1\qquad a=\frac{1}{\sqrt2},\ b=\frac{1}{\sqrt{12}}$$
e l'eccentricità è $e=\frac{c}{a}$ con $c^2=\frac{1}{2}-\frac{1}{12}=\frac{5}{12}$, quindi $e^2=\frac{5}{6}$ ed $e=\sqrt{\frac{5}{6}}$.

**Esempio (parabola).** Per $(x+2y)^2+2x+2y=0$ si ha $\det B=-1$ e $\text{tr}\,A=5$. La forma ridotta $\beta Y^2=2\gamma XT$ ha matrice con $\det=-\beta\gamma^2$ e traccia di $A$ uguale a $\beta$, quindi $\beta=5$ e $\gamma^2=\frac{1}{5}$. L'equazione ridotta è $5Y^2=\frac{2}{\sqrt5}X$, cioè $Y^2=\frac{2\sqrt5}{25}X$, da cui $p=\frac{\sqrt5}{25}$ e $d(V,F)=\frac{\sqrt5}{50}$.

**Esempio (iperbole).** Per $x^2+3xy+2y^2+2x+3y=0$ si ha $\det B=\frac{1}{4}$, $\det A=-\frac{1}{4}$, $\text{tr}\,A=3$. Imponendo $-\alpha\beta\gamma=\frac{1}{4}$, $\alpha\beta=-\frac{1}{4}$, $\alpha+\beta=3$ si trova $\gamma=1$ e $\alpha,\beta=\frac{3\pm\sqrt{10}}{2}$, quindi
$$\frac{\sqrt{10}+3}{2}X^2-\frac{\sqrt{10}-3}{2}Y^2=1$$
I semiassi soddisfano $a^2=\frac{2}{\sqrt{10}+3}$ e $b^2=\frac{2}{\sqrt{10}-3}$, e per l'iperbole $e^2=1+\frac{b^2}{a^2}$, da cui $e^2=1+(\sqrt{10}+3)^2=20+6\sqrt{10}$.

**Circonferenza osculatrice.** La circonferenza che "iperoscula" la parabola $y^2=2px$ nel vertice (cioè che la approssima meglio vicino al vertice) si trova nel fascio di coniche che iperosculano la parabola nel vertice, dove la tangente è $x=0$: $y^2-2px+hx^2=0$. È una circonferenza per $h=1$: $x^2+y^2-2px=0$, con centro $(p,0)$. Il fuoco $\left(\frac{p}{2},0\right)$ è quindi il punto medio tra il vertice e il centro di questa circonferenza.
