---
title: "Algoritmi"
---

[Originale su Notion](https://app.notion.com/p/433479f394d48185a6dfd4dce16864bd)

# Ricorsione

---

> 📘 **Cos'è la Ricorsione**
>
> La ricorsione è una tecnica utilizzata negli algoritmi e nelle strutture Dati in cui si va a richiamare la funzione più volte fino ad arrivare ad un caso base.

Ecco un esempio basico dell'utilizzo della ricorsione, applicato al calcolo fattoriale:

$$
n! = \begin{cases}1 & se \ n=0 \\ n\cdot(n-1)! & se \ n>0\end{cases}
$$

> 💡 **Consiglio**
>
> In breve diciamo che per calcolare il Fattoriale di $n$ ci basta saperlo fare per $n-1$, arrivando al caso base e ricostruendo all'insù.

**LE DUE FASI DELLA RICORSIONE**

- *Fase di Suddivisione:* si suddivide il problema in tanti piccoli problemi che si fermano al caso base.
- *Fase di Ricombinazione:* si ricompongono i risultati della fase precedente per arrivare alla prima chiamata.

**STRUTTURE DATI DEFINITE RICORSIVAMENTE**

- Lista: un elemento iniziale $n$ seguito da una lista dello stesso tipo.

$$
Lista=\begin{cases} Lista\ vuota, & oppure \\ (Elemento, Lista) & \text{se contiene almeno un elemento} \end{cases}
$$

- Array: Un array di lunghezza $n$ può essere definito come un elemento $m$ seguito da un array di lunghezza $n-1$

$$
A_n=(m,\ A_{n-1})
$$

- Alberi: ogni nodo dell'albero può essere considerato come la radice di un nuovo albero.

$$
Albero=\begin{cases} \text{nodo vuoto}, & \text{(Albero nullo)} \\ \text{(valore, sottoalbero sinistro, sottoalbero destro)}, & \text{(albero non vuoto)} \end{cases}
$$

**STRUTTURA GENERALE DI UN PROGRAMMA RICORSIVO**

1. Caso base: la condizione che ferma l'algoritmo dall'andare all'infinito.
2. Passo Ricorsivo: sezione dove la funzione chiama sé stessa per suddividire il problema.
3. Combinazione: Unione di tutti i risultati per risolvere il macro-problema.

---

## Complessità computazionale

> ⚠️ **Limiti, non casi**
>
> $\Theta$, $O$ e $\Omega$ **non** indicano caso medio, peggiore e migliore: sono **limiti** (stretto, superiore, inferiore) alla crescita di una funzione.\
> Il "caso" (migliore/medio/peggiore) è una scelta indipendente: ad esempio il caso peggiore di Quicksort è $\Theta(n^2)$, il caso migliore è $\Theta(n\log n)$.

**NOTAZIONE $\theta(g(n))$ — limite asintotico stretto**\
L’insieme di tutte le funzioni che crescono alla stessa velocità di una funzione di riferimento $g(n)$, a meno di costanti.

$$
\theta(g(n))=\{f(n)|\exists c_1,c_2,n_0>0:c_1g(n)\leq f(n) \leq c_2g(n), \forall n> n_0\}
$$

![[Algoritmi/immagini/954734A9-43E8-4DF0-907F-482EC13CD238_1.gif]]

**NOTAZIONE $O(g(n))$ — limite asintotico superiore**\
Da un certo $n_0$ in poi, $f(n)$ non cresce più velocemente di $c\cdot g(n)$.

$$
O(g(n))=\{f(n)|\exists c>0, n_0>0:0\leq f(n)\leq cg(n), \forall n>n_0\}
$$

![[Algoritmi/immagini/22E37816-145B-4F0A-97C9-70ECA8760203.gif]]

**NOTAZIONE $\Omega(g(n))$ — limite asintotico inferiore**\
Da un certo $n_0$ in poi, $f(n)$ cresce almeno quanto $c\cdot g(n)$.

$$
\Omega(g(n))=\{f(n)|\exists c>0, n_0 >0:0\leq cg(n)\leq f(n), \forall n>n_0\}
$$

> 💡 **Relazione tra le tre**
>
> $$
> f(n)\in\Theta(g(n)) \iff f(n)\in O(g(n)) \text{ e } f(n)\in\Omega(g(n))
> $$

## Equazioni di ricorrenza

Un equazione di ricorrenza descrive la performance di un algoritmo con dimensione $n$:

$T(n)=\sum_{i=0}^{K}T(n_{i})+f(n) \text{ dove } T(n_{i})$ rappresenta il tempo necessario per risolvere il sotto problema i-esimo e f(n) rappresenta il tempo impiegato per la fase di divisione e ricomposizione.

> ℹ️ **Come si costruisce un equazione di ricorrenza**
>
> Fattoriale: ad ogni chiamata il problema riduce di 1 la sua dimensione, quindi
>
> $$
> T(n)=T(n-1)+O(1)
> $$
>
> Somma di un Array: se dividiamo l'array in due, allora avremo:
>
> $$
> T(n)=2T\left( \frac{n}{2} \right)+O(1)
> $$
>
> Merge Sort: Ogni livello di ricorsione prevede una divisione in due sottoarray, ma la fase di merge richiede tempo lineare:
>
> $$
> T(n)=2T\left( \frac{n}{2} \right)+O(n)=O(n\log n)
> $$

### Albero di ricorsione

Ricordiamo l'equazione generale di Ricorrenza: $T(n)=aT\left( \frac{n}{b} \right)+f(n)$

- La radice corrisponde al problema iniziale di dimensione $n$
- i nodi interni rappresentano le chiamate ricorsive generate a ciascun livello
- ogni nodo è etichettato con il costo del lavoro locale $f(n_{1})$ dove $n_{1}$ è la dimensione del sotto-problema.
- i figli di un nodo rappresentano le chiamate generate dal quel nodo.\
  Al livello $i$ ci sono $a^i$ nodi, ognuno con costo $f\left(\frac{n}{b^i}\right)$, e l'albero ha altezza $h=\log_b n$. Il costo totale è quindi:

$$
T(n)=\sum_{i=0}^{\log_b n - 1}a^{i}f\left( \frac{n}{b^{i}} \right)+\Theta\left(n^{\log_b a}\right)
$$

dove l'ultimo termine è il costo delle $a^{\log_b n}=n^{\log_b a}$ foglie.

![[Algoritmi/immagini/OIP.webp]]

### Metodo della sostituzione

> ⚠️ **metodo che all'esame viene richiesto per dimostrare il risultato**

Questo metodo consiste nel formulare un ipotesi sulla forma asintotica della soluzione e dimostrare che l'ipotesi è corretta con un ragionamento induttivo.\
**STEP DA SEGUIRE**

1. si formula un ipotesi del comportamento asintotico (ad esempio con l'albero di ricorsione o il teorema master)
2. si sostituisce l'ipotesi nell'equazione generale di ricorrenza
3. Se necessario si aggiusta l'ipotesi e si riparte da (1)

> 📝 **Esempio 1 - Ricerca Binaria**
>
> consideriamo l'equazione della ricerca binaria trovata prima: $T (n) = T \left( \frac{n}{2} \right) + 1$\
> L'intuizione (l'albero di ricorsione ha altezza $\log_2 n$ e costo 1 per livello) suggerisce una crescita logaritmica.\
> Supponiamo quindi $T(n) \leq c\log_{2} n$; sostituendo otteniamo:
>
> $$
> T(n) \leq c\log_{2} \frac{n}{2} + 1 = c(\log_{2} n - 1) + 1 = c\log_{2} n - c + 1
> $$
>
> Affinché valga $T(n) \leq c\log_{2} n$ è sufficiente che $-c + 1 \leq 0$, cioè $c \geq 1$. La nostra ipotesi è quindi coerente: $T (n) = O(\log n)$

### Teorema master

$T(n)=aT\left( \frac{n}{b} \right)+f(n)$ con $a\geq 1$, $b>1$

$a\to$ è il numero di sotto-problemi in cui viene suddiviso il problema\
$b\to$ è il fattore di cui viene ridotta la dimensione\
$f(n)\to$ è il lavoro fatto alla radice (divisione + ricombinazione)

Si confronta $f(n)$ con $n^{\log_{b}a}$, che è il costo delle foglie dell'albero di ricorsione.

#### CASO 1: $f(n)=O(n^{\log_b a-\varepsilon})$ per qualche $\varepsilon>0$

(le foglie dominano) $\to T(n)\in\Theta(n^{\log_b a})$

#### Caso 2: $f(n)=\Theta(n^{\log_b a})$

(ogni livello costa uguale) $\to T(n)\in\Theta(n^{\log_b a}\log n)$

#### CASO 3: $f(n)=\Omega(n^{\log_b a+\varepsilon})$ per qualche $\varepsilon>0$ e $af(\frac{n}{b})\leq cf(n)$ per qualche $c<1$

(la radice domina) $\to T(n)\in\Theta(f(n))$

> ⚠️ La differenza deve essere **polinomiale** (il fattore $n^\varepsilon$). Ad esempio $f(n)=n\log n$ contro $n^{\log_b a}=n$ non rientra nel caso 3.

**ESEMPI**\
**Ricerca Binaria** $T(n)=T\left( \frac{n}{2} \right)+1$

$$
a=1, b=2\to n^{\log_{2} 1}=n^0=1
$$

$f(n)=1=\Theta(n^0)\to$ CASO 2 $\to T(n)\in\Theta(\log n)$

**Merge Sort** $T(n)=2T\left( \frac{n}{2} \right)+n$

$$
a=2, b=2\to n^{\log_{2}2}=n^1
$$

$f(n)=n=\Theta(n^1)\to$ CASO 2 $\to T(n)\in\Theta(n\log n)$

**Algoritmo di Strassen** $T(n)=7T\left( \frac{n}{2} \right)+n^{2}$

$$
a=7, b=2\to n^{\log_{2} 7}\approx n^{2.81}
$$

$f(n)=n^{2}=O(n^{2.81-\varepsilon})\to$ CASO 1 $\to T(n)\in\Theta(n^{\log_{2} 7})$

**Generico** $T(n)=T\left( \frac{n}{2} \right)+n$

$$
a=1, b=2\to n^{\log_{2} 1}=n^{0}
$$

$f(n)=n=\Omega(n^{0+\varepsilon})$, regolarità: $1\cdot\frac{n}{2}\leq c\,n$ con $c=\frac{1}{2}<1$ $\to$ CASO 3 $\to T(n)\in \Theta(n)$

**Generico** $T(n)=2T\left( \frac{n}{4} \right)+n$

$$
a=2,b=4\to n^{\log_{4} 2}=n^{1/2}
$$

$f(n)=n=\Omega(n^{1/2+\varepsilon})$, regolarità: $2\cdot\frac{n}{4}=\frac{n}{2}\leq c\,n$ con $c=\frac{1}{2}<1$ $\to$ CASO 3 $\to T(n)\in\Theta(n)$

---

# Heap

## A cosa serve

L'heap serve a implementare in modo efficiente una **coda con priorità**: una struttura in cui ogni elemento ha una **chiave** (la sua priorità) e da cui vogliamo sempre poter prendere velocemente l'elemento con la chiave più piccola (o più grande).

Pensa al pronto soccorso: i pazienti non vengono serviti in ordine di arrivo, ma in base alla gravità. Chi arriva dopo ma è più grave passa avanti. L'heap è la struttura che permette di sapere sempre "chi è il prossimo" in $O(1)$ e di aggiungere o togliere pazienti in $O(\log n)$.

Un heap si può vedere in due modi, che sono la stessa cosa:

- come un **albero**, che è il modo più comodo per ragionare
- come un **array**, che è il modo in cui lo si implementa davvero

---

## Com'è fatto un Heap

**In parole semplici:** un heap è un albero binario "riempito per bene" in cui **ogni padre è più piccolo dei suoi figli** (nel min-heap). Non c'è altro ordine da rispettare.

Esempio di min-heap, che useremo in tutta la sezione:

```txt
          2
        /   \
       4     3
      / \   /
     8   5 6
```

Ogni padre è minore o uguale ai suoi figli: $2\leq4$, $2\leq3$, $4\leq8$, $4\leq5$, $3\leq6$.

### Le quattro proprietà

Un heap è un albero:

- **Binario:** ogni nodo ha al massimo due figli.
- **Posizionale:** si distingue il figlio sinistro dal destro.
- **Quasi completo:** tutti i livelli sono pieni (il livello $i$ ha $2^i$ nodi), **tranne l'ultimo**, che si riempie da sinistra a destra senza lasciare buchi. Nell'esempio l'ultimo livello ha 8, 5, 6 tutti attaccati a sinistra. Se il 6 fosse il figlio **destro** del 3, lasciando vuoto il posto a sinistra, non sarebbe più un heap.
- **Parzialmente ordinato:** l'unica regola sulle chiavi riguarda padre e figli. Nel min-heap

$$
key[padre]\leq key[figlio]
$$

Tra figlio sinistro e destro invece non c'è nessuna relazione: nell'esempio a sinistra c'è 4 e a destra 3. Questa è la differenza con un BST, dove sinistra \< padre \< destra.

Siccome l'albero è quasi completo, un heap con $n$ nodi ha altezza $\lfloor\log_2 n\rfloor$. Per questo tutte le operazioni che scendono o salgono lungo l'albero costano $O(\log n)$.

### Min-Heap e Max-Heap

- **Min-Heap:** ogni padre è $\leq$ dei figli, quindi la **radice è il minimo**.
- **Max-Heap:** ogni padre è $\geq$ dei figli, quindi la **radice è il massimo**.

Le due versioni funzionano allo stesso modo: basta invertire i confronti. Nella teoria usiamo il min-heap, nel codice il max-heap (che serve per l'Heapsort).

---

## Operazioni

### Minimo / Massimo

Il minimo di un min-heap (o il massimo di un max-heap) è sempre nella radice, quindi basta leggerla: $\Theta(1)$.

### Decrease Key

**In parole semplici:** abbasso la chiave di un nodo. Ora potrebbe essere più piccolo di suo padre, quindi lo faccio **risalire** scambiandolo con il padre finché non è al posto giusto.

Procedura (min-heap):

1. si aggiorna il valore del nodo
2. lo si confronta con il padre
3. se è più piccolo del padre, si scambiano
4. si ripete finché il padre è più piccolo o si arriva alla radice

Esempio: nel nostro heap porto l'8 a 3.

```txt
          2                  2                  2
        /   \              /   \              /   \
       4     3     →      4     3     →      3     3
      / \   /            / \   /            / \   /
     8   5 6            3   5 6            4   5 6
                     3 < 4: scambio      3 > 2: stop
```

Nel caso peggiore il nodo risale fino alla radice: $O(\log n)$.

### Inserimento

**In parole semplici:** metto il nuovo elemento nel primo posto libero in fondo (così l'albero resta quasi completo) e poi lo faccio risalire come nel Decrease Key.

Procedura (min-heap):

1. si aggiunge in fondo un nuovo nodo con chiave $\infty$, che non viola niente
2. si fa un Decrease Key da $\infty$ al valore vero
3. l'elemento risale fino alla sua posizione

Esempio: inserisco 1 nell'heap di partenza.

```txt
          2                  2                  1
        /   \              /   \              /   \
       4     3     →      4     1     →      4     2
      / \   / \          / \   / \          / \   / \
     8   5 6   1        8   5 6   3        8   5 6   3
   1 < 3: scambio     1 < 2: scambio       arrivato alla radice
```

Costo: $O(\log n)$.

### Heapify

**In parole semplici:** è l'operazione opposta del Decrease Key. Un nodo è **troppo grande** per la sua posizione, quindi lo faccio **scendere** scambiandolo ogni volta con il figlio più piccolo. Serve, ad esempio, quando si toglie la radice e al suo posto si mette l'ultimo elemento.

Si applica a un nodo $i$ supponendo che i suoi due sottoalberi siano già heap validi:

1. si confronta la chiave di $i$ con quelle del figlio sinistro $l$ e del figlio destro $r$
2. si trova il più piccolo tra $i$, $l$ e $r$
3. se il più piccolo non è $i$, si scambia $i$ con quel figlio
4. si richiama Heapify sulla posizione in cui è sceso il nodo

Esempio: la radice è diventata 9.

```txt
          9                  3                  3
        /   \              /   \              /   \
       4     3     →      4     9     →      4     6
      / \   /            / \   /            / \   /
     8   5 6            8   5 6            8   5 9
  min(9,4,3) = 3       min(9,6) = 6        9 è una foglia: stop
```

Si scambia con il figlio **più piccolo** perché diventerà il padre dell'altro, e deve essere minore di entrambi.\
Nel caso peggiore il nodo scende fino a una foglia: $O(\log n)$.

---

## Heap con Array

**In parole semplici:** si scrivono i nodi dell'albero nell'array **livello per livello, da sinistra a destra**. Siccome l'albero non ha buchi, non serve salvare puntatori: la posizione di figli e padre si calcola con una formula.

Il nostro heap diventa (radice all'indice 1):

```txt
indice:  1  2  3  4  5  6
valore:  2  4  3  8  5  6
```

Dato un nodo all'indice $i$:

- il figlio sinistro è all'indice $2i$
- il figlio destro è all'indice $2i+1$
- il padre è all'indice $\lfloor i/2\rfloor$

Esempio: il 4 è all'indice 2, quindi i suoi figli sono agli indici 4 e 5 (cioè 8 e 5) e suo padre all'indice 1 (cioè 2).

![[Algoritmi/immagini/image.png]]

Moltiplicare e dividere per 2 si può fare con gli shift, che sono più veloci:

- figlio sinistro: `i << 1`
- figlio destro: `(i << 1) + 1`
- padre: `i >> 1`

---

## Implementazione

> ⚠️ **Nel codice l'array parte da 0**
>
> Le formule cambiano: figlio sinistro $2i+1$, figlio destro $2i+2$, padre $\lfloor (i-1)/2\rfloor$.

### Left, Right, Parent

```c++
int left(int i){
	return (2*i) + 1;
}

int right(int i){
	return (2*i) + 2;
}

int parent(int i){
	return (i - 1) / 2;
}
```

### Heapify

Versione min-heap:

```c++
void min_heapify(int i){
	int l = left(i);
	int r = right(i);
	int min = i;

	if (l < size && array[l] < array[min]) min = l;
	if (r < size && array[r] < array[min]) min = r;

	if (min != i){
		int scambio = array[i];
		array[i] = array[min];
		array[min] = scambio;
		min_heapify(min);
	}
}
```

Versione max-heap (cambiano solo i confronti):

```c++
void max_heapify(int i){
	int l = left(i);
	int r = right(i);
	int max = i;

	if (l < size && array[l] > array[max]) max = l;
	if (r < size && array[r] > array[max]) max = r;

	if (max != i){
		int scambio = array[i];
		array[i] = array[max];
		array[max] = scambio;
		max_heapify(max);
	}
}
```

### Insert

Versione max-heap: il nuovo elemento va in fondo e risale finché è più grande del padre.

```c++
void insert(int k){
	array[size++] = k;
	int i = size - 1;
	int p = parent(i);

	while (i > 0 && array[p] < array[i]){
		int scambio = array[i];
		array[i] = array[p];
		array[p] = scambio;
		i = p;
		p = parent(i);
	}
}
```

### Build-Max-Heap

**In parole semplici:** trasforma un array qualsiasi in un heap. Si chiama Heapify su tutti i nodi che hanno figli, **partendo dal basso** e salendo verso la radice. Così, quando si arriva a un nodo, i suoi sottoalberi sono già heap validi (che è la condizione richiesta da Heapify).

```c++
void BuildMaxHeap(){
	for (int i = size/2 - 1; i >= 0; i--){
		max_heapify(i);
	}
}
```

Si parte da `size/2 - 1` perché è l'ultimo nodo che ha figli: tutti quelli dopo sono foglie, e una foglia da sola è già un heap.

Il costo è $O(n)$, non $O(n\log n)$ come verrebbe da pensare ($n$ chiamate da $O(\log n)$). Il motivo è che la maggior parte dei nodi sta in basso, dove Heapify scende di pochissimi livelli: metà dei nodi sono foglie (costo 0), un quarto scende di 1 livello, un ottavo di 2, e così via. Sommando:

$$
\sum_{h=0}^{\log n}\frac{n}{2^{h+1}}\cdot O(h)=O(n)
$$

---

## Heapsort

**In parole semplici:** costruisco un max-heap, così il massimo è nella radice. Lo sposto in fondo all'array, che è la sua posizione finale, e "dimentico" quell'ultima cella. Sistemo l'heap rimasto con Heapify e ripeto: ogni volta il massimo di quello che resta finisce in fondo.

Procedura:

1. Build-Max-Heap sull'array
2. si scambia la radice (il massimo) con l'ultimo elemento dell'heap
3. si riduce la dimensione dell'heap di 1, così l'elemento appena spostato non viene più toccato
4. si chiama Heapify sulla radice, perché il nuovo valore lì sopra è probabilmente troppo piccolo
5. si ripete dal punto 2 finché l'heap ha un solo elemento

```c++
void heapSort(){
	BuildMaxHeap();
	int n = size;
	for (int i = n - 1; i > 0; i--){
		int scambio = array[0];
		array[0] = array[i];
		array[i] = scambio;
		size--;          // l'ultimo elemento esce dall'heap
		max_heapify(0);
	}
	size = n;
}
```

![[Algoritmi/immagini/heapsort_heap_reduce.webp]]

**Complessità:** Build-Max-Heap costa $O(n)$, poi ci sono $n-1$ chiamate a Heapify da $O(\log n)$, quindi in totale $O(n\log n)$.\
L'ordinamento è **in loco** (non usa array di appoggio) ma **non stabile** (elementi uguali possono cambiare ordine relativo).

# Limite inferiore e Ordinamenti senza Confronti

## Albero di Decisione

Gli ordinamenti per confronti possono essere visti in modo astratto come degli alberi di decisione.

Un albero di decisione è un albero binario pieno che rappresenta i confronti fra elementi fatti in un particolare algoritmo preso in esame

### Esempio

Abbiamo un generico array $A=[a_1,a_2,a_3]$.

![[Algoritmi/immagini/Screenshot_2026-11-01_115014.png]]

### Teorema

Ogni algoritmo di ordinamento per Confronti richiede $\Omega(n\log n)$

#### Dimostrazione

Consideriamo un albero di decisione con:

- Elementi da ordinare $n$
- Altezza $h$
- Numero di foglie $l$

Ciascuna delle $n!$ permutazioni dell’input deve comparire in almeno una foglia (altrimenti l'algoritmo non saprebbe ordinare quell'input), si ha quindi $n! \leq l$.

Dal momento che un albero binario di altezza $h$ non ha più di $2^h$ foglie si ha:

$$
n!\leq l \leq 2^h
$$

da questo estraiamo $n! \leq 2^h \implies \log_{2} (n!)\leq h$

Resta da mostrare che $\log_2(n!)\in\Omega(n\log n)$. Basta osservare che almeno metà dei fattori di $n!$ sono $\geq \frac{n}{2}$:

$$
n!\geq\left(\frac{n}{2}\right)^{n/2}\implies \log_2(n!)\geq\frac{n}{2}\log_2\frac{n}{2}\in\Omega(n\log n)
$$

(oppure si usa l'approssimazione di Stirling $\log(n!)=\Theta(n\log n)$).

L'altezza $h$ è il numero di confronti nel caso peggiore, quindi ogni ordinamento per confronti richiede $\Omega(n \log n)$ confronti.

> Da questo capiamo che algoritmi come HeapSort e MergeSort, che costano $O(n\log n)$, sono asintoticamente ottimi tra gli ordinamenti per confronti.

## Counting Sort

Supponiamo che ogni elemento dell’array sia un intero tra $0$ e $k$.

Per usare questo Algoritmo abbiamo bisogno:

- $A$ un array in input di $n$ elementi interi che vanno da $0$ a $k$
- $C$ un array con $k+1$ celle (da $0$ a $k$): $C[j]$ conta quante volte il valore $j$ compare in $A$
- $B$ array di output

**FUNZIONAMENTO**

1. si contano le occorrenze di ogni valore in $C$
2. si fanno le somme cumulative: ora $C[j]$ = numero di elementi $\leq j$, cioè la posizione finale dell'ultimo $j$
3. si scorre $A$ **da destra a sinistra** e si mette ogni elemento in $B$ nella sua posizione

```c++
void countingSort(int* A, int* B, int n){

	int k = max(A, n);
	int* C = new int[k + 1];

	for (int i = 0; i <= k; i++){
		C[i] = 0;
	}

	for (int i = 0; i < n; i++){
		C[A[i]] += 1;
	}

	for (int i = 1; i <= k; i++){
		C[i] = C[i] + C[i - 1];
	}

	for (int i = n - 1; i >= 0; i--){
		B[C[A[i]] - 1] = A[i];
		C[A[i]] = C[A[i]] - 1;
	}

	delete[] C;
}
```

![[Algoritmi/immagini/0805A74E-9140-46AF-8223-8404816175EA.jpeg]]

> ℹ️ Complessità Computazionale $\Theta (n+k)$
>
> Se $k=O(n)$ l'ordinamento è **lineare**: non contraddice il limite $\Omega(n\log n)$ perché non fa confronti tra elementi.

> 💡 **Counting sort è stabile**
>
> Elementi con lo stesso valore restano nell'ordine in cui erano in $A$, perché l'ultimo ciclo scorre $A$ da destra a sinistra. Questa proprietà è ciò che fa funzionare il Radix Sort.

## Radix Sort

Dati $n$ numeri, ogni numero ha $h$ cifre, ogni cifra può avere fino a $k$ valori.

Si ordina **cifra per cifra, partendo dalla meno significativa**, usando ogni volta un ordinamento stabile (Counting Sort). Grazie alla stabilità, a parità della cifra corrente resta valido l'ordine dato dalle cifre meno significative già ordinate.

```c++
int scegliCifra(int numero, int digit){
    return (numero/(int)pow(10,digit))%10;
}
void countingSortConCifraSpecifica(int *A, int n, int cifra) {
    const int k = 9;
    int* B = new int[n];
    int* C = new int[k + 1];

    for(int j = 0; j <= k; j++)
        C[j] = 0;

    for(int j = 0; j < n; j++) {
        C[scegliCifra(A[j], cifra)] = C[scegliCifra(A[j], cifra)] + 1;
    }

    for(int j = 1; j <= k; j++)
        C[j] = C[j] + C[j-1];

    for(int j = n - 1; j >= 0; j--) {
        int d = scegliCifra(A[j], cifra);
        B[C[d] - 1] = A[j];
        C[d] = C[d] - 1;
    }
    for (int j = 0; j < n; j++) {
        A[j] = B[j];
    }
    delete[] B;
    delete[] C;
}
void radixSort(int* A, int len, int h){
    for(int i = 0; i < h; i++){
        countingSortConCifraSpecifica(A, len, i);
    }
}
```

> ℹ️ Complessità Computazionale $\Theta(h(n+k))$
>
> $h$ passate di Counting Sort, ognuna $\Theta(n+k)$. Con $h$ costante e $k=O(n)$ è lineare.

# Tabelle Hash

> 📘 **L'idea in una frase**
>
> Una tabella hash è un **array** in cui la posizione di un elemento non si cerca: **si calcola** a partire dalla sua chiave. Così inserire, cancellare e cercare costano (in media) $O(1)$.

> 📝 **Esempio che useremo in tutta la sezione**
>
> Vogliamo memorizzare gli studenti di un corso e ritrovarli velocemente **dalla matricola**.
>
> - **chiave** = la matricola (es. `482915`), cioè il dato con cui cerchiamo
> - **elemento** = lo studente (nome, cognome, voti…), cioè il dato che vogliamo ritrovare

## Il problema: il Dizionario

Un **dizionario** è una "scatola" di elementi in cui ognuno ha una **chiave** diversa, come una rubrica in cui cerchi una persona per nome.\
Le operazioni che vogliamo fare sono:

- **Inserire** un elemento (aggiungo uno studente)
- **Cancellare** un elemento (tolgo uno studente)
- **Cercare** un elemento data la chiave (dammi lo studente con matricola `482915`). È l'operazione più importante e ha due esiti:
  - *con successo:* la matricola c'è e restituisco lo studente
  - *senza successo:* la matricola non c'è

> ❓ **La domanda è: come lo implemento in modo che le tre operazioni siano velocissime?**
>
> Con un array normale la ricerca costa $O(n)$ (devo scorrerlo tutto), con un albero bilanciato $O(\log n)$. Vogliamo arrivare a $O(1)$.

---

## Tabelle ad Indirizzamento Diretto

**In parole semplici:** uso un array enorme con **una cella per ogni chiave possibile**, e metto ogni elemento nella cella che ha come indice la sua chiave.

> 📝 **Esempio**
>
> Le matricole vanno da `000000` a `999999`, quindi creo un array di $1.000.000$ di celle.\
> Lo studente con matricola `482915` va nella cella `T[482915]`. Per cercarlo vado direttamente lì: $O(1)$.

**In termini formali**

- $U$ (**universo**) = l'insieme di **tutte** le chiavi che potrebbero esistere → tutte le matricole possibili
- $K$ = l'insieme delle chiavi che **usiamo davvero** → le matricole dei 100 studenti iscritti
- La tabella $T$ ha $|U|$ celle e l'elemento con chiave $k$ sta in $T[k]$

```c++
Insert(T, x)
	T[x.key] = x;      // O(1)

Delete(T, x)
	T[x.key] = NULL;   // O(1)

Cerca(T, k)
	return T[k];       // O(1)
```

> ⚠️ **Dov'è il problema? La memoria**
>
> Per 100 studenti ho allocato $1.000.000$ di celle: il $99{,}99\%$ è vuoto.
>
> - se $|U|$ è molto più grande di $|K|$ → spreco enorme di memoria
> - se $U$ è infinito (es. se le chiavi sono nomi, cioè stringhe di qualsiasi lunghezza) → servirebbe memoria infinita
>
> Vorremmo la stessa velocità, ma con una tabella **grande quanto i dati che abbiamo davvero**.

---

## Funzione Hash

**In parole semplici:** invece di usare la chiave direttamente come indice, la passo a una funzione che la **"comprime"** in un numero piccolo, compreso tra $0$ e $m-1$. Quel numero è la cella in cui metto l'elemento.

> 📝 **Esempio**
>
> Uso una tabella di sole $m=10$ celle e come funzione "prendo l'ultima cifra della matricola":
>
> - matricola `482915` → $h(482915)=5$ → va nella cella 5
> - matricola `310072` → $h(310072)=2$ → va nella cella 2
>
> Per cercare uno studente ricalcolo $h$ della sua matricola e vado dritto in quella cella.

**In termini formali:** una funzione hash è

$$
h:U\to\{0,1,\dots,m-1\}
$$

cioè prende una chiave qualsiasi e restituisce un indice della tabella. L'elemento con chiave $k$ va in $T[h(k)]$.\
La tabella ora occupa $m$ celle (con $m$ scelto da noi, circa quanti sono i dati) invece di $|U|$.

![[Algoritmi/immagini/image_6.png]]

### Collisioni

**In parole semplici:** una collisione avviene quando **due chiavi diverse finiscono nella stessa cella**.

> 📝 **Esempio**
>
> Le matricole `482915` e `100005` finiscono entrambe nella cella 5. Dove metto il secondo studente?

Le collisioni **non si possono evitare**: le chiavi possibili sono molte più delle celle, quindi per forza qualche cella ne riceve più di una (*pigeonhole principle*: se metti 11 piccioni in 10 buchi, almeno un buco ne ha due).\
Quello che possiamo fare è **renderle rare** (con una buona funzione hash) e **gestirle** quando capitano (vedi più avanti).

**COME DEVE ESSERE UNA BUONA FUNZIONE HASH**

- **Deterministica:** la stessa chiave dà sempre la stessa cella, altrimenti non ritroveremmo più l'elemento
- **Veloce:** si calcola in $O(1)$
- **Uniforme:** sparpaglia le chiavi in modo equo tra tutte le celle, così le collisioni sono poche

---

## Come si costruisce una Funzione Hash

Vediamo due metodi. Le chiavi sono numeri interi (una stringa si può sempre trasformare in un numero).

### Metodo della Divisione

**In parole semplici:** la cella è il **resto** della divisione della chiave per $m$.

$$
h(k)=k \mod m
$$

> 📝 **Esempio**
>
> Con $m=12$: la chiave $100$ va nella cella $100\mod 12=4$ (perché $100=8\cdot12+4$).\
> Il resto è sempre tra $0$ e $11$, quindi è sempre una cella valida.

![[Algoritmi/immagini/image_7.png]]

> ⚠️ Non scegliere $m$ potenza di 2
>
> Il resto della divisione per $2^x$ sono semplicemente **gli ultimi $x$ bit** della chiave: il resto della chiave viene ignorato.\
> È come l'esempio "ultima cifra della matricola" di prima (che equivale a $m=10$): tutte le matricole che finiscono per 5 collidono, anche se sono diversissime.\
> Meglio scegliere $m$ **numero primo**, lontano dalle potenze di 2.

### Metodo della Moltiplicazione

**In parole semplici:** moltiplico la chiave per un numero con la virgola, tengo **solo la parte dopo la virgola** (un numero tra 0 e 1) e la "allargo" alla dimensione della tabella.

$$
h(k)=\lfloor m\,(k\cdot A \mod 1)\rfloor \qquad 0<A<1
$$

1. $k\cdot A$ → moltiplico la chiave per la costante $A$
2. $\mod 1$ → tengo solo la parte frazionaria (es. $61{,}8\to0{,}8$)
3. $\cdot\, m$ e arrotondo per difetto → ottengo una cella tra $0$ e $m-1$

> 📝 **Esempio**
>
> $k=100$, $A=0{,}618$, $m=10$
>
> 1. $100\cdot0{,}618=61{,}8$
> 2. parte frazionaria: $0{,}8$
> 3. $\lfloor10\cdot0{,}8\rfloor=8$ → cella 8

> 💡 **Vantaggio rispetto alla divisione**
>
> Qui il valore di $m$ non conta, quindi si può usare anche una potenza di 2. Un buon valore per $A$ è $\frac{\sqrt5-1}{2}\approx0{,}618$ (suggerito da Knuth).

---

## Gestione delle Collisioni

Abbiamo detto che le collisioni capitano comunque: ora vediamo **dove mettere l'elemento** quando la sua cella è già occupata. Ci sono due strategie.

### Hashing con Concatenazione

**In parole semplici:** ogni cella non contiene un solo elemento, ma una **lista** di tutti gli elementi finiti lì. Se due studenti collidono, li metto entrambi nella lista di quella cella.

> 📝 **Esempio**
>
> Cella 5 → \[`482915`\] → \[`100005`\] → NULL\
> Per cercare `100005` vado nella cella 5 e scorro la sua lista.\
> Una cella in cui non è finito nessuno contiene NULL.

```c++
Insert(T, x)
	List-Insert(T[h(x.key)], x);   // aggiungo in testa alla lista: O(1)

Delete(T, x)
	List-Delete(T[h(x.key)], x);
	// O(1) se la lista è doppiamente concatenata e ho già il puntatore x al nodo
	// (altrimenti devo prima cercarlo)

Cerca(T, k)
	return List-Search(T[h(k)], k);
	// costa quanto è lunga la lista di quella cella
```

> ⚠️ Caso peggiore: $\Theta(n)$
>
> Se la funzione hash è pessima e manda **tutti** gli $n$ elementi nella stessa cella, ho una sola lista lunga $n$ e la ricerca torna a costare $\Theta(n)$.

#### Fattore di carico

**In parole semplici:** quanto è **piena** la tabella, cioè quanti elementi ci sono **in media in ogni cella**.

$$
\alpha=\frac{n}{m}=\frac{\text{numero di elementi}}{\text{numero di celle}}
$$

> 📝 **Esempio**
>
> 100 studenti in una tabella di 50 celle → $\alpha=2$: ogni lista è lunga in media 2.

Se la funzione hash sparpaglia bene le chiavi (**hashing uniforme semplice**), cercare costa in media

$$
\Theta(1+\alpha)
$$

ovvero $1$ per calcolare la cella e $\alpha$ per scorrere la lista.

> 💡 **Il punto chiave**
>
> Se scelgo $m$ circa uguale a $n$, allora $\alpha$ è una costante e **tutte le operazioni costano in media $O(1)$**.

### Indirizzamento Aperto

**In parole semplici:** niente liste, ogni cella contiene **al massimo un elemento**. Se la cella è occupata, **provo un'altra cella**, e poi un'altra, finché non ne trovo una libera. È come cercare parcheggio: se il posto è preso, provi il successivo.

Quindi la tabella non può contenere più di $m$ elementi ($\alpha\leq1$).\
L'ordine in cui provo le celle si chiama **sequenza di ispezione**: $h(k,0)$ è il primo tentativo, $h(k,1)$ il secondo, e così via.\
Per **cercare** seguo la stessa sequenza: mi fermo se trovo la chiave (successo) o una cella vuota (insuccesso, perché se ci fosse stata l'avrei messa lì).

**TRE MODI PER SCEGLIERE LA PROSSIMA CELLA**

- **Ispezione lineare:** provo la cella successiva, poi quella dopo, ecc.
  $$
  h(k,i)=(h'(k)+i)\mod m
  $$

  *Difetto:* si formano lunghi "blocchi" di celle piene uno dopo l'altro e chi ci finisce dentro deve scorrerli tutti (*clustering primario*).
- **Ispezione quadratica:** salto sempre più lontano ($+1$, $+4$, $+9$, …).
  $$
  h(k,i)=(h'(k)+c_1i+c_2i^2)\mod m
  $$

  *Difetto:* più leggero, ma due chiavi che partono dalla stessa cella fanno sempre gli stessi salti (*clustering secondario*).
- **Doppio hashing:** anche la **lunghezza del salto** dipende dalla chiave, calcolata con una seconda funzione hash.
  $$
  h(k,i)=(h_1(k)+i\cdot h_2(k))\mod m
  $$

  È il metodo migliore: chiavi diverse fanno percorsi diversi.

> ⚠️ **Cancellazione: non si può svuotare la cella**
>
> Se svuoto una cella, una ricerca che passa di lì si ferma pensando "cella vuota → la chiave non c'è", anche se la chiave era più avanti nella sequenza.\
> Per questo la cella viene marcata **DELETED**: per l'inserimento è libera, per la ricerca va saltata.

> ℹ️ **Complessità**
>
> Con una buona funzione hash, una ricerca senza successo fa in media al massimo $\dfrac{1}{1-\alpha}$ tentativi.\
> Esempio: tabella piena al $50\%$ → 2 tentativi; piena al $90\%$ → 10 tentativi. Più è piena, più rallenta.

# Alberi Rosso-Neri

## Perché servono: gli alberi bilanciati

In un BST ricerca, inserimento e cancellazione costano $O(h)$, dove $h$ è l'altezza dell'albero. Il problema è che l'altezza dipende dall'ordine in cui inseriamo le chiavi.

Se inseriamo 1, 2, 3, 4 in quest'ordine, ogni nodo finisce a destra del precedente e l'albero diventa una lista:

```txt
1
 \
  2
   \
    3
     \
      4
```

Qui $h=n$, quindi cercare costa $O(n)$, come in una lista normale.

**In parole semplici:** un albero è **bilanciato** se rimane "basso e largo" qualunque sia l'ordine degli inserimenti, cioè se la sua altezza resta $O(\log n)$. Così tutte le operazioni costano $O(\log n)$.

![[Algoritmi/immagini/Screenshot_2026-11-11_alle_13.07.56.png]]

Gli alberi rosso-neri sono BST che si **ribilanciano da soli** a ogni inserimento e cancellazione. Non sono perfettamente bilanciati, ma garantiscono che, detto $h'$ il cammino radice-foglia più corto e $h''$ il più lungo,

$$
h''\leq 2h'
$$

cioè nessun cammino è più lungo del doppio di un altro. Questo basta per avere altezza $O(\log n)$.

---

## Come sono fatti

**In parole semplici:** è un normale BST in cui ogni nodo è colorato di rosso o di nero. I colori servono come "contrappesi": delle regole sui colori impediscono a un ramo di diventare troppo lungo rispetto agli altri.

### Le cinque proprietà

1. Ogni nodo è **rosso** o **nero**.
2. La **radice** è nera.
3. Le **foglie** sono nere. Le foglie qui sono i nodi NIL: i "posti vuoti" sotto i nodi che non hanno figli.
4. I figli di un nodo rosso sono neri, cioè **non ci sono mai due rossi di fila**.
5. Per ogni nodo, tutti i cammini che scendono da lui fino alle foglie hanno **lo stesso numero di nodi neri**.

![[Algoritmi/immagini/Screenshot_2026-11-11_alle_13.14.35.png]]

Le proprietà importanti sono la 4 e la 5, e insieme spiegano il bilanciamento:

- per la 5, tutti i cammini hanno lo stesso numero di neri
- per la 4, tra un nero e l'altro ci può essere al massimo un rosso

Quindi il cammino più corto è fatto di soli neri, mentre il più lungo alterna nero e rosso, ed è lungo al massimo il doppio.

Esempio, che useremo nella sezione (N = nero, R = rosso, le foglie NIL non sono disegnate):

```txt
            13(N)
           /     \
       8(R)       17(N)
      /    \          \
   1(N)    11(N)      25(R)
```

- La radice 13 è nera.
- I nodi rossi (8 e 25) hanno solo figli neri (1, 11 e i NIL): non ci sono due rossi di fila.
- Ogni cammino dalla radice a un NIL incontra 2 neri senza contare la radice. Ad esempio 13 → 8 → 1 → NIL incontra 1 e NIL, mentre 13 → 17 → NIL incontra 17 e NIL.

### Struttura di un nodo

Ogni nodo contiene:

- `color`: il colore del nodo
- `key`: il valore del nodo
- `left`: puntatore al figlio sinistro
- `right`: puntatore al figlio destro
- `p`: puntatore al padre

### La sentinella NIL

I NIL sono foglie nere a tutti gli effetti, quindi conviene trattarli come nodi veri (con un colore) invece che come semplici puntatori `NULL`. Per non creare un nodo per ogni posto vuoto:

1. si crea un nodo NIL ogni volta che serve
2. tutti i NIL vengono fatti puntare a **un unico nodo nero**, detto **sentinella**

Così si risparmia memoria e il codice può leggere il colore di un figlio senza controllare ogni volta se è `NULL`.

![[Algoritmi/immagini/Screenshot_2026-11-11_alle_13.34.53.png]]

---

## Altezza nera e altezza massima

**In parole semplici:** l'altezza nera di un nodo è il numero di nodi neri che incontri scendendo da lui fino a una foglia, senza contare il nodo stesso. Per la proprietà 5 è la stessa qualunque cammino scegli.

Si indica con $hb(x)$. L'altezza nera dell'albero è $hb(root)$.\
Nell'esempio: $hb(13)=2$, $hb(8)=2$, $hb(17)=1$.

**TEOREMA:** un albero rosso-nero con $n$ nodi interni (cioè senza contare i NIL) ha altezza

$$
h\leq 2\log_2(n+1)
$$

**DIMOSTRAZIONE**\
L'idea è: un albero con tanti neri per cammino deve avere tanti nodi, quindi con $n$ nodi i cammini non possono essere troppo lunghi.

*Lemma:* il sottoalbero di un nodo $x$ contiene almeno $2^{hb(x)}-1$ nodi interni.\
Si dimostra per induzione sull'altezza di $x$.

- *Caso base:* $x$ ha altezza 0, quindi è un NIL. Allora $hb(x)=0$ e il sottoalbero ha $2^0-1=0$ nodi interni. ✓
- *Passo induttivo:* ogni figlio di $x$ ha altezza nera $hb(x)$ se è rosso, oppure $hb(x)-1$ se è nero (perché il figlio stesso non si conta più). Quindi ha almeno $hb(x)-1$. Per ipotesi induttiva, ogni figlio ha almeno $2^{hb(x)-1}-1$ nodi interni. Contando i due figli e $x$:

$$
2\left(2^{hb(x)-1}-1\right)+1=2^{hb(x)}-1 \quad ✓
$$

*Conclusione:* per la proprietà 4, in ogni cammino dalla radice a una foglia almeno metà dei nodi sono neri, quindi $hb(root)\geq\frac{h}{2}$. Applicando il lemma alla radice:

$$
n\geq 2^{h/2}-1\implies \log_2(n+1)\geq\frac{h}{2}\implies h\leq 2\log_2(n+1)
$$

Quindi l'altezza è $O(\log n)$ e tutte le operazioni costano $O(\log n)$.

---

## Rotazioni

Inserimenti e cancellazioni possono violare le proprietà dei colori. Per sistemarle si usano due strumenti:

- le **ricolorazioni**: si cambia il colore di alcuni nodi
- le **rotazioni**: si cambia la forma dell'albero spostando dei puntatori

**In parole semplici:** una rotazione fa "salire" un figlio al posto del padre e fa "scendere" il padre, come una carrucola. L'albero cambia forma ma resta un BST valido, e costa $O(1)$ perché si spostano solo tre puntatori.

![[Algoritmi/immagini/Screenshot_2026-11-11_alle_13.49.56.png]]

### Rotazione a sinistra (su $x$)

Il figlio destro $y$ sale al posto di $x$:

- $y$ diventa la nuova radice del sottoalbero
- $x$ diventa il figlio sinistro di $y$
- il figlio sinistro di $y$ ($b$) diventa il figlio destro di $x$

```txt
      x                      y
     / \                    / \
    a   y        →         x   c
       / \                / \
      b   c              a   b
```

Il sottoalbero $b$ deve cambiare padre perché il posto a sinistra di $y$ ora è occupato da $x$. L'ordine resta corretto: $b$ era maggiore di $x$ e minore di $y$, e ora è a destra di $x$ e a sinistra di $y$.

### Rotazione a destra (su $y$)

È l'operazione opposta: il figlio sinistro $x$ sale al posto di $y$:

- $x$ diventa la nuova radice del sottoalbero
- $y$ diventa il figlio destro di $x$
- il figlio destro di $x$ ($b$) diventa il figlio sinistro di $y$

Il disegno è lo stesso letto da destra a sinistra.

![[Algoritmi/immagini/Screenshot_2026-11-11_alle_13.50.29.png]]

> ⚠️ **La rotazione non cambia i colori**
>
> Sposta solo i puntatori. Quando nei casi seguenti i colori cambiano, è un'operazione separata che va fatta in più.

---

## Inserimento

**In parole semplici:** si inserisce il nodo come in un normale BST e lo si colora di **rosso**. Poi si chiama una funzione di fix che sistema eventuali problemi.

Il nuovo nodo è rosso perché così non cambia il numero di neri su nessun cammino: la proprietà 5, la più difficile da sistemare, resta valida. Le uniche proprietà che possono saltare sono:

- la 2 (radice nera), se il nuovo nodo è la radice: basta colorarlo di nero
- la 4 (niente due rossi di fila), se il padre del nuovo nodo è rosso: serve il fix

### Il fix

Nomi usati: $z$ = nodo inserito, $P$ = padre, $G$ = nonno, $U$ = zio (l'altro figlio del nonno).

Il fix serve solo se $P$ è rosso. In quel caso $G$ è sicuramente nero, perché prima dell'inserimento non c'erano due rossi di fila. Cosa fare dipende dal colore dello **zio**.

Nei disegni $P$ è figlio sinistro di $G$. Se è figlio destro, i casi sono identici a specchio.

#### CASO 1: lo zio è rosso

Il nonno "passa" il suo nero ai due figli: $P$ e $U$ diventano neri, $G$ diventa rosso. I neri per cammino non cambiano, e $z$ non ha più un padre rosso.

```txt
          G(N)                         G(R)  ← il problema può essersi spostato qui
         /    \                       /    \
      P(R)    U(R)       →         P(N)    U(N)
      /                            /
   z(R)                         z(R)
```

Ora però $G$ è rosso e potrebbe avere un padre rosso: si **richiama il fix su $G$**.

![[Algoritmi/immagini/Screenshot_2026-11-17_alle_09.13.37.png]]

#### CASO 2: lo zio è nero e $z$ è "a zig-zag"

$z$ è figlio destro mentre $P$ è figlio sinistro (o viceversa): il cammino $G\to P\to z$ fa una curva.\
Si ruota $P$ (a sinistra) per raddrizzare il cammino. Ora il vecchio $P$ è sotto il vecchio $z$, sulla stessa linea: lo si chiama $z$ e si passa al CASO 3.

```txt
          G(N)                         G(N)
         /    \                       /    \
      P(R)    U(N)       →         z(R)    U(N)
         \                         /
         z(R)                   P(R)  ← diventa il nuovo z → CASO 3
```

![[Algoritmi/immagini/Screenshot_2026-11-17_alle_09.15.45.png]]

#### CASO 3: lo zio è nero e $z$ è "in linea"

$z$ e $P$ sono entrambi figli sinistri (o entrambi destri): il cammino $G\to P\to z$ è dritto.\
Si ruota $G$ (a destra) facendo salire $P$, poi si **scambiano i colori** di $P$ e $G$. Ora $P$ è nero e ha due figli rossi: non ci sono più due rossi di fila e i neri per cammino sono gli stessi. Il fix è finito.

```txt
            G(N)                       P(N)
           /    \                     /    \
        P(R)    U(N)       →       z(R)    G(R)
        /                                     \
     z(R)                                     U(N)
```

![[Algoritmi/immagini/Screenshot_2026-11-17_alle_09.17.11.png]]

Alla fine del fix si colora sempre la radice di **nero**, nel caso il CASO 1 l'abbia resa rossa.

**Costo:** il CASO 1 può ripetersi risalendo di due livelli alla volta, quindi al massimo $O(\log n)$ volte. I casi 2 e 3 fanno al massimo 2 rotazioni e chiudono il fix. In totale $O(\log n)$.

### Esempio

Inseriamo 20 nell'albero di esempio. Da BST va a sinistra del 25, ed è rosso:

```txt
            13(N)
           /     \
       8(R)       17(N)       G = 17
      /    \          \       P = 25 (rosso) → serve il fix
   1(N)    11(N)      25(R)   U = NIL (nero)
                      /
                   20(R)      z = 20
```

Lo zio è nero e il cammino 17 → 25 → 20 fa una curva (destra, poi sinistra): **CASO 2**. Si ruota 25 a destra:

```txt
     17(N)                     17(N)
         \                         \
         25(R)         →           20(R)
         /                            \
      20(R)                           25(R)  ← nuovo z
```

Ora il cammino 17 → 20 → 25 è dritto: **CASO 3**. Si ruota 17 a sinistra e si scambiano i colori di 17 e 20:

```txt
            13(N)
           /     \
       8(R)       20(N)
      /    \      /    \
   1(N)    11(N) 17(R)  25(R)
```

Tutte le proprietà sono di nuovo rispettate.

---

## Eliminazione

### Ripasso: eliminazione nei BST

1. **Il nodo è una foglia:** lo si elimina.
2. **Il nodo ha un figlio:** lo si elimina e il figlio prende il suo posto.
3. **Il nodo ha due figli:** si prende il suo successore (il nodo più a sinistra del sottoalbero destro), si copia la chiave del successore nel nodo, e si elimina il successore.

Il successore non ha figlio sinistro (altrimenti non sarebbe il più a sinistra), quindi il caso 3 si riduce sempre ai casi 1 o 2. Possiamo quindi supporre che il nodo $z$ da eliminare abbia **al massimo un figlio**.

### I casi

**In parole semplici:** eliminare un nodo **rosso** non crea problemi, perché non cambia i neri su nessun cammino. Eliminare un nodo **nero** invece toglie un nero dai cammini che ci passavano, e la proprietà 5 salta.

**CASO A: $z$ è una foglia rossa**\
Si elimina $z$. Nessun cammino perde neri, quindi non c'è altro da fare.

**CASO B: $z$ è nero con un solo figlio (che è per forza rosso)**\
Il figlio prende il posto di $z$ e diventa nero. Il nero perso con $z$ viene recuperato dal figlio, quindi va tutto bene.

**CASO C: $z$ è una foglia nera**\
Si elimina $z$ e il NIL che prende il suo posto diventa **doppio nero**.

Non esistono altri casi. Un nodo con un solo figlio deve essere nero e il figlio rosso: se il figlio fosse nero, dal suo lato ci sarebbe almeno un nero in più che dal lato del NIL, e la proprietà 5 non varrebbe. Per lo stesso motivo un nodo rosso non può avere un solo figlio.

### Cos'è il doppio nero

**In parole semplici:** quando eliminiamo una foglia nera, i cammini che passavano di lì hanno un nero in meno degli altri. Per ricordarci di questo "debito", segniamo il nodo che ha preso il suo posto come **doppio nero**: vale per due neri nel conteggio. Il compito del fix è spostare o ridistribuire questo nero in più finché il doppio nero non torna un nero normale.

### Delete-Fixup

Nomi usati: $z$ = il nodo doppio nero (NN nei disegni), $P$ = suo padre, $w$ = suo fratello.\
Il figlio **esterno** di $w$ è quello dalla parte opposta a $z$, quello **interno** è quello vicino a $z$.\
Nei disegni $z$ è figlio sinistro, quindi il figlio esterno di $w$ è il destro. Se $z$ è figlio destro, tutto è a specchio. Il colore di $P$ indicato con "?" può essere qualsiasi.

L'idea generale: se il fratello ha un rosso da "prestare", lo si usa per ricreare il nero mancante. Altrimenti si sposta il problema più in alto.

#### CASO 1: $w$ è nero e ha almeno un figlio rosso

**1A – il figlio esterno di $w$ è rosso**

1. si ruota $P$ facendo salire $w$
2. $w$ prende il colore che aveva $P$, e $P$ diventa nero
3. il figlio esterno rosso diventa nero
4. $z$ da doppio nero torna nero. Il fix è finito.

```txt
          P(?)                          w(?)
         /    \                        /    \
     z(NN)    w(N)          →       P(N)    e(N)
              /  \                  /  \
             i    e(R)           z(N)   i
```

Il lato di $z$ guadagna il nero di $P$, quindi il debito è pagato. L'altro lato non cambia numero di neri, perché $e$ diventa nero al posto di $w$.

![[Algoritmi/immagini/Screenshot_2026-11-17_alle_09.38.24.png]]

**1B – il figlio esterno di $w$ è nero, ma quello interno è rosso**

1. si ruota $w$ facendo salire il figlio interno
2. si scambiano i colori: il figlio interno diventa nero, $w$ diventa rosso
3. ora il nuovo fratello di $z$ ha un figlio esterno rosso: si applica il CASO 1A

```txt
          P(?)                          P(?)
         /    \                        /    \
     z(NN)    w(N)          →      z(NN)    i(N)
              /  \                             \
           i(R)   e(N)                         w(R)  ← figlio esterno rosso → 1A
                                                 \
                                                 e(N)
```

![[Algoritmi/immagini/Screenshot_2026-11-17_alle_09.41.08.png]]

#### CASO 2: $w$ è nero e ha entrambi i figli neri

Il fratello non ha rossi da prestare. Si toglie un nero da **entrambi** i lati e lo si passa al padre:

1. $z$ da doppio nero torna nero
2. $w$ diventa rosso
3. il padre riceve il nero in più:
   - se $P$ era rosso, diventa nero e il fix è finito
   - se $P$ era nero, diventa doppio nero e si **richiama il fix su $P$**

```txt
          P(?)                        P(? + un nero)
         /    \                      /    \
     z(NN)    w(N)          →     z(N)    w(R)
              /  \                        /  \
           (N)    (N)                  (N)    (N)
```

![[Algoritmi/immagini/Screenshot_2026-11-17_alle_09.44.21.png]]

#### CASO 3: $w$ è rosso

Allora $P$ e i figli di $w$ sono sicuramente neri. Lo scopo di questo caso è dare a $z$ un fratello nero, per ricadere nei casi 1 o 2:

1. si ruota $P$ facendo salire $w$
2. si scambiano i colori: $w$ diventa nero, $P$ diventa rosso
3. ora il fratello di $z$ è $a$, che è nero: si **richiama il fix su $z$**

```txt
          P(N)                          w(N)
         /    \                        /    \
     z(NN)    w(R)          →       P(R)    b(N)
              /  \                  /  \
           a(N)   b(N)          z(NN)   a(N)  ← nuovo fratello, nero
```

Visto che ora $P$ è rosso, se si ricade nel CASO 2 il fix finisce subito.

**Costo:** solo il CASO 2 può risalire l'albero, al massimo $O(\log n)$ volte. Gli altri casi fanno poche rotazioni e chiudono. In totale il Delete-Fixup costa $O(\log n)$ e fa al massimo 3 rotazioni.

# Programmazione Dinamica

La programmazione dinamica si occupa di trovare la soluzione migliore a dei problemi con molteplici soluzioni, con l’ausilio di una funzione di **bontà** (il valore da ottimizzare).

## Fibonacci

La sequenza di Fibonacci può essere definita così:

$$
F_n=\begin{cases}1 & \text{se } n\leq 2\\F_{n-1}+F_{n-2}& \text{se } n>2\end{cases}
$$

intuitivamente scriveremmo

```py
F(n):
	if n <= 2 then
		return 1;
	else
		return F(n-2)+F(n-1);
```

![[Algoritmi/immagini/Screenshot_2026-11-17_alle_09.52.13.png]]

> ⚠️ **Questa versione è esponenziale**
>
> $T(n)=T(n-1)+T(n-2)+O(1)\implies T(n)\in O(2^n)$ (più precisamente $\Theta(\varphi^n)$ con $\varphi\approx1.618$), perché gli stessi sottoproblemi vengono ricalcolati moltissime volte: nell'albero sopra $F(n-2)$ compare 2 volte, $F(n-3)$ 3 volte, e così via.

L'idea della programmazione dinamica è **risolvere ogni sottoproblema una sola volta** e salvarne il risultato. Ci sono due modi per farlo.

### Memoization (top-down)

Si tiene la versione ricorsiva, ma prima di calcolare si controlla se il risultato è già salvato in una tabella.

```py
M = [None] * (n + 1)

F(n):
	if M[n] != None then
		return M[n];
	if n <= 2 then
		M[n] = 1;
	else
		M[n] = F(n-1) + F(n-2);
	return M[n];
```

### Bottom-up (iterativa)

Si riempie la tabella partendo dai casi base e salendo fino a $n$.

```py
F(n):
	M = [0] * (n + 1)
	M[1] = M[2] = 1
	for i = 3 to n do
		M[i] = M[i-1] + M[i-2];
	return M[n];
```

> ℹ️ Entrambe costano $\Theta(n)$ in tempo e $\Theta(n)$ in spazio.
>
> Nella bottom-up servono solo gli ultimi due valori, quindi bastano due variabili e lo spazio scende a $O(1)$.

> 💡 **Quando si può usare la programmazione dinamica**
>
> - **Sottostruttura ottima:** la soluzione ottima del problema contiene le soluzioni ottime dei sottoproblemi.
> - **Sottoproblemi ripetuti:** gli stessi sottoproblemi compaiono più volte (altrimenti basta il divide et impera).

---

# Quantum Computer Programming

## Introduzione ai Concetti Quantistici

### Bit e Qubit

Un bit vale **$0$ oppure $1$**, ed è la classica rappresentazione dell’informazione.

Nella meccanica quantistica un Qubit è rappresentato come sovrapposizione delle sue basi ortonormali $|0\rangle$ e $|1\rangle$:

$$
|\psi\rangle=\alpha|0\rangle+\beta|1\rangle \qquad \alpha,\beta\in\mathbb{C},\ |\alpha|^2+|\beta|^2=1
$$

dove $|\alpha|^2$ e $|\beta|^2$ sono le probabilità di ottenere $0$ o $1$ quando si misura il qubit.

### Particle-Wave Dualism

De Broglie avanza l’ipotesi che la natura della materia e delle radiazioni non debba essere vista in relazione all’essere singolarmente un’onda o una particella, ma che debba essere vista come entrambe contemporaneamente.

### Quantum Superposition

La superposizione quantistica è un principio fondamentale della meccanica quantistica.\
Essa dice che due o più quantum states possono essere sommati e il quantum state risultante sarà valido.

![[Algoritmi/immagini/image_2.png]]

![[Algoritmi/immagini/image_3.png]]

### Quantum Entanglement

Il quantum entanglement è un fenomeno che accade quando un gruppo di particelle sono generate, interagiscono o sono vicine nello spazio in modo tale che il quantum state di ogni particella non si può descrivere indipendentemente da quello delle altre, anche quando sono separate da grandi distanze.

![[Algoritmi/immagini/image_4.png]]

---

## Computazione Quantistica

La brutta notizia è che non è possibile osservare lo stato in cui si trova un qubit.\
Tuttavia, possiamo misurarlo, ovvero eseguire un'operazione irreversibile che fa collassare il qubit in uno dei suoi stati base $|0\rangle$ o $|1\rangle$

![[Algoritmi/immagini/image_5.png]]
