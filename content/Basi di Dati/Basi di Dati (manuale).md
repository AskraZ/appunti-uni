---
title: "Basi di Dati (manuale)"
---

*Importata dal vault Obsidian.*

# Introduzione alle basi di dati
Una **base di dati** (database) è un insieme **organizzato** di dati, che esiste e cambia nel tempo, usato da un'organizzazione per svolgere le proprie attività. Ad esempio:
- tenere i registri interni di un'azienda o di un'università (dipendenti, studenti, esami)
- offrire servizi su internet (account, ordini, messaggi)
- supportare le attività commerciali (magazzino, fatture)

Nei sistemi informatici le informazioni sono rappresentate tramite **dati**. Un dato da solo è solo un valore (es. `27`); diventa informazione quando lo si interpreta (es. "il voto di Rossi in Basi di Dati è 27"). Per un'organizzazione i dati sono spesso una risorsa strategica, e per gestirli si usano i DBMS.

## DBMS (Database Management System)
**In parole semplici:** un DBMS è il **programma** che gestisce la base di dati. Si occupa di memorizzare i dati, farli leggere e modificare a più utenti contemporaneamente, proteggerli dagli errori e dagli accessi non autorizzati.

L'utente non lavora direttamente sui file: chiede al DBMS quello che vuole tramite un **linguaggio di interrogazione** (come SQL), e il DBMS si occupa di come farlo in modo efficiente.

Esempi di DBMS: Oracle, SQL Server, MySQL, PostgreSQL.

