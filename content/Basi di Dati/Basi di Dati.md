---
title: "Basi di Dati"
---

**Stato:** In corso · **Esame:** 2026-12-22 · [Originale su Notion](https://app.notion.com/p/3f3479f394d48023a4c8d1b17ea7fa0f)

> 📚 **Versione manuale:** [[Basi di Dati (manuale)]]

Canale di Comunicazione: moodle

Esame: Prova Scritta + Progetto

Itinere:

[SQL Query Simulator - Test & Execute SQL Queries Online \| Sqlism](https://sqlism.com/tools/sql-query-simulator)

---

# Parte 1 – Modello relazionale e algebra

Fonte: slide dei proff. Pulvirenti, Alaimo, Micale, lezioni 1, 2, 3, 4, 6, più l'esercitazione 1. Tra parentesi la slide: (L3 s. 12) = lezione 3, slide 12.

Parti: **1. Modello relazionale e algebra** · BD2 - SQL Interrogazioni · BD3 - SQL Definizione, Viste e Trigger

> ℹ️ **Come sono contate le ricorrenze**
>
> I compiti con domande su algebra o SQL da dicembre 2021 a luglio 2026, contando separatamente le versioni con schema diverso: **23 compiti**. Lo schema è sempre lo stesso: si dà una base di dati, si chiedono le chiavi, 1-2 query in algebra, 1-2 in SQL e un vincolo o trigger.

| Cosa chiedono | Compiti (su 23) | Dove |
| --- | --- | --- |
| Chiavi primarie ed esterne | **22** | 2.6 |
| Algebra: "**tutti**" (divisione) | **18** | 4.6 |
| Vincolo, asserzione o trigger | **18** | BD3 - SQL Definizione, Viste e Trigger |
| Algebra: **massimo / minimo**, anche per gruppo | **16** | 5.2 |
| Algebra: "**non**", "**mai**", "**solo**" (differenza) | **10** | 5.1 |
| SQL: confronto con la media | 7 | BD2 - SQL Interrogazioni |
| SQL: massimo di un conteggio o di una somma | 6 | BD2 - SQL Interrogazioni |
| SQL: "tutti" (doppio `NOT EXISTS`) | 5 | BD2 - SQL Interrogazioni |

Nei compiti del 2026 questa parte vale 15 punti: 1 per le chiavi, 7 per l'algebra, 7 per l'SQL.

---

# 1. Introduzione

## 1.1 Basi di dati e DBMS

> 📝 **Definizione (L1 s. 14)**
>
> **Base di dati**: un insieme organizzato di dati, che esistono e si evolvono nel tempo, disponibili in una certa struttura (impresa, banca, ospedale, …) per lo svolgimento della propria attività.

Un **dato** da solo è un simbolo, e diventa **informazione** quando viene interpretato. Su un foglio ci sono `Mario` e `2075`: non dicono nulla, finché non si sa che rispondono a "a chi mi rivolgo per il problema X, e qual è il suo interno?".

Il **DBMS** (DataBase Management System) è il software che crea e gestisce le basi di dati (MySQL, Oracle, PostgreSQL, DB2, SQL Server). Gestisce collezioni di dati che sono:

- **grandi**: molto più della memoria centrale;
- **persistenti**: vivono più a lungo della singola esecuzione dei programmi;
- **condivise**: usate da applicazioni diverse.

E lo fa garantendo **affidabilità** (resistenza ai guasti), **privatezza** (controllo degli accessi), **efficienza** ed **efficacia**.

Perché non bastano i file? Se ogni ufficio tiene il proprio file degli studenti, lo stesso indirizzo è scritto più volte (**ridondanza**) e dopo una modifica le copie possono non coincidere (**incoerenza**). Con una base di dati la copia è una sola, condivisa; in cambio servono meccanismi di **autorizzazione** e di **controllo della concorrenza**.

| Pro | Contro |
| --- | --- |
| dati come risorsa comune, gestione centralizzata | costo dei prodotti e della transizione |
| meno ridondanze e inconsistenze | architetture complesse anche quando i requisiti sono minimi |
| indipendenza dei dati |  |

## 1.2 Modelli dei dati

> 📝 **Definizione (L1 s. 33)**
>
> **Modello dei dati**: formalismo (matematico) composto da due parti: una **notazione** per descrivere i dati e un insieme di **operatori** per manipolare tali dati.

- **Modelli logici**: usati dai DBMS per organizzare i dati, indipendenti dalle strutture fisiche. Esempi: relazionale, reticolare, gerarchico, a oggetti.
- **Modelli concettuali**: descrivono i concetti del mondo reale in modo indipendente da ogni sistema; si usano nelle fasi preliminari di progettazione. Il più noto è l'**Entità-Relazione**.

## 1.3 Architettura a tre livelli (ANSI/SPARC)

Lo stesso database è descritto a tre livelli, dal più vicino all'utente al più vicino al disco. (L1 s. 40)

![[Basi di Dati/immagini/BD-L01-s40.png]]

> 📝 **Definizioni (L1 s. 41)**
>
> - **schema logico**: descrizione dell'intera base di dati nel modello logico "principale" del DBMS
> - **schema fisico**: rappresentazione dello schema logico per mezzo di strutture fisiche di memorizzazione
> - **schema esterno**: descrizione di parte della base di dati in un modello logico ("viste" parziali, derivate, anche in modelli diversi)

(Nella figura lo schema fisico è chiamato "schema interno".)

**Esempio di schema esterno** (L1 s. 42). La vista CorsiSedi non è memorizzata: si ottiene combinando Corsi e Aule. Algoritmi non c'è, perché l'aula 2 non compare in Aule.

![[Basi di Dati/immagini/BD-L01-s42.png]]

La separazione in livelli dà due **indipendenze**:

- **fisica**: il livello logico e quello esterno non dipendono da quello fisico. Aggiungo un indice o sposto i file, e i programmi continuano a funzionare senza modifiche.
- **logica**: il livello esterno non dipende da quello logico. Divido una tabella in due, ma definisco una vista con il vecchio nome: chi usava quella tabella non se ne accorge (esempio svolto in BD3, 4.2).

## 1.4 Linguaggi

- **DDL** (Data Definition Language): crea i database e ne specifica gli **schemi**. Esempio: `CREATE TABLE`.
- **DML** (Data Manipulation Language): interroga e modifica le **istanze**. Esempio: `SELECT`, `INSERT`.

---

# 2. Il modello relazionale

Introdotto da E. F. Codd nel 1970, implementato nei DBMS commerciali dal 1981. L'idea: tutto è una tabella, e i collegamenti tra tabelle si fanno **solo attraverso i valori**, non con puntatori.

## 2.1 Relazione matematica

> 📝 **Definizione (L2 s. 6)**
>
> Siano $D_1,\dots,D_n$ $n$ insiemi anche non distinti.
>
> - **Prodotto cartesiano** $D_1\times\dots\times D_n$: l'insieme di tutte le $n$-uple $(d_1,\dots,d_n)$ tali che $d_1\in D_1,\dots,d_n\in D_n$.
> - **Relazione matematica** su $D_1,\dots,D_n$: un sottoinsieme di $D_1\times\dots\times D_n$.
>
> $D_1,\dots,D_n$ sono i **domini** della relazione.

**Esempio** (L2 s. 5). $D_1=\{a,b\}$, $D_2=\{x,y,z\}$: il prodotto ha $2\cdot 3=6$ coppie, e una relazione è $r=\{(a,x),(a,z),(b,y)\}\subseteq D_1\times D_2$.

Una relazione è un **insieme**, quindi (L2 s. 7):

- non c'è ordinamento fra le $n$-uple;
- le $n$-uple sono distinte (niente righe doppie);
- ciascuna $n$-upla è ordinata: l'$i$-esimo valore proviene dall'$i$-esimo dominio.

## 2.2 Dalla posizione agli attributi

In $Partite \subseteq stringa \times stringa \times intero \times intero$ la riga (Juve, Lazio, 3, 1) si capisce solo sapendo che la prima squadra gioca in casa: la struttura è **posizionale**. Nel modello relazionale a ciascun dominio si associa un nome unico nella tabella, l'**attributo**, che ne descrive il ruolo. La struttura diventa **non posizionale**: l'ordine delle colonne non conta. (L2 s. 8-10)

| Casa | Fuori | RetiCasa | RetiFuori |
| --- | --- | --- | --- |
| Juve | Lazio | 3 | 1 |
| Lazio | Milan | 2 | 0 |
| Juve | Roma | 0 | 2 |
| Roma | Milan | 0 | 1 |

## 2.3 Schema e istanza

Lo **schema** è l'intestazione della tabella e cambia di rado (aspetto **intensionale**). L'**istanza** sono le righe presenti in un certo momento (aspetto **estensionale**).

> 📝 **Definizioni (L2 s. 11-14)**
>
> - Interi, Reali, Booleani, Stringhe sono **tipi primitivi**.
> - Siano $T_1,\dots,T_n$ tipi primitivi e $A_1,\dots,A_n$ etichette, dette **attributi**: allora $(A_1:T_1,\dots,A_n:T_n)$ è un **tipo $n$-upla di grado $n$**.
> - Se $T$ è un tipo $n$-upla allora $\{T\}$ è un **tipo relazione** (tipo insieme di $n$-uple).
> - Uno **schema di relazione** $R:\{T\}$ è una coppia formata dal nome di una relazione $R$ e da un tipo relazione $\{T\}$.
> - Uno **schema relazionale** è costituito da un insieme di schemi di relazione $R_i:\{T_i\}$, $i=1,\dots,k$, e da un insieme di **vincoli di integrità** relativi a tali schemi.
> - Una **relazione** di tipo $\{(A_1:T_1,\dots,A_n:T_n)\}$ è un insieme finito di $n$-uple di tipo $(A_1:T_1,\dots,A_n:T_n)$.
> - La **cardinalità** di una relazione è il numero di $n$-uple.

$dom(A_i)$ è l'insieme dei possibili valori dell'attributo $A_i$: $dom(Voto)=\{18,19,\dots,30\}$.

**Esempio** (L2 s. 16), che torna in tutto il corso:

```javascript
Studenti (Nome, Matricola, Indirizzo, Telefono)
Esami    (Corso, Matricola, Voto)
Corsi    (Corso, Professore)
```

Studenti ha grado 4 (colonne); se contiene 4 studenti ha anche cardinalità 4 (righe).

## 2.4 Vincoli di integrità

Lo schema da solo non impedisce un voto uguale a 45. Servono regole che dicano quali righe hanno senso.

> 📝 **Definizione (L2 s. 18)**
>
> Un **vincolo** è un predicato che deve essere soddisfatto da ogni $n$-upla nella base di dati.\
> Un'**istanza valida** di uno schema di relazione è una relazione dello schema che soddisfa tutti i vincoli di integrità.

Esempi: il voto è tra 18 e 30; la lode può apparire solo se il voto è 30; il numero di matricola è univoco; gli esami fanno riferimento solo a corsi offerti. I tre tipi più importanti (L2 s. 20):

| Vincolo | Tipo |
| --- | --- |
| quali attributi non possono assumere il valore **NULL** | intrarelazionale |
| quali attributi sono **chiave** | intrarelazionale |
| quali attributi sono **chiave esterna** | interrelazionale |

**NULL** indica un valore che manca: sconosciuto, inesistente o non ancora inserito. Non è 0 e non è la stringa vuota.

## 2.5 Chiavi

Una chiave serve a distinguere ogni riga da tutte le altre.

> 📝 **Definizione (L2 s. 22)**
>
> - Un insieme $X$ di attributi di uno schema di relazione $R$ è una **superchiave** dello schema se ogni istanza valida dello schema non contiene due $n$-uple distinte $t_1$ e $t_2$ con $t_1[X]=t_2[X]$.
> - Una **chiave** è una superchiave **minimale** rispetto alla relazione $\subseteq$ (non contiene un'altra superchiave).

($t[X]$ indica i valori di $t$ sui soli attributi $X$.)

| Nome | Matricola | Indirizzo | Telefono |
| --- | --- | --- | --- |
| Mario Rossi | 123456 | Via Etnea 18 | 777777 |
| Maria Bianchi | 234567 | Via Roma 2 | 888888 |
| Giovanni Verdi | 345678 | Via Etnea 18 | 999999 |
| Enzo Gialli | 456789 | Via Catania 3 | 444444 |

- $\{Matricola\}$ è superchiave e ha un solo attributo $\implies$ è una chiave.
- $\{Nome, Matricola\}$ è superchiave ma **non** chiave: contiene $\{Matricola\}$.
- $\{Nome\}$: in **questa** istanza non ci sono omonimi, ma la definizione chiede **ogni istanza valida**. Domani può iscriversi un altro Mario Rossi, quindi non è una chiave. Le chiavi si deducono dal significato dei dati, non guardando le righe.

**Ogni relazione ha almeno una chiave** (L2 s. 25). Una relazione è un insieme, quindi non ha due $n$-uple uguali su tutti gli attributi $\implies$ l'insieme di tutti gli attributi è una superchiave. Se è minimale è una chiave, altrimenti si tolgono attributi finché resta superchiave: gli attributi sono finiti e il procedimento termina. ∎

> 📝 **Definizioni (L2 s. 28-29)**
>
> - La **chiave primaria** è una delle chiavi scelta per un dato schema. Non ammette valori NULL. Notazione: <u>sottolineatura</u>.
> - Un insieme di attributi $\{A_1,\dots,A_n\}$ di uno schema di relazione $R$ è una **chiave esterna** che riferisce una chiave primaria $\{B_1,\dots,B_n\}$ di un altro schema $S$ se in ogni istanza valida della base di dati, per ogni $n$-upla $r$ dell'istanza di $R$ esiste una $n$-upla $s$ (riferita da $r$) dell'istanza di $S$ tale che $r.A_i=s.B_i$ per $i=1,\dots,n$. Notazione: sottolineatura tratteggiata.

Perché la chiave primaria non ammette NULL: una riga senza identificatore non si può né ritrovare né riferire da un'altra tabella.

**Esempio** (L2 s. 30). Ogni matricola in Esami deve esistere in Studenti. Non vale il contrario: Enzo Gialli non ha ancora dato esami.

![[Basi di Dati/immagini/BD-L02-s30.png]]

## 2.6 Trovare le chiavi in uno schema

> 📝 **All'esame: 22 compiti su 23**
>
> È sempre la prima domanda. Vale 1 punto, o in alcuni anni 0 se giusta e $-1$ se sbagliata. Per le esterne va scritto anche **a quale tabella e attributo** si riferiscono.

Come si procede:

1. **Tabelle-oggetto** (Cliente, Veicolo, …): la chiave è l'attributo identificativo: id, codice, targa, codice fiscale.
2. **Tabelle-collegamento** (chi ha fatto cosa): se non c'è un id, la chiave è l'insieme delle chiavi esterne. Se lo stesso collegamento può ripetersi nel tempo, si aggiunge la data.
3. **Chiavi esterne**: ogni attributo che contiene l'identificativo di un'altra tabella. Spesso ha il nome di quella tabella al singolare.

**Esempio (19/2/2026, streaming).**

```javascript
Utente (id, nickname, nazione, numero_contenuti_visti, data_iscrizione, tipo_abbonamento)
Contenuto (id, titolo, durata_minuti, anno_uscita, genere)
Attore (id, nome, cognome, nazionalità, data_nascita)
Cast (video, attore, ruolo)
Visualizzazione (utente, video, data_ora, minuti_visti, rating_assegnato)
```

| Tabella | Chiave primaria | Chiavi esterne |
| --- | --- | --- |
| Utente, Contenuto, Attore | id | nessuna |
| Cast | \{video, attore\} | video → Contenuto(id), attore → Attore(id) |
| Visualizzazione | \{utente, video, data\_ora\} | utente → Utente(id), video → Contenuto(id) |

In Visualizzazione serve data\_ora perché lo stesso utente può rivedere lo stesso video. In Cast, \{video, attore\} basta se un attore ha un solo ruolo per video; se può averne più di uno la chiave è \{video, attore, ruolo\}. L'ipotesi fatta va scritta.

**Esercizio** (L2 s. 32). Chiavi, vincoli referenziali e attributi che possono essere nulli.

![[Basi di Dati/immagini/BD-L02-s32.png]]

> ✏️ **Soluzione**
>
> - Pazienti: chiave Cod. Ricoveri: \{Paz, Inizio\}, perché A102 e S555 sono ricoverati due volte. Medici: Matr. Reparti: Cod.
> - Esterne: Ricoveri.Paz → Pazienti.Cod, Ricoveri.Rep → Reparti.Cod, Medici.Rep → Reparti.Cod, Reparti.Primario → Medici.Matr.
> - Possono essere nulli (cerchiati): Cognome e Nome dei pazienti (un paziente può arrivare non identificato) e Fine (ricovero ancora in corso). Non possono esserlo gli attributi delle chiavi.

---

# 3. Algebra relazionale: operatori primitivi

Un insieme di operatori definiti sulle relazioni che producono come risultato una relazione (L3 s. 2). Poiché il risultato è ancora una relazione, gli operatori si **compongono**: è così che si scrivono le query.

I **primitivi** sono sei (L3 s. 4): ridenominazione, unione, differenza, proiezione, restrizione (o selezione), prodotto. $R,S$ indicano relazioni, $A,B$ attributi, $X,Y$ insiemi di attributi.

## 3.1 Ridenominazione $\delta$

Cambia il nome di un attributo e lascia invariati i dati.

$$
\delta_{Matricola \to CodiceStudente}(Studenti)
$$

(In alcune soluzioni è scritta $\rho$.) Serve in due casi: rendere uguali i nomi prima di un'unione, o renderli diversi prima di un prodotto.

## 3.2 Unione, differenza, intersezione

Le relazioni sono insiemi, quindi si usano gli operatori insiemistici, ma solo fra relazioni con gli **stessi attributi**: il risultato deve essere un insieme omogeneo di $n$-uple.

> 📝 **Definizione (L3 s. 6)**
>
> Siano $R$ ed $S$ relazioni dello stesso tipo, allora
>
> $$
> R\cup S=\{t \mid t\in R \vee t\in S\} \qquad R-S=\{t \mid t\in R \wedge t\notin S\} \qquad R\cap S=\{t \mid t\in R \wedge t\in S\}
> $$

**Esempio** (L3 s. 7-9). O'Malley 7432 e Darkes 9824 stanno in entrambe, e nell'unione compaiono una volta sola. O'Malley 7432 e O'Malley 9297 sono $n$-uple diverse: il confronto è su **tutti** gli attributi.

![[Basi di Dati/immagini/BD-L03-s07.png]]

![[Basi di Dati/immagini/BD-L03-s08.png]]

![[Basi di Dati/immagini/BD-L03-s09.png]]

**Quando i nomi non coincidono** (L3 s. 10-11). $Paternity(Father, Child)$ e $Maternity(Mother, Child)$ non si possono unire: prima si rinominano Father e Mother in Parent.

![[Basi di Dati/immagini/BD-L03-s11.png]]

## 3.3 Proiezione $\pi$

Tiene solo alcune **colonne**.

> 📝 **Definizione (L3 s. 12)**
>
> Sia $R$ una relazione e siano $A_1,\dots,A_n$ alcuni suoi attributi, allora
>
> $$
> \pi_{A_1,\dots,A_n}(R)=\{t[A_1,\dots,A_n] \mid t\in R\}
> $$

Il risultato è un insieme, quindi i **duplicati spariscono**: la cardinalità può diminuire. Qui da 4 righe si passa a 2 (L3 s. 14).

![[Basi di Dati/immagini/BD-L03-s14.png]]

Se $X$ è una superchiave di $R$, allora $|\pi_X(R)|=|R|$: non ci sono due $n$-uple uguali su $X$, quindi non si perde nulla.

## 3.4 Selezione (restrizione) $\sigma$

Tiene solo alcune **righe**, con lo stesso schema dell'operando.

> 📝 **Definizione (L3 s. 15)**
>
> Sia $R$ una relazione, allora
>
> $$
> \sigma_\lambda(R)=\{t \mid t\in R \wedge \lambda(t)=TRUE\}
> $$
>
> dove $\lambda$ è una formula proposizionale costruita a partire dagli atomi $A\,\theta\,B$ e utilizzando i connettivi proposizionali $\wedge,\vee,\sim$; $A$ e $B$ sono attributi di $R$ o costanti e $\theta \in \{=,<,>,\neq,\leq,\geq\}$.

**Esempio** (L3 s. 16).

![[Basi di Dati/immagini/BD-L03-s16.png]]

La condizione guarda **una riga alla volta**: con $\sigma$ non si può chiedere "il salario più alto", perché servirebbe confrontare righe diverse (si fa come in 5.2).

## 3.5 Prodotto cartesiano $\times$

Combina ogni riga di $R$ con ogni riga di $S$.

> 📝 **Definizione (L3 s. 18)**
>
> Siano $R(A_1:T_1,\dots,A_n:T_n)$ e $S(A_{n+1}:T_{n+1},\dots,A_{n+m}:T_{n+m})$ due relazioni con $\{A_1,\dots,A_n\}\cap\{A_{n+1},\dots,A_{n+m}\}=\emptyset$. Allora si pone
>
> $$
> R\times S=\{tu \mid t\in R \wedge u\in S\}
> $$

Il grado è $n+m$, la cardinalità $|R|\cdot|S|$. **Esempio** (L3 s. 19): $3\cdot 2=6$ righe, e metà non ha senso: Smith lavora al progetto A ma viene abbinato anche a B (Mars).

![[Basi di Dati/immagini/BD-L03-s19.png]]

---

# 4. Operatori derivati

Sono operatori utili che si possono esprimere in funzione di quelli primitivi. L'intersezione, per esempio (L3 s. 20):

$$
R\cap S=R-(R-S)
$$

**Dimostrazione.** $t\in R-(R-S) \iff t\in R \wedge \neg(t\in R \wedge t\notin S) \iff t\in R \wedge (t\notin R \vee t\in S) \iff t\in R \wedge t\in S$. ∎

## 4.1 Join

È l'operatore più importante dell'algebra relazionale: combina $n$-uple di relazioni diverse basandosi sui valori degli attributi. È il prodotto cartesiano **senza** gli abbinamenti privi di senso.

> 📝 **Natural join (L3 s. 23)**
>
> Sia $R$ con attributi $XY$ ed $S$ con attributi $YZ$. $R\bowtie S$ è una relazione di attributi $XYZ$ costituita da tutte le $n$-uple $t$ tali che $t[XY]\in R$ e $t[YZ]\in S$:
>
> $$
> R\bowtie S=\{t \mid t[XY]\in R \ \text{ e }\ t[YZ]\in S\}
> $$

Cioè si combinano le $n$-uple che hanno gli stessi valori negli attributi **con lo stesso nome**, e quegli attributi compaiono una volta sola.

**Esempio** (L3 s. 24). Gli attributi comuni sono **due**, Dept e Registration, e devono coincidere entrambi. La targa 6544 XY esiste nei dipartimenti 75 e 47, con proprietari diversi.

![[Basi di Dati/immagini/BD-L03-s24.png]]

> 📝 **Theta join ed equi-join (L3 s. 26)**
>
> $$
> R\bowtie_F S=\sigma_F(R\times S)
> $$
>
> Quando $F$ è una congiunzione di uguaglianze si parla di **equi-join**.

**Esempio** (L3 s. 27). Le due colonne confrontate hanno nomi diversi e restano entrambe.

![[Basi di Dati/immagini/BD-L03-s27.png]]

> ⚠️ **Natural join negli esercizi**
>
> Il natural join confronta **tutti** gli attributi con lo stesso nome, anche quelli che c'entrano per caso. Negli schemi d'esame quasi ogni tabella ha `id` e `nome`: $Cliente \bowtie Veicolo$ confronterebbe l'id del cliente con l'id del veicolo. Conviene scrivere sempre la condizione: $Noleggio \bowtie_{veicolo=targa} Veicolo$.

**Il join è derivato.**

- *Equi-join* (L3 s. 28): per definizione contiene le $tu$ con $t\in R$, $u\in S$, $t.A_i=u.A_k$, cioè le $n$-uple di $R\times S$ che soddisfano $A_i=A_k$. Quindi $R\bowtie_{A_i=A_k}S=\sigma_{A_i=A_k}(R\times S)$.
- *Natural join* (L3 s. 29): il prodotto non si può fare perché $Y$ è in comune. Si rinominano gli attributi $Y$ in $S$ come $Y'$ e si ottiene $S'$; si opera l'equi-join rispetto a $Y$ e $Y'$; si proietta rispetto a $XYZ$ per togliere la copia:

$$
R\bowtie S=\pi_{XYZ}(R\bowtie_{Y=Y'}S')
$$

**Proprietà** (L4 s. 9): commutativo $R\bowtie S=S\bowtie R$ e associativo $(R\bowtie S)\bowtie T=R\bowtie(S\bowtie T)$, quindi si scrive $R\bowtie S\bowtie T$ senza parentesi.

**Casi limite.** Siano $R$ e $S$ le due relazioni:

| Situazione | Risultato | Slide |
| --- | --- | --- |
| alcune righe non trovano corrispondenza | si perdono: sono le $n$-uple **dangling** | L4 s. 2 |
| nessuna riga trova corrispondenza | vuoto | L4 s. 3 |
| ogni riga si combina con ogni altra | $\lvert R\rvert\cdot\lvert S\rvert$ righe | L4 s. 4 |
| nessun attributo in comune | prodotto cartesiano $R\times S$ | L4 s. 11 |
| stessi attributi | intersezione $R\cap S$ | L4 s. 13 |

In generale $0\leq|R\bowtie S|\leq|R|\cdot|S|$. Se $Y$ è chiave di $S$, ogni riga di $R$ trova al massimo una corrispondenza $\implies |R\bowtie S|\leq|R|$. Se inoltre $Y$ in $R$ è chiave esterna verso $S$ (senza NULL), ne trova esattamente una $\implies |R\bowtie S|=|R|$.

**Esempio di dangling** (L4 s. 2): Smith (sales) e il reparto purchasing spariscono.

![[Basi di Dati/immagini/BD-L04-s02.png]]

## 4.2 Join esterno (outer join)

Mantiene le $n$-uple dangling, riempiendo con NULL gli attributi mancanti.

> 📝 **Definizione (L4 s. 6-7)**
>
> La **giunzione esterna** è la giunzione naturale estesa con tutte le $n$-uple che non appartengono alla giunzione naturale, completate con valori NULL per gli attributi mancanti. Siano $R$ ed $S$ definite sugli insiemi di attributi $XY$ e $YZ$:
>
> $$
> R\overset{\leftrightarrow}{\bowtie}S=(R\bowtie S)\ \cup\ \big((R-\pi_{XY}(R\bowtie S))\times\{Z=NULL\}\big)\ \cup\ \big(\{X=NULL\}\times(S-\pi_{YZ}(R\bowtie S))\big)
> $$
>
> Nella giunzione esterna **sinistra** si aggiunge solo la seconda parte (dangling di $R$), nella **destra** solo la terza (dangling di $S$).

Come si legge: $\pi_{XY}(R\bowtie S)$ sono le righe di $R$ che hanno trovato corrispondenza, quindi $R-\pi_{XY}(R\bowtie S)$ sono quelle che non l'hanno trovata.

**Esempio** (L4 s. 8): left recupera Smith, right recupera purchasing, full entrambi.

![[Basi di Dati/immagini/BD-L04-s08.png]]

**Quando serve**: "gli studenti con i loro esami, **compresi quelli che non ne hanno dati**".

## 4.3 Semi-join

> 📝 **Definizione (L4 s. 14)**
>
> Siano $R$ con attributi $XY$ ed $S$ con attributi $YZ$. $R\ltimes S$ è una relazione di attributi $XY$ costituita da tutte le $n$-uple di $R$ che partecipano a $R\bowtie S$. È derivata perché $R\ltimes S=\pi_{XY}(R\bowtie S)$.

Cioè $S$ fa solo da filtro. $Studenti \ltimes Esami$ = gli studenti che hanno dato almeno un esame (L4 s. 15):

![[Basi di Dati/immagini/BD-L04-s15.png]]

Le righe che restano fuori sono $R-(R\ltimes S)$: gli studenti **senza** esami.

## 4.4 Unione esterna

Unisce relazioni con attributi diversi: si estendono le due tabelle con le colonne dell'altra con valori nulli e si fa l'unione. (L4 s. 16)

$$
R\overset{\leftrightarrow}{\cup}S=(R\times\{Z=NULL\})\cup(\{X=NULL\}\times S)
$$

![[Basi di Dati/immagini/BD-L04-s17.png]]

A differenza del full outer join, qui le righe **non** vengono mai combinate: $|R|+|S|$ righe, ognuna con dei NULL.

## 4.5 Selezione con valori nulli

Una condizione atomica è vera solo per valori non nulli. Impiegati ha 3 righe, e Bruni ha età NULL (L4 s. 18):

| Matricola | Cognome | Filiale | Età |
| --- | --- | --- | --- |
| 7309 | Rossi | Roma | 32 |
| 5998 | Neri | Milano | 45 |
| 9553 | Bruni | Milano | NULL |

$\sigma_{Età>40}(Impiegati)$ dà solo Neri, e $\sigma_{Età\leq 40}(Impiegati)$ dà solo Rossi. Bruni non compare in nessuna delle due:

$$
\sigma_{Età>30}(Persone)\cup\sigma_{Età\leq 30}(Persone)\neq Persone \qquad \sigma_{Età>30\,\vee\,Età\leq 30}(Persone)\neq Persone
$$

Nella seconda, anche se la condizione sembra sempre vera, i due atomi sono valutati separatamente e su NULL nessuno dei due è vero. Per riferirsi ai nulli si usano **IS NULL** e **IS NOT NULL**:

$$
\sigma_{Età>30\,\vee\,Età\leq 30\,\vee\,Età\text{ IS NULL}}(Persone)=Persone
$$

Formalmente c'è una **logica a tre valori** (L4 s. 21): vero T, falso F, sconosciuto U. $\sigma$ tiene solo le righe con T.

| $p$ | $q$ | $p$ and $q$ | $p$ or $q$ | not $p$ |
| --- | --- | --- | --- | --- |
| T | T | T | T | F |
| T | F | F | T | F |
| T | U | **U** | **T** | F |
| F | F | F | F | T |
| F | U | **F** | **U** | T |
| U | U | U | U | **U** |

Per ricordarla: U è "potrebbe essere T o F". Se il risultato è lo stesso in entrambi i casi quello è il valore, altrimenti è U. $F \wedge U$ è F comunque vada, $T\wedge U$ dipende da U.

## 4.6 Divisione (quoziente)

> 📝 **All'esame: 18 compiti su 23, fino a 5-7 punti**
>
> Si riconosce dalla parola **tutti / tutte**: *clienti che hanno noleggiato tutti i modelli SUV* (29/4/26), *spettatori che hanno prenotato per tutti gli spettacoli drammatici* (23/6/26), *ospiti che hanno soggiornato in tutti gli hotel di Roma* (14/7/26).

> 📝 **Definizione (L4 s. 24)**
>
> Siano $XY$ gli attributi di $R$ ed $Y$ quelli di $S$, allora
>
> $$
> R\div S=\{w \mid \{w\}\times S\subseteq R\}
> $$

Cioè: i valori $w$ di $X$ che in $R$ compaiono associati a **ogni** elemento di $S$.

**Esempio.** Chi ha superato sia DB sia PROG?

| $R$: Matricola | Corso |  | $S$: Corso |  | $R\div S$ |
| --- | --- | --- | --- | --- | --- |
| 1 | DB |  | DB |  | **1** |
| 1 | PROG |  | PROG |  |  |
| 1 | RETI |  |  |  |  |
| 2 | DB |  |  |  |  |
| 3 | PROG |  |  |  |  |

- $w=1$: $\{1\}\times S=\{(1,DB),(1,PROG)\}\subseteq R$ ✓ (avere anche RETI non disturba)
- $w=2$: manca $(2,PROG)$ ✗
- $w=3$: manca $(3,DB)$ ✗

In algebra (L4 s. 25): $\ \pi_{matricola,corso}(Esami)\div\pi_{corso}(\sigma_{corso='DB'\,\vee\,corso='PROG'}(Esami))$.

> ❗ **Il quoziente è un operatore derivato (esercizio, L4 s. 24)**
>
> $$
> R\div S=\pi_X(R)-\pi_X\big((\pi_X(R)\times S)-R\big)
> $$

**Dimostrazione.** Si toglie da tutti i candidati chi ha almeno una mancanza.

1. $\pi_X(R)$: tutti i candidati.
2. $\pi_X(R)\times S$: le coppie che **dovrebbero** esserci, se ogni candidato fosse associato a tutto $S$.
3. $(\pi_X(R)\times S)-R$: le coppie **mancanti**.
4. $\pi_X$ di queste: i candidati a cui manca almeno una coppia.

Per $w\in\pi_X(R)$: $\ w$ viene tolto $\iff \exists s\in S$ con $(w,s)\notin R \iff \{w\}\times S\not\subseteq R \iff w\notin R\div S$. ∎

Nell'esempio: candidati $\{1,2,3\}$; coppie mancanti $\{(2,PROG),(3,DB)\}$; $\ \{1,2,3\}-\{2,3\}=\{1\}$.

**Ricetta per l'esame.** "Trovare gli $X$ che hanno … **tutti** gli $Y$ \[con una certa proprietà\]":

1. $S$ = il "tutti": $\pi$ della sola chiave di $Y$, dopo l'eventuale selezione.
2. $R$ = le coppie ($X$, $Y$) realmente avvenute: $\pi$ delle **due sole colonne**.
3. Si rinomina in modo che la colonna di $S$ abbia lo stesso nome in $R$.
4. $R\div S$, poi join per avere nome e cognome.

> ⚠️ **Gli errori che costano punti**
>
> - **Lasciare colonne in più in $R$.** Se in $R$ resta anche la data, si cercano coppie (cliente, data) associate a tutti i modelli: chi li ha noleggiati in giorni diversi viene perso. Prima di dividere si proietta **sempre**.
> - **Mettere il filtro dalla parte sbagliata.** "Tutti i modelli **SUV**" filtra $S$. Se si filtra solo $R$, il "tutti" resta l'insieme di tutti i modelli.

**Esempio svolto (29/4/2026): nome e cognome dei clienti che hanno noleggiato tutti i modelli della categoria "SUV".**

```javascript
Cliente (cod_fiscale, nome, cognome, anno_nascita)
Modello (id_modello, marca, nome_modello, categoria)
Veicolo (targa, modello, anno_immatricolazione, km_attuali)
Noleggio (id_noleggio, cliente, veicolo, sede_ritiro, data_inizio, costo_euro)
```

$$
\begin{aligned} S&=\delta_{id\_modello\to modello}\big(\pi_{id\_modello}(\sigma_{categoria='SUV'}(Modello))\big)\\ R&=\pi_{cliente,\,modello}(Noleggio\bowtie_{veicolo=targa}Veicolo)\\ Ris&=\pi_{nome,\,cognome}\big(Cliente\bowtie_{cod\_fiscale=cliente}(R\div S)\big) \end{aligned}
$$

Il join con Veicolo serve perché Noleggio contiene la targa, mentre il "tutti" riguarda i modelli.

## 4.7 Viste

> 📝 **Definizioni (L4 s. 26)**
>
> - **Relazioni derivate**: relazioni il cui contenuto è funzione del contenuto di altre relazioni (definito per mezzo di interrogazioni)
> - **Relazioni di base**: contenuto autonomo

**Esempio** (L4 s. 28). Da Afferenza(Impiegato, Reparto) e Direzione(Reparto, Capo):

$$
Supervisione=\pi_{Impiegato,\,Capo}(Afferenza\bowtie Direzione)
$$

|  | Viste **materializzate** | Viste **virtuali** |
| --- | --- | --- |
| Cosa si memorizza | il risultato | solo la definizione |
| Interrogazione | subito disponibile | la vista viene ricalcolata |
| Svantaggi | ridondanti, appesantiscono gli aggiornamenti | nessun guadagno di efficienza |
| Supporto | raramente supportate | tutti i DBMS |

Un'interrogazione su una vista virtuale si esegue sostituendo alla vista la sua definizione (L4 s. 32):

$$
\sigma_{Capo='Leoni'}(Supervisione)\ \longrightarrow\ \sigma_{Capo='Leoni'}\big(\pi_{Impiegato,\,Capo}(Afferenza\bowtie Direzione)\big)
$$

Servono come **schema esterno** (ogni utente vede solo ciò che gli interessa e ciò che è autorizzato a vedere) e come **strumento di programmazione** (si dà un nome a un'espressione che si ripete). Non influiscono sull'efficienza delle interrogazioni.

---

# 5. Scrivere le query

## 5.0 Esercizi sul database Employees

Si usa la notazione con le **assegnazioni** (L3 s. 37): si dà un nome ai risultati intermedi, e per usare due volte la stessa tabella se ne fa una copia ($Capi:=Employees$), distinguendo gli attributi con il nome della relazione. È la più comoda anche all'esame.

![[Basi di Dati/immagini/BD-L03-s31.png]]

**1. Numero, nome ed età degli impiegati che guadagnano più di 40** (L3 s. 32). Selezione, poi proiezione:

$$
\pi_{Number,\,Name,\,Age}(\sigma_{Salary>40}(Employees))
$$

Risultato: 104, 210, 231, 252, 301, 375. Mary Smith (101) guadagna esattamente 40 ed è esclusa.

**2. Numero dei responsabili degli impiegati che guadagnano più di 40** (L3 s. 33). Il responsabile sta in Supervision:

$$
\pi_{Head}(Supervision\bowtie_{Employee=Number}\sigma_{Salary>40}(Employees))
$$

Risultato: 210, 301, 375.

**3. Nome e salario di questi responsabili** (L3 s. 34). Il responsabile è a sua volta un impiegato: serve una **seconda copia** di Employees.

$$
\begin{aligned} Capi&:=Employees\\ R_1&=Supervision\bowtie_{Employee=Number}\sigma_{Salary>40}(Employees)\\ Ris&=\pi_{Capi.Name,\,Capi.Salary}(Capi\bowtie_{Capi.Number=Head}R_1) \end{aligned}
$$

Risultato: (Marco Celli, 60), (Steve Smith, 70), (Mary Smith, 65).

**4. Impiegati che guadagnano più del proprio responsabile** (L3 s. 35). Si affiancano impiegato e capo sulla stessa riga, poi si confrontano:

$$
\begin{aligned} Capi&:=Employees\\ R_1&=Capi\bowtie_{Capi.Number=Head}(Supervision\bowtie_{Employee=Employees.Number}Employees)\\ Ris&=\pi_{Employees.Number,\,Employees.Name,\,Employees.Salary,\,Capi.Number,\,Capi.Name,\,Capi.Salary}(\sigma_{Employees.Salary>Capi.Salary}(R_1)) \end{aligned}
$$

Risultato: Luigi Neri (61) con Marco Celli (60), e Nico Bini 252 (70) con Mary Smith (65).

**5. Responsabili i cui impiegati guadagnano TUTTI più di 40** (L3 s. 36). "Tutti più di 40" $\iff$ "nessuno al massimo 40". Si tolgono i responsabili con almeno un impiegato $\leq 40$:

$$
\pi_{Number,\,Name}\Big(Employees\bowtie_{Number=Head}\big(\pi_{Head}(Supervision)-\pi_{Head}(Supervision\bowtie_{Employee=Number}\sigma_{Salary\leq 40}(Employees))\big)\Big)
$$

Responsabili $\{210,231,301,375\}$; da togliere 210 (ha 101 e 103) e 231 (ha 105). Risultato: 301 Steve Smith, 375 Mary Smith.

Qui c'è "tutti" ma **non** serve la divisione: si chiede che tutti gli impiegati **di quel capo** abbiano una proprietà. La divisione serve quando ogni candidato va confrontato con **lo stesso insieme fisso** $S$.

## 5.1 Negazione: "non", "mai", "solo"

> 📝 **All'esame: 10 compiti su 23**
>
> *Utenti che non hanno richiesto prestiti nel 2023* (31/1/24), *persone che hanno acquistato solo prodotti di tipo "fai da te"* (10/12/21), *persone abbonate solo in teatri della propria città* (6/12/23).

Si risolve con la differenza: **tutti meno quelli che l'hanno fatto**.

> ⚠️ **L'errore classico**
>
> $\pi_{utente}(\sigma_{anno\neq 2023}(Prestiti))$ **non** è "chi non ha chiesto prestiti nel 2023": è "chi ne ha chiesto almeno uno in un altro anno". Chi ha un prestito nel 2022 e uno nel 2023 verrebbe incluso, e chi non ha mai chiesto nulla verrebbe escluso.

**"Non ha mai"** (31/1/2024 A). Utenti(id, …), Prestiti(id, utente, esemplare, data\_prestito, …):

$$
\pi_{id}(Utenti)-\delta_{utente\to id}\big(\pi_{utente}(\sigma_{data\_prestito\geq 1/1/2023\,\wedge\,data\_prestito\leq 31/12/2023}(Prestiti))\big)
$$

**"Solo"** = chi l'ha fatto, meno chi ha fatto **anche altro**. Persone che hanno acquistato solo prodotti "fai da te" (10/12/2021), con Prodotto(id, tipo, …), Acquisto(idprodotto, cfpersona, data), TipiProdotti(id, nome):

$$
\begin{aligned} Altri&=\pi_{cfpersona}\big(Acquisto\bowtie_{idprodotto=Prodotto.id}Prodotto\bowtie_{tipo=TipiProdotti.id}\sigma_{nome\neq'fai\ da\ te'}(TipiProdotti)\big)\\ Ris&=\pi_{cfpersona}(Acquisto)-Altri \end{aligned}
$$

Si parte da $\pi_{cfpersona}(Acquisto)$ e non da Persona: chi non ha comprato nulla non ha comprato "solo fai da te".

## 5.2 Massimo e minimo

> 📝 **All'esame: 16 compiti su 23, in tutti quelli del 2026**
>
> *Veicoli con il massimo chilometraggio per anno di immatricolazione* (29/4/26), *spettacoli di durata massima per ogni genere* (23/6/26), *camere al piano più alto di ogni hotel* (14/7/26).

In algebra non esiste MAX. Si usa una negazione: il massimo è il valore che **non è superato da nessuno**. Si trovano tutti i superati e si tolgono.

**Massimo assoluto.** Impiegati con lo stipendio più alto, $E_1=E_2=Impiegati(id, stip)$:

$$
Ris=\pi_{id}(E_1)-\pi_{E_1.id}(E_1\bowtie_{E_1.stip<E_2.stip}E_2)
$$

Il join trova gli $E_1$ per cui esiste un $E_2$ che guadagna di più: sono i **non massimi**.

| $E$: id | stip |  | superato da |  | Ris |
| --- | --- | --- | --- | --- | --- |
| a | 30 |  | b, c |  |  |
| b | 50 |  | nessuno |  | **b** |
| c | 50 |  | nessuno |  | **c** |

A pari merito restano tutti, ed è giusto così. Per il **minimo** si inverte il confronto: $E_1.stip>E_2.stip$.

**Massimo per gruppo.** Si aggiunge la condizione che le due righe siano **nello stesso gruppo**. Targa dei veicoli con il massimo chilometraggio per anno (29/4/2026), $V_1=V_2=Veicolo$:

$$
Ris=\pi_{targa}(Veicolo)-\pi_{V_1.targa}\big(V_1\bowtie_{V_1.anno=V_2.anno\,\wedge\,V_1.km<V_2.km}V_2\big)
$$

(anno = anno\_immatricolazione, km = km\_attuali.) Allo stesso modo, il piano più alto di ogni hotel (14/7/2026) ha condizione $C_1.hotel=C_2.hotel\wedge C_1.piano<C_2.piano$.

> 💡 **Da proiettare è sempre la chiave**
>
> La differenza va fatta sulla **chiave**, non sul valore. Con $\pi_{km}$ si perderebbe a quale anno appartiene, e un valore che è massimo in un anno ma superato in un altro verrebbe tolto per errore.

**Divisione + massimo insieme (19/2/2026).** *Titolo del contenuto con durata massima tra tutti i contenuti visualizzati da tutti gli utenti con abbonamento "Premium".* Vale 7 punti. Si va dall'interno: prima "visti da tutti i Premium", poi il massimo **tra quelli**.

$$
\begin{aligned} S&=\delta_{id\to utente}\big(\pi_{id}(\sigma_{tipo\_abbonamento='Premium'}(Utente))\big)\\ V&=\pi_{video,\,utente}(Visualizzazione)\div S\\ C_1&=C_2=\pi_{id,\,titolo,\,durata\_minuti}(Contenuto\bowtie_{id=video}V)\\ N&=\pi_{C_1.id}(C_1\bowtie_{C_1.durata\_minuti<C_2.durata\_minuti}C_2)\\ Ris&=\pi_{titolo}\big(C_1\bowtie(\pi_{id}(C_1)-N)\big) \end{aligned}
$$

Se si calcolasse il massimo su **tutto** Contenuto, il film più lungo potrebbe non essere stato visto dai Premium e il risultato sarebbe vuoto.

Il compito gemello (palestra, 19/2/2026 B) ha la stessa struttura: *istruttore con stipendio orario più basso tra quelli che hanno tenuto lezioni in tutte le sale del Piano 1*.

> ✏️ **Soluzione (palestra)**
>
> Istruttore(codice, nome, stipendio\_orario, …), Sala(numero, piano, …), Lezione(id\_lezione, corso, istruttore, sala, …).
>
> $$
> \begin{aligned} S&=\delta_{numero\to sala}\big(\pi_{numero}(\sigma_{piano=1}(Sala))\big)\\ T&=\pi_{istruttore,\,sala}(Lezione)\div S\\ I_1&=I_2=\pi_{codice,\,nome,\,stipendio\_orario}(Istruttore\bowtie_{codice=istruttore}T)\\ N&=\pi_{I_1.codice}(I_1\bowtie_{I_1.stipendio\_orario>I_2.stipendio\_orario}I_2)\\ Ris&=\pi_{nome}\big(I_1\bowtie(\pi_{codice}(I_1)-N)\big) \end{aligned}
> $$

## 5.3 "Almeno due", "esattamente due"

In algebra non si può contare, ma si può dire "ne esistono due **diversi**" con un join della tabella con sé stessa.

**Almeno due** (esercitazione 1, s. 8): gli hd\_size presenti in due o più PC, $P_1=P_2=PC$:

$$
\pi_{P_1.hd\_size}(P_1\bowtie_{P_1.hd\_size=P_2.hd\_size\,\wedge\,P_1.id\_modello>P_2.id\_modello}P_2)
$$

Si usa $>$ invece di $\neq$ per non avere ogni coppia due volte. Senza quella condizione ogni PC si abbinerebbe con sé stesso e risulterebbero tutti.

**Esattamente uno** = almeno uno $-$ almeno due. **Esattamente due** = almeno due $-$ almeno tre, dove "almeno tre" usa tre copie con $id_1>id_2\wedge id_2>id_3$.

**Video che hanno esattamente 2 generi** (7/12/2016). GenereVideo(idvideo, idgenere), $G_1=G_2=G_3=GenereVideo$, abbreviando gli attributi in $v$ e $g$:

$$
\begin{aligned} Due&=\pi_{G_1.v}(G_1\bowtie_{G_1.v=G_2.v\,\wedge\,G_1.g>G_2.g}G_2)\\ Tre&=\pi_{G_1.v}\big((G_1\bowtie_{G_1.v=G_2.v\,\wedge\,G_1.g>G_2.g}G_2)\bowtie_{G_2.v=G_3.v\,\wedge\,G_2.g>G_3.g}G_3\big)\\ Ris&=Due-Tre \end{aligned}
$$

## 5.4 Riconoscere il tipo di query

| Nel testo | Si usa | Schema |
| --- | --- | --- |
| "che hanno fatto…" | join + selezione | $\pi(\sigma(R\bowtie S))$ |
| "non", "mai", "nessuno" | differenza | tutti $-$ chi l'ha fatto |
| "solo", "solamente" | differenza | chi l'ha fatto $-$ chi ha fatto anche altro |
| "tutti gli Y" | divisione | $\pi_{X,Y}(R)\div\pi_Y(S)$ |
| "massimo", "il più alto" | differenza + theta join | tutti $-$ chi è superato |
| "per ogni G il massimo" | come sopra, con $G$ uguale | $\bowtie_{G_1=G_2\,\wedge\,v_1<v_2}$ |
| "almeno due" | join con sé stessa | $\bowtie_{x_1=x_2\,\wedge\,id_1>id_2}$ |

> 📝 **Altri esercizi svolti (esercitazione 1)**
>
> `Prodotto(costruttore, id_modello, tipo)`, `PC(id_modello, velocità, ram, hd_size, risoluzione, prezzo)`, `Laptop(…)`, `Stampante(id_modello, colore, tipo, prezzo)`
>
> **Costruttori che vendono Laptop ma NON PC** (s. 6):
>
> $$
> \pi_{costruttore}(Prodotto\bowtie Laptop)-\pi_{costruttore}(Prodotto\bowtie PC)
> $$
>
> **Costruttori che vendono SOLO PC che costano TUTTI più di 1000** (s. 7). Si tolgono due gruppi: chi vende un PC da al massimo 1000, e chi vende altro.
>
> $$
> \begin{aligned} R_2&=\pi_{costruttore}(Prodotto\bowtie\sigma_{prezzo\leq 1000}(PC))\\ R_3&=\pi_{costruttore}(Prodotto\bowtie Laptop)\cup\pi_{costruttore}(Prodotto\bowtie\pi_{id\_modello}(Stampante))\\ Ris&=\pi_{costruttore}(Prodotto)-R_2-R_3 \end{aligned}
> $$
>
> (Su Stampante si proietta prima id\_modello: anche `tipo` è in comune con Prodotto, e il natural join confronterebbe pure quello. Nella slide manca.)
>
> **Costruttori di computer (PC o Laptop) con la velocità più alta** (s. 11):
>
> $$
> \begin{aligned} R_1&=R_2=\pi_{id\_modello,\,velocità}(PC)\cup\pi_{id\_modello,\,velocità}(Laptop)\\ R_3&=\pi_{R_1.id\_modello,\,R_1.velocità}(R_1\bowtie_{R_1.velocità<R_2.velocità}R_2)\\ Ris&=\pi_{costruttore}(Prodotto\bowtie(R_1-R_3)) \end{aligned}
> $$

---

# 6. Ottimizzazione delle query

*(Mai uscita nei 23 compiti considerati.)*

> 📝 **Definizione (L6 s. 2)**
>
> Due espressioni sono **equivalenti** se producono lo stesso risultato qualunque sia l'istanza attuale della base di dati.

L'equivalenza è importante in pratica perché i DBMS cercano di eseguire espressioni equivalenti a quelle date, ma meno "costose". L'idea è una sola: **anticipare selezioni e proiezioni rispetto al prodotto** (e quindi ai join), per ridurre la dimensione delle tabelle a cui applicarlo.

**Push selection** (L6 s. 3), se $A$ è attributo di $R_2$:

$$
\sigma_{A=10}(R_1\bowtie R_2)=R_1\bowtie\sigma_{A=10}(R_2)
$$

Se $R_2$ ha 10 000 righe e solo 5 hanno $A=10$, a sinistra il join lavora su 10 000 righe e a destra su 5.

## 6.1 Le regole

$c(X)$ è una condizione sugli attributi $X$; $attr(E)$ sono gli attributi di $E$. (L6 s. 7-10)

|  | Regola | Vale se |
| --- | --- | --- |
| **1** | Raggruppamento di restrizioni: $\ \sigma_{c(X)}(\sigma_{c(Y)}(R))=\sigma_{c(X)\wedge c(Y)}(R)$ | sempre |
| **2a** | $\sigma_{c(X)}(\pi_Y(R))=\pi_Y(\sigma_{c(X)}(R))$ | $X\subseteq Y$ |
| **2b** | $\pi_Y(\sigma_{c(X)}(\pi_{XY}(R)))=\pi_Y(\sigma_{c(X)}(R))$ | $X\not\subseteq Y$ |
| **3a** | $\sigma_{c(X)}(E\times F)=\sigma_{c(X)}(E)\times F$ | $X\subseteq attr(E)$ |
| **3b** | $\sigma_{c(X)\wedge c(Y)}(E\times F)=\sigma_{c(X)}(E)\times\sigma_{c(Y)}(F)$ | $X\subseteq attr(E)$, $Y\subseteq attr(F)$ |
| **3c** | $\sigma_{c(X)\wedge c(Y)\wedge c(Z)}(E\times F)=\sigma_{c(Z)}(\sigma_{c(X)}(E)\times\sigma_{c(Y)}(F))$ | $X\subseteq attr(E)$, $Y\subseteq attr(F)$, $Z\subseteq attr(E)\cup attr(F)$ |
| **4** | Raggruppamento di proiezioni: $\ \pi_X(\pi_Y(E))=\pi_X(E)$ | $X\subseteq Y$ |
| **5** | Eliminazione di proiezioni superflue: $\ \pi_X(E)=E$ | $X=attr(E)$ |
| **6** | Anticipazione di $\pi$: $\ \pi_{XY}(E\times F)=\pi_X(E)\times\pi_Y(F)$ | $X\subseteq attr(E)$, $Y\subseteq attr(F)$ |

Perché la 2b: per controllare $c(X)$ gli attributi $X$ devono esserci ancora, quindi la proiezione interna tiene $XY$, e solo dopo la selezione si scende a $Y$.

## 6.2 L'algoritmo

**Prima le selezioni**, finché è possibile (L6 s. 11):

- **A.** si anticipa $\sigma$ rispetto a $\pi$ usando la **2a**
- **B.** si raggruppano le restrizioni usando la **1**
- **C.** si anticipa l'esecuzione di $\sigma$ su $\times$ usando la **3**

**Poi le proiezioni** (L6 s. 12):

- **D.** si eliminano le proiezioni superflue usando la **5**
- **E.** si raggruppano le proiezioni mediante la **4**
- **F.** si anticipa l'esecuzione delle proiezioni rispetto al prodotto usando ripetutamente la **2b** e la **6**

**Esempio** (L6 s. 4-5): i professori che hanno dato a Mario Rossi più di 27.

$$
\pi_{Professore}\big(\sigma_{Nome='Mario\ Rossi'\,\wedge\,Voto>27}(Studenti\bowtie Esami\bowtie Corsi)\big)
$$

*Selezioni.* Nome sta solo in Studenti, Voto solo in Esami: con la 3b

$$
\pi_{Professore}\big(\sigma_{Nome='Mario\ Rossi'}(Studenti)\bowtie\sigma_{Voto>27}(Esami)\bowtie Corsi\big)
$$

*Proiezioni* (passo in più rispetto alla slide). Di Studenti serve solo Matricola per il join, di Esami solo Matricola e Corso:

$$
\pi_{Professore}\big(\pi_{Matricola}(\sigma_{Nome='Mario\ Rossi'}(Studenti))\bowtie\pi_{Matricola,\,Corso}(\sigma_{Voto>27}(Esami))\bowtie Corsi\big)
$$

*Quanto si guadagna.* Supponiamo 1000 studenti, 20 000 esami di cui 4000 con voto $>27$, e un solo Mario Rossi. Il primo join, fatto come prodotto + selezione, passa da $1000\cdot 20\,000=20\,000\,000$ coppie a $1\cdot 4000=4000$.

## 6.3 Distributività

(L6 s. 13-14)

$$
\sigma_C(R_1\cup R_2)=\sigma_C(R_1)\cup\sigma_C(R_2) \qquad \sigma_C(R_1-R_2)=\sigma_C(R_1)-\sigma_C(R_2) \qquad \pi_X(R_1\cup R_2)=\pi_X(R_1)\cup\pi_X(R_2)
$$

$$
\sigma_{C\vee D}(R)=\sigma_C(R)\cup\sigma_D(R) \qquad \sigma_{C\wedge D}(R)=\sigma_C(R)\cap\sigma_D(R) \qquad \sigma_{C\wedge\neg D}(R)=\sigma_C(R)-\sigma_D(R)
$$

(L'ultima vale in assenza di NULL: se $D$ è sconosciuta su $t$, $\neg D$ lo è pure e $t$ non sta a sinistra, ma può stare a destra.)

**Esercizio: non vale** $\pi_X(R_1-R_2)=\pi_X(R_1)-\pi_X(R_2)$. **Controesempio** su attributi $AB$, con $X=A$: $\ R_1=\{(a,1)\}$, $R_2=\{(a,2)\}$.

- $R_1-R_2=\{(a,1)\} \implies \pi_A(R_1-R_2)=\{a\}$
- $\pi_A(R_1)-\pi_A(R_2)=\{a\}-\{a\}=\emptyset$ ∎

È lo stesso motivo per cui in 5.2 la differenza va fatta sulla chiave: proiettando prima, righe diverse diventano uguali.

---

# Parte 2 – SQL: interrogazioni

Fonte: slide dei proff. Pulvirenti, Alaimo, Micale, lezioni 7 e 8, più gli esercizi d'esame. Tra parentesi la slide: (L7 s. 12) = lezione 7, slide 12.

> ℹ️ **Ricorrenze**
>
> Sugli stessi 23 compiti di BD1. Le query sul database della famiglia e quelle d'esame sono state eseguite in MySQL: i risultati riportati sono quelli ottenuti.

| Cosa chiedono | Compiti (su 23) | Dove |
| --- | --- | --- |
| Confronto con la **media** | 7 | 5.3 |
| Massimo di un **conteggio** o di una **somma** | 6 | 5.2 |
| "**Tutti**" (doppio `NOT EXISTS`) | 5 | 4.5 |
| "**Per ogni** X il numero di Y" (2 punti) | i tre da aprile a luglio 2026 | 3.4 |

Il database della famiglia (L7 s. 47), usato in quasi tutti gli esempi:

![[Basi di Dati/immagini/BD-L07-s47.png]]

---

# 1. SELECT di base

## 1.1 Struttura

```sql
SELECT [DISTINCT] Attributi    -- quali colonne
FROM   Tabelle                 -- da dove
[WHERE Condizione]             -- quali righe
```

> 📝 **Semantica (L7 s. 7)**
>
> `SELECT DISTINCT A1,…,An FROM R1,…,Rm WHERE C` equivale a
>
> $$
> \pi_{A_1,\dots,A_n}(\sigma_C(R_1\times R_2\times\dots\times R_m))
> $$

Attenzione ai nomi: `SELECT` è la **proiezione**, mentre la selezione $\sigma$ è `WHERE`. Si legge nell'ordine `FROM` → `WHERE` → `SELECT`.

**Differenza con l'algebra** (L7 s. 17): una relazione è un insieme, mentre in SQL **i duplicati sono mantenuti**. Per eliminarli si scrive `DISTINCT`.

```sql
SELECT padre FROM paternita;           -- Sergio, Luigi, Luigi, Franco, Franco
SELECT DISTINCT padre FROM paternita;  -- Sergio, Luigi, Franco
```

Altre regole: i comandi non sono case sensitive; `*` indica tutte le colonne; nella `SELECT` si possono scrivere espressioni e dare loro un nome (**alias**) con `AS`, opzionale:

```sql
SELECT nome, reddito * 12 AS annuale FROM persone;
```

## 1.2 Condizioni

Confronti: `=`, `<>` (diverso), `<`, `<=`, `>`, `>=`. Le stringhe vanno tra apici singoli.

| Predicato | Significato | Esempio |
| --- | --- | --- |
| `BETWEEN a AND b` | compreso, **estremi inclusi** | `reddito BETWEEN 20 AND 35` |
| `IN (lista)` | uguale a uno dei valori | `nome IN ('Aldo', 'Olga')` |
| `LIKE` | pattern: `%` = zero o più caratteri, `_` = un carattere | `nome LIKE '_a%'` (seconda lettera a) |
| `IS NULL` | valore nullo | `telefono IS NULL` |

Tutti si possono negare: `NOT BETWEEN`, `NOT IN`, `NOT LIKE`, `IS NOT NULL`.

> ⚠️ **Mai `= NULL`**
>
> `telefono = NULL` vale sempre *unknown* e non restituisce nessuna riga, nemmeno quelle con telefono nullo. Si scrive `telefono IS NULL`.

**Precedenza** (L7 s. 35): prima i confronti, poi `NOT`, poi `AND`, infine `OR`. Quindi

```sql
WHERE job = 'SALESMAN' OR job = 'PRESIDENT' AND sal > 1500
```

si legge "tutti i SALESMAN, più i PRESIDENT sopra 1500". Per "SALESMAN o PRESIDENT, purché sopra 1500" servono le parentesi: `(job = 'SALESMAN' OR job = 'PRESIDENT') AND sal > 1500`.

## 1.3 ORDER BY

È sempre l'ultima clausola. `ASC` (crescente) è il default, `DESC` è decrescente. Con più colonne, la seconda decide solo a parità della prima:

```sql
SELECT ename, deptno, sal FROM emp
ORDER BY deptno, sal DESC;     -- per dipartimento, e dentro dal più pagato
```

---

# 2. Join

## 2.1 Le due sintassi

**Padre e madre di ogni persona** (L7 s. 53):

```sql
-- implicita: condizione nella WHERE
SELECT paternita.figlio, padre, madre
FROM   maternita, paternita
WHERE  paternita.figlio = maternita.figlio;

-- esplicita: JOIN ... ON
SELECT paternita.figlio, padre, madre
FROM   maternita JOIN paternita ON paternita.figlio = maternita.figlio;
```

Danno lo stesso risultato: Olga e Filippo (Luigi, Anna), Andrea e Aldo (Franco, Maria). Franco manca perché non se ne conosce la madre: è una riga dangling.

Quella esplicita tiene separate le condizioni di join dai filtri, ed è più difficile dimenticarne una. Se la condizione manca si ottiene il **prodotto cartesiano**: $14$ impiegati e $4$ dipartimenti danno $14\cdot 4=56$ righe (L7 s. 50).

Se un attributo compare in più tabelle va scritto con il prefisso: `paternita.figlio`.

## 2.2 Alias: la stessa tabella due volte

**Persone che guadagnano più dei rispettivi padri** (L7 s. 57). Servono due righe di persone, quella del figlio e quella del padre: due **alias**, come le due copie nell'algebra.

```sql
SELECT f.nome, f.reddito, p.reddito AS redditoPadre
FROM   persone p JOIN paternita ON p.nome = padre
                 JOIN persone f ON figlio = f.nome
WHERE  f.reddito > p.reddito;
```

| nome | reddito | redditoPadre |
| --- | --- | --- |
| Andrea | 21 | 20 |
| Olga | 41 | 40 |

In algebra: $\sigma_{f.reddito>p.reddito}(p\bowtie_{p.nome=padre}paternita\bowtie_{figlio=f.nome}f)$, con $p=f=persone$.

## 2.3 Join esterni

**Padre e, se nota, madre di ogni persona** (L7 s. 58):

```sql
SELECT p.figlio, padre, madre
FROM   paternita p LEFT JOIN maternita m ON p.figlio = m.figlio;
```

Alle quattro righe di prima si aggiunge (Franco, Sergio, NULL).

|  | Righe che mantiene |
| --- | --- |
| `LEFT JOIN` | tutte quelle della tabella a **sinistra** |
| `RIGHT JOIN` | tutte quelle della tabella a **destra** |
| `FULL JOIN` | tutte, di entrambe (standard, ma MySQL dà errore di sintassi) |

> ⚠️ **Filtro in `ON` o in `WHERE`?**
>
> Con un `LEFT JOIN` non è la stessa cosa. La `WHERE` agisce **dopo** il join ed elimina le righe con NULL appena recuperate.
>
> - `… LEFT JOIN maternita m ON p.figlio = m.figlio WHERE madre = 'Anna'` → solo Olga e Filippo, come con un join normale
> - `… LEFT JOIN maternita m ON p.figlio = m.figlio AND madre = 'Anna'` → tutti e 5 i figli, con madre NULL per gli altri tre

## 2.4 NATURAL, USING, CROSS

- `NATURAL JOIN`: uguaglianza su **tutti** gli attributi con lo stesso nome. `Esami NATURAL JOIN Studenti` va bene perché in comune c'è solo Matricola; negli schemi d'esame, dove quasi tutte le tabelle hanno `id` e `nome`, è quasi sempre sbagliato.
- `JOIN … USING (A)`: natural join solo sugli attributi specificati.
- `CROSS JOIN`: prodotto cartesiano.
- `UNION JOIN`: unione esterna.

## 2.5 UNION, INTERSECT, EXCEPT

Sono $\cup$, $\cap$, $-$. **Eliminano i duplicati**; per mantenerli si aggiunge `ALL`.

La notazione è **posizionale**: la prima colonna va con la prima, la seconda con la seconda, e i nomi non contano. (L7 s. 70)

```sql
-- SBAGLIATA: mescola genitori e figli, anche se c'è l'alias
SELECT padre AS genitore, figlio FROM paternita
UNION
SELECT figlio, madre AS genitore FROM maternita;

-- CORRETTA: stesso ordine
SELECT padre AS genitore, figlio FROM paternita
UNION
SELECT madre AS genitore, figlio FROM maternita;
```

---

# 3. Aggregazione

## 3.1 Operatori aggregati

Calcolano **un** valore da un insieme di righe: `COUNT`, `SUM`, `AVG`, `MAX`, `MIN`. Non sono rappresentabili in algebra relazionale (L7 s. 73); fanno eccezione massimo e minimo, che si ottengono con la differenza (BD1, 5.2).

```sql
SELECT AVG(reddito), MIN(reddito), MAX(reddito)
FROM   persone
WHERE  eta < 30;              -- Andrea 21, Aldo 15, Filippo 30  →  22, 15, 30
```

**Le tre forme di COUNT** (L7 s. 82):

|  | Conta | 21, NULL, 21, 35 |
| --- | --- | --- |
| `COUNT(*)` | le righe | 4 |
| `COUNT(reddito)` | i valori non NULL | 3 |
| `COUNT(DISTINCT reddito)` | i valori diversi non NULL | 2 |

`AVG` e `SUM` ignorano i NULL: la media di 30, NULL, 36, 36 è $\frac{30+36+36}{3}=34$, non $\frac{102}{4}$. Se tutti i valori sono nulli, `MAX`, `MIN`, `AVG`, `SUM` danno NULL, mentre `COUNT` dà 0.

## 3.2 GROUP BY

Divide le righe in gruppi e applica l'operatore a ciascuno: **una riga di risultato per gruppo**. (L7 s. 86)

![[Basi di Dati/immagini/BD-L07-s86.png]]

**Il numero di figli di ciascun padre** (L7 s. 93):

```sql
SELECT   padre, COUNT(*) AS NumFigli
FROM     paternita
GROUP BY padre;               -- Sergio 1, Luigi 2, Franco 2
```

> ❗ **Regola (L7 s. 88)**
>
> Tutte le colonne della SELECT che non sono in funzioni di gruppo devono essere nella GROUP BY.

Il motivo: `SELECT nome, MAX(reddito) FROM persone` è scorretta, perché il massimo è uno solo e i nomi sono tanti. *Di chi sarebbe il nome?* Per sapere **chi** ha il reddito massimo serve una sottoquery (5.1).

Con più colonne, un gruppo è formato dalle righe uguali su **tutte**: `GROUP BY deptno, job` fa un gruppo per ogni coppia (dipartimento, lavoro).

## 3.3 HAVING

`WHERE` filtra le righe **prima** di raggruppare, `HAVING` filtra i gruppi **dopo**. (L7 s. 96)

![[Basi di Dati/immagini/BD-L07-s96.png]]

```sql
SELECT   deptno, MAX(sal)
FROM     emp
GROUP BY deptno
HAVING   MAX(sal) > 2900;
```

**Regola generale** (L8 s. 5): solo i predicati in cui compaiono operatori aggregati devono essere argomento della clausola HAVING. Tutto il resto va nella WHERE.

**Esempio con entrambe** (L7 s. 99): le somme dei salari per lavoro, esclusi i venditori, se superano 5000.

```sql
SELECT   job, SUM(sal) AS payroll
FROM     emp
WHERE    job NOT LIKE 'SALES%'    -- 1. tolgo le righe dei venditori
GROUP BY job                      -- 2. raggruppo le altre
HAVING   SUM(sal) > 5000          -- 3. tengo i gruppi sopra 5000
ORDER BY SUM(sal);                -- 4. ordino
```

**Esempio** (L8 s. 3-4): nome, matricola, voto minimo, massimo e medio per gli studenti che hanno dato più di 8 materie.

```sql
SELECT   Nome, Studenti.Matricola, MIN(Voto), MAX(Voto), AVG(Voto)
FROM     Esami JOIN Studenti ON Esami.Matricola = Studenti.Matricola
GROUP BY Nome, Studenti.Matricola
HAVING   COUNT(*) > 8;
```

Si raggruppa anche per Matricola, altrimenti due omonimi finirebbero nello stesso gruppo. (Nella slide è scritto solo `Matricola`, che è ambiguo perché sta in entrambe le tabelle.)

## 3.4 "Per ogni X, il numero di Y"

> 📝 **All'esame: 2 punti in tutti e tre i compiti da aprile a luglio 2026**
>
> *Per ogni categoria di modello il numero di veicoli*, *per ogni città con un teatro il numero di repliche*, *per ogni categoria di camera il numero di camere*.

**29/4/2026.** Modello(id\_modello, …, categoria), Veicolo(targa, modello, …):

```sql
SELECT   categoria, COUNT(targa) AS num_veicoli
FROM     Modello LEFT JOIN Veicolo ON modello = id_modello
GROUP BY categoria;
```

Due scelte importanti:

- **`LEFT JOIN`**: una categoria senza veicoli deve comparire con 0. Con il join normale sparirebbe.
- **`COUNT(targa)`** e non `COUNT(*)`: la categoria senza veicoli ha comunque una riga, con targa NULL. `COUNT(*)` darebbe 1, `COUNT(targa)` dà 0.

> ✏️ **Gli altri due**
>
> ```sql
> -- 23/6/2026
> SELECT   citta, COUNT(id_replica) AS num_repliche
> FROM     Teatro LEFT JOIN Replica ON teatro = id_teatro
> GROUP BY citta;
>
> -- 14/7/2026
> SELECT   id_categoria, nome_categoria, COUNT(id_camera) AS num_camere
> FROM     CategoriaCamera LEFT JOIN Camera ON categoria = id_categoria
> GROUP BY id_categoria, nome_categoria;
> ```
>
> Se "repliche andate in scena" si intende come già avvenute, la condizione sulla data va nella `ON` (2.3): `ON teatro = id_teatro AND data_ora <= CURRENT_TIMESTAMP`.

---

# 4. Interrogazioni nidificate

Una query dentro la `WHERE` di un'altra. Serve quando la condizione dipende da un risultato da calcolare.

## 4.1 Confronto con un solo valore

`Attributo op (Sottoselect)`, con op in `=, <>, >, >=, <, <=`. La sottoselect deve dare **un solo elemento** o essere vuota.

**Nome e reddito del padre di Franco** (L8 s. 12):

```sql
SELECT nome, reddito
FROM   persone
WHERE  nome = (SELECT padre FROM paternita WHERE figlio = 'Franco');   -- Sergio, 35
```

Va bene perché di padre ce n'è uno. Se la sottoselect restituisce più righe, la query va in errore.

## 4.2 ANY, ALL, IN

Quando la sottoselect restituisce **più righe** (L8 s. 13):

- `op ANY`: vero se **almeno uno** dei valori restituiti soddisfa la condizione
- `op ALL`: vero se **tutti** i valori restituiti soddisfano la condizione
- `IN` è sinonimo di `= ANY`
- `NOT IN` è sinonimo di `<> ALL`

**Padri di persone che guadagnano più di 20** (L8 s. 15):

```sql
SELECT nome, reddito
FROM   persone
WHERE  nome IN (SELECT padre
                FROM   paternita JOIN persone ON figlio = nome
                WHERE  reddito > 20);        -- Luigi 40, Franco 20
```

**Chi non ha figli.** La negazione, come la differenza dell'algebra:

```sql
SELECT nome FROM persone
WHERE  nome NOT IN (SELECT padre FROM paternita)
  AND  nome NOT IN (SELECT madre FROM maternita);   -- Andrea, Aldo, Filippo, Olga
```

Si può confrontare anche una coppia: `WHERE (Nome, Cognome) IN (SELECT Nome, Cognome …)` (L8 s. 28).

## 4.3 EXISTS e query correlate

`EXISTS (Sottoselect)` è vero se la sottoselect restituisce **almeno una riga**. Non importa cosa contiene, quindi si scrive `SELECT *`.

Di solito la query interna usa una variabile di quella esterna: è **correlata**, e viene eseguita una volta per ciascuna ennupla dell'interrogazione esterna.

**Studenti che hanno un omonimo** (L8 s. 25):

```sql
SELECT *
FROM   Student S
WHERE  EXISTS (SELECT *
               FROM   Student S2
               WHERE  S2.Nome = S.Nome AND S2.Cognome = S.Cognome
                 AND  S2.Matricola <> S.Matricola);
```

Si legge: fisso uno studente S, cerco un **altro** studente con gli stessi dati. Senza `S2.Matricola <> S.Matricola` ognuno troverebbe sé stesso. Con `NOT EXISTS` si ottengono gli studenti **senza** omonimi.

**Visibilità** (L8 s. 21, 27): un blocco interno vede le variabili di quelli più esterni, non viceversa, e due sottoquery allo **stesso livello** non si vedono a vicenda. Un nome senza prefisso si riferisce alla variabile più vicina.

## 4.4 "I cui … tutti"

**I padri i cui figli guadagnano tutti più di venti** (L8 s. 24). Si riscrive con la doppia negazione: *non esiste* un loro figlio che guadagna al massimo 20.

```sql
SELECT DISTINCT padre
FROM   paternita z
WHERE  NOT EXISTS (SELECT *
                   FROM   paternita w JOIN persone ON w.figlio = nome
                   WHERE  w.padre = z.padre AND reddito <= 20);
```

Risultato: **Luigi** (Olga 41, Filippo 30). Franco ha Aldo con 15; Sergio ha Franco con esattamente 20.

La forma è $\forall x\,P(x)\iff\neg\exists x\,\neg P(x)$: si nega la condizione, quindi `> 20` diventa `<= 20`.

## 4.5 "Tutti": il doppio NOT EXISTS

> 📝 **All'esame: 5 compiti su 23 in SQL**
>
> È la divisione dell'algebra (BD1, 4.6). *Interventi effettuati in tutte le città* (4/12/2024 C).

**Clienti che hanno fatto ordini a TUTTI gli agenti di Catania** (L8 s. 30-31).

SQL non ha il $\forall$, quindi lo si toglie con una doppia negazione:

$$
\forall z\,\exists y\ \ ordine(y,x,z)\iff\nexists z\,\nexists y\ \ ordine(y,x,z)
$$

A parole: *non esiste* un agente di Catania a cui il cliente *non* ha fatto ordini.

```sql
SELECT C.CodiceCliente
FROM   Clienti C                               -- candidato x
WHERE  NOT EXISTS
   (SELECT * FROM Agenti A                     -- un agente di Catania...
    WHERE  A.Zona = 'Catania'
      AND  NOT EXISTS
         (SELECT * FROM Ordini V               -- ...senza ordini del cliente
          WHERE  V.CodiceCliente = C.CodiceCliente
            AND  V.CodiceAgente  = A.CodiceAgente));
```

Lo schema è sempre lo stesso, a tre livelli:

1. fuori, **chi** sto cercando;
2. nel mezzo, l'insieme del "**tutti**", con il suo filtro (`Zona = 'Catania'`);
3. dentro, il **collegamento** tra i due, con un'uguaglianza verso ciascuno dei livelli sopra.

**Esempio.** I clienti che hanno noleggiato tutti i modelli SUV, la stessa query del 29/4/2026 fatta in algebra:

```sql
SELECT nome, cognome
FROM   Cliente c
WHERE  NOT EXISTS
   (SELECT * FROM Modello m
    WHERE  m.categoria = 'SUV'
      AND  NOT EXISTS
         (SELECT * FROM Noleggio n JOIN Veicolo v ON n.veicolo = v.targa
          WHERE  n.cliente = c.cod_fiscale AND v.modello = m.id_modello));
```

**Alternativa con il conteggio**: ha noleggiato tanti SUV diversi quanti ne esistono.

```sql
SELECT   n.cliente
FROM     Noleggio n JOIN Veicolo v ON n.veicolo = v.targa
                    JOIN Modello m ON v.modello = m.id_modello
WHERE    m.categoria = 'SUV'
GROUP BY n.cliente
HAVING   COUNT(DISTINCT m.id_modello) =
         (SELECT COUNT(*) FROM Modello WHERE categoria = 'SUV');
```

Il `DISTINCT` è obbligatorio: chi noleggia due volte lo stesso modello verrebbe contato due volte. Le due versioni differiscono solo se non esistono SUV: con il doppio `NOT EXISTS` risultano tutti i clienti, con il conteggio nessuno.

> ✏️ **Interventi effettuati in tutte le città (4/12/2024 C)**
>
> Immobile(id, cliente, citta, …), Ristrutturazione(id, immobile, …), Intervento(id, descrizione, …), DettaglioRistrutturazione(id, ristrutturazione, intervento, …). Non c'è una tabella delle città: l'insieme del "tutti" si ricava da Immobile.
>
> ```sql
> SELECT i.id, i.descrizione
> FROM   Intervento i
> WHERE  NOT EXISTS
>    (SELECT * FROM Immobile c
>     WHERE  NOT EXISTS
>        (SELECT *
>         FROM   DettaglioRistrutturazione d
>                JOIN Ristrutturazione r ON d.ristrutturazione = r.id
>                JOIN Immobile im        ON r.immobile = im.id
>         WHERE  d.intervento = i.id AND im.citta = c.citta));
> ```

## 4.6 NULL nelle sottoquery

Le righe si tengono solo se la condizione è **vera**: *unknown* le scarta. Tabella madri (L8 s. 38):

| madre | figlio | anni |
| --- | --- | --- |
| Maria | Luigi | 30 |
| Maria | Agata | NULL |
| Carla | Francesco | NULL |

| Condizione | Risultato | Perché |
| --- | --- | --- |
| `anni > 30` | vuoto | 30 non è > 30, gli altri unknown |
| `madre = 'Carla' AND anni > 30` | vuoto | T and U = U |
| `madre = 'Carla' OR anni > 30` | Carla | T or U = T |
| `anni >= ALL (SELECT anni FROM madri)` | **vuoto** | $30\geq NULL$ è unknown |
| `anni = (SELECT MAX(anni) FROM madri)` | Maria | `MAX` ignora i NULL |

> ⚠️ **`NOT IN` con un NULL nella sottoquery**
>
> `x NOT IN (30, NULL)` significa $x\neq 30\wedge x\neq NULL$, che non è mai vero: il risultato è **sempre vuoto**. Se la colonna può essere nulla si aggiunge `WHERE col IS NOT NULL` nella sottoquery, oppure si usa `NOT EXISTS`.

Precisazione sulla slide 37: `op ALL` con un NULL fra i valori è unknown solo se nessun altro valore lo rende già **falso** (F and U = F). In una `WHERE` non cambia nulla, perché la riga è scartata in entrambi i casi.

---

# 5. Massimi e medie

## 5.1 Massimo, anche per gruppo

**Chi ha il reddito più alto** (Luisa, 87). Tre modi equivalenti se non ci sono NULL:

```sql
SELECT nome FROM persone
WHERE  reddito = (SELECT MAX(reddito) FROM persone);

SELECT nome FROM persone
WHERE  reddito >= ALL (SELECT reddito FROM persone);

SELECT nome FROM persone p
WHERE  NOT EXISTS (SELECT * FROM persone WHERE reddito > p.reddito);
```

Il terzo è la traduzione di quello che si fa in algebra: nessuno lo supera.

**Per gruppo: il figlio più ricco di ogni padre.** La sottoquery diventa correlata e calcola il massimo **dello stesso gruppo**:

```sql
SELECT p.padre, p.figlio, f.reddito
FROM   paternita p JOIN persone f ON p.figlio = f.nome
WHERE  f.reddito = (SELECT MAX(f2.reddito)
                    FROM   paternita p2 JOIN persone f2 ON p2.figlio = f2.nome
                    WHERE  p2.padre = p.padre);
```

Risultato: Sergio → Franco 20, Luigi → Olga 41, Franco → Andrea 21. Un semplice `GROUP BY padre` darebbe i massimi, ma non **quale** figlio.

**Due condizioni in cascata** (L8 s. 35): le marche di PC che hanno il processore più veloce tra tutti i PC con la minor quantità di RAM.

```sql
SELECT Prodotto.marca
FROM   PC p1 JOIN Prodotto ON p1.modello = Prodotto.modello
WHERE  NOT EXISTS (SELECT * FROM PC WHERE PC.ram < p1.ram)      -- RAM minima
  AND  p1.velocità >= ALL (SELECT velocità FROM PC
                           WHERE  PC.ram = p1.ram);            -- il più veloce tra quelli
```

Il secondo massimo si calcola solo tra i PC con la **stessa RAM** di p1, non tra tutti.

## 5.2 Massimo di un conteggio o di una somma

> 📝 **All'esame: 6 compiti su 23**
>
> Si riconosce da "**il maggior numero di**" o "**la somma più alta**".

`MAX(COUNT(*))` **non si può scrivere**: gli aggregati non si annidano. Si confronta ogni gruppo con tutti gli altri. I padri con più figli:

```sql
SELECT   padre
FROM     paternita
GROUP BY padre
HAVING   COUNT(*) >= ALL (SELECT COUNT(*) FROM paternita GROUP BY padre);  -- Luigi, Franco
```

Con una somma è identico: `HAVING SUM(…) >= ALL (SELECT SUM(…) … GROUP BY …)`.

In alternativa si usa una **vista** con i conteggi, e il problema torna a essere un massimo normale. È la strada più leggibile quando il conteggio richiede molti join, o quando serve il massimo per gruppo:

```sql
CREATE VIEW NumFigli (padre, n) AS
  SELECT padre, COUNT(*) FROM paternita GROUP BY padre;

SELECT padre FROM NumFigli
WHERE  n = (SELECT MAX(n) FROM NumFigli);
```

## 5.3 Confronto con la media

> 📝 **All'esame: 7 compiti su 23**
>
> *Immobili con costo complessivo maggiore di quello medio degli immobili della stessa dimensione* (4/12/2024 B). La media compare anche nei trigger del 19/2/2026.

**Media semplice.** Chi guadagna più della media (36,6): Maria 42, Luigi 40, Olga 41, Luisa 87.

```sql
SELECT nome, reddito FROM persone
WHERE  reddito > (SELECT AVG(reddito) FROM persone);
```

**Media di somme** (L8 s. 20): i dipartimenti con una somma di salari maggiore della somma media per dipartimento. Non potendo scrivere `AVG(SUM(…))`, si mette la somma in una sottoquery nella `FROM`:

```sql
SELECT   Dept
FROM     Emp
GROUP BY Dept
HAVING   SUM(Salary) > (SELECT AVG(Totale.SalTot)
                        FROM  (SELECT SUM(Salary) AS SalTot
                               FROM   Emp
                               GROUP BY Dept) AS Totale);
```

La sottoquery nella `FROM` deve avere un nome (`AS Totale`).

**Media del proprio gruppo (4/12/2024 B).** *Per ogni dimensione trova gli immobili che hanno avuto le ristrutturazioni con un costo complessivo maggiore di quello medio degli immobili della stessa dimensione* (4 punti).

1. Costo complessivo di ogni immobile: una somma per gruppo, in una vista.
2. Confronto con la media degli immobili di **uguale dimensione**: sottoquery correlata.

```sql
CREATE VIEW CostiPerImmobile (immobile, dimensione, costo) AS
  SELECT   i.id, i.dimensione, SUM(r.costo_totale)
  FROM     Immobile i JOIN Ristrutturazione r ON i.id = r.immobile
  GROUP BY i.id, i.dimensione;

SELECT   c1.dimensione, c1.immobile
FROM     CostiPerImmobile c1
WHERE    c1.costo > (SELECT AVG(c2.costo)
                     FROM   CostiPerImmobile c2
                     WHERE  c2.dimensione = c1.dimensione)
ORDER BY c1.dimensione;
```

---

# 6. Riepilogo

**Sintassi completa** (L8 s. 2), con l'ordine in cui le clausole vengono valutate:

```sql
SELECT   attributi o espressioni      -- 5
FROM     tabelle                      -- 1
WHERE    condizioni sulle righe       -- 2
GROUP BY attributi                    -- 3
HAVING   condizioni sui gruppi        -- 4
ORDER BY attributi                    -- 6
```

**Dall'algebra a SQL**

| Nel testo | Algebra | SQL |
| --- | --- | --- |
| "non", "mai" | $-$ | `NOT IN` / `NOT EXISTS` |
| "solo" | chi l'ha fatto $-$ chi ha fatto altro | `NOT IN` (chi ha fatto altro) |
| "tutti" | $\div$ | doppio `NOT EXISTS` |
| "massimo" | tutti $-$ superati | `= (SELECT MAX…)` o `>= ALL` |
| "massimo per gruppo" | theta join con gruppo uguale | sottoquery correlata |
| "almeno due" | join con sé stessa | `HAVING COUNT(*) >= 2` |
| "per ogni X il numero di Y" | impossibile | `LEFT JOIN + GROUP BY` |
| "più della media" | impossibile | `> (SELECT AVG…)` |

> ✏️ **Esercizi sui quadri (L8 s. 6-9)**
>
> Quadri(Pittore, Titolo, DataCreazione, NomeMuseo), Musei(NomeMuseo, Citta, Curatore), Costo(Titolo, Prezzo).
>
> *Elenco dei musei e del valore medio dei quadri posseduti*
>
> ```sql
> SELECT   q.NomeMuseo, AVG(c.Prezzo) AS prezzo_medio
> FROM     Quadri q JOIN Costo c ON q.Titolo = c.Titolo
> GROUP BY q.NomeMuseo;
> ```
>
> *Il numero di quadri per ogni pittore fra tutti i musei parigini*
>
> ```sql
> SELECT   q.Pittore, COUNT(*) AS numero_quadri
> FROM     Musei m JOIN Quadri q ON m.NomeMuseo = q.NomeMuseo
> WHERE    m.Citta = 'Parigi'
> GROUP BY q.Pittore;
> ```
>
> Il filtro su Parigi va nella `WHERE` e non nella `HAVING`: riguarda le righe, non i gruppi.

---

# Parte 3 – SQL: definizione, viste e trigger

Fonte: slide dei proff. Pulvirenti, Alaimo, Micale, lezioni 9, 10, 11, più gli esercizi d'esame. Tra parentesi la slide: (L9 s. 12) = lezione 9, slide 12.

> ℹ️ **Ricorrenze**
>
> **18 compiti su 23** chiedono un vincolo, un'asserzione o un trigger, e quelli del 2026 chiedono **sempre** un trigger (5 punti, o 7 il 19 febbraio). È la parte che conviene preparare meglio: la ricetta e gli esercizi svolti sono nei paragrafi 6.6 e 6.7.

> ℹ️ **Sintassi usata**
>
> Le slide usano la sintassi standard SQL:1999, DB2 e Oracle. Qui gli esempi delle slide sono in quella sintassi, mentre gli esercizi d'esame sono in **MySQL**, dove li ho eseguiti e controllati.

---

# 1. Creare le tabelle

## 1.1 Schema

```sql
CREATE SCHEMA Nome AUTHORIZATION Utente Definizioni;   -- crea il database
DROP SCHEMA Nome [RESTRICT | CASCADE];                 -- lo cancella
```

`RESTRICT`: non viene eseguito se il database non è vuoto. `CASCADE`: rimuove automaticamente tutti i dati presenti.

## 1.2 CREATE TABLE

Definisce uno schema di relazione e ne crea un'istanza vuota; specifica attributi, domini e vincoli. (L9 s. 7)

```sql
CREATE TABLE Impiegato (
  Matricola CHAR(6) PRIMARY KEY,
  Nome      CHAR(20) NOT NULL,
  Cognome   CHAR(20) NOT NULL,
  Dipart    CHAR(15),
  Stipendio NUMERIC(9) DEFAULT 0,
  FOREIGN KEY (Dipart) REFERENCES Dipartimento(NomeDip),
  UNIQUE (Cognome, Nome)
);
```

| Tipo | Contenuto |
| --- | --- |
| `CHAR(n)` | stringhe di lunghezza n |
| `VARCHAR(n)` | stringhe di lunghezza variabile, al massimo n caratteri |
| `INTEGER`, `REAL`, `FLOAT(p)` | numeri |
| `NUMERIC(p, s)` | p cifre di cui s decimali |
| `DATE`, `TIME` | date e ore |

Si può definire un proprio **dominio**, riutilizzabile in più tabelle (L9 s. 12):

```sql
CREATE DOMAIN Voto AS SMALLINT DEFAULT NULL
CHECK (value >= 18 AND value <= 30);
```

## 1.3 Modificare i dati

```sql
INSERT INTO Esami VALUES ('DB1', 123456, 27);
INSERT INTO Esami (Corso, Matricola) VALUES ('DB1', 123456);  -- Voto prende il default
DELETE FROM Esami WHERE Matricola = 123456;
UPDATE Aule SET Aula = 126 WHERE Aula = 3;
```

Senza `WHERE`, `DELETE` e `UPDATE` agiscono su **tutte** le righe.

Altri modi di creare tabelle: `CREATE TABLE FuoriCorso LIKE Studenti` copia solo lo schema; `CREATE TABLE EsamiBuoni AS SELECT * FROM Esami WHERE Voto > 27` crea una tabella con il risultato. Uno schema si modifica con `ALTER TABLE` e si cancella con `DROP TABLE`.

---

# 2. Vincoli d'integrità

Vengono controllati a ogni `INSERT`, `DELETE` e `UPDATE`: devono essere sempre soddisfatti, altrimenti la transazione fallisce, oppure si definiscono azioni correttive (L9 s. 13).

Qui ogni riga contiene un errore che un vincolo avrebbe impedito (L9 s. 25): voto 32, lode con 27, studente 739430 inesistente, matricola 787643 assegnata a due persone.

![[Basi di Dati/immagini/BD-L09-s25.png]]

## 2.1 Vincoli intrarelazionali

- `NOT NULL`: il valore è obbligatorio.
- `UNIQUE`: non ci sono due righe con lo stesso valore. Definisce una chiave.
- `PRIMARY KEY`: chiave primaria, **una sola** per tabella, implica `NOT NULL`.
- `DEFAULT`: valore assegnato se non viene indicato.
- `CHECK (condizione)`: i valori ammessi, anche confrontando più attributi della stessa riga.

Se la chiave ha un solo attributo si può scrivere accanto a questo, altrimenti va in fondo.

> ⚠️ **Chiavi su più attributi (L9 s. 20)**
>
> `UNIQUE (Cognome, Nome)`: non possono ripetersi **insieme**. Mario Rossi e Luca Rossi vanno bene.\
> `Nome … UNIQUE, Cognome … UNIQUE`: ciascuno è unico **da solo**. Non potrebbero esserci due Rossi. Non è la stessa cosa!

La tabella Esami corretta (L9 s. 26):

```sql
CREATE TABLE Esami (
  Studente CHAR(6),
  Corso    INTEGER,
  Voto     INTEGER NOT NULL CHECK (Voto >= 18 AND Voto <= 30),
  Lode     INTEGER NOT NULL DEFAULT 0,
  CHECK ((Lode = 0) OR (Voto = 30 AND Lode = 1)),
  PRIMARY KEY (Studente, Corso),
  FOREIGN KEY (Studente) REFERENCES Studenti(Matricola),
  FOREIGN KEY (Corso)    REFERENCES Corsi(Corso)
);
```

Il secondo `CHECK` si legge: o non c'è la lode, oppure c'è e il voto è 30. (Nella slide 27 il controllo sul voto è scritto `18 >= Voto AND Voto <= 31`, con il verso sbagliato: la versione giusta è questa.)

## 2.2 Chiavi esterne

`REFERENCES` accanto all'attributo, oppure `FOREIGN KEY … REFERENCES …` in fondo, obbligatorio se la chiave esterna ha più attributi:

```sql
CREATE TABLE Infrazioni (
  Codice    CHAR(6) PRIMARY KEY,
  Data      DATE NOT NULL,
  Vigile    INTEGER NOT NULL REFERENCES Vigili(Matricola),
  Provincia CHAR(2),
  Numero    CHAR(6),
  FOREIGN KEY (Provincia, Numero) REFERENCES Auto(Provincia, Numero)
);
```

L'**inserimento** di una riga che riferisce un valore inesistente viene sempre rifiutato. Per la **cancellazione** della riga riferita si può scegliere la reazione. Qui si cancella il progetto XYZ, a cui lavora Neri (L9 s. 32):

![[Basi di Dati/immagini/BD-L09-s32.png]]

| Clausola | Effetto (L9 s. 31) | Nell'esempio |
| --- | --- | --- |
| `ON DELETE NO ACTION` | rifiuta l'operazione | XYZ non può essere cancellato |
| `ON DELETE CASCADE` | cancella tutte le $n$-uple con valori della chiave esterna corrispondenti | sparisce anche la riga di Neri |
| `ON DELETE SET NULL` | assegna NULL agli attributi della chiave esterna | Neri resta, con Progetto = NULL |

`SET NULL` non è possibile se l'attributo è `NOT NULL` o fa parte della chiave primaria.

## 2.3 Vincoli con query: CHECK e ASSERTION

Alcuni vincoli coinvolgono **più righe o più tabelle**. Nello standard si esprimono mettendo una query nella condizione.

**CHECK con sottoquery**, su una tabella (L10 s. 19): il dipartimento Amministrazione abbia meno di 100 dipendenti, con uno stipendio medio superiore ai 40 mila €.

```sql
CHECK (100 > (SELECT COUNT(*) FROM Impiegato
              WHERE Dipartimento = 'Amministrazione')
   AND 40000 < (SELECT AVG(Stipendio) FROM Impiegato
                WHERE Dipartimento = 'Amministrazione'))
```

(La slide usa `>=` e `<=`: con "meno di" e "superiore" servono i confronti stretti.)

**ASSERTION**, a livello di schema, quindi non legata a una sola tabella:

```sql
CREATE ASSERTION Nome CHECK (condizione);
```

Una condizione universale ("per ogni … vale …") si scrive al contrario: **non esiste una riga che la viola**.

$$
\forall x\,P(x)\iff\nexists x\,\neg P(x)\qquad\longrightarrow\qquad\texttt{CHECK (NOT EXISTS (SELECT le violazioni))}
$$

**Esempio** (L10 s. 20): il massimo degli stipendi degli impiegati di dipartimenti con sede a Firenze sia minore dello stipendio di tutti gli impiegati del dipartimento Direzione. Violazione: un impiegato di Firenze che guadagna **almeno** quanto il meno pagato della Direzione.

```sql
CREATE ASSERTION ControlloSalari
CHECK (NOT EXISTS (
  SELECT *
  FROM   Impiegato I JOIN Dipartimento D ON I.Dipartimento = D.Nome
  WHERE  D.Città = 'Firenze'
    AND  Stipendio >= (SELECT MIN(Stipendio) FROM Impiegato
                       WHERE  Dipartimento = 'Direzione')));
```

(La slide ha `>`, che lascia passare il caso di stipendi uguali.)

**All'esame (5/12/2022).** *Creare un vincolo che non permetta di inserire due piazzamenti con la stessa posizione per persone diverse dello stesso evento* (4 punti):

```sql
CREATE ASSERTION EvitaPiazzamentiDuplicati
CHECK (NOT EXISTS (
  SELECT * FROM Piazzamento p1, Piazzamento p2
  WHERE  p1.evento = p2.evento
    AND  p1.piazzamento = p2.piazzamento
    AND  p1.persona <> p2.persona));
```

> ⚠️ **Cosa funziona davvero**
>
> Le asserzioni e i `CHECK` con sottoquery sono nello standard, ma **MySQL li rifiuta entrambi** (provato). In pratica si usano i **trigger**. All'esame: se il testo dice "vincolo" le soluzioni dei prof usano sia asserzioni sia trigger; se dice "trigger", come il 14/7/2026, serve il trigger.

---

# 3. Controllo dell'accesso e transazioni

*(Le transazioni hanno una lezione dedicata più avanti nel corso: qui c'è solo l'introduzione della lezione 11.)*

## 3.1 Privilegi

Si specifica **chi** può fare **cosa** su **quale risorsa** (tabelle, singoli attributi, viste, domini). Il creatore di una risorsa ha tutti i privilegi su di essa.

Privilegi: `insert`, `update`, `delete`, `select`, `references` (definire chiavi esterne verso la risorsa), `usage` (usare, per esempio, un dominio).

```sql
GRANT SELECT ON Department TO Stefano;                    -- concede
GRANT SELECT ON Department TO Stefano WITH GRANT OPTION;  -- può trasmetterlo ad altri
REVOKE SELECT ON Department FROM Stefano CASCADE;         -- revoca, anche a chi l'ha avuto da lui
```

Per autorizzare un utente a vedere **solo alcune righe** si definisce una vista con una condizione di selezione, e si dà l'autorizzazione sulla vista anziché sulla tabella di base (L11 s. 7).

## 3.2 Transazioni

> 📝 **Definizione (L11 s. 9)**
>
> **Transazione**: insieme di operazioni da considerare indivisibile ("atomico"), corretto anche in presenza di concorrenza e con effetti definitivi.

**Esempio**: spostare 10 € da un conto a un altro.

```sql
START TRANSACTION;
UPDATE ContoCorrente SET Saldo = Saldo - 10 WHERE NumeroConto = 12345;
UPDATE ContoCorrente SET Saldo = Saldo + 10 WHERE NumeroConto = 55555;
COMMIT;
```

| Proprietà ACIDE | Significato | Nell'esempio |
| --- | --- | --- |
| **A**tomicità | eseguita per intero o per niente | o si fanno prelievo e versamento, o nessuno dei due |
| **C**onsistenza | al termine i vincoli sono soddisfatti | durante può mancare 10 €, alla fine no |
| **I**solamento | l'effetto di transazioni concorrenti equivale all'esecuzione separata | due assegni incassati insieme vengono contati entrambi |
| **D**urabilità | dopo il commit il risultato è definitivo, anche in presenza di guasti | il trasferimento resta anche se il server si spegne |

`COMMIT` rende definitive le operazioni, `ROLLBACK` rinuncia a tutte quelle fatte dall'inizio della transazione. In modalità **autocommit** ogni operazione forma una transazione da sola.

---

# 4. Viste

## 4.1 Definizione

Una tabella **virtuale**: si usa come una tabella, ma i dati vengono calcolati ogni volta dalla query che la definisce.

```sql
CREATE VIEW NomeVista [(Attributo {, Attributo})] AS Query-Select;
```

**Esempio** (L10 s. 4 e 8):

```sql
CREATE VIEW MediaVoti (Matricola, Media) AS
  SELECT Matricola, AVG(Voto) FROM Esami GROUP BY Matricola;

SELECT Nome, Media
FROM   Studenti JOIN MediaVoti ON Studenti.Matricola = MediaVoti.Matricola;
```

`DROP VIEW Nome` cancella la vista ma **non** altera le tabelle su cui si basa. Con `RESTRICT` non viene cancellata se è usata in altre viste; con `CASCADE` vengono rimosse anche quelle.

## 4.2 A cosa servono

**1. Scomporre query complesse.** `AVG(COUNT(*))` non si può scrivere. Con una vista il conteggio diventa una colonna normale (L10 s. 5-6):

```sql
CREATE VIEW AgPerZona (Zona, NumAg) AS
  SELECT Zona, COUNT(*) FROM Agenti GROUP BY Zona;

SELECT AVG(NumAg) FROM AgPerZona;
```

**2. Proteggere i dati.** Di ClientiBanca(Nome, Indirizzo, Saldo) si mostra solo una parte:

```sql
CREATE VIEW ClientiInd AS SELECT Nome, Indirizzo FROM ClientiBanca;
```

**3. Mascherare una riorganizzazione** (L10 s. 10). È l'**indipendenza logica** di BD1 1.3. Agenti(CodiceAgente, Nome, Zona, Commissione, Supervisore): il supervisore viene assegnato alla zona invece che al singolo agente.

```sql
CREATE TABLE Zone AS SELECT DISTINCT Zona, Supervisore FROM Agenti;
CREATE TABLE NuoviAgenti AS SELECT CodiceAgente, Nome, Zona, Commissione FROM Agenti;
DROP TABLE Agenti;
CREATE VIEW Agenti AS SELECT * FROM NuoviAgenti NATURAL JOIN Zone;
```

Chi scriveva `SELECT … FROM Agenti` continua a farlo, senza sapere che Agenti ora è una vista.

**Esempio d'uso** (L10 s. 17). *Il massimo numero di passeggeri che possono arrivare in un aeroporto italiano dalla Francia di giovedì; se vi sono più voli, si devono sommare i passeggeri.* È il massimo di una somma: la somma va nella vista.

```sql
CREATE VIEW Passeggeri (Numero) AS
  SELECT   SUM(NumPasseggeri)
  FROM     AEROPORTO A1 JOIN VOLO  ON A1.Città = CittaPart
                        JOIN AEROPORTO A2 ON A2.Città = CittaArr
                        JOIN AEREO ON VOLO.TipoAereo = AEREO.TipoAereo
  WHERE    A1.Nazione = 'Francia' AND A2.Nazione = 'Italia' AND GiornoSett = 'Giovedì'
  GROUP BY A2.Città;

SELECT MAX(Numero) FROM Passeggeri;
```

Aeroporto compare due volte perché ogni volo ne ha due: partenza e arrivo.

**Altro esempio** (L10 s. 18). *Per ogni dipartimento il valore medio degli stipendi superiori alla media del dipartimento*:

```sql
CREATE VIEW SalariSopraMedia (Dipartimento, Stipendio) AS
  SELECT   Dipartimento, AVG(Stipendio)
  FROM     Impiegato I
  WHERE    Stipendio > (SELECT AVG(I2.Stipendio) FROM Impiegato I2
                        WHERE  I.Dipartimento = I2.Dipartimento)
  GROUP BY Dipartimento;
```

Con stipendi 10, 20, 30: la media è 20, sopra c'è solo 30, quindi il risultato è 30.

## 4.3 Aggiornare una vista

Un `INSERT` sulla vista deve diventare un `INSERT` sulla tabella di base, e non sempre è possibile.

> ❗ **Principio di base (L10 s. 16)**
>
> Ogni riga ed ogni colonna della VIEW deve corrispondere ad una ed una sola riga ed una ed una sola colonna della tabella base.

| Vista | Aggiornabile? |
| --- | --- |
| su una sola tabella, con la chiave primaria | in genere sì |
| su più tabelle (join) | in genere no |
| con funzioni di aggregazione | **mai**: che voto cambio per portare la media a 30? |

Le colonne che la vista non mostra prendono NULL o il default; se non è permesso, l'inserimento fallisce.

**WITH CHECK OPTION** (L10 s. 13-14):

```sql
CREATE VIEW ImpiegatoRossi AS
  SELECT * FROM Impiegato WHERE Cognome = 'Rossi'
  WITH CHECK OPTION;
```

Inserendo un 'Bianchi' attraverso questa vista:

- **senza** l'opzione in genere è permesso: la riga finisce nella tabella di base, ma dalla vista non si vede;
- **con** l'opzione l'inserimento fallisce.

---

# 5. Altri costrutti

## 5.1 Ricorsione

L'algebra ha dei limiti: non può calcolare nuovi valori (somme, medie) e non può esprimere interrogazioni ricorsive come la **chiusura transitiva**: per ogni impiegato, tutti i superiori, cioè il capo, il capo del capo, e così via. (L10 s. 22-23)

![[Basi di Dati/immagini/BD-L10-s23.png]]

Con un join della relazione con sé stessa si trovano i superiori a distanza 2, con due join quelli a distanza 3. Ma quanti join servono? Dipende dai dati, e non c'è limite: nessuna espressione fissa va bene per ogni relazione.

SQL:1999 introduce le viste ricorsive. **Tutti gli antenati di ogni persona** (L10 s. 27):

```sql
WITH RECURSIVE Discendenza (Antenato, Discendente) AS
(
  SELECT Padre, Figlio FROM Paternita            -- caso base: i padri
  UNION ALL
  SELECT D.Antenato, Figlio                      -- passo: il figlio di un discendente
  FROM   Discendenza D, Paternita                --        è un discendente
  WHERE  D.Discendente = Padre
)
SELECT * FROM Discendenza;
```

Sul database della famiglia:

- **base**: Sergio-Franco, Luigi-Olga, Luigi-Filippo, Franco-Andrea, Franco-Aldo
- **passo 1**: Sergio-Franco con Franco-Andrea e Franco-Aldo → **Sergio-Andrea**, **Sergio-Aldo**
- **passo 2**: Andrea e Aldo non hanno figli, nessuna riga nuova → fine. Totale 7 righe.

## 5.2 Funzioni

- `COALESCE(Dipart, 'Ignoto')`: il primo valore non NULL. Utile anche per le somme su gruppi vuoti: `COALESCE(SUM(costo), 0)`.
- `CASE`: un valore diverso secondo i casi (L10 s. 29):

```sql
SELECT Targa,
       CASE Tipo
         WHEN 'Auto' THEN 2.58 * KWatt
         WHEN 'Moto' THEN 22.00 + 1.00 * KWatt
         ELSE NULL
       END AS Tassa
FROM   Veicolo
WHERE  Anno > 1975;
```

- `CURRENT_DATE`, `EXTRACT(YEAR FROM data)`, `CHAR_LENGTH`, `LOWER`, `CAST(x AS tipo)`.

---

# 6. Trigger

## 6.1 Evento-Condizione-Azione

Una base di dati che contiene regole attive, chiamate **trigger**, si dice **attiva**. Un trigger è codice che il DBMS esegue **da solo** quando succede qualcosa.

> 📝 **Paradigma (L11 s. 18-19)**
>
> Quando un **evento** si verifica, se la **condizione** è vera, allora l'**azione** è eseguita.
>
> - **Evento**: normalmente una modifica dello stato del database: insert, delete, update. Quando accade l'evento, il trigger è *attivato*.
> - **Condizione**: un predicato che identifica se l'azione del trigger deve essere eseguita. Quando la condizione viene valutata, il trigger è *considerato*.
> - **Azione**: una sequenza di update SQL o una procedura. Quando l'azione è eseguita anche il trigger è *eseguito*.

Sintassi SQL:1999 (L11 s. 21):

```sql
create trigger TriggerName
{ before | after }
{ insert | delete | update [of Column] } on Table
[referencing { [old_table [as] …] [new_table [as] …] }
           | { [old [row] [as] …] [new [row] [as] …] }]
[for each { row | statement }]
[when Condition]
SQLStatements
```

**Esempio** (L11 s. 26). Quando il totale di un conto aumenta, si registra il versamento:

```sql
create trigger AccountMonitor
after update on Account                        -- evento
for each row
when new.Total > old.Total                     -- condizione
insert into Payments                           -- azione
  values (new.AccNumber, new.Total - old.Total)
```

Se il totale passa da 10 a 30, in Payments compare una riga con 20.

## 6.2 BEFORE e AFTER

- **BEFORE**: prima della modifica. Serve a verificarla, e se serve a "modificare la modifica" cambiando i valori `new`. Non può modificare lo stato del database.
- **AFTER**: dopo la modifica. È la modalità più comune, adatta alla maggior parte delle applicazioni: si usa per aggiornare altre tabelle.

**Lo stesso vincolo nei due modi** (L11 s. 23): uno stipendio non può aumentare più del 20%.

```sql
create trigger LimitaAumenti                   -- "conditioner": corregge prima
before update of Salario on Impiegato
for each row
when (New.Salario > Old.Salario * 1.2)
set New.Salario = Old.Salario * 1.2

create trigger LimitaAumenti                   -- "re-installer": rimedia dopo
after update of Salario on Impiegato
for each row
when (New.Salario > Old.Salario * 1.2)
update Impiegato set Salario = Old.Salario * 1.2 where Matricola = New.Matricola
```

Con `update … set Salario = 100` su chi guadagna 10, in entrambi i casi il salario finale è 12.

## 6.3 Granularità

- **Row-level** (`for each row`): una volta **per ogni tupla modificata**. Si usano le variabili `old` e `new`, cioè la riga prima e dopo.
- **Statement-level** (`for each statement`, il default): **una sola volta per comando**, indipendentemente dal numero di tuple. Si usano le tabelle `old_table` e `new_table`, con tutte le righe prima e dopo.

Se un `UPDATE` modifica 50 righe, un trigger row-level viene considerato 50 volte, uno statement-level una.

| Evento | `old` | `new` |
| --- | --- | --- |
| insert | non esiste | la riga inserita |
| delete | la riga cancellata | non esiste |
| update | la riga prima | la riga dopo |

**Esempio statement-level** (L11 s. 27): archivia le fatture cancellate, tutte insieme.

```sql
create trigger FileDeletedInvoices
after delete on Invoice
referencing old_table as OldInvoiceSet
insert into DeletedInvoices (select * from OldInvoiceSet)
```

## 6.4 Più trigger insieme

Con più trigger sullo stesso evento, l'ordine è (L11 s. 29):

1. i trigger **BEFORE** (statement-level e row-level);
2. la modifica e la verifica dei vincoli di integrità;
3. i trigger **AFTER** (row-level e statement-level).

Nella stessa categoria decide il **timestamp di creazione**: i più vecchi hanno priorità più alta.

In **Oracle** (L11 s. 32) l'ordine è più preciso: BEFORE statement → BEFORE row → modifica e vincoli → AFTER row → AFTER statement. Altre differenze: ammette eventi multipli, non ha le variabili per le tabelle, e l'azione è un programma PL/SQL.

**Esempio in Oracle** (L11 s. 33). Se le scorte scendono sotto la soglia e non c'è già un ordine in corso, si riordina:

```sql
create trigger Riordino
after update of QtyDisponibile on Magazzino
for each row
when (new.QtyDisponibile < new.QtySoglia)
declare X number;
begin
  select count(*) into X from OrdiniEsterni where Parte = new.Parte;
  if X = 0 then
    insert into OrdiniEsterni values (new.Parte, new.QtyRiordino, sysdate);
  end if;
end;
```

L'azione di un trigger può attivarne altri (**esecuzione ricorsiva**). L'esecuzione termina correttamente in uno **stato quiescente**, quando nessun trigger è più attivato; se si supera una certa profondità di ricorsione va in errore. Se si verifica un errore nella catena, viene annullato quanto fatto dallo statement iniziale.

## 6.5 Proprietà e terminazione

> 📝 **Tre proprietà (L11 s. 34)**
>
> - **Terminazione**: per un qualunque stato iniziale e una qualunque transazione, si produce uno stato finale (stato quiescente)
> - **Confluenza**: l'esecuzione dei trigger termina e produce un unico stato finale, indipendente dall'ordine di esecuzione dei trigger
> - **Univoca osservabilità**: i trigger sono confluenti e producono verso l'esterno (messaggi, azioni di display) lo stesso effetto

Ognuna implica la precedente; la terminazione è la principale. Si studia con il **grafo di triggering** (L11 s. 35): un nodo per ogni trigger, e un arco da $t_i$ a $t_j$ se l'esecuzione dell'azione di $t_i$ può attivare $t_j$.

- Grafo **aciclico** $\implies$ l'esecuzione termina.
- Grafo con **cicli** $\implies$ può non terminare: si guardano i cicli uno per uno.

**Perché aciclico $\implies$ terminazione.** Una sequenza infinita di attivazioni sarebbe un cammino infinito nel grafo. I nodi sono finiti, quindi il cammino passerebbe due volte per lo stesso nodo, cioè ci sarebbe un ciclo. ∎

**Esempio** (L11 s. 36-37).

```sql
create trigger AdjustContributions             -- T1
after update of Salary on Employee
referencing new_table as NewEmp
update Employee set Contribution = Salary * 0.8
where RegNum in (select RegNum from NewEmp)

create trigger CheckBudgetThreshold            -- T2
after update on Employee
referencing new_table as NewEmp1
when 50000 < all (select Salary + Contribution from NewEmp1)
update Employee set Salary = 0.9 * Salary
```

![[Basi di Dati/immagini/BD-L11-s37.png]]

- $T_1\to T_2$: T1 modifica Employee, e T2 scatta per ogni update.
- $T_2\to T_1$ e $T_2\to T_2$: T2 modifica Salary. Entrambi scattano.
- $T_1\not\to T_1$: T1 modifica Contribution, ma scatta solo per Salary.

Ci sono **due cicli, ma il sistema termina**: ogni volta che T2 agisce i salari scendono del 10%, quindi prima o poi qualche Salary + Contribution non supera più 50000, la condizione diventa falsa e il ciclo si ferma.

**Non terminazione** (L11 s. 38). Si inverte la condizione, `when New.Salary < 50000`, e l'azione resta `Salary = 0.9 * Salary`: se un salario è sotto 50000, dopo l'azione lo è ancora di più. La condizione resta vera per sempre.

## 6.6 La ricetta per l'esame

Quasi tutti gli esercizi hanno la forma *"impedire l'inserimento di una riga se…"*. La struttura è sempre questa:

```sql
DELIMITER //
CREATE TRIGGER Nome
BEFORE INSERT ON Tabella            -- 1. la tabella in cui si inserisce
FOR EACH ROW
BEGIN
  DECLARE x INT;                    -- 2. una variabile per ogni valore che serve

  SELECT … INTO x                   -- 3. calcolo il valore, partendo da NEW
  FROM   …
  WHERE  … = NEW.…;

  IF x > … THEN                     -- 4. la condizione di ERRORE
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Spiegazione';   -- 5. blocco
  END IF;
END //
DELIMITER ;
```

1. **Quale tabella?** Quella della riga che si vuole impedire, non quella dove stanno i dati da controllare.
2. **Che valori servono?** Se non sono in `NEW`, si recuperano con una `SELECT … INTO`.
3. **Da dove parto?** Da una chiave esterna di `NEW`, e si seguono i join.
4. **Quando è errore?** La condizione nell'`IF` è la **violazione**: "non deve superare 300.000" diventa `km > 300000`.
5. `SIGNAL` solleva un errore, e l'inserimento viene annullato. `'45000'` è il codice per gli errori definiti dall'utente. (Nelle soluzioni dei prof si trovano `'0000001'` o simili: in MySQL il codice deve avere esattamente 5 caratteri.)

`DELIMITER //` serve solo al client MySQL, per non fermarsi al primo `;` interno.

> ⚠️ **Gli errori da evitare**
>
> - **Contare la riga nuova.** In un `BEFORE INSERT` la riga **non è ancora** nella tabella, in un `AFTER INSERT` sì. "Al massimo 4": con `BEFORE` l'errore è `conteggio >= 4`, con `AFTER` è `conteggio > 4`.
> - **Modificare la tabella del trigger.** Alcune soluzioni dei prof usano `AFTER INSERT` e cancellano la riga appena inserita (`DELETE … WHERE id = NEW.id`). In MySQL dà errore: un trigger non può modificare la tabella su cui è definito. Con `BEFORE` + `SIGNAL` il problema non c'è.
> - **Dimenticare gli UPDATE.** Un trigger su `INSERT` non controlla le modifiche. Se il testo parla solo di inserimento basta così; altrimenti ne serve uno uguale `BEFORE UPDATE`.

## 6.7 Esercizi d'esame svolti

### Controllo su un valore collegato

**29/4/2026, 5 punti.** *Un vincolo "Check\_Usura\_Veicolo" che impedisca il noleggio di un veicolo se il suo chilometraggio ha superato i 300.000 chilometri.*

Veicolo(targa, modello, anno\_immatricolazione, km\_attuali), Noleggio(id\_noleggio, cliente, veicolo, …).

```sql
DELIMITER //
CREATE TRIGGER Check_Usura_Veicolo
BEFORE INSERT ON Noleggio
FOR EACH ROW
BEGIN
  DECLARE km INT;

  SELECT km_attuali INTO km
  FROM   Veicolo
  WHERE  targa = NEW.veicolo;

  IF km > 300000 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Veicolo troppo usurato';
  END IF;
END //
DELIMITER ;
```

Con esattamente 300.000 km passa, con 310.000 no.

**14/7/2026, 5 punti.** *"Check\_Costo\_Minimo", tramite trigger, che impedisca l'inserimento di un nuovo Soggiorno se il costo\_totale è strettamente inferiore alla tariffa\_base prevista per la categoria della camera prenotata.*

La tariffa è a due passi da Soggiorno: `Soggiorno.camera` → Camera.categoria → CategoriaCamera.tariffa\_base.

```sql
DELIMITER //
CREATE TRIGGER Check_Costo_Minimo
BEFORE INSERT ON Soggiorno
FOR EACH ROW
BEGIN
  DECLARE minimo DECIMAL(10,2);   -- come tariffa_base: con INT i decimali andrebbero persi

  SELECT tariffa_base INTO minimo
  FROM   Camera JOIN CategoriaCamera ON categoria = id_categoria
  WHERE  id_camera = NEW.camera;

  IF NEW.costo_totale < minimo THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Costo inferiore alla tariffa base';
  END IF;
END //
DELIMITER ;
```

**23/6/2026, 5 punti.** *"Check\_Capienza\_Teatro": impedire una nuova prenotazione se per la replica selezionata il numero di biglietti venduti ha raggiunto o superato la capienza massima del teatro ospitante.* Qui servono **due** valori, presi con una sola `SELECT`.

> ✏️ **Soluzione**
>
> Teatro(id\_teatro, …, capienza\_massima), Replica(id\_replica, spettacolo, teatro, data\_ora, numero\_biglietti\_venduti), Prenotazione(cod\_prenotazione, spettatore, replica, …).
>
> ```sql
> DELIMITER //
> CREATE TRIGGER Check_Capienza_Teatro
> BEFORE INSERT ON Prenotazione
> FOR EACH ROW
> BEGIN
>   DECLARE venduti, capienza INT;
>
>   SELECT r.numero_biglietti_venduti, t.capienza_massima INTO venduti, capienza
>   FROM   Replica r JOIN Teatro t ON r.teatro = t.id_teatro
>   WHERE  r.id_replica = NEW.replica;
>
>   IF venduti >= capienza THEN
>     SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Teatro pieno';
>   END IF;
> END //
> DELIMITER ;
> ```
>
> "Raggiunto o superato" $\implies$ `>=`.

### Aggiornare un attributo derivato

In quello stesso schema numero\_biglietti\_venduti è un dato **ridondante** (si potrebbe contare dalle prenotazioni), quindi qualcuno deve tenerlo aggiornato. È il tipico uso di un `AFTER`, che modifica un'**altra** tabella:

```sql
CREATE TRIGGER AggiornaVenduti
AFTER INSERT ON Prenotazione
FOR EACH ROW
  UPDATE Replica
  SET    numero_biglietti_venduti = numero_biglietti_venduti + 1
  WHERE  id_replica = NEW.replica;
```

**6/12/2023, 4 punti.** *Un trigger che, al raggiungimento del numero di ore previsto per una materia, aggiorna il campo "completato" di materia a TRUE.*

```sql
DELIMITER //
CREATE TRIGGER CorsoCompleto
AFTER INSERT ON registro
FOR EACH ROW
BEGIN
  DECLARE svolte INT;

  SELECT SUM(numero_ore) INTO svolte
  FROM   registro
  WHERE  materia = NEW.materia;

  UPDATE materia SET completato = TRUE
  WHERE  id = NEW.materia AND svolte >= ore;
END //
DELIMITER ;
```

Con `AFTER` la somma comprende già la lezione appena inserita. `>=` e non `=`: se mancano 2 ore e se ne registrano 3, l'uguaglianza non si verificherebbe mai.

### Controllo con un conteggio

**4/12/2024 A-B, 3 punti.** *Non consentire di inserire, per ogni ristrutturazione, più volte lo stesso tipo di intervento.* Si conta quante volte c'è già.

```sql
DELIMITER //
CREATE TRIGGER TipoUnico
BEFORE INSERT ON DettaglioRistrutturazione
FOR EACH ROW
BEGIN
  DECLARE conteggio INT;

  SELECT COUNT(*) INTO conteggio
  FROM   DettaglioRistrutturazione d JOIN Intervento i ON d.intervento = i.id
  WHERE  d.ristrutturazione = NEW.ristrutturazione
    AND  i.tipologia = (SELECT tipologia FROM Intervento WHERE id = NEW.intervento);

  IF conteggio > 0 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Tipologia gia presente';
  END IF;
END //
DELIMITER ;
```

Non basta confrontare `d.intervento = NEW.intervento`: due interventi diversi possono avere la stessa tipologia.

**5/12/2022 B, 4 punti.** *Non permettere l'inserimento di un esito positivo in una certificazione di un livello se non si è conseguita con successo una certificazione del livello inferiore.*

> ✏️ **Soluzione**
>
> Livelli(id, nome, descrizione, numero\_livello), Certificazioni(id, titolo, …, livello), CertificazioneStudente(certificazione, studente, data, valutazione, esito).
>
> ```sql
> DELIMITER //
> CREATE TRIGGER ControllaLivello
> BEFORE INSERT ON CertificazioneStudente
> FOR EACH ROW
> BEGIN
>   DECLARE nome VARCHAR(50);
>   DECLARE liv, conteggio INT;
>
>   SELECT c.titolo, l.numero_livello INTO nome, liv
>   FROM   Certificazioni c JOIN Livelli l ON c.livello = l.id
>   WHERE  c.id = NEW.certificazione;
>
>   SELECT COUNT(*) INTO conteggio
>   FROM   CertificazioneStudente cs JOIN Certificazioni c ON cs.certificazione = c.id
>                                    JOIN Livelli l ON c.livello = l.id
>   WHERE  cs.studente = NEW.studente AND cs.esito = 'POSITIVO'
>     AND  c.titolo = nome AND l.numero_livello = liv - 1;
>
>   IF NEW.esito = 'POSITIVO' AND liv > 1 AND conteggio = 0 THEN
>     SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Manca il livello precedente';
>   END IF;
> END //
> DELIMITER ;
> ```
>
> Rispetto alla soluzione del prof ci sono due controlli in più: `liv > 1`, senza il quale nessuno potrebbe mai ottenere il primo livello, e `NEW.esito = 'POSITIVO'`, perché il testo vieta solo gli esiti positivi.

### Confronto con la media

**19/2/2026, 7 punti.** *Evitare che un utente possa avviare più visualizzazioni rispetto al numero medio di visualizzazioni degli altri utenti nei 30 giorni precedenti.*

Visualizzazione(utente, video, data\_ora, …). Servono due valori: le visualizzazioni dell'utente, e la media di quelle degli altri. La media di un conteggio si fa con la sottoquery nella `FROM` (BD2, 5.3).

```sql
DELIMITER //
CREATE TRIGGER LimitaVisualizzazioni
BEFORE INSERT ON Visualizzazione
FOR EACH ROW
BEGIN
  DECLARE mie INT;
  DECLARE media FLOAT;

  SELECT COUNT(*) INTO mie
  FROM   Visualizzazione
  WHERE  utente = NEW.utente
    AND  data_ora >= NEW.data_ora - INTERVAL 30 DAY;

  SELECT AVG(n) INTO media
  FROM  (SELECT   COUNT(*) AS n
         FROM     Visualizzazione
         WHERE    utente <> NEW.utente
           AND    data_ora >= NEW.data_ora - INTERVAL 30 DAY
         GROUP BY utente) AS conteggi;

  IF mie + 1 > media THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Troppe visualizzazioni';
  END IF;
END //
DELIMITER ;
```

- `mie + 1`: si conta anche la visualizzazione che sta per essere avviata.
- La media è sugli altri utenti **con almeno una** visualizzazione nel periodo: gli altri non formano nessun gruppo. È un'ipotesi da scrivere nel compito.
- Se nessun altro ha visto nulla, `media` è NULL, il confronto è unknown e l'inserimento passa.

**Versione palestra (19/2/2026, 7 punti).** *Impedire l'assegnazione di una lezione a un istruttore se il numero di lezioni tenute nei 7 giorni precedenti supera la media di quelle degli altri istruttori.* La struttura è identica, ma qui si confrontano solo le lezioni **già tenute**: la condizione è `mie > media`, senza il $+1$.

> ✏️ **Soluzione**
>
> ```sql
> DELIMITER //
> CREATE TRIGGER LimitaLezioni
> BEFORE INSERT ON Lezione
> FOR EACH ROW
> BEGIN
>   DECLARE mie INT;
>   DECLARE media FLOAT;
>
>   SELECT COUNT(*) INTO mie
>   FROM   Lezione
>   WHERE  istruttore = NEW.istruttore
>     AND  data_ora BETWEEN NEW.data_ora - INTERVAL 7 DAY AND NEW.data_ora;
>
>   SELECT AVG(n) INTO media
>   FROM  (SELECT   COUNT(*) AS n
>          FROM     Lezione
>          WHERE    istruttore <> NEW.istruttore
>            AND    data_ora BETWEEN NEW.data_ora - INTERVAL 7 DAY AND NEW.data_ora
>          GROUP BY istruttore) AS conteggi;
>
>   IF mie > media THEN
>     SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Troppe lezioni';
>   END IF;
> END //
> DELIMITER ;
> ```
>
> Le lezioni si programmano in anticipo, quindi si limita anche l'estremo superiore con `BETWEEN`.

## 6.8 Esercizi delle slide

`IMPIEGATO (Nome, Salario, DipNum)`, `DIPARTIMENTO (DipNum, NomeManager)` (L11 s. 39-46). In sintassi standard.

**1.** *Quando un dipartimento è cancellato, mette al valore di default 99 il DipNum dei suoi impiegati.*

```sql
create trigger T1
after delete on DIPARTIMENTO
for each row
update IMPIEGATO set DipNum = 99 where DipNum = Old.DipNum
```

La slide aggiunge `when (exists (select * from IMPIEGATO where DipNum = Old.DipNum))`, ma non è indispensabile: senza impiegati l'update non trova righe.

**2.** *Cancella tutti gli impiegati del dipartimento cancellato.* Uguale, con azione `delete from IMPIEGATO where DipNum = Old.DipNum`. È ciò che fa `ON DELETE CASCADE`.

**3.** *Ogni volta che il salario di un impiegato supera quello del suo manager, lo pone uguale a quello del manager.*

```sql
create trigger T3
after update of Salario on IMPIEGATO
for each row
declare x number;
begin
  select Salario into x
  from   IMPIEGATO join DIPARTIMENTO on Nome = NomeManager
  where  DIPARTIMENTO.DipNum = New.DipNum;
  if New.Salario > x then
    update IMPIEGATO set Salario = x where Nome = New.Nome;
  end if;
end
```

Può riattivare sé stesso (modifica Salario), ma termina: la seconda volta il salario è uguale a x e la condizione è falsa.

**4.** *Quando vengono modificati i salari, verifica che non vi siano dipartimenti in cui il salario medio cresce più del tre per cento, e in tal caso annulla la modifica.*

Il numero di impiegati non cambia, quindi il rapporto tra le medie è uguale al rapporto tra le **somme**. Dopo l'update la somma $x$ è quella nuova; quella vecchia si ricava togliendo il nuovo salario e rimettendo il vecchio:

$$
\frac{media_{nuova}}{media_{vecchia}}=\frac{x/l}{y/l}=\frac{x}{y}\qquad\text{con } y=x-New.Salario+Old.Salario
$$

```sql
create trigger T4
after update of Salario on IMPIEGATO
for each row
declare x number; y number;
begin
  select sum(Salario) into x from IMPIEGATO where DipNum = New.DipNum;
  y := x - New.Salario + Old.Salario;
  if x / y > 1.03 then
    update IMPIEGATO set Salario = Old.Salario where Nome = New.Nome;
  end if;
end
```

**Il limite della versione row-level**: funziona se si modifica **un impiegato alla volta**. Con un unico comando che aumenta tutti del 5% in un dipartimento numeroso, ogni singola riga sposta la somma di meno del 3% e nessuna viene bloccata, anche se la media è cresciuta del 5%. Serve un trigger **statement-level**, che con `old_table` e `new_table` confronta il totale prima e dopo l'intero comando (è l'idea della slide 46).

> ✏️ **Esercizio 2 (L11 s. 47)**
>
> **R1**: *quando è cancellato un impiegato che è manager di un dipartimento, cancella quel dipartimento e tutti i suoi dipendenti.*
>
> ```sql
> create trigger R1
> after delete on IMPIEGATO
> for each row
> when (exists (select * from DIPARTIMENTO where NomeManager = Old.Nome))
> begin
>   delete from IMPIEGATO
>   where DipNum in (select DipNum from DIPARTIMENTO where NomeManager = Old.Nome);
>   delete from DIPARTIMENTO where NomeManager = Old.Nome;
> end
> ```
>
> Prima gli impiegati e poi il dipartimento: al contrario non si saprebbe più quale dipartimento era. R1 può riattivare sé stesso, ma termina perché a ogni passo ci sono meno impiegati.
>
> **R2**: *ogni volta che sono modificati i salari verifica la loro media, e se essa supera i 50.000 cancella tutti gli impiegati il cui salario è stato modificato e attualmente supera gli 80.000.* Servono tutte le righe modificate insieme, quindi è statement-level. Qui "la loro media" è interpretata come media dei salari modificati:
>
> ```sql
> create trigger R2
> after update of Salario on IMPIEGATO
> referencing new_table as Nuovi
> for each statement
> when ((select avg(Salario) from Nuovi) > 50000)
> delete from IMPIEGATO
> where Nome in (select Nome from Nuovi where Salario > 80000)
> ```
>
> *Grafo di triggering*: R2 → R1 (R2 cancella impiegati), R1 → R1. Nessun trigger attiva R2, che scatta solo per update.

> ✏️ **Esercizio 3, primo vincolo (L11 s. 48)**
>
> `DOTTORANDO (Nome, Disciplina, Relatore)`, `PROFESSORE (Nome, Disciplina)`, …\
> *Ogni dottorando deve lavorare nella stessa area del suo relatore.* In MySQL:
>
> ```sql
> DELIMITER //
> CREATE TRIGGER StessaArea
> BEFORE INSERT ON DOTTORANDO
> FOR EACH ROW
> BEGIN
>   DECLARE area VARCHAR(30);
>   SELECT Disciplina INTO area FROM PROFESSORE WHERE Nome = NEW.Relatore;
>   IF NEW.Disciplina <> area THEN
>     SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Area diversa da quella del relatore';
>   END IF;
> END //
> DELIMITER ;
> ```
>
> Per garantire il vincolo **sempre** servono altri due trigger: uno su `UPDATE` di DOTTORANDO (cambia relatore o disciplina) e uno su `UPDATE` di PROFESSORE (cambia disciplina). In generale bisogna chiedersi **quali eventi** possono violare il vincolo, su tutte le tabelle coinvolte.
