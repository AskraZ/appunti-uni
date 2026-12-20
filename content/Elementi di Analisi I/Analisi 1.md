---
title: "Analisi 1"
---

*Importata dal vault Obsidian.*

# Numeri reali

## Estremo superiore ed estremo inferiore
Prima di parlare di limiti è necessario capire una proprietà dei numeri reali che li distingue dai razionali e su cui si reggono quasi tutti i teoremi dell'analisi: la **completezza**. Per formularla servono alcune definizioni.

Sia $A$ un sottoinsieme non vuoto di $\mathbb{R}$. Un numero $M$ si dice **maggiorante** di $A$ se $a\leq M$ per ogni $a\in A$, e l'insieme si dice **limitato superiormente** se ammette almeno un maggiorante. Se un maggiorante appartiene ad $A$, esso è il **massimo** di $A$. Analogamente si definiscono **minorante**, insieme **limitato inferiormente** e **minimo**; un insieme limitato sia superiormente sia inferiormente si dice **limitato**.

Non tutti gli insiemi limitati hanno massimo. L'intervallo $A=(0,1)$ è limitato superiormente, ad esempio da 1, da 2, da 100, ma non ha massimo: qualunque elemento $a<1$ si scelga, il numero $\frac{a+1}{2}$ sta ancora in $A$ ed è più grande. Il numero 1 ha però un ruolo speciale: è il **più piccolo** dei maggioranti.

**Definizione.** Si chiama **estremo superiore** di $A$, e si indica con $\sup A$, il minimo dei maggioranti di $A$. Se $A$ non è limitato superiormente si pone $\sup A=+\infty$. Analogamente l'**estremo inferiore** $\inf A$ è il massimo dei minoranti.

**Assioma di completezza.** Ogni sottoinsieme non vuoto e limitato superiormente di $\mathbb{R}$ ammette estremo superiore in $\mathbb{R}$.

Questa proprietà è falsa nei razionali: l'insieme dei razionali $q$ con $q^2<2$ è limitato superiormente, ma il suo estremo superiore sarebbe $\sqrt2$, che non è razionale. I reali, in un certo senso, "non hanno buchi", ed è proprio questo che garantisce l'esistenza dei limiti e delle soluzioni nei teoremi che vedremo.

Il massimo, quando esiste, coincide con l'estremo superiore. In generale invece l'estremo superiore può non appartenere all'insieme, e in quel caso l'insieme non ha massimo. Per lavorare con il sup è molto utile la seguente caratterizzazione.

**Proposizione (caratterizzazione del sup).** Un numero reale $s$ è l'estremo superiore di $A$ se e solo se:
1. $a\leq s$ per ogni $a\in A$ (cioè $s$ è un maggiorante)
2. per ogni $\varepsilon>0$ esiste $a\in A$ tale che $a>s-\varepsilon$ (cioè nessun numero più piccolo di $s$ è un maggiorante)

La seconda condizione dice che ci sono elementi di $A$ arbitrariamente vicini a $s$.

Vediamo qualche esempio. L'insieme $A=\left\{1-\frac{1}{n}:n\geq1\right\}=\left\{0,\frac{1}{2},\frac{2}{3},\frac{3}{4},\dots\right\}$ ha minimo 0 e estremo superiore 1, che non è un massimo: tutti gli elementi sono minori di 1, ma per ogni $\varepsilon$ basta prendere $n>\frac{1}{\varepsilon}$ per trovare un elemento $1-\frac{1}{n}>1-\varepsilon$. L'insieme $A=(-\infty,0)$ è un esempio di insieme **non limitato** (inferiormente) che ha estremo superiore finito, $\sup A=0$, ma non ha massimo; il suo estremo inferiore è $-\infty$.

## Punti di accumulazione
Un punto $x_0\in\mathbb{R}$ si dice **punto di accumulazione** di un insieme $X$ se ogni intorno di $x_0$ contiene almeno un punto di $X$ **diverso da $x_0$**. In altre parole, ci si può avvicinare a $x_0$ quanto si vuole restando dentro $X$. L'insieme dei punti di accumulazione di $X$ si chiama **insieme derivato** e si indica con $D(X)$. Un punto di $X$ che non è di accumulazione si dice **punto isolato**.

Un punto di accumulazione può appartenere oppure no all'insieme. Per $X=(0,1]$ si ha $D(X)=[0,1]$: lo 0 è di accumulazione, perché vicino a 0 ci sono infiniti punti di $X$, ma non appartiene a $X$. Per $X=\left\{\frac{1}{n}:n\geq1\right\}$ si ha invece $D(X)=\{0\}$: ogni punto $\frac{1}{n}$ è isolato, e l'unico punto di accumulazione è lo 0, che non sta in $X$. Infine per $X=\{0\}\cup[1,2]$ si ha $\inf X=0\in X$, ma lo 0 è un punto isolato, perché l'intorno $(-\frac{1}{2},\frac{1}{2})$ non contiene altri punti di $X$; quindi $\inf X\notin D(X)$.

Il concetto è importante perché il limite di una funzione si può calcolare solo nei punti di accumulazione del dominio: per avvicinarsi a $x_0$ bisogna che nel dominio ci siano punti arbitrariamente vicini a $x_0$.

Esiste un legame tra estremo superiore e punti di accumulazione: **se $\sup X$ non appartiene a $X$, allora è un punto di accumulazione di $X$**. Infatti, per la caratterizzazione, per ogni $\varepsilon>0$ esiste $a\in X$ con $s-\varepsilon<a\leq s$, e poiché $s\notin X$ si ha $a\neq s$: in ogni intorno di $s$ cadono punti di $X$ diversi da $s$. L'esempio $X=(0,1]$ mostra il caso analogo per l'inf.

---
# Numeri complessi

## Forma algebrica
L'equazione $x^2+1=0$ non ha soluzioni reali, perché un quadrato non può essere negativo. I numeri complessi nascono per rimediare: si introduce un nuovo numero $i$, l'**unità immaginaria**, tale che
$$i^2=-1$$
Un **numero complesso** è un'espressione della forma $z=a+ib$, con $a,b$ reali: $a$ si chiama **parte reale** ($\text{Re}\,z$) e $b$ **parte immaginaria** ($\text{Im}\,z$). I numeri reali sono i complessi con $b=0$.

Somma e prodotto si calcolano come con i polinomi, ricordando che $i^2=-1$:
$$(a+ib)+(c+id)=(a+c)+i(b+d) \qquad (a+ib)(c+id)=(ac-bd)+i(ad+bc)$$
Ad esempio $(2+i)(1-3i)=2-6i+i-3i^2=2-5i+3=5-5i$.

Il **coniugato** di $z=a+ib$ è $\bar z=a-ib$, e il **modulo** è $\lvert z\rvert=\sqrt{a^2+b^2}$. Vale la relazione fondamentale
$$z\cdot\bar z=a^2+b^2=\lvert z\rvert^2$$
che permette di eseguire le divisioni: per eliminare l'unità immaginaria dal denominatore si moltiplica sopra e sotto per il coniugato del denominatore.
$$\frac{2+i}{1-i}=\frac{(2+i)(1+i)}{(1-i)(1+i)}=\frac{2+2i+i+i^2}{2}=\frac{1+3i}{2}$$
In particolare $\frac{1}{z}=\frac{\bar z}{\lvert z\rvert^2}$, e $\frac{1}{i}=-i$.

## Forma trigonometrica ed esponenziale
Un numero complesso $a+ib$ si può rappresentare come il punto $(a,b)$ del piano, detto **piano di Gauss**. Invece delle coordinate cartesiane si possono usare quelle polari: la distanza dall'origine, che è il modulo $\rho=\lvert z\rvert$, e l'angolo $\theta$ formato con il semiasse reale positivo, detto **argomento**. Poiché $a=\rho\cos\theta$ e $b=\rho\sin\theta$, si ottiene la **forma trigonometrica**
$$z=\rho(\cos\theta+i\sin\theta)$$
L'argomento è definito a meno di multipli di $2\pi$. Per trovarlo si usano $\cos\theta=\frac{a}{\rho}$ e $\sin\theta=\frac{b}{\rho}$, facendo attenzione al **quadrante** in cui si trova il punto: la formula $\theta=\arctan\frac{b}{a}$ vale solo per $a>0$, mentre per $a<0$ bisogna aggiungere $\pi$.

Ad esempio $z=-1+i\sqrt3$ ha modulo $\rho=\sqrt{1+3}=2$, e $\cos\theta=-\frac{1}{2}$, $\sin\theta=\frac{\sqrt3}{2}$: il punto è nel secondo quadrante e $\theta=\frac{2\pi}{3}$. Quindi $z=2\left(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3}\right)$.

La **formula di Eulero** $e^{i\theta}=\cos\theta+i\sin\theta$ permette di scrivere la forma trigonometrica in modo più compatto, nella **forma esponenziale**
$$z=\rho\,e^{i\theta}$$
Il vantaggio di questa scrittura è che prodotti e quozienti diventano semplicissimi, grazie alle proprietà delle potenze:
$$\rho_1e^{i\theta_1}\cdot\rho_2e^{i\theta_2}=\rho_1\rho_2\,e^{i(\theta_1+\theta_2)} \qquad \frac{\rho_1e^{i\theta_1}}{\rho_2e^{i\theta_2}}=\frac{\rho_1}{\rho_2}\,e^{i(\theta_1-\theta_2)}$$
Nel prodotto i moduli si moltiplicano e gli argomenti si sommano. Moltiplicare per $i=e^{i\pi/2}$, ad esempio, equivale a ruotare il punto di 90° in senso antiorario.

Vediamo un esercizio d'esame: determinare forma algebrica, modulo e argomento di $\frac{1}{z}$, sapendo che $z$ ha parte reale $-2$ e argomento $\frac{4}{3}\pi$. Poiché $\cos\frac{4}{3}\pi=-\frac{1}{2}$, la parte reale è $-\frac{\rho}{2}=-2$, quindi $\rho=4$ e $z=4\left(-\frac{1}{2}-i\frac{\sqrt3}{2}\right)=-2-2\sqrt3\,i$. Allora $\frac{1}{z}$ ha modulo $\frac{1}{4}$ e argomento $-\frac{4}{3}\pi$, cioè $\frac{2}{3}\pi$, e in forma algebrica
$$\frac{1}{z}=\frac{\bar z}{\lvert z\rvert^2}=\frac{-2+2\sqrt3\,i}{16}=-\frac{1}{8}+\frac{\sqrt3}{8}i$$

## Potenze e radici
Applicando ripetutamente la regola del prodotto si ottiene la **formula di De Moivre**:
$$z^n=\rho^n\,e^{in\theta}=\rho^n(\cos n\theta+i\sin n\theta)$$
Calcolare $(1+i)^8$ sviluppando il prodotto sarebbe molto lungo; in forma esponenziale, poiché $1+i=\sqrt2\,e^{i\pi/4}$,
$$(1+i)^8=\left(\sqrt2\right)^8e^{i\,8\pi/4}=16\,e^{2\pi i}=16$$

Il problema inverso consiste nel trovare le **radici $n$-esime** di un numero complesso $w=r\,e^{i\varphi}$, cioè i numeri $z$ tali che $z^n=w$. Scrivendo $z=\rho e^{i\theta}$, l'equazione diventa $\rho^ne^{in\theta}=re^{i\varphi}$: i moduli devono essere uguali e gli argomenti devono coincidere a meno di multipli di $2\pi$. Si ottiene $\rho=\sqrt[n]{r}$ e $n\theta=\varphi+2k\pi$, cioè
$$z_k=\sqrt[n]{r}\;e^{\,i\frac{\varphi+2k\pi}{n}}\qquad k=0,1,\dots,n-1$$
A differenza dei reali, ogni numero complesso non nullo ha **esattamente $n$ radici $n$-esime**. Hanno tutte lo stesso modulo e argomenti equidistanti, e quindi nel piano di Gauss formano i vertici di un poligono regolare di $n$ lati.

Ad esempio le radici quadrate di $i=e^{i\pi/2}$ sono $e^{i\pi/4}=\frac{\sqrt2}{2}(1+i)$ e $e^{i5\pi/4}=-\frac{\sqrt2}{2}(1+i)$. Le radici cubiche di 1 sono $1$, $e^{i2\pi/3}$ ed $e^{i4\pi/3}$, cioè $1$ e $-\frac{1}{2}\pm i\frac{\sqrt3}{2}$: i vertici di un triangolo equilatero inscritto nella circonferenza unitaria.

## Equazioni in campo complesso
Le equazioni di secondo grado si risolvono con la solita formula, perché in campo complesso la radice quadrata del discriminante esiste sempre: ad esempio $z^2+2z+5=0$ ha $\Delta=-16$, le cui radici quadrate sono $\pm4i$, e quindi le soluzioni $z=-1\pm2i$.

Quando nell'equazione compare il coniugato $\bar z$, i metodi precedenti non funzionano, e si procede ponendo $z=a+ib$ e uguagliando separatamente parti reali e immaginarie. Si ottiene un sistema di due equazioni reali nelle incognite $a$ e $b$.

Risolviamo ad esempio l'equazione d'esame $z^2+1=\frac{\bar z}{i}$. Poiché $\frac{1}{i}=-i$, il secondo membro è $-i(a-ib)=-b-ia$, mentre il primo è $a^2-b^2+1+2abi$. Uguagliando:
$$\begin{cases}a^2-b^2+1=-b\\2ab=-a\end{cases}$$
La seconda equazione dà $a(2b+1)=0$. Se $b=-\frac{1}{2}$ la prima diventa $a^2=-\frac{1}{4}$, impossibile per $a$ reale. Se $a=0$ la prima diventa $b^2-b-1=0$, da cui $b=\frac{1\pm\sqrt5}{2}$. Le soluzioni sono quindi
$$z=\frac{1+\sqrt5}{2}\,i\qquad z=\frac{1-\sqrt5}{2}\,i$$

---
# Successioni

## Definizione e limite
Una **successione** di numeri reali è una funzione $a:\mathbb{N}\to\mathbb{R}$, e si indica con $\{a_n\}$, dove $a_n$ è il valore assunto in $n$. Si può pensare come una lista infinita di numeri $a_0,a_1,a_2,\dots$. Ad esempio $a_n=\frac{1}{n}$ è la lista $1,\frac{1}{2},\frac{1}{3},\dots$, mentre $a_n=(-1)^n$ è la lista $1,-1,1,-1,\dots$