## Modello dei dati
**In parole semplici:** un modello dei dati è il "modo" in cui decidiamo di organizzare e descrivere i dati. È composto da due parti:
- una **notazione** per descrivere i dati (es. le tabelle)
- un insieme di **operatori** per manipolarli (es. le operazioni dell'algebra relazionale)

Ci sono due tipi di modelli:
- **Modelli logici:** descrivono come sono organizzati i dati in un DBMS, ma senza entrare nei dettagli di come sono salvati su disco. Il più diffuso è il **modello relazionale**, che organizza i dati in **relazioni** (tabelle): insiemi di record con la stessa struttura, le cui colonne hanno un nome (gli **attributi**).

![[Basi di Dati/immagini/Pasted_image_20251004114211.png]]

In questa tabella gli attributi sono Nome, Matricola, Indirizzo e Telefono.

- **Modelli concettuali:** descrivono la realtà da rappresentare in modo indipendente da qualsiasi DBMS. Si usano all'inizio della progettazione, per ragionare su "cosa" rappresentare prima di decidere "come". Il più noto è il modello **Entità-Relazione** (E-R).

## Architettura di un DBMS
Un DBMS descrive la base di dati su **tre livelli**, ognuno con il suo schema:
- **Schema fisico:** come i dati sono memorizzati concretamente (file, indici, strutture su disco).
- **Schema logico:** la descrizione della base di dati secondo il modello logico, ad esempio le tabelle con i loro attributi.
- **Schema esterno:** quello che vede un certo utente o applicazione. È una descrizione di **una parte** della base di dati, di solito tramite **viste**: tabelle "virtuali" ricavate da quelle reali.

Esempio di vista:

![[Basi di Dati/immagini/Pasted_image_20251004115125.png]]

Questa separazione garantisce due tipi di indipendenza:
- **Indipendenza fisica:** si può cambiare il modo in cui i dati sono salvati (livello fisico) senza cambiare le tabelle (livello logico). Una tabella si usa sempre allo stesso modo, comunque sia realizzata.
- **Indipendenza logica:** si possono aggiungere o modificare viste (livello esterno) senza cambiare le tabelle (livello logico).

## Linguaggi dei DBMS
- **DDL (Data Definition Language):** serve a **definire la struttura**: creare database e tabelle e specificarne gli schemi. Esempio: `CREATE TABLE`.
- **DML (Data Manipulation Language):** serve a **lavorare sui dati**: interrogarli e modificarli. Esempio: `SELECT`, `INSERT`.

In breve: il DDL agisce sugli **schemi** (la struttura), il DML sulle **istanze** (il contenuto).

---
# Il modello relazionale
Un **modello dei dati** è un insieme di **meccanismi di astrazione** per definire una base di dati, con associati degli **operatori** e dei **vincoli di integrità**. Il più diffuso è il modello **relazionale**, basato sul concetto matematico di **relazione**.

## Relazione matematica
Dati degli insiemi $D_1,\dots,D_n$, il loro **prodotto cartesiano** $D_1\times\dots\times D_n$ è l'insieme di tutte le possibili **ennuple** $(d_1,\dots,d_n)$ con $d_1\in D_1,\dots,d_n\in D_n$.
Una **relazione** è un **sottoinsieme** del prodotto cartesiano, cioè un insieme di ennuple. Gli insiemi $D_1,\dots,D_n$ sono i **domini** della relazione: da lì vengono i valori possibili.

Esempio: con $D_1=\{a,b\}$ e $D_2=\{1,2\}$, il prodotto cartesiano è $\{(a,1),(a,2),(b,1),(b,2)\}$, e una relazione è ad esempio $\{(a,1),(b,2)\}$.

![[Basi di Dati/immagini/Pasted_image_20251004132907.png]]

In matematica una relazione è **posizionale**: il significato di un valore dipende dalla sua posizione nell'ennupla, quindi scambiando l'ordine dei domini si ottiene una relazione diversa.
Nelle basi di dati invece la struttura è **non posizionale**: ogni colonna ha un **nome** (l'attributo) che ne descrive il ruolo, quindi l'ordine delle colonne non conta.

![[Basi di Dati/immagini/Pasted_image_20251004125821.png]]

## Schema di relazione
**In parole semplici:** lo schema di una relazione è la sua "intestazione": il nome della tabella e l'elenco delle colonne con il loro tipo. Il contenuto (le righe) è invece l'**istanza**.

Formalmente:
- I **tipi primitivi** sono interi, stringhe e booleani.
- Dati dei tipi primitivi $T_1,\dots,T_n$ e dei nomi $A_1,\dots,A_n$ (gli **attributi**), $(A_1:T_1,\dots,A_n:T_n)$ è un **tipo ennupla di grado $n$**: descrive com'è fatta una riga.
- Se $T$ è un tipo ennupla, $\{T\}$ è un **tipo relazione**: descrive un insieme di righe di quel tipo.
- Uno **schema di relazione** $R:\{T\}$ è la coppia formata dal nome $R$ e dal tipo relazione $\{T\}$.
- Una **relazione** di schema $R:\{T\}$ è un insieme **finito** di ennuple di tipo $T$.
- La **cardinalità** di una relazione è il numero di ennuple che contiene (le righe). Il **grado** è il numero di attributi (le colonne).

Esempio: `Studenti : {(Nome: stringa, Matricola: intero)}` è uno schema di relazione di grado 2.

## Schema relazionale
Uno **schema relazionale** descrive un intero database: è un insieme di schemi di relazione (le tabelle) più un insieme di **vincoli di integrità**, che stabiliscono quali dati sono validi.

![[Basi di Dati/immagini/Pasted_image_20251004135236.png]]

```
{
  Studenti : { (Nome : stringa, Matricola : intero(6), Indirizzo : stringa, Telefono : intero(6)) }
  Esami : { (Corso : stringa, Matricola : intero(6), Voto : {18,19,…,30}) }
  Corsi : { (Corso : stringa, Professore : stringa) }
}
```

## Vincoli di integrità
**In parole semplici:** sono **regole** che i dati devono rispettare perché abbiano senso. Ad esempio: un voto deve essere tra 18 e 30, due studenti non possono avere la stessa matricola.

Ogni ennupla del database deve rispettare tutti i vincoli. Un'istanza che li rispetta tutti si dice **istanza valida**.

![[Basi di Dati/immagini/Pasted_image_20251004140720.png]]

I vincoli più importanti indicano:
- quali attributi possono valere **NULL** (valore mancante)
- quali attributi sono **chiave**
- quali attributi sono **chiave esterna**

## Chiavi
**In parole semplici:** una chiave è un insieme di attributi che **identifica ogni riga** in modo univoco: non possono esistere due righe con gli stessi valori su quegli attributi.

- **Superchiave:** un insieme di attributi tale che, in ogni istanza valida, non esistono due ennuple con gli stessi valori su quegli attributi.
- **Chiave:** una superchiave **minimale**, cioè da cui non si può togliere nessun attributo senza perdere l'unicità.

![[Basi di Dati/immagini/Pasted_image_20251004142106.png]]

- {Nome, Matricola} è una superchiave: non ci sono due studenti con stesso nome e stessa matricola.
- {Matricola} è una chiave: basta da sola a distinguere gli studenti, e non si può togliere niente.
- {Nome, Matricola} non è una chiave, perché togliendo Nome resta comunque una superchiave.

Ogni relazione ha **sempre almeno una chiave**: l'insieme di tutti i suoi attributi è sicuramente una superchiave (in un insieme non ci sono righe duplicate), e togliendo attributi finché si può si arriva a una chiave.

Le chiavi servono a **identificare** ogni dato e a **collegare** dati di tabelle diverse.
- **Chiave primaria:** una delle chiavi, scelta come identificatore principale. **Non ammette valori NULL**, perché una riga senza identificatore non si potrebbe ritrovare. Si indica **sottolineando** gli attributi.
- **Chiave esterna:** un attributo (o insieme di attributi) che fa riferimento alla chiave primaria di un'altra tabella. Serve a collegare le tabelle. Ad esempio Matricola in Esami fa riferimento a Matricola in Studenti, e i suoi valori devono esistere in Studenti. Si indica con una **sottolineatura tratteggiata**.

![[Basi di Dati/immagini/Pasted_image_20251004143539.png]]

---
# Algebra relazionale
**In parole semplici:** l'algebra relazionale è un insieme di **operatori** che prendono in input una o più tabelle e restituiscono una **nuova tabella**. Combinandoli si possono scrivere interrogazioni (query). È la base teorica di SQL.

Gli operatori:
- sono definiti sulle relazioni
- producono come risultato una relazione, quindi si possono comporre tra loro

Gli **operatori primitivi** (da cui si ricavano tutti gli altri) sono:
- ridenominazione
- unione
- differenza
- proiezione
- selezione (detta anche restrizione)
- prodotto cartesiano

## Ridenominazione
Cambia il **nome di un attributo**, senza toccare i dati:
$$\delta_{vecchio\rightarrow nuovo}(R)$$
Esempio: $\delta_{CodiceStudente\rightarrow Matricola}(Studenti)$ rinomina la colonna CodiceStudente in Matricola.

Serve soprattutto per rendere compatibili due tabelle prima di un'unione o di un join.

## Unione, differenza e intersezione
Le relazioni sono insiemi di ennuple, quindi si possono usare le operazioni sugli insiemi. Si possono applicare solo a relazioni **dello stesso tipo** (stessi attributi):
- **Unione:** le righe che stanno in $R$ **o** in $S$
$$R \cup S = \{t \mid t \in R \vee t \in S\}$$
- **Differenza:** le righe che stanno in $R$ **ma non** in $S$
$$R - S = \{t \mid t \in R \wedge t \notin S\}$$
- **Intersezione:** le righe che stanno **sia** in $R$ **sia** in $S$
$$R \cap S = \{t \mid t \in R \wedge t \in S\}$$

![[Basi di Dati/immagini/Pasted_image_20251003114505.png]]
![[Basi di Dati/immagini/Pasted_image_20251003114518.png]]
![[Basi di Dati/immagini/Pasted_image_20251003114533.png]]

L'intersezione non è primitiva, perché si ricava dalla differenza:
$$R\cap S = R-(R-S)$$
Infatti $R-S$ sono le righe di $R$ che non stanno in $S$; togliendole da $R$ restano quelle che stanno anche in $S$.

## Proiezione
**In parole semplici:** tiene solo **alcune colonne** della tabella (taglio verticale).
$$\pi_{A_1,\dots,A_n}(R) = \{t[A_1,\dots,A_n] \mid t \in R\}$$
Il risultato è un insieme, quindi le righe che diventano uguali dopo il taglio compaiono **una sola volta**.

![[Basi di Dati/immagini/Pasted_image_20251003115337.png]]

## Selezione
**In parole semplici:** tiene solo **alcune righe** della tabella, quelle che rispettano una condizione (taglio orizzontale). Lo schema del risultato è lo stesso della tabella di partenza.

Data una condizione $\lambda$:
$$\sigma_\lambda(R) = \{t \mid t\in R \wedge \lambda(t) = \text{VERO}\}$$
Esempio: $\sigma_{Voto>27}(Esami)$ restituisce gli esami con voto maggiore di 27.

![[Basi di Dati/immagini/Pasted_image_20251003115657.png]]

## Prodotto cartesiano
**In parole semplici:** combina **ogni riga** di $R$ con **ogni riga** di $S$. Se $R$ ha 3 righe e $S$ ne ha 4, il risultato ne ha 12.

Si può fare solo se $R$ e $S$ non hanno attributi con lo stesso nome (altrimenti si rinominano prima):
$$R \times S = \{tu \mid t \in R \wedge u \in S\}$$
dove $tu$ è la riga ottenuta mettendo $t$ e $u$ una accanto all'altra.

![[Basi di Dati/immagini/Pasted_image_20251003121235.png]]

Da solo è poco utile, perché combina anche righe che non c'entrano niente tra loro. Diventa utile insieme a una selezione: è quello che fa il join.

## Join
**In parole semplici:** il join combina righe di tabelle diverse **solo quando sono collegate**, ad esempio uno studente con i suoi esami (stessa matricola).

### Natural join
Collega le righe che hanno **valori uguali sugli attributi con lo stesso nome**.
Se $R$ ha attributi $XY$ e $S$ ha attributi $YZ$ ($Y$ sono quelli in comune), $R\bowtie S$ ha attributi $XYZ$:
$$R\bowtie S = \{t \mid t[XY] \in R \text{ e } t[YZ] \in S\}$$
Ogni riga del risultato è l'unione di una riga di $R$ e una di $S$ che coincidono su $Y$.

![[Basi di Dati/immagini/Pasted_image_20251003122038.png]]

### Theta join
Collega le righe che rispettano una **condizione $F$ scelta da noi**:
$$R\bowtie_F S = \sigma_F(R\times S)$$
Quando $F$ è fatta solo di uguaglianze (es. $Matricola = CodStudente$) si parla di **equi-join**.

![[Basi di Dati/immagini/Pasted_image_20251004175818.png]]

Questo theta join è anche un equi-join.

## Operatori derivati: dimostrazioni
### L'equi-join è derivato
Siano $R(A_1,\dots,A_n)$ e $S(A_{n+1},\dots,A_{n+m})$ senza attributi in comune. L'equi-join è
$$R \bowtie_{A_i = A_k} S = \{ tu \mid t \in R,\ u \in S,\ t.A_i = u.A_k \} \qquad 1 \leq i \leq n,\ n+1 \leq k \leq n+m$$
cioè proprio le righe del prodotto cartesiano che rispettano $A_i=A_k$. Quindi
$$R \bowtie_{A_i = A_k} S = \sigma_{A_i = A_k}(R \times S)$$
e l'equi-join si ottiene da prodotto e selezione, che sono primitivi.

### Il natural join è derivato
Siano $R(XY)$ e $S(YZ)$. Il problema è che $Y$ compare in entrambe, quindi non si può fare direttamente il prodotto. Allora:
1. si rinominano gli attributi $Y$ di $S$ in $Y'$, ottenendo $S'(Y'Z)$
2. si fa l'equi-join con la condizione $Y=Y'$
3. si proietta su $XYZ$ per togliere le colonne $Y'$ doppie
$$R \bowtie S = \pi_{XYZ}(R\bowtie_{Y=Y'}S')$$
Visto che l'equi-join è derivato, lo è anche il natural join.

## Query
Una **query** (interrogazione) è una funzione che, data un'istanza del database, restituisce una relazione. In algebra relazionale è un'espressione costruita con gli operatori visti.

---
# Operatori derivati dell'algebra relazionale
## Join incompleti
Un join può "perdere" delle righe.
- **Ennuple dangling** (pendenti): le righe di una tabella che non trovano nessuna riga corrispondente nell'altra. Non compaiono nel risultato.

![[Basi di Dati/immagini/Pasted_image_20251011095944.png]]

- Nel caso estremo nessuna riga trova corrispondenza, e il join è **vuoto**.

![[Basi di Dati/immagini/Pasted_image_20251011100243.png]]

## Join troppo completi
All'opposto, se ogni riga di $R_1$ corrisponde a ogni riga di $R_2$ (ad esempio, tutte hanno lo stesso valore sull'attributo comune), il risultato ha $|R_1|\cdot|R_2|$ righe, come un prodotto cartesiano.

![[Basi di Dati/immagini/Pasted_image_20251011100601.png]]

## Outer join
**In parole semplici:** è un join che **non perde le righe dangling**. Le tiene nel risultato e riempie con NULL le colonne per cui non c'è corrispondenza.

Esempio: con un left outer join tra Studenti ed Esami, gli studenti che non hanno ancora dato esami compaiono comunque, con NULL nelle colonne dell'esame.

Siano $R$ ed $S$ con attributi $XY$ e $YZ$. Ci sono tre varianti.

**Left:** mantiene le righe dangling di $R$ (l'operando di **sinistra**):
$$R \;\bowtie^{\leftarrow}\; S = (R \bowtie S) \;\cup\; \Big( (R - \pi_{XY}(R \bowtie S)) \times \{ Z = \text{NULL} \} \Big)$$
$R-\pi_{XY}(R\bowtie S)$ sono le righe di $R$ che non hanno partecipato al join: vengono estese con NULL sugli attributi $Z$.

![[Basi di Dati/immagini/Pasted_image_20251011103041.png]]

**Right:** mantiene le righe dangling di $S$ (l'operando di **destra**):
$$R \;\bowtie^{\rightarrow}\; S = (R \bowtie S) \;\cup\; \Big( \{ X = \text{NULL} \} \times (S - \pi_{YZ}(R \bowtie S)) \Big)$$

![[Basi di Dati/immagini/Pasted_image_20251011103316.png]]

**Full:** mantiene le righe dangling di **entrambe**:
$$R \;\bowtie^{\leftrightarrow}\; S = (R \bowtie S) \;\cup\; \Big( (R - \pi_{XY}(R \bowtie S)) \times \{ Z = \text{NULL} \} \Big)\;\cup\;\Big( \{ X = \text{NULL} \} \times (S - \pi_{YZ}(R \bowtie S)) \Big)$$

![[Basi di Dati/immagini/Pasted_image_20251011103548.png]]
![[Basi di Dati/immagini/Pasted_image_20251011103613.png]]

## Proprietà del join
Il natural join è:
- **commutativo:** $R \bowtie S = S \bowtie R$
- **associativo:** $(R \bowtie S) \bowtie T = R \bowtie (S \bowtie T)$

Quindi si può scrivere $R\bowtie S \bowtie T$ senza parentesi.

![[Basi di Dati/immagini/Pasted_image_20251011104120.png]]

## Casi particolari del join
**Nessun attributo in comune:** non c'è nessuna condizione da rispettare, quindi ogni riga si combina con ogni altra. Il natural join diventa un **prodotto cartesiano**, che è un'operazione molto costosa.

![[Basi di Dati/immagini/Pasted_image_20251011193401.png]]

**Tutti gli attributi in comune:** se $R$ e $S$ hanno gli stessi attributi, una riga di $R$ si combina solo con una riga identica di $S$. Il natural join diventa l'**intersezione** $R\cap S$.

## Semi-join
**In parole semplici:** le righe di $R$ che **hanno almeno una corrispondenza** in $S$. A differenza del join, il risultato contiene solo le colonne di $R$.

Siano $R(XY)$ e $S(YZ)$. $R \ltimes S$ ha attributi $XY$ ed è formato dalle ennuple di $R$ che partecipano a $R \bowtie S$.

![[Basi di Dati/immagini/Pasted_image_20251011194712.png]]

È derivato perché $R \ltimes S = \pi_{XY}(R \bowtie S)$.

## Unione esterna
L'unione normale si può fare solo tra relazioni con gli stessi attributi. L'unione esterna permette di unire relazioni diverse: si estende ogni relazione con gli attributi dell'altra, mettendo NULL, e poi si fa l'unione.

Siano $R(XY)$ e $S(YZ)$:
$$R \overset{\leftrightarrow}{\cup} S = \big(R \times \{Z = \text{NULL}\}\big) \cup \big(\{X = \text{NULL}\} \times S\big)$$

![[Basi di Dati/immagini/Pasted_image_20251011195523.png]]

## Selezione con valori nulli
Una condizione su un attributo NULL non è né vera né falsa, quindi le righe con NULL **non vengono selezionate** da nessuna delle due condizioni opposte.

![[Basi di Dati/immagini/Pasted_image_20251011200434.png]]

Ad esempio, se qualche persona ha età NULL:
$$\sigma_{Eta>30} (Persone) \cup \sigma_{Eta \le 30}(Persone) \neq Persone$$
perché le persone con età NULL non finiscono in nessuna delle due selezioni.

Per gestire i NULL ci sono due condizioni apposite: **IS NULL** e **IS NOT NULL**. Con queste l'uguaglianza diventa vera:
$$\sigma_{Eta>30}(Persone) \cup \sigma_{Eta\le30}(Persone) \cup \sigma_{Eta\ \text{IS NULL}}(Persone) = Persone$$

## Divisione
**In parole semplici:** serve per le domande con **"tutti"**: "quali studenti hanno superato **tutti** gli esami di questa lista?".

Siano $R(XY)$ e $S(Y)$. La divisione restituisce i valori $w$ di $X$ che in $R$ sono associati a **tutti** i valori di $S$:
$$R \div S = \{w \mid \{w\} \times S \subseteq R\}$$

Esempio: la tabella Esami(Matricola, Materia) contiene gli esami superati. Per sapere **quali matricole hanno superato sia PROG sia DB**:
$$Esami \div \{'DB','PROG'\}$$
Logicamente si procede così:
1. si prende una matricola e la si combina con $\{'DB','PROG'\}$, ottenendo (matricola, DB) e (matricola, PROG)
2. se entrambe le righe sono in Esami, la matricola fa parte del risultato
3. si ripete per tutte le matricole

## Viste
Le viste fanno parte dello **schema esterno**: sono **tabelle virtuali** definite da un'espressione a cui si dà un nome.

Le tabelle del database si dividono quindi in:
- **relazioni di base:** quelle memorizzate davvero
- **relazioni derivate (viste):** il loro contenuto è calcolato a partire da altre relazioni

Date queste tabelle:

![[Basi di Dati/immagini/Pasted_image_20251011203917.png]]

una vista potrebbe essere:
$$\text{SUPERVISIONE} = \pi_{\text{Impiegato, Capo}}(\text{Afferenza} \bowtie \text{Direzione})$$

Le viste possono essere di due tipi:
- **Materializzate:** il risultato viene **calcolato e salvato** nel database. È subito disponibile, ma occupa spazio (dati ridondanti) e va aggiornato ogni volta che cambiano le tabelle di base.
- **Virtuali:** viene salvata solo la **definizione**, e il risultato viene ricalcolato ogni volta che si usa la vista. Non occupano spazio, ma le interrogazioni sono più lente. Sono supportate da quasi tutti i DBMS.

Quando una query usa una vista virtuale, il DBMS la sostituisce con la sua definizione:

![[Basi di Dati/immagini/Pasted_image_20251011205029.png]]

Le viste sono utili per:
- **sicurezza:** si può dare a un utente accesso solo a una vista, così vede solo i dati che è autorizzato a vedere
- **semplicità:** una query complessa si scrive una volta come vista e poi si riusa come se fosse una tabella

---
# Ottimizzazione delle query
## Espressioni equivalenti
Due espressioni sono **equivalenti** se danno lo stesso risultato **su qualsiasi istanza** del database.

Il DBMS sfrutta questo fatto: prima di eseguire una query, la trasforma in un'espressione equivalente ma **meno costosa**. L'idea principale è ridurre il più presto possibile la dimensione delle tabelle, prima di fare operazioni costose come prodotto e join.

Esempio, detto **push selection** (spingere la selezione verso il basso), se $A$ è un attributo di $R_2$:
$$\sigma_{A=10}(R_1 \bowtie R_2) = R_1 \bowtie \sigma_{A = 10}(R_2)$$
L'espressione di **destra** è molto più efficiente: prima si filtra $R_2$, poi si fa il join su meno righe. A sinistra invece si fa il join su tutte le righe e solo dopo si scartano quelle inutili.

![[Basi di Dati/immagini/Pasted_image_20251011210250.png]]

## Regole di trasformazione
La regola generale è: **anticipare selezioni e proiezioni rispetto al prodotto**, così il prodotto si fa su tabelle più piccole.

1. **Raggruppamento di selezioni:** due selezioni di fila equivalgono a una con l'AND delle condizioni.
$$\sigma_{C(X)}(\sigma_{C(Y)}(E)) = \sigma_{C(X) \land C(Y)}(E)$$
2. **Scambio di $\sigma$ e $\pi$**
	- a. si può fare la selezione prima della proiezione se la condizione usa solo attributi che restano:
$$\sigma_{C(X)}(\pi_Y(E)) = \pi_Y(\sigma_{C(X)}(E)) \quad \text{se } X \subseteq Y$$
	- b. se la condizione usa attributi che la proiezione elimina, bisogna tenerli finché non si è fatta la selezione:
$$\pi_Y(\sigma_{C(X)}(\pi_{X \cup Y}(E))) = \pi_Y(\sigma_{C(X)}(E)) \quad \text{se } X \not\subseteq Y$$
3. **Anticipare $\sigma$ rispetto a $\times$:** una condizione che riguarda una sola tabella si applica a quella tabella prima del prodotto.
	- a. $\sigma_{C(X)}(E \times F) = \sigma_{C(X)}(E) \times F \quad \text{se } X \subseteq attr(E)$
	- b. $\sigma_{C(X) \land C(Y)}(E \times F) = \sigma_{C(X)}(E) \times \sigma_{C(Y)}(F) \quad \text{se } X \subseteq attr(E) \text{ e } Y \subseteq attr(F)$
	- c. $\sigma_{C(X) \land C(Y) \land C(Z)}(E \times F) = \sigma_{C(Z)}(\sigma_{C(X)}(E) \times \sigma_{C(Y)}(F))$
	  $\text{se } X \subseteq attr(E),\ Y \subseteq attr(F),\ Z \subseteq attr(E) \cup attr(F)$
	  (le condizioni su una sola tabella si anticipano, quella che usa entrambe resta dopo il prodotto)
4. **Raggruppamento di proiezioni:** due proiezioni di fila equivalgono all'ultima.
$$\pi_{X}(\pi_{Y}(E)) = \pi_{X}(E) \quad \text{se } X \subseteq Y$$
5. **Eliminazione di proiezioni inutili:** proiettare su tutti gli attributi non cambia niente.
$$\pi_{X}(E) = E \quad \text{se } X = attr(E)$$
6. **Anticipare $\pi$ rispetto a $\times$:** si tolgono le colonne inutili da ogni tabella prima del prodotto.
$$\pi_{X \cup Y}(E \times F) = \pi_{X}(E) \times \pi_{Y}(F) \quad \text{se } X \subseteq attr(E) \text{ e } Y \subseteq attr(F)$$

## Algoritmo
Si applicano le regole in quest'ordine:
1. si anticipano le selezioni rispetto alle proiezioni (regola **2a**)
2. si raggruppano le selezioni (regola **1**)
3. si anticipano le selezioni rispetto al prodotto (regola **3**)
4. si eliminano le proiezioni inutili (regola **5**)
5. si raggruppano le proiezioni (regola **4**)
6. si anticipano le proiezioni rispetto al prodotto (regole **2b** e **6**)

---
# SQL: SELECT
## Generalità
**SQL** (Structured Query Language) è stato sviluppato da IBM negli anni '70 ed è il linguaggio standard di tutti i DBMS relazionali, commerciali e open source. Noi facciamo riferimento allo standard **SQL-92**.

SQL fa sia da DDL (creare tabelle) sia da DML (interrogare e modificare i dati). Il comando per interrogare è **SELECT**.

## Sintassi generale
![[Basi di Dati/immagini/Pasted_image_20251018103656.png]]

**In parole semplici**, una SELECT si legge così:
1. **FROM:** prendi queste tabelle (se sono più di una, ne fa il prodotto cartesiano)
2. **WHERE:** tieni solo le righe che rispettano questa condizione
3. **SELECT:** di quelle righe, mostra queste colonne (o `*` per mostrarle tutte)

Corrisponde quindi a: prodotto cartesiano + selezione + proiezione. In generale la SELECT implementa ridenominazione, proiezione, selezione e join dell'algebra relazionale.

Caratteristiche:
- Le parole chiave **non** sono case sensitive: `SELECT` e `select` sono la stessa cosa. (Lo sono invece, di solito, i valori tra apici: `'Rossi'` è diverso da `'rossi'`.)
- Una query si può scrivere su una o più righe, ma una parola chiave non si può spezzare.

Esempio:

![[Basi di Dati/immagini/Pasted_image_20251018104344.png]]

## Espressioni aritmetiche
Nella lista delle colonne si possono scrivere operazioni sui campi delle tabelle del FROM, con `+`, `-`, `*`, `/` e le solite regole di precedenza.
Esempio: `SELECT Nome, Stipendio * 12 FROM Impiegati` restituisce lo stipendio annuale.

![[Basi di Dati/immagini/Pasted_image_20251018104818.png]]

## Alias delle colonne
Con **AS** si può dare un nome diverso a una colonna del risultato. Se il nome contiene spazi va scritto tra doppi apici.
Esempio: `SELECT Stipendio * 12 AS "Stipendio annuo" FROM Impiegati`

![[Basi di Dati/immagini/Pasted_image_20251018105051.png]]

## Alias delle tabelle
Si può dare un nome breve anche alle tabelle. È **obbligatorio** quando la stessa tabella compare più volte nel FROM, o quando due tabelle hanno colonne con lo stesso nome e bisogna distinguerle (es. `e.Matricola` e `s.Matricola`).

![[Basi di Dati/immagini/Pasted_image_20251018105158.png]]

## DISTINCT
A differenza dell'algebra relazionale, in SQL il risultato **può contenere righe duplicate**: SQL non le elimina da solo, perché costerebbe tempo. Con **DISTINCT** si eliminano.
Esempio: `SELECT DISTINCT Citta FROM Clienti` restituisce ogni città una sola volta.

![[Basi di Dati/immagini/Pasted_image_20251018105348.png]]

## WHERE
La clausola WHERE tiene solo le righe che rispettano una condizione. Oltre ai soliti operatori di confronto ci sono:
- **BETWEEN ... AND ...:** il valore è compreso tra due estremi (inclusi).

![[Basi di Dati/immagini/Pasted_image_20251018105953.png]]

- **IN (lista):** il valore è uno di quelli della lista.

![[Basi di Dati/immagini/Pasted_image_20251018110015.png]]

- **LIKE:** confronto con un modello (pattern), utile per le stringhe:
	- `%` sta per zero o più caratteri qualsiasi
	- `_` sta per esattamente un carattere

  Esempio: `Nome LIKE 'Ma%'` trova Marco, Maria, Ma; `Nome LIKE '_a%'` trova i nomi con la "a" come seconda lettera.

![[Basi di Dati/immagini/Pasted_image_20251018110153.png]]

- **IS NULL:** il valore è NULL. Non si può scrivere `= NULL`, perché un confronto con NULL non è mai vero.

![[Basi di Dati/immagini/Pasted_image_20251018110228.png]]

- **Diverso:** si scrive `<>`.

Ci sono poi gli operatori logici **AND**, **OR**, **NOT**, con le solite precedenze (prima NOT, poi AND, poi OR).

![[Basi di Dati/immagini/Pasted_image_20251018110417.png]]

## ORDER BY
Ordina le righe del risultato:
- **ASC:** crescente (è il default)
- **DESC:** decrescente

Va sempre scritta come **ultima** clausola.

![[Basi di Dati/immagini/Pasted_image_20251018111252.png]]

## Join
Per interrogare più tabelle si mettono nel FROM e si scrive la **condizione di join nel WHERE**: senza, SQL farebbe il prodotto cartesiano.

![[Basi di Dati/immagini/Pasted_image_20251018111351.png]]
![[Basi di Dati/immagini/Pasted_image_20251018112051.png]]

Quando le tabelle sono tante, gli alias rendono la query più leggibile. Esempio: i professori che hanno almeno uno studente che ha sostenuto due loro corsi diversi.
```SQL
SELECT p1.Professore
FROM Corsi p1, Corsi p2, Esami e1, Esami e2
WHERE p1.Corso = e1.Corso AND
	p2.Corso = e2.Corso AND
	p1.Professore = p2.Professore AND
	e1.Matricola = e2.Matricola AND
	NOT p1.Corso = p2.Corso
```

Se si mettono più tabelle nel FROM senza condizioni, si ottiene il prodotto cartesiano (detto **cross join**): è molto pesante, quindi quasi sempre le condizioni vanno messe.

![[Basi di Dati/immagini/Pasted_image_20251018120830.png]]

## Join esplicito
Invece di scrivere la condizione di join nel WHERE, si può usare la sintassi **JOIN ... ON**. Così il WHERE resta solo per i filtri, e la query è più leggibile.

![[Basi di Dati/immagini/Pasted_image_20251018121640.png]]

Esempi su queste tabelle:

![[Basi di Dati/immagini/Pasted_image_20251018121022.png]]

Padre e madre di ogni persona:
```SQL
-- join nel WHERE
SELECT paternita.figlio, padre, madre
FROM maternita, paternita
WHERE paternita.figlio = maternita.figlio

-- join esplicito
SELECT madre, paternita.figlio, padre
FROM maternita JOIN paternita ON paternita.figlio = maternita.figlio
```

Padri di persone che guadagnano più di 20:
```SQL
-- join nel WHERE
SELECT DISTINCT padre
FROM persone, paternita
WHERE figlio = nome AND reddito > 20

-- join esplicito
SELECT DISTINCT padre
FROM persone JOIN paternita ON figlio = nome
WHERE reddito > 20
```

Persone che guadagnano più del proprio padre:
```SQL
-- join nel WHERE
SELECT f.nome, f.reddito, p.reddito
FROM persone p, paternita, persone f
WHERE p.nome = padre AND figlio = f.nome AND f.reddito > p.reddito

-- join esplicito
SELECT f.nome, f.reddito, p.reddito
FROM persone p JOIN paternita ON p.nome = padre
	JOIN persone f ON figlio = f.nome
WHERE f.reddito > p.reddito
```

## Join esterno
Anche gli outer join hanno la loro sintassi: `LEFT JOIN`, `RIGHT JOIN`, `FULL JOIN` (con `OUTER` facoltativo). Mantengono le righe senza corrispondenza, riempiendo con NULL.

![[Basi di Dati/immagini/Pasted_image_20251018122529.png]]

## Natural join
**NATURAL JOIN** non ha bisogno della condizione: collega automaticamente le tabelle sulle colonne con lo **stesso nome**.

![[Basi di Dati/immagini/Pasted_image_20251018122831.png]]

## Unione, intersezione e differenza
La SELECT da sola non fa unioni: serve l'operatore **UNION** tra due SELECT. Le due SELECT devono avere lo stesso numero di colonne, con tipi compatibili; le colonne vengono abbinate **per posizione**, non per nome.

UNION elimina i duplicati; **UNION ALL** li mantiene.

![[Basi di Dati/immagini/Pasted_image_20251018123158.png]]

Allo stesso modo funzionano **INTERSECT** (intersezione) ed **EXCEPT** (differenza).

---
## Operatori di aggregazione
**In parole semplici:** calcolano **un solo valore** a partire da tante righe, ad esempio il totale o la media di una colonna. In algebra relazionale non esistono.

- **COUNT:** conta i valori **non NULL** di una colonna. `COUNT(*)` conta tutte le righe.

![[Basi di Dati/immagini/Pasted_image_20251018123739.png]]

- **MAX / MIN:** il valore massimo / minimo
- **AVG:** la media
- **SUM:** la somma

![[Basi di Dati/immagini/Pasted_image_20251018123720.png]]

I valori NULL vengono ignorati. Se una colonna contiene solo NULL, tutte queste funzioni restituiscono NULL, tranne COUNT che restituisce 0.

Esempio, la media dei redditi dei figli di Franco:
```SQL
SELECT AVG(reddito)
FROM persone JOIN paternita ON nome = figlio
WHERE padre = 'Franco'
```

Spesso non si vuole un solo valore per tutta la tabella, ma uno **per ogni gruppo** (es. la media per ogni studente). Per questo c'è GROUP BY.

![[Basi di Dati/immagini/Pasted_image_20251018124330.png]]

## GROUP BY
**In parole semplici:** divide le righe in **gruppi** che hanno lo stesso valore su certe colonne, e calcola gli operatori di aggregazione **separatamente per ogni gruppo**.

Esempio: `SELECT Matricola, AVG(Voto) FROM Esami GROUP BY Matricola` dà la media di ogni studente.

Si scrive dopo il WHERE:

![[Basi di Dati/immagini/Pasted_image_20251018124411.png]]
![[Basi di Dati/immagini/Pasted_image_20251018124518.png]]

Si può raggruppare anche su più colonne: si formano i gruppi delle righe che coincidono su **tutte** quelle colonne.

![[Basi di Dati/immagini/Pasted_image_20251018124633.png]]

## Target list
La lista delle colonne della SELECT (target list) deve essere **omogenea**: ogni riga del risultato corrisponde a un gruppo, quindi ogni colonna deve avere **un solo valore per gruppo**.

Senza GROUP BY non si può mettere un aggregato accanto a una colonna normale: `SELECT Nome, MAX(Stipendio)` non ha senso, perché il massimo è uno solo ma i nomi sono tanti.

![[Basi di Dati/immagini/Pasted_image_20251018124713.png]]
![[Basi di Dati/immagini/Pasted_image_20251018124909.png]]

La regola è: **ogni colonna della SELECT che non è dentro una funzione di aggregazione deve comparire nel GROUP BY**.

![[Basi di Dati/immagini/Pasted_image_20251018125116.png]]

## HAVING
WHERE filtra le **righe** prima che vengano raggruppate, quindi non può usare gli aggregati (non sono ancora stati calcolati).

![[Basi di Dati/immagini/Pasted_image_20251018125235.png]]

Per filtrare i **gruppi** in base a un aggregato si usa **HAVING**, che si scrive subito dopo GROUP BY.
Esempio: `... GROUP BY Matricola HAVING AVG(Voto) > 27` tiene solo gli studenti con media sopra 27.

![[Basi di Dati/immagini/Pasted_image_20251018125332.png]]
![[Basi di Dati/immagini/Pasted_image_20251018125410.png]]

## Ordine di esecuzione
![[Basi di Dati/immagini/Pasted_image_20251018125509.png]]

L'ordine in cui si **scrive** una query non è quello in cui viene **eseguita**:
1. **FROM:** si prendono le tabelle e si calcolano i join (o i prodotti cartesiani)
2. **WHERE:** si filtrano le righe
3. **GROUP BY:** si formano i gruppi
4. **HAVING:** si filtrano i gruppi
5. **SELECT:** si scelgono le colonne e si calcolano gli aggregati
6. **DISTINCT:** si eliminano i duplicati (se richiesto)
7. **ORDER BY:** si ordina il risultato

Questo spiega, ad esempio, perché nel WHERE non si possono usare gli aggregati: quando viene eseguito, i gruppi non esistono ancora.

---
# SQL: SELECT avanzata
## Riepilogo della sintassi
![[Basi di Dati/immagini/Pasted_image_20251018151352.png]]

## Esempio con HAVING
Date queste tabelle, vogliamo nome, matricola, voto minimo, massimo e medio degli studenti che hanno sostenuto più di 8 esami:

![[Basi di Dati/immagini/Pasted_image_20251018151949.png]]

```SQL
SELECT Nome, Studenti.Matricola, MIN(Voto), MAX(Voto), AVG(Voto)
FROM Esami, Studenti
WHERE Esami.Matricola = Studenti.Matricola
GROUP BY Nome, Studenti.Matricola
HAVING COUNT(*) > 8
```

Nella condizione HAVING si possono usare solo **aggregati** e colonne del **GROUP BY**, perché valuta un gruppo alla volta. `COUNT(*) > 8` va bene; `AVG(Voto) > Voto` no, perché `Voto` non ha un solo valore per gruppo (ogni studente ha tanti voti).

## Interrogazioni nidificate
**In parole semplici:** una **sottoquery** è una SELECT scritta dentro un'altra SELECT, di solito nel WHERE. Prima si calcola il risultato della sottoquery, poi lo si usa nella condizione della query esterna.

![[Basi di Dati/immagini/Pasted_image_20251018154005.png]]

Cosa può restituire una sottoquery dipende da come la si usa:
- con `=`, `<`, `>` deve restituire **un solo valore**
- con `IN`, `ANY`, `ALL`, `EXISTS` può restituire **più righe**

Esempio con queste tabelle:

![[Basi di Dati/immagini/Pasted_image_20251018154035.png]]

Nome e reddito del padre di Franco, in due modi equivalenti:
```SQL
-- con join
SELECT Nome, Reddito
FROM Persone, Paternita
WHERE Nome = Padre AND Figlio = 'Franco'

-- con sottoquery
SELECT Nome, Reddito
FROM Persone
WHERE Nome = (SELECT Padre
              FROM Paternita
              WHERE Figlio = 'Franco')
```

## Condizioni sulle sottoquery
- **valore IN (sottoquery):** vero se il valore è **tra** quelli restituiti. **NOT IN:** vero se **non** c'è.
- **valore op ANY (sottoquery):** vero se il confronto è vero per **almeno uno** dei valori restituiti.
- **valore op ALL (sottoquery):** vero se il confronto è vero per **tutti** i valori restituiti.
- **EXISTS (sottoquery):** vero se la sottoquery restituisce **almeno una riga**. **NOT EXISTS:** vero se non ne restituisce nessuna.

Di conseguenza:
- `IN` equivale a `= ANY` (uguale ad almeno uno)
- `NOT IN` equivale a `<> ALL` (diverso da tutti)

## Osservazioni sulle query nidificate
- Sono meno "dichiarative" (descrivono più il *come* che il *cosa*), ma a volte sono più leggibili.
- Si possono combinare con join e condizioni normali.
- Le sottoquery non possono contenere operatori insiemistici (UNION, INTERSECT, EXCEPT).
- **Regole di visibilità** (quali alias si possono usare):
	- una sottoquery **può** usare gli alias definiti nelle query **esterne**
	- una query **non può** usare gli alias definiti nelle sottoquery **interne**
	- se non si specifica la tabella di una colonna, si assume quella del blocco più vicino
- Conviene usare meno alias possibile: con tante variabili le query diventano difficili da leggere.

## Negazione con le query nidificate
Le sottoquery sono comode per le domande con "nessuno".

Esempio: i dipartimenti in cui **nessun** dipendente si chiama Brown.
```SQL
SELECT DeptName
FROM Department
WHERE DeptName <> ALL (SELECT Dept
                       FROM Employee
                       WHERE Surname = 'Brown')
```
La sottoquery restituisce i dipartimenti in cui c'è almeno un Brown; la query esterna tiene quelli diversi da tutti questi.

## MAX e MIN con le query nidificate
Il dipartimento del dipendente con lo stipendio più alto:
```SQL
SELECT Dept
FROM Employee
WHERE Salary IN (SELECT MAX(Salary) FROM Employee)
```
oppure, senza MAX:
```SQL
SELECT Dept
FROM Employee
WHERE Salary >= ALL (SELECT Salary FROM Employee)
```
"Maggiore o uguale a tutti gli stipendi" vuol dire proprio "il massimo".

I dipartimenti la cui somma degli stipendi è maggiore della media delle somme per dipartimento:
```SQL
SELECT Dept
FROM Emp
GROUP BY Dept
HAVING SUM(Salary) > (SELECT AVG(Totale.SalTot)
                      FROM (SELECT SUM(Salary) AS SalTot
                            FROM Emp
                            GROUP BY Dept) AS Totale)
```
La sottoquery più interna calcola il totale di ogni dipartimento; quella intermedia ne fa la media.

## EXISTS e query correlate
Una sottoquery è **correlata** quando usa una variabile della query esterna. In quel caso:
- la sottoquery viene eseguita **una volta per ogni riga** della query esterna
- il suo risultato dipende dalla riga che si sta considerando

È il caso tipico di EXISTS. Esempio: le persone che hanno almeno un figlio.
```SQL
SELECT *
FROM Persone p
WHERE EXISTS (SELECT *
              FROM Paternita
              WHERE Padre = p.Nome)
   OR EXISTS (SELECT *
              FROM Maternita
              WHERE Madre = p.Nome)
```
Per ogni persona `p`, la sottoquery cerca se c'è una riga di Paternita (o Maternita) in cui `p` è il genitore.

## Quantificatore universale (doppio NOT EXISTS)
SQL non ha un "per ogni", ma lo si può esprimere con una doppia negazione:
"il cliente ha fatto ordini a **tutti** gli agenti" equivale a "**non esiste** un agente a cui il cliente **non** ha fatto ordini".

Esempio: i clienti che hanno fatto ordini a tutti gli agenti di Catania.
```SQL
SELECT C.CodiceCliente
FROM Clienti C
WHERE NOT EXISTS (SELECT *
                  FROM Agenti A
                  WHERE A.Zona = 'Catania'
                    AND NOT EXISTS (SELECT *
                                    FROM Ordini V
                                    WHERE V.CodiceCliente = C.CodiceCliente
                                      AND V.CodiceAgente = A.CodiceAgente))
```
Si legge dall'interno:
- la sottoquery più interna cerca un ordine del cliente C all'agente A
- quella intermedia cerca un agente di Catania **senza** ordini di C
- la query esterna tiene i clienti per cui un agente così **non esiste**

---
# SQL: definizione e modifica dei dati
## Introduzione
Di solito l'**amministratore** del sistema crea una base di dati e la associa a un utente. L'utente che crea il database ne diventa il proprietario e decide quali altri utenti possono accedervi e come.

## Creazione ed eliminazione di un database
```SQL
CREATE SCHEMA Nome AUTHORIZATION Utente
```
Crea il database (schema) *Nome*, con *Utente* come proprietario. Dopo si scrivono le definizioni di tabelle, viste, domini, ecc.

```SQL
DROP SCHEMA Nome RESTRICT
DROP SCHEMA Nome CASCADE
```
Elimina il database:
- **RESTRICT:** lo elimina solo se è **vuoto**; altrimenti il comando fallisce
- **CASCADE:** elimina **anche tutto quello che contiene** (tabelle, viste, dati)

## Creazione delle tabelle
Con **CREATE TABLE** si crea una tabella, specificando per ogni attributo il nome, il dominio (tipo) ed eventuali vincoli.

![[Basi di Dati/immagini/Pasted_image_20251022095309.png]]

```SQL
CREATE TABLE Impiegato(
	Matricola CHAR(6) PRIMARY KEY,
	Nome CHAR(20) NOT NULL,
	Cognome CHAR(20) NOT NULL,
	Dipart CHAR(15),
	Stipendio NUMERIC(9) DEFAULT 0,
	FOREIGN KEY (Dipart) REFERENCES Dipartimento(NomeDip),
	UNIQUE (Cognome, Nome)
)
```

## Domini
Il **dominio** di un attributo è il suo tipo: l'insieme dei valori che può assumere.

**Domini predefiniti:**
- `CHAR(n)`: stringa di esattamente `n` caratteri
- `VARCHAR(n)`: stringa di lunghezza variabile, al massimo `n` caratteri
- `INTEGER`, `SMALLINT`: numeri interi
- `REAL`, `FLOAT(p)`: numeri reali (es. `0.17E16`)
- `NUMERIC(p, s)`: numero con `p` cifre in tutto, di cui `s` decimali. Ad esempio `NUMERIC(5,2)` va da `-999.99` a `999.99`.
- `DATE`, `TIME`: date e ore

**Domini personalizzati:** con **CREATE DOMAIN** si definisce un dominio nuovo, da riusare in più tabelle.
```SQL
CREATE DOMAIN Voto AS SMALLINT
	DEFAULT NULL
	CHECK (VALUE >= 18 AND VALUE <= 30)
```
Questo crea il dominio *Voto*: un intero che, se non specificato, vale NULL, e se specificato deve essere tra 18 e 30.

## Vincoli di integrità
I vincoli stabiliscono quali valori sono ammessi. Sono di due tipi.

**Vincoli intrarelazionali** (riguardano una sola tabella):
- `NOT NULL`: il valore è obbligatorio
- `UNIQUE`: non possono esserci due righe con lo stesso valore
- `PRIMARY KEY`: identifica la riga; implica `NOT NULL` e `UNIQUE`
- `CHECK (condizione)`: il valore deve rispettare la condizione
- `DEFAULT valore`: il valore da usare se non ne viene specificato uno

**Attenzione:** `UNIQUE` su più attributi insieme è diverso da `UNIQUE` su ciascun attributo.

![[Basi di Dati/immagini/Pasted_image_20251022100751.png]]

- `UNIQUE (Cognome, Nome)` vieta che due persone abbiano **la stessa coppia** nome-cognome. Mario Rossi e Mario Bianchi possono esistere entrambi.
- `Nome ... UNIQUE` e `Cognome ... UNIQUE` vietano che due persone abbiano lo stesso nome **oppure** lo stesso cognome. Mario Rossi e Mario Bianchi non possono esistere entrambi.

**Vincoli interrelazionali** (o referenziali, tra tabelle diverse):
- `FOREIGN KEY ... REFERENCES ...`: i valori della colonna devono esistere nella chiave primaria di un'altra tabella. Garantisce che un riferimento punti sempre a qualcosa che esiste davvero (non si può registrare un esame per una matricola che non esiste).

![[Basi di Dati/immagini/Pasted_image_20251022101343.png]]

In TabellaRef è definita una chiave primaria: non si possono inserire righe con un valore della chiave esterna che non compare tra i valori della chiave primaria di TabellaRef.

I vincoli vengono controllati a ogni INSERT, UPDATE e DELETE: se un'operazione li viola, viene rifiutata. Servono a:
- migliorare la qualità dei dati
- descrivere meglio il significato dei dati
- rendere il sistema più efficiente, perché i controlli li fa il DBMS invece del programma che lo usa

## Politiche di reazione: ON DELETE e ON UPDATE
**Il problema:** cosa succede alle righe che fanno riferimento a una riga che viene cancellata? Ad esempio, cancello un dipartimento: cosa succede agli impiegati di quel dipartimento?

Nella definizione della chiave esterna si sceglie come reagire:
- **ON DELETE NO ACTION:** la cancellazione viene **rifiutata**. Bisogna prima cancellare o modificare a mano le righe che fanno riferimento.
- **ON DELETE CASCADE:** vengono **cancellate anche** tutte le righe che fanno riferimento (cancello il dipartimento → cancello i suoi impiegati).
- **ON DELETE SET NULL:** nelle righe che fanno riferimento, la chiave esterna diventa **NULL** (gli impiegati restano, ma senza dipartimento).

Lo stesso si può fare con **ON UPDATE**, per quando cambia il valore della chiave primaria.

## Esempio completo
```SQL
CREATE TABLE Clienti (
	CodiceCliente CHAR(3) NOT NULL,
	Nome CHAR(30) NOT NULL,
	Citta CHAR(30) NOT NULL,
	Sconto INTEGER NOT NULL CHECK (Sconto >= 0 AND Sconto < 100),
	PRIMARY KEY (CodiceCliente)
);

CREATE TABLE Agenti (
	CodiceAgente CHAR(3) NOT NULL,
	Nome CHAR(30) NOT NULL,
	Zona CHAR(8) NOT NULL,
	Supervisore CHAR(3),
	Commissione INTEGER,
	PRIMARY KEY (CodiceAgente),
	FOREIGN KEY (Supervisore) REFERENCES Agenti(CodiceAgente)
);
```
In Agenti la chiave esterna punta alla stessa tabella: il supervisore di un agente è a sua volta un agente.

## Modifica degli schemi
Dopo aver creato tabelle e domini si possono modificare o eliminare:
```SQL
-- ALTER DOMAIN: aggiunge al dominio email_address un vincolo
-- che obbliga il valore a contenere '@'
ALTER DOMAIN email_address
ADD CONSTRAINT check_at_sign CHECK (VALUE LIKE '%@%');

-- ALTER TABLE: aggiunge alla tabella employees la colonna hire_date
-- e imposta il valore predefinito 'Active' per la colonna status
ALTER TABLE employees
ADD COLUMN hire_date DATE,
ALTER COLUMN status SET DEFAULT 'Active';

-- DROP DOMAIN: elimina il dominio zip_code
-- (RESTRICT: solo se nessuna tabella lo usa)
DROP DOMAIN zip_code RESTRICT;

-- DROP TABLE: elimina la tabella projects con tutti i suoi dati
DROP TABLE projects;
```

## Inserimento, modifica e cancellazione dei dati
**INSERT** aggiunge righe a una tabella:

![[Basi di Dati/immagini/Pasted_image_20251022102525.png]]

**UPDATE** modifica i valori delle righe che rispettano la condizione:

![[Basi di Dati/immagini/Pasted_image_20251022102731.png]]

**DELETE** cancella le righe che rispettano la condizione:

![[Basi di Dati/immagini/Pasted_image_20251022102816.png]]

```SQL
INSERT INTO Esami VALUES ('DB1', 123456, 27);
DELETE FROM Esami WHERE Matricola = 123456;
UPDATE Aule SET Aula = 126 WHERE Aula = 3;
```
Attenzione: UPDATE e DELETE senza WHERE agiscono su **tutte** le righe della tabella.

---
# Viste in SQL
## Generalità
Oltre alle tabelle vere, si possono definire delle **tabelle virtuali** (le **viste**): non sono memorizzate nel database, ma vengono calcolate al momento a partire da una query.

Sono utili per:
- **semplificare** le query, dando un nome a una parte complicata
- **proteggere i dati**, mostrando a un utente solo alcune colonne o righe
- **scomporre** una query complessa in pezzi più semplici

## Sintassi
![[Basi di Dati/immagini/Pasted_image_20251022104103.png]]

In pratica si dà un nome a una SELECT:
```SQL
CREATE VIEW MediaVoti (Matricola, Media) AS
	SELECT Matricola, AVG(Voto)
	FROM Esami
	GROUP BY Matricola
```
Dopo, la vista si usa come una tabella normale:
```SQL
SELECT * FROM MediaVoti
```

## Usi delle viste
**Semplificare query complesse.** Esempio: il numero medio di agenti per zona.
```SQL
-- con una vista
CREATE VIEW AgPerZona (Zona, NumAg) AS
	SELECT Zona, COUNT(*)
	FROM Agenti
	GROUP BY Zona;

SELECT AVG(NumAg) FROM AgPerZona;

-- la stessa query senza vista
SELECT AVG(NumAg)
FROM (SELECT Zona, COUNT(*) AS NumAg
      FROM Agenti
      GROUP BY Zona) AS T;
```

**Sicurezza.** Data la tabella ClientiBanca(Nome, Indirizzo, Saldo):
```SQL
CREATE VIEW ClientiInd AS
	SELECT Nome, Indirizzo
	FROM ClientiBanca
```
Dando agli utenti accesso solo a questa vista, possono vedere nomi e indirizzi ma non il saldo.

**Come tabelle.** Una vista si può usare nelle query come una tabella qualsiasi, e si possono anche definire viste a partire da altre viste.

## Modifica dei dati tramite viste
Si possono fare INSERT, UPDATE e DELETE anche su una vista: il DBMS le traduce in modifiche sulla tabella di base.

**A cosa serve?** A dare un accesso controllato ai dati. Esempio: data la tabella Impiegato(Nome, Cognome, Dipart, Ufficio, Stipendio), la segreteria deve poter modificare i dati degli impiegati ma non vedere gli stipendi. Si crea una vista senza la colonna Stipendio e si dà alla segreteria accesso solo a quella. Quando la segreteria inserisce un impiegato tramite la vista:
- se Stipendio ammette NULL (o ha un DEFAULT), viene messo quel valore
- se Stipendio è NOT NULL senza default, l'inserimento fallisce

Non tutte le viste si possono modificare: in genere solo quelle definite su **una sola tabella**, senza aggregati, GROUP BY o DISTINCT, perché altrimenti il DBMS non saprebbe quale riga di base modificare.

## WITH CHECK OPTION
```SQL
CREATE VIEW ImpiegatoRossi AS
	SELECT * FROM Impiegato WHERE Cognome = 'Rossi'
```
- `INSERT INTO ImpiegatoRossi VALUES (... 'Rossi' ...)` → la riga viene inserita e compare nella vista
- `INSERT INTO ImpiegatoRossi VALUES (... 'Bianchi' ...)` → la riga viene inserita nella tabella, ma **non compare nella vista** (non rispetta il WHERE)

Il secondo caso non ha senso: si inserisce qualcosa tramite una vista e poi non lo si vede. Con **WITH CHECK OPTION** il DBMS rifiuta le modifiche che producono righe non visibili nella vista:
```SQL
CREATE VIEW ImpiegatoRossi AS
	SELECT * FROM Impiegato WHERE Cognome = 'Rossi'
	WITH CHECK OPTION
```

## Esempi
![[Basi di Dati/immagini/Pasted_image_20251022110208.png]]
![[Basi di Dati/immagini/Pasted_image_20251022110223.png]]
![[Basi di Dati/immagini/Pasted_image_20251022110238.png]]

## Limiti dell'algebra relazionale
Ci sono interrogazioni che l'algebra relazionale **non** può esprimere:
- **calcolo di valori derivati:** può solo estrarre valori presenti, non calcolarne di nuovi (es. somme, medie)
- **interrogazioni ricorsive:** ad esempio la chiusura transitiva

## Chiusura transitiva e query ricorsive
![[Basi di Dati/immagini/Pasted_image_20251022111559.png]]

Esempio: data la tabella Supervisione(Impiegato, Capo), trovare per ogni impiegato **tutti** i suoi superiori (il capo, il capo del capo, ecc.).
In algebra relazionale un join trova il capo, due join trovano il capo del capo, e così via. Ma non si sa a priori quanti livelli ci sono: servirebbe un numero **illimitato** di join.

SQL invece lo permette con **WITH RECURSIVE**: si definisce una tabella in termini di sé stessa, con un caso base e un passo ricorsivo, come una funzione ricorsiva. Esempio, il fattoriale da 0 a 9:
```SQL
WITH RECURSIVE factorial (n, fact) AS (
	SELECT 0, 1                    -- caso base: 0! = 1
	UNION ALL
	SELECT n + 1, (n + 1) * fact   -- passo ricorsivo: (n+1)! = (n+1) * n!
	FROM factorial
	WHERE n < 9                    -- condizione di stop
)
SELECT * FROM factorial;
```

Un esempio reale: trovare per ogni persona tutti gli antenati, data Paternita(Padre, Figlio).

![[Basi di Dati/immagini/Pasted_image_20251022112332.png]]

## Funzioni scalari
Agiscono su **un valore alla volta** (non su gruppi come gli aggregati):
- `current_date`: la data di oggi
- `extract(year from data)`: estrae una parte di una data (qui l'anno)
- `char_length(s)`: la lunghezza di una stringa
- `lower(s)`: la stringa in minuscolo
- `CAST(x AS Tipo)`: converte `x` in un altro tipo

## Funzioni condizionali
- `CASE`: sceglie un valore in base a delle condizioni, come uno switch.
- `COALESCE(a, b, ...)`: restituisce il primo valore **non NULL**. Serve a sostituire i NULL con un valore di default.
- `NULLIF(a, b)`: restituisce NULL se `a` e `b` sono uguali, altrimenti `a`. Si usa ad esempio per evitare le divisioni per zero: `x / NULLIF(y, 0)` dà NULL invece di un errore.

```SQL
SELECT Nome, Cognome, COALESCE(Dipart, 'Ignoto')
FROM Impiegato;

SELECT Targa,
	CASE Tipo
		WHEN 'Auto' THEN 2.58 * KWatt
		WHEN 'Moto' THEN 22.00 + 1.00 * KWatt
		ELSE NULL
	END AS Tassa
FROM Veicolo
WHERE Anno > 1975;
```

---
# Controllo d'accesso e transazioni
## Controllo d'accesso
In SQL si può stabilire **chi** (quale utente) può usare la base di dati e **come** (leggere, modificare…). I privilegi si danno di solito sulle tabelle, ma anche su singoli attributi, viste o domini. Esiste un utente predefinito, `_system`, che ha tutti i privilegi.

## Privilegi
Un privilegio è definito da:
- la **risorsa** a cui si riferisce (es. la tabella Impiegati)
- l'**utente che lo concede**
- l'**utente che lo riceve**
- l'**azione** permessa
- se è **trasmissibile**, cioè se chi lo riceve può a sua volta concederlo ad altri

I privilegi disponibili sono:
- `SELECT`: leggere la risorsa
- `INSERT`: inserire nuovi dati
- `UPDATE`: modificare i dati
- `DELETE`: cancellare i dati
- `REFERENCES`: definire chiavi esterne che puntano alla risorsa
- `USAGE`: usare la risorsa in una definizione (ad esempio usare un dominio)

Si concedono con **GRANT** e si tolgono con **REVOKE**:

![[Basi di Dati/immagini/Pasted_image_20251101093518.png]]
![[Basi di Dati/immagini/Pasted_image_20251101093525.png]]

Esempio: `GRANT SELECT ON Impiegati TO Rossi WITH GRANT OPTION` permette a Rossi di leggere Impiegati e di dare lo stesso permesso ad altri.

## Autorizzazioni
Il sistema deve nascondere quello a cui un utente non può accedere **senza far capire che esiste**:
- se faccio una SELECT sulla tabella "Impiegati", che non esiste, ricevo "non esiste"
- se faccio una SELECT sulla tabella "ImpiegatiSegreti", che esiste ma a cui non ho accesso, ricevo **lo stesso** messaggio "non esiste"

Così un utente non autorizzato non scopre nemmeno quali tabelle esistono.

Per far vedere a un utente solo **alcune righe** di una tabella si usano le viste.

Con SQL:1999 è stato introdotto anche il concetto di **ruolo**: si danno i privilegi a un ruolo (es. "segreteria") e poi si assegna il ruolo agli utenti, invece di dare i privilegi a ogni utente uno per uno.

## Transazioni
**In parole semplici:** una transazione è un gruppo di operazioni che va trattato **come una cosa sola**: o vanno a buon fine tutte, o non ne avviene nessuna.

Esempio classico, un bonifico di 10 € dal conto A al conto B: bisogna togliere 10 da A **e** aggiungere 10 a B. Se il sistema si blocca a metà, i soldi non devono sparire: o avvengono entrambe le operazioni, o nessuna.

Le proprietà di una transazione sono dette **ACID**:
- **Atomicità:** la transazione viene eseguita per intero o per niente.
- **Consistenza:** alla fine della transazione tutti i vincoli di integrità sono rispettati.
- **Isolamento:** ogni transazione viene eseguita come se fosse da sola, senza risentire di quelle eseguite in contemporanea.
- **Durabilità** (persistenza): una volta che la transazione è conclusa con successo, i suoi effetti sono definitivi e non vengono persi, nemmeno in caso di guasto.

## Transazioni in SQL
Una transazione inizia con il primo comando SQL dopo la connessione (oppure con `START TRANSACTION`, che è facoltativo). Finisce in uno di due modi:
- **COMMIT:** tutte le operazioni della transazione vengono rese definitive
- **ROLLBACK:** si annullano tutte le operazioni della transazione, come se non fossero mai avvenute

Molti sistemi sono in modalità **autocommit**: ogni singolo comando è una transazione e viene confermato subito.

Il bonifico dell'esempio:
```SQL
START TRANSACTION;
UPDATE ContoCorrente
	SET Saldo = Saldo - 10
	WHERE NumeroConto = 12345;
UPDATE ContoCorrente
	SET Saldo = Saldo + 10
	WHERE NumeroConto = 55555;
COMMIT WORK;
```

---
# Basi di dati attive (trigger)
## Introduzione
**In parole semplici:** un trigger è una regola che il database esegue **da solo** quando succede qualcosa. Ad esempio: "ogni volta che si modifica uno stipendio, controlla che non sia aumentato più del 20%".

I trigger seguono il paradigma **Evento-Condizione-Azione** (ECA):
- **Evento:** una modifica del database (INSERT, DELETE o UPDATE). Quando avviene, il trigger viene **attivato**.
- **Condizione:** un predicato che dice se l'azione va eseguita. Quando viene valutato, il trigger è **considerato**.
- **Azione:** una sequenza di comandi SQL o una procedura. Quando viene eseguita, il trigger è **eseguito**.

## Sintassi
Un trigger è caratterizzato da:
- **nome**
- **target:** la tabella su cui agisce
- **modalità:** `BEFORE` o `AFTER` (prima o dopo l'evento)
- **evento:** `INSERT`, `DELETE` o `UPDATE`
- **granularità:** `FOR EACH ROW` o `FOR EACH STATEMENT`
- **alias** dei valori vecchi e nuovi
- **azione**
- **timestamp di creazione**

![[Basi di Dati/immagini/Pasted_image_20251101095648.png]]

## BEFORE e AFTER
**BEFORE:** il trigger viene considerato ed eseguito **prima** che la modifica avvenga. Si usa per controllare una modifica ed eventualmente **"modificare la modifica"**.

Esempio: se un aumento di stipendio supera il 20%, lo si riduce al 20% prima che venga salvato.
```SQL
CREATE TRIGGER LimitaAumenti
BEFORE UPDATE OF Salario ON Impiegato
FOR EACH ROW
WHEN (New.Salario > Old.Salario * 1.2)
SET New.Salario = Old.Salario * 1.2
```

**AFTER:** il trigger viene considerato ed eseguito **dopo** la modifica. È la modalità più comune e va bene per la maggior parte dei casi.

Lo stesso esempio in versione AFTER: la modifica è già avvenuta, quindi bisogna correggerla con un altro UPDATE.
```SQL
CREATE TRIGGER LimitaAumenti
AFTER UPDATE OF Salario ON Impiegato
FOR EACH ROW
WHEN (New.Salario > Old.Salario * 1.2)
UPDATE Impiegato
	SET Salario = Old.Salario * 1.2
	WHERE Matricola = New.Matricola
```

## Granularità
**Row-level** (`FOR EACH ROW`): il trigger viene considerato **una volta per ogni riga** modificata. Se un UPDATE modifica 100 righe, il trigger scatta 100 volte.
Si può fare riferimento alla riga che si sta modificando con due **variabili di transizione**:
- `old`: la riga com'era **prima** della modifica
- `new`: la riga com'è **dopo** la modifica

Esempio: ogni volta che il totale di un conto aumenta, si registra il versamento.
```SQL
CREATE TRIGGER AccountMonitor
AFTER UPDATE ON Account
FOR EACH ROW
WHEN (new.Total > old.Total)
INSERT INTO Payments
	VALUES (new.AccNumber, new.Total - old.Total)
```

**Statement-level** (`FOR EACH STATEMENT`, il default): il trigger viene considerato **una sola volta** per ogni comando, qualunque sia il numero di righe modificate.
Si può fare riferimento a tutte le righe modificate con due **tabelle di transizione**:
- `old table`: le righe com'erano **prima** del comando
- `new table`: le righe come sono **dopo** il comando

Esempio: quando si cancellano delle fatture, le si copia tutte insieme in un archivio.
```SQL
CREATE TRIGGER FileDeletedInvoices
AFTER DELETE ON Invoice
REFERENCING OLD_TABLE AS OldInvoiceSet
FOR EACH STATEMENT
INSERT INTO DeletedInvoices
	(SELECT * FROM OldInvoiceSet)
```

## Più trigger sullo stesso evento
Quando più trigger sono associati allo stesso evento, vengono eseguiti in quest'ordine:
1. prima i trigger **BEFORE**
2. poi la modifica vera e propria e il controllo dei vincoli di integrità
3. infine i trigger **AFTER**

Tra trigger della stessa categoria, l'ordine è dato dal **timestamp di creazione** (prima i più vecchi).

## Modello di esecuzione
L'azione di un trigger può modificare il database e quindi **attivare altri trigger**, che a loro volta possono attivarne altri. Ogni trigger viene eseguito in un suo contesto (**Trigger Execution Context**, TEC); i trigger attivati da un trigger vengono eseguiti in un nuovo TEC "dentro" il precedente, in modo ricorsivo.

La catena può finire in due modi:
- **correttamente:** non ci sono più trigger da eseguire (si arriva a uno **stato quiescente**)
- **con errore:** la catena diventa troppo profonda (si supera il limite di ricorsione). In questo caso si fa il rollback del comando che l'ha fatta partire.

## Trigger in Oracle
Oracle usa una sintassi diversa:
- un trigger può avere **più eventi** (es. `INSERT OR UPDATE`)
- non ci sono le tabelle di transizione (old table / new table)
- la condizione (`WHEN`) si può usare solo nei trigger row-level

![[Basi di Dati/immagini/Pasted_image_20251101102210.png]]

L'ordine di esecuzione in Oracle è:
1. trigger **before statement-level**
2. trigger **before row-level**
3. la modifica e il controllo dei vincoli di integrità
4. trigger **after row-level**
5. trigger **after statement-level**

Tra trigger della stessa categoria vale l'ordine di creazione.

**Mutating table exception:** errore che scatta se la catena di trigger attivati da un trigger BEFORE T cerca di modificare la tabella su cui T sta lavorando, che è ancora "in modifica".

## Proprietà formali dei trigger
- **Terminazione:** per qualsiasi stato iniziale e qualsiasi transazione, l'esecuzione dei trigger finisce (non va avanti all'infinito).
- **Confluenza:** l'esecuzione termina e lo stato finale è **sempre lo stesso**, qualunque sia l'ordine in cui vengono eseguiti i trigger.
- **Univoca osservabilità:** i trigger sono confluenti e producono verso l'esterno sempre gli stessi effetti (ad esempio gli stessi messaggi).

## Analisi della terminazione
Per capire se i trigger possono andare avanti all'infinito si usa il **grafo di triggering**:
- un **nodo** per ogni trigger
- un **arco** da $t_i$ a $t_j$ se l'azione di $t_i$ può attivare $t_j$

Se il grafo è **aciclico**, l'esecuzione termina sicuramente. Se ha **cicli**, potrebbe non terminare: bisogna controllare caso per caso.

Esempio:
```SQL
-- T1: quando cambia lo stipendio, ricalcola i contributi
CREATE TRIGGER AdjustContributions
AFTER UPDATE OF Salary ON Employee
REFERENCING NEW TABLE AS NewEmp
UPDATE Employee
	SET Contribution = Salary * 0.8
	WHERE RegNum IN (SELECT RegNum FROM NewEmp)

-- T2: se tutti i costi superano 50000, riduce gli stipendi del 10%
CREATE TRIGGER CheckBudgetThreshold
AFTER UPDATE ON Employee
REFERENCING NEW TABLE AS NewEmp1
WHEN 50000 < ALL (SELECT (Salary + Contribution) FROM NewEmp1)
UPDATE Employee
	SET Salary = 0.9 * Salary
```

![[Basi di Dati/immagini/Pasted_image_20251101103432.png]]

T2 modifica Salary, quindi riattiva T1 e sé stesso: il grafo ha dei cicli. Però l'esecuzione termina lo stesso, perché ogni volta T2 riduce gli stipendi del 10%, e prima o poi la condizione `50000 < ALL (...)` diventa falsa.

---
# Progettazione di una base di dati
## Il ciclo di vita
Come ogni sistema informativo, una base di dati si sviluppa in queste fasi:
1. **Raccolta e analisi dei requisiti:** capire cosa serve all'organizzazione
2. **Progettazione:**
	- definire l'organizzazione e la struttura dei dati
	- descrivere le operazioni che verranno fatte sui dati
3. **Implementazione:** realizzare il database nel DBMS scelto
4. **Validazione e collaudo:** verificare che funzioni come previsto
5. **Funzionamento e manutenzione:** usarlo e aggiornarlo nel tempo

## Le tre fasi della progettazione
**In parole semplici:** prima si decide **cosa** rappresentare, poi **come** rappresentarlo. Queste decisioni vanno tenute separate, quindi la progettazione si divide in tre fasi, dalla più astratta alla più concreta.

**Progettazione concettuale:** si traduce la descrizione informale della realtà (ad esempio un testo scritto dal cliente) in uno **schema concettuale** formale e completo, di solito uno schema E-R. È indipendente dal DBMS che si userà.

**Progettazione logica:** si traduce lo schema concettuale nel **modello logico** del DBMS scelto, ad esempio in tabelle per il modello relazionale. Il risultato è lo **schema logico**. In questa fase si ottimizza anche lo schema, in base alle operazioni che verranno fatte più spesso.

**Progettazione fisica:** si completa lo schema logico con i dettagli di memorizzazione (indici, organizzazione dei file). Il risultato è lo **schema fisico**, che dipende dal DBMS scelto.

Esempio: nella fase concettuale si decide che "uno studente sostiene esami"; nella logica si creano le tabelle Studenti ed Esami con la chiave esterna; nella fisica si decide di creare un indice sulla matricola.

## Analisi dei requisiti
In questa fase bisogna:
- individuare i requisiti hardware e software
- descrivere in linguaggio naturale i **dati** da rappresentare e le **operazioni** in cui sono coinvolti

Si producono uno **studio di fattibilità** e un **piano di sviluppo**, che indicano anche:
- i costi (budget)
- le priorità e i tempi di realizzazione

I passi da seguire sono:
1. si analizzano le descrizioni dei dati per eliminare le **ambiguità**: omonimi (stessa parola per cose diverse), sinonimi (parole diverse per la stessa cosa), descrizioni in conflitto
2. si verifica con i responsabili dei vari settori che le operazioni sui dati abbiano senso
3. si costruisce un **glossario**: per ogni termine importante, la descrizione, i sinonimi e i termini collegati
4. si verifica che siano stati considerati tutti gli aspetti importanti
5. si verifica che il tutto sia coerente

Esempio: da queste frasi si ricava il glossario che segue.

![[Basi di Dati/immagini/Pasted_image_20251208112921.png]]![[Basi di Dati/immagini/Pasted_image_20251208113005.png]]

---
# Il modello Entità-Relazione (E-R)
**In parole semplici:** il modello E-R descrive la realtà con pochi concetti: le **cose** che ci interessano (entità), i **legami** tra loro (associazioni) e le loro **caratteristiche** (attributi). Si disegna come un diagramma, così è facile da capire anche per chi non è un informatico.

I costrutti del modello sono:

**Entità:** una **classe di oggetti** della realtà che hanno proprietà comuni ed esistenza autonoma. Esempio: Studente, Corso, Impiegato.
Un'**istanza** di entità è un singolo oggetto di quella classe, identificato in modo univoco. Esempio: lo studente Mario Rossi, matricola 123456.

![[Basi di Dati/immagini/Pasted_image_20251208113603.png]]

**Associazioni** (o relazioni): un **legame logico** tra due o più entità. Esempio: "Esame" lega Studente e Corso.
Un'**istanza** di associazione è un legame concreto tra istanze di entità. Esempio: Mario Rossi ha sostenuto Basi di Dati.

![[Basi di Dati/immagini/Pasted_image_20251208113800.png]]

**Attributi** (proprietà): descrivono le **caratteristiche** delle istanze di entità o di associazione. Esempio: Nome e Matricola di uno studente, Voto di un esame.

![[Basi di Dati/immagini/Pasted_image_20251208113932.png]]

Gli altri costrutti, che vediamo dopo, sono:
- **cardinalità**
- **identificatori**
- **generalizzazioni**
- **sottoinsiemi**

## Notazione grafica
- **Entità:** un **rettangolo** con dentro il nome.

![[Basi di Dati/immagini/Pasted_image_20251208114406.png]]

- **Associazione:** un **rombo** con dentro il nome, collegato alle entità che lega.

![[Basi di Dati/immagini/Pasted_image_20251208114355.png]]

- **Attributi:** dei **pallini** collegati all'entità o all'associazione, con accanto il nome.

![[Basi di Dati/immagini/Pasted_image_20251208114419.png]]

Prima dello schema E-R completo si disegna uno **schema scheletro**: una prima bozza con solo le entità principali e le associazioni tra loro, senza dettagli. Serve ad avere una visione d'insieme prima di entrare nei particolari.

![[Basi di Dati/immagini/Pasted_image_20251208114701.png]]

## Tipi di attributi
![[Basi di Dati/immagini/Pasted_image_20251208114950.png]]

Accanto a un attributo si può scrivere una coppia **(min, max)** che dice **quanti valori** può avere:
- **min** dice se è obbligatorio: 0 = opzionale, 1 = obbligatorio
- **max** dice quanti valori può avere: 1 = uno solo, n = più di uno

Quindi:
- **(1,1):** obbligatorio, un solo valore. Esempio: il codice fiscale di una persona.
- **(0,1):** opzionale, al massimo un valore. Esempio: il numero di partita IVA.
- **(1,n):** obbligatorio, anche più valori. Esempio: almeno un numero di telefono.
- **(0,n):** opzionale, anche più valori. Esempio: i titoli di studio (anche nessuno).

Se non si scrive niente, si intende (1,1).

![[Basi di Dati/immagini/Pasted_image_20251208115803.png]]

## Attributi speciali
**Attributi calcolati:** il loro valore non viene inserito, ma calcolato a partire da altri dati. Esempio: l'età, calcolata dalla data di nascita.

![[Basi di Dati/immagini/Pasted_image_20251208115906.png]]

**Attributi di sintesi:** sono attributi calcolati che **riassumono** un insieme di dati: medie, massimi, minimi, totali. Esempio: la media dei voti di uno studente.

![[Basi di Dati/immagini/Pasted_image_20251208120005.png]]

**Identificatori (chiavi):** identificano in modo univoco ogni istanza di un'entità. Sono obbligatori e possono essere composti da più attributi. Si disegnano come gli altri attributi, ma con il **pallino pieno**.

![[Basi di Dati/immagini/Pasted_image_20251208120210.png]]
![[Basi di Dati/immagini/Pasted_image_20251208120233.png]]

Un'entità può avere **più identificatori** diversi, ognuno dei quali basta a riconoscere un'istanza. Esempio: una persona si può identificare con il codice fiscale oppure con nome, cognome e data di nascita.

![[Basi di Dati/immagini/Pasted_image_20251208120324.png]]

L'identificatore di un'**associazione** è sempre **composto**: è formato dagli identificatori delle entità che partecipano. Esempio: un'istanza di Esame è identificata dalla coppia (Matricola, CodiceCorso).

![[Basi di Dati/immagini/Pasted_image_20251208120452.png]]

## Cardinalità delle associazioni
**In parole semplici:** la cardinalità dice **quante volte** un'istanza di un'entità può (o deve) partecipare a un'associazione. Si scrive come coppia **(min, max)** sul collegamento tra entità e associazione:
- **(1,1):** obbligatoria, una sola volta
- **(1,n):** obbligatoria, almeno una volta
- **(0,1):** opzionale, al massimo una volta
- **(0,n):** opzionale, quante volte si vuole

In base alle cardinalità massime dei due lati, le associazioni si dividono in tre tipi.

**Molti a molti (M:N)**

![[Basi di Dati/immagini/Pasted_image_20251208121038.png]]

Un dipendente deve partecipare ad almeno un progetto (e anche a più di uno); a un progetto possono partecipare più dipendenti, o anche nessuno.

**Uno a uno (1:1)**

![[Basi di Dati/immagini/Pasted_image_20251208121345.png]]

Un reparto ha esattamente un direttore, e un direttore dirige un solo reparto.

**Molti a uno (N:1)**

![[Basi di Dati/immagini/Pasted_image_20251208121418.png]]

Su un ripiano possono stare più oggetti; un oggetto si trova su un solo ripiano.

![[Basi di Dati/immagini/Pasted_image_20251208121554.png]]
![[Basi di Dati/immagini/Pasted_image_20251208121602.png]]

## Auto-associazioni
Un'**auto-associazione** (o associazione ricorsiva) lega un'entità **a sé stessa**. Esempio: l'associazione "Supervisione" tra Impiegato e Impiegato, dove un impiegato è il capo di altri impiegati.

In questi casi conviene indicare il **ruolo** di ogni lato (es. "capo" e "subordinato"), perché altrimenti non si capirebbe chi è chi.

![[Basi di Dati/immagini/Pasted_image_20251208121734.png]]
![[Basi di Dati/immagini/Pasted_image_20251208121741.png]]
![[Basi di Dati/immagini/Pasted_image_20251208121749.png]]
