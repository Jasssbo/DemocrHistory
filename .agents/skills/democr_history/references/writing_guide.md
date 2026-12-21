# Guida di scrittura delle schede

Il lettore di riferimento ha la licenza media o il diploma e non conosce già la vicenda. Deve capire alla prima lettura, senza perdere fatti, fonti o cautele. **Si semplifica la frase, mai il fatto.**

## 1. Struttura

**`descrizione`**: un solo campo, capoversi separati da una riga vuota (`\n\n` nel JSON).

1. **Sintesi**, 2-3 frasi: chi, che cosa, dove, quando ed esito principale. Si capisce da sola, perché è anche l'anteprima nella timeline. Non contiene giudizi storici che la fonte non esprime.
2. **Fatti**, in ordine cronologico.
3. **Indagini e processi**: un grado di giudizio per frase, con anno ed esito.
4. **Versioni discordanti**, attribuite a chi le sostiene.
5. **«Documentazione mancante»**, se serve, sempre in fondo.

I punti 2-5 si usano solo quando c'è qualcosa da dire. **`nel_mondo`**: 1-2 capoversi, senza sintesi.

## 2. Frasi

- Un'informazione principale per frase. In media 15-20 parole, di norma non oltre 30.
- Capoversi di 2-5 frasi; qualcuna in più solo per fatti molto brevi.
- Soggetto esplicito, verbo vicino al soggetto, forma attiva quando si sa chi agisce.
- Fatti diversi non si uniscono con il punto e virgola. Gli incisi lunghi, fra parentesi o trattini, diventano frasi.
- Verbi al posto dei nomi astratti: «i partiti accettano di rinviare», non «l'accettazione del rinvio».
- Presente storico per il racconto, passato prossimo per ciò che precede. Niente futuro («accerteranno»).
- Frasi brevi non vuol dire stile telegrafico: ogni frase è completa e si lega alla precedente.

## 3. Parole

- La parola comune quando è davvero equivalente: «trovato» per «rinvenuto», «ucciso» per «assassinato».
- Il termine giuridico esatto resta: «insufficienza di prove», «rinvio a giudizio», «concorso esterno» non si sostituiscono.
- Sigle sciolte alla prima occorrenza. Persone ed enti si presentano con poche parole: «il SID, il servizio segreto militare».
- Una spiegazione aggiunta è un'affermazione: se non è di comune conoscenza, va letta in una fonte.

## 4. Che cosa non si può perdere

- Date, numeri, nomi, esiti, pagine, attribuzioni e cautele («secondo», «sarebbe», «ipotesi», «non confermata»).
- La distinzione fra accusa, sentenza non definitiva e sentenza definitiva, e fra commissione parlamentare e tribunale.
- La citazione accanto all'affermazione che sostiene. Se dividi una frase, controlla quale parte è coperta dalla fonte.
- I rapporti fra i fatti: spezzare una frase non deve creare un nesso causale nuovo, né cancellarne uno documentato.

## 5. Esempio

> **Prima:** «…dopo anni di depistaggi […] condotti da ufficiali dell'Arma (col. Dino Mingarelli) […] contro Lotta Continua e poi contro sei giovani goriziani innocenti, nel 1984 l'istruttoria del giudice Felice Casson e la confessione del militante di Ordine Nuovo Vincenzo Vinciguerra […] accerteranno la matrice neofascista della Strage di Peteano.»
>
> **Dopo:** «Per anni le indagini vengono sviate. […] Le false piste portano prima a Lotta Continua, poi a sei giovani goriziani innocenti.
>
> Nel 1984 Vincenzo Vinciguerra, militante di Ordine Nuovo, confessa l'attentato. La confessione e l'istruttoria del giudice Felice Casson accertano la matrice neofascista della strage.»

Errori da evitare: «scoppiati per errore» al posto di «scoppio accidentale» cambia il senso; «due esplosioni segnano la storia d'Italia» è un giudizio, non una sintesi.

## 6. Riscrivere una scheda esistente

0. Controlla che la scheda racconti un solo evento (regola in `SKILL.md`, sezione 3). Se ne unisce due senza un legame documentato, proponi all'utente di dividerla prima di riscriverla.
1. Elenca le affermazioni della scheda con fonte, pagina e livello di accertamento.
2. Riapri le fonti citate: una riscrittura che non le rilegge ripete gli errori con parole più chiare.
3. Riscrivi `descrizione` e `nel_mondo`. Titolo, data e categorie non cambiano. Non aggiungere fatti nuovi.
4. Se la fonte smentisce la scheda, correggi e segnalalo all'utente **a parte**, con la pagina. Se un'affermazione non trova riscontro ma non è smentita, lasciala com'è e segnalala.
5. Confronta con la versione precedente e spiega ogni differenza:
   ```bash
   python3 .agents/skills/democr_history/scripts/check_style.py --confronta HEAD
   ```
6. Rileggi il testo come se non conoscessi la vicenda: si capisce chi ha fatto che cosa e com'è finita?

L'indice Gulpease va da 0 a 100: sotto 40 un testo è difficile anche per chi ha un diploma, sotto 60 per chi ha la licenza media. Punta ad almeno 50. Nomi propri, sigle e titoli delle fonti lo abbassano: non togliere mai un'informazione per alzarlo.
