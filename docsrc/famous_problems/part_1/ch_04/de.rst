:layout: book
:type: de
:language: de
:canonical_id: Ch. IV
:breadcrumb_title: Ch. IV
:order: 4
:folios: 0031, 0032, 0033, 0034, 0035, 0036, 0037, 0038, 0039, 0040, 0041, 0042, 0043, 0044
:page: 19–32
:tracks: English: index | German (1895): de | Summary: summary | Notes: notes

.. _fp-part_1-ch_04-de:
.. _fp-part1-ch_04-de:
.. _fp-part1-ch4-heptadecagon-de:

IV. Kapitel — Die Construction des regulären 17-Ecks
====================================================

.. rst-class:: german-source

IV. Kapitel. Die Construction des regulären 17-Ecks.
----------------------------------------------------

1. Nachdem wir somit eingesehen haben, dass nur für die oben angegebenen Gauss’schen Primzahlen die Kreisteilung durch Zirkel und Lineal möglich sein kann, wird es von Interesse sein, zu erfahren, dass sich und wie sich im Einzelnen die Construction wirklich ausführen lässt. So soll es denn Aufgabe dieses Kapitels sein, in elementarer Weise die Methode auseinanderzulegen, nach der sich speciell das reguläre Siebzehneck in den Kreis einzeichnen lässt.

Da wohl bislang aus rein geometrischen Erwägungen noch keine Constructionsmethode gefunden ist, so werden wir zu diesem Zwecke denselben Weg einschlagen müssen, auf dem sich unsere allgemeinen Betrachtungen bewegten. Danach haben wir zunächst die algebraische Seite der Aufgabe ins Auge zu fassen, d. h. die Wurzeln der in Betracht kommenden Gleichung 16ten Grades:

.. math::

   x^{16} + x^{15} + \cdots + x^2 + x + 1 = 0

zu untersuchen und dann den aus ihr resultierenden Quadratwurzelausdruck geometrisch zu construieren.

Nun ist bekanntlich die transcendente Form der Wurzeln:

.. math::

   \varepsilon_\kappa = \cos\frac{2\kappa\pi}{17} + i\sin\frac{2\kappa\pi}{17} \quad (\kappa = 1, 2, \dots 16),

und wenn wir

.. math::

   \varepsilon_1 = \cos\frac{2\pi}{17} + i\sin\frac{2\pi}{17}

setzen, so ist

.. math::

   \varepsilon_\kappa = \varepsilon_1^\kappa.

.. picture:: 0032.g1.svg
   :alt: Fig. 3. Das reguläre 17-Eck im Einheitskreis mit den Einheitswurzeln 1 und ε₁ bis ε₁₆.
   :caption: Fig. 3.

Geometrisch stellen sich diese Wurzeln in der complexen Ebene als die von :g:`1 <0032.g1:P0>` verschiedenen Ecken des regulären 17-Ecks dar, welches in den Einheitskreis, wie nebenstehend, eingezeichnet ist. Dabei ist es an sich willkürlich, dass wir die Wurzel :g:`ε_1 <0032.g1:e1>` bevorzugt haben; aber wenn wir uns die Aufgabe stellen, die verschiedenen :math:`\varepsilon` zu construieren, ist es zur Präcisierung der Frage notwendig, genau zu sagen, mit welchem :math:`\varepsilon` wir beginnen wollen, also ein :math:`\varepsilon`, z. B. :g:`ε_1 <0032.g1:e1>` auszuzeichnen. Haben wir erst speciell :g:`ε_1 <0032.g1:e1>` gefunden, so ergeben sich die zu den andern :math:`\varepsilon_\kappa` gehörigen Winkel einfach als das :math:`\kappa`-fache des zu :g:`ε_1 <0032.g1:e1>` gehörigen, wodurch auch die :math:`\varepsilon_\kappa` selbst bestimmt sind.

Der Grundgedanke der Lösung geht davon aus, *dass man die 16 Wurzeln in bestimmter Weise in einen Cyklus ordnen kann, und zwar dadurch, dass man eine Primitivwurzel für den Zahlenmodul 17 heranzieht.*

Wie wir bereits früher erwähnten, heisst eine Zahl :math:`a` Primitivwurzel zum Modul 17, wenn die Congruenz

.. math::

   a^s \equiv + 1 \quad (\text{mod. } 17)

als kleinste Lösung :math:`s = 17 - 1 = 16` hat. Die Zahl 3 hat nun in Bezug auf mod. 17 diese Eigenschaft. Denn es ist:

.. math::

   \left.
   \begin{aligned}
   3^1 &\equiv 3 & 3^5 &\equiv 5 & 3^9 &\equiv 14 & 3^{13} &\equiv 12 \\
   3^2 &\equiv 9 & 3^6 &\equiv 15 & 3^{10} &\equiv 8 & 3^{14} &\equiv 2 \\
   3^3 &\equiv 10 & 3^7 &\equiv 11 & 3^{11} &\equiv 7 & 3^{15} &\equiv 6 \\
   3^4 &\equiv 13 & 3^8 &\equiv 16 & 3^{12} &\equiv 4 & 3^{16} &\equiv 1
   \end{aligned}
   \right\} \text{ mod. } 17.

