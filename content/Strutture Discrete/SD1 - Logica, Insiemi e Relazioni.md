---
title: "SD1 - Logica, Insiemi e Relazioni"
---

[Originale su Notion](https://app.notion.com/p/433479f394d481a6a35ecf5d4dac0ea6)

Fonte: slide del prof. Cutello, `01_Parte1.pdf` (129 slide). Il numero tra parentesi, es. (s. 22), è la slide.

Parti: **1. Logica, Insiemi e Relazioni** · SD2 - Teoria dei Numeri · SD3 - Combinatoria e Probabilità · [[SD4 - Grafi e Alberi]]

Definizioni ed enunciati nei riquadri sono **con le parole del professore**. Da questa parte escono le **prime due** domande di ogni compito.

> ℹ️ **Come sono contate le ricorrenze**
>
> Tutti i 20 appelli dal 17/2/2021 al 29/9/2026, contando separatamente le versioni A, B, C, D: **38 compiti**, 328 domande, 82 per parte. "18 volte, 11 appelli" = 18 compiti su 38, in 11 date su 20. Una domanda che tocca due argomenti è contata in entrambi.

| Argomento | Compiti (su 38) | Appelli (su 20) | Paragrafo |
| --- | --- | --- | --- |
| Tavole di verità, assegnamenti, tautologie, equivalenze | **18** | 11 | 1.3 – 1.5 |
| Forme normali (8 CNF, 3 DNF) | **11** | 9 | 1.7 |
| Famiglie chiuse e chiusura | **9** | 8 | 2.9 |
| Dimostrare un'uguaglianza tra insiemi | **9** | 7 | 2.6 |
| Insieme delle parti | 6 | 6 | 2.7 |
| Relazioni di equivalenza, classi, quoziente | 5 | 5 | 3.4 |
| Antisimmetria, preordini, massimali | 6 | 6 | 3.5 |
| Funzioni iniettive e surgettive | 4 | 4 | 3.2 – 3.3 |
| Regioni del diagramma di Venn | 4 | 4 | 2.5 |
| Differenza simmetrica | 3 | 3 | 2.4 |
| Paradosso di Russell | 3 | 3 | 2.12 |
| Partizione (definizione) | 2 | 2 | 2.10 |
| Conseguenza logica · insieme discreto · prodotto cartesiano | 1 ciascuno | 1 | 1.6 · 2.3 · 2.11 |
| Hitting set, rappresentazione binaria | mai | – | 3.6 · 4 |

---

# 1. Logica proposizionale

## 1.1 Il linguaggio della logica

Le logiche sono **linguaggi formali** per rappresentare informazioni da cui trarre conclusioni. (s. 5)

- La **sintassi** definisce le frasi (formule) del linguaggio.
- La **semantica** definisce il significato delle frasi, ossia se sono vere o false.

Le logiche si distinguono per ciò che assumono come primitivo (s. 6): proposizionale (fatti; vero/falso), del primo ordine (fatti e relazioni su oggetti; vero/falso), temporale (aggiunge il tempo), probabilistica (grado di credenza).

> 📝 **Definizione (s. 7)**
>
> Una **proposizione** è un'affermazione che è vera oppure falsa, ma non entrambe.

"7 è primo" è una proposizione; "che ore sono?" e "questa frase è falsa" no. Esempio composto (s. 12-13): $p$ = "Roma è la capitale d'Italia" (vera), $q$ = "Catania è il capoluogo della Sicilia" (falsa) $\implies p \wedge q$ falsa, $p \vee q$ vera. Origini: Stoici (Crisippo), poi Leibniz, Boole, De Morgan. (s. 4)

## 1.2 Sintassi

Il vocabolario è un insieme $\mathcal P$ di **variabili proposizionali** $p,q,r,\dots$ che possono assumere solo 2 valori: 1 (vero, $T$) oppure 0 (falso, $F$). (s. 8) Ogni variabile è già una formula. Se $P$ e $Q$ sono formule, allora sono formule (s. 9):

| Formula | Connettivo | Si legge |
| --- | --- | --- |
| $\neg P$ | negazione | non |
| $P \vee Q$ | disgiunzione logica | o |
| $P \wedge Q$ | congiunzione logica | e |
| $P \Rightarrow Q$ | implicazione logica | se… allora…, implica |
| $P \Leftrightarrow Q$ | coimplicazione logica | se e solo se |

**Precedenza** (s. 10): $\neg$ ha la precedenza maggiore; $\wedge$ e $\vee$ hanno la **stessa** precedenza e si applicano **da sinistra verso destra**. Quindi $\neg p \vee q \neq \neg(p \vee q)$ e $p \vee q \wedge r$ si legge $(p \vee q) \wedge r$ (diversamente dal C).

**Esempio (26/9/2024): tavole di $p \wedge q \vee \neg r$ e $p \wedge (q \vee \neg r)$.** La prima è $(p \wedge q) \vee \neg r$: vera se $r=0$ oppure $p=q=1$. La seconda richiede $p=1$ e ($q=1$ oppure $r=0$).

| $p$ | $q$ | $r$ | $p \wedge q \vee \neg r$ | $p \wedge (q \vee \neg r)$ |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | **1** | **0** |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | **1** | **0** |
| 0 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 |

## 1.3 Semantica: interpretazione

Dare un significato a una formula vuol dire scegliere il valore delle sue variabili; il valore della formula ne consegue.

> 📝 **Definizione (s. 11)**
>
> Una **interpretazione** $I$ su $\mathcal P$ è una funzione $I:\mathcal P \to \{0,1\}$ o, equivalentemente, $I:\mathcal P \to \{T,F\}$. Date due formule $P_1$ e $P_2$:
>
> - $I(\neg P_1)$ è vera se e solo se $I(P_1)$ è falsa
> - $I(P_1 \vee P_2)$ è vera se e solo se almeno una tra $I(P_1)$ e $I(P_2)$ è vera
> - $I(P_1 \wedge P_2)$ è vera se e solo se $I(P_1)$ e $I(P_2)$ sono entrambe vere
> - $I(P_1 \Rightarrow P_2)$ è vera se $I(P_1)$ è falsa oppure se $I(P_2)$ è vera
> - $I(P_1 \Leftrightarrow P_2)$ è vera se e solo se $I(P_1 \Rightarrow P_2)$ è vera e $I(P_2 \Rightarrow P_1)$ è pure vera

| $p$ | $q$ | $\neg p$ | $p \wedge q$ | $p \vee q$ | $p \Rightarrow q$ | $p \Leftrightarrow q$ |
| --- | --- | --- | --- | --- | --- | --- |
| F | F | T | F | F | T | T |
| F | T | T | F | T | T | F |
| T | F | F | F | T | **F** | F |
| T | T | F | T | T | T | T |

(s. 14) L'implicazione è come una promessa: è violata solo se la premessa si avvera e la conseguenza no.

$$
p \Rightarrow q \ \text{ è falsa} \iff p=T \text{ e } q=F
$$

**In aritmetica** (s. 21), con 1 = vero e 0 = falso:

$$
\neg p \equiv 1-p \qquad p \vee q \equiv \max(p,q) \qquad p \wedge q \equiv \min(p,q)
$$

$$
p \Rightarrow q=\max(1-p,q) \qquad p \Leftrightarrow q=\min(\max(1-p,q),\max(p,1-q))
$$

*Verifica*: $\max(p,q)=1 \iff p=1$ o $q=1$; $\min(p,q)=1 \iff p=q=1$; le ultime due seguono da $p \Rightarrow q \equiv \neg p \vee q$ e $p \Leftrightarrow q \equiv (p \Rightarrow q) \wedge (q \Rightarrow p)$.

> ❓ **📝 All'esame: 18 volte, 11 appelli (tutto il blocco 1.3 – 1.5)**
>
> È la domanda più frequente della prima parte. Nelle varie forme:
>
> - *quanti e quali assegnamenti soddisfano la formula?* oppure *costruire la tavola di verità* (13 volte: tra le ultime 20/2/25 B e C, 19/6/25 A e B, 3/2/26 B, C e D, 29/9/26);
> - *dimostrare che è una tautologia*, o ragionare su tautologie e insoddisfacibili (27/3/24 A, 4/12/24 B) e i due princìpi fondamentali (27/3/24 B);
> - *qual è la negazione di un'implicazione?* (17/2/21, 30/3/26).

Con $n$ variabili la tavola ha $2^n$ righe. Spesso conviene contare solo le righe **false**.

**Esempio 1 (29/6/2022 B): $(a \to \neg b) \wedge (b \to \neg c)$, quali assegnamenti la soddisfano?**

- $a \to \neg b$ falsa $\iff a=b=1$: righe $110,111$
- $b \to \neg c$ falsa $\iff b=c=1$: righe $011,111$

Righe false: $110,011,111$. Vere: $8-3=\mathbf 5$, cioè $000,001,010,100,101$.

**Esempio 2 (20/2/2025 B): $(\neg x \vee y \vee z) \wedge (x \vee \neg y \vee z)$.** Una disgiunzione di 3 letterali è falsa in un solo caso: $(x,y,z)=(1,0,0)$ la prima, $(0,1,0)$ la seconda. Vere: $8-2=\mathbf 6$.

**Esempio 3 (20/2/2025 C): $(\neg x \vee y \vee z) \to (x \vee \neg y \vee z)$.** Falsa $\iff$ premessa vera e conseguenza falsa. Conseguenza falsa $\iff (x,y,z)=(0,1,0)$, e lì la premessa è vera ($\neg x=1$). Vere: $8-1=\mathbf 7$.

**Esempio 4 (29/6/2022 A): $(\neg a \wedge b) \to (a \wedge \neg c)$.**

$$
\neg(\neg a \wedge b) \vee (a \wedge \neg c) \equiv (a \vee \neg b) \vee (a \wedge \neg c) \equiv a \vee \neg b
$$

Falsa $\iff a=0,\ b=1$: righe $010$ e $011$.

## 1.4 Soddisfacibilità

> 📝 **Definizione (s. 15)**
>
> - Una formula $P$ è **soddisfacibile** se esiste una interpretazione $I$ delle variabili proposizionali presenti nella formula tale che $I(P)$ è vera.
> - È **insoddisfacibile** se non esiste una interpretazione $I$ delle variabili proposizionali presenti nella formula tale che $I(P)$ è vera.
> - Si dice **tautologia** o **valida** se per ogni interpretazione $I$ delle variabili proposizionali presenti nella formula, la formula risulta vera.

Una formula è valida se e solo se la sua negazione è insoddisfacibile: $\forall I,\ I(P)=T \iff \forall I,\ I(\neg P)=F$.

> ❗ **Princìpi fondamentali della logica (s. 17) — chiesti il 27/3/24 B**
>
> Per ogni proposizione $p$:
>
> - **terzo escluso**: $p \vee \neg p$ è una tautologia, ossia sempre vera
> - **non contraddizione**: $p \wedge \neg p$ è insoddisfacibile, ossia sempre falsa

Esempi della s. 16:

| $p$ | $q$ | $q \vee \neg p$ | $\neg q \vee \neg p$ | $p \wedge (q \vee \neg p)$ | $p \wedge (q \vee \neg p) \wedge (\neg q \vee \neg p)$ | $p \Rightarrow (\neg p \Rightarrow q)$ |
| --- | --- | --- | --- | --- | --- | --- |
| F | F | T | T | F | F | T |
| F | T | T | T | F | F | T |
| T | F | F | T | F | F | T |
| T | T | T | F | **T** | F | T |
|  |  |  |  | soddisfacibile | insoddisfacibile | tautologia |

**Esempio (27/3/2024 A): $[(p \Rightarrow q) \wedge (q \Rightarrow z)] \Rightarrow (p \Rightarrow z)$ è una tautologia.**\
**Dimostrazione.** Per assurdo esista $I$ che la rende falsa. Allora la premessa è vera e $p \Rightarrow z$ è falsa, cioè $p=T$, $z=F$.

- $q=T \implies q \Rightarrow z$ falsa $\implies$ premessa falsa
- $q=F \implies p \Rightarrow q$ falsa $\implies$ premessa falsa

In ogni caso la premessa è falsa: contraddizione. ∎

**Esempio (4/12/2024 B): $T$ tautologia, $I$ insoddisfacibile.** $\neg T \Rightarrow I$: premessa sempre falsa $\implies$ tautologia. $T \Rightarrow \neg I$: conseguenza sempre vera $\implies$ tautologia.

**Esempio (19/6/2025 B): $F_1,F_2$ soddisfacibili; lo è $\neg(\neg F_1 \wedge \neg F_2)$?** $\equiv F_1 \vee F_2$ (De Morgan). Se $I(F_1)=T$ allora $I(F_1 \vee F_2)=T$: **sì**. Invece $F_1 \wedge F_2$ può non esserlo: $F_1=p$, $F_2=\neg p$.

## 1.5 Equivalenza logica

> 📝 **Definizione (s. 18)**
>
> Due formule aventi le stesse variabili proposizionali, $P$ e $Q$, si dicono **equivalenti** o equi-soddisfacibili, e lo denotiamo con $P \equiv Q$, se comunque assegniamo un valore alle variabili, $P$ risulta vera se e solo se $Q$ risulta vera.

(Altrove "equi-soddisfacibili" è più debole: all'esame usate *equivalenti*.) Si dimostrano confrontando le colonne della tavola. (s. 18-19)

| Nome | Formula |
| --- | --- |
| Commutatività | $p \vee q \equiv q \vee p$ e $p \wedge q \equiv q \wedge p$ |
| Associatività | $p \vee (q \vee r) \equiv (p \vee q) \vee r$, e lo stesso con $\wedge$ |
| Doppia negazione | $\neg(\neg p) \equiv p$ |
| Contrapposizione | $p \Rightarrow q \equiv \neg q \Rightarrow \neg p$ |
| Eliminazione dell'implicazione | $p \Rightarrow q \equiv \neg p \vee q$ |
| Eliminazione della doppia implicazione | $p \Leftrightarrow q \equiv (p \Rightarrow q) \wedge (q \Rightarrow p)$ |
| De Morgan | $\neg(p \vee q) \equiv \neg p \wedge \neg q$ e $\neg(p \wedge q) \equiv \neg p \vee \neg q$ |
| Distributività di $\wedge$ su $\vee$ | $p \wedge (q \vee r) \equiv (p \wedge q) \vee (p \wedge r)$ |
| Distributività di $\vee$ su $\wedge$ | $p \vee (q \wedge r) \equiv (p \vee q) \wedge (p \vee r)$ |

*Contrapposizione, per calcolo*: $\neg q \Rightarrow \neg p \equiv \neg\neg q \vee \neg p \equiv q \vee \neg p \equiv \neg p \vee q \equiv p \Rightarrow q$. ∎ Non sono invece equivalenti a $p \Rightarrow q$ né $q \Rightarrow p$ né $\neg p \Rightarrow \neg q$.

**Esempio (30/3/2026; crocette il 17/2/2021): $\neg A \to \neg B$ è la negazione di $A \to B$?** No:

$$
\neg(A \to B) \equiv \neg(\neg A \vee B) \equiv A \wedge \neg B \qquad\text{mentre}\qquad \neg A \to \neg B \equiv A \vee \neg B
$$

Con $A=B=T$ la prima è falsa e la seconda vera. La negazione di un'implicazione è una congiunzione.

**Esercizi** (s. 20): tavole di (1) $p \wedge q \wedge (r \vee s)$, (2) $p \vee q \vee (r \wedge s)$, (3) $p \wedge (q \vee (s \wedge (\neg p \vee \neg q)))$, (4) $((p \vee \neg q \vee r) \wedge s) \vee t$.

> ✅ **✏️ Soluzione**
>
> Le prime due hanno $2^4=16$ righe, la terza $2^3=8$, la quarta $2^5=32$. Invece di scriverle tutte si ragiona su quando sono vere.
>
> **1.** Serve $p=q=T$, poi almeno uno tra $r$ e $s$ vero: **3** righe vere su 16.
>
> **2.** Più comodo contare dove è falsa: $p=q=F$ e almeno uno tra $r$ e $s$ falso, cioè 3 righe. Vera nelle altre **13**.
>
> **3.** Serve $p=T$. Allora $\neg p \vee \neg q$ vale $\neg q$ e la parentesi diventa $q \vee (s \wedge \neg q)$, cioè: o $q$ è vera, oppure $q$ è falsa e $s$ è vera. In pratica $q \vee s$. La formula è equivalente a $p \wedge (q \vee s)$, vera in **3** righe su 8.
>
> **4.** Se $t=T$ è vera: 16 righe. Se $t=F$ serve $s=T$ e la parentesi vera; $p \vee \neg q \vee r$ è falsa in un solo caso su 8 ($p=F$, $q=T$, $r=F$), quindi altre 7. Totale **23** su 32.

## 1.6 Conseguenza logica (giustificazione)

> 📝 **Definizione (s. 22)**
>
> Sia $\mathcal P$ un insieme di proposizioni (formule) e $P$ una proposizione. Diciamo che $\mathcal P$ **giustifica** $P$ o, equivalentemente, che $P$ è una **conseguenza logica** di $\mathcal P$, e lo denotiamo con $\mathcal P \models P$, se ogni interpretazione $I$ che soddisfa tutte le formule di $\mathcal P$ soddisfa anche $P$.

In pratica: si guardano solo le righe con **tutte** le premesse vere. Se $P$ è vera, non è detto che lo siano le formule di $\mathcal P$.

**$\{p,\ p \Rightarrow q\} \models q$** (s. 22): $p=T$ e $p \Rightarrow q=T \implies q=T$.

**$\{p \vee r,\ q \vee \neg r\} \models p \vee q$** (s. 23):

| $p$ | $q$ | $r$ | $p \vee r$ | $q \vee \neg r$ | premesse vere? | $p \vee q$ |
| --- | --- | --- | --- | --- | --- | --- |
| F | F | F | F | T |  | F |
| F | F | T | T | F |  | F |
| F | T | F | F | T |  | T |
| F | T | T | T | T | sì | **T** |
| T | F | F | T | T | sì | **T** |
| T | F | T | T | F |  | T |
| T | T | F | T | T | sì | **T** |
| T | T | T | T | T | sì | **T** |

Per casi: $r=T \implies q=T$ (seconda premessa); $r=F \implies p=T$ (prima). In ogni caso $p \vee q=T$.

> ❓ **📝 All'esame: 1 volta (20/2/2024 A)**
>
> *Dato $\mathcal P = \{\neg p \vee r,\ q \vee \neg r\}$ dimostrare che $\mathcal P \models \neg p \vee q$.* È l'esempio qui sopra con $\neg p$ al posto di $p$. Per casi: se $r=T$, dalla seconda premessa $q=T$; se $r=F$, dalla prima $\neg p=T$. In entrambi $\neg p \vee q$ è vera. ∎\
> Le variabili sono **tre**, quindi se si fa la tavola servono 8 righe; quella della soluzione ufficiale ne ha solo 4 perché manca la colonna di $r$.

## 1.7 Forme normali

Un **letterale** è una variabile o la sua negazione. Le forme normali sono formule standardizzate, usate nelle applicazioni informatiche.

> 📝 **Definizione (s. 24)**
>
> - Una formula $p$ è in **Forma Normale Congiuntiva (CNF)** se è scritta come congiunzione di disgiunzioni. Per esempio $(p \vee q) \wedge (\neg p \vee \neg r \vee s)$
> - Una formula $p$ è in **Forma Normale Disgiuntiva (DNF)** se è scritta come disgiunzione di congiunzioni. Per esempio $(p \wedge q) \vee (\neg p \wedge \neg r \wedge s)$

> ❗ **Algoritmo di trasformazione (s. 25-27)**
>
> - **Fase 1.** Elimina le doppie implicazioni $p \Leftrightarrow q$ sostituendole con $(p \Rightarrow q) \wedge (q \Rightarrow p)$
> - **Fase 2.** Elimina le implicazioni $p \Rightarrow q$ sostituendole con $\neg p \vee q$
> - **Fase 3.** Sposta le negazioni a ridosso delle variabili con De Morgan, eliminando le doppie negazioni
> - **Fase 4-a (CNF).** Distribuisci con $X \vee (Y \wedge Z) \equiv (X \vee Y) \wedge (X \vee Z)$ ed elimina le tautologie
> - **Fase 4-b (DNF).** Distribuisci con $X \wedge (Y \vee Z) \equiv (X \wedge Y) \vee (X \wedge Z)$ ed elimina disgiunti insoddisfacibili e ripetizioni

(Alle s. 26-28 il nome della legge distributiva è scambiato rispetto alla s. 19; i passaggi sono giusti. Conta la formula.)

**DNF → CNF** (s. 26), un elemento da ogni parentesi, $2 \cdot 3=6$ disgiunzioni:

$$
(p \wedge q) \vee (\neg p \wedge \neg r \wedge s) \equiv (p \vee \neg p) \wedge (p \vee \neg r) \wedge (p \vee s) \wedge (q \vee \neg p) \wedge (q \vee \neg r) \wedge (q \vee s)
$$

$$
\equiv (p \vee \neg r) \wedge (p \vee s) \wedge (q \vee \neg p) \wedge (q \vee \neg r) \wedge (q \vee s)
$$

**CNF → DNF** (s. 27):

$$
(p \vee q) \wedge (\neg p \vee \neg r) \equiv (p \wedge \neg p) \vee (p \wedge \neg r) \vee (q \wedge \neg p) \vee (q \wedge \neg r) \equiv (p \wedge \neg r) \vee (q \wedge \neg p) \vee (q \wedge \neg r)
$$

**Entrambe** (s. 28-29): $p \Rightarrow (q \wedge (r \vee s)) \equiv \neg p \vee (q \wedge (r \vee s))$

- CNF: $(\neg p \vee q) \wedge (\neg p \vee r \vee s)$
- DNF: $\neg p \vee (q \wedge r) \vee (q \wedge s)$

> ❓ **📝 All'esame: 11 volte, 9 appelli (8 CNF, 3 DNF)**
>
> La seconda domanda più frequente della prima parte. CNF: 19/2/21, 20/2/24 B, 20/2/25 A, 19/6/25 A e C, 4/7/25 C, 3/2/26 A, 29/4/26. DNF: 17/2/21, 20/2/24 C, 16/4/25. Quasi sempre si parte da una o due implicazioni. La soluzione ufficiale segue i passi dell'algoritmo e **semplifica il risultato**: conviene farlo anche voi, dicendo perché.

Per semplificare serve l'**assorbimento**: $q \wedge (q \vee X) \equiv q$ e $q \vee (q \wedge X) \equiv q$.

**1. CNF (20/2/2024 B): $(p \vee \neg q) \Rightarrow (q \wedge r)$**

$$
\neg(p \vee \neg q) \vee (q \wedge r) \equiv (\neg p \wedge q) \vee (q \wedge r) \equiv (\neg p \vee q) \wedge (\neg p \vee r) \wedge q \wedge (q \vee r) \equiv q \wedge (\neg p \vee r)
$$

**2. CNF (29/4/2026): $(a \to b) \to (b \to c)$**

$$
\neg(\neg a \vee b) \vee (\neg b \vee c) \equiv (a \wedge \neg b) \vee \neg b \vee c \equiv (a \vee \neg b \vee c) \wedge (\neg b \vee c) \equiv \neg b \vee c
$$

**3. CNF (4/7/2025 C): $a \to ((b \to c) \to d)$**

$$
\neg a \vee (b \wedge \neg c) \vee d \equiv (\neg a \vee b \vee d) \wedge (\neg a \vee \neg c \vee d)
$$

**4. CNF (19/6/2025 C): $\neg a \wedge \neg(b \to c \vee d)$**

$$
\neg a \wedge \neg(\neg b \vee c \vee d) \equiv \neg a \wedge b \wedge \neg c \wedge \neg d
$$

Sono 4 disgiunzioni di un solo letterale: è CNF (e anche DNF, con una sola congiunzione).

**5. DNF (20/2/2024 C): $(p \Rightarrow \neg q) \Rightarrow (q \Rightarrow r)$**

$$
\neg(\neg p \vee \neg q) \vee (\neg q \vee r) \equiv (p \wedge q) \vee \neg q \vee r \equiv p \vee \neg q \vee r
$$

**6. DNF (17/2/2021): $(p \Rightarrow q) \wedge (q \Rightarrow r)$**

$$
(\neg p \vee q) \wedge (\neg q \vee r) \equiv (\neg p \wedge \neg q) \vee (\neg p \wedge r) \vee (q \wedge \neg q) \vee (q \wedge r) \equiv (\neg p \wedge \neg q) \vee (\neg p \wedge r) \vee (q \wedge r)
$$

**Esercizi** (s. 30), in CNF e DNF: (1) $\neg(p \Rightarrow (q \wedge (r \vee s)))$, (2) $(q \wedge (r \vee s)) \Rightarrow p$, (3) $p \wedge (q \vee (s \wedge (\neg p \vee \neg q)))$, (4) $((p \vee \neg q \vee r) \wedge s) \vee t$.

> ✅ **✏️ Soluzione**
>
> **1.** $\neg(\neg p \vee (q \wedge (r \vee s))) \equiv p \wedge \neg(q \wedge (r \vee s)) \equiv p \wedge (\neg q \vee (\neg r \wedge \neg s))$.\
> CNF: $p \wedge (\neg q \vee \neg r) \wedge (\neg q \vee \neg s)$. DNF: $(p \wedge \neg q) \vee (p \wedge \neg r \wedge \neg s)$.
>
> **2.** $\neg(q \wedge (r \vee s)) \vee p \equiv \neg q \vee (\neg r \wedge \neg s) \vee p$, che è già la DNF.\
> CNF: $(p \vee \neg q \vee \neg r) \wedge (p \vee \neg q \vee \neg s)$.
>
> **3.** Dentro: $s \wedge (\neg p \vee \neg q) \equiv (s \wedge \neg p) \vee (s \wedge \neg q)$. Moltiplico tutto per $p$: $(p \wedge q) \vee (p \wedge s \wedge \neg p) \vee (p \wedge s \wedge \neg q)$. La seconda è insoddisfacibile, quindi la DNF è $(p \wedge q) \vee (p \wedge \neg q \wedge s)$.\
> CNF: $p \wedge (q \vee s) \wedge (q \vee \neg p \vee \neg q)$; l'ultima è una tautologia, quindi $p \wedge (q \vee s)$.
>
> **4.** CNF: $(p \vee \neg q \vee r \vee t) \wedge (s \vee t)$. DNF: $(p \wedge s) \vee (\neg q \wedge s) \vee (r \wedge s) \vee t$.

---

# 2. Insiemi

## 2.1 Il concetto di insieme

Si adotta la teoria **ingenua** (Cantor): un insieme è una collezione ben definita di oggetti. La versione rigorosa è quella assiomatica di Zermelo-Fraenkel. (s. 32-33) $x \in T$: $x$ è un elemento di $T$.

> 📝 **Definizione: uguaglianza tra insiemi, o Assioma di Estensionalità (s. 35)**
>
> Due insiemi $A$ e $B$ sono uguali se hanno gli stessi elementi. In simboli:
>
> $$
> A=B \iff (\forall x)(x \in A \Leftrightarrow x \in B)
> $$

Quindi ordine e ripetizioni non contano: $\{1,2,3\}=\{2,3,1,2,3\}=\{3,1,2\}$. (s. 37)

- **Singoletto** $\{a\}$: l'insieme costituito dal solo elemento $a$. **Insieme vuoto** $\emptyset$: l'insieme che non contiene alcun elemento. (s. 36)
- $\{x : P(x)\}$ è un insieme se $P$ è una proprietà **ben definita**: per ogni $x$, $P(x)$ può assumere sempre solo i 2 valori vero o falso (anche se non sappiamo quale). (s. 37-38) "Essere un divisore di $10^{1000}+1$" lo è; "essere alti" no.

> 📝 **Definizione: cardinalità (s. 39)**
>
> Dato un insieme $A$, il numero di elementi che lo costituisce è denominato **cardinalità** dell'insieme ed è denotata con $|A|$. Se $|A|$ è un numero intero l'insieme si dice **finito**, altrimenti **infinito**.

$|\emptyset|=0$, $|\{a\}|=1$, $|\{1,2,3\}|=3$, $|\{x : x \text{ è pari}\}|=+\infty$.

## 2.2 Inclusione

> 📝 **Definizione (s. 41-42)**
>
> $A$ è un **sottoinsieme** di $B$, denotato con $A \subseteq B$, se
>
> $$
> A \subseteq B \iff (\forall x)(x \in A \Rightarrow x \in B)
> $$
>
> Se $A$ è un sottoinsieme di $B$ allora $B$ è un **sovrainsieme** di $A$, $B \supseteq A$. Se $A \subseteq B$ ma $A$ è diverso da $B$ scriviamo $A \subset B$ e diciamo che $A$ è un **sottoinsieme proprio** di $B$.

- $\emptyset \subseteq A$ per ogni $A$: $x \in \emptyset$ è sempre falsa, quindi l'implicazione è sempre vera.
- $\{x : x \in T \text{ e } P(x)\}$ è il sottoinsieme di $T$ degli elementi per cui $P$ è vera. Con $T=\{1,\dots,100\}$ e $P$ = multiplo di 10: $\{10,20,\dots,100\}$. (s. 43)
- $\in$ e $\subseteq$ sono diversi: $x \in A \iff \{x\} \subseteq A$. Con $A=\{1,\{2\}\}$: $1 \in A$, $\{2\} \in A$, $2 \notin A$, $\{2\} \not\subseteq A$, $\{\{2\}\} \subseteq A$.

## 2.3 Insiemi discreti e insiemi numerici

> 📝 **Definizione: insieme discreto (s. 44) — chiesta il 26/9/2024**
>
> Un insieme $A$ si dice **discreto** se è possibile ordinare i suoi elementi in maniera tale che tra un qualunque elemento ed il successivo nell'ordinamento dato, non vi sono altri elementi dell'insieme. Quindi, è un insieme composto da elementi "isolati".

Ogni insieme finito è discreto, in particolare $\emptyset$.

$\mathbb N=\{0,1,2,\dots\}$ (**comprende lo 0**) e $\mathbb N \subset \mathbb Z \subset \mathbb Q \subset \mathbb R \subset \mathbb C$. (s. 45-46)

| $\mathbb N$ | $\mathbb Z$ | $\mathbb Q$ | $\mathbb R$ | $\mathbb C$ |
| --- | --- | --- | --- | --- |
| discreto | discreto | né discreto né continuo | continuo | continuo |

$\mathbb Q$ non è discreto (con l'ordine usuale): $a<b \implies a<\frac{a+b}2<b$, ancora razionale. Non è continuo: $\sqrt 2 \notin \mathbb Q$ (SD2 - Teoria dei Numeri). (Alla s. 45 in $\mathbb Q=\{\frac nm\}$ va aggiunto $m \neq 0$, e $\mathbb C=\{a+ib : a,b \in \mathbb R\}$.)

## 2.4 Operazioni tra insiemi

> 📝 **Definizioni (s. 48-59)**
>
> - **Unione**: $A \cup B=\{x : x \in A \text{ oppure } x \in B\}$
> - **Intersezione**: $A \cap B=\{x : x \in A \text{ e } x \in B\}$. $A$ e $B$ si dicono **disgiunti** se $A \cap B=\emptyset$
> - **Differenza**: $A \setminus B=\{x : x \in A \text{ e } x \notin B\}$
> - **Complemento**: dato $A \subseteq U$ insieme "universo", $A^C=U \setminus A$
> - **Differenza simmetrica**: $A \Delta B=(A \setminus B) \cup (B \setminus A)$

Con $A=\{1,2,3\}$, $B=\{3,4,5\}$, $U=\{1,\dots,10\}$: $A \cup B=\{1,2,3,4,5\}$, $A \cap B=\{3\}$, $A \setminus B=\{1,2\}$, $A \Delta B=\{1,2,4,5\}$, $A^C=\{4,\dots,10\}$.

**Cardinalità**, per insiemi finiti (s. 52, 54, 58, 60):

$$
|A \cup B|=|A|+|B|-|A \cap B| \qquad |A \setminus B|=|A|-|A \cap B| \qquad |A^C|=|U|-|A|
$$

$$
|A \Delta B|=|A \setminus B|+|B \setminus A|=|A|+|B|-2|A \cap B|
$$

**Proprietà** (s. 49-53, 58, 60)

- $\cup$, $\cap$, $\Delta$ sono commutative e associative
- idempotenza: $A \cap A=A$, $A \cup A=A$
- distributiva: $A \cap (B \cup C)=(A \cap B) \cup (A \cap C)$, $\ A \cup (B \cap C)=(A \cup B) \cap (A \cup C)$
- assorbimento: $A \cap (A \cup B)=A$, $\ A \cup (A \cap B)=A$
- complemento: $(A^C)^C=A$, $\ (A \cap B)^C=A^C \cup B^C$, $\ (A \cup B)^C=A^C \cap B^C$ (De Morgan)

> ❓ **📝 All'esame: differenza simmetrica, 3 volte (19/2/21, 20/2/24 C, 20/2/25 B)**
>
> - $|A|=|B|=10$, $|A \cap B|=2 \implies |A \Delta B|=10+10-4=$ **16**
> - $|A|=5$, $|B|=4$, $|A \cap B|=3 \implies |A \Delta B|=5+4-6=$ **3**

**Esempio (20/2/2025 B): se $(A_1 \cup A_2) \setminus A_3=A_1 \cap A_2$, quali elementi contiene $A_3$?**\
$A_1 \cup A_2=(A_1 \cap A_2) \cup (A_1 \Delta A_2)$, unione disgiunta. Deve restare solo $A_1 \cap A_2$, quindi

$$
A_1 \Delta A_2 \subseteq A_3 \qquad\text{e}\qquad A_3 \cap (A_1 \cap A_2)=\emptyset
$$

(fuori da $A_1 \cup A_2$ può contenere qualsiasi cosa).

## 2.5 Diagrammi di Venn

![[Strutture Discrete/immagini/SD1-slide055.png]]

Dati $A,B,C$ il diagramma è formato da **8 regioni** (s. 56):

$$
A \setminus (B \cup C),\quad B \setminus (A \cup C),\quad C \setminus (A \cup B),\quad (A \cap B) \setminus C,\quad (A \cap C) \setminus B,\quad (B \cap C) \setminus A,\quad A \cap B \cap C
$$

e la regione di tutti gli elementi che non appartengono ad alcuno dei 3 insiemi, $(A \cup B \cup C)^C$.

Il diagramma di Venn di $n$ insiemi è formato da $2^n$ regioni, non tutte necessariamente non vuote: per ogni insieme un elemento può starci o no. Formalmente (s. 70), data $\mathcal F=\{A_1,\dots,A_n\}$, ogni sottoinsieme $\mathcal G$ di $\mathcal F$ caratterizza la regione

$$
\bigcap_{A \in \mathcal G}\Big(A \setminus \big(\bigcup_{B \in \mathcal F \setminus \mathcal G} B\big)\Big)
$$

Es.: $\mathcal G=\{A,B\}$ dà $(A \cap B) \setminus C$. (Per $\mathcal G=\emptyset$ si intende la regione esterna.)

> ❓ **📝 All'esame: 4 volte (27/3/24 A, 31/1/25 B, 20/2/25 B, 3/2/26 B)**
>
> Due volte: *quante e quali sono le regioni del diagramma di Venn di tre insiemi?* Si elencano tutte e 8, **compresa quella esterna**.\
> La variante del 3/2/26 B: *se i tre insiemi non hanno elementi in comune, quante regioni sono non vuote?* La soluzione interpreta "a due a due disgiunti": restano i tre insiemi e la regione esterna, quindi **4**. (Se fosse vuota solo l'intersezione $A_1 \cap A_2 \cap A_3$, le altre 7 potrebbero essere tutte non vuote: conviene scrivere come si è letta l'ipotesi.)

## 2.6 Dimostrazione diretta

> ❗ **Metodo (s. 61)**
>
> - Per dimostrare che $A \subseteq B$ si considera un elemento generico $x \in A$ e si dimostra che $x \in B$.
> - Per dimostrare che $A=B$, per l'assioma di estensionalità, si dimostra che $A \subseteq B$ e $B \subseteq A$.
> - Per dimostrare che $A=\emptyset$ si fa vedere che la definizione di appartenenza ad $A$ porta ad una contraddizione.

Traduzioni utili:

$$
x \notin X \cup Y \iff x \notin X \text{ e } x \notin Y \qquad x \notin X \cap Y \iff x \notin X \text{ o } x \notin Y \qquad x \notin X \setminus Y \iff x \notin X \text{ o } x \in Y
$$

> ❓ **📝 All'esame: 9 volte, 7 appelli**
>
> - **Leggi di De Morgan**: 29/6/22 A, 12/9/24, 3/2/26 A (3 volte)
> - $(A \setminus B) \cap (C \setminus B) = (A \cap C) \setminus B$: 20/2/25 C, 3/2/26 C
> - $\mathcal P(A \cap B) = \mathcal P(A) \cap \mathcal P(B)$: 4/7/25 A, 29/4/26 (è nel paragrafo 2.7)
> - $(A \cup B) \setminus (A \Delta B) = A \cap B$: 27/3/24 C
> - $B \setminus (A \setminus B) = B$: 20/2/25 A
>
> Tranne l'ultima sono tutte nelle slide, come proprietà o esercizi: vale la pena saperle fare **tutte**.

### $(A \setminus B) \cup (B \setminus A)=(A \cup B) \setminus (A \cap B)$ (s. 62-63)

**Dimostrazione.** ($\subseteq$) Sia $x \in (A \setminus B) \cup (B \setminus A)$. Due casi sono possibili.

- **C1** $x \in A \setminus B$, quindi $x \in A$ e $x \notin B$. Da $x \in A$ segue $x \in A \cup B$; da $x \notin B$ segue $x \notin A \cap B$. Quindi $x \in (A \cup B) \setminus (A \cap B)$.
- **C2** $x \in B \setminus A$, quindi $x \in B$ e $x \notin A$. Da $x \in B$ segue $x \in A \cup B$; da $x \notin A$ segue $x \notin A \cap B$. Quindi $x \in (A \cup B) \setminus (A \cap B)$.

($\supseteq$) Sia $x \in (A \cup B) \setminus (A \cap B)$, cioè $x \in A \cup B$ ma $x \notin A \cap B$. Allora $x$ appartiene ad uno solo dei due insiemi.

- **C1** $x \in A$ e $x \notin B \implies x \in A \setminus B \implies x \in (A \setminus B) \cup (B \setminus A)$.
- **C2** $x \in B$ e $x \notin A \implies x \in B \setminus A \implies x \in (A \setminus B) \cup (B \setminus A)$. ∎

### De Morgan: $(A \cap B)^C=A^C \cup B^C$ (29/6/22 A, 3/2/26 A)

**Dimostrazione.** ($\subseteq$) Sia $x \in (A \cap B)^C$, cioè $x \notin A \cap B$. Allora $x \notin A$ oppure $x \notin B$.

- $x \notin A \implies x \in A^C \implies x \in A^C \cup B^C$
- $x \notin B \implies x \in B^C \implies x \in A^C \cup B^C$

($\supseteq$) Sia $x \in A^C \cup B^C$.

- $x \in A^C \implies x \notin A \implies x \notin A \cap B \implies x \in (A \cap B)^C$
- $x \in B^C \implies x \notin B \implies x \notin A \cap B \implies x \in (A \cap B)^C$ ∎

### De Morgan: $(A \cup B)^C=A^C \cap B^C$ (12/9/24)

**Dimostrazione.** ($\subseteq$) $x \in (A \cup B)^C \implies x \notin A \cup B \implies x \notin A$ e $x \notin B \implies x \in A^C$ e $x \in B^C \implies x \in A^C \cap B^C$.

($\supseteq$) $x \in A^C \cap B^C \implies x \notin A$ e $x \notin B \implies x \notin A \cup B \implies x \in (A \cup B)^C$. ∎

### $(A \setminus B) \cap (C \setminus B)=(A \cap C) \setminus B$ (20/2/25 C, 3/2/26 C)

**Dimostrazione.** ($\subseteq$) $x \in A \setminus B$ e $x \in C \setminus B \implies x \in A$, $x \in C$, $x \notin B \implies x \in A \cap C$ e $x \notin B \implies x \in (A \cap C) \setminus B$.

($\supseteq$) $x \in (A \cap C) \setminus B \implies x \in A$, $x \in C$, $x \notin B \implies x \in A \setminus B$ e $x \in C \setminus B$. ∎

### $(A \cup B) \setminus (A \Delta B)=A \cap B$ (27/3/24 C)

**Dimostrazione.** ($\subseteq$) Sia $x \in A \cup B$ e $x \notin A \Delta B$, cioè $x \notin A \setminus B$ e $x \notin B \setminus A$.

- $x \in A$: poiché $x \notin A \setminus B$, $x \in B$. Quindi $x \in A \cap B$.
- $x \in B$: poiché $x \notin B \setminus A$, $x \in A$. Quindi $x \in A \cap B$.

($\supseteq$) Sia $x \in A \cap B$. Allora $x \in A \cup B$. Inoltre $x \in B \implies x \notin A \setminus B$ e $x \in A \implies x \notin B \setminus A$, quindi $x \notin A \Delta B$. ∎

### $B \setminus (A \setminus B)=B$ (20/2/25 A)

**Dimostrazione.** ($\subseteq$) $x \in B \setminus (A \setminus B) \implies x \in B$.

($\supseteq$) Sia $x \in B$. Se fosse $x \in A \setminus B$ si avrebbe $x \notin B$, contraddizione. Quindi $x \notin A \setminus B$ e $x \in B \setminus (A \setminus B)$. ∎

**Gli altri esercizi della s. 64**: E1 $(A \setminus B) \cup (C \setminus B) = (A \cup C) \setminus B$; E3 $(A \setminus B) \setminus C = A \setminus (B \cup C)$; E4 $A \setminus (B \setminus C) = (A \setminus B) \cup (A \cap B \cap C)$; E5 $(A \setminus C) \cap (B \setminus C) \cap (A \setminus B) = \emptyset$; E8 $A \Delta (B \Delta C) = (A \Delta B) \Delta C$.

> ✅ **✏️ Soluzione**
>
> **E1.** ($\subseteq$) Se $x \in A \setminus B$, allora $x \in A \subseteq A \cup C$ e $x \notin B$. Se $x \in C \setminus B$, allora $x \in C \subseteq A \cup C$ e $x \notin B$. In entrambi i casi $x \in (A \cup C) \setminus B$. ($\supseteq$) Se $x \in A \cup C$ e $x \notin B$, allora $x \in A$, e quindi $x \in A \setminus B$, oppure $x \in C$, e quindi $x \in C \setminus B$. ∎
>
> **E3.** ($\subseteq$) Sia $x \in (A \setminus B) \setminus C$: $x \in A$, $x \notin B$, $x \notin C$. Non stando né in $B$ né in $C$, $x \notin B \cup C$, quindi $x \in A \setminus (B \cup C)$. ($\supseteq$) Sia $x \in A$ con $x \notin B \cup C$, cioè $x \notin B$ e $x \notin C$. Allora $x \in A \setminus B$ e, poiché $x \notin C$, $x \in (A \setminus B) \setminus C$. ∎
>
> **E4.** ($\subseteq$) Sia $x \in A$ con $x \notin B \setminus C$. Se $x \notin B$, allora $x \in A \setminus B$. Se $x \in B$, per non stare in $B \setminus C$ deve essere $x \in C$, quindi $x \in A \cap B \cap C$. ($\supseteq$) Se $x \in A \setminus B$, allora $x \in A$ e $x \notin B$, quindi $x \notin B \setminus C$. Se $x \in A \cap B \cap C$, allora $x \in A$ e $x \in C$, quindi $x \notin B \setminus C$. In entrambi i casi $x \in A \setminus (B \setminus C)$. ∎\
> Attenzione: togliere un insieme "già bucato" restituisce qualcosa, quindi $A \setminus (B \setminus C)$ **non** è $(A \setminus B) \setminus C$. La differenza non è associativa.
>
> **E5.** Per assurdo esista $x$ nell'intersezione. Da $x \in B \setminus C$ segue $x \in B$, da $x \in A \setminus B$ segue $x \notin B$. Contraddizione. ∎
>
> **E8.** Basta mostrare che entrambi i membri contengono gli elementi che stanno in un numero **dispari** dei tre insiemi. Sia $x$ qualunque. $x \in A \Delta (B \Delta C)$ significa che $x$ sta in esattamente uno tra $A$ e $B \Delta C$. Se $x \in A$ e $x \notin B \Delta C$, allora $x$ sta in entrambi $B$ e $C$ oppure in nessuno: in tutto 3 o 1 insiemi. Se $x \notin A$ e $x \in B \Delta C$, sta in uno solo tra $B$ e $C$: in tutto 1. Viceversa, chi sta in 1 o 3 insiemi ricade in uno di questi casi. La descrizione "sta in un numero dispari di insiemi" è simmetrica nei tre, quindi ripetendo il ragionamento con $C$ al posto di $A$ si ottiene la stessa cosa per $(A \Delta B) \Delta C$. ∎

## 2.7 Insieme delle parti

> 📝 **Definizione (s. 65)**
>
> Dato un insieme $T$, consideriamo un insieme i cui elementi sono tutte le parti o sottoinsiemi di $T$. Questo insieme sarà detto **insieme delle parti** di $T$, o anche insieme potenza di $T$, e si indicherà con il simbolo $\mathcal P(T)$ oppure $pow(T)$. Un insieme di insiemi è anche detto **famiglia di insiemi**.

Per $T=\{1,2,3\}$: $\mathcal P(T)=\{\emptyset,\{1\},\{2\},\{3\},\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}\}$.

**Cardinalità** (s. 66): $|T|=n \implies |\mathcal P(T)|=2^n$. Ogni elemento in più raddoppia i sottoinsiemi: quelli di prima, e quelli di prima con l'elemento nuovo. La dimostrazione per induzione (24/2/26 B) è in SD2.

Esempi (s. 67): $\mathcal P(\emptyset)=\{\emptyset\}$ (1 elemento); $\mathcal P(\{\emptyset\})=\{\emptyset,\{\emptyset\}\}$; $\mathcal P(\{a,\{a,b\}\})=\{\emptyset,\{a\},\{\{a,b\}\},\{a,\{a,b\}\}\}$.

> ❓ **📝 All'esame: 6 volte, 6 appelli**
>
> Quattro volte come calcolo (17/2/21, 19/2/21, 4/12/24 B, 9/9/26) e due come dimostrazione di $\mathcal P(A \cap B) = \mathcal P(A) \cap \mathcal P(B)$ (4/7/25 A, 29/4/26). Anche i calcoli si risolvono con quella stessa proprietà.

> ❗ **Proprietà (s. 67-69)**
>
> **P1** $\ \mathcal P(A \cap B)=\mathcal P(A) \cap \mathcal P(B)$ $\qquad$ **P2** $\ \mathcal P(A \cup B) \supset \mathcal P(A) \cup \mathcal P(B)$

**Dimostrazione P1.** ($\subseteq$) Sia $X \in \mathcal P(A \cap B)$, allora $X \subseteq A \cap B$, quindi $X \subseteq A$ e $X \subseteq B$. Allora $X \in \mathcal P(A)$ e $X \in \mathcal P(B)$, da cui $X \in \mathcal P(A) \cap \mathcal P(B)$.

($\supseteq$) Sia $X \in \mathcal P(A) \cap \mathcal P(B)$, allora $X \in \mathcal P(A)$ e $X \in \mathcal P(B)$. Quindi $X \subseteq A$ e $X \subseteq B$, ovvero $X \subseteq A \cap B$, che implica $X \in \mathcal P(A \cap B)$. ∎

**Dimostrazione P2.** ($\supseteq$) Sia $X \in \mathcal P(A) \cup \mathcal P(B)$, allora $X \subseteq A$ oppure $X \subseteq B$. In entrambi i casi $X \subseteq A \cup B$, da cui $X \in \mathcal P(A \cup B)$.

($\neq$) Sia $A=\{1,2\}$ e $B=\{1,3\}$. L'insieme $A \cup B=\{1,2,3\}$ appartiene a $\mathcal P(A \cup B)$ ma non a $\mathcal P(A) \cup \mathcal P(B)$. ∎

(P2 vale con $\supset$ *propria* per **qualche** $A,B$, come nel controesempio. Per tutti gli $A,B$ vale $\supseteq$: se $A \subseteq B$ i due membri coincidono.)

**Esempio (4/12/2024 B): $A=\{1,2,3,4\}$, $B=\{3,4,5\}$, $|\mathcal P(A) \cup \mathcal P(B)|$?**

$$
|\mathcal P(A)|+|\mathcal P(B)|-|\mathcal P(A \cap B)|=2^4+2^3-2^2=\mathbf{20}
$$

(non $2^{|A \cup B|}=32$). Il 9/9/2026, $A=\{1,2,3\}$ e $B=\{3,4,5\}$: $8+8-2=\mathbf{14}$.

**Esempio (17/2/2021): $A=\{1,2,3\}$, $B=\{2,3,4\}$, $|\mathcal P(A) \setminus \mathcal P(B)|$?** $|\mathcal P(A)|-|\mathcal P(A \cap B)|=8-4=\mathbf 4$.

**Esempio (19/2/2021): $A=\{1\}$, $B=pow(A)$, $C=pow(B)$; $\{1\} \in C$?** $B=\{\emptyset,\{1\}\}$, $C=\{\emptyset,\{\emptyset\},\{\{1\}\},\{\emptyset,\{1\}\}\}$. Quindi $\{\{1\}\} \in C$ ma $\{1\} \notin C$: **no**.

## 2.8 Famiglie infinite di insiemi

Una famiglia di insiemi che ha un numero infinito di elementi è una **famiglia infinita**, altrimenti è **finita**; la cardinalità degli elementi non c'entra. (s. 71) $\{P,D\}$ (pari e dispari) è finita; $\{P_1,P_2,\dots\}$ con $P_i=\{2^1,\dots,2^i\}$ è infinita.

> 📝 **Definizione (s. 72-73)**
>
> Sia $\mathcal F$ una famiglia qualunque di insiemi, possibilmente infinita.
>
> $$
> \bigcup_{X \in \mathcal F} X=\{x : \exists X,\ X \in \mathcal F \text{ e } x \in X\} \qquad \bigcap_{X \in \mathcal F} X=\{x : \forall X \in \mathcal F,\ x \in X\}
> $$

Per i $P_i$: $\bigcup P_i=\{2^k : k \geq 1\}$, $\ \bigcap P_i=\{2\}$.

## 2.9 Insiemi chiusi e chiusura

> 📝 **Definizione (s. 74)**
>
> Sia dato un insieme $U$ ed una operazione definita su uno o più elementi di $U$. Se l'operazione può essere definita o completata all'interno di $U$ allora diciamo che $U$ è **chiuso** rispetto a tale operazione.

$\mathbb N$ è chiuso rispetto alla somma, non alla sottrazione ($2-5 \notin \mathbb N$). $\{1,2,3\}$ non è chiuso rispetto al mcm ($mcm(2,3)=6$), $\{1,2,3,6\}$ sì. (s. 74-75)

> 📝 **Definizione (s. 76)**
>
> Sia $\mathcal F$ una famiglia di insiemi.
>
> - $\mathcal F$ è **chiusa rispetto all'unione** se per ogni coppia di insiemi $X$ e $Y$ appartenenti a $\mathcal F$ anche $X \cup Y$ appartiene a $\mathcal F$.
> - $\mathcal F$ è **chiusa rispetto all'intersezione** se per ogni coppia di insiemi $X$ e $Y$ appartenenti a $\mathcal F$ anche $X \cap Y$ appartiene a $\mathcal F$.

Es.: $\{\{1,2,3\},\{1,2\},\{1,3\}\}$ è chiusa rispetto a $\cup$ ma non a $\cap$: $\{1,2\} \cap \{1,3\}=\{1\} \notin \mathcal F$. $\{\{1,2\},\{1,3\},\{1\}\}$ è chiusa rispetto a $\cap$.

> ❓ **📝 All'esame: 9 volte, 8 appelli**
>
> - **Calcolare la chiusura** di una famiglia: 17/2/21, 20/2/24 B, 31/1/25 B, 30/3/26, 29/9/26 (5 volte, spesso sia $\cup$ sia $\cap$)
> - **Definizione** di famiglia chiusa, con esempio: 12/9/24, 31/1/25 A
> - **Dimostrare** il teorema su $\mathcal F^C$: 29/6/22 B (solo un verso), 27/3/24 B

**Famiglia complemento** rispetto ad $U$ (s. 77): $\mathcal F^C=\{X^C : X \in \mathcal F\}$, e $(\mathcal F^C)^C=\mathcal F$. Si complementa ogni insieme *dentro* $\mathcal F$: con $U=\{1,2,3\}$ e $\mathcal F=\{\{1\},\{1,2\}\}$, $\mathcal F^C=\{\{2,3\},\{3\}\}$.

> ❗ **Teorema (s. 77-78)**
>
> La famiglia $\mathcal F$ è chiusa rispetto all'unione (risp. intersezione) se e solo se la famiglia $\mathcal F^C$ è chiusa rispetto all'intersezione (risp. unione).

**Dimostrazione.** ($\Rightarrow$) Sia $\mathcal F$ chiusa rispetto all'unione e siano $X,Y \in \mathcal F^C$. Esistono allora $A,B \in \mathcal F$ tali che $X=A^C$ e $Y=B^C$. Quindi

$$
X \cap Y=A^C \cap B^C=(A \cup B)^C \quad\text{(De Morgan)}
$$

Poiché $A \cup B \in \mathcal F$, si ha $(A \cup B)^C \in \mathcal F^C$, cioè $X \cap Y \in \mathcal F^C$.

($\Leftarrow$) Sia $\mathcal F^C$ chiusa rispetto all'intersezione e siano $A,B \in \mathcal F$. Allora $A^C,B^C \in \mathcal F^C$ e quindi $A^C \cap B^C \in \mathcal F^C$. Ma per De Morgan $A^C \cap B^C=(A \cup B)^C$, quindi $A \cup B \in \mathcal F$. ∎

> 📝 **Definizione: chiusura (s. 79)**
>
> Definiamo **chiusura** di $\mathcal F$ rispetto a $*$ la più piccola famiglia $\mathcal F_* \supseteq \mathcal F$ tale che $\mathcal F_*$ è chiusa rispetto a $*$. Contiene tutti e soli gli insiemi di $\mathcal F$ ed inoltre tutti gli elementi che si possono ottenere applicando l'operazione $*$ a 2 o più elementi di $\mathcal F$:
>
> $$
> \mathcal F_\cup=\Big\{\bigcup_{X \in \mathcal F'} X : \mathcal F' \subseteq \mathcal F,\ \mathcal F' \neq \emptyset\Big\} \qquad \mathcal F_\cap=\Big\{\bigcap_{X \in \mathcal F'} X : \mathcal F' \subseteq \mathcal F,\ \mathcal F' \neq \emptyset\Big\}
> $$

**Esempio** (s. 80). $\mathcal F=\{\{1,2,3\},\{1,2\},\{1,3\},\{2,4\}\}$: la chiusura rispetto a $\cup$ è $\mathcal F \cup \{\{1,2,3,4\},\{1,2,4\}\}$. Aggiungendo anche $\{1,3,4\}$ la famiglia resta chiusa ma **non è la chiusura**: $\{1,3,4\}$ non si ottiene come unione di elementi di $\mathcal F$.

**Algoritmo iterativo** (s. 81), con $m=|\mathcal F|$:

1. $\mathcal F_1=\mathcal F$
2. per $i=2,\dots,m$: $\ \mathcal F_i=\{X \cup Y : X \in \mathcal F,\ Y \in \mathcal F_{i-1}\}$
3. $\mathcal F_\cup=\bigcup_{i=1}^m \mathcal F_i$

Analogamente per $\cap$. A mano ci si ferma al primo giro senza insiemi nuovi.

**1 (30/3/2026): $\mathcal F=\{\{a,b\},\{b,c\},\{c,d\},\{a,b,d\}\}$.**

| Coppia | Unione | Intersezione |
| --- | --- | --- |
| $\{a,b\},\{b,c\}$ | $\{a,b,c\}$ | $\{b\}$ |
| $\{a,b\},\{c,d\}$ | $\{a,b,c,d\}$ | $\emptyset$ |
| $\{a,b\},\{a,b,d\}$ | $\{a,b,d\}$, c'era già | $\{a,b\}$, c'era già |
| $\{b,c\},\{c,d\}$ | $\{b,c,d\}$ | $\{c\}$ |
| $\{b,c\},\{a,b,d\}$ | $\{a,b,c,d\}$ | $\{b\}$ |
| $\{c,d\},\{a,b,d\}$ | $\{a,b,c,d\}$ | $\{d\}$ |

Il secondo giro non dà insiemi nuovi. Quindi

$$
\mathcal F_\cup=\mathcal F \cup \{\{a,b,c\},\{b,c,d\},\{a,b,c,d\}\}\ (7) \qquad \mathcal F_\cap=\mathcal F \cup \{\emptyset,\{b\},\{c\},\{d\}\}\ (8)
$$

**2 (31/1/2025 B): $\mathcal F_\cap$ di $\{\{1,3,4\},\{1,2\},\{2,3\},\{3,4\}\}$.** Intersezioni: $\{1\},\{3\},\{3,4\},\{2\},\emptyset,\{3\}$. $\ \mathcal F_\cap=\mathcal F \cup \{\emptyset,\{1\},\{2\},\{3\}\}$, 8 insiemi. **Non dimenticare $\emptyset$.**

**3 (29/9/2026): $\{\{1,2\},\{1,3\},\{1,4\},\{2,3\},\{2,4\}\}$.**

- $\mathcal F_\cup=\mathcal F \cup \{\{1,2,3\},\{1,2,4\},\{1,3,4\},\{2,3,4\},\{1,2,3,4\}\}$: **10** insiemi ($\{3,4\}$ non si ottiene)
- $\mathcal F_\cap=\mathcal F \cup \{\emptyset,\{1\},\{2\},\{3\},\{4\}\}$: **10** insiemi

**4 (17/2/2021): $|\mathcal F_\cup|$ per $\{\{1,2\},\{3,4\},\{5,6\}\}$.** Insiemi disgiunti $\implies$ sottofamiglie diverse danno unioni diverse: $2^3-1=\mathbf 7$. In generale $|\mathcal F_\cup| \leq 2^m-1$.

**Esercizi** (s. 82), con $U=\{1,\dots,10\}$, chiusure rispetto a unione e intersezione di:

1. $\{\{1,2,3\},\{4,5,6\},\{7,8\},\{9,10\},\{1,4,5\},\{2,6,8\},\{3,5\},\{1,10\}\}$
2. $\{\{1,2\},\{1,3,4\},\{4,5,6\},\{6,7,8\},\{8,9,10\},\{5,8,9\}\}$
3. $\{\{1,2\},\{2,3,4\},\{4,5\},\{5,6\},\{3,8,9\},\{6,9\},\{7,8\},\{7,10\}\}$

> ✅ **✏️ Soluzione**
>
> Insiemi da **aggiungere** per la chiusura rispetto all'intersezione:
>
> 1. $\emptyset, \{1\},\{2\},\{3\},\{5\},\{6\},\{8\},\{10\},\{4,5\}$. Totale 17 insiemi.
> 2. $\emptyset, \{1\},\{4\},\{5\},\{6\},\{8\},\{8,9\}$. Totale 13 insiemi.
> 3. $\emptyset, \{2\},\{3\},\{4\},\{5\},\{6\},\{7\},\{8\},\{9\}$. Totale 17 insiemi.
>
> Le chiusure rispetto all'unione hanno 112, 51 e 135 insiemi (contati al computer): a mano è un conto lungo, all'esame le famiglie hanno 4 o 5 insiemi.

## 2.10 Partizioni

> 📝 **Definizione: partizione (s. 83) — chiesta 2 volte (4/12/24 A, 24/2/26 A)**
>
> Una famiglia di insiemi $\mathcal F$ è una **partizione** dell'insieme $U$ se gli elementi di $\mathcal F$ sono sottoinsiemi di $U$, dette anche parti, classi o blocchi della partizione, che "coprono" $U$ senza sovrapporsi. Formalmente:
>
> - per ogni $X \in \mathcal F$ si ha che $X \subseteq U$ (e $X \neq \emptyset$, s. 106);
> - $\bigcup_{X \in \mathcal F} X=U$;
> - per ogni $X,Y \in \mathcal F$, $X \neq Y$, si ha $X \cap Y=\emptyset$.

La condizione $X \neq \emptyset$ manca alla s. 83 ma c'è alla s. 106 e nella soluzione del 4/12/24: scrivetela. Es. (mesi per durata): $\{\{1,3,5,7,8,10,12\},\{2\},\{4,6,9,11\}\}$.

## 2.11 Coppie ordinate e insieme prodotto

Nella **coppia ordinata** $(x,y)$ conta l'ordine: $(x,y)=(x',y') \iff x=x'$ e $y=y'$. È diversa dall'insieme $\{x,y\}$. (s. 84)

> 📝 **Definizione (s. 85)**
>
> Siano dati due insiemi non vuoti $A$ e $B$. Diremo **insieme prodotto** di $A$ per $B$, e lo indicheremo con $A \times B$, l'insieme di tutte le coppie ordinate $(x,y)$ con $x \in A$ e $y \in B$:
>
> $$
> A \times B=\{(x,y) : x \in A \text{ e } y \in B\} \qquad |A \times B|=|A| \cdot |B|
> $$

Si estende a terne e $n$-uple: $A \times B \times C$, $\mathbb R^2$ (piano cartesiano), $\mathbb R^n$. (s. 86-87)

**Esempio (31/1/2025 A): $|A|=3$, $|B|=4$; quanti sottoinsiemi di 2 elementi ha $A \times B$?** $|A \times B|=12$, $\ \binom{12}2=\mathbf{66}$.

## 2.12 Paradosso di Russell

> ❓ **📝 All'esame: 3 volte (20/2/24 A, 4/7/25 A, 24/2/26 B)**
>
> Sempre *descrivere il paradosso di Russell*. Servono: la definizione di $S$, la domanda "$S \in S$?", **entrambi** i rami e, per completezza, come si evita.

Se si assume che una qualunque "proprietà" possa definire un insieme, si può costruire l'insieme di tutti gli insiemi che non appartengono a se stessi (s. 89-90):

$$
S=\{A : A \text{ è un insieme, e } A \notin A\}
$$

**Domanda: $S \in S$?**

- **Sì**: $S \in S \implies$ (definizione di $S$) $S \notin S$. Contraddizione.
- **No**: $S \notin S \implies$ (definizione di $S$) $S \in S$. Contraddizione.

Entrambe le risposte portano ad una contraddizione.

**Come evitarlo** (s. 91): si impone che l'insieme definito da un predicato sia sottoinsieme di un insieme conosciuto $U$: $S=\{A : A \subseteq U,\ A \notin A\}$. Il paradosso si evita assumendo $S \not\subseteq U$: in tal caso $S \notin S$ perché manca la prima condizione, senza contraddizione. (Nella slide è scritto $A \in A$: è un refuso.)

---

# 3. Relazioni e funzioni

## 3.1 Relazioni binarie

> 📝 **Definizione (s. 93)**
>
> Sia $U$ un insieme non vuoto. Con il termine **relazione (binaria)** indichiamo un predicato in 2 variabili definito sugli elementi di $U \times U$, ovvero un insieme $R \subseteq U \times U$. L'insieme $\{(x,y) : (x,y) \in U \times U \text{ e } R(x,y)\}$ viene detto **grafico** della relazione.

Scriviamo indifferentemente $R(x,y)$ oppure $(x,y) \in R$. Es.: $<$ su $\{1,2,3\}$ è $\{(1,2),(1,3),(2,3)\}$. Allo stesso modo si definisce una relazione su $A \times B$.

## 3.2 Funzioni

> 📝 **Definizione (s. 94, 96)**
>
> Una relazione $f$ definita su $A \times B$ si dice **funzione** di $A$ (dominio) in $B$ (codominio), se per ogni $x \in A$ esiste uno ed uno solo $y \in B$ tale che $(x,y) \in f$. Tale $y$ si indica con $f(x)$.
>
> Dato $X \subseteq A$ si dice **immagine** di $X$: $f(X)=\{y : y \in B \text{ e } (\exists x \in X)\ f(x)=y\}$.

- **Applicazione identica** $I_A : A \to A$, $f(x)=x$. **Proiezioni canoniche**: $A \times B \to A$, $f(x,y)=x$; $A \times B \to B$, $f(x,y)=y$. (s. 95)
- Funzione **costante**: $\forall x,y \in A$, $f(x)=f(y)$. (s. 96)

> 📝 **Definizione (s. 97-99)**
>
> Data un'applicazione $f : A \to B$:
>
> - se l'immagine $f(A)=B$ allora la funzione si dice **surgettiva**;
> - se porta punti distinti su punti distinti allora si dice **iniettiva**. Formalmente $\forall x,y \in A$, se $x \neq y$, allora $f(x) \neq f(y)$;
> - si dice **biiettiva** (o anche corrispondenza biunivoca) se è sia iniettiva che surgettiva.

> ❓ **📝 All'esame: 4 volte, 4 appelli**
>
> - definizione di surgettiva, con un esempio e un controesempio: 31/1/25 C
> - $x \mapsto x^2$ da $\mathbb R^+$ a $\mathbb R$ e da $\mathbb R$ a $\mathbb R^+$, iniettiva o surgettiva?: 4/7/25 B
> - $f(n)=2n$ da $\mathbb N$ ai naturali pari, di quali proprietà gode?: 24/2/26 B
> - se esiste $f: A \to B$ iniettiva allora $|A| \le |B|$: 21/7/26 (paragrafo 3.3)
>
> Il *conteggio* delle funzioni iniettive, altre volte richiesto, è in SD3.

Per dimostrarle: iniettiva $\rightsquigarrow$ $f(x)=f(y) \implies x=y$ (contrapposta); surgettiva $\rightsquigarrow$ dato $y \in B$ si esibisce $x$ con $f(x)=y$. Per negarle basta un controesempio.

**Esempio (24/2/2026 B; s. 99): $f(n)=2n$ da $\mathbb N$ ai naturali pari.**

- *Iniettiva*: $f(n)=f(m) \implies 2n=2m \implies n=m$.
- *Surgettiva*: ogni naturale pari è $2m$ con $m \in \mathbb N$, e $f(m)=2m$.

Quindi è biiettiva.

**Esempio (4/7/2025 B; s. 100): $x \mapsto x^2$.**

| Definita da → a | Iniettiva | Surgettiva |
| --- | --- | --- |
| $\mathbb R \to \mathbb R$ | no, $f(-1)=f(1)$ | no, $-1$ non è raggiunto |
| $\mathbb R^+ \to \mathbb R$ | **sì** | **no** |
| $\mathbb R \to \mathbb R^+$ | **no** | **sì** |
| $\mathbb R^+ \to \mathbb R^+$ | sì | sì: è una biiezione |

- $\mathbb R^+ \to \mathbb R$: $x^2=y^2 \implies (x-y)(x+y)=0 \implies x=y$ (essendo $x,y \geq 0$), iniettiva. $-1$ non ha controimmagine, non surgettiva.
- $\mathbb R \to \mathbb R^+$: $f(1)=f(-1)$, non iniettiva. Dato $y \geq 0$, $f(\sqrt y)=y$, surgettiva.

(Si intende $0 \in \mathbb R^+$, altrimenti $f(0)$ non starebbe nel codominio.)

Altri esempi: le proiezioni canoniche sono surgettive; $f(n)=n+1$ su $\mathbb N$ è iniettiva e non surgettiva (0 non è raggiunto).

## 3.3 Cardinalità tramite biiezioni

> 📝 **Definizione (s. 101)**
>
> Sia $n$ un numero naturale maggiore di 0 e sia $I_n=\{0,1,\dots,n-1\}$. Si dice che un insieme $X$ è **finito** se esiste un $n \in \mathbb N$ tale che $X$ si possa mettere in corrispondenza biunivoca con $I_n$; in questo caso si dice che $X$ ha numero cardinale $n$ e si scrive $c(X)=n$ oppure $|X|=n$. Se non esiste alcun $n$ per cui questo è possibile, si dice che $X$ è **infinito**.

> ❗ **Teorema (s. 102) — chiesto con dimostrazione il 21/7/2026**
>
> Se $A$ e $B$ sono due insiemi finiti ed esiste una funzione iniettiva $f : A \to B$ allora $|A| \leq |B|$.

**Dimostrazione.** Consideriamo l'immagine $f(A) \subseteq B$. Ogni elemento di $f(A)$ è l'immagine di uno ed un solo elemento di $A$, poiché $f$ è iniettiva. Quindi in $f(A)$ ci sono tanti elementi quanti ce ne sono in $A$, e

$$
|A|=|f(A)| \leq |B|. \qquad ∎
$$

Contrapposta: $|A|>|B| \implies$ nessuna $f : A \to B$ è iniettiva. È il principio dei cassetti.

## 3.4 Relazioni di equivalenza

Formalizzano l'idea di oggetti "uguali rispetto a qualcosa" (stesso resto, stesso mese di nascita).

> 📝 **Definizione (s. 103)**
>
> Sia dato un insieme $U$. Diremo che una relazione $R(x,y)$ definita in $U \times U$ è:
>
> - **Riflessiva**: se $\forall x \in U$ risulta vero $R(x,x)$;
> - **Simmetrica**: se $\forall x,y \in U$ se $R(x,y)$ è vero allora anche $R(y,x)$ è vero;
> - **Transitiva**: se $\forall x,y,z \in U$ se $R(x,y)$ e $R(y,z)$ sono vere, allora $R(x,z)$ è vero.
>
> Una relazione che sia riflessiva, simmetrica e transitiva si dice **relazione di equivalenza**.

> 📝 **Definizione: classe di equivalenza e insieme quoziente (s. 104, 106)**
>
> Data una relazione di equivalenza in $U$ e preso un $x \in U$, indichiamo con $[x]$ l'insieme di tutti gli elementi di $U$ equivalenti a $x$, ovvero $[x]=\{y \in U : x \approx y\}$. Chiamiamo $[x]$ la **classe di equivalenza** di $x$.
>
> Una relazione di equivalenza $R$ individua una partizione $\mathcal F$ su $U$ (la famiglia di tutte le classi di equivalenza) che viene detta **Insieme Quoziente** di $U$ rispetto alla relazione $R$ e viene indicata col simbolo $U/R$.

> ❓ **📝 All'esame: 5 volte, 5 appelli**
>
> - definizione di equivalenza e di insieme quoziente: 27/3/24 C, 3/2/26 D
> - dimostrare che una relazione data è di equivalenza: 16/4/25
> - **due classi con un elemento in comune coincidono**: 4/7/25 B, 21/7/26
>
> Le classi di congruenza modulo $m$, che ne sono l'esempio principale, sono chieste nella seconda parte (SD2).

**Esempio (16/4/2025): su $\mathbb N$, $R(x,y) \iff x+y$ è pari.**

- *Riflessiva*: $x+x=2x$ è pari.
- *Simmetrica*: $x+y=y+x$.
- *Transitiva*: $x+y=2h$, $y+z=2k \implies x+z=2h+2k-2y=2(h+k-y)$, pari. ∎

Le classi sono i pari e i dispari: $\mathbb N/R=\{[0],[1]\}$.

> ❗ **Teorema (s. 105)**
>
> Due classi di equivalenza o sono disgiunte o coincidono.

**Dimostrazione.** Siano $[x]$ e $[z]$ due classi di equivalenza e supponiamo che esse abbiano un elemento $w$ in comune: pertanto è $w \approx x$ e $w \approx z$. Allora, per la proprietà (simmetrica e) transitiva, è $x \approx z$.

Sia ora $y \in [x]$, cioè $y \approx x$. Per la proprietà transitiva è $y \approx z$, cioè $y \in [z]$. Quindi $[x] \subseteq [z]$. Analogamente si dimostra che $[z] \subseteq [x]$: se $y \approx z$, da $z \approx x$ segue $y \approx x$. Quindi $[x]=[z]$. ∎

(La slide cita solo la transitiva, ma per passare da $w \approx x$ a $x \approx w$ serve la simmetrica: nominatela.)

**Equivalenze e partizioni** (s. 106-107)

- *Equivalenza → partizione*: le classi sono non vuote e coprono $U$ perché $x \in [x]$; classi diverse sono disgiunte per il teorema.
- *Partizione → equivalenza*: $x \approx y$ se e solo se $x$ e $y$ appartengono ad un medesimo elemento di $\mathcal F$. Allora $\mathcal F=U/R$.
- **Applicazione canonica sul quoziente**: $U \to U/R$, $x \mapsto [x]$. È surgettiva.

L'esempio principale è la congruenza modulo $m$: classi resto.

## 3.5 Relazioni d'ordine

> 📝 **Definizioni (s. 108-110)**
>
> - Si dice **preordinamento** (o **preordine**) una relazione binaria assegnata in un insieme che goda della proprietà riflessiva e transitiva.
> - Si dice che una relazione binaria $R$ in un insieme $U$ è **antisimmetrica** se $\forall x, \forall y \in U$ si ha che: $(R(x,y) \text{ e } R(y,x)) \to x=y$. In altre parole il sussistere di entrambe le relazioni è possibile solo quando $x$ e $y$ coincidono.
> - Si dice **ordinamento** un preordinamento che goda anche della proprietà antisimmetrica. Pertanto un ordinamento è una relazione che gode della proprietà riflessiva, antisimmetrica e transitiva.
> - Un insieme su cui è definita una relazione di pre-ordine si dice **pre-ordinato**; se è definita una relazione d'ordine si dice **ordinato**. Si pone $x<y$ se $x \leq y$ e $x \neq y$.

> ❓ **📝 All'esame: 6 volte, 6 appelli**
>
> Definizione di **antisimmetrica**, con esempio (17/2/21, 24/2/26 A, 9/9/26); definizione di **preordine**, con esempio (31/1/25 C, 4/7/25 C); definizione di **massimale** (19/2/21).

Esempi da dare:

- **antisimmetrica**: $\leq$ sui reali ($x \leq y$ e $y \leq x \implies x=y$); $\subseteq$ su $pow(E)$.
- **preordine**: ogni equivalenza; $\leq$; $\subseteq$. Né equivalenza né ordine: "$x$ ha almeno tanti anni quanti $y$" (due coetanei diversi sono in relazione nei due versi).
- *Antisimmetrica non è la negazione di simmetrica*: $=$ è entrambe le cose; $\{(1,2),(2,1),(1,3)\}$ nessuna delle due.

> 📝 **Definizione: massimi e minimi (s. 111)**
>
> Un elemento $M$ di un insieme ordinato $U$ si dice **massimo** se per ogni $x \in U$ si ha $x \leq M$. Si dice invece **massimale** se non vi è alcun elemento di $U$ che lo supera.
>
> Un elemento $m$ di un insieme ordinato $U$ si dice **minimo** se per ogni $x \in U$ si ha $m \leq x$. Si dice invece **minimale** se non vi è alcun elemento di $U$ ad esso inferiore.

- Massimo $\implies$ massimale, non viceversa. I massimali possono essere più di uno, il massimo no: $M \leq M'$ e $M' \leq M \implies M=M'$ per antisimmetria. (s. 112)
- Es.: in $\{\{1\},\{2\},\{1,2\},\{3\}\}$ con $\subseteq$ i massimali sono $\{1,2\}$ e $\{3\}$, i minimali $\{1\},\{2\},\{3\}$; non ci sono né massimo né minimo.

> 📝 **Definizione: ordinamento totale (s. 113)**
>
> Un ordinamento $\leq$ definito in un insieme $U$ si dice **totale** o **lineare** se per ogni coppia $(x,y)$ di elementi di $U$ si ha $x \leq y$ oppure $y \leq x$. Altrimenti si dirà **parziale**.

$\leq$ sui numeri è totale. $\subseteq$ su $pow(U)$ è parziale se $|U|>1$: $\{1\}$ e $\{2\}$ non sono confrontabili. Un sottoinsieme $T$ di un insieme ordinato $U$ è ordinato con l'ordinamento subordinato da $U$.

## 3.6 Rappresentazione di insiemi finiti di interi

$A \subseteq I_m=\{0,\dots,m-1\}$, $|A|=n$. (s. 114-116)

|  | Struttura | Spazio | Verificare $x \in A$ |
| --- | --- | --- | --- |
| **Binaria** | array $X$ di $m$ bit, $X[i]=1 \iff i \in A$ | $m$ | tempo costante |
| **Estesa** | array o lista $Y$ con gli $n$ elementi | $n$ | lineare; logaritmico se l'array è ordinato |

Per $A=\{10,3,99\}$: 100 posizioni contro 3. I sottoinsiemi di $U=I_n$ corrispondono ai numeri binari di $|U|$ bit, quindi $|pow(U)|=2^{|U|}$. (s. 117)

## 3.7 Esercizi sulle relazioni

(s. 118-119) *Dimostrare le risposte positive, giustificare le negative con un controesempio.*

- **E1-E3** Se $R$ ed $S$ sono entrambe riflessive (E1), simmetriche (E2), transitive (E3), lo sono $R \cap S$ e $R \cup S$?
- Riflessive, simmetriche, transitive? **E4** cittadini italiani, "$x$ vive a meno di 10 km da $y$"; su $\mathcal P(U)$: **E5** "$X$ e $Y$ sono disgiunti", **E6** "$X$ e $Y$ hanno intersezione non vuota", **E7** "$|X \setminus Y| \geq |Y \setminus X|$".

> ✅ **✏️ Soluzione**
>
> **E1.** Sì a entrambe. Per ogni $x$ la coppia $(x,x)$ sta in $R$ e in $S$, quindi sta sia nell'intersezione sia nell'unione. ∎
>
> **E2.** Sì a entrambe. Se $(x,y) \in R \cap S$, allora $(y,x) \in R$ e $(y,x) \in S$ per simmetria di ciascuna, quindi $(y,x) \in R \cap S$. Se $(x,y) \in R \cup S$, sta in almeno una delle due, e per simmetria di quella ci sta anche $(y,x)$, che quindi è nell'unione. ∎
>
> **E3.** Intersezione sì: se $(x,y)$ e $(y,z)$ stanno in $R \cap S$, allora $(x,z) \in R$ e $(x,z) \in S$ per transitività di ciascuna. ∎ Unione **no**: $R=\{(1,2)\}$ e $S=\{(2,3)\}$ sono transitive (non ci sono catene da completare), ma $R \cup S$ contiene $(1,2)$ e $(2,3)$ e non $(1,3)$. La catena usa una coppia di $R$ e una di $S$, e nessuna delle due ipotesi la copre.
>
> **E4.** Riflessiva (distanza 0) e simmetrica. **Non** transitiva: tre persone su una strada ai km 0, 8 e 16.
>
> **E5.** **Non** riflessiva: se $X \neq \emptyset$, $X \cap X = X \neq \emptyset$. Simmetrica, perché $X \cap Y = Y \cap X$. **Non** transitiva: $X=\{1\}$, $Y=\{2\}$, $Z=\{1\}$.
>
> **E6.** **Non** riflessiva, per colpa del vuoto: $\emptyset \cap \emptyset = \emptyset$. Simmetrica. **Non** transitiva: $X=\{1\}$, $Y=\{1,2\}$, $Z=\{2\}$.
>
> **E7.** Poiché $|X \setminus Y| = |X|-|X \cap Y|$ e $|Y \setminus X| = |Y|-|X \cap Y|$, la condizione equivale a $|X| \geq |Y|$. Quindi è riflessiva e transitiva ma **non** simmetrica ($X=\{1\}$, $Y=\emptyset$). È un preordine e non un ordine: $\{1\}$ e $\{2\}$ sono in relazione nei due versi e sono diversi.

---

# 4. Il problema dell'Hitting Set

*(Mai uscito nei 38 compiti.)*

> 📝 **Definizioni (s. 121-122)**
>
> Siano $U$ un insieme finito, $H \subseteq U$, e sia $\mathcal A$ una famiglia di sottoinsiemi di $U$ tutti diversi dall'insieme vuoto. Diciamo che $H$ è un **hitting set (HS)** per $\mathcal A$ se e solo se per ogni $A \in \mathcal A$ si ha $A \cap H \neq \emptyset$.
>
> - Se $H$ è un hitting set e per ogni $x \in H$ l'insieme $H \setminus \{x\}$ non è un hitting set, diciamo che $H$ è un hitting set **minimale**.
> - Se $H$ è un hitting set tale che $|H|=\min\{|K| : K \text{ è un hitting set per } \mathcal A\}$ allora $H$ è un hitting set **minimo**.

Minimo $\implies$ minimale, non viceversa.

**Esempio.** $\mathcal A=\{\{a,b,c\},\{a,d,e\},\{b,c,d\},\{c,d,e\}\}$. $\{a,b,c\}$ è HS non minimale ($\{a,c\}$ è HS). $\{b,c\}$ e $\{d,e\}$ non sono HS. $\{a,c\}$ è **minimo**: nessun elemento da solo sta in tutti gli insiemi.

**Complessità** (s. 123-124). Provare tutti i sottoinsiemi non vuoti: $2^{|U|}-1$. Con $|U|=100$ circa $1{,}26 \cdot 10^{30}$, cioè circa 40 mila miliardi di anni a un miliardo al secondo. Il problema è **NP-hard** (intrattabile): non si conoscono soluzioni con un numero di operazioni polinomiale.

**Casi particolari** (s. 125)

- Insiemi di $\mathcal A$ tutti disgiunti: si prende un elemento da ognuno.
- $n$ insiemi di $\mathcal A$ a due a due disgiunti $\implies$ ogni HS ha almeno $n$ elementi.
- $\{\{a,b,c\},\{a,d,e\},\{c,d\},\{c,d,e\},\{d\},\{e\}\}$: $d,e$ obbligati, $\{d,e\}$ non interseca $\{a,b,c\}$, quindi $\{a,d,e\}$ è minimo.

**Algoritmo greedy** (s. 126): scegli l'elemento che appartiene al maggior numero di insiemi, elimina gli insiemi colpiti, ripeti. Non sempre dà il minimo (s. 127): in $\{\{a,b,e\},\{a,b,f\},\{b,d\},\{a,c,f\},\{a,c,e\},\{c,e,f\}\}$ sceglie $a$ (4 insiemi), restano $\{b,d\}$ e $\{c,e,f\}$ e si ottiene per esempio $\{a,d,f\}$, minimale ma non minimo. Minimo: $\{b,c\}$.

**Esercizi** (s. 128): trovare un HS minimo per le tre famiglie degli esercizi del paragrafo 2.9.

> ✅ **✏️ Soluzione**
>
> Il metodo è in due mosse: si cercano insiemi a due a due disgiunti, che danno il numero minimo di elementi necessari, e poi si esibisce un HS con proprio quel numero di elementi.
>
> 1. $\{1,2,3\},\{4,5,6\},\{7,8\},\{9,10\}$ sono disgiunti: ne servono almeno 4, e $\{3,5,8,10\}$ è un HS.
> 2. $\{1,2\},\{4,5,6\},\{8,9,10\}$ sono disgiunti: ne servono almeno 3, e $\{1,5,8\}$ è un HS.
> 3. $\{1,2\},\{4,5\},\{6,9\},\{7,8\}$ sono disgiunti: ne servono almeno 4, e $\{2,5,7,9\}$ è un HS (è l'unico con 4 elementi).

---

Prossima parte: SD2 - Teoria dei Numeri