Poiché $n$ può solo crescere, l'unico limite che ha senso per una successione è quello per $n\to+\infty$. Diciamo che $\{a_n\}$ **converge** a $\ell\in\mathbb{R}$ se
$$\forall\varepsilon>0\ \ \exists\nu\in\mathbb{N}\ :\ n>\nu\implies\lvert a_n-\ell\rvert<\varepsilon$$
cioè se, da un certo indice $\nu$ in poi, tutti i termini stanno nella striscia di ampiezza $\varepsilon$ attorno a $\ell$. Diciamo che **diverge** a $+\infty$ se per ogni $M$ esiste $\nu$ tale che $a_n>M$ per $n>\nu$, e analogamente a $-\infty$. Una successione che non converge né diverge si dice **irregolare** (o oscillante).

Così $\frac{1}{n}$ converge a 0, $n^2$ diverge a $+\infty$, e $(-1)^n$ è irregolare: i suoi termini continuano a saltare tra 1 e $-1$, senza avvicinarsi a nessun valore.

Una successione si dice **limitata** se esiste $M$ tale che $\lvert a_n\rvert\leq M$ per ogni $n$. Si dice **crescente** se $a_{n+1}\geq a_n$ per ogni $n$, **decrescente** se $a_{n+1}\leq a_n$, e **monotona** se è crescente o decrescente.

## Primi teoremi
**Teorema (unicità del limite).** Se una successione ammette limite, questo è unico.

**Dimostrazione.** Supponiamo per assurdo che $a_n\to\ell_1$ e $a_n\to\ell_2$ con $\ell_1\neq\ell_2$, e scegliamo $\varepsilon=\frac{\lvert\ell_1-\ell_2\rvert}{2}$. Per definizione di limite esistono $\nu_1$ e $\nu_2$ tali che $\lvert a_n-\ell_1\rvert<\varepsilon$ per $n>\nu_1$ e $\lvert a_n-\ell_2\rvert<\varepsilon$ per $n>\nu_2$. Preso $n$ maggiore di entrambi, per la disuguaglianza triangolare
$$\lvert\ell_1-\ell_2\rvert\leq\lvert\ell_1-a_n\rvert+\lvert a_n-\ell_2\rvert<2\varepsilon=\lvert\ell_1-\ell_2\rvert$$
che è assurdo. $\square$

L'idea è che due strisce attorno a $\ell_1$ e $\ell_2$, ciascuna di ampiezza metà della loro distanza, non si sovrappongono, e i termini della successione non possono stare definitivamente in entrambe. (Il caso in cui uno dei limiti è infinito si tratta in modo analogo.)

**Teorema.** Ogni successione convergente è limitata.

Infatti, se $a_n\to\ell$, scegliendo $\varepsilon=1$ si ha $\lvert a_n\rvert<\lvert\ell\rvert+1$ per $n>\nu$; i termini precedenti sono un numero finito, e basta prendere come $M$ il più grande tra $\lvert\ell\rvert+1$ e i valori $\lvert a_0\rvert,\dots,\lvert a_\nu\rvert$.

Il viceversa è falso: $(-1)^n$ è limitata ma non converge. Allo stesso modo, una successione non limitata non è detto che diverga: $(-1)^n\,n$, cioè $0,-1,2,-3,4,\dots$, non è limitata, ma non tende né a $+\infty$ né a $-\infty$. È vero invece che una successione che diverge a $+\infty$ non è limitata. Infine, una successione convergente non è necessariamente monotona: $\frac{(-1)^n}{n}$ tende a 0 alternando segno.

## Successioni monotone
Le successioni monotone hanno un comportamento particolarmente semplice: hanno sempre un limite.

**Teorema (successioni monotone).** Ogni successione monotona ammette limite. In particolare, se $\{a_n\}$ è crescente si ha
$$\lim_{n\to\infty}a_n=\sup_n a_n$$
che è finito se la successione è limitata superiormente e $+\infty$ altrimenti. Analogamente una successione decrescente tende al suo estremo inferiore.

**Dimostrazione** (caso crescente e limitato). L'insieme dei valori $\{a_n\}$ è non vuoto e limitato superiormente, quindi per l'assioma di completezza ha estremo superiore $s$. Fissato $\varepsilon>0$, per la caratterizzazione del sup esiste un indice $\nu$ con $a_\nu>s-\varepsilon$. Poiché la successione è crescente, per ogni $n>\nu$ si ha
$$s-\varepsilon<a_\nu\leq a_n\leq s$$
quindi $\lvert a_n-s\rvert<\varepsilon$, che è la definizione di $a_n\to s$.
Se invece la successione non è limitata superiormente, per ogni $M$ esiste $\nu$ con $a_\nu>M$, e per la crescenza $a_n\geq a_\nu>M$ per ogni $n>\nu$: la successione diverge a $+\infty$. $\square$

Ne segue che una successione monotona e limitata è sempre convergente. Si noti che una successione crescente non può divergere a $-\infty$, perché tutti i suoi termini sono maggiori o uguali al primo; può invece tendere a un limite negativo, come $-1-\frac{1}{n}\to-1$. Simmetricamente, una successione decrescente non può tendere a $+\infty$.

L'applicazione più importante del teorema è la definizione del numero di Nepero: si dimostra che la successione $\left(1+\frac{1}{n}\right)^n$ è crescente e limitata (da 3), e quindi converge. Il suo limite si chiama $e\approx2{,}718$.

## Calcolo dei limiti di successioni
Una successione è una funzione definita sui naturali, e i limiti si calcolano con le stesse tecniche viste per le funzioni: algebra dei limiti, forme indeterminate, limiti notevoli e asintotici. Il legame preciso è che, se $f(x)\to\ell$ per $x\to+\infty$, allora anche $f(n)\to\ell$. Ad esempio $\left(1+\frac{a}{n}\right)^n\to e^a$, e la gerarchia degli infiniti si arricchisce del fattoriale:
$$\log n\ll n^a\ll b^n\ll n!\ll n^n$$

Con le successioni si usano spesso gli asintotici in cui la quantità che tende a 0 è $\frac{1}{n}$ o una sua funzione. Ad esempio $n\sin\frac{1}{n}\to1$, perché $\sin\frac{1}{n}\sim\frac{1}{n}$, e
$$n^2\log\left(\cos\frac{x}{n}\right)\to-\frac{x^2}{2}$$
per ogni $x$ fissato, perché $\log(\cos t)=\log\big(1-(1-\cos t)\big)\sim-(1-\cos t)\sim-\frac{t^2}{2}$ con $t=\frac{x}{n}\to0$.

Quando compare il fattore $(-1)^n$ è utile il seguente fatto: se $\lvert a_n\rvert\to0$ allora $a_n\to0$, per il teorema del confronto applicato a $-\lvert a_n\rvert\leq a_n\leq\lvert a_n\rvert$. Così $\frac{(-1)^n}{n}\to0$. Se invece la parte senza segno tende a un limite non nullo, la successione oscilla tra due valori e non ha limite: $(-1)^n\frac{n^2}{n^2+1}$ si avvicina alternativamente a $1$ e a $-1$.

## Successioni per ricorrenza
Una successione può essere definita **per ricorrenza**, assegnando il primo termine e una regola che permette di calcolare ogni termine a partire dal precedente: $a_{n+1}=g(a_n)$. In questi casi non si ha una formula esplicita per $a_n$, e per studiarne il limite si procede in tre passi.

1. **Trovare il candidato limite.** Se $a_n\to L$ e $g$ è continua, allora anche $a_{n+1}\to L$ e $g(a_n)\to g(L)$, quindi passando al limite nella relazione si ottiene $L=g(L)$. Il limite, se esiste, va cercato tra le soluzioni di questa equazione.
2. **Dimostrare che la successione converge**, di solito mostrando per induzione che è monotona e limitata.
3. **Concludere** con il teorema delle successioni monotone, scegliendo tra le soluzioni di $L=g(L)$ quella compatibile con i valori della successione.

Consideriamo l'esercizio d'esame $a_{n+1}=\sqrt{2+a_n}-1$ con $a_0=2$. I primi termini sono $a_0=2$, $a_1=\sqrt4-1=1$, $a_2=\sqrt3-1\approx0{,}73$, e sembrano decrescere.

Il candidato limite risolve $L=\sqrt{2+L}-1$, cioè $(L+1)^2=2+L$, cioè $L^2+L-1=0$, con soluzioni $\frac{-1\pm\sqrt5}{2}$. Poiché deve essere $L+1\geq0$ (è uguale a una radice), resta $L=\frac{\sqrt5-1}{2}\approx0{,}618$.

La funzione $g(x)=\sqrt{2+x}-1$ è crescente, e questo semplifica le induzioni. Innanzitutto $a_n>L$ per ogni $n$: è vero per $a_0=2$, e se $a_n>L$ allora $a_{n+1}=g(a_n)>g(L)=L$. Inoltre la successione è decrescente: $a_1<a_0$, e se $a_{n+1}<a_n$ allora, applicando $g$ crescente, $a_{n+2}=g(a_{n+1})<g(a_n)=a_{n+1}$.

La successione è dunque decrescente e limitata inferiormente da $L$, quindi converge. Il suo limite deve risolvere l'equazione $x=g(x)$ ed essere maggiore o uguale a $L$; l'altra soluzione, $\frac{-1-\sqrt5}{2}$, è negativa, quindi
$$\lim_{n\to\infty}a_n=\frac{\sqrt5-1}{2}$$

---
# Limiti

## Il concetto di limite
Il limite nasce da una domanda semplice: che cosa fa una funzione **vicino** a un punto? Non ci interessa il valore che la funzione assume esattamente in quel punto (potrebbe anche non essere definita lì), ma il comportamento dei valori $f(x)$ quando $x$ si avvicina sempre di più al punto. Scriviamo
$$\lim_{x\to x_0}f(x)=\ell$$
per dire che, man mano che $x$ si avvicina a $x_0$, i valori $f(x)$ si avvicinano a $\ell$.

Consideriamo ad esempio $f(x)=\dfrac{x^2-1}{x-1}$. In $x=1$ la funzione non è definita, perché si otterrebbe $\frac{0}{0}$. Tuttavia per ogni $x\neq1$ possiamo semplificare, ottenendo $f(x)=x+1$, e quindi quando $x$ si avvicina a 1 i valori di $f$ si avvicinano a 2. Il limite vale 2 anche se $f(1)$ non esiste: è proprio questo il senso del concetto.

### La definizione formale
L'idea di "avvicinarsi" va resa precisa. Diciamo che $\lim_{x\to x_0}f(x)=\ell$ se
$$\forall\varepsilon>0\ \ \exists\delta>0\ :\ 0<|x-x_0|<\delta\implies|f(x)-\ell|<\varepsilon$$
La definizione va letta come una sfida. Qualcuno fissa una tolleranza $\varepsilon$, piccola a piacere, e chiede che $f(x)$ disti da $\ell$ meno di $\varepsilon$. Noi dobbiamo rispondere trovando una distanza $\delta$ tale che, prendendo $x$ abbastanza vicino a $x_0$ (entro $\delta$, ma diverso da $x_0$), la richiesta sia soddisfatta. Se riusciamo a rispondere qualunque sia $\varepsilon$, il limite è $\ell$. La condizione $0<|x-x_0|$ esclude il punto $x_0$ stesso, in accordo con l'idea che il valore in $x_0$ non conti.

Verifichiamo ad esempio che $\lim_{x\to3}(2x+1)=7$. Fissato $\varepsilon>0$, vogliamo $|2x+1-7|<\varepsilon$, cioè $2|x-3|<\varepsilon$, cioè $|x-3|<\frac{\varepsilon}{2}$. Basta quindi scegliere $\delta=\frac{\varepsilon}{2}$: per ogni $x$ che dista da 3 meno di $\delta$, la funzione dista da 7 meno di $\varepsilon$.

La stessa idea si adatta ai casi in cui $x_0$ oppure $\ell$ sono infiniti, sostituendo "vicino a" con "abbastanza grande". Ad esempio $\lim_{x\to+\infty}f(x)=\ell$ significa che per ogni $\varepsilon>0$ esiste un $M$ tale che per $x>M$ si ha $|f(x)-\ell|<\varepsilon$; mentre $\lim_{x\to x_0}f(x)=+\infty$ significa che per ogni $M$, per quanto grande, esiste un $\delta$ tale che vicino a $x_0$ si ha $f(x)>M$. Così $\lim_{x\to+\infty}\frac{1}{x}=0$ e $\lim_{x\to0}\frac{1}{x^2}=+\infty$.

Una prima conseguenza della definizione è il **teorema di unicità del limite**: se il limite esiste, è unico. Infatti, se $f$ si avvicinasse contemporaneamente a due valori diversi $\ell_1$ e $\ell_2$, scegliendo $\varepsilon$ minore di metà della loro distanza otterremmo che $f(x)$ dovrebbe stare vicino a entrambi, il che è impossibile.

### Limite destro e sinistro
A volte il comportamento di una funzione dipende dal lato da cui ci si avvicina al punto. Si parla allora di **limite destro** $\lim_{x\to x_0^+}f(x)$, quando $x$ si avvicina a $x_0$ da valori maggiori, e di **limite sinistro** $\lim_{x\to x_0^-}f(x)$, quando ci si avvicina da valori minori. Il limite esiste se e solo se esistono il limite destro e il limite sinistro e coincidono.

L'esempio tipico è $f(x)=\frac{1}{x}$ in $x_0=0$. Avvicinandosi da destra, $x$ è un numero positivo sempre più piccolo e quindi $\frac{1}{x}$ diventa un numero positivo sempre più grande: $\lim_{x\to0^+}\frac{1}{x}=+\infty$. Da sinistra invece $x$ è negativo, e si ottiene $\lim_{x\to0^-}\frac{1}{x}=-\infty$. I due limiti sono diversi, quindi $\lim_{x\to0}\frac{1}{x}$ non esiste.

### Continuità
Una funzione $f$ si dice **continua** in un punto $x_0$ del suo dominio se
$$\lim_{x\to x_0}f(x)=f(x_0)$$
cioè se il valore che la funzione assume nel punto è esattamente quello a cui si avvicina. Geometricamente vuol dire che il grafico non presenta salti né buchi in $x_0$.

Tutte le funzioni elementari, cioè polinomi, potenze, esponenziali, logaritmi e funzioni trigonometriche, sono continue nel loro dominio, e somme, prodotti, quozienti e composizioni di funzioni continue sono ancora continue. Questo ha una conseguenza pratica molto importante: quando non ci sono problemi, il limite si calcola semplicemente **sostituendo** il valore. Ad esempio $\lim_{x\to2}(x^3-x+1)=8-2+1=7$. Tutta la difficoltà del calcolo dei limiti sta nei casi in cui la sostituzione non è possibile.

---
## L'algebra dei limiti e le forme indeterminate
Se $f(x)\to\ell_1$ e $g(x)\to\ell_2$, con $\ell_1$ e $\ell_2$ finiti, allora la somma tende a $\ell_1+\ell_2$, il prodotto a $\ell_1\ell_2$ e, se $\ell_2\neq0$, il quoziente a $\frac{\ell_1}{\ell_2}$. Ad esempio $\lim_{x\to0}\frac{e^x+3}{\cos x}=\frac{1+3}{1}=4$.

