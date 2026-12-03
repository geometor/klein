:layout: book
:type: de
:language: de
:canonical_id: Ch. I
:breadcrumb_title: Ch. I
:order: 1
:folios: 0050, 0051, 0052, 0053, 0054
:page: 38–42
:tracks: English: index | German (1895): de | Summary: summary | Notes: notes

.. _fp-part_2-ch_01-de:
.. _fp-part2-ch_01-de:
.. _fp-part2-ch1-cantor-de:

I. Kapitel — Der Cantor'sche Beweis von der Existenz transcendenter Zahlen
==========================================================================

.. rst-class:: german-source

Zweiter Abschnitt. Die transcendenten Zahlen und die Quadratur des Kreises.
---------------------------------------------------------------------------

I. Kapitel. Der Cantor’sche Beweis von der Existenz transcendenter Zahlen.
--------------------------------------------------------------------------

1. Trägt man, wie üblich, die Zahlen als Punkte auf der
Abscissenaxe auf, und beschränkt man sich dabei auf die rationalen
Zahlen, so wird die Abscissenaxe durch die erhaltene Punktreihe
„überall dicht“ erfüllt, d. h. in jedem noch so kleinen
Zwischenraume liegen unendlich viele solche Punkte. Doch wird, wie
schon die Alten erkannten, hierdurch das Continuum nicht erschöpft;
zwischen die rationalen schieben sich vielmehr die irrationalen
Zahlen ein; die Frage müsste sein, ob sich innerhalb der
irrationalen Zahlen auch noch Unterscheidungen machen lassen.

Wir definieren zunächst die sogenannten *algebraischen Zahlen*,
indem wir sagen: Ist

.. math::

   a_0 \omega^n + a_1 \omega^{n-1} + \cdots + a_{n-1} \omega + a_n = 0

eine algebraische Gleichung mit ganzzahligen Coefficienten, so soll
jede Wurzel dieser Gleichung (wobei für uns selbstverständlich nur
die reellen Wurzeln in Betracht kommen) eine algebraische Zahl
heissen. Die rationalen Zahlen ergeben sich hier als Specialfall
aus der Gleichung

.. math::

   a_0 \omega + a_1 = 0.

Wir fragen nun insbesondere: Ist durch die Gesamtheit der reellen
algebraischen Grössen ein Continuum hergestellt, oder haben wir in
ihnen noch eine discrete Punktreihe, in deren Lücken sich andere
Zahlen einreihen lassen? Diese neuen, die sogenannten
*transcendenten* Zahlen, müssten also dadurch charakterisiert sein,
dass sie nicht als Wurzeln einer algebraischen Gleichung mit
ganzzahligen Coefficienten erhalten werden können.

Die berührte Frage ist zuerst von Liouville (Comptes rendus 1844, und Liouville’s Journ. 16. 1851) beantwortet, und durch ihn
in der That die Existenz transcendenter Zahlen nachgewiesen worden.
Aber seine Betrachtungen, welche sich auf die Theorie der
Kettenbrüche stützen, sind ziemlich compliciert. Wesentlich
einfacher gestaltet sich die Untersuchung auf Grund der
Entwicklungen, die Georg Cantor in einer Arbeit von fundamentaler
Bedeutung: „Ueber eine Eigenschaft des Inbegriffes reeller
algebraischer Zahlen“ (Crelle Journ. 77. 1873), gegeben hat. Sein
Beweis soll in Folgendem dargelegt werden, indem wir einen
vereinfachenden Gedanken benutzen, welchen Cantor in einer
allerdings etwas anderen Fassung auf der Naturforscherversammlung
in Halle 1891 vorgetragen hat.

2. Der Beweis beruht darauf, dass die algebraischen Zahlen eine
*abzählbare Menge* bilden, die transcendenten nicht. Cantor
versteht darunter, dass erstere sich in einer gewissen Reihenfolge
anordnen lassen, in welcher jede von ihnen einen bestimmten,
gewissermassen numerierten Platz hat. Dieser Satz lässt sich auch
so formulieren:

*Die Mannigfaltigkeit der reellen algebraischen Zahlen und die
Mannigfaltigkeit der positiven ganzen Zahlen können ein-eindeutig
auf einander bezogen werden.*

Wir kommen hier auf einen scheinbaren Widerspruch. Die positiven
ganzen Zahlen bilden nur einen Teil der algebraischen; dadurch
aber, dass jeder von den ersteren eine und nur eine von den
letzteren zugeordnet wird, müsste der Teil gleich dem Ganzen sein.
Dieser Einwand beruht auf einem falschen Analogieschluss. Der Satz,
dass der Teil immer kleiner als das Ganze ist, verliert seine
Gültigkeit für unendliche Mengen. So können wir z. B. den Inbegriff
der ganzen positiven und den der geraden positiven Zahlen
ein-eindeutig auf einander beziehen:

.. math::

   \begin{array}{ccccccc}
   0 & 1 & 2 & 3 & \dots & n & \dots \\
   0 & 2 & 4 & 6 & \dots & 2n & \dots
   \end{array}

Bei unendlich grossen Mengen sind daher die Worte „gross“ und
„klein“ nicht recht am Platze. Zum Ersatz hat Cantor den Namen
„*Mächtigkeit*“ eingeführt und sagt: *Zwei unendliche Mengen haben
dieselbe Mächtigkeit, wenn sie sich ein-eindeutig auf einander
beziehen lassen.* Der von uns zu beweisende Satz nimmt danach die
Form an: *Der Inbegriff der reellen algebraischen Zahlen hat
dieselbe Mächtigkeit wie der Inbegriff der ganzen positiven
Zahlen.*

Wir erhalten die Gesamtheit der reellen algebraischen Zahlen, indem wir alle reellen Wurzeln sämtlicher algebraischer Gleichungen
von der Form

.. math::

   a_0 \omega^n + a_1 \omega^{n-1} + \cdots + a_{n-1}\omega + a_n = 0

aufsuchen, wobei wir die sehr natürliche Hypothese machen, dass
alle :math:`a` teilerfremd, :math:`a_0` positiv und die Gleichung
irreducibel ist. Um nun diese gewonnenen Zahlen in eine bestimmte
Reihenfolge zu bringen, führen wir den Begriff ihrer *Höhe*
:math:`N` ein, indem wir unter :math:`N` den Ausdruck verstehen:

.. math::

   N = n - 1 + |a_0| + |a_1| + \cdots + |a_n|,

wo mit :math:`|a_0|` etc. in üblicher Weise die absoluten Werte
gemeint sind. Zu einem bestimmten :math:`N` gehört dann eine
endliche Anzahl von algebraischen Gleichungen.

Denn erstens hat (bei gegebenem :math:`N`) der Grad :math:`n` eine
obere Grenze, da rechts zu :math:`n - 1` nur Positives hinzukommt,
und ferner wird die Differenz :math:`N - (n - 1)` gleichgesetzt
einer Summe von lauter ganzzahligen, teilerfremden Grössen
:math:`a_\nu`, deren Anzahl offenbar auch eine endliche ist. Unter
diesen Gleichungen sind noch die reduciblen zu entfernen, was im
Princip keine Schwierigkeiten hat. Da demnach die zu einem
gegebenen :math:`N` gehörige Anzahl von Gleichungen beschränkt ist,
*gehört zu einem bestimmten* :math:`N` *nur eine endliche Menge
algebraischer Zahlen.* Dieselbe bezeichnen wir mit
:math:`\varphi(N)`, und in folgender Tabelle sind
:math:`\varphi(1)`, :math:`\varphi(2)`, :math:`\varphi(3)`,
:math:`\varphi(4)` und die zugehörigen algebraischen Zahlen
:math:`\omega` berechnet.