Ordnen wir jetzt die Wurzeln :math:`\varepsilon_k` so, dass ihre Exponenten dieselbe Reihenfolge wie die obigen Reste bilden, so erhalten wir:

.. math::

   \varepsilon^3, \varepsilon^9, \varepsilon^{10}, \varepsilon^{13}, \varepsilon^5, \varepsilon^{15}, \varepsilon^{11}, \varepsilon^{16}, \varepsilon^{14}, \varepsilon^8, \varepsilon^7, \varepsilon^4, \varepsilon^{12}, \varepsilon^2, \varepsilon^6, \varepsilon^1.

*Darin ist jede Wurzel die dritte Potenz der ihr vorangehenden.* Dies lässt sich leicht verificieren; z. B. ist

.. math::

   \varepsilon^{16} = (\varepsilon^{11})^3 = \varepsilon^{33} = \varepsilon^{17} \cdot \varepsilon^{16} = \varepsilon^{16}.

Die Gauss’sche Methode besteht nun darin, den angegebenen Cyklus in 8-, 4-, 2- und eingliedrige „Perioden“ zu zerlegen, entsprechend den Factoren, in welche sich die Zahl 16 zerlegen lässt. Wir werden das sogleich noch genauer ausführen. Des Näheren versteht Gauss unter „Periode“ die *Summe* der in einer solchen Unterabteilung stehenden Wurzeln. Die so verstandenen Perioden lassen sich dann der Reihe nach durch quadratische Gleichungen berechnen.

Das hiermit geschilderte Verfahren bei der Teilung in 17 Teile ist übrigens nur ein specieller Fall davon, wie man im Allgemeinen bei der :math:`p`-Teilung vorgeht. Auch hier werden die :math:`p - 1` Wurzeln vermittelst einer Primitivwurzel des Moduls :math:`p` cyklisch geordnet, und aus ihnen dann Perioden gebildet, welche sich durch Hülfsgleichungen bestimmen. Der Grad der letzteren hängt dabei von den Primfactoren der Zahl :math:`p - 1` ab, man braucht also nicht grade wie oben Gleichungen 2ten Grades zu erhalten.

Der Fall eines allgemeinen :math:`p` ist ausführlich,
ausser natürlich von Gauss selbst in den Disquisitiones,
beispielsweise von Bachmann in seiner Schrift:
„Die Lehre von der Kreisteilung“ (Leipzig, 1872),
behandelt worden.

3. Um aus unsern 16 Wurzeln die ersten 8-gliedrigen Perioden
zu bilden, beginnen wir bei dem Exponenten 9, gehen immer um
zwei Schritte vorwärts und addieren die so erhaltenen Glieder.
Lassen wir der Einfachheit halber überall die Basis :math:`\varepsilon` weg,
so wird die erste 8-gliedrige Periode:

.. math::

   9 + 13 + 15 + 16 + 8 + 4 + 2 + 1 = \eta_0.

Die zweite ist dann:

.. math::

   3 + 10 + 5 + 11 + 14 + 7 + 12 + 6 = \eta_1.

Diese Perioden zerlegen wir nach demselben Princip und gewinnen
aus :math:`\eta_0` die viergliedrigen Perioden :math:`\eta_0'` und :math:`\eta_1'`
und aus :math:`\eta_1` die entsprechenden :math:`(\eta_0')` und :math:`(\eta_1')`, also:

.. math::

   \begin{aligned}
   13 + 16 + 4 + 1 &= \eta_0', \\
   9 + 15 + 8 + 2 &= \eta_1', \\
   3 + 5 + 14 + 12 &= (\eta_0'),
   \end{aligned}

und

.. math::

   10 + 11 + 7 + 6 = (\eta_1').

Dasselbe Schema liefert uns die zwei- und eingliedrigen Perioden als:

.. math::

   \begin{aligned}
   16 + 1 &= \eta_0'', \\
   13 + 4 &= \eta_1'' \quad \text{u. s. f.}
   \end{aligned}

und

.. math::

   \begin{aligned}
   \eta_0''' &= 1, \\
   \eta_1''' &= 16 \quad \text{u. s. f.}
   \end{aligned}

*Diese Perioden können nun successive durch Quadratwurzeln
berechnet werden*, wie wir sofort zeigen werden. Vorab eine
kleine Hülfsbetrachtung.

4. Da, wie die Figur 3 zeigt, die Wurzeln 1 und 16, 2 und 15
etc. conjugiert imaginär sind, so dürfen wir setzen

.. math::

   \begin{aligned}
   16 + 1 &= 2\cos\frac{2\pi}{17} = C_1, \\
   15 + 2 &= 2\cos\frac{4\pi}{17} = C_2 \quad \text{u. s. f.,}
   \end{aligned}

wo die :math:`C_\kappa` reell sind. Die Perioden, welche wir
sofort zu berechnen haben werden, nehmen dadurch folgende
Gestalt an:

.. math::

   \begin{aligned}
   \eta_0 &= C_1 + C_2 + C_4 + C_8, \\
   \eta_1 &= C_3 + C_5 + C_6 + C_7, \\
   \eta_0' &= C_4 + C_1, & (\eta_0') &= C_3 + C_5, \\
   \eta_1' &= C_8 + C_2, & (\eta_1') &= C_6 + C_7.
   \end{aligned}