Questi risultati si estendono al caso in cui compaiono limiti infiniti, purché il risultato sia "intuitivamente" determinato. Sommare a un numero finito una quantità che cresce senza limiti dà ancora una quantità che cresce senza limiti, e lo stesso vale per la somma di due quantità che tendono entrambe a $+\infty$. Moltiplicare per una costante non nulla una quantità infinita dà ancora una quantità infinita, con il segno dato dalla regola dei segni. Dividere un numero per una quantità che diventa enorme dà una quantità che tende a 0, mentre dividere un numero non nullo per una quantità che tende a 0 dà una quantità infinita, il cui segno va stabilito guardando il segno del denominatore. In formule, scrivendo $k$ per un numero reale:
$$k\pm\infty=\pm\infty\qquad +\infty+\infty=+\infty\qquad k\cdot\infty=\infty\ (k\neq0)\qquad \frac{k}{\infty}=0\qquad \frac{k}{0}=\infty\ (k\neq0)$$
Così $\lim_{x\to+\infty}(5+x)=+\infty$, $\lim_{x\to+\infty}\frac{3}{x}=0$ e $\lim_{x\to0^+}\frac{3}{x}=+\infty$.

Esistono però dei casi in cui queste regole non permettono di concludere, perché il risultato dipende dalla "velocità" con cui le varie parti tendono ai loro limiti. Sono le **forme indeterminate**:
$$+\infty-\infty \qquad 0\cdot\infty \qquad \frac{0}{0} \qquad \frac{\infty}{\infty} \qquad 1^{\infty} \qquad 0^0 \qquad \infty^0$$
Che si tratti di vere indeterminazioni lo si vede con un esempio: i tre limiti
$$\lim_{x\to+\infty}\frac{x^2}{x}=+\infty \qquad \lim_{x\to+\infty}\frac{x}{x^2}=0 \qquad \lim_{x\to+\infty}\frac{3x}{x}=3$$
sono tutti della forma $\frac{\infty}{\infty}$, ma hanno risultati completamente diversi. Davanti a una forma indeterminata bisogna quindi trasformare l'espressione in modo da far emergere quale parte "domina". Nel seguito vediamo le principali tecniche per farlo.

---
## Tecniche di calcolo
### Polinomi e funzioni razionali
Per $x\to\pm\infty$ un polinomio si comporta come il suo termine di grado massimo, perché tutti gli altri diventano trascurabili rispetto a esso. Lo si vede raccogliendo la potenza più alta: nel limite $\lim_{x\to+\infty}(x^3-5x^2+2)$, che si presenta come $\infty-\infty$, si scrive
$$x^3-5x^2+2=x^3\left(1-\frac{5}{x}+\frac{2}{x^3}\right)$$
e poiché la parentesi tende a 1, il limite è $+\infty$.

Lo stesso ragionamento, applicato a numeratore e denominatore di un rapporto di polinomi, mostra che all'infinito conta solo il confronto tra i gradi. Se il numeratore ha grado maggiore il limite è infinito, se ha grado minore il limite è zero, e se i gradi sono uguali il limite è il rapporto tra i coefficienti dei termini di grado massimo. Ad esempio
$$\lim_{x\to+\infty}\frac{3x^2+x}{x^2-5}=\lim_{x\to+\infty}\frac{x^2\left(3+\frac{1}{x}\right)}{x^2\left(1-\frac{5}{x^2}\right)}=3$$

Quando invece il limite è in un punto finito e si presenta come $\frac{0}{0}$, il fatto che numeratore e denominatore si annullino entrambi in $x_0$ significa, per il teorema di Ruffini, che entrambi sono divisibili per $(x-x_0)$. Scomponendo e semplificando il fattore comune si elimina l'indeterminazione:
$$\lim_{x\to2}\frac{x^2-5x+6}{x^2-4}=\lim_{x\to2}\frac{(x-2)(x-3)}{(x-2)(x+2)}=\lim_{x\to2}\frac{x-3}{x+2}=-\frac{1}{4}$$

### Razionalizzazione
Quando la forma $\infty-\infty$ coinvolge delle radici, conviene sfruttare il prodotto notevole $(a-b)(a+b)=a^2-b^2$, che fa sparire le radici quadrate. Nel limite
$$\lim_{x\to+\infty}\left(\sqrt{x^2+1}-x\right)$$
si moltiplica e divide per $\sqrt{x^2+1}+x$, ottenendo
$$\frac{(x^2+1)-x^2}{\sqrt{x^2+1}+x}=\frac{1}{\sqrt{x^2+1}+x}\to0$$
Il senso del passaggio è che $\sqrt{x^2+1}$ e $x$ sono quasi uguali per $x$ grande, e la razionalizzazione permette di misurare quanto piccola sia la loro differenza.

### Il teorema del confronto
**Teorema (del confronto, o dei carabinieri).** Siano $g(x)\leq f(x)\leq h(x)$ in un intorno di $x_0$, e supponiamo che $\lim_{x\to x_0}g(x)=\lim_{x\to x_0}h(x)=\ell$. Allora anche $\lim_{x\to x_0}f(x)=\ell$.

L'idea è che $f$, essendo compresa tra due funzioni che si avvicinano allo stesso valore, non ha altra scelta che avvicinarsi anch'essa a quel valore. Il teorema è particolarmente utile con le funzioni che oscillano, come seno e coseno, che non hanno limite all'infinito ma sono limitate tra $-1$ e $1$. Ad esempio, per $x>0$ si ha $-\frac{1}{x}\leq\frac{\sin x}{x}\leq\frac{1}{x}$, e poiché entrambi gli estremi tendono a 0, si conclude che $\lim_{x\to+\infty}\frac{\sin x}{x}=0$.

### I limiti notevoli
Alcuni limiti, che si presentano come forme indeterminate, compaiono così spesso che conviene calcolarli una volta per tutte e poi usarli come risultati noti. Il più importante è
$$\lim_{x\to0}\frac{\sin x}{x}=1$$
**Dimostrazione.** Consideriamo $0<x<\frac{\pi}{2}$ e la circonferenza goniometrica. Confrontando le aree del triangolo inscritto, del settore circolare e del triangolo con il lato tangente, tutti di angolo $x$, si ottiene la disuguaglianza
$$\sin x<x<\tan x$$
Dividendo per $\sin x$, che è positivo, e passando ai reciproci si ha $\cos x<\frac{\sin x}{x}<1$. Poiché $\cos x\to1$, per il teorema del confronto anche $\frac{\sin x}{x}\to1$. Per $x<0$ il risultato segue dal fatto che $\frac{\sin x}{x}$ è una funzione pari. $\square$

Da questo si ricava subito un secondo limite notevole. Moltiplicando numeratore e denominatore per $1+\cos x$:
$$\frac{1-\cos x}{x^2}=\frac{1-\cos^2x}{x^2(1+\cos x)}=\left(\frac{\sin x}{x}\right)^2\cdot\frac{1}{1+\cos x}\to1\cdot\frac{1}{2}=\frac{1}{2}$$

Un'altra famiglia di limiti notevoli discende dal numero di Nepero, che si può definire proprio come
$$e=\lim_{x\to\pm\infty}\left(1+\frac{1}{x}\right)^x=\lim_{t\to0}(1+t)^{1/t}$$
Da qui si ottiene il limite del logaritmo: usando le proprietà dei logaritmi e la continuità di $\ln$,
$$\frac{\ln(1+x)}{x}=\ln\left((1+x)^{1/x}\right)\to\ln e=1$$
e da questo quello dell'esponenziale, ponendo $t=e^x-1$ (per cui $x=\ln(1+t)$ e $t\to0$):
$$\frac{e^x-1}{x}=\frac{t}{\ln(1+t)}\to1$$

Riassumendo, per $x\to0$ valgono
$$\frac{\sin x}{x}\to1 \qquad \frac{1-\cos x}{x^2}\to\frac{1}{2} \qquad \frac{\tan x}{x}\to1 \qquad \frac{e^x-1}{x}\to1 \qquad \frac{\ln(1+x)}{x}\to1 \qquad \frac{(1+x)^\alpha-1}{x}\to\alpha$$

Il punto fondamentale nell'usarli è che al posto di $x$ può comparire qualsiasi funzione che tende a 0, purché sia **la stessa** in tutte le posizioni. Nel limite $\lim_{x\to0}\frac{\sin(3x)}{x}$ al numeratore c'è $\sin(3x)$, e per applicare il limite notevole serve $3x$ anche al denominatore. Lo si fa comparire moltiplicando e dividendo per 3:
$$\frac{\sin(3x)}{x}=3\cdot\frac{\sin(3x)}{3x}\to3$$
Allo stesso modo
$$\lim_{x\to0}\frac{\ln(1+x^2)}{1-\cos x}=\lim_{x\to0}\frac{\ln(1+x^2)}{x^2}\cdot\frac{x^2}{1-\cos x}=1\cdot2=2$$
dove nel primo fattore la funzione che tende a 0 è $x^2$.

### Il confronto tra infiniti
Quando si confrontano funzioni che tendono tutte a $+\infty$, si scopre che alcune crescono molto più rapidamente di altre. Per $x\to+\infty$, ogni potenza positiva di $x$ cresce più velocemente di qualsiasi potenza del logaritmo, e ogni esponenziale con base maggiore di 1 cresce più velocemente di qualsiasi potenza:
$$\lim_{x\to+\infty}\frac{(\ln x)^b}{x^a}=0 \qquad \lim_{x\to+\infty}\frac{x^a}{c^x}=0 \qquad (a,b>0,\ c>1)$$
In un rapporto, quindi, "vince" sempre la funzione più rapida, qualunque siano gli esponenti: anche $\frac{x^{100}}{e^x}$ tende a 0. Questi risultati si dimostrano facilmente con il teorema di de l'Hôpital, che vedremo dopo le derivate. Un risultato analogo vale per $x\to0^+$, dove la potenza prevale sul logaritmo: $\lim_{x\to0^+}x\ln x=0$.

### Le forme esponenziali
Le forme $1^\infty$, $0^0$ e $\infty^0$ nascono da espressioni del tipo $f(x)^{g(x)}$, in cui la variabile compare sia nella base sia nell'esponente. In questi casi si usa l'identità
$$f(x)^{g(x)}=e^{g(x)\ln f(x)}$$
che trasforma la potenza in un esponenziale. Per la continuità dell'esponenziale basta allora calcolare il limite dell'esponente $g(x)\ln f(x)$, che di solito è una forma $0\cdot\infty$.

Consideriamo ad esempio $\lim_{x\to+\infty}\left(1+\frac{2}{x}\right)^x$, che è della forma $1^\infty$. L'esponente diventa $x\ln\left(1+\frac{2}{x}\right)$; ponendo $t=\frac{2}{x}\to0$ si scrive come $\frac{2}{t}\ln(1+t)=2\cdot\frac{\ln(1+t)}{t}\to2$. Il limite cercato è quindi $e^2$, e più in generale $\left(1+\frac{a}{x}\right)^x\to e^a$. Allo stesso modo $\lim_{x\to0^+}x^x=\lim_{x\to0^+}e^{x\ln x}=e^0=1$.

---
## Confronto locale: asintotici e o-piccolo
Molti dei ragionamenti precedenti si basano sull'idea di confrontare due funzioni vicino a un punto. Questa idea si formalizza con due strumenti.

Diciamo che $f$ è **asintotica** a $g$ per $x\to x_0$, e scriviamo $f\sim g$, se
$$\lim_{x\to x_0}\frac{f(x)}{g(x)}=1$$
Intuitivamente, vicino a $x_0$ le due funzioni sono "praticamente uguali". I limiti notevoli si possono rileggere proprio in questi termini: per $x\to0$ si ha $\sin x\sim x$, $1-\cos x\sim\frac{x^2}{2}$, $e^x-1\sim x$, $\ln(1+x)\sim x$.

L'utilità degli asintotici è che, nei **prodotti e quozienti**, una funzione può essere sostituita da una a essa asintotica senza cambiare il limite. Così
$$\lim_{x\to0}\frac{\sin(2x)\,(e^x-1)}{x\tan x}=\lim_{x\to0}\frac{2x\cdot x}{x\cdot x}=2$$
Questa sostituzione però **non** è lecita nelle somme e nelle differenze. Nel limite $\lim_{x\to0}\frac{\sin x-x}{x^3}$, sostituendo $\sin x$ con $x$ si otterrebbe 0, mentre il risultato corretto, come vedremo con Taylor, è $-\frac{1}{6}$. Il motivo è che nella differenza i termini principali si cancellano, e il risultato dipende proprio da quella parte di $\sin x$ che la sostituzione ha trascurato.

Per descrivere ciò che è trascurabile si usa il simbolo di **o-piccolo**. Diciamo che $f=o(g)$ per $x\to x_0$ se
$$\lim_{x\to x_0}\frac{f(x)}{g(x)}=0$$
cioè se $f$ diventa trascurabile rispetto a $g$ vicino a $x_0$. Ad esempio, per $x\to0$ si ha $x^3=o(x^2)$, perché $\frac{x^3}{x^2}=x\to0$: per $x=0{,}1$ il primo vale $0{,}001$ e il secondo $0{,}01$. Le due nozioni sono legate dal fatto che $f\sim g$ equivale a $f=g+o(g)$: due funzioni sono asintotiche quando differiscono per una quantità trascurabile rispetto a esse.

Nei calcoli con gli o-piccoli valgono alcune regole naturali: la somma di due quantità $o(x^n)$ è ancora $o(x^n)$, moltiplicare per una costante non cambia nulla, e $x^m\cdot o(x^n)=o(x^{m+n})$. Bisogna invece fare attenzione al fatto che $o(x^n)-o(x^n)$ non è zero: il simbolo indica una generica quantità trascurabile, non una quantità specifica, e due quantità trascurabili diverse non si cancellano. Questo linguaggio è quello in cui si esprimono gli sviluppi di Taylor.

---
# Funzioni continue

## Punti di discontinuità
Abbiamo definito una funzione continua in $x_0$ come una funzione per cui $\lim_{x\to x_0}f(x)=f(x_0)$. Quando questo non accade, il punto si dice di **discontinuità**, e il modo in cui la continuità viene a mancare permette di classificarlo.

Se il limite esiste finito ma è diverso dal valore della funzione (o la funzione non è definita in $x_0$), si parla di discontinuità **eliminabile**: basterebbe ridefinire $f$ in quel punto per renderla continua. È il caso di $\frac{\sin x}{x}$ in 0, che si "aggiusta" ponendo $f(0)=1$. Se i limiti destro e sinistro esistono finiti ma sono diversi, il grafico fa un **salto**: si parla di discontinuità di prima specie, come per la funzione che vale 0 per $x<0$ e 1 per $x\geq0$. Se infine almeno uno dei due limiti è infinito o non esiste, si parla di discontinuità di **seconda specie**, come per $\frac{1}{x}$ in 0, o per $e^{1/x}$ in 0, che tende a 0 da sinistra e a $+\infty$ da destra.