.. list-table::
   :header-rows: 1

   * - :math:`N`
     - :math:`n`
     - :math:`|a_0|`
     - :math:`|a_1|`
     - :math:`|a_2|`
     - :math:`|a_3|`
     - :math:`|a_4|`
     - Gleichung
     - :math:`\varphi(N)`
     - :math:`\omega`
   * - 1
     - 1
     - 1
     - 0
     -
     -
     -
     - :math:`x = 0`
     - 1
     - :math:`0`
   * -
     - 2
     - 0
     - 0
     - 0
     -
     -
     - —
     -
     -
   * - 2
     - 1
     - 2
     - 0
     -
     -
     -
     - —
     - 2
     - :math:`-1;`
   * -
     -
     - 1
     - 1
     -
     -
     -
     - :math:`x \pm 1 = 0`
     -
     - :math:`+1.`
   * -
     - 2
     - 1
     - 0
     - 0
     -
     -
     - —
     -
     -
   * - 3
     - 1
     - 3
     - 0
     -
     -
     -
     - —
     - 4
     - :math:`-2;`
   * -
     -
     - 2
     - 1
     -
     -
     -
     - :math:`2x \pm 1 = 0`
     -
     - :math:`-\frac{1}{2};`
   * -
     -
     - 1
     - 2
     -
     -
     -
     - :math:`x \pm 2 = 0`
     -
     - :math:`+\frac{1}{2};`
   * -
     - 2
     - 2
     - 0
     - 0
     -
     -
     - —
     -
     - :math:`+2.`
   * -
     -
     - 1
     - 1
     - 0
     -
     -
     - —
     -
     -
   * -
     -
     - 1
     - 0
     - 1
     -
     -
     - —
     -
     -
   * -
     - 3
     - 1
     - 0
     - 0
     - 0
     -
     - —
     -
     -

.. list-table::
   :header-rows: 1

   * - :math:`N`
     - :math:`n`
     - :math:`|a_0|`
     - :math:`|a_1|`
     - :math:`|a_2|`
     - :math:`|a_3|`
     - :math:`|a_4|`
     - Gleichung
     - :math:`\varphi(N)`
     - :math:`\omega`
   * - 4
     - 1
     - 4
     - 0
     -
     -
     -
     - —
     - 12
     - :math:`-3;`
   * -
     -
     - 3
     - 1
     -
     -
     -
     - :math:`3x \pm 1 = 0`
     -
     - :math:`-1{,}61803;`
   * -
     -
     -
     -
     -
     -
     -
     -
     -
     - :math:`-1{,}41421;`
   * -
     -
     - 2
     - 2
     -
     -
     -
     - —
     -
     - :math:`-0{,}70711;`
   * -
     -
     - 1
     - 3
     -
     -
     -
     - :math:`x \pm 3 = 0`
     -
     - :math:`-0{,}61803;`
   * -
     - 2
     - 3
     - 0
     - 0
     -
     -
     - —
     -
     - :math:`-0{,}3333.;`
   * -
     -
     - 2
     - 1
     - 0
     -
     -
     - —
     -
     - :math:`+0{,}3333.;`
   * -
     -
     - 2
     - 0
     - 1
     -
     -
     - :math:`2x^2 - 1 = 0`
     -
     - :math:`+0{,}61803;`
   * -
     -
     - 1
     - 2
     - 0
     -
     -
     - —
     -
     - :math:`+0{,}70711;`
   * -
     -
     - 1
     - 1
     - 1
     -
     -
     - :math:`x^2 + x - 1 = 0`, :math:`x^2 - x + 1 = 0`
     -
     - :math:`+1{,}41421;`, :math:`+1{,}61803;`
   * -
     -
     - 1
     - 0
     - 2
     -
     -
     - :math:`x^2 - 2 = 0`
     -
     - :math:`+3.`
   * -
     - 3
     - 2
     - 0
     - 0
     - 0
     -
     - —
     -
     -
   * -
     -
     - 1
     - 1
     - 0
     - 0
     -
     - —
     -
     -
   * -
     -
     - 1
     - 0
     - 1
     - 0
     -
     - —
     -
     -
   * -
     -
     - 1
     - 0
     - 0
     - 1
     -
     - —
     -
     -
   * -
     - 4
     - 1
     - 0
     - 0
     - 0
     - 0
     - —
     -
     -