Diese Perioden sind demnach alle reelle Zahlen.

.. picture:: 0034.g1.svg
   :alt: Fig. 4. Halbkreis des Einheitskreises in 17 gleiche Teile geteilt mit Sehnen von O nach S₁ bis S₁₇.
   :caption: Fig. 4.

5. Um nun auf eine bestimmte Einheitswurzel z. B. :math:`\varepsilon_1`
hinauszukommen, ist es nötig, einen vorläufigen Ueberblick
über die gegenseitigen Grössenverhältnisse der Perioden zu
gewinnen. Zu diesem Zwecke bedienen wir uns des folgenden
Kunstgriffes. Wir teilen die Hälfte des Einheitskreises in 17
gleiche Teile und bezeichnen der Reihe nach die Entfernungen
der Teilpunkte vom Punkte :g:`O <0034.g1:O>` mit
:g:`S_1 <0034.g1:/ O S1 />`, :g:`S_2 <0034.g1:/ O S2 />`, … :g:`S_{17} <0034.g1:/ O S17 />`,
welches letztere den Durchmesser des Einheitskreises bedeutet,
also gleich 2 ist. Dann folgt daraus, dass

.. math::

   S_\kappa = 2\sin\frac{2\kappa\pi}{34}.

Zwischen den :math:`C` und :math:`S` bestehen aber folgende Relationen:

.. math::

   \begin{aligned}
   C_1 &= S_{13}, & C_5 &= -S_3, \\
   C_2 &= S_9,    & C_6 &= -S_7, \\
   C_3 &= S_5,    & C_7 &= -S_{11}, \\
   C_4 &= S_1,    & C_8 &= -S_{15}.
   \end{aligned}

Man überzeugt sich hiervon leicht, denn es ist beispielsweise

.. math::

   C_1 = 2\cos\frac{2\pi}{17}
       = 2\cos\left(\frac{17\pi}{34} - \frac{13\pi}{34}\right)
       = 2\sin\frac{13\pi}{34} = S_{13},

oder

.. math::

   C_5 = 2\cos\frac{10\pi}{17}
       = 2\cos\left(\frac{17\pi}{34} + \frac{3\pi}{34}\right)
       = -2\sin\frac{3\pi}{34} = -S_3.

Die Grössenverhältnisse der :math:`S` können wir nun unmittelbar aus
der Figur ablesen, wobei wir sehen, dass deren Grössen mit ihren
Indices wachsen.

Bilden wir jetzt

.. math::

   \eta_0 - \eta_1 = S_{13} + S_9 + S_{11} + S_7 + S_3 + S_1 - S_{15} - S_5,

so ist sicher :math:`S_{13} + S_9 > S_{15}` und :math:`S_{11} > S_5`,
also ist

.. math::

   \eta_0 > \eta_1,

Analog erhalten wir

.. math::

   (\eta_0') - (\eta_1') = S_{11} + S_7 + S_5 - S_3,

was gewiss grösser als 0 ist, da schon :math:`S_5 > S_3`; daraus folgt

.. math::

   (\eta_0') > (\eta_1').

In ähnlicher Weise ist

.. math::

   \eta_0' - \eta_1' = S_{15} + S_{13} - S_9 + S_1,

wo :math:`S_{15}` und :math:`S_{13}` grösser als :math:`S_9` sind.
Demnach ist

.. math::

   \eta_0' > \eta_1'.

Endlich ist

.. math::

   \eta_0'' - \eta_1'' = C_1 - C_4 = S_{13} - S_1 > 0,

so dass auch

.. math::

   \eta_0'' > \eta_1''

ist. Alle diese Periodendifferenzen sind demnach reelle positive Zahlen.

Uebrigens gilt auch die Beziehung:

.. math::

   (\eta_0' - \eta_1')\bigl((\eta_0') - (\eta_1')\bigr) = 2(\eta_0 - \eta_1).

Führt man nämlich die Multiplication aus, so erhält man in vereinfachter
Bezeichnung:

.. math::

   \begin{aligned}
   &(13 + 16 + 4 + 1 - 9 - 15 - 8 - 2)(3 + 5 + 14 + 12 - 10 - 11 - 7 - 6) \\
   &\quad = \phantom{+} 16 + 1 + 10 + 8 - 6 - 7 - 3 - 2 \\
   &\quad\quad + 2 + 4 + 13 + 11 - 9 - 10 - 6 - 5 \\
   &\quad\quad + 7 + 9 + 1 + 16 - 14 - 15 - 11 - 10 \\
   &\quad\quad + 4 + 6 + 15 + 13 - 11 - 12 - 8 - 7 \\
   &\quad\quad - 12 - 14 - 6 - 4 + 2 + 3 + 16 + 15 \\
   &\quad\quad - 1 - 3 - 12 - 10 + 8 + 9 + 5 + 4 \\
   &\quad\quad - 11 - 13 - 5 - 3 + 1 + 2 + 15 + 14 \\
   &\quad\quad - 5 - 7 - 16 - 14 + 12 + 13 + 9 + 8 \\
   &\quad = 2(16 + 1 + 8 + 2 + 4 + 13 + 15 + 9 \\
   &\quad\quad\quad - 10 - 6 - 7 - 3 - 11 - 5 - 14 - 12) \\
   &\quad = 2(\eta_0 - \eta_1).
   \end{aligned}