Somme, prodotti e composizioni di funzioni continue sono continue. Il viceversa non vale: se $f+g$ è continua, non è detto che lo siano $f$ e $g$. Basta prendere la funzione $f$ che vale 1 per $x\geq0$ e 0 per $x<0$, e $g=-f$: entrambe hanno un salto nell'origine, ma $f+g=0$ è continua. Analogamente, se $f$ vale 1 per $x\geq0$ e $-1$ per $x<0$, il prodotto $f\cdot f=1$ è continuo anche se $f$ non lo è.

## Il teorema della permanenza del segno
**Teorema (permanenza del segno).** Se $\lim_{x\to x_0}f(x)=\ell>0$, allora esiste un intorno di $x_0$ in cui $f(x)>0$ (escluso al più $x_0$).

Basta applicare la definizione di limite con $\varepsilon=\ell$: vicino a $x_0$ si ha $f(x)>\ell-\varepsilon=0$. Il teorema ha una forma equivalente, che useremo spesso: se $f(x)\geq0$ vicino a $x_0$ e $f(x)\to\ell$, allora $\ell\geq0$. Lo stesso vale per le successioni: se $a_n\geq0$ e $a_n\to\ell$, allora $\ell\geq0$. Si noti che le disuguaglianze strette diventano larghe al limite: $\frac{1}{n}>0$ per ogni $n$, ma il limite è 0.

## Il teorema di esistenza degli zeri
Il teorema più importante sulle funzioni continue formalizza un'idea intuitiva: se si disegna una curva senza staccare la penna, partendo sotto l'asse $x$ e arrivando sopra, a un certo punto bisogna attraversare l'asse.

**Teorema (di esistenza degli zeri, o di Bolzano).** Sia $f$ continua sull'intervallo chiuso e limitato $[a,b]$, con $f(a)$ e $f(b)$ di segno opposto: $f(a)\cdot f(b)<0$. Allora esiste almeno un punto $c\in(a,b)$ tale che $f(c)=0$.

**Dimostrazione (metodo di bisezione).** Supponiamo $f(a)<0<f(b)$ (l'altro caso è simmetrico). Si pone $a_0=a$, $b_0=b$ e si considera il punto medio $m=\frac{a_0+b_0}{2}$. Se $f(m)=0$ abbiamo finito. Altrimenti $f(m)$ ha segno opposto a uno dei due estremi: se $f(m)>0$ si sceglie l'intervallo $[a_1,b_1]=[a_0,m]$, se $f(m)<0$ si sceglie $[m,b_0]$. In entrambi i casi il nuovo intervallo ha metà della lunghezza del precedente e conserva la proprietà $f(a_1)<0<f(b_1)$.

Ripetendo il procedimento, o si trova uno zero dopo un numero finito di passi, oppure si costruiscono due successioni $\{a_n\}$ e $\{b_n\}$ tali che:
- $\{a_n\}$ è crescente e $\{b_n\}$ è decrescente, e tutte e due stanno in $[a,b]$
- $b_n-a_n=\frac{b-a}{2^n}\to0$
- $f(a_n)<0<f(b_n)$ per ogni $n$

Per il teorema delle successioni monotone, $\{a_n\}$ converge a un limite $c$ e $\{b_n\}$ a un limite $c'$; poiché la loro differenza tende a 0, $c=c'$, e $c\in[a,b]$. Per la continuità di $f$ si ha $f(a_n)\to f(c)$ e $f(b_n)\to f(c)$. Per la permanenza del segno, da $f(a_n)<0$ segue $f(c)\leq0$, e da $f(b_n)>0$ segue $f(c)\geq0$. Quindi $f(c)=0$. Infine $c$ non può essere né $a$ né $b$, dove la funzione non si annulla, quindi $c\in(a,b)$. $\square$

La dimostrazione fornisce anche un metodo numerico per approssimare gli zeri: dopo $n$ passi lo zero è localizzato in un intervallo di ampiezza $\frac{b-a}{2^n}$. Ad esempio l'equazione $x^3+x-1=0$ ha una soluzione in $(0,1)$, perché $f(0)=-1<0$ e $f(1)=1>0$; poiché $f(\frac{1}{2})=-\frac{3}{8}<0$, la soluzione sta in $(\frac{1}{2},1)$, e così via.

Tutte le ipotesi sono necessarie. Senza continuità il teorema è falso: la funzione che vale $-1$ per $x<0$ e $1$ per $x\geq0$ cambia segno su $[-1,1]$ ma non si annulla mai. Anche il fatto di lavorare su un intervallo è essenziale, ed è qui che interviene la completezza dei reali: la funzione $x^2-2$ cambia segno tra 1 e 2, ma non ha zeri tra i numeri razionali.

## Il teorema dei valori intermedi
**Teorema (dei valori intermedi).** Sia $f$ continua su $[a,b]$. Allora $f$ assume tutti i valori compresi tra $f(a)$ e $f(b)$.

**Dimostrazione.** Sia $y_0$ un valore strettamente compreso tra $f(a)$ e $f(b)$, e consideriamo la funzione $g(x)=f(x)-y_0$. Essa è continua, e $g(a)=f(a)-y_0$ e $g(b)=f(b)-y_0$ hanno segno opposto. Per il teorema degli zeri esiste $c\in(a,b)$ con $g(c)=0$, cioè $f(c)=y_0$. $\square$

Una conseguenza è che una funzione continua trasforma intervalli in intervalli: l'immagine di un intervallo non può avere "buchi".

Il teorema serve a stabilire l'esistenza di soluzioni di equazioni del tipo $f(x)=y_0$. Ad esempio, se $f$ è continua su $\mathbb{R}$ con $f(0)=3$ e $f(2)=-2$, l'equazione $f(x)+1=0$, cioè $f(x)=-1$, ha certamente una soluzione in $(0,2)$, perché $-1$ è compreso tra $-2$ e $3$. Se invece si sa solo che $f(0)=0$ e $f(2)=2$, il teorema non garantisce nulla sul valore $-1$, che non è compreso tra 0 e 2; e infatti $f(x)=x$ non vale mai $-1$ per $x>0$.

## Il teorema di Weierstrass
**Teorema (di Weierstrass).** Sia $f$ continua sull'intervallo chiuso e limitato $[a,b]$. Allora $f$ ammette massimo e minimo assoluti su $[a,b]$: esistono $x_m,x_M\in[a,b]$ tali che
$$f(x_m)\leq f(x)\leq f(x_M)\qquad\text{per ogni }x\in[a,b]$$

Il teorema garantisce l'esistenza degli estremi, senza dire dove si trovano: per trovarli si usano le derivate, come vedremo nello studio di funzione. Anche qui ogni ipotesi è indispensabile, e conviene conoscere un controesempio per ciascuna.

Se l'intervallo non è **limitato**, il teorema può fallire anche per funzioni limitate: $\arctan x$ è continua su $\mathbb{R}$ e sta sempre tra $-\frac{\pi}{2}$ e $\frac{\pi}{2}$, ma non assume mai questi valori, che sono il suo sup e il suo inf. È quindi una funzione continua e limitata su $\mathbb{R}$ senza né massimo né minimo.

Se l'intervallo non è **chiuso**, la funzione $\frac{1}{x}$ su $(0,1]$ è continua ma non ha massimo, perché tende a $+\infty$ vicino a 0; e anche $f(x)=x$ su $(0,1)$ non ha né massimo né minimo, pur essendo limitata.

Se infine manca la **continuità**, la funzione che vale $x$ su $[0,1)$ e $0$ in $x=1$ è definita sul chiuso $[0,1]$, ma non ha massimo: si avvicina a 1 senza raggiungerlo.

---
# Derivate

## Dal rapporto incrementale alla derivata
La derivata nasce dal problema di misurare quanto rapidamente una funzione cambia. Se $s(t)$ è la posizione di un'auto al tempo $t$, la velocità media tra l'istante $t_0$ e l'istante $t_0+h$ è lo spazio percorso diviso il tempo impiegato, $\frac{s(t_0+h)-s(t_0)}{h}$. Ma la velocità che segna il tachimetro è quella **istantanea**, e per ottenerla bisogna far diventare l'intervallo di tempo sempre più piccolo. La derivata è esattamente questo passaggio al limite.

Data una funzione $f$ e un punto $x_0$, si chiama **rapporto incrementale** la quantità
$$\frac{f(x_0+h)-f(x_0)}{h}$$
che rappresenta la variazione della funzione divisa per la variazione della variabile. Geometricamente è il coefficiente angolare della retta secante che passa per i punti del grafico $(x_0,f(x_0))$ e $(x_0+h,f(x_0+h))$. Ad esempio, per $f(x)=x^2$ tra $x_0=1$ e $x_0+h=3$ il rapporto incrementale vale $\frac{9-1}{2}=4$.

**Definizione.** La funzione $f$ si dice **derivabile** in $x_0$ se esiste finito il limite
$$f'(x_0)=\lim_{h\to0}\frac{f(x_0+h)-f(x_0)}{h}$$
e tale limite si chiama **derivata** di $f$ in $x_0$.

Quando $h$ tende a zero, il secondo punto della secante scivola lungo il grafico verso il primo, e la retta secante tende a una posizione limite: la **retta tangente**. La derivata è quindi il coefficiente angolare della retta tangente al grafico nel punto $x_0$, cioè una misura della pendenza del grafico in quel punto. Il suo segno dice se la funzione sta crescendo o decrescendo, il suo valore assoluto quanto rapidamente.

Calcoliamo con la definizione la derivata di $f(x)=x^2$ in un punto generico $x$:
$$\frac{(x+h)^2-x^2}{h}=\frac{2xh+h^2}{h}=2x+h\ \longrightarrow\ 2x$$
La pendenza della parabola è quindi $2x$: nulla nel vertice, sempre più grande man mano che ci si allontana. Allo stesso modo, per $f(x)=\frac{1}{x}$,
$$\frac{\frac{1}{x+h}-\frac{1}{x}}{h}=\frac{x-(x+h)}{h\,x(x+h)}=\frac{-1}{x(x+h)}\ \longrightarrow\ -\frac{1}{x^2}$$

### La retta tangente
Poiché la retta tangente passa per il punto $(x_0,f(x_0))$ e ha coefficiente angolare $f'(x_0)$, la sua equazione è
$$y=f(x_0)+f'(x_0)(x-x_0)$$
Per la parabola $f(x)=x^2$ nel punto $x_0=3$ si ha $f(3)=9$ e $f'(3)=6$, quindi la tangente è $y=9+6(x-3)$, cioè $y=6x-9$. Per $f(x)=e^x$ in $x_0=0$, poiché $f(0)=f'(0)=1$, la tangente è $y=1+x$.

La retta tangente ha anche un significato più profondo: è la retta che **approssima meglio** la funzione vicino a $x_0$. Infatti la definizione di derivata si può riscrivere come
$$f(x_0+h)=f(x_0)+f'(x_0)\,h+o(h)$$
cioè la differenza tra la funzione e la sua tangente è trascurabile rispetto a $h$. Questa osservazione è il punto di partenza degli sviluppi di Taylor.

### Derivabilità e continuità
**Teorema.** Se $f$ è derivabile in $x_0$, allora è continua in $x_0$.

**Dimostrazione.** Basta scrivere
$$f(x_0+h)-f(x_0)=\frac{f(x_0+h)-f(x_0)}{h}\cdot h\ \longrightarrow\ f'(x_0)\cdot0=0$$
quindi $f(x_0+h)\to f(x_0)$, che è la definizione di continuità. $\square$

Il viceversa è falso: una funzione può essere continua senza essere derivabile. L'esempio classico è $f(x)=|x|$ in $x_0=0$. Il rapporto incrementale vale $\frac{|h|}{h}$, cioè $1$ per $h>0$ e $-1$ per $h<0$: i limiti da destra e da sinistra sono diversi e la derivata non esiste. Il grafico, pur essendo continuo, ha uno spigolo nell'origine, dove non è possibile definire un'unica retta tangente.

In generale, quando la derivata non esiste si possono calcolare separatamente la **derivata destra** e la **derivata sinistra**, come limiti del rapporto incrementale per $h\to0^+$ e $h\to0^-$, e il loro comportamento classifica il punto. Se sono diverse e almeno una è finita, si ha un **punto angoloso**, come per $|x|$ nell'origine. Se sono infinite e di segno opposto, si ha una **cuspide**, in cui il grafico forma una punta: è il caso di $\sqrt{|x|}$ in 0, con derivata sinistra $-\infty$ e destra $+\infty$. Se infine sono infinite e dello stesso segno, la tangente è verticale e il grafico la attraversa: si parla di **flesso a tangente verticale**, come per $\sqrt[3]{x}$ in 0, la cui derivata $\frac{1}{3\sqrt[3]{x^2}}$ tende a $+\infty$ da entrambi i lati.

---
## Le derivate delle funzioni elementari
Applicando la definizione alle funzioni elementari, e usando i limiti notevoli, si ottengono le loro derivate. Vediamo due casi significativi.

Per l'esponenziale, il rapporto incrementale è
$$\frac{e^{x+h}-e^x}{h}=e^x\cdot\frac{e^h-1}{h}\ \longrightarrow\ e^x$$
grazie al limite notevole $\frac{e^h-1}{h}\to1$. L'esponenziale è quindi l'unica funzione (a meno di costanti) che coincide con la propria derivata, ed è questo il motivo per cui la base $e$ è così importante.

Per il seno, usando la formula di addizione,
$$\frac{\sin(x+h)-\sin x}{h}=\sin x\cdot\frac{\cos h-1}{h}+\cos x\cdot\frac{\sin h}{h}\ \longrightarrow\ \sin x\cdot0+\cos x\cdot1=\cos x$$
dove si è usato che $\frac{\cos h-1}{h}=-h\cdot\frac{1-\cos h}{h^2}\to0$.

Con procedimenti simili si ottiene la tabella delle derivate fondamentali:

| $f(x)$ | $f'(x)$ | $f(x)$ | $f'(x)$ |
|---|---|---|---|
| $k$ | $0$ | $\sin x$ | $\cos x$ |
| $x^\alpha$ | $\alpha x^{\alpha-1}$ | $\cos x$ | $-\sin x$ |
| $e^x$ | $e^x$ | $\tan x$ | $\dfrac{1}{\cos^2x}=1+\tan^2x$ |
| $a^x$ | $a^x\ln a$ | $\arcsin x$ | $\dfrac{1}{\sqrt{1-x^2}}$ |
| $\ln x$ | $\dfrac{1}{x}$ | $\arccos x$ | $-\dfrac{1}{\sqrt{1-x^2}}$ |
| $\log_a x$ | $\dfrac{1}{x\ln a}$ | $\arctan x$ | $\dfrac{1}{1+x^2}$ |

La regola delle potenze $(x^\alpha)'=\alpha x^{\alpha-1}$ vale per ogni esponente reale, e conviene quindi riscrivere radici e frazioni come potenze. Ad esempio $\sqrt{x}=x^{1/2}$ ha derivata $\frac{1}{2}x^{-1/2}=\frac{1}{2\sqrt x}$, mentre $\frac{1}{x^3}=x^{-3}$ ha derivata $-3x^{-4}=-\frac{3}{x^4}$, e $\sqrt[3]{x^2}=x^{2/3}$ ha derivata $\frac{2}{3}x^{-1/3}$.

---
## Le regole di derivazione
Le funzioni che si incontrano negli esercizi sono costruite combinando le funzioni elementari con somme, prodotti, quozienti e composizioni. Servono quindi delle regole che permettano di derivare queste combinazioni a partire dalle derivate dei singoli pezzi.

### Linearità
La derivata di una somma è la somma delle derivate, e le costanti moltiplicative si possono portare fuori:
$$(af+bg)'=af'+bg'$$
Questo segue direttamente dalle proprietà dei limiti, ed è ciò che permette di derivare un polinomio termine per termine: $(3x^2-5x+7)'=6x-5$.

### Prodotto
Contrariamente a quanto si potrebbe pensare, la derivata di un prodotto **non** è il prodotto delle derivate. Vale invece la **regola di Leibniz**:
$$(fg)'=f'g+fg'$$
**Dimostrazione.** Aggiungendo e togliendo $f(x+h)g(x)$ al numeratore del rapporto incrementale:
$$\frac{f(x+h)g(x+h)-f(x)g(x)}{h}=f(x+h)\cdot\frac{g(x+h)-g(x)}{h}+g(x)\cdot\frac{f(x+h)-f(x)}{h}$$
Per $h\to0$, il primo addendo tende a $f(x)g'(x)$ (si usa la continuità di $f$, garantita dalla derivabilità) e il secondo a $g(x)f'(x)$. $\square$

Ad esempio $(x^2\sin x)'=2x\sin x+x^2\cos x$, e $(x\ln x)'=\ln x+x\cdot\frac{1}{x}=\ln x+1$.

### Quoziente
Per il quoziente, nei punti in cui $g\neq0$, vale
$$\left(\frac{f}{g}\right)'=\frac{f'g-fg'}{g^2}$$
Qui l'ordine dei termini al numeratore è essenziale, per via del segno meno. Applicandola a $\frac{x}{x^2+1}$ si ottiene $\frac{(x^2+1)-x\cdot2x}{(x^2+1)^2}=\frac{1-x^2}{(x^2+1)^2}$. La stessa regola permette di ricavare la derivata della tangente a partire da quelle di seno e coseno:
$$\left(\frac{\sin x}{\cos x}\right)'=\frac{\cos^2x+\sin^2x}{\cos^2x}=\frac{1}{\cos^2x}$$

### Composizione
La regola più importante, e quella che richiede più pratica, riguarda le funzioni composte. Una funzione come $\sin(x^2)$ non è il seno di $x$, ma il seno di un'altra funzione di $x$: è la composizione $f(g(x))$ di una funzione **esterna** $f=\sin$ con una funzione **interna** $g(x)=x^2$.

**Teorema (derivata della funzione composta).** Se $g$ è derivabile in $x$ e $f$ è derivabile in $g(x)$, allora
$$\big(f(g(x))\big)'=f'(g(x))\cdot g'(x)$$

L'idea della dimostrazione è scrivere il rapporto incrementale come prodotto di due rapporti:
$$\frac{f(g(x+h))-f(g(x))}{h}=\frac{f(g(x+h))-f(g(x))}{g(x+h)-g(x)}\cdot\frac{g(x+h)-g(x)}{h}$$
Quando $h\to0$ anche $g(x+h)\to g(x)$, quindi il primo fattore è un rapporto incrementale di $f$ nel punto $g(x)$ e tende a $f'(g(x))$, mentre il secondo tende a $g'(x)$. (Questo ragionamento richiede che $g(x+h)\neq g(x)$, ma il risultato vale in generale.)

Il significato è intuitivo se si pensa alle velocità: se $g$ cambia 3 volte più velocemente di $x$, e $f$ cambia 2 volte più velocemente di $g$, allora $f\circ g$ cambia $2\cdot3=6$ volte più velocemente di $x$. Le velocità di variazione si moltiplicano.

In pratica la regola si applica così: si deriva la funzione esterna **lasciando invariato il suo argomento**, e si moltiplica per la derivata dell'argomento. Per $\sin(x^2)$ la derivata dell'esterna è $\cos(\cdot)$, calcolata nell'argomento $x^2$, e la derivata dell'interna è $2x$:
$$\big(\sin(x^2)\big)'=\cos(x^2)\cdot2x$$
Allo stesso modo $\left(e^{3x}\right)'=3e^{3x}$, e
$$\big((x^2+1)^5\big)'=5(x^2+1)^4\cdot2x \qquad \big(\ln(x^2+1)\big)'=\frac{2x}{x^2+1} \qquad \big(\sqrt{1+x^2}\big)'=\frac{2x}{2\sqrt{1+x^2}}=\frac{x}{\sqrt{1+x^2}}$$
Si noti in particolare il caso del logaritmo, che ricorre molto spesso: la derivata di $\ln g(x)$ è $\frac{g'(x)}{g(x)}$. Ad esempio $\big(\ln(\cos x)\big)'=\frac{-\sin x}{\cos x}=-\tan x$.

Quando le funzioni annidate sono più di due, la regola si applica ripetutamente, procedendo dall'esterno verso l'interno: ogni "strato" contribuisce con un fattore. La funzione $\sin^2(3x)=\big(\sin(3x)\big)^2$ è formata da tre strati, il quadrato, il seno e la funzione $3x$, e quindi
$$\big(\sin^2(3x)\big)'=2\sin(3x)\cdot\cos(3x)\cdot3=6\sin(3x)\cos(3x)$$
Analogamente $\left(e^{\sin(x^2)}\right)'=e^{\sin(x^2)}\cdot\cos(x^2)\cdot2x$.

Nelle funzioni reali le regole si combinano. Per derivare correttamente bisogna riconoscere qual è l'operazione più esterna, cioè l'ultima che si farebbe calcolando la funzione, e applicare la regola corrispondente, scendendo poi verso l'interno. La funzione $x^2e^{-x}$ è un prodotto, il cui secondo fattore è una composta con derivata $-e^{-x}$:
$$\left(x^2e^{-x}\right)'=2xe^{-x}-x^2e^{-x}=x\,e^{-x}(2-x)$$
Raccogliere il risultato, come in questo caso, non è solo una questione estetica: nello studio di funzione bisognerà studiare il segno della derivata, e il segno di un prodotto si studia molto più facilmente di quello di una somma. Analogamente, $e^{x^2}\ln x$ è un prodotto con una composta al primo fattore, e
$$\left(e^{x^2}\ln x\right)'=2x\,e^{x^2}\ln x+\frac{e^{x^2}}{x}$$

### Funzioni del tipo $f(x)^{g(x)}$
Quando la variabile compare sia nella base sia nell'esponente, nessuna delle regole precedenti si applica direttamente: $x^x$ non è né una potenza (l'esponente non è costante) né un esponenziale (la base non è costante). Si ricorre allora alla stessa identità usata nei limiti, $f^g=e^{g\ln f}$, e si deriva come composta:
$$\left(x^x\right)'=\left(e^{x\ln x}\right)'=e^{x\ln x}\,(\ln x+1)=x^x(\ln x+1)$$

### Funzione inversa
Se $f$ è invertibile e derivabile con $f'(x_0)\neq0$, anche l'inversa è derivabile nel punto $y_0=f(x_0)$, e
$$\left(f^{-1}\right)'(y_0)=\frac{1}{f'(x_0)}$$
Il grafico dell'inversa è il simmetrico di quello di $f$ rispetto alla bisettrice $y=x$, e questa simmetria scambia i ruoli di $x$ e $y$: per questo le pendenze diventano reciproche. È così che si ricavano le derivate delle funzioni trigonometriche inverse. Se $y=\tan x$, allora
$$(\arctan)'(y)=\frac{1}{\tan'(x)}=\frac{1}{1+\tan^2x}=\frac{1}{1+y^2}$$