*Wir ordnen nun die algebraischen Zahlen nach ihrer Höhe* :math:`N`
*und die zu einem einzelnen* :math:`N` *gehörigen Zahlen nach ihrer
Grösse;* dadurch erhalten wir sie sämtlich und jede an einer
bestimmten Stelle. Es ist dies in der letzten Columne der
vorstehenden Tabelle bereits geschehen. Damit ist die Abzählbarkeit
der algebraischen Zahlen evident.

3. Wir behaupten nun allgemein: *Nimmt man ein noch so kleines
Stück der Abscissenaxe, so giebt es darin allemal unendlich viele
Punkte, welche irgend einer vorgegebenen abzählbaren Zahlenmenge
nicht angehören.* Oder mit anderen Worten:

*Das Continuum der Zahlenwerte, welches durch ein beliebig kleines
Stück der Abscissenaxe dargestellt wird, hat eine grössere
Mächtigkeit als eine abzählbare Menge.*

Damit wird, wie man sieht, die Existenz transcendenter Zahlen
behauptet; man hat als abzählbare Menge nur den Inbegriff der
algebraischen Zahlen zu Grunde zu legen.

Zum Beweise des Satzes denken wir uns die Zahlen der abzählbaren
Menge in der verabredeten Reihenfolge tabellarisch als Decimalbrüche aufgeschrieben, also, wenn wir an dem Beispiel der
algebraischen Zahlen festhalten wollen:

.. math::

   \begin{array}{c|r}
   N & \omega \phantom{000} \\
   1 & 0{,}0000 \\
   2 & -1{,}0000 \\
     & +1{,}0000
   \end{array}
   \qquad\qquad
   \begin{array}{c|r}
   N & \omega \phantom{000} \\
   3 & -2{,}0000 \\
     & -0{,}5000 \\
     & +0{,}5000 \\
     & +2{,}0000
   \end{array}

etc.

Hierbei müssen wir einen eigentümlichen Mangel der Decimalbrüche
bemerken, dass nämlich jeder abbrechende unter ihnen sich auch so
schreiben lässt, dass er in eine unendliche Reihe von 9 ausläuft.
Z. B. ist

.. math::

   1 = 0{,}99\dots 9\dots

Um der dadurch bewirkten Unbestimmtheit zu entgehen, setzen wir
ein für alle Mal fest, dass wir unendliche Neuner-Reihen vermeiden
wollen.

Können wir jetzt einen Decimalbruch construieren, welcher in
unserer Tabelle nicht vorkommt und nicht in eine Neuner-Periode
ausläuft, so haben wir in ihm eine transcendente Zahl gewonnen.
Mittels einer überaus einfachen Vorschrift, die Georg Cantor
gegeben hat, gelingt es nun in der That, nicht nur eine, sondern
unendlich viele transcendente Zahlen zu finden, selbst wenn der
Bereich, in dem die Zahl liegen soll, sehr klein ist. Der Bereich
sei etwa dadurch fixiert, dass die ersten fünf Decimalstellen der
Zahl vorgegeben werden. Die Cantor’sche Vorschrift sagt dann: Man
nehme an Stelle der sechsten Decimalen eine von 9 und der sechsten
Decimale der *ersten algebraischen* Zahl verschiedene Zahl, an
Stelle der siebenten Decimale eine von 9 und der siebenten
Decimalen der *zweiten algebraischen* Zahl verschiedene Zahl,
u. s. f. Auf diese Weise erhalten wir einen Decimalbruch, der in
keine Neuner-Periode ausläuft und unmöglich in unserer Tabelle der
algebraischen Zahlen enthalten sein kann, w. z. b. w.

Zugleich sieht man, dass es (wenn dieser Ausdruck gestattet ist)
sehr viel mehr transcendente als algebraische Zahlen giebt. Denn
da man bei Vermeidung der 9 zur Bestimmung der nicht vorgegebenen
Decimalen jedesmal die Auswahl zwischen acht verschiedenen Zahlen
hat, so kann man sozusagen :math:`\infty^8` transcendente Zahlen
bilden, auch wenn der Bereich, in dem sie liegen sollen, ein
beliebig kleiner ist.
