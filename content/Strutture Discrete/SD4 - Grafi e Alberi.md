---
title: "SD4 - Grafi e Alberi"
---

*Importata dal vault Obsidian.*

Fonte: slide del prof. Cutello, `04_Parte4.pdf` (171 slide). Il numero tra parentesi, es. (s. 94), è la slide. Le figure sono ritagliate dalle slide e, dove indicato, dai compiti.

Parti: [[SD1 - Logica, Insiemi e Relazioni]] · [[SD2 - Teoria dei Numeri]] · [[SD3 - Combinatoria e Probabilità]] · **4. Grafi e Alberi**

Definizioni ed enunciati nei riquadri sono **con le parole del professore**. Da questa parte escono la **settima e l'ottava domanda**: spesso una è una definizione o una dimostrazione e l'altra un esercizio su un grafo in figura. Conteggi come spiegato in SD1: 38 compiti in 20 appelli.

| Argomento | Compiti (su 38) | Appelli (su 20) | Paragrafo |
|---|:---:|:---:|:---:|
| **Grafi planari** (in tutto) | **19** | 12 | 8 |
| – planari massimali | 8 | 7 | 8.4 |
| – Kuratowski e criteri di planarità | 6 | 6 | 8.1 – 8.2 |
| – formula di Eulero | 5 | 5 | 8.3 |
| **Connessione forte e componenti** | **13** | 12 | 4.2 |
| **Isomorfismo** | **10** | 9 | 2.5 |
| **Colorazione** (greedy, $\chi$, Brooks) | **10** | 10 | 9 · 11.3 |
| Euleriani, hamiltoniani, commesso viaggiatore | 8 | 6 | 6 · 7.3 |
| Esistenza di un ciclo (due teoremi) | 6 | 5 | 5.2 · 8.3 |
| Connesso e aciclico: $\lvert E\rvert=\lvert V\rvert-1$ | 5 | 5 | 8.3 |
| Grafi regolari e completi | 4 | 4 | 2.3 |
| Rappresentazioni (matrice, liste, grafo pesato) | 3 | 2 | 5 · 7.1 |
| $k$-connessione | 2 | 2 | 4.3 |
| Sottografo indotto · fattore di ramificazione · permutazioni casuali | 1 ciascuno | 1 | 2.4 · 10.2 · 11.7 |
| Strette di mano, potenze della matrice, cammini minimi, MFVS, NP | mai | – | 1.1 · 5.3 · 7.1 · 11 |

> ❗ **Le quattro dimostrazioni da sapere scrivere**
> 1. digrafo con tutti i gradi in uscita (o in ingresso) $>0$ $\implies$ ciclo (5.2) — 4 volte
> 2. connesso e aciclico $\implies |E|=|V|-1$ (8.3) — 3 volte
> 3. grado $\geq 2$ per ogni vertice $\implies$ ciclo (8.3) — 2 volte
> 4. formula di Eulero (8.3) — 2 volte

---
# 1. Introduzione

## 1.1 Il problema delle strette di mano
*(Mai uscito.)* Roberto e la moglie Giulia invitano altre 4 coppie; nessuno stringe la mano al proprio coniuge. Roberto chiede agli altri 9 quante mani hanno stretto e riceve **9 risposte diverse**. Quante persone hanno stretto la mano a Roberto? E a Giulia? Sono le stesse? (s. 5)

**Soluzione** (s. 7-12). Ognuno stringe al massimo 8 mani, quindi le risposte sono $0,1,\dots,8$. Chiamiamo ogni persona con la sua risposta.
- 8 ha stretto la mano a tutti tranne che al coniuge, e non a 0 $\implies (8,0)$ coppia.
- 7 non l'ha stretta a 0 e a 1 (che l'ha già stretta a 8) $\implies (7,1)$ coppia.
- Allo stesso modo $(6,2)$ e $(5,3)$ sono coppie. (Alla s. 11, dove si legge 6, si parla del 5.)
- Resta **4**, che è Giulia.

![[Strutture Discrete/immagini/SD4-slide012.png]]

A Roberto hanno stretto la mano 8, 7, 6, 5: **4** persone. A Giulia **4**, e sono **le stesse**.

## 1.2 I sette ponti di Königsberg
È possibile fare una passeggiata che attraversi ogni ponte una e una sola volta? Eulero (1736) rappresenta ogni **area** con un vertice e ogni **ponte** con un arco. La risposta è **no** (paragrafo 6.1). (s. 14-16)

![[Strutture Discrete/immagini/SD4-slide016.png]]

---
# 2. Definizioni di base

## 2.1 Grafo non orientato e orientato
> 📝 **Definizione: grafo semplice non orientato (s. 17)**
> Un grafo semplice non orientato, denotato con $G=(V,E)$, consiste di un insieme finito, non vuoto $V=\{1,2,\dots,m\}$ i cui elementi sono chiamati **vertici** o **nodi** del grafo, e di un insieme finito $E=\{e_1,e_2,\dots,e_n\}$, i cui elementi sono **sottoinsiemi di $V$ di cardinalità due**, ovvero $e_k=\{i,j\}$ con $i,j \in V$. Tali elementi sono detti **archi** del grafo.
>
> I due nodi che caratterizzano l'arco sono detti **estremi** dell'arco e si dicono **adiacenti**. Un arco che ha come estremo il nodo $i$ si dice **incidente** ad $i$. Un vertice che non è l'estremo di alcun arco si dice **isolato**.

> 📝 **Definizione: grafo semplice orientato, o digrafo (s. 18)**
> Come sopra, ma gli elementi di $E$ sono **coppie ordinate** di elementi di $V$, ovvero $e_k=(i,j)$ con $i,j \in V$. Gli archi del tipo $(i,i)$, orientati da un nodo verso se stesso, vengono detti **cappi**.

![[Strutture Discrete/immagini/SD4-slide019.png]]

$\{i,j\}=\{j,i\}$, mentre $(i,j) \neq (j,i)$. Le slide scrivono $(u,v)$ anche nei non orientati.

**Multigrafi** (s. 20): grafi, orientati e non, che hanno più di un arco che collega coppie di nodi (i sette ponti). Da qui in poi "grafo" = grafo semplice e senza cappi.

![[Strutture Discrete/immagini/SD4-slide021.png]]

## 2.2 Grado di un nodo
> 📝 **Definizione (s. 22)**
> Dato un grafo $G=(V,E)$ il **grado** di un nodo $v \in V$ è il numero di archi ad esso incidenti, ossia il numero di vertici ad esso adiacenti: $\ \delta(v)=|\{e \in E : v \in e\}|$.
>
> Se $G$ è un digrafo:
> - **grado in ingresso**, numero di archi orientati che "entrano" in $v$: $\ \delta^-(v)=|\{e \in E : e=(w,v) \text{ per qualche } w \in V\}|$
> - **grado in uscita**, numero di archi orientati che "escono" da $v$: $\ \delta^+(v)=|\{e \in E : e=(v,w) \text{ per qualche } w \in V\}|$

Nei grafi della figura del paragrafo 2.1 (s. 23-24): $\delta=2,3,2,3,3,1$, somma $14=2 \cdot 7$. Nel digrafo $\delta^-=0,2,3,2,0$ e $\delta^+=2,2,0,1,2$, entrambi di somma $7=|E|$.

> ❗ **Teorema delle strette di mano (Handshaking Theorem) (s. 25)**
> Sia $G=(V,E)$ un grafo non orientato, allora la somma dei gradi di ogni vertice è uguale al doppio del numero degli archi:
> $$
> \sum_{v \in V}\delta(v)=2|E|
> $$
> **Corollario.** Il numero dei vertici di grado dispari è un numero pari.

**Dimostrazione.** Ogni arco contribuisce al grado totale 2 volte, una per ognuno dei vertici su cui incide. ∎
*Corollario*: $2|E|$ è pari e la somma dei gradi pari è pari, quindi la somma dei gradi dispari è pari; ma una somma di dispari è pari solo se gli addendi sono in numero pari. ∎

## 2.3 Classi particolari di grafi
> ❓ **📝 All'esame: regolari e completi, 4 volte, 4 appelli**
> Numero di vertici o archi dalla formula $|V|=\frac{2|E|}r$: 4/12/24 B, 20/2/25 A, 3/2/26 A. Archi di $K_{10}$: 9/9/26.

> 📝 **Grafi regolari (s. 26)**
> Sia $G=(V,E)$ un grafo non orientato. Se i vertici del grafo hanno tutti lo stesso grado $r$ allora diciamo che $G$ è **regolare di grado $r$**. Dal Handshaking Theorem:
> 1. $|V|=\frac{2|E|}r$
> 2. se $r$ è dispari allora $|V|$ è pari

> 📝 **Grafi completi (s. 27)**
> Diciamo che $G$ è **completo** se ogni coppia di vertici è connessa da un arco. Se $|V|=n$ il numero di archi è $\binom n2$. Si denota con $K_n$, ed è regolare di grado $n-1$.

![[Strutture Discrete/immagini/SD4-slide027.png]]

**Esempi d'esame**
- *4/12/24 B*, regolare di grado 5 con 30 archi: $|V|=\frac{2 \cdot 30}5=\mathbf{12}$.
- *20/2/25 A*, regolare di grado 5 con 10 vertici: $10=\frac{2|E|}5 \implies |E|=\mathbf{25}$.
- *3/2/26 A*, regolare di grado 3 con 8 vertici: $8=\frac{2|E|}3 \implies |E|=\mathbf{12}$.
- *9/9/26*, completo con 10 vertici: $\binom{10}2=\mathbf{45}$.