### Derivate successive
Se la derivata $f'$ è a sua volta derivabile, la sua derivata si chiama **derivata seconda** e si indica con $f''$; procedendo allo stesso modo si definiscono le derivate di ordine superiore $f^{(n)}$. Per $f(x)=x^3$ si ha $f'=3x^2$, $f''=6x$, $f'''=6$ e poi tutte nulle; per $f(x)=\sin x$ le derivate si ripetono ciclicamente ogni quattro: $\cos x$, $-\sin x$, $-\cos x$, $\sin x$. Se la derivata prima misura la velocità con cui cambia la funzione, la derivata seconda misura la velocità con cui cambia la pendenza, e vedremo che è legata alla curvatura del grafico.

---
## I teoremi fondamentali del calcolo differenziale
I teoremi che seguono collegano il segno e i valori della derivata al comportamento globale della funzione. Sono la base teorica dello studio di funzione.

### Il teorema di Fermat
**Teorema (di Fermat).** Sia $f$ definita in un intervallo e sia $x_0$ un punto interno in cui $f$ ha un massimo o un minimo relativo. Se $f$ è derivabile in $x_0$, allora $f'(x_0)=0$.

**Dimostrazione.** Supponiamo che $x_0$ sia un punto di massimo, cioè che vicino a $x_0$ si abbia $f(x_0+h)\leq f(x_0)$. Il numeratore del rapporto incrementale $\frac{f(x_0+h)-f(x_0)}{h}$ è quindi sempre $\leq0$. Per $h>0$ il rapporto è $\leq0$, e quindi lo è anche il suo limite: $f'(x_0)\leq0$. Per $h<0$ il rapporto è $\geq0$, e quindi $f'(x_0)\geq0$. Le due disuguaglianze insieme danno $f'(x_0)=0$. $\square$

Geometricamente, in cima a una collina o in fondo a una valle la tangente è orizzontale. Il teorema dice che i massimi e minimi interni vanno cercati tra i **punti stazionari**, quelli in cui $f'=0$. Ma attenzione: il viceversa è falso. La funzione $x^3$ ha derivata nulla nell'origine, dove però non ha né un massimo né un minimo, perché è sempre crescente: la tangente orizzontale corrisponde solo a un momentaneo appiattimento. I punti stazionari sono quindi solo **candidati**, da verificare. Inoltre il teorema richiede la derivabilità: $|x|$ ha un minimo in 0, dove la derivata non esiste.

### Il teorema di Rolle
**Teorema (di Rolle).** Sia $f$ continua in $[a,b]$ e derivabile in $(a,b)$, con $f(a)=f(b)$. Allora esiste almeno un punto $c\in(a,b)$ in cui $f'(c)=0$.

**Dimostrazione.** Per il teorema di Weierstrass, $f$ ha in $[a,b]$ un massimo e un minimo assoluti. Se entrambi fossero assunti negli estremi, poiché $f(a)=f(b)$ il massimo e il minimo coinciderebbero e $f$ sarebbe costante, quindi con derivata nulla ovunque. Altrimenti almeno uno dei due è assunto in un punto interno $c$, e per il teorema di Fermat $f'(c)=0$. $\square$

L'interpretazione è che una funzione che parte e arriva alla stessa quota deve, da qualche parte, smettere di salire e cominciare a scendere (o viceversa), e in quel punto la tangente è orizzontale. Ad esempio $f(x)=x^2-4x$ vale 0 sia in 0 sia in 4, e infatti $f'(x)=2x-4$ si annulla in $c=2$.

### Il teorema di Lagrange
**Teorema (di Lagrange, o del valor medio).** Sia $f$ continua in $[a,b]$ e derivabile in $(a,b)$. Allora esiste almeno un punto $c\in(a,b)$ tale che
$$f'(c)=\frac{f(b)-f(a)}{b-a}$$

**Dimostrazione.** Si considera la funzione ausiliaria
$$\varphi(x)=f(x)-\frac{f(b)-f(a)}{b-a}(x-a)$$
che si ottiene sottraendo a $f$ la retta passante per $(a,f(a))$ e $(b,f(b))$. Un calcolo diretto mostra che $\varphi(a)=\varphi(b)=f(a)$, quindi a $\varphi$ si applica il teorema di Rolle: esiste $c$ con $\varphi'(c)=0$, cioè $f'(c)-\frac{f(b)-f(a)}{b-a}=0$. $\square$

Il membro destro è la pendenza della secante tra gli estremi, cioè la variazione media della funzione sull'intervallo. Il teorema afferma che esiste un punto in cui la variazione istantanea è uguale a quella media, ovvero in cui la tangente è parallela alla secante. Tornando all'auto: se si percorrono 120 km in un'ora, c'è almeno un istante in cui il tachimetro segna esattamente 120 km/h. Per $f(x)=x^2$ in $[1,3]$ la pendenza media è $\frac{9-1}{2}=4$, e infatti $f'(c)=2c=4$ per $c=2$.

### Monotonia e segno della derivata
Il teorema di Lagrange permette di dedurre il comportamento della funzione dal segno della derivata.

**Teorema.** Sia $f$ derivabile in un intervallo $I$. Se $f'(x)>0$ per ogni $x\in I$, allora $f$ è strettamente crescente in $I$; se $f'(x)<0$, è strettamente decrescente; se $f'(x)=0$, è costante.

**Dimostrazione.** Presi due punti $x_1<x_2$ in $I$, per il teorema di Lagrange esiste $c$ tra loro con
$$f(x_2)-f(x_1)=f'(c)(x_2-x_1)$$
Poiché $x_2-x_1>0$, il segno di $f(x_2)-f(x_1)$ è lo stesso di $f'(c)$. Se la derivata è sempre positiva, $f(x_2)>f(x_1)$, e così negli altri casi. $\square$

È importante che l'ipotesi riguardi un **intervallo**. La funzione $\frac{1}{x}$ ha derivata $-\frac{1}{x^2}<0$ in tutto il suo dominio, ma non è decrescente su $\mathbb{R}\setminus\{0\}$: si ha $f(-1)=-1<f(1)=1$. È decrescente separatamente su $(-\infty,0)$ e su $(0,+\infty)$.

Consideriamo ad esempio $f(x)=x^3-3x$. La derivata $f'(x)=3(x-1)(x+1)$ è positiva per $|x|>1$ e negativa per $|x|<1$: la funzione cresce fino a $x=-1$, decresce tra $-1$ e $1$, e poi torna a crescere. Ne segue che $x=-1$ è un punto di massimo relativo e $x=1$ un punto di minimo relativo.

### Concavità e derivata seconda
Una funzione si dice **convessa** in un intervallo se il suo grafico sta sopra ciascuna delle sue rette tangenti, ovvero se "curva verso l'alto", come la parabola $y=x^2$; si dice **concava** se il grafico sta sotto le tangenti. Applicando il teorema precedente alla derivata prima si ottiene che, se $f''>0$, la pendenza $f'$ è crescente: il grafico diventa via via più ripido verso l'alto, e la funzione è convessa. Se invece $f''<0$ la funzione è concava.

Un punto in cui la funzione passa da concava a convessa, o viceversa, si chiama **punto di flesso**: in esso la tangente attraversa il grafico. Per $f(x)=x^3$ si ha $f''(x)=6x$, quindi la funzione è concava per $x<0$, convessa per $x>0$, e l'origine è un punto di flesso.

La derivata seconda fornisce anche un criterio per classificare i punti stazionari. Se $f'(x_0)=0$ e $f''(x_0)>0$, la funzione è convessa vicino a $x_0$ e ha tangente orizzontale, quindi $x_0$ è un minimo; se $f''(x_0)<0$ è un massimo. Per $x^3-3x$ si ha $f''(x)=6x$, con $f''(-1)=-6$ e $f''(1)=6$, in accordo con quanto trovato studiando il segno di $f'$.

### Funzioni a derivata nulla
Un caso particolare del teorema sulla monotonia merita un enunciato a parte, perché viene spesso chiesto all'esame.

**Teorema (caratterizzazione delle funzioni a derivata nulla).** Sia $f$ derivabile in un intervallo $I$. Allora $f'(x)=0$ per ogni $x\in I$ se e solo se $f$ è costante in $I$.

**Dimostrazione.** Se $f$ è costante, il rapporto incrementale è sempre nullo e quindi $f'=0$. Viceversa, supponiamo $f'=0$ su $I$ e prendiamo due punti qualsiasi $x_1<x_2$ in $I$. Poiché $I$ è un intervallo, $[x_1,x_2]\subseteq I$, e possiamo applicare il teorema di Lagrange: esiste $c\in(x_1,x_2)$ tale che
$$f(x_2)-f(x_1)=f'(c)(x_2-x_1)=0$$
Quindi $f(x_1)=f(x_2)$ per ogni coppia di punti, e $f$ è costante. $\square$

L'ipotesi che il dominio sia un intervallo è essenziale, perché la dimostrazione usa Lagrange sull'intervallo $[x_1,x_2]$, che deve essere tutto contenuto nel dominio. La funzione definita su $(-\infty,0)\cup(0,+\infty)$ che vale $-1$ per $x<0$ e $1$ per $x>0$ ha derivata nulla in ogni punto del suo dominio, ma non è costante: è costante solo su ciascuno dei due intervalli separatamente.

Una conseguenza importante è che due funzioni con la stessa derivata su un intervallo differiscono per una costante: basta applicare il teorema alla loro differenza.

---
## Derivabilità di funzioni a tratti e con valore assoluto
### Il limite della derivata
Per stabilire se una funzione definita a tratti è derivabile nel punto di raccordo, calcolare il rapporto incrementale con la definizione può essere laborioso. Il seguente risultato, conseguenza del teorema di Lagrange, permette di usare invece la derivata dei singoli tratti.

**Teorema (limite della derivata).** Sia $f$ continua in $x_0$ e derivabile in un intorno destro di $x_0$ (escluso $x_0$). Se esiste $\lim_{x\to x_0^+}f'(x)=L$, allora la derivata destra di $f$ in $x_0$ esiste e vale $L$. Lo stesso vale a sinistra.

L'idea della dimostrazione è che, per Lagrange, il rapporto incrementale $\frac{f(x_0+h)-f(x_0)}{h}$ è uguale a $f'(c_h)$ per un punto $c_h$ compreso tra $x_0$ e $x_0+h$; quando $h\to0^+$ anche $c_h\to x_0^+$, e quindi il rapporto tende a $L$. Si noti che l'ipotesi di continuità in $x_0$ è indispensabile: senza di essa la funzione non è nemmeno derivabile, qualunque sia il comportamento di $f'$ vicino a $x_0$.

In pratica, per studiare la derivabilità in un punto di raccordo si procede così: prima si verifica la continuità nel punto, poi si calcolano i limiti destro e sinistro delle derivate dei due tratti. Se coincidono e sono finiti la funzione è derivabile; se sono diversi si ha un punto angoloso, una cuspide o un flesso a tangente verticale, secondo la classificazione già vista.

### Il valore assoluto
Una funzione del tipo $\lvert g(x)\rvert$ è a tutti gli effetti una funzione a tratti: vale $g(x)$ dove $g\geq0$ e $-g(x)$ dove $g<0$. Nei punti in cui $g\neq0$ la derivata si calcola quindi senza problemi, con il segno opportuno:
$$\big(\lvert g(x)\rvert\big)'=\begin{cases}g'(x)&\text{se }g(x)>0\\-g'(x)&\text{se }g(x)<0\end{cases}$$
I punti delicati sono quelli in cui $g(x_0)=0$, dove i due tratti si raccordano. Per il teorema del limite della derivata, la derivata destra e quella sinistra sono $\pm g'(x_0)$, con segni opposti. Quindi, se $g'(x_0)\neq0$, il punto è **angoloso**; se invece $g'(x_0)=0$ le due derivate sono entrambe nulle e la funzione è derivabile. Ad esempio $\lvert x^2-4\rvert$ ha in $x=2$ derivate laterali $\pm4$ (punto angoloso), mentre $\lvert x^3\rvert$ è derivabile nell'origine, perché la derivata di $x^3$ si annulla lì.

Questo ragionamento è alla base degli esercizi sulle rette tangenti con il valore assoluto. Consideriamo l'esercizio d'esame: determinare le rette tangenti al grafico di $f(x)=\lvert x^2-9\rvert-2x+1$ nei punti di ascissa $-1$, $3$ e $4$. I tre punti sono scelti per rappresentare i tre casi possibili.

In $x=-1$ si ha $x^2-9=-8<0$, quindi vicino a $-1$ la funzione vale $9-x^2-2x+1=10-x^2-2x$. Allora $f(-1)=11$ e $f'(x)=-2x-2$, che in $-1$ vale 0: la tangente è la retta orizzontale $y=11$.

In $x=3$ l'argomento del valore assoluto si annulla. A destra la funzione vale $x^2-9-2x+1$, con derivata $2x-2\to4$; a sinistra vale $10-x^2-2x$, con derivata $-2x-2\to-8$. Le derivate laterali sono diverse: il punto è angoloso e la retta tangente non esiste.

In $x=4$ si ha $x^2-9>0$, quindi $f(x)=x^2-2x-8$, con $f(4)=0$ e $f'(4)=6$: la tangente è $y=6(x-4)$.

Un'ulteriore situazione si presenta quando il punto non appartiene al dominio, come nell'esercizio con $f(x)=\frac{\lvert x^2-4\rvert}{x^2-x}$ in $x=1$: lì la funzione non è definita, e non ha senso parlare di retta tangente.

### Funzioni definite come limite, con parametro
Un tipo di esercizio d'esame combina tutti questi elementi. Si considera una funzione definita a tratti, in cui uno dei tratti è a sua volta il **limite di una successione**, e un parametro $k$ è il valore nel punto di raccordo. Si chiede per quali $k$ la funzione è continua, e se per tali valori è anche derivabile.

Il primo passo consiste nel calcolare il limite della successione, trattando $x$ come un numero fissato: il risultato è una funzione di $x$. Il secondo è imporre la continuità nel punto di raccordo, cioè che i limiti destro e sinistro coincidano tra loro e con $k$. Il terzo è studiare la derivabilità con il teorema del limite della derivata.

Consideriamo l'esercizio d'esame
$$f(x)=\begin{cases}\displaystyle\lim_{n\to\infty}\left(1+\frac{x+1}{2n}\right)^{2n}&\text{se }x>-1\\[2mm]k&\text{se }x=-1\\[1mm]e^{\frac{1}{x+1}}+1&\text{se }x<-1\end{cases}$$
Per $x>-1$ fissato, il limite è della forma $\left(1+\frac{a}{m}\right)^m$ con $m=2n$ e $a=x+1$, e vale quindi $e^{x+1}$. La funzione è allora $e^{x+1}$ a destra di $-1$ ed $e^{\frac{1}{x+1}}+1$ a sinistra.

Per la continuità in $-1$: da destra $e^{x+1}\to e^0=1$; da sinistra $x+1\to0^-$, quindi $\frac{1}{x+1}\to-\infty$ e $e^{\frac{1}{x+1}}+1\to0+1=1$. I due limiti coincidono, e la funzione è continua se e solo se $k=1$.

Per la derivabilità, con $k=1$: da destra la derivata è $e^{x+1}\to1$. Da sinistra la derivata è
$$\left(e^{\frac{1}{x+1}}\right)'=-\frac{e^{\frac{1}{x+1}}}{(x+1)^2}$$
e ponendo $t=\frac{1}{x+1}\to-\infty$ diventa $-t^2e^t\to0$, perché l'esponenziale prevale sulla potenza. Le derivate laterali valgono 1 e 0: la funzione è continua ma non derivabile in $-1$, dove ha un punto angoloso.

In altri esercizi dello stesso tipo il limite in $n$ richiede gli asintotici. Ad esempio, per $x>0$ fissato,
$$\lim_{n\to\infty}\frac{\left(1+\frac{1}{n^2+2}\right)^{3x}-1}{\sin^2\frac{2}{n+4}}=\frac{3x}{4}$$
perché il numeratore è asintotico a $\frac{3x}{n^2+2}\sim\frac{3x}{n^2}$, usando $(1+t)^\alpha-1\sim\alpha t$, e il denominatore a $\left(\frac{2}{n+4}\right)^2\sim\frac{4}{n^2}$.

---
## Funzione inversa e invertibilità
Una funzione $f:A\to B$ è **invertibile** se a ogni valore $y$ della sua immagine corrisponde un solo $x$ tale che $f(x)=y$, cioè se è **iniettiva**: $x_1\neq x_2$ implica $f(x_1)\neq f(x_2)$. In tal caso la funzione inversa $f^{-1}$ associa a ogni $y$ dell'immagine l'unico $x$ con $f(x)=y$. Il **dominio dell'inversa** è quindi l'**immagine** di $f$.

Una condizione sufficiente per l'iniettività è la **stretta monotonia**: se $f$ è strettamente crescente, da $x_1<x_2$ segue $f(x_1)<f(x_2)$, e due punti diversi non possono avere la stessa immagine. Grazie al teorema sulla monotonia, basta quindi verificare che la derivata abbia segno costante su un intervallo. (Il segno può anche annullarsi in punti isolati: $x^3$ è strettamente crescente anche se $f'(0)=0$.)

Se inoltre $f$ è continua e strettamente monotona su un intervallo, per il teorema dei valori intermedi la sua immagine è a sua volta un intervallo, i cui estremi si trovano calcolando i limiti di $f$ agli estremi del dominio. Infine, come abbiamo visto, la derivata dell'inversa nel punto $y_0=f(x_0)$ vale $\frac{1}{f'(x_0)}$.

Vediamo l'esercizio d'esame: sia $f(x)=e^{\frac{1}{x^2-4}}$; dimostrare che $f$ è invertibile in $(2,+\infty)$, determinare il dominio dell'inversa e calcolare $(f^{-1})'(\sqrt[5]{e})$.

Per l'invertibilità calcoliamo la derivata:
$$f'(x)=e^{\frac{1}{x^2-4}}\cdot\left(-\frac{2x}{(x^2-4)^2}\right)$$
Per $x>2$ l'esponenziale e il denominatore sono positivi e $-2x<0$, quindi $f'(x)<0$: la funzione è strettamente decrescente, e dunque invertibile.

Il dominio dell'inversa è l'immagine di $f$. Per $x\to2^+$ si ha $x^2-4\to0^+$, quindi l'esponente tende a $+\infty$ e $f\to+\infty$; per $x\to+\infty$ l'esponente tende a 0 e $f\to1$. Essendo $f$ continua e decrescente, la sua immagine è l'intervallo $(1,+\infty)$, che è il dominio di $f^{-1}$.

Per l'ultimo punto bisogna trovare $x_0$ tale che $f(x_0)=\sqrt[5]{e}=e^{1/5}$, cioè $\frac{1}{x_0^2-4}=\frac{1}{5}$, che dà $x_0^2=9$ e, poiché $x_0>2$, $x_0=3$. Allora
$$(f^{-1})'\left(\sqrt[5]{e}\right)=\frac{1}{f'(3)}=\frac{1}{e^{1/5}\cdot\left(-\frac{6}{25}\right)}=-\frac{25}{6\,e^{1/5}}$$
Si noti che non è stato necessario trovare l'espressione esplicita dell'inversa.

---
# Limiti e derivate

Le derivate non servono solo a studiare l'andamento di una funzione: forniscono anche due strumenti molto potenti per il calcolo dei limiti, il teorema di de l'Hôpital e la formula di Taylor.

## Il teorema di Cauchy
Il teorema di de l'Hôpital si basa su una generalizzazione del teorema di Lagrange che coinvolge due funzioni.

**Teorema (di Cauchy).** Siano $f$ e $g$ continue in $[a,b]$ e derivabili in $(a,b)$, con $g'(x)\neq0$ in $(a,b)$. Allora esiste $c\in(a,b)$ tale che
$$\frac{f(b)-f(a)}{g(b)-g(a)}=\frac{f'(c)}{g'(c)}$$

La dimostrazione è analoga a quella di Lagrange: si applica il teorema di Rolle alla funzione $\varphi(x)=\big(f(b)-f(a)\big)g(x)-\big(g(b)-g(a)\big)f(x)$, che assume lo stesso valore negli estremi. Il teorema di Lagrange ne è il caso particolare $g(x)=x$.

## Il teorema di de l'Hôpital
**Teorema (di de l'Hôpital).** Siano $f$ e $g$ derivabili in un intorno di $x_0$ (escluso al più $x_0$), con $g'(x)\neq0$. Supponiamo che $\lim_{x\to x_0}\frac{f(x)}{g(x)}$ si presenti nella forma $\frac{0}{0}$ oppure $\frac{\infty}{\infty}$. Se esiste il limite
$$\lim_{x\to x_0}\frac{f'(x)}{g'(x)}=L$$
allora esiste anche il limite di partenza, e vale lo stesso:
$$\lim_{x\to x_0}\frac{f(x)}{g(x)}=L$$
Il teorema vale anche per $x_0=\pm\infty$ e per i limiti destro e sinistro.

**Idea della dimostrazione** (caso $\frac{0}{0}$ con $x_0$ finito). Poiché $f$ e $g$ tendono a 0, possiamo porre $f(x_0)=g(x_0)=0$, rendendole continue in $x_0$. Allora, per il teorema di Cauchy applicato all'intervallo tra $x_0$ e $x$,
$$\frac{f(x)}{g(x)}=\frac{f(x)-f(x_0)}{g(x)-g(x_0)}=\frac{f'(c)}{g'(c)}$$
per un certo $c$ compreso tra $x_0$ e $x$. Quando $x\to x_0$, anche $c\to x_0$, e quindi il rapporto tende a $L$. $\square$

L'interpretazione è che, quando numeratore e denominatore tendono entrambi a zero, il loro rapporto dipende solo da quanto rapidamente lo fanno, e la rapidità con cui una funzione varia è misurata proprio dalla derivata.

Il teorema richiede di derivare numeratore e denominatore **separatamente**: non si tratta della derivata del quoziente. Vediamo qualche applicazione. Nella forma $\frac{0}{0}$:
$$\lim_{x\to0}\frac{e^x-1}{\sin x}\overset{H}{=}\lim_{x\to0}\frac{e^x}{\cos x}=1$$
Nella forma $\frac{\infty}{\infty}$, il teorema dimostra il confronto tra logaritmo e potenza:
$$\lim_{x\to+\infty}\frac{\ln x}{x}\overset{H}{=}\lim_{x\to+\infty}\frac{1/x}{1}=0$$
Se dopo aver applicato il teorema si ottiene ancora una forma indeterminata, lo si può applicare di nuovo. Così si dimostra che l'esponenziale prevale su ogni potenza: derivando $n$ volte $\frac{x^n}{e^x}$ il numeratore diventa la costante $n!$, mentre il denominatore resta $e^x$, e il limite è 0. Ad esempio
$$\lim_{x\to+\infty}\frac{x^2}{e^x}\overset{H}{=}\lim_{x\to+\infty}\frac{2x}{e^x}\overset{H}{=}\lim_{x\to+\infty}\frac{2}{e^x}=0$$

### Le altre forme indeterminate
Il teorema si applica solo ai rapporti nelle forme $\frac{0}{0}$ e $\frac{\infty}{\infty}$, ma le altre forme indeterminate si possono ricondurre a queste.

Una forma $0\cdot\infty$ si trasforma in un rapporto spostando uno dei fattori al denominatore, scritto come reciproco. Nel limite $\lim_{x\to0^+}x\ln x$ conviene scrivere
$$x\ln x=\frac{\ln x}{1/x}\overset{H}{=}\frac{1/x}{-1/x^2}=-x\to0$$
La scelta di quale fattore spostare non è indifferente: scrivendo invece $\frac{x}{1/\ln x}$ si otterrebbero derivate più complicate. In generale conviene lasciare al numeratore il fattore la cui derivata è più semplice, come il logaritmo.

Una forma $\infty-\infty$ di solito si trasforma in un rapporto facendo il denominatore comune:
$$\lim_{x\to0}\left(\frac{1}{x}-\frac{1}{\sin x}\right)=\lim_{x\to0}\frac{\sin x-x}{x\sin x}\overset{H}{=}\lim_{x\to0}\frac{\cos x-1}{\sin x+x\cos x}\overset{H}{=}\lim_{x\to0}\frac{-\sin x}{2\cos x-x\sin x}=0$$

Infine le forme esponenziali si riconducono, tramite $f^g=e^{g\ln f}$, al calcolo del limite di $g\ln f$, che è una forma $0\cdot\infty$. È così che, usando il limite appena calcolato, si ottiene $\lim_{x\to0^+}x^x=e^0=1$.

### I limiti del teorema
Il teorema va applicato con attenzione, perché le sue ipotesi sono essenziali. Innanzitutto bisogna verificare di essere davvero in una forma indeterminata del tipo giusto. Il limite $\lim_{x\to0}\frac{x+1}{x+2}$ vale $\frac{1}{2}$ per sostituzione diretta; applicando a sproposito il teorema si otterrebbe $\frac{1}{1}=1$, che è sbagliato.

In secondo luogo, il teorema afferma che **se** il limite di $\frac{f'}{g'}$ esiste, allora coincide con quello di $\frac{f}{g}$; non dice nulla nel caso in cui il limite delle derivate non esista. Il limite $\lim_{x\to+\infty}\frac{x+\sin x}{x}$ è della forma $\frac{\infty}{\infty}$, ma il rapporto delle derivate $\frac{1+\cos x}{1}$ oscilla senza avere limite. Il limite di partenza invece esiste, e lo si calcola facilmente scrivendo $\frac{x+\sin x}{x}=1+\frac{\sin x}{x}\to1$.

Infine, in alcuni casi le derivate diventano sempre più complicate a ogni applicazione, e il teorema, pur corretto, non è uno strumento efficace. In questi casi si ricorre agli sviluppi di Taylor.

---
## La formula di Taylor
### L'idea
Abbiamo visto che vicino a un punto $x_0$ una funzione derivabile è ben approssimata dalla sua retta tangente:
$$f(x)=f(x_0)+f'(x_0)(x-x_0)+o(x-x_0)$$
La retta tangente è il polinomio di primo grado che ha lo stesso valore e la stessa derivata di $f$ in $x_0$. È naturale chiedersi se, usando polinomi di grado più alto, si possa ottenere un'approssimazione migliore. L'idea di Taylor è cercare il polinomio di grado $n$ che in $x_0$ ha lo stesso valore di $f$ e le stesse derivate fino all'ordine $n$: un polinomio che "copia" non solo la pendenza della funzione, ma anche la sua curvatura e così via.

Si verifica facilmente che, per un polinomio $p(x)=\sum_k a_k(x-x_0)^k$, la derivata $k$-esima in $x_0$ vale $k!\,a_k$, perché derivando $k$ volte il termine $(x-x_0)^k$ si ottiene $k!$ e tutti gli altri termini si annullano in $x_0$. Imponendo che questa sia uguale a $f^{(k)}(x_0)$ si trova $a_k=\frac{f^{(k)}(x_0)}{k!}$. Il polinomio cercato è quindi
$$T_n(x)=\sum_{k=0}^{n}\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k=f(x_0)+f'(x_0)(x-x_0)+\frac{f''(x_0)}{2}(x-x_0)^2+\dots+\frac{f^{(n)}(x_0)}{n!}(x-x_0)^n$$
e si chiama **polinomio di Taylor** di ordine $n$ di $f$ centrato in $x_0$. Quando $x_0=0$ si parla di polinomio di **Mac Laurin**.

**Teorema (formula di Taylor con resto di Peano).** Se $f$ è derivabile $n$ volte in $x_0$, allora
$$f(x)=T_n(x)+o\big((x-x_0)^n\big)\qquad\text{per }x\to x_0$$

Il teorema afferma che l'errore commesso sostituendo $f$ con il suo polinomio di Taylor è trascurabile rispetto all'ultimo termine del polinomio: più alto è l'ordine, più rapidamente l'errore tende a zero. Ad esempio $e^x\approx1+x$ è l'approssimazione lineare, ma $e^x\approx1+x+\frac{x^2}{2}$ è più precisa: per $x=0{,}1$ il valore esatto è $1{,}10517\dots$, la tangente dà $1{,}1$ e il polinomio di secondo grado $1{,}105$.

### Gli sviluppi fondamentali
Calcolando le derivate in 0 si ottengono gli sviluppi delle funzioni elementari. Per l'esponenziale, poiché tutte le derivate valgono $e^0=1$, si ha
$$e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\dots+\frac{x^n}{n!}+o(x^n)$$
Per il seno le derivate in 0 si ripetono ciclicamente con i valori $0,1,0,-1$, quindi sopravvivono solo le potenze dispari, con segni alterni; per il coseno, analogamente, solo le potenze pari. Questo riflette il fatto che il seno è una funzione dispari e il coseno una funzione pari. Si ottengono così, per $x\to0$:
$$e^x=1+x+\frac{x^2}{2}+\frac{x^3}{6}+o(x^3)$$
$$\sin x=x-\frac{x^3}{6}+\frac{x^5}{120}+o(x^5) \qquad \cos x=1-\frac{x^2}{2}+\frac{x^4}{24}+o(x^4)$$
$$\ln(1+x)=x-\frac{x^2}{2}+\frac{x^3}{3}+o(x^3) \qquad \frac{1}{1-x}=1+x+x^2+x^3+o(x^3)$$
$$(1+x)^\alpha=1+\alpha x+\frac{\alpha(\alpha-1)}{2}x^2+o(x^2) \qquad \sqrt{1+x}=1+\frac{x}{2}-\frac{x^2}{8}+o(x^2)$$
$$\arctan x=x-\frac{x^3}{3}+o(x^3) \qquad \tan x=x+\frac{x^3}{3}+o(x^3)$$

Si noti che il primo termine di ciascuno sviluppo coincide con l'asintotico già visto: Taylor è un raffinamento dei limiti notevoli, che aggiunge i termini successivi.

Come i limiti notevoli, anche gli sviluppi restano validi sostituendo a $x$ una qualsiasi funzione che tende a 0. Sostituendo $x^2$ nello sviluppo dell'esponenziale si ottiene ad esempio $e^{x^2}=1+x^2+\frac{x^4}{2}+o(x^4)$; sostituendo $2x$ in quello del seno, $\sin(2x)=2x-\frac{(2x)^3}{6}+o(x^3)=2x-\frac{4}{3}x^3+o(x^3)$; e sostituendo $-\frac{x^2}{2}$ nell'esponenziale,
$$e^{-x^2/2}=1-\frac{x^2}{2}+\frac{1}{2}\left(\frac{x^2}{2}\right)^2+o(x^4)=1-\frac{x^2}{2}+\frac{x^4}{8}+o(x^4)$$

### Taylor nel calcolo dei limiti
La forza della formula di Taylor nel calcolo dei limiti sta nel fatto che trasforma funzioni complicate in polinomi, con cui i conti sono semplici. Il metodo consiste nel sostituire a ogni funzione il suo sviluppo, semplificare, e individuare il primo termine che non si cancella: è quello che determina il limite.

Il punto delicato è scegliere l'**ordine** a cui sviluppare. Bisogna spingersi abbastanza avanti da trovare un termine che sopravvive alle cancellazioni; di solito basta arrivare al grado del denominatore. Se dopo le semplificazioni rimane solo un o-piccolo, l'ordine scelto era insufficiente e bisogna aggiungere un termine.

Riprendiamo il limite che gli asintotici non permettevano di calcolare. Poiché il denominatore è $x^3$, sviluppiamo il seno al terzo ordine:
$$\lim_{x\to0}\frac{\sin x-x}{x^3}=\lim_{x\to0}\frac{x-\frac{x^3}{6}+o(x^3)-x}{x^3}=\lim_{x\to0}\left(-\frac{1}{6}+\frac{o(x^3)}{x^3}\right)=-\frac{1}{6}$$
Ora si vede chiaramente perché la sostituzione $\sin x\sim x$ dava un risultato sbagliato: il termine $x$ si cancella, e il limite dipende interamente dal termine $-\frac{x^3}{6}$, che quella sostituzione aveva trascurato.

Con lo stesso metodo,
$$\lim_{x\to0}\frac{e^x-1-x}{x^2}=\lim_{x\to0}\frac{\frac{x^2}{2}+o(x^2)}{x^2}=\frac{1}{2}$$
e, sviluppando al secondo ordine $\ln(1+x)=x-\frac{x^2}{2}+o(x^2)$ e $\sin x=x+o(x^2)$,
$$\lim_{x\to0}\frac{\ln(1+x)-\sin x}{x^2}=\lim_{x\to0}\frac{-\frac{x^2}{2}+o(x^2)}{x^2}=-\frac{1}{2}$$

Il vantaggio rispetto a de l'Hôpital diventa evidente quando le cancellazioni sono profonde. Nel limite
$$\lim_{x\to0}\frac{\cos x-e^{-x^2/2}}{x^4}$$
sia il coseno sia l'esponenziale valgono $1-\frac{x^2}{2}$ fino al secondo ordine, e la differenza emerge solo al quarto. Usando gli sviluppi trovati sopra,
$$\cos x-e^{-x^2/2}=\left(\frac{1}{24}-\frac{1}{8}\right)x^4+o(x^4)=-\frac{x^4}{12}+o(x^4)$$
e il limite vale $-\frac{1}{12}$. Con de l'Hôpital sarebbe stato necessario derivare quattro volte.

Gli sviluppi si usano anche per limiti all'infinito, riportandoli in 0 con la sostituzione $t=\frac{1}{x}$. Nel limite $\lim_{x\to+\infty}\left(x-x^2\ln\left(1+\frac{1}{x}\right)\right)$, con $t\to0^+$, si ottiene
$$\frac{1}{t}-\frac{1}{t^2}\left(t-\frac{t^2}{2}+\frac{t^3}{3}+o(t^3)\right)=\frac{1}{2}-\frac{t}{3}+o(t)\to\frac{1}{2}$$

In sintesi, i limiti notevoli e gli asintotici sono il metodo più rapido quando l'espressione è un prodotto o un quoziente; de l'Hôpital è comodo quando le derivate restano semplici; Taylor è lo strumento più generale, e diventa indispensabile quando nella somma i termini principali si cancellano.

---
# Studio di funzione

Lo studio di funzione mette insieme tutto ciò che abbiamo visto: a partire dall'espressione analitica di $f$, si ricavano le informazioni necessarie per tracciarne un grafico qualitativo. Ogni passaggio risponde a una domanda precisa sul grafico, e l'ordine in cui si procede riflette il fatto che ogni informazione si appoggia sulle precedenti: prima si stabilisce dove la funzione esiste, poi dove si trova rispetto agli assi, poi come si comporta ai bordi del dominio, e infine come cresce e come curva.

## Il dominio
La prima domanda è dove la funzione sia definita. Il **dominio** è l'insieme dei valori di $x$ per cui l'espressione ha senso, e si determina imponendo le condizioni di esistenza delle operazioni che vi compaiono. Un denominatore non può annullarsi; una radice di indice pari richiede un radicando non negativo; un logaritmo richiede un argomento strettamente positivo; l'arcoseno e l'arcocoseno sono definiti solo per argomenti compresi tra $-1$ e $1$; una potenza con esponente reale non intero richiede una base positiva. Le altre funzioni elementari, come i polinomi, l'esponenziale, il seno, il coseno e le radici di indice dispari, sono definite ovunque. Quando sono presenti più condizioni, devono valere tutte contemporaneamente.

Per la funzione $f(x)=\frac{\sqrt{x-2}}{x-5}$, ad esempio, la radice richiede $x\geq2$ e il denominatore $x\neq5$, quindi il dominio è $[2,5)\cup(5,+\infty)$. Per $f(x)=\ln(x^2-4)$ bisogna imporre $x^2-4>0$, che dà $x<-2$ oppure $x>2$.

## Simmetrie
Prima di procedere conviene chiedersi se la funzione presenta simmetrie, perché in tal caso basta studiarne metà. Una funzione è **pari** se $f(-x)=f(x)$, e allora il suo grafico è simmetrico rispetto all'asse delle ordinate: è il caso di $x^2$ e di $\cos x$. È **dispari** se $f(-x)=-f(x)$, e allora il grafico è simmetrico rispetto all'origine, come per $x^3$ e $\sin x$. Naturalmente la domanda ha senso solo se il dominio è simmetrico rispetto a 0.

Per $f(x)=\frac{x}{x^2+1}$ si ha $f(-x)=\frac{-x}{x^2+1}=-f(x)$: la funzione è dispari, ed è sufficiente studiarla per $x\geq0$, ottenendo il resto del grafico per simmetria rispetto all'origine.

## Intersezioni con gli assi e segno
Si cercano poi i punti in cui il grafico incontra gli assi: l'intersezione con l'asse $y$ si trova calcolando $f(0)$, se 0 appartiene al dominio, mentre le intersezioni con l'asse $x$ sono le soluzioni dell'equazione $f(x)=0$. Per $f(x)=x^2-4x+3$ il grafico incontra l'asse $y$ in $(0,3)$ e l'asse $x$ nei punti di ascissa 1 e 3.

Lo studio del segno, cioè la risoluzione della disequazione $f(x)>0$, dice in quali intervalli il grafico si trova sopra l'asse $x$ e in quali sotto. È un'informazione preziosa, perché delimita le regioni del piano in cui il grafico può trovarsi. Quando la funzione è un prodotto o un quoziente, si studia il segno di ciascun fattore e lo si combina con la regola dei segni. Per $f(x)=\frac{x-1}{x+2}$ il numeratore è positivo per $x>1$ e il denominatore per $x>-2$, e combinandoli si trova che $f$ è positiva per $x<-2$ e per $x>1$, negativa tra $-2$ e $1$:

```text
x            -∞      -2       1       +∞
x - 1            -        -    0   +
x + 2            -    0   +        +
f(x)             +    ∄   -    0   +
```

## Limiti agli estremi e asintoti
Il comportamento della funzione ai bordi del dominio si studia calcolando i limiti negli estremi: nei punti esclusi dal dominio, da destra e da sinistra, e a $\pm\infty$ se il dominio è illimitato. Questi limiti permettono di individuare gli **asintoti**, cioè le rette a cui il grafico si avvicina indefinitamente.

Se in un punto $x_0$ si ha $\lim_{x\to x_0^\pm}f(x)=\pm\infty$, la retta verticale $x=x_0$ è un **asintoto verticale**: avvicinandosi a $x_0$ il grafico sale o scende senza limite. La funzione $\frac{1}{x-2}$ tende a $+\infty$ per $x\to2^+$ e a $-\infty$ per $x\to2^-$, e ha quindi l'asintoto verticale $x=2$. Non tutti i punti esclusi dal dominio danno luogo a un asintoto: la funzione $\frac{x^2-1}{x-1}$ non è definita in 1, ma il suo limite in quel punto è finito, e il grafico presenta soltanto un "buco".

Se invece $\lim_{x\to\pm\infty}f(x)=\ell$ con $\ell$ finito, la retta $y=\ell$ è un **asintoto orizzontale**: allontanandosi verso destra o verso sinistra, il grafico si appiattisce su di essa. La funzione $\frac{2x+1}{x-3}$, ad esempio, tende a 2 per $x\to\pm\infty$ e ha l'asintoto orizzontale $y=2$.

Quando il limite all'infinito è infinito, il grafico può comunque avvicinarsi a una retta inclinata $y=mx+q$, detta **asintoto obliquo**. Per capire come determinarla, supponiamo che l'asintoto esista, cioè che $f(x)-(mx+q)\to0$. Dividendo per $x$ si ottiene $\frac{f(x)}{x}-m-\frac{q}{x}\to0$, cioè $\frac{f(x)}{x}\to m$; e da $f(x)-mx\to q$ si ricava l'intercetta. Si hanno quindi le formule
$$m=\lim_{x\to\pm\infty}\frac{f(x)}{x}\qquad q=\lim_{x\to\pm\infty}\big(f(x)-mx\big)$$
e l'asintoto obliquo esiste se e solo se entrambi i limiti sono finiti, con $m\neq0$. Per $f(x)=\frac{x^2+1}{x}$ si trova $m=\lim\frac{x^2+1}{x^2}=1$ e $q=\lim\left(\frac{x^2+1}{x}-x\right)=\lim\frac{1}{x}=0$, quindi l'asintoto è la bisettrice $y=x$. Dalle formule segue anche che, da uno stesso lato, una funzione non può avere contemporaneamente un asintoto orizzontale e uno obliquo. Nel caso delle funzioni razionali, l'asintoto obliquo si ha esattamente quando il grado del numeratore supera di uno quello del denominatore.

## Crescenza, massimi e minimi
Con la derivata prima si passa dalla descrizione "statica" del grafico al suo andamento. Per il teorema sulla monotonia, negli intervalli in cui $f'>0$ la funzione cresce, e in quelli in cui $f'<0$ decresce. Lo studio si riduce quindi allo studio del segno della derivata.

I punti in cui la derivata cambia segno sono i massimi e i minimi relativi: se $f'$ passa da positiva a negativa la funzione smette di crescere e comincia a decrescere, e si ha un massimo; nel caso opposto un minimo. Se invece la derivata si annulla senza cambiare segno, come per $x^3$ nell'origine, il punto non è né un massimo né un minimo, ma un flesso a tangente orizzontale. Oltre ai punti stazionari vanno esaminati i punti in cui la funzione non è derivabile, che possono anch'essi essere estremi, come l'origine per $|x|$.

Per $f(x)=x^3-3x$ la derivata $f'(x)=3(x-1)(x+1)$ ha il segno riassunto nella tabella

```text
x          -∞       -1        1       +∞
f'(x)           +    0    -    0   +
f(x)            ↗   max   ↘   min  ↗
```

e la funzione ha un massimo relativo in $(-1,2)$ e un minimo relativo in $(1,-2)$.

Diverso è il problema dei massimi e minimi **assoluti** su un intervallo, cioè dei valori più grande e più piccolo assunti dalla funzione su tutto l'intervallo. Il **teorema di Weierstrass** garantisce che una funzione continua su un intervallo chiuso e limitato $[a,b]$ ammette sempre massimo e minimo assoluti. Per il teorema di Fermat, se un estremo assoluto è assunto in un punto interno in cui $f$ è derivabile, quel punto è stazionario. I candidati sono quindi gli estremi dell'intervallo, i punti stazionari interni e i punti di non derivabilità: basta calcolare $f$ in ciascuno di essi e confrontare i valori. Per $x^3-3x$ sull'intervallo $[-2,3]$ si ha $f(-2)=-2$, $f(-1)=2$, $f(1)=-2$ e $f(3)=18$. Il massimo assoluto è 18, assunto nell'estremo $x=3$, e non in un punto stazionario; il minimo assoluto è $-2$, assunto sia in $-2$ sia in $1$. L'esempio mostra perché gli estremi dell'intervallo non vanno mai dimenticati.

## Concavità e flessi
La derivata seconda completa il quadro descrivendo la curvatura del grafico: dove $f''>0$ la funzione è convessa, dove $f''<0$ è concava, e i punti in cui la concavità cambia sono i flessi. Per $x^3-3x$ la derivata seconda $f''(x)=6x$ cambia segno nell'origine, che è quindi un punto di flesso: il grafico è concavo a sinistra e convesso a destra. Il segno della derivata seconda nei punti stazionari conferma inoltre che $-1$ è un massimo ($f''(-1)<0$) e $1$ un minimo ($f''(1)>0$).

## Rette tangenti
Molti esercizi chiedono di determinare rette tangenti al grafico con particolari proprietà, e si risolvono tutti a partire dall'equazione $y=f(x_0)+f'(x_0)(x-x_0)$: il problema è sempre trovare il punto di tangenza $x_0$.

Se il punto è assegnato, basta sostituire: la tangente a $\ln x$ in $x_0=1$ è $y=x-1$, poiché $f(1)=0$ e $f'(1)=1$. Se invece si chiede una tangente parallela a una retta data, si sfrutta il fatto che rette parallele hanno lo stesso coefficiente angolare, e si cerca $x_0$ risolvendo l'equazione $f'(x_0)=m$. Ad esempio, per trovare la tangente a $x^2$ parallela a $y=4x+1$ si risolve $2x_0=4$, si trova $x_0=2$ e la tangente $y=4x-4$. Se la tangente deve essere perpendicolare a una retta di coefficiente angolare $m$, si procede allo stesso modo con la pendenza $-\frac{1}{m}$, perché due rette sono perpendicolari quando il prodotto dei coefficienti angolari è $-1$. Le tangenti orizzontali, infine, corrispondono a $f'(x_0)=0$, cioè ai punti stazionari.

---
## Un esempio completo: $f(x)=\dfrac{x^2}{x-1}$
La funzione è definita per $x\neq1$. Non è né pari né dispari, perché $f(-x)=\frac{x^2}{-x-1}$ non coincide né con $f(x)$ né con $-f(x)$. Il grafico passa per l'origine, che è anche l'unico punto in cui incontra gli assi. Poiché il numeratore $x^2$ non è mai negativo, il segno di $f$ è quello del denominatore: la funzione è negativa per $x<1$ (tranne che in 0, dove si annulla) e positiva per $x>1$.

Vicino al punto escluso $x=1$ il numeratore tende a 1 e il denominatore a zero, positivo da destra e negativo da sinistra; quindi $f\to+\infty$ per $x\to1^+$ e $f\to-\infty$ per $x\to1^-$, e la retta $x=1$ è un asintoto verticale. All'infinito il numeratore ha grado maggiore, e la funzione tende a $\pm\infty$; poiché il grado supera di uno quello del denominatore, cerchiamo un asintoto obliquo. Si trova
$$m=\lim_{x\to\pm\infty}\frac{x^2}{x(x-1)}=1\qquad q=\lim_{x\to\pm\infty}\left(\frac{x^2}{x-1}-x\right)=\lim_{x\to\pm\infty}\frac{x}{x-1}=1$$
e l'asintoto obliquo è $y=x+1$, sia a $+\infty$ sia a $-\infty$.

La derivata prima è
$$f'(x)=\frac{2x(x-1)-x^2}{(x-1)^2}=\frac{x(x-2)}{(x-1)^2}$$
Il denominatore è sempre positivo, quindi il segno è quello di $x(x-2)$: la funzione cresce per $x<0$ e per $x>2$, decresce tra 0 e 1 e tra 1 e 2. Ha quindi un massimo relativo nell'origine e un minimo relativo in $x=2$, dove vale $f(2)=4$.

```text
x         -∞        0        1        2        +∞
f'(x)          +    0    -   ∄    -   0    +
f(x)           ↗   max   ↘   ∄    ↘  min   ↗
```

Per la derivata seconda conviene prima eseguire la divisione tra polinomi, che dà $f(x)=x+1+\frac{1}{x-1}$. Questa scrittura rende evidente anche l'asintoto obliquo, perché la differenza tra $f$ e la retta $x+1$ è $\frac{1}{x-1}$, che tende a zero. Si ottiene $f'(x)=1-\frac{1}{(x-1)^2}$ e
$$f''(x)=\frac{2}{(x-1)^3}$$
che è positiva per $x>1$ e negativa per $x<1$. La funzione è quindi concava a sinistra dell'asintoto e convessa a destra, e non ha flessi, perché il cambio di concavità avviene nel punto $x=1$, che non appartiene al dominio.

Il grafico è dunque formato da due rami separati dall'asintoto verticale. Il ramo di sinistra, tutto sotto l'asse $x$, sale da $-\infty$ seguendo l'asintoto obliquo, raggiunge il massimo nell'origine e ridiscende verso $-\infty$ avvicinandosi alla retta $x=1$. Il ramo di destra, tutto sopra l'asse, scende da $+\infty$ fino al minimo $(2,4)$ e poi risale, avvicinandosi di nuovo alla retta $y=x+1$.

## Un secondo esempio: $f(x)=\dfrac{\ln x}{x}$
Il logaritmo impone $x>0$, e questa condizione rende superflua quella sul denominatore: il dominio è $(0,+\infty)$, che non è simmetrico, quindi non ha senso cercare simmetrie. Il grafico non incontra l'asse $y$, e incontra l'asse $x$ solo dove $\ln x=0$, cioè in $x=1$. Poiché il denominatore è positivo, il segno è quello del logaritmo: la funzione è negativa tra 0 e 1, positiva per $x>1$.

Per $x\to0^+$ il numeratore tende a $-\infty$ e il denominatore a $0^+$: non si tratta di una forma indeterminata, e la funzione tende a $-\infty$. L'asse $y$ è quindi un asintoto verticale. Per $x\to+\infty$ si ha invece una forma $\frac{\infty}{\infty}$, ma il confronto tra infiniti (o il teorema di de l'Hôpital) mostra che la funzione tende a 0: l'asse $x$ è un asintoto orizzontale.

La derivata prima, calcolata con la regola del quoziente, è
$$f'(x)=\frac{\frac{1}{x}\cdot x-\ln x}{x^2}=\frac{1-\ln x}{x^2}$$
e il suo segno è quello di $1-\ln x$, positivo per $x<e$ e negativo per $x>e$. La funzione cresce quindi fino a $x=e$ e poi decresce: in $x=e$ ha un massimo, che è anche assoluto, di valore $f(e)=\frac{1}{e}$.

Derivando ancora si trova
$$f''(x)=\frac{-\frac{1}{x}\cdot x^2-(1-\ln x)\cdot2x}{x^4}=\frac{2\ln x-3}{x^3}$$
che si annulla per $\ln x=\frac{3}{2}$, cioè in $x=e^{3/2}\approx4{,}48$. La funzione è concava prima di questo punto e convessa dopo, e ha quindi un flesso in $x=e^{3/2}$, dove vale $\frac{3}{2e^{3/2}}\approx0{,}33$.

Il grafico parte da $-\infty$ lungo l'asse $y$, sale attraversando l'asse $x$ in $(1,0)$, raggiunge il massimo $\left(e,\frac{1}{e}\right)$ e poi decresce lentamente. Superato il flesso, cambia concavità e si avvicina all'asse $x$ dall'alto, senza mai raggiungerlo.