Sind also zwei der obigen Periodendifferenzen positiv, so ist es auch
die dritte, was mit unserer directen Angabe stimmt.

6. Um nun die quadratischen Gleichungen, denen die Perioden genügen,
aufzustellen, berechnen wir die symmetrische Functionen der Perioden.

Da :math:`\eta_0 + \eta_1` gleich der Summe der 16 Wurzeln ist, ist
offenbar

.. math::

   \eta_0 + \eta_1 = -1.

Um :math:`\eta_0 \cdot \eta_1` zu berechnen, bilden wir uns ganz
dasselbe Multiplicationsschema wie in 5., nur dass alle Wurzeln positiv
zu nehmen sind. Dann sieht man, dass im ausmultiplicierten Producte
jede Wurzel viermal vorkommt. Es ist demnach

.. math::

   \eta_0 \cdot \eta_1 = -4.

Daraus erhalten wir die quadratische Gleichung

.. math::

   \eta^2 + \eta - 4 = 0

mit den Wurzeln

.. math::

   \eta_0 = \frac{-1 + \sqrt{17}}{2}, \qquad \eta_1 = \frac{-1 - \sqrt{17}}{2}.

Wir haben darin bereits über das Vorzeichen der Quadratwurzel
entschieden, da nach unserer Zwischenbetrachtung :math:`\eta_0 > \eta_1`
sein muss.

Der zweite Schritt ist die Berechnung von :math:`\eta_0'` und
:math:`\eta_1'`. Wir haben

.. math::

   \eta_0' + \eta_1' = \eta_0

und finden, wenn wir, wie oben,

.. math::

   \eta_0' \cdot \eta_1' = (13 + 4 + 16 + 1)(8 + 9 + 15 + 2)

ausmultipliciren, dieses Product gleich der Summe aller Wurzeln,
folglich

.. math::

   \eta_0' \cdot \eta_1' = -1.

Das giebt die zweite quadratische Gleichung:

.. math::

   {\eta'}^2 - \eta_0 \eta' - 1 = 0

mit den Lösungen

.. math::

   \eta_0' = \frac{\eta_0 + \sqrt{\eta_0^2 + 4}}{2}, \qquad
   \eta_1' = \frac{\eta_0 - \sqrt{\eta_0^2 + 4}}{2}.

Ganz analog ist

.. math::

   (\eta_0') + (\eta_1') = \eta_1

und

.. math::

   (\eta_0') \cdot (\eta_1') = -1.

Also haben wir als dritte Gleichung:

.. math::

   (\eta')^2 - \eta_1 (\eta') - 1 = 0,

woraus folgt:

.. math::

   (\eta_0') = \frac{\eta_1 + \sqrt{\eta_1^2 + 4}}{2}, \qquad
   (\eta_1') = \frac{\eta_1 - \sqrt{\eta_1^2 + 4}}{2}.

Zur Aufstellung der vierten Gleichung berechnen wir endlich

.. math::

   \eta_0'' + \eta_1'' = \eta_0'

und

.. math::

   \eta_0'' \cdot \eta_1'' = (16 + 1)(13 + 4) = 12 + 3 + 14 + 5 = (\eta_0').

Die Gleichung lautet somit:

.. math::

   {\eta''}^2 - \eta_0' \cdot \eta'' + (\eta_0') = 0

und hat die Wurzeln:

.. math::

   \eta_0'' = \frac{\eta_0' + \sqrt{{\eta_0'}^2 - 4(\eta_0')}}{2}, \qquad
   \eta_1'' = \frac{\eta_0' - \sqrt{{\eta_0'}^2 - 4(\eta_0')}}{2}.

Auf diese Weise haben wir :math:`\eta_0'' = C_1` wirklich durch eine
Reihenfolge von Quadratwurzeln berechnet.

Wollen wir darauf :math:`\eta_0''` in eine Normalform bringen, so ist
zu berücksichtigen, dass von den vier aufgestellten
Quadratwurzelausdrücken der eine durch die übrigen rational darstellbar
ist.

Benutzen wir nämlich die früher aufgestellte Gleichung

.. math::

   (\eta_0' - \eta_1')\bigl((\eta_0') - (\eta_1')\bigr) = (\eta_0 - \eta_1),

so finden wir, dass

.. math::

   \sqrt{\eta_0^2 + 4} \cdot \sqrt{\eta_1^2 + 4} = 2\sqrt{17}

sein muss. :math:`\sqrt{\eta_1^2 + 4}` lässt sich also durch die beiden
vorangegangenen Quadratwurzeln rational ausdrücken.

Setzen wir für die :math:`\eta` der Reihe nach die numerischen
Werte ein, so erhalten wir daraufhin:

.. math::

   \begin{aligned}
   \eta_0 &= \frac{-1 + \sqrt{17}}{2}, \\
   \eta_0' &= \frac{-1 + \sqrt{17} + \sqrt{34 - 2\sqrt{17}}}{4}, \\
   (\eta_0)' &= \frac{-1 - \sqrt{17} + \sqrt{34 + 2\sqrt{17}}}{4}, \\
   \eta_0'' &= \frac{-1 + \sqrt{17} + \sqrt{34 - 2\sqrt{17}}}{8} \\
   &\quad + \frac{\sqrt{68 + 12\sqrt{17} - 16\sqrt{34 + 2\sqrt{17}} - 2(1 - \sqrt{17})\sqrt{34 - 2\sqrt{17}}}}{8}.
   \end{aligned}

Damit sind wir mit der algebraischen Theorie vollkommen fertig,
und da es, wie bereits früher bemerkt, wohl bis jetzt keine nur
aus geometrischen Erwägungen hervorgegangene Construction des
17-Ecks giebt, so wird es sich jetzt nur mehr um die geometrische
Uebersetzung der einzelnen algebraischen Schritte handeln.

7. Es sei gestattet, hier einen geschichtlichen Excurs über
geometrische Constructionen mit Zirkel und Lineal einzuschalten.

*In der Geometrie der Alten wird Zirkel und Lineal immer
nebeneinander gebraucht*, und die Kunst besteht nur darin, die
einzelnen Stücke der Figur so gegen einander zu legen, dass man
nicht Unnötiges zu zeichnen braucht. Ob die einzelnen Schritte
mit dem Zirkel oder mit dem Lineal gemacht werden, ist dabei
nicht unterschieden.

Dem gegenüber hat im Jahre 1797 der Italiener Mascheroni den
erfolgreichen Versuch gemacht, in seiner „geometria del compasso“
(Geometrie des Zirkels) alle Constructionen nur mit diesem
Instrumente allein auszuführen, wobei er behauptet, die
Constructionen mit dem Zirkel seien praktisch genauer, als die
mit dem Lineal ausgeführten. Er schreibt, wie er ausdrücklich
betont, für den Mechaniker, also mit einem durchaus praktischen
Zweck vor Augen. Das Originalwerk Mascheroni’s ist schwer zu
lesen, und es ist dankenswert, dass es einen kleinen deutschen
Auszug giebt von Hutt, die Mascheroni’schen Constructionen.
(1880, Halle.)

Bald darauf haben die Franzosen, besonders die Schüler Carnot’s,
des Verfassers der „géométrie de position“, umgekehrt ihr
Augenmerk darauf gerichtet, möglichst viel durch gerade Linien
zu construieren. (Vergl. auch Lambert, Freie Perspective, 1774.)

Man wird hier die Frage aufwerfen und sie sehr rasch algebraisch
beantworten: Wann lässt sich ein algebraisches Problem mit dem
Lineal allein ohne Hülfe des Zirkels construieren? Die Antwort
wird von jenen Autoren vielleicht nicht so explicite gegeben.
Wir werden sagen:

*Mit dem Lineal allein können wir alle algebraischen Ausdrücke
construieren, deren algebraische Form rational ist.*

In ähnlichem Sinne veröffentlichte Brianchon im Jahre 1818 ein
Schriftchen: „Les applications de la théorie des transversales“,
worin er zeigt, wie man sich in vielen Fällen mit dem Lineal
allein behelfen kann. Auch er legt Nachdruck auf die praktische
Verwertung seiner Methoden, die hauptsächlich für die
Vermessungsarbeiten im Felde berechnet sind.

Poncelet war es, der in seinem „traité des propriétés
projectives“ zuerst den Gedanken ausgesprochen hat (Bd. I,
Nr. 351–357), dass man nur *einen einzigen festen Kreis* zu den
geraden Linien der Ebene hinzunehmen muss, um alle
Quadratwurzelausdrücke zu construieren. Der Mittelpunkt des
festen Kreises muss übrigens hierbei mit gegeben sein.

Dieser Gedanke ist von Steiner 1833 in einem berühmten
Schriftchen ausgeführt, das den Titel trägt: „Die geometrischen
Constructionen, ausgeführt mittels der geraden Linie und eines
festen Kreises, als Lehrgegenstand für höhere Unterrichtsanstalten
und zum Selbstunterricht“.

8. Was nun die geometrische Construction des 17-Ecks angeht, so
nehmen wir Anschluss an eine Arbeit von v. Staudt in Crelle 24
(1842), die später von Schröter in Crelle 75 (1872) noch etwas
umgesetzt ist. Die Construction des 17-Ecks ist hierin nach den
Vorschriften von Poncelet und Steiner ausgeführt, indem neben
dem Lineal nur *ein fester Kreis* benutzt wird\ [#f0039-1]_.

Zunächst soll gezeigt werden, *wie man mit Hülfe eines festen
Kreises und des Lineals jede quadratische Gleichung lösen kann.*

Wir ziehen (s. Fig. I der beigegebenen Tafel) an den Endpunkten
des Durchmessers des festen Einheitskreises zwei Tangenten und
wählen die untere zur :math:`x`-Axe und den senkrecht darauf
stehenden Durchmesser zur :math:`y`-Axe. Dann ist die Gleichung
des Kreises

.. math::

   x^2 + y(y - 2) = 0.

Es sei nun irgend eine quadratische Gleichung mit reellen Wurzeln
:math:`x_1` und :math:`x_2` gegeben. Sie laute:

.. math::

   x^2 - px + q = 0.

Die Aufgabe sei die, die beiden Wurzeln :math:`x_1` und :math:`x_2`
auf der :math:`x`-Axe zu construieren. Dazu verfährt man
folgendermassen:

Man trägt auf der oberen Tangente von :math:`A` aus nach rechts das
Stück :math:`\frac{4}{p}` und auf der :math:`x`-Axe von :math:`O`
aus das Stück :math:`\frac{q}{p}` ab. Verbindet man dann die
Endpunkte dieser beiden Strecken durch die Gerade 3 und projiciert
man die Durchschnittspunkte dieser Geraden mit dem Kreise von
:math:`A` aus durch die Strahlen 1 und 2 auf die :math:`x`-Axe, so
schneiden diese beiden auf der letzteren die gesuchten Stücke
:math:`x_1` und :math:`x_2` ab.

Beweis: Wir wollen die Abschnitte auf der :math:`x`-Axe bereits
:math:`x_1` und :math:`x_2` nennen, dann lautet die Gleichung

.. math::

   \text{der Linie } 1\colon \quad 2x + x_1(y - 2) = 0

und die

.. math::

   \text{der Linie } 2\colon \quad 2x + x_2(y - 2) = 0.

Multiplicieren wir die linken Seiten der beiden Gleichungen mit
einander, so folgt

.. math::

   x^2 + \frac{x_1 + x_2}{2}\, x(y - 2) + \frac{x_1 x_2}{4}(y - 2)^2 = 0

als Gleichung des von 1 und 2 gebildeten Linienpaares. Zieht man
hiervon die Kreisgleichung ab, so ergiebt sich:

.. math::

   \frac{x_1 + x_2}{2}\, x(y - 2) + \frac{x_1 x_2}{4}(y - 2)^2 - y(y - 2) = 0.

Das ist jedenfalls die Gleichung eines Kegelschnitts, der durch die
vier Schnittpunkte der Linien 1 und 2 mit dem Kreise hindurchgeht.
Von dieser Gleichung können wir aber die Tangente

.. math::

   y - 2 = 0

abtrennen, so dass nur übrig bleibt:

.. math::

   \frac{x_1 + x_2}{2}\, x + \frac{x_1 x_2}{4}(y - 2) - y = 0.

Das ist also die Gleichung der geraden Linie 3. Setzen wir jetzt
:math:`x_1 + x_2 = p` und :math:`x_1 x_2 = q`, so erhalten wir:

.. math::

   \frac{p}{2}\, x + \frac{q}{4}(y - 2) - y = 0,

und *die Transversale* 3 *schneidet demnach von der Linie* :math:`y = 2`
*das Stück* :math:`\frac{4}{p}` *und von der Linie* :math:`y = 0` *das
Stück* :math:`\frac{q}{p}` *ab.* Damit ist die Richtigkeit der
Construction erwiesen.

9. Nach der in 8. gegebenen Vorschrift wollen wir jetzt das
Siebzehneck zu construieren suchen. Wir haben zu diesem Zweck
folgende vier quadratische Gleichungen zu lösen:

.. math::

   \begin{array}{rccccccc}
   \eta^2 - \eta + 4 = 0, & \text{mit} & \text{den} & \text{Wurzeln} & \eta_0 & \text{und} & \eta_1, & \text{wo } \eta_0 > \eta_1, \\
   {\eta'}^2 - \eta_0 \eta' - 1 = 0, & \text{„} & \text{„} & \text{„} & \eta_0' & \text{„} & \eta_1', & \text{„}\;\; \eta_0' > \eta_1', \\
   (\eta')^2 - \eta_1 (\eta') - 1 = 0, & \text{„} & \text{„} & \text{„} & (\eta_0') & \text{„} & (\eta_1'), & \text{„}\;\; (\eta_0') > (\eta_1'), \\
   {\eta''}^2 - \eta_0' \eta'' + (\eta_0') = 0, & \text{„} & \text{„} & \text{„} & \eta_0'' & \text{„} & \eta_1'', & \text{„}\;\; \eta_0'' > \eta_1''.
   \end{array}

Diese werden uns :math:`\eta_0'' = 2\cos\frac{2\pi}{17}` liefern,
woraus die Seite des 17-Ecks leicht zu finden ist. Uebrigens sehen
wir aus den Gleichungen, dass wir, um :math:`\eta_0''` zu bekommen,
nur folgende Wurzeln brauchen:

.. math::

   \eta_0, \eta_1, \eta_0', (\eta_0').

Zur Construction sind ersichtlich auf der oberen Tangente
:math:`y = 2` und auf der :math:`x`-Axe der Reihe nach als
Abschnitte abzutragen:

.. math::

   \begin{aligned}
   \text{oben: } & -4, & +\frac{4}{\eta_0}, & +\frac{4}{\eta_1}, & +\frac{4}{\eta_0'}, \\
   \text{unten: } & +4, & -\frac{1}{\eta_0}, & -\frac{1}{\eta_1}, & +\frac{(\eta_0')}{\eta_0'}.
   \end{aligned}

Diese ganze Angelegenheit lässt sich folgendermassen erledigen:

Die Gerade, welche den Punkt :g:`+4 <0041.g1:Pp4>` auf der
:math:`x`-Axe mit dem Punkte :g:`-4 <0041.g1:Pm4>` auf der Tangente
:math:`y = 2` verbindet, schneidet den Kreis in zwei Punkten, deren
Projection vom Punkte :math:`x = 0, y = 2` aus, dem *oberen Scheitel*
des Kreises, die beiden Wurzeln :g:`η_0 <0041.g1:E0>` und
:g:`η_1 <0041.g1:E1>`

.. picture:: 0041.g1.svg
   :alt: Fig. 5. Construction von η₀, η₁ und 4/η₀ am festen Einheitskreis mittels Transversale von −4 nach +4 sowie den Geraden 1 und 2.
   :caption: Fig. 5.

der ersten quadratischen Gleichung als Abschnitte auf der
:math:`x`-Axe giebt.

Um die zweite Gleichung zu lösen, müssen wir oben
:math:`+\frac{4}{\eta_0}` und unten :math:`-\frac{1}{\eta_0}`
abtragen.

Um den ersteren Punkt zu finden, verbinden wir :g:`η_0 <0041.g1:E0>`
auf der :math:`x`-Axe mit dem oberen Scheitel und ziehen vom unteren
Scheitel durch den Schnittpunkt dieser Geraden mit dem Kreise eine
weitere Gerade. Diese schneidet auf der oberen Tangente
:math:`\frac{4}{\eta_0}` ab. Es lässt sich dies leicht analytisch
beweisen.

Die Gleichung der Geraden :g:`1 <0041.g1:/ T E0 />` (s. Fig. 5)

.. math::

   2x + \eta_0 y = 2\eta_0

und die des Kreises

.. math::

   x^2 + y(y - 2) = 0

geben als die Coordinaten ihres Durchschnittspunktes:

.. math::

   x_1 = \frac{4\eta_0}{\eta_0^2 + 4}, \qquad
   y_1 = \frac{2\eta_0^2}{\eta_0^2 + 4}.

Dann wird die Gleichung der Geraden :g:`2 <0041.g1:/ O F0 />`:

.. math::

   y = \frac{\eta_0}{2}\, x.

Ihr Durchschnittspunkt mit :math:`y = 2` ist folglich

.. math::

   x_2 = \frac{4}{\eta_0}.

Noch einfacher gelangen wir mit einigen elementar-projectiven
Betrachtungen zu demselben Ziel. Durch unsere Construction haben
wir offenbar jedem Punkte :math:`x` der unteren Punktreihe einen
und nur einen Punkt :math:`x'` der oberen zugeordnet, so zwar,
dass dem Punkte :math:`x = \infty` der Punkt :math:`x' = 0`
entspricht und umgekehrt. Da bei einer solchen Zuordnung ein
linearer Zusammenhang bestehen muss, so wird die Abscisse
:math:`x'` des oberen Punktes die Gleichung erfüllen:

.. math::

   x' = \frac{\text{const.}}{x}.

Setzen wir :math:`x = 2`, so muss auch, wie aus der Figur
hervorgeht, :math:`x' = 2` sein; es ist also
:math:`\text{const.} = 4`.

Zur Bestimmung von :math:`-\frac{1}{\eta_0}` auf der :math:`x`-Axe
verbinden wir den Punkt :math:`-4` auf der oberen mit dem Punkte
:math:`+1` auf der unteren Tangente. Den hierdurch auf dem
verticalen Durchmesser bestimmten Punkt verbinden wir mit dem
Punkte :math:`\frac{4}{\eta_0}` oben. Diese Gerade schneidet auf
der :math:`x`-Axe das Stück :math:`-\frac{1}{\eta_0}` ab. Denn die
Gerade 1

.. math::

   5y + 2x = 2

und der verticale Durchmesser schneiden sich im Punkte
:math:`x_1 = 0`, :math:`y_1 = \frac{2}{5}`; folglich ist die
Gleichung der Geraden 2

.. math::

   5y - 2\eta_0 x = 2,

und ihr Schnittpunkt mit der unteren Tangente hat die Abscisse
:math:`-\frac{1}{\eta_0}`.

Die Projection der Schnittpunkte der Geraden :g:`2 <0043.g1:/ F0 M0 />`
mit dem Kreise vom oberen Scheitel aus giebt auf der :math:`x`-Axe
die beiden Wurzeln der zweiten quadratischen Gleichung, von denen wir
aber,

.. picture:: 0043.g1.svg
   :alt: Fig. 6. Construction von −1/η₀ und η₀' am festen Einheitskreis mittels der Geraden 1 (von −4 nach +1) und 2 (von 4/η₀ nach −1/η₀).
   :caption: Fig. 6.

wie wir sahen, nur die grössere :g:`η_0' <0043.g1:E0p>` gebrauchen.
Diese entspricht, wie die Figur 6 zeigt, der Projection des oberen
Schnittpunktes unserer Transversalen mit dem Kreise.

Ganz analog erhalten wir die Wurzeln der dritten Gleichung zweiten
Grades. Wir projicieren vom unteren Scheitel aus den
Durchschnittspunkt des Kreises mit der Geraden, welche auf der
:math:`x`-Axe die Wurzel :math:`+\eta_1` gab, auf die obere Tangente.
Das giebt sogleich das Stück :math:`+\frac{4}{\eta_1}`, vermöge der
soeben dargelegten Zuordnung. Verbinden wir alsdann diesen Punkt mit
dem Durchschnittspunkt der durch :g:`-4 <0043.g2:Pm4>` oben und
:g:`+1 <0043.g2:Pp1>` unten gelegten Geraden mit dem verticalen
Durchmesser, so schneiden wir damit auf der :math:`x`-Axe, wie
verlangt, das Stück :math:`-\frac{1}{\eta_1}` ab.

.. picture:: 0043.g2.svg
   :alt: Fig. 7. Construction von 4/η₁, −1/η₁ und (η₀') am festen Einheitskreis.
   :caption: Fig. 7.

Projicieren wir noch denjenigen Durchschnittspunkt dieser
Transversalen mit dem Kreise, welcher im positiven Quadranten liegt,
vom oberen Scheitel aus auf die :math:`x`-Axe, so haben wir bereits
die für uns wichtige Wurzel :g:`(η_0') <0043.g2:PE0p>` der dritten
quadratischen Gleichung construiert.

Wir haben schliesslich noch die Wurzel :math:`\eta_0''` der vierten
quadratischen Gleichung zu suchen und hierzu oben
:math:`\frac{4}{\eta_0'}` und unten :math:`\frac{(\eta_0')}{\eta_0'}`
abzutragen. Die erste Aufgabe erledigen wir in der bekannten Weise,
indem wir den Schnittpunkt des Kreises mit der geraden Linie, welche den oberen Scheitel mit :math:`+\eta_0'` unten
verbindet, vom unteren Scheitel aus auf die obere Tangente
projicieren, wodurch wir dort :math:`\frac{4}{\eta_0'}` erhalten.
Um das andere Stück abzutragen, verbinden wir den Punkt
:g:`+4 <0044.g1:Pp4>` oben mit :g:`(η_0') <0044.g1:PE0p>` unten
und danach den so auf dem verlängerten verticalen Durchmesser
bestimmten Punkt mit :math:`\frac{4}{\eta_0'}`.

.. picture:: 0044.g1.svg
   :alt: Fig. 8. Construction von (η₀')/η₀' und η₀'' am festen Einheitskreis mittels der Linien 1 und 2.
   :caption: Fig. 8.

Diese Linie schneidet auf der :math:`x`-Axe gerade das gewünschte
Stück :math:`\frac{(\eta_0')}{\eta_0'}` ab. Denn die Linie
:g:`1 <0044.g1:/ Pp4 V />` (s. Fig.) hat die Gleichung

.. math::

   \bigl((\eta_0') - 4\bigr) y + 2x = 2(\eta_0').

Sie schneidet auf dem verticalen Durchmesser
:math:`\frac{2(\eta_0')}{(\eta_0') - 4}` ab. Die Gleichung der
Linie :g:`2 <0044.g1:/ F0p V />` ist demnach

.. math::

   2\eta_0' x + \bigl((\eta_0') - 4\bigr) y = 2(\eta_0'),

und ihr Durchschnittspunkt mit der :math:`x`-Axe hat die Abscisse
:math:`\frac{(\eta_0')}{\eta_0'}`.

Projicieren wir noch den oberen Durchschnittspunkt der Geraden
:g:`2 <0044.g1:/ F0p V />` mit dem Kreise auf die :math:`x`-Axe
vom oberen Scheitel aus, so erhalten wir
:math:`\eta_0'' = 2\cos\frac{2\pi}{17}`. Will man den einfachen
Cosinus selber haben, so zeichnet man zweckmässig einen
horizontalen Durchmesser, auf dem dann unser letzter
Projectionsstrahl direct :math:`\cos\frac{2\pi}{17}` abschneidet.
Eine in diesem Punkte errichtete Senkrechte giebt sofort die erste
und sechzehnte Ecke des regulären 17-Ecks.

Die Periode :math:`\eta_0''` war willkürlich gewählt, man könnte
statt ihrer jede andere zweigliedrige Periode bestimmen und würde
dann der Reihe nach die übrigen 7 in Frage kommenden Cosinus
finden. Eine ausgeführte Construction des 17-Ecks bietet Fig. II
der beigefügten Tafel.

----

.. [#f0039-1] Eine Construction des 17-Ecks nach Mascheroni nur
   mit dem Zirkel ist noch nicht versucht, obgleich sie
   jedenfalls möglich ist.