> 📝 **Torneo e digrafo completo (s. 28-29)**
> - Sia $G$ un grafo completo. Il grafo orientato ottenuto assegnando **uno** dei due possibili versi ad ogni arco di $G$ si dice **torneo** (l'arco va dal vincitore al perdente).
> - Un digrafo è **completo** se ogni coppia ordinata di vertici è connessa da un arco, ovvero per ogni $i,j \in V$ ($i \neq j$) abbiamo $(i,j) \in E$ e $(j,i) \in E$. Ha $n(n-1)$ archi.

![[Strutture Discrete/immagini/SD4-slide028.png]] ![[Strutture Discrete/immagini/SD4-slide029.png]]

> 📝 **Grafi bipartiti (s. 30-31)**
> Diciamo che $G$ è **bipartito** se possiamo partizionare l'insieme dei vertici in 2 insiemi, $V_1$ e $V_2$, in maniera tale che tutti gli archi di $G$ hanno come estremi un vertice in $V_1$ e l'altro vertice in $V_2$.
>
> È **bipartito completo** se esiste un arco per ogni coppia di vertici $v \in V_1$ e $u \in V_2$. Si indica con $K_{n,m}$, dove $n=|V_1|$ e $m=|V_2|$. (Archi: $n \cdot m$.)

![[Strutture Discrete/immagini/SD4-slide030.png]] ![[Strutture Discrete/immagini/SD4-slide031.png]]

## 2.4 Sottografi
> 📝 **Sottografo (s. 32-33)**
> Sia $G=(V,E)$ un grafo (digrafo). Diciamo che $G'=(V',E')$ è un **sottografo** di $G$ se $V' \subseteq V$, $E' \subseteq E$ ed inoltre per ogni arco $(u,v) \in E'$ i suoi estremi $u,v$ appartengono entrambi a $V'$.

![[Strutture Discrete/immagini/SD4-slide032.png]]

> 📝 **Sottografo indotto (s. 34)**
> Sia $V' \subseteq V$. Il **sottografo indotto** da $V'$ è il sottografo $G'=(V',E')$ ottenuto eliminando da $G$ tutti i vertici non appartenenti a $V'$ e tutti gli archi incidenti ad almeno uno dei vertici eliminati.

![[Strutture Discrete/immagini/SD4-slide034.png]]

Nel sottografo indotto si scelgono solo i vertici: gli archi tra quelli rimasti si tengono **tutti**.

**Esempio (19/2/21).** Grafo con 16 archi, si eliminano i vertici 2 e 3, di grado 5 e 4 e adiacenti tra loro. Archi eliminati $5+4-1=8$ (l'arco comune si conta una volta sola): ne restano $16-8=\mathbf 8$.

## 2.5 Isomorfismi
Due grafi sono "uguali" se cambia solo il nome dei vertici.

> ❓ **📝 All'esame: 10 volte, 9 appelli**
> - **definizione formale**: 29/6/22 A, 27/3/24 C, 4/12/24 A, 3/2/26 C, 29/4/26
> - **dimostrare che due grafi in figura sono isomorfi**: 29/6/22 A, 31/1/25 C, 16/4/25, 4/7/25 B, 29/4/26 (a crocette 19/2/21)
> - stesso numero di archi e vertici $\implies$ isomorfi? **Falso**: 3/2/26 A

> 📝 **Definizione: isomorfismo tra grafi (s. 35)**
> Due grafi, sia entrambi orientati che entrambi non orientati, $G_1=(V_1,E_1)$ e $G_2=(V_2,E_2)$ si dicono **isomorfi** se esiste una applicazione biunivoca $f$ dall'insieme dei vertici $V_1$ nell'insieme dei vertici $V_2$ tale che $(f(u),f(v))$ è un arco di $E_2$ se e solo se $(u,v)$ è un arco di $E_1$. La biiezione $f$ è detta **isomorfismo**.

**Esempio** (s. 36). $E_1=\{(a,b),(a,d),(b,c),(b,d),(c,d)\}$, $E_2=\{(t,u),(t,v),(u,v),(u,w),(v,w)\}$, $f(a)=t$, $f(b)=v$, $f(c)=w$, $f(d)=u$:

| Arco di $G_1$ | $(a,b)$ | $(a,d)$ | $(b,c)$ | $(b,d)$ | $(c,d)$ |
|---|:---:|:---:|:---:|:---:|:---:|
| Immagine | $(t,v)$ | $(t,u)$ | $(v,w)$ | $(v,u)$ | $(w,u)$ |

![[Strutture Discrete/immagini/SD4-slide036.png]]

**Conseguenze** (s. 37). Se $G_1$ e $G_2$ sono isomorfi:
- $|V_1|=|V_2|$ e $|E_1|=|E_2|$;
- $f(u)=v \implies \delta(u)=\delta(v)$ (nei digrafi $\delta^+(u)=\delta^+(v)$ e $\delta^-(u)=\delta^-(v)$);
- dato un sottografo del primo, esiste un sottografo del secondo a cui è isomorfo.

Sono condizioni **necessarie, non sufficienti**.

**Come si risponde**
- *Sono isomorfi*: si scrive $f$ e si controlla che ogni arco vada in un arco.
- *Non lo sono*: si trova una proprietà che uno ha e l'altro no (gradi, un triangolo, la connessione).

**Non isomorfi** (s. 38-39)

![[Strutture Discrete/immagini/SD4-slide038.png]]
![[Strutture Discrete/immagini/SD4-slide039.png]]

- Prima figura: in $G_1$ $\delta(c)=1$, in $G_2$ tutti i gradi sono $\geq 2$. Oppure: $G_1$ senza $c$ è $K_4$, e $G_2$ non contiene $K_4$.
- Seconda figura: in $G_1$ $\delta^+(2)=2$, in $G_2$ nessun vertice ha grado in uscita 2.

**Esempio (4/7/25 B).** Dimostrare che i due grafi sono isomorfi.

![[Strutture Discrete/immagini/SDesame-4lug25B.png]]

Sono entrambi cicli semplici: $1-2-3-4-5-1$ e $1-4-2-5-3-1$. Quindi $f(1)=1$, $f(2)=4$, $f(3)=2$, $f(4)=5$, $f(5)=3$:
$$
(1,2) \to (1,4),\ (2,3) \to (4,2),\ (3,4) \to (2,5),\ (4,5) \to (5,3),\ (5,1) \to (3,1)
$$

**Altri due cicli di 5 vertici**, stesso metodo:
- *29/6/22 A*: $e_1-e_2-e_3-e_4-e_5-e_1$ e $c_1-c_3-c_5-c_2-c_4-c_1$: $f(e_1)=c_1$, $f(e_2)=c_3$, $f(e_3)=c_5$, $f(e_4)=c_2$, $f(e_5)=c_4$. (La soluzione ufficiale ha un refuso nell'ultimo valore.)
- *31/1/25 C*: $0-1-2-3-4-0$ e $a-c-e-b-d-a$: $f(0)=a$, $f(1)=c$, $f(2)=e$, $f(3)=b$, $f(4)=d$.

**Esempio (16/4/25).** Se i due grafi sono entrambi $K_4$, **una qualunque** biiezione è un isomorfismo, perché tutte le coppie sono archi.

**Esempio (3/2/26 A): stesso numero di archi e di vertici $\implies$ isomorfi? Falso.** Controesempio: $G_1$ con $V=\{a,b,c,d\}$ e archi $(a,b),(b,c),(c,d)$; $G_2$ con $V=\{a',b',c',d'\}$ e archi $(a',b'),(b',c'),(c',a')$. Entrambi 4 vertici e 3 archi, ma $\delta(d')=0$ e in $G_1$ tutti i gradi sono $>0$.

## 2.6 Omeomorfismi
Due grafi sono omeomorfi se hanno la stessa forma, a meno di "puntini" aggiunti sugli archi. Serve per il teorema di Kuratowski.

> 📝 **Definizione: suddivisione di un arco (s. 40-41)**
> Sia $G=(V,E)$ un grafo non orientato e sia $e=(u,v)$ un arco di $G$. Una **suddivisione** dell'arco $e=(u,v)$ è ottenuta introducendo un nuovo vertice $w$ e sostituendo in $G$ l'arco $(u,v)$ con gli archi $e_1=(u,w)$ e $e_2=(w,v)$. (Se $G$ è orientato, con gli archi orientati $(u,w)$ e $(w,v)$.)

![[Strutture Discrete/immagini/SD4-slide040.png]]

> 📝 **Definizione: omeomorfismo tra grafi (s. 42-43)**
> Due grafi non orientati (orientati) $G_1$ e $G_2$ si dicono **omeomorfi** se attraverso una serie di suddivisioni di archi (orientati) di $G_1$ e $G_2$ si possono ottenere due grafi $G_1'$ e $G_2'$ che sono isomorfi.

![[Strutture Discrete/immagini/SD4-slide042.png]] ![[Strutture Discrete/immagini/SD4-slide043.png]]

Isomorfi $\implies$ omeomorfi (zero suddivisioni), non viceversa: tutti i cicli sono omeomorfi tra loro.

---
# 3. Percorsi, cammini e cicli

## 3.1 Definizioni
> 📝 **Definizioni (s. 44-48)**
> - Un **percorso** (diretto) in un grafo (digrafo) $G=(V,E)$ è una sequenza di nodi $v_1,\dots,v_k$ adiacenti, ossia tali che per ogni $1 \leq i<k$ $(v_i,v_{i+1})$ è un arco del grafo. $v_1$ è detto nodo **origine** e $v_k$ nodo **destinazione**; i nodi $v_i$ con $1<i<k$ sono detti **intermedi**. La **lunghezza** di un percorso è il numero di archi che lo compongono, quindi $k-1$.
> - Un percorso viene detto **cammino** se tutti i nodi sono diversi.
> - Un **circuito** (loop) è un percorso chiuso, ovvero un percorso $v_1,\dots,v_k$ tale che $v_1=v_k$.
> - Un **ciclo** è un cammino chiuso, ovvero un cammino $v_1,\dots,v_k$ tale che $v_1=v_k$ e dove, per definizione di cammino, tutti i vertici sono diversi.

(Nel ciclo si intende: $v_1,\dots,v_{k-1}$ tutti diversi e $v_k=v_1$.) Il numero minimo di vertici per formare un ciclo è **3** se il grafo è non orientato, **2** se è orientato.

| | Chiuso? ($v_1=v_k$) | Nodi ripetuti? |
|---|:---:|---|
| **Percorso** | non per forza | ammessi |
| **Cammino** | no | tutti i nodi **diversi** |
| **Circuito** | **sì** | ammessi |
| **Ciclo** | **sì** | tutti diversi, tranne il primo uguale all'ultimo |

Percorsi: $1,6,5,4,7,1,2$; diretto $1,2,4,2,3$ (s. 44-45)
![[Strutture Discrete/immagini/SD4-slide044.png]]
![[Strutture Discrete/immagini/SD4-slide045.png]]

Cammini: $1,6,5,4,7$; diretto $5,4,2,3$ (s. 46)
![[Strutture Discrete/immagini/SD4-slide046.png]]

Circuiti: $1,7,6,5,3,4,5,3,2,1$; diretto $1,2,5,4,2,3,1$ (s. 47)
![[Strutture Discrete/immagini/SD4-slide047.png]]

Cicli: $3,4,5,3$; diretto $1,3,1$ (s. 48)
![[Strutture Discrete/immagini/SD4-slide048.png]]

**Riepilogo** (s. 49): $(1,3,4,5)$ cammino di lunghezza 3; $(1,3,5,4,1)$ ciclo di lunghezza 4; $(1,2,3,5,4,3,2)$ percorso di lunghezza 6; $(1,2,3,5,4,3,2,1)$ circuito di lunghezza 7.

![[Strutture Discrete/immagini/SD4-slide049.png]]

## 3.2 Da percorso a cammino
> ❗ **Proprietà (s. 50)**
> - Dato un percorso da un nodo $v$ ad un nodo $w$ possiamo costruire un cammino da $v$ a $w$.
> - Dato un circuito possiamo costruire un ciclo.

**Dimostrazione.** Se nel percorso non abbiamo ripetizione di nodi, abbiamo già un cammino. Altrimenti per ogni sottosequenza di nodi del tipo $v_i,v_{i+1},\dots,v_j=v_i$ possiamo eliminare i nodi intermedi, e così facendo eliminare tutte le ripetizioni. ∎

(Nei grafi **non orientati** la seconda richiede che il circuito non ripeta archi: $1,2,1$ è un circuito ma non contiene cicli.) Es. (s. 51): da $1,7,6,5,3,4,5,3,2,1$ il ciclo $1,7,6,5,3,2,1$; dal circuito diretto $1,2,5,4,2,3,1$ il ciclo $1,2,3,1$.

> 📝 **Definizione: grafo aciclico (s. 52)**
> Un grafo (digrafo) $G=(V,E)$ si dice **aciclico** se non possiede cicli.

![[Strutture Discrete/immagini/SD4-slide052.png]]

---
# 4. Connessione

## 4.1 Grafi non orientati
> 📝 **Definizioni (s. 53, 55)**
> - Dato un grafo $G=(V,E)$, diciamo che due vertici $u,v$ sono **connessi** se esiste un cammino da $u$ a $v$. La connessione tra vertici è una relazione di equivalenza.
> - Sia $V=V_1 \cup V_2 \cup \dots \cup V_k$ la partizione indotta dalla relazione di connessione tra i vertici, e sia $G_i=(V_i,E_i)$ il sottografo indotto da $V_i$. Tali sottografi si chiamano **componenti connesse** di $G$.
> - Un grafo si dice **connesso** se ha una sola componente connessa, cioè se dati comunque due vertici in $V$, i due vertici sono connessi.

![[Strutture Discrete/immagini/SD4-slide054.png]]

**È di equivalenza.** *Riflessiva*: cammino di lunghezza 0. *Simmetrica*: gli archi non hanno verso, il cammino si percorre al contrario. *Transitiva*: cammino da $u$ a $v$ seguito da cammino da $v$ a $w$ = percorso da $u$ a $w$, da cui un cammino (3.2). ∎

## 4.2 Grafi orientati
Nei digrafi poter andare da $u$ a $v$ non garantisce il ritorno: serve la connessione **forte**.

> ❓ **📝 All'esame: 13 volte, 12 appelli — l'argomento singolo più chiesto**
> - **definizione** di grafo (o componente) fortemente connesso: 29/6/22 B, 4/12/24 B (con la debole), 19/6/25 C, 3/2/26 D, 29/4/26, 29/9/26
> - **trovare le componenti** in figura: 17/2/21, 29/6/22 B, 9/9/26; *è fortemente connesso?* 4/12/24 A
> - **aggiungere il numero minimo di archi** per renderlo tale: 20/2/24 B, 31/1/25 B, 4/7/25 C, 24/2/26 A

> 📝 **Definizioni (s. 55-59)**
> - Un digrafo $G=(V,E)$ si dice **debolmente connesso** se il grafo non orientato ottenuto eliminando da $G$ l'orientamento degli archi (detto anche **grafo sottostante**) è connesso.
> - Dato un grafo orientato $G=(V,E)$, diciamo che due vertici $u,v$ sono **fortemente connessi** se esiste sia un cammino da $u$ a $v$ che un cammino da $v$ ad $u$. La connessione forte tra vertici è una relazione di equivalenza.
> - Sia $V=V_1 \cup \dots \cup V_k$ la partizione indotta dalla relazione di connessione forte tra i vertici. I sottografi indotti dai $V_i$ si chiamano **componenti fortemente connesse** di $G$.
> - Un grafo orientato si dice **fortemente connesso** se ha una sola componente fortemente connessa, cioè se per ogni coppia di vertici $u,v$ esiste un cammino da $u$ a $v$ ed un cammino da $v$ ad $u$.

![[Strutture Discrete/immagini/SD4-slide056.png]]

**Esempio** (s. 58-59). $1-5-4-2-1$ e $3-7-6-3$ sono cicli; da 2 si va a 3 ma da 3 non si torna a 2. Componenti: $\{1,2,4,5\}$ e $\{3,6,7\}$. Aggiungendo $(7,2)$ il grafo diventa fortemente connesso.

![[Strutture Discrete/immagini/SD4-slide058.png]] ![[Strutture Discrete/immagini/SD4-slide059.png]]

**Come trovare le componenti**
1. I vertici di uno stesso ciclo stanno nella stessa componente.
2. Due cicli con un vertice in comune si uniscono.
3. Un vertice che non sta in alcun ciclo è una componente da solo.

**Esempio (9/9/26): componenti fortemente connesse.**

![[Strutture Discrete/immagini/SDesame-9set26.png]]

Cicli semplici: $G \to I \to H \to G$ e $C \to D \to F \to J \to C$. Da $H$ si va in $F$ ma non si torna. $A$, $B$, $E$ non stanno in alcun ciclo ($B$ ed $E$ hanno $\delta^-=0$; in $A$ si entra solo da loro). Quindi **5**: $\{G,I,H\},\ \{C,D,F,J\},\ \{A\},\ \{B\},\ \{E\}$.

**Esempio (4/12/24 A).** Il grafo possiede il ciclo $3 \to 1 \to 4 \to 2 \to 5 \to 3$, che passa per **tutti** i vertici: basta a garantire che è fortemente connesso.

### Aggiungere il numero minimo di archi
Si disegna il grafo delle componenti, che è aciclico. Siano $s$ le componenti in cui **non entra** alcun arco e $t$ quelle da cui **non esce** alcun arco (con almeno 2 componenti). A ciascuna delle prime serve un arco in ingresso e a ciascuna delle seconde uno in uscita, quindi servono **almeno $\max(s,t)$** archi. Poi si mostrano archi che bastano.

**Esempio (20/2/24 B).**

![[Strutture Discrete/immagini/SDesame-20feb24B.png]]

$C_1=\{0,1,2\}$, $C_2=\{3,4\}$, $C_3=\{5,6,7\}$, con $C_1 \to C_2 \to C_3$. Basta **1 arco** da $C_3$ a $C_1$: $\ 7 \to 0$.

**Esempio (31/1/25 B).**

![[Strutture Discrete/immagini/SDesame-31gen25B.png]]

$C_1=\{0,1,2\}$, $C_2=\{3\}$, $C_3=\{4\}$, $C_4=\{5,6,7,8\}$, con $C_1 \to C_2 \to C_3$ e $C_1 \to C_4$. Da $C_3$ e da $C_4$ non si esce: servono almeno 2 archi. Bastano **2 archi**: $\ 4 \to 5$ e $6 \to 0$, che chiudono $C_1 \to C_2 \to C_3 \to C_4 \to C_1$.

**Esempio (4/7/25 C e 24/2/26 A, stesso grafo).**

![[Strutture Discrete/immagini/SDesame-24feb26A.png]]

È aciclico: 5 componenti di un vertice. In 1 e 4 non si entra, da 0 e 3 non si esce: servono almeno 2 archi. Bastano **2 archi**, $\ 3 \to 1$ e $0 \to 4$: ciclo $1 \to 2 \to 3 \to 1$ e ciclo $2 \to 0 \to 4 \to 2$, con il vertice 2 in comune.

> ⚠️ **⚠️ Due soluzioni ufficiali diverse per lo stesso grafo**
> Il 4/7/25 C la soluzione dà 2 archi, $3 \to 1$ e $0 \to 4$. Il 24/2/26 A ne dà 3, $0 \to 3$, $3 \to 4$, $4 \to 1$: rendono il grafo fortemente connesso, ma non sono il numero minimo. La risposta giusta è **2**.

## 4.3 Grafi $k$-connessi
> ❓ **📝 All'esame: 2 volte (27/3/24 B, 4/7/25 A)**
> Definizione rispetto ai vertici; dimostrare che un grafo è 2-connesso rispetto agli archi ma non 3-connesso.

> 📝 **Definizione (s. 60)**
> - Il grafo $G$ si dice **$k$-connesso rispetto agli archi** se dati comunque due vertici $u,v \in V$ esistono $k$ cammini ad archi disgiunti tra $u,v$. Per disconnettere il grafo è necessario rimuovere almeno $k$ archi.
> - Il grafo $G$ si dice **$k$-connesso rispetto ai vertici** se dati comunque due vertici $u,v \in V$ esistono $k$ cammini a nodi disgiunti tra $u,v$. Per disconnettere il grafo è necessario rimuovere almeno $k$ vertici.

("A nodi disgiunti": i nodi intermedi.) Ogni arco rimosso interrompe al più uno dei $k$ cammini, quindi con $k-1$ rimozioni un cammino resta.

**Come si risponde (4/7/25 A).**
- *Non è 3-connesso*: c'è un vertice di grado 2; tolti i suoi 2 archi il grafo è disconnesso.
- *È 2-connesso*: si verifica che, togliendo **un** arco qualunque, il grafo resta connesso (basta, per esempio, un ciclo che passa per tutti i vertici). La soluzione ufficiale parla di togliere 2 archi qualunque, ma quella sarebbe la 3-connessione.

---
# 5. Rappresentazione di un grafo
> ❓ **📝 All'esame: 3 volte, 2 appelli**
> Confrontare matrice e liste (20/2/25 B); quante operazioni per sapere se due vertici sono connessi da un arco (3/2/26 C); implementare un grafo pesato (20/2/25 C, paragrafo 7.1).

## 5.1 Matrice di adiacenza
> 📝 **Definizione (s. 62)**
> Sia dato un grafo $G=(V,E)$ con $V=\{1,2,\dots,n\}$. Costruiamo una matrice quadrata $M$ di dimensione $n \times n$ così fatta:
> - $M[i,j]=1$ se i vertici $i$ e $j$ sono connessi da un arco;
> - $M[i,j]=0$ se i vertici $i$ e $j$ non sono connessi da un arco.
>
> La matrice $M$ viene detta **matrice di adiacenza** del grafo.

Per i due grafi del paragrafo 2.1 (s. 63, 82):
$$
M=\begin{pmatrix}0&1&0&0&1&0\\1&0&1&0&1&0\\0&1&0&1&0&0\\0&0&1&0&1&1\\1&1&0&1&0&0\\0&0&0&1&0&0\end{pmatrix}
\qquad
M=\begin{pmatrix}0&1&1&0&0\\0&0&1&1&0\\0&0&0&0&0\\0&1&0&0&0\\0&0&1&1&0\end{pmatrix}
$$

| | Non orientato (s. 63-64) | Orientato (s. 66) |
|---|---|---|
| Simmetrica | sì, $M[i,j]=M[j,i]$ | in generale no |
| Diagonale | tutta 0 | tutta 0 (niente cappi) |
| Somma della **riga** $i$ | $\delta(i)$ | $\delta^+(i)$, uscita |
| Somma della **colonna** $j$ | $\delta(j)$ | $\delta^-(j)$, ingresso |

(Righe **e** colonne corrispondono ai vertici: alle s. 63 e 66 "le colonne corrispondono agli archi" è una svista.)

**Esercizio** (s. 67). Costruire le matrici di adiacenza dei due grafi.

![[Strutture Discrete/immagini/SD4-slide067.png]]

> ✅ **✏️ Soluzione (s. 68)**
> $$
> A_G=\begin{pmatrix}0&1&0&0&1\\1&0&1&1&1\\0&1&0&1&0\\0&1&1&0&1\\1&1&0&1&0\end{pmatrix}
> \qquad
> A_D=\begin{pmatrix}0&1&0&1&0&0\\0&0&0&0&1&0\\0&0&0&0&1&1\\0&1&0&0&1&0\\0&0&0&0&0&0\\0&0&0&0&0&0\end{pmatrix}
> $$

**Componenti connesse** (s. 69-70): se i vertici sono numerati componente per componente, la matrice è a **blocchi quadrati** sulla diagonale, uno per componente, e il resto è 0.

![[Strutture Discrete/immagini/SD4-slide069.png]]

## 5.2 Cicli in un digrafo
> ❓ **📝 All'esame: 4 volte, 4 appelli — dimostrazione**
> *Dimostrare che un grafo orientato i cui vertici hanno tutti grado in **uscita** maggiore di 0 possiede un ciclo*: 20/2/24 A, 4/7/25 B, 24/2/26 A. Con il grado in **ingresso**: 31/1/25 A.

> ❗ **Teorema (s. 71)**
> Sia $G=(V,E)$ un grafo orientato e, per ogni vertice $i \in V$, siano $\delta^+(i)$ e $\delta^-(i)$ rispettivamente il grado in uscita ed in entrata di $i$. Se
> 1. per ogni $i \in V$ $\delta^+(i)>0$, oppure se
> 2. per ogni $i \in V$ $\delta^-(i)>0$
>
> allora il grafo $G$ contiene un ciclo.

**Dimostrazione** (s. 72). *Primo caso.*
1. Prendiamo un vertice $i_0$. Dal momento che $\delta^+(i_0)>0$ esiste un vertice $i_1$ tale che vi è un arco da $i_0$ a $i_1$.
2. Lo stesso discorso vale per $i_1$: esiste un vertice $i_2$ tale che vi è un arco da $i_1$ ad $i_2$.
3. Iteriamo questo processo sino a quando non abbiamo una sequenza $i_0,i_1,i_2,\dots,i_n$ di $n+1$ vertici tali che ognuno è connesso da un arco al successivo.
4. Se $|V|=n$, per il Pigeonhole Principle almeno 2 di questi $n+1$ vertici devono coincidere: il tratto tra i due è un circuito, da cui si ottiene un ciclo. ∎

*Secondo caso* (31/1/25 A). Si procede all'indietro: $\delta^-(v_1)>0 \implies$ esiste un arco $(v_2,v_1)$, poi un arco $(v_3,v_2)$, e così via. Nella sequenza $v_{n+1},v_n,\dots,v_2,v_1$ almeno 2 vertici coincidono. ∎

La condizione è **sufficiente ma non necessaria** (s. 74): qui c'è il ciclo $2-3-4-2$, ma $\delta^+(1)=0$ e $\delta^-(5)=0$.

![[Strutture Discrete/immagini/SD4-slide074.png]]

> ❗ **Teorema (condizione necessaria e sufficiente) (s. 75)**
> Sia $G=(V,E)$ un grafo orientato. Allora $G$ possiede un ciclo se e solo se esiste un sottoinsieme $V' \subseteq V$ (non vuoto) tale che nel sottografo indotto $G'=(V',E')$
> 1. per ogni $i \in V'$, $\delta^+(i)>0$, oppure
> 2. per ogni $i \in V'$, $\delta^-(i)>0$

(La slide scrive $i \in V$ nelle condizioni 1 e 2: deve essere $V'$.)
**Dimostrazione.** ($\Leftarrow$) Teorema precedente applicato a $G'$. ($\Rightarrow$) $V'$ = vertici del ciclo: ognuno ha il successivo e il precedente. ∎

**Algoritmo** (s. 76)
1. Se tutti i vertici hanno grado in uscita $>0$ oppure tutti grado in entrata $>0$: il grafo possiede un ciclo, fine.
2. Altrimenti si elimina un vertice $i$ con grado in uscita $=0$ o in entrata $=0$, cioè la riga e la colonna $i$-esima di $M$.
3. Se $dim(M)=1$ il grafo è aciclico; altrimenti si ricalcolano i gradi e si torna a 1.

**Esempio** (s. 77-78), sul digrafo precedente: si eliminano 1 e 6 ($\delta^+=0$), poi 7 (gradi 0) e 5 ($\delta^-=0$). Restano 2, 3, 4 con $M=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix}$, tutti i gradi 1: c'è un ciclo.

## 5.3 Numero di percorsi: potenze della matrice
*(Mai uscito.)*
> ❗ **Teorema (s. 85)**
> Sia dato un grafo (digrafo) $G=(V,E)$ e sia $M$ la sua matrice di adiacenza. Il numero di **percorsi** di lunghezza $k \geq 1$ per ogni coppia di vertici $i$ e $j$ è dato dal valore della matrice $M^k[i,j]$.

**Dimostrazione.** Induzione su $k$.
- *Caso base* $k=1$: $M[i,j]=1$ se c'è l'arco, 0 altrimenti.
- *Passo induttivo*: un percorso di lunghezza $k+1$ da $i$ a $j$ è un percorso di lunghezza $k$ da $i$ a un certo $h$ seguito dall'arco $(h,j)$. Quindi il loro numero è
$$
\sum_{h=1}^n M^k[i,h] \cdot M[h,j]=M^{k+1}[i,j]. \qquad ∎
$$

**Grafo non orientato del paragrafo 2.1** (s. 79-81)
$$
M^2=\begin{pmatrix}2&1&1&1&1&0\\1&3&0&2&1&0\\1&0&2&0&2&1\\1&2&0&3&0&0\\1&1&2&0&3&1\\0&0&1&0&1&1\end{pmatrix}
$$
$M^2[3,5]=2$: $3-4-5$ e $3-2-5$. $M^2[6,5]=1$: $6-4-5$. Sulla diagonale $M^2[i,i]=\delta(i)$: si va da un vicino e si torna.

**Digrafo del paragrafo 2.1** (s. 83)
$$
M^2=\begin{pmatrix}0&0&1&1&0\\0&1&0&0&0\\0&0&0&0&0\\0&0&1&1&0\\0&1&0&0&0\end{pmatrix}
$$
$M^2[1,4]=1$: $1-2-4$. $M^2[5,2]=1$: $5-4-2$.

(Si contano **percorsi**, non cammini. Alla s. 84 "$M[i,k]$ percorsi di lunghezza 3" va letto con $M^2[i,k]$.)

**Esercizio** (s. 86-87). Per il digrafo della s. 58, $M^4[1,1]=1$, $M^4[1,3]=2$, $M^4[4,6]=2$, $M^4[5,7]=2$. Quali sono questi percorsi?

> ✅ **✏️ Soluzione**
> - da 1 a 1: $1-5-4-2-1$
> - da 1 a 3: $1-5-4-2-3$ e $1-5-4-6-3$
> - da 4 a 6: $4-2-3-7-6$ e $4-6-3-7-6$ (il secondo ripete 6: è un percorso, non un cammino)
> - da 5 a 7: $5-4-2-3-7$ e $5-4-6-3-7$

## 5.4 Liste di adiacenza
La matrice ha dimensione $n^2$ anche se il grafo è **sparso**. Con le **liste di adiacenza** si usa un array $L$ di $n$ elementi, dove $L[i]$ è la lista dei vertici connessi a $i$. (s. 88-90)

| | Valori necessari | Esempio |
|---|:---:|---|
| Matrice | $n^2$ | 36 (6 nodi) · 49 (7 nodi) |
| Liste, non orientato | $n+2\lvert E\rvert$ | $6+14=20$ |
| Liste, orientato | $n+\lvert E\rvert$ | $7+9=16$ |

![[Strutture Discrete/immagini/SD4-slide089.png]]
![[Strutture Discrete/immagini/SD4-slide090.png]]

**Confronto** (s. 91; risposta del 20/2/25 B e del 3/2/26 C)

| Operazione | Matrice | Liste |
|---|---|---|
| Esiste l'arco $(i,j)$? | tempo **costante** | scorro $L[i]$, fino a $n$ controlli |
| Grado di un nodo (o grado in uscita) | sommo $n$ elementi della riga | scorro solo $L[i]$, in genere più veloce |
| Grado in **ingresso** | sommo la colonna, $n$ elementi | scorro **tutte** le liste, più lento |

---
# 6. Grafi euleriani e hamiltoniani
> ❓ **📝 All'esame: 8 volte, 6 appelli (con il commesso viaggiatore)**
> - **euleriano**: 17/2/21, 27/3/24 C (togliere archi per avere un cammino euleriano), 29/9/26 (definizione)
> - **hamiltoniano**: 17/2/21, 27/3/24 A e 12/9/24 (definizione), 29/9/26 (definizione)
> - **commesso viaggiatore**: 29/6/22 A, 27/3/24 A, 30/3/26

## 6.1 Circuito euleriano
> 📝 **Definizione (s. 92)**
> Sia $G=(V,E)$ un grafo connesso. Un **circuito euleriano** di $G$ è un circuito che passa per ogni **arco** di $G$ esattamente una ed una sola volta. Un grafo si dice **euleriano** se possiede un circuito euleriano.

> ❗ **Teorema di Eulero (s. 94)**
> Un grafo $G=(V,E)$ è euleriano se e solo se è connesso ed i suoi vertici hanno tutti grado pari.

Non è dimostrato nelle slide. Idea: ogni passaggio per un vertice usa due archi, uno per entrare e uno per uscire. Nel grafo dei sette ponti tutti i vertici hanno grado **dispari**: la passeggiata è impossibile.

Es. (s. 93): circuito euleriano $1-2-3-5-4-3-6-4-1$.

![[Strutture Discrete/immagini/SD4-slide093.png]]

> ❗ **Cammino euleriano (s. 95)**
> Un grafo $G=(V,E)$ possiede un **cammino euleriano** se e solo se è connesso ed i suoi vertici, tranne al più 2, hanno tutti grado pari. I due vertici di grado dispari saranno il primo e l'ultimo vertice del cammino.

Nel grafo in figura i vertici di grado dispari sono $A$ e $C$ (la slide scrive "1 e 3"): $A-B-C-D-E-A-C$. A rigore è un *percorso*, perché ripete vertici.

![[Strutture Discrete/immagini/SD4-slide095.png]]

**Esempio (27/3/24 C): eliminare il numero minimo di archi e costruire un cammino (non circuito) euleriano.**

![[Strutture Discrete/immagini/SDesame-27mar24C.png]]

1. Gradi: $V_1,V_3,V_4,V_5$ hanno grado 5, $V_2,V_6$ grado 4. I vertici dispari sono 4: così com'è non c'è un cammino euleriano, quindi serve almeno un'eliminazione.
2. Eliminando un arco tra due vertici dispari ne restano 2. Si toglie $(V_3,V_4)$: dispari solo $V_1$ e $V_5$.
3. Cammino (13 archi): $V_1-V_2-V_4-V_6-V_5-V_3-V_1-V_4-V_5-V_2-V_3-V_6-V_1-V_5$.

## 6.2 Cammino e ciclo hamiltoniano
> 📝 **Definizione (s. 99)**
> Sia $G=(V,E)$ un grafo (digrafo) connesso. Un **cammino hamiltoniano** di $G$ è un cammino che passa una ed una sola volta per tutti i **vertici** di $G$. Se il cammino è chiuso, ovvero se è un ciclo, tale ciclo si dice **ciclo hamiltoniano**. Un grafo si dice **hamiltoniano** se possiede un ciclo hamiltoniano.

(La slide scrive "è un *circuito* che passa…", ma allora sarebbe già chiuso: si intende *cammino*, come alla s. 96.)

Il problema è di Hamilton (1859): visitare una sola volta le 20 città ai vertici di un dodecaedro e tornare alla partenza. (s. 97-98)

![[Strutture Discrete/immagini/SD4-slide098.png]]

Es. (s. 100): $A$ è hamiltoniano, $1-5-4-6-3-7-2-1$; $B$, senza l'arco $(7,2)$, no: da $\{3,6,7\}$ non si esce.

![[Strutture Discrete/immagini/SD4-slide100.png]]

**Esempio (27/3/24 A): il grafo in figura è hamiltoniano?**

![[Strutture Discrete/immagini/SDesame-27mar24A.png]]

Sì: $\ A-B-E-D-G-F-C-A$.

Non esiste un criterio semplice come quello di Eulero, e non si conoscono algoritmi **veloci**, cioè **polinomiali** in $|V|$ ed $|E|$. (s. 101)

| | Euleriano | Hamiltoniano |
|---|---|---|
| Passa una volta per | ogni **arco** | ogni **vertice** |
| Verifica | gradi tutti pari | nessun criterio semplice |

Le due proprietà sono indipendenti: $K_4$ è hamiltoniano ma non euleriano; due triangoli con un vertice in comune sono euleriani ma non hamiltoniani.

---
# 7. Grafi pesati

## 7.1 Definizione e cammini minimi
> 📝 **Definizioni (s. 102-106)**
> - Un grafo (digrafo) $G=(V,E)$ si dice **pesato** se è data un'applicazione $c:E \to \mathbb R$ oppure $c:V \to \mathbb R$.
> - Il **costo** di un cammino $v_1,v_2,\dots,v_k$ è la somma dei costi associati ai suoi archi, $c(v_1,v_2)+c(v_2,v_3)+\dots+c(v_{k-1},v_k)$, oppure ai suoi vertici, $c(v_1)+c(v_2)+\dots+c(v_k)$.
> - Si dice **cammino di costo minimo** (shortest path) dal vertice $v$ al vertice $w$ quel cammino (se esiste) che ha costo, rispetto alla funzione $c$, minimo; **di costo massimo** (longest path) quello che ha costo massimo.

Costo di $5-4-2-1$ (s. 105): pesi sugli archi $4+1+2=7$; pesi sui vertici $3+1+3+2=9$.

![[Strutture Discrete/immagini/SD4-slide103.png]]

Si parla di *cammini* (nessuna ripetizione), quindi ha senso parlare di costi minimi o massimi anche con valori negativi o positivi di $c$. Se $c$ è costante, uguale a 1, conta il numero di archi. (s. 107)

**Esercizio** (s. 108). Cammino di costo minimo da 1 a 2? E da 2 a 6?

![[Strutture Discrete/immagini/SD4-slide108.png]]

> ✅ **✏️ Soluzione**
> - **Da 1 a 2**: da 1 si può solo fare $1-5-4$ (costo 5). Poi $4-2$ costa 12, totale 17; invece $4-6-3-7-2$ costa $1+2+1+2=6$, totale **11**. Minimo: $1-5-4-6-3-7-2$. Il cammino con **meno archi** non è quello che costa meno.
> - **Da 2 a 6**: $2-1-5-4-6$ costa $2+3+2+1=\mathbf 8$; $2-3-7-6$ costa $3+1+5=9$. Minimo: $2-1-5-4-6$.

**Rappresentazione** (s. 109-110; uscita il **20/2/25 C**). Pesi (positivi) sugli archi: si estende la matrice di adiacenza, con il peso dell'arco al posto di 1 e 0 se l'arco non c'è. Pesi sui vertici: matrice di adiacenza più un vettore $C$ di lunghezza $|V|$.

## 7.2 Esercizio svolto: le linee aeree
(s. 111-113) Collegamenti A/R: PG-NY, PG-RM, NY-RJ, RM-LN, PG-LN, RJ-MD, MD-PG, MD-LN.

![[Strutture Discrete/immagini/SD4-slide114.png]]

- Strada più breve NY-RM (scali): NY-PG-RM. Più lunga: NY-RJ-MD-LN-PG-RM, che è anche un **cammino hamiltoniano**.
- **Ciclo hamiltoniano**: RM-PG-NY-RJ-MD-LN-RM.
- **Circuito euleriano**: no, LN e MD hanno grado 3. Cammino euleriano: LN-PG-NY-RJ-MD-PG-RM-LN-MD.
- **$k$-connesso**: $k=2$. Non 3, perché RM ha grado 2; almeno 2, perché c'è un ciclo hamiltoniano, e tra due suoi vertici ci sono due cammini disgiunti. (La s. 112 dice "grado minimo 2, quindi 2-connesso": da solo non basta, come mostrano due triangoli con un vertice in comune.)

**Con i costi** (s. 114): costo minimo da RM a NY? Da RM a PG? Quanto paga un commesso viaggiatore per visitare tutte le città e tornare?

> ✅ **✏️ Soluzione**
> - **RM → PG**: diretto 180; via LN $100+70=\mathbf{170}$.
> - **RM → NY**: RM-LN-PG-NY $=100+70+200=\mathbf{370}$ (RM-PG-NY costa 380).
> - **Commesso viaggiatore**: NY, RJ e RM hanno grado 2, quindi i loro archi sono obbligati. L'unico ciclo hamiltoniano è RM-PG-NY-RJ-MD-LN-RM: $180+200+300+350+150+100=\mathbf{1280}$.
>
> Se fosse permesso **ripassare** da una città si spenderebbe un po' meno: RM-LN-PG-NY-RJ-MD-PG-LN-RM $=100+70+200+300+350+70+70+100=1260$. Non è un ciclo hamiltoniano, quindi per il TSP definito sotto la risposta è 1280.

## 7.3 Il problema del commesso viaggiatore (TSP)
> 📝 **Definizione (s. 115) — chiesta 3 volte: 29/6/22 A, 27/3/24 A, 30/3/26**
> Il problema del commesso viaggiatore, conosciuto con l'abbreviazione **TSP** (Traveling Salesman Problem), è il problema di trovare un circuito hamiltoniano che minimizza il costo (distanza) totale per un grafo pesato, dove ad ogni arco è associato un peso positivo.

![[Strutture Discrete/immagini/SD4-slide115.png]]

| Circuito (s. 116) | Distanza |
|---|:---:|
| ABCDA | $30+30+25+40=\mathbf{125}$ |
| ABDCA | $30+35+25+50=140$ |
| ACBDA | $50+30+35+40=155$ |
| ACDBA | $50+25+35+30=140$ |
| ADBCA | $40+35+30+50=155$ |
| ADCBA | $40+25+30+30=\mathbf{125}$ |

**Provarli tutti non funziona** (s. 117): con 30 vertici i cicli sono $\frac{29!}2 \approx 4{,}42 \cdot 10^{30}$ (diviso 2 perché ogni ciclo si percorre nei due versi). A un miliardo al secondo sono $4{,}42 \cdot 10^{21}$ secondi, circa $1{,}4 \cdot 10^{14}$ anni. (La slide ne indica dieci volte di meno.) Esistono algoritmi che trovano **buone** soluzioni in tempi ragionevoli. (s. 118)

---
# 8. Grafi planari

## 8.1 Definizione e teorema di Kuratowski
> ❓ **📝 All'esame: Kuratowski e criteri, 6 volte, 6 appelli**
> - **enunciato**: 19/6/25 C
> - **dimostrare che è planare**: 21/7/26; esiste un grafo non planare con al più 4 vertici? 3/2/26 D
> - **aggiungere il numero minimo di archi per renderlo non planare**: 20/2/25 A, 24/2/26 B
> - criteri sul numero di archi: 19/2/21

> 📝 **Definizione (s. 119)**
> Sia $G=(V,E)$ un grafo non orientato. Diciamo che $G$ è **planare** se può essere raffigurato (disegnato) in un piano in modo che non si abbiano archi che si intersecano. Altrimenti il grafo si dice **non planare**.

"Può": $K_4$ disegnato come quadrato con le diagonali ha un incrocio, ma è planare.

> ❗ **Teorema di Kuratowski (s. 120)**
> Un grafo è planare se e solo se non contiene alcun sottografo che sia omeomorfo a $K_5$ o a $K_{3,3}$.

![[Strutture Discrete/immagini/SD4-slide120.png]]

Entrambi si possono disegnare con **una sola** intersezione, quindi togliendo un solo arco diventano planari. La verifica con Kuratowski è molto complessa, ma esistono algoritmi lineari. (s. 121)

**Condizioni sui gradi.** Suddividere archi aggiunge solo vertici di grado 2, quindi un sottografo omeomorfo
- a $K_5$ richiede almeno **5 vertici di grado $\geq 4$**;
- a $K_{3,3}$ richiede almeno **6 vertici di grado $\geq 3$**.

**Esempio (21/7/26): dimostrare con Kuratowski che il grafo è planare.**

![[Strutture Discrete/immagini/SDesame-21lug26.png]]

$\delta(1)=3$, $\delta(2)=4$, $\delta(3)=5$, $\delta(4)=3$, $\delta(5)=2$, $\delta(6)=5$.
- $K_5$: servono 5 vertici di grado $\geq 4$, ce ne sono 3.
- $K_{3,3}$: servono 6 vertici di grado $\geq 3$; i vertici sono 6 ma $\delta(5)=2$.

Quindi è planare. ∎

**Esempio (3/2/26 D): un grafo non planare con al più 4 vertici?** Non esiste: dovrebbe contenere un sottografo omeomorfo a $K_5$ (almeno 5 vertici) o a $K_{3,3}$ (almeno 6).

**Esempio (24/2/26 B): aggiungere un numero minimo di archi sufficiente per renderlo non planare.** Il grafo è quello del 27/3/24 A (paragrafo 6.2). Si aggiungono **2 archi**, $(F,B)$ e $(E,C)$. Si ottiene un sottografo omeomorfo a $K_{3,3}$ con $V_1=\{A,E,F\}$ e $V_2=\{B,C,D\}$:
- $A$: $(A,B),(A,C),(A,D)$
- $E$: $(E,B),(E,C),(E,D)$
- $F$: $(F,B),(F,C)$ e il cammino $F-G-D$

Un solo arco non basta: il grafo resta planare qualunque arco si aggiunga.

**Esempio (20/2/25 A): stessa domanda.**

![[Strutture Discrete/immagini/SDesame-20feb25A.png]]

Si aggiungono **2 archi**, $(3,7)$ e $(1,4)$: $K_{3,3}$ con $V_1=\{1,5,7\}$ e $V_2=\{3,4,6\}$.
- 5: $(5,3),(5,4),(5,6)$
- 7: $(7,4),(7,6),(7,3)$
- 1: $(1,6),(1,4)$ e il cammino $1-2-3$

Strategia: si cercano 3 + 3 vertici con molti collegamenti già presenti, usando cammini dove manca l'arco diretto.

## 8.2 Criteri semplici
> ❗ **Teoremi (s. 122)**
> - Se $G=(V,E)$ è un grafo connesso e planare, se $|V| \geq 3$ allora $|E| \leq 3|V|-6$.
> - Se $G=(V,E)$ è un grafo connesso e planare, se $|V|>3$ e non ci sono cicli di lunghezza 3 allora $|E| \leq 2|V|-4$.

Sono condizioni **necessarie ma non sufficienti**: servono per dimostrare che un grafo **non** è planare.
- $K_5$: $10>3 \cdot 5-6=9$ $\implies$ non planare.
- $K_{3,3}$: nessun ciclo di lunghezza 3 e $9>2 \cdot 6-4=8$ $\implies$ non planare.

**Perché** (non nelle slide). Ogni faccia ha almeno 3 archi e ogni arco sta su al più 2 facce: $3f \leq 2e$. Con $f=2-v+e$ (8.3): $3(2-v+e) \leq 2e \implies e \leq 3v-6$. Senza cicli di lunghezza 3, $4f \leq 2e \implies e \leq 2v-4$.

**Esempio (19/2/21): 8 vertici, 16 archi, con cicli di lunghezza 3.** $16 \leq 3 \cdot 8-6=18$, e il secondo criterio non si applica: **non si può decidere** solo con questi criteri. (Il grafo del compito non è planare: contiene un sottografo omeomorfo a $K_{3,3}$ con $\{1,3,5\}$ e $\{2,4,6\}$.)

**Grafo di Petersen** (s. 123-124). 10 vertici, 15 archi, nessun ciclo di lunghezza 3: $15 \leq 24$ e $15 \leq 16$, i criteri non decidono. Non è planare: sottografo omeomorfo a $K_{3,3}$ con $V_1=\{A,B,C\}$, $V_2=\{D,E,F\}$. Archi diretti $(A,D),(A,F),(B,D),(B,E),(C,E),(C,F)$; cammini $(A,E) \sim (A,1),(1,E)$; $\ (B,F) \sim (B,2),(2,F)$; $\ (C,D) \sim (C,3),(3,D)$.

![[Strutture Discrete/immagini/SD4-slide124.png]]

## 8.3 Formula di Eulero
> ❓ **📝 All'esame**
> - **Formula di Eulero**, 5 volte (5 appelli): *dimostrazione* 20/2/24 C, 12/9/24; *applicazione* 17/2/21, 31/1/25 C, 19/6/25 A
> - **connesso e aciclico $\implies |E|=|V|-1$**, 5 volte (5 appelli): *dimostrazione* 20/2/24 B, 4/7/25 C, 24/2/26 B; *applicazione* 19/2/21, 19/6/25 A
> - **gradi $\geq 2 \implies$ ciclo**, *dimostrazione* 2 volte: 4/7/25 A, 3/2/26 B

Disegnato un grafo planare connesso senza intersezioni, le **facce** sono le regioni chiuse delimitate da archi del grafo e, anche, la regione **esterna** (infinita). (s. 125)

> ❗ **Formula di Eulero (s. 126, 129)**
> Sia $G=(V,E)$ un grafo planare connesso, con $v$ vertici, $e$ archi e $f$ facce. Allora $\ v-e+f=2$.

Nei due grafi in figura: $6-7+3=2$ e $7-10+5=2$.

![[Strutture Discrete/immagini/SD4-slide125.png]]

> ❗ **Teorema 1 (s. 127)**
> Sia $G=(V,E)$ un grafo connesso con $|V| \geq 3$. Supponiamo che $\delta(v) \geq 2$ per ogni $v$. Allora $G$ possiede un ciclo.

**Dimostrazione.**
1. Partiamo da un vertice $v_1$ e costruiamo un cammino il più lungo possibile senza ripetizione di vertici. Senza ledere la generalità, sia $v_1,v_2,\dots,v_k$.
2. Dal vertice $v_k$ possiamo ancora raggiungere un altro vertice (oltre a $v_{k-1}$), visto che il suo grado è almeno 2.
3. Dal momento che ci siamo fermati, vuol dire che possiamo raggiungere un vertice già visto, quindi uno tra $v_1,\dots,v_{k-2}$, il che dimostra l'esistenza di un ciclo. ∎

> ❗ **Teorema 2 (s. 128)**
> Sia $G=(V,E)$ un grafo connesso e aciclico. Allora $|E|=|V|-1$.

**Dimostrazione.** Per induzione su $|V|$.
- *Caso base*: banalmente vero se $|V| \leq 2$.
- *Passo induttivo*: supponiamo $|V| \geq 3$.
	1. Deve esistere un vertice $v$ di grado 1, altrimenti il grafo avrebbe un ciclo (Teorema 1), oppure sarebbe disconnesso, avendo almeno un vertice con grado 0.
	2. Rimuoviamo $v$ assieme all'arco su esso incidente. Il grafo indotto da $V \setminus \{v\}$ è **connesso**, altrimenti dovremmo avere 2 vertici $u,w$ connessi solo da un cammino passante per $v$, ossia $u,\dots,u',v,w',\dots,w$, ma ciò implicherebbe che $v$ ha grado maggiore di 1.
	3. È anche **aciclico**, quindi per induzione ha $|V|-2$ archi.
	4. Aggiungendo $v$ e l'arco ad esso incidente, $|E|=|V|-1$. ∎

**Dimostrazione della formula di Eulero** (s. 129).
1. Se il grafo possiede un ciclo, togliamo uno degli archi che completa tale ciclo. Il grafo resta connesso, e il numero di archi e di facce si abbassa di una unità: $\ v-(e-1)+(f-1)=v-e+f$ rimane invariata.
2. Ripetiamo tali sottrazioni di archi, sino a quando non eliminiamo tutti i cicli, mantenendo il grafo connesso.
3. Avremo ottenuto un grafo connesso ed aciclico, con $e=v-1$ (Teorema 2) e $f=1$, visto che non ci sono cicli. Quindi
$$
v-e+f=v-(v-1)+1=2. \qquad ∎
$$

(Resta connesso perché gli estremi dell'arco tolto sono ancora collegati dal resto del ciclo. Le facce calano di 1 perché l'arco separava due facce diverse, che si fondono.)

**Esempi d'esame**
- *31/1/25 C*, 10 vertici e 20 archi: $f=e-v+2=20-10+2=\mathbf{12}$.
- *17/2/21*, 20 archi e tante facce quanti vertici: $v-20+v=2 \implies v=\mathbf{11}$.
- *19/6/25 A*, planare connesso con 10 vertici, minimo e massimo numero di archi: minimo $|V|-1=\mathbf 9$ (connesso e aciclico), massimo $3|V|-6=\mathbf{24}$ (triangolare).
- *19/6/25 A*, due grafi planari (connessi) isomorfi hanno lo stesso numero di facce? **Sì**: hanno gli stessi $v$ ed $e$, e $f=e-v+2$.
- *19/2/21*, connesso e aciclico con 12 vertici: $\mathbf{11}$ archi.

## 8.4 Grafi planari massimali
> ❓ **📝 All'esame: 8 volte, 7 appelli**
> - **quanti (e quali) archi aggiungere**: 17/2/21, 20/2/24 A, 31/1/25 A, 19/6/25 B, 21/7/26
> - quanti archi (e facce): 26/9/24, 19/6/25 A; definizione ed esempio con 5 vertici: 30/3/26

> 📝 **Definizione (s. 130)**
> Un grafo planare si dice **massimale**, o **triangolare**, se è planare e se aggiungendo un nuovo arco ad una qualunque coppia di vertici (non connessi da un arco ovviamente), il grafo non è più planare. Un grafo planare massimale è tale che tutte le sue facce, inclusa quella esterna, sono definite da tre archi. Ogni grafo planare massimale con $v$ vertici ha allora esattamente $3v-6$ archi e $2v-4$ facce.

![[Strutture Discrete/immagini/SD4-slide130.png]]

**Perché** ($v \geq 3$). Ogni faccia ha 3 archi e ogni arco sta su 2 facce: $3f=2e$. Con $v-e+f=2$: $e=3v-6$, $f=2v-4$. In figura: $v=5 \to 9$ archi e 6 facce (la risposta del 30/3/26); $v=11 \to 27$ archi e 18 facce.

**Archi da aggiungere** $=(3v-6)-|E|$:

| Compito | $v$ | archi presenti | $3v-6$ | da aggiungere |
|---|:---:|:---:|:---:|:---:|
| 17/2/21 | 12 | 24 | 30 | **6** |
| 20/2/24 A, 31/1/25 A | 7 | 9 | 15 | **6** |
| 19/6/25 B | 7 | 10 | 15 | **5** |
| 21/7/26 | 6 | 11 | 12 | **1**, l'arco $(1,5)$ |

*26/9/24*, massimale con 15 vertici: $3 \cdot 15-6=\mathbf{39}$ archi e $2 \cdot 15-4=\mathbf{26}$ facce.

**Esempio (20/2/24 A): quali archi?** È ancora il grafo del 27/3/24 A (paragrafo 6.2), con 7 vertici e 9 archi. Si tracciano archi finché ogni faccia è un triangolo:
- dentro la faccia $A,C,F,G,D$: $(C,D)$ e $(F,D)$;
- dentro la faccia $A,B,E,D$: $(B,D)$;
- all'esterno: $(A,F)$, $(F,E)$, $(E,A)$.

In tutto **6**. Non è l'unica scelta: il 31/1/25 A la soluzione aggiunge $(C,B),(B,G),(G,C),(C,D),(F,D),(D,B)$.

---
# 9. Colorazione di un grafo
> ❓ **📝 All'esame: 10 volte, 10 appelli**
> - **algoritmo greedy** (paragrafo 11.3): 19/2/21, 20/2/24 C, 16/4/25
> - **numero cromatico**: 17/2/21, 19/6/25 B; definizione 29/6/22 B
> - **teorema di Brooks**: *dimostrazione* 27/3/24 B; enunciati 26/9/24; applicazione 20/2/25 B, 3/2/26 B

## 9.1 Definizioni
> 📝 **Definizione (s. 131, 136)**
> - **Colorare** un grafo vuol dire assegnare un'etichetta, un colore, ad ogni vertice del grafo in maniera tale che due vertici collegati da un arco abbiano colori distinti.
> - Un grafo $G$ è **$k$-colorabile** se è possibile colorare i suoi vertici, rispettando il vincolo su descritto, utilizzando al più $k$ colori.
> - Il **numero cromatico** di un grafo $G$, denotato con $\chi(G)$, è il numero minimo di colori necessari per colorare il grafo.
> - Una **colorazione ottimale** di un grafo $G$ è una colorazione dei vertici di $G$ che usa il numero minimo possibile di colori, ossia $\chi(G)$.

![[Strutture Discrete/immagini/SD4-slide131.png]]

**Per dimostrare che $\chi(G)=k$ servono due cose**: una colorazione con $k$ colori ($\chi \leq k$) **e** il motivo per cui $k-1$ non bastano ($\chi \geq k$), per esempio un sottografo $K_k$.
- *17/2/21*: il sottografo indotto da $1,2,3,4$ è un $K_4$, quindi servono almeno 4 colori; con 4 si riesce: $\chi=\mathbf 4$.
- *19/6/25 B*: contiene i $K_3$ di vertici $1,6,7$ e $3,4,5$, quindi $\chi \geq 3$; si mostra una colorazione con 3 colori: $\chi=\mathbf 3$.

## 9.2 Casi noti

| Grafo | $\chi$ | Perché |
|---|:---:|---|
| $K_n$ (s. 132) | $n$ | ogni vertice è collegato a tutti gli altri |
| Bipartito con almeno un arco (s. 133) | 2 | un colore per $V_1$, uno per $V_2$ |
| Ciclo $C_n$, $n$ pari (s. 134) | 2 | colori alternati |
| Ciclo $C_n$, $n$ dispari (s. 135) | 3 | alternando, $v_n$ e $v_1$ avrebbero lo stesso colore |

$\chi(C_n)=2+n \bmod 2$. Dire che un grafo è 2-colorabile e dire che è bipartito è la stessa cosa. (s. 133-135)

![[Strutture Discrete/immagini/SD4-slide135.png]]

## 9.3 Limiti superiori
> ❗ **Teorema di Brooks (s. 136)**
> Sia $G=(V,E)$ un grafo connesso con $n$ vertici, e siano $\delta_1 \geq \delta_2 \geq \dots \geq \delta_n$ i gradi dei vertici del grafo in ordine decrescente. Allora $\ \chi(G) \leq \delta_1+1$.

**Dimostrazione.** Per induzione sul numero dei vertici.
- *Caso base* $|V|=1$: ovvio, $\chi=1=0+1$.
- *Passo induttivo*:
	1. Togliamo il vertice di grado maggiore $v_1$. Rimaniamo con un grafo con un vertice in meno e colorabile, per ipotesi induttiva, con al più $\delta'+1 \leq \delta_1+1$ colori, dove $\delta'$ è il massimo tra i gradi dei vertici rimasti.
	2. Quando aggiungiamo il vertice tolto, il caso peggiore è che i $\delta_1$ vertici a lui connessi siano tutti di colore diverso: gli diamo il colore rimasto dei $\delta_1+1$. ∎

(Tolto $v_1$ il grafo può non essere più connesso, ma la connessione non serve: $\chi \leq \delta_1+1$ vale per ogni grafo.)

> ❗ **Teorema di Brooks, versione forte (s. 137)**
> Sia $G=(V,E)$ un grafo connesso con $n$ vertici, e siano $\delta_1 \geq \delta_2 \geq \dots \geq \delta_n$ i gradi in ordine decrescente. Se $G$ non è un grafo completo e $G$ non è un ciclo semplice con numero **dispari** di vertici, allora $\ \chi(G) \leq \delta_1$.

**Esempi: grafo connesso con 10 vertici.**
- *3/2/26 B*, gradi $\leq 5$. Per il teorema di Brooks $\chi \leq \mathbf 6$ (risposta ufficiale). Con la versione forte $\chi \leq \mathbf 5$: se il grado massimo è 5, non è completo (avrebbe grado 9) né un ciclo; se è minore, basta la prima versione.
- *20/2/25 B*, gradi $\leq 8$. Per il teorema di Brooks $\chi \leq \mathbf 9$ (risposta ufficiale). Con la versione forte $\chi \leq \mathbf 8$.

> ⚠️ **⚠️ La motivazione ufficiale del 20/2/25 B**
> Dice che il grafo "potrebbe avere un sottografo completo di 9 vertici". Non può: i 9 vertici avrebbero già grado 8 tra loro, e il decimo, per la connessione, porterebbe uno di essi a grado 9. La risposta più precisa è quindi $\chi \leq 8$. All'esame conviene enunciare entrambi i teoremi e poi applicare quello forte.

> ❗ **Teorema dei 4 colori (s. 138, 141)**
> Sia $G=(V,E)$ un grafo planare, allora $\ \chi(G) \leq 4$.

Nasce dalle mappe: ogni regione è un vertice, e le regioni confinanti sono unite da un arco. Dimostrato circa 100 anni dopo, con l'uso esteso di computer. (s. 138-141; alla s. 139 la regione che confina con Puglia e Campania è la Basilicata, non la Calabria.)

**Esercizi** (s. 142-143). Entrambi i grafi sono planari, quindi $\chi \leq 4$. Qual è il valore esatto?

![[Strutture Discrete/immagini/SD4-slide142.png]] ![[Strutture Discrete/immagini/SD4-slide143.png]]

> ✅ **✏️ Soluzione**
> **Esercizio 1: $\chi=3$.**
> - Almeno 3, perché contiene triangoli, es. $A,B,G$.
> - Bastano 3: $G$ con il colore 1; il bordo $A,B,C,D,E,F$ è un ciclo **pari**, quindi alterno 2 e 3.
>
> **Esercizio 2: $\chi=4$.** Provo con 3 colori, seguendo i triangoli, che forzano le scelte.
> - Triangolo $ABF$: $A=1$, $B=2$, $F=3$.
> - Triangolo $BFG$: $G=1$.
> - Triangolo $BCG$: $C=3$.
> - Triangolo $CDG$: $D=2$.
> - Triangolo $AEF$: $E=2$.
>
> Ma $D$ ed $E$ sono collegati e hanno entrambi il colore 2: impossibile. Quindi $\chi \geq 4$. Dando a $E$ il colore 4 la colorazione è valida: $\chi=4$.

## 9.4 Progetti di programmazione
(s. 144-145) Generare un grafo casuale con 30 vertici e (1) colorarlo; (2) con pesi casuali da 1 a 100, trovare un ciclo del commesso viaggiatore di costo "minimo".

> ✅ **✏️ Una soluzione in C (algoritmi greedy, non ottimali)**
> ```c
> #include <stdio.h>
> #include <stdlib.h>
> #include <time.h>
> #define N 30
>
> int A[N][N], W[N][N], colore[N];
>
> // a ogni vertice il più piccolo colore non usato dai vicini già colorati
> int colora(void) {
>     int usati = 0;
>     for (int i = 0; i < N; i++) {
>         int c = 0, j = 0;
>         while (j < i) {
>             if (A[i][j] && colore[j] == c) { c++; j = 0; }   // c non va bene
>             else j++;
>         }
>         colore[i] = c;
>         if (c + 1 > usati) usati = c + 1;
>     }
>     return usati;
> }
>
> // da ogni nodo vado al più vicino non ancora visitato, poi torno a 0
> int commesso(void) {
>     int visto[N] = {1}, qui = 0, costo = 0;
>     for (int passo = 1; passo < N; passo++) {
>         int best = -1;
>         for (int j = 0; j < N; j++)
>             if (!visto[j] && (best == -1 || W[qui][j] < W[qui][best])) best = j;
>         costo += W[qui][best];
>         visto[best] = 1;
>         qui = best;
>     }
>     return costo + W[qui][0];
> }
>
> int main(void) {
>     srand(time(NULL));
>     for (int i = 0; i < N; i++)
>         for (int j = i + 1; j < N; j++) {
>             A[i][j] = A[j][i] = rand() % 2;
>             W[i][j] = W[j][i] = rand() % 100 + 1;
>         }
>     printf("colori usati: %d\n", colora());
>     printf("costo del ciclo: %d\n", commesso());
>     return 0;
> }
> ```
> **Giudizio**: entrambi sono veloci (polinomiali) ma non garantiscono l'ottimo. Si migliorano ripetendo con ordini dei vertici (o nodi di partenza) diversi e tenendo il risultato migliore.

---
# 10. Alberi

## 10.1 Alberi liberi
> 📝 **Definizione (s. 146-148)**
> - Un **albero libero** è un grafo $G=(V,E)$ connesso e aciclico.
> - Se $T$ ha un vertice oppure 2, tutti i vertici sono detti **vertici terminali**. Se $T$ ha più di 2 vertici, i vertici di grado 1 sono detti **terminali** o **foglie**, mentre i vertici di grado maggiore di 1 sono detti **vertici interni**.
> - Una **foresta** è un insieme di uno o più alberi, quindi un grafo aciclico ma non necessariamente connesso. Ogni componente connessa è un albero della foresta.

- Un albero libero ha esattamente $|V|-1$ archi (Teorema 2, paragrafo 8.3).
- Con $|V| \geq 2$, ogni vertice ha grado almeno 1 ed esiste almeno un vertice di grado 1, altrimenti ci sarebbe un ciclo (Teorema 1). Anzi almeno 2: con una sola foglia la somma dei gradi sarebbe $\geq 1+2(|V|-1)>2(|V|-1)=2|E|$.
- Una foresta con $n$ vertici e $k$ alberi ha $n-k$ archi.

L'albero in figura ha 9 vertici, 6 foglie e 3 nodi interni.

![[Strutture Discrete/immagini/SD4-slide146.png]]

## 10.2 Alberi radicati
> 📝 **Definizioni (s. 149-150)**
> - Dato un albero libero $T$, se scegliamo un nodo e lo denotiamo come **radice**, mentre tutti gli altri nodi "cadono per gravità", otteniamo un **albero radicato**, o semplicemente **albero**.
> - L'**altezza** di un albero è la lunghezza del cammino più lungo dalla radice ad una foglia.
> - I nodi sottostanti un nodo e collegati ad esso da un arco sono detti **figli** del nodo, ed il nodo sovrastante è detto **genitore**. Le **foglie** sono i nodi che non hanno figli.
> - Il **fattore di ramificazione** dell'albero è il numero massimo di figli che ognuno dei nodi ha. *(Chiesto il 31/1/25 B.)*

![[Strutture Discrete/immagini/SD4-slide149.png]]

In figura: altezza 3 ($r-g-h-d$), fattore di ramificazione 3, foglie $c,a,d,e,f,i$. Il resto è rimandato a Programmazione 2. (s. 151)

---
# 11. Caso studio: problemi combinatori su grafi

## 11.1 Decisione e ottimizzazione
(s. 154)
1. **Decisione** (vero o falso): posso colorare $G$ utilizzando al più $k$ colori?
2. **Ottimizzazione**: qual è il numero cromatico di $G$?

Se si risponde velocemente a una, si risponde velocemente all'altra:
- dalla 2 alla 1: sì $\iff \chi(G) \leq k$;
- dalla 1 alla 2: si prova $k=1,2,3,\dots$ e il primo sì è $\chi(G)$, con al più $n$ domande.

## 11.2 Colorazione esatta
(s. 155-156)
```
Poni n = |V|
Per k = 1 ad n
    verifica se G si può colorare con k colori. Se sì, termina.

Verifica con k colori:
    Per ogni permutazione v1, ..., vn dei vertici
        c = 1
        Per i = 1 ad n
            colora vi del colore c se possibile
            altrimenti se c = k: passa alla permutazione successiva
            altrimenti c = c + 1 e colora vi con c
```
È corretto: se esiste una colorazione con $k$ colori, la permutazione che elenca prima i vertici del colore 1, poi quelli del colore 2, … ha successo. Ma controlla fino a $n!$ permutazioni, e nessuno conosce un algoritmo efficiente sempre ottimale.

**Esercizio** (s. 157): con $n=100$ le permutazioni sono circa $9{,}3 \cdot 10^{157}$ (la slide scrive $9^{157}$). Quanto tempo a 10 miliardi al secondo?

> ✅ **✏️ Soluzione dell'esercizio (s. 157): quanto tempo a 10 miliardi al secondo?**
> $\frac{9{,}3 \cdot 10^{157}}{10^{10}}=9{,}3 \cdot 10^{147}$ secondi. Diviso $3{,}15 \cdot 10^7$ secondi in un anno: circa $3 \cdot 10^{140}$ **anni**. L'età dell'universo è circa $1{,}4 \cdot 10^{10}$ anni.

**Che fare?** (s. 158) $n \leq 10$: algoritmo esatto. $G$ planare: $\chi \leq 4$. Altrimenti **algoritmi di approssimazione**.

## 11.3 Algoritmo greedy per la colorazione
> 📝 **Algoritmo greedy (s. 159; soluzione del 16/4/25)**
> L'algoritmo greedy per la colorazione utilizza una permutazione dell'insieme dei vertici e, seguendo l'ordine della permutazione, colora i vertici cercando, quando possibile, di utilizzare uno dei colori precedentemente usati (il primo compatibile con i vicini già colorati). Altrimenti introduce un nuovo colore.

Con un ordine fortunato trova la colorazione ottimale, 2 colori (s. 160):

![[Strutture Discrete/immagini/SD4-slide160.png]]

Con un altro ordine, **sullo stesso grafo**, ne usa 4 (s. 161):

![[Strutture Discrete/immagini/SD4-slide161.png]]

Non garantisce l'ottimo, ma non usa mai più di $\delta_1+1$ colori: un vertice ha al più $\delta_1$ vicini già colorati.

**Esempio (16/4/25): descrivere ed utilizzare l'algoritmo greedy.**

![[Strutture Discrete/immagini/SDesame-16apr25.png]]

Ordine alfabetico:

| Vertice | $a$ | $b$ | $c$ | $d$ | $e$ | $f$ | $g$ |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Vicini già colorati | – | $a$ | $b$ | $b,c$ | $a,d$ | $a,e$ | $a,c,e,f$ |
| Colore | $C_1$ | $C_2$ | $C_1$ | $C_3$ | $C_2$ | $C_3$ | $C_4$ |

4 colori, e non si può fare di meglio: $\{a,e,f,g\}$ è un $K_4$. Quindi $\chi=\mathbf 4$.

**Altri**
- *20/2/24 C*, ordine $V_1,\dots,V_6$: $V_1,\dots,V_5$ sono tutti connessi tra loro ($K_5$) e prendono $c_1,\dots,c_5$; $V_6$ è connesso a tutti tranne $V_2$ e prende $c_2$. **5 colori**.
- *19/2/21*: con l'ordine $1-2-\dots-8$ servono **4** colori, con $1-2-3-4-7-5-6-8$ ne bastano 3. Il risultato dipende dall'ordine.

## 11.4 Problemi NP-hard e NP-completi
*(Mai usciti.)*
> 📝 **Definizione informale (s. 162)**
> - I problemi **$\mathcal{NP}$-hard** sono sostanzialmente problemi per i quali nessuno ad oggi conosce soluzioni algoritmiche "polinomiali". Se si trova una soluzione polinomiale per uno solo di essi, allora si è trovata una soluzione per tutti.
> - Tra questi, gli **$\mathcal{NP}$-completi** sono quei problemi per i quali si può **verificare velocemente** se un tentativo di soluzione è corretto oppure no.

La colorazione, nella versione decisionale, è di questo tipo: data una colorazione, basta controllare gli archi. (Formalmente è $\mathcal{NP}$-hard un problema a cui **ogni** problema in $\mathcal{NP}$ si riduce in tempo polinomiale, e $\mathcal{NP}$-completo se sta anche in $\mathcal{NP}$.)

## 11.5 Rendere aciclico un grafo: MFVS
*(Mai uscito.)*
> 📝 **Definizione (s. 163-164)**
> Un **Feedback Vertex Set** è un insieme di vertici la cui rimozione rende il grafo aciclico. Il problema **MFVS** è la ricerca di un Feedback Vertex Set minimo. È $\mathcal{NP}$-hard.

**Algoritmo greedy** (s. 165): si elimina uno dei vertici di grado complessivo $\delta(v)=\delta^-(v)+\delta^+(v)$ massimo, si ricalcolano i gradi e si continua finché non si ha un grafo aciclico.

**1, trova l'ottimo** (s. 165). $\delta(2)=\delta(3)=\delta(4)=4$, $\delta(1)=\delta(5)=3$. Eliminato 2: $\delta(3)=\delta(4)=3$, $\delta(1)=\delta(5)=2$. Eliminato 3 è aciclico: **2 vertici**. Uno solo non basta: $1-2-3-1$ e $2-5-4-2$ hanno in comune solo il 2, ma $1-4-3-1$ non passa per 2.

![[Strutture Discrete/immagini/SD4-slide165.png]]

**2, sbaglia** (s. 166). $\delta(2)=\delta(4)=4$. Eliminando 2, poi 6, poi uno tra 4, 1 e 5, toglie **3** vertici; ne bastano **2**, $\{4,7\}$, e non uno solo perché $1-5-4-1$ e $3-7-6-3$ sono disgiunti. (Dopo aver eliminato 2, $\delta(7)=2$ e non 3 come nella slide.)

![[Strutture Discrete/immagini/SD4-slide166.png]]

## 11.6 Altri problemi NP-hard su grafi
*(Mai usciti.)*
> 📝 **Definizioni (s. 167)**
> - **Massimo insieme indipendente**: trovare il massimo sottoinsieme di vertici non connessi tra di loro da alcun arco.
> - **Vertex cover**: trovare un sottoinsieme di cardinalità minima $C$ dei nodi di un grafo $G=(V,E)$ tale che tutti gli archi in $E$ abbiano almeno un estremo in $C$.

$I$ è indipendente $\iff V \setminus I$ è un vertex cover: "nessun arco con entrambi gli estremi in $I$" = "ogni arco ha almeno un estremo fuori da $I$". Quindi le due cardinalità ottimali sommano a $|V|$.

**Esercizio** (s. 167): trovarli nel grafo in figura.

![[Strutture Discrete/immagini/SD4-slide167.png]]

> ✅ **✏️ Soluzione**
> Archi: $12,16,17,23,34,35,45,47,56,67$.
> - **Insieme indipendente massimo**: 3 vertici, $\{2,4,6\}$ oppure $\{2,5,7\}$.
>   Non se ne possono avere 4: i triangoli $1,6,7$ e $3,4,5$ ammettono al massimo un vertice ciascuno, e fuori resta solo il 2.
> - **Vertex cover minimo**: 4 vertici, i complementari $\{1,3,5,7\}$ oppure $\{1,3,4,6\}$.

## 11.7 Permutazioni casuali
> ❓ **📝 All'esame: 1 volta (20/2/25 C)**
> *Come posso generare una permutazione dei valori di un array in maniera tale che tutte le permutazioni siano equiprobabili?*

Tutti i problemi visti si riducono a cercare una permutazione "buona" dei vertici: si può provare a generarne a caso, purché **equiprobabili**. (s. 168)

**Algoritmo** (s. 169), con $A=[0,1,2,\dots,n-1]$:
```
for i = 0, i++, i < n-1
    scegli un intero casuale k tale che i ≤ k ≤ n-1;
    scambia i valori di A[i] e A[k].
stampa in output l'array A così modificato
```

> ❗ **Probabilità che il valore $j$ si trovi in posizione $i$ (s. 170)**
> È uguale al prodotto delle probabilità che non sia in una posizione minore di $i$ per la probabilità che sia in posizione $i$. Contando le posizioni da 1:
> $$
> \frac{n-1}n \cdot \frac{n-2}{n-1} \cdots \frac{n-i+1}{n-i+2} \cdot \frac 1{n-i+1}=\frac 1n
> $$

La slide ne deduce che le permutazioni sono equiprobabili: è la risposta attesa. Da sola però l'implicazione non vale (scegliendo a caso una delle $n$ *rotazioni* ogni valore va in ogni posizione con probabilità $\frac 1n$, ma escono solo $n$ permutazioni su $n!$).

**Motivo completo**: le sequenze di scelte di $k$ sono $n \cdot (n-1) \cdots 2=n!$, tutte di probabilità $\frac 1{n!}$, e sequenze diverse danno permutazioni diverse. Quindi ogni permutazione ha probabilità $\frac 1{n!}$. ∎
