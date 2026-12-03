:layout: book
:type: de
:language: de
:canonical_id: Ch. III
:breadcrumb_title: Ch. III
:order: 3
:folios: 0059, 0060, 0061, 0062, 0063, 0064, 0065
:page: 47–53
:tracks: English: index | German (1895): de | Summary: summary | Notes: notes

.. _fp-part_2-ch_03-de:
.. _fp-part2-ch_03-de:
.. _fp-part2-ch3-hermite-e-de:

III. Kapitel — Die Transcendenz der Zahl e
==========================================

.. rst-class:: german-source

III. Kapitel. Die Transcendenz der Zahl :math:`e`.
--------------------------------------------------

1. An die Spitze unserer Untersuchung stellen wir die bekannte
Reihe

.. math::

   e^x = 1 + \frac{x}{1!} + \frac{x^2}{2!} + \cdots,

welche für alle endlichen Werte von :math:`x` convergiert. Wir
betonen hier aber den Unterschied zwischen praktischer und
theoretischer Convergenz. Wäre z. B. :math:`x = 1000`, so ist
offenbar eine Berechnung von :math:`e^{1000}` auf Grund dieser
Reihe nicht ausführbar. Theoretisch convergiert dieselbe aber
doch; denn, wie man sieht, wächst vom 1000sten Glied an die
Facultät im Nenner rascher als die Potenz im Zähler. Gerade der
Umstand, dass :math:`\frac{x^s}{s!}` bei beliebigem endlichen
:math:`x` für :math:`\lim s = \infty` gleich 0 wird, wird für
unsern späteren Beweis von wesentlicher Bedeutung sein.

Unsere Behauptung ist nun folgende:

:math:`e` *ist keine algebraische Zahl*, d. h. eine Gleichung mit
ganzzahligen Coefficienten:

.. math::

   F(e) = C_0 + C_1 e + C_2 e^2 + \cdots + C_n e^n = 0

ist unmöglich. Die Coefficienten können hierbei als teilerfremd
gelten.

Wir bedienen uns der indirecten Beweismethode, indem wir zeigen,
dass wir bei Annahme obiger Gleichung auf einen Widerspruch
stossen. Und zwar wird sich der Widerspruch in folgender Weise
herausstellen. Wir multiplicieren die Gleichung :math:`F(e) = 0`
mit einer gewissen ganzen Zahl :math:`M`, so dass

.. math::

   MF(e) = MC_0 + MC_1 e + MC_2 e^2 + \cdots MC_n e^n = 0.

Es wird uns nun gelingen, dieses :math:`M` so zu wählen, dass

a\) jedes der Producte :math:`Me, Me^2, \dots` sich leicht in eine
ganze Zahl :math:`M_\kappa` und einen echten Bruch
:math:`\varepsilon_k` spalten lässt. Dadurch wird

.. math::

   \begin{aligned}
   Me &= M_1 + \varepsilon_1, \\
   Me^2 &= M_2 + \varepsilon_2, \\
   \vdots &\qquad \vdots \qquad\quad \vdots \\
   Me^n &= M_n + \varepsilon_n
   \end{aligned}

und unsere Gleichung

.. math::

   \left.
   \begin{aligned}
   MF(e) = MC_0 &+ M_1 C_1 + M_2 C_2 + \cdots + M_n C_n \\
                &+ C_1 \varepsilon_1 + C_2 \varepsilon_2 + \cdots + C_n \varepsilon_n
   \end{aligned}
   \right\} = 0.

b\) dass der ganzzahlige Bestandteil

.. math::

   MC_0 + M_1 C_1 + \cdots + M_n C_n

nicht gleich Null wird. Wir werden dies beweisen, indem wir uns
auf die Evidenz stützen: *Eine ganze Zahl verschwindet gewiss
nicht, wenn sie, durch eine Primzahl dividiert, einen von Null
verschiedenen Rest lässt.*

c\) dass der Ausdruck

.. math::

   C_1 \varepsilon_1 + C_2 \varepsilon_2 + \cdots + C_n \varepsilon_n

ein beliebig kleiner Bruch ist.

Dann kann aber die vorgegebene Gleichung unmöglich bestehen, da
eine Summe aus einer von Null verschiedenen ganzen Zahl und einem
ächten Bruche gewiss :math:`\gtrless 0` ist.

Der springende Punkt des Beweises lässt sich auch, obgleich nicht
ganz genau, so formulieren:

*Wir können die successiven Potenzen* :math:`e, e^2, \dots e^n`
*mit ausserordentlicher Annäherung ganzen Zahlen proportional
setzen, welche die angenommene Gleichung sicher nicht befriedigen.*

2. Zur Durchführung dieses Beweises führen wir ein Symbol
:math:`h^r` und ein gewisses Polynom :math:`\varphi(x)` ein. Unter
ersterem verstehen wir einfach :math:`r!`. So schreibt sich z. B.
die Reihe für :math:`e^x` unter Benutzung dieses Symbols:

.. math::

   e^x = 1 + \frac{x}{h} + \frac{x^2}{h^2} + \cdots.

Eine tiefere Bedeutung hat das Symbol nicht, es dient nur dazu,
Formeln, in welchen Potenzen und Facultäten neben einander
vorkommen, in knapper Form zu schreiben.

Wenn nun irgend ein *ausgerechnetes* Polynom

.. math::

   \varphi(x) = \sum_r c_r x^r

gegeben ist, so verstehen wir unter :math:`\varphi(h)` einfach

.. math::

   \varphi(h) = \sum_r c_r h^r = \sum_r c_r r!
              = c_1 \cdot 1! + c_2 \cdot 2! + \cdots + c_n \cdot n!.

Wenn dagegen ein *nicht ausgerechnetes* Polynom :math:`\varphi(x)` vorliegt und wir wollen :math:`h` für :math:`x` eintragen, so bedeutet :math:`\varphi(h)`, dass das Polynom zuerst nach Potenzen von :math:`h` zu ordnen und *dann* statt :math:`h^r` :math:`r!` einzutragen ist. So ist z. B.

.. math::

   \varphi(\varkappa + h) = \sum_r c_r (\varkappa + h)^r = \sum_r c_r' h^r = \sum_r c_r' r!,

wo die :math:`c` von :math:`\varkappa` abhängen.

Diese Regeln wenden wir auf folgendes merkwürdige Polynom an:

.. math::

   \varphi(x) = x^{p-1} \frac{[(1 - x)(2 - x) \dots (n - x)]^p}{(p - 1)!},

worin :math:`n` den Grad der für :math:`e` angenommenen algebraischen Gleichung und :math:`p` eine Primzahl bedeutet. :math:`p` nehmen wir grösser als :math:`n` und werden es später über alle Grenzen wachsen lassen. Insbesondere sei auch :math:`p > |C_0|`, eine beiläufige Festsetzung, von welcher wir später Gebrauch machen werden.

Um eine geometrische Anschauung von :math:`\varphi(x)` zu gewinnen, construieren wir die Curve

.. math::

   y = \varphi(x).

Sie schmiegt sich in den Punkten :math:`1, 2, \dots n` eng an die :math:`x`-Axe an und durchsetzt dieselbe hierbei, während im Punkte :math:`O` ein Anschmiegen ohne Durchsetzung stattfindet. Für Werthe von :math:`x` zwischen :math:`0` und :math:`n` liegt die Curve überall in nächster Nähe der :math:`x`-Axe. Für grössere Werthe von :math:`x` entfernt sie sich von der :math:`x`-Axe beliebig.

Von der Function :math:`\varphi(x)` wollen wir jetzt drei für unsern Beweis wichtige Eigenschaften feststellen.

a\) Ordnen wir :math:`\varphi(x)` nach Potenzen von :math:`x`, so dass

.. math::

   \varphi(x) = \sum_{r=p-1}^{r=np+p-1} c_r x^r = \frac{c' x^{p-1}}{(p - 1)!} + \frac{c'' x^p}{(p - 1)!} + \dots \pm \frac{x^{np+p-1}}{(p - 1)!},

so verschwindet bei gegebenem endlichen :math:`x` und wachsendem :math:`p` schliesslich nicht nur :math:`\varphi(x)`, sondern auch die Summe der absoluten Werte :math:`\sum_r |c_r x^r|`.

Für :math:`\varphi(x)` ist dies sofort klar, wenn wir auf die unentwickelte Form zurückgehen und berücksichtigen, dass mit wachsendem :math:`p` schliesslich die Potenz des Zählers gegen die Facultät des Nenners verschwindet. Für die Summe der absoluten Werte aber folgt das gleiche, wenn wir bemerken, dass wir dieselbe bekommen, wenn wir in die unentwickelte Form des :math:`\varphi(x)` für :math:`(-x)` überall :math:`(x)` eintragen.

b\) Für :math:`x` setzen wir nun im ausgerechneten Polynome :math:`h` und darauf statt :math:`h^r` seinen Wert :math:`r!`. *Die so entstandene Grösse* :math:`\varphi(h)` *ist dann eine ganze, nicht durch* :math:`p` *teilbare und deshalb von Null verschiedene Zahl.*

Die Reihenentwicklung von :math:`\varphi(h)` hat nämlich als niedrigsten Exponenten offenbar :math:`p - 1`, während der höchste :math:`np + p - 1` ist, so dass wir also haben:

.. math::

   \varphi(h) = \sum_{r=p-1}^{r=np+p-1} c_r h^r.

Die :math:`c_r` sind, abgesehen von dem überall auftretenden Nenner :math:`(p - 1)!`, ganze Zahlen. Dieser Nenner hebt sich aber überall fort, sobald wir :math:`h^r` als :math:`r!` deuten. Die niedrigste Facultät ist ja gerade :math:`(p - 1)!`. Alle Reihenglieder sind ferner durch :math:`p` teilbare ganze Zahlen bis auf das erste, welches lautet:

.. math::

   \frac{(1 \cdot 2 \cdot 3 \dots n)^p (p - 1)!}{(p - 1)!} = (n!)^p.

Dieses ist gewiss nicht durch :math:`p` teilbar, denn es war ja :math:`p > n` angenommen. Es ist also

.. math::

   \varphi(h) \equiv (n!)^p \ (\text{mod.}\ p),

demnach gewiss von Null verschieden.

Dieses :math:`\varphi(h)` ist übrigens jedenfalls eine sehr grosse Zahl. Einigermassen erhalten wir einen Massstab für seine Grösse, wenn wir das letzte Glied betrachten:

.. math::

   \frac{(np + p - 1)!}{(p - 1)!} = p(p + 1) \dots (np + p - 1).

c\) Wir untersuchen weiterhin :math:`\varphi(h + \varkappa)`, wo :math:`\varkappa` eine der Zahlen :math:`1, 2, \dots n` bedeute. Es ist

.. math::

   \varphi(h + \varkappa) = \sum_r c_r (h + \varkappa)^r = \sum_r c_r' h^r.

Die Einführung von :math:`r!` an Stelle von :math:`h^r` darf unserer Verabredung gemäss erst nach der Anordnung nach Potenzen von :math:`h` erfolgen.

Nach den Regeln des formalen Rechnens haben wir ferner:

.. math::

   \varphi(h + \varkappa) = (h + \varkappa)^{p-1} \frac{[(1 - \varkappa - h)(2 - \varkappa - h) \dots (n - \varkappa - h)]^p}{(p - 1)!}.

Einer der in der Klammer stehenden Factoren wird gleich :math:`-h`, also hat in unserer Reihenentwicklung :math:`h` als niedrigsten Exponenten :math:`p`, und es ist demnach

.. math::

   \varphi(h + \varkappa) = \sum_{r=p}^{r=np+p-1} c_r' h^r.

Die Coefficienten :math:`c_r'` sind wieder rationale Brüche mit dem Nenner :math:`(p - 1)!`. Dieser hebt sich indess, wie früher, überall fort, sowie wir :math:`r!` für :math:`h^r` einsetzen.

Diesmal sind aber *sämtliche* Reihenglieder durch :math:`p` teilbar, denn schon das erste lautet:

.. math::

   \frac{(-1)^{\varkappa p} \varkappa^{p-1} [(\varkappa - 1)!\,(n - \varkappa)!]^p\,p!}{(p - 1)!} = (-1)^{\varkappa p} \varkappa^{p-1} [(\varkappa - 1)!\,(n - \varkappa)!]^p\,p.

:math:`\varphi(h + \varkappa)` *ist also eine ganze durch* :math:`p` *teilbare Zahl.*

3\. Nach diesen Vorbereitungen wenden wir uns zu dem Beweise, dass die Gleichung

.. math::

   F(e) = C_0 + C_1 e + C_2 e^2 + \dots + C_n e^n = 0

unmöglich ist.

Als diejenige ganze Zahl :math:`M`, mit der wir (s. oben) diese Gleichung multiplicieren wollen, wählen wir eben :math:`\varphi(h)`, so dass

.. math::

   \varphi(h) F(e) = C_0 \varphi(h) + C_1 \varphi(h) e + C_2 \varphi(h) e^2 + \dots + C_n \varphi(h) e^n.

Es kommt dann darauf an, die Producte :math:`\varphi(h) e, \varphi(h) e^2, \dots` jedes für sich in eine ganze Zahl und einen Bruch zu spalten. Dies gelingt mit Hülfe der Reihe für :math:`e^x` sehr schön. Betrachten wir ein beliebiges Product :math:`e^\varkappa \varphi(h)` und entwickeln wir :math:`\varphi(h)`, so wird

.. math::

   e^\varkappa \varphi(h) = e^\varkappa \sum_r c_r h^r.

Ein beliebiges Glied dieser Summe hat dann, abgesehen von einer Constanten, die Form:

.. math::

   e^\varkappa h^r = h^r + \frac{h^r \varkappa}{1!} + \frac{h^r \varkappa^2}{2!} + \dots + \frac{h^r \varkappa^r}{r!} + \frac{h^r \varkappa^{r+1}}{(r + 1)!} + \dots.

Wenn wir an die Bedeutung :math:`h^r = r!` denken, so können wir diese Reihe so umformen:

.. math::

   \begin{aligned}
   e^\varkappa h^r = h^r &+ \frac{r h^{r-1} \varkappa}{1!} + \frac{r(r - 1) h^{r-2} \varkappa^2}{2!} + \dots + \frac{r h \varkappa^{r-1}}{1!} + \varkappa^r \\
   &+ \varkappa^r \left[ \frac{\varkappa}{(r + 1)} + \frac{\varkappa^2}{(r + 1)(r + 2)} + \dots \right].
   \end{aligned}

Hier steht in der ersten Zeile einfach das Binom :math:`(h + \varkappa)^r`. Was die zweite Zeile angeht, so vergleichen wir Glied für Glied der in der Klammer stehenden Reihe

.. math::

   0 + \frac{\varkappa}{(r + 1)} + \frac{\varkappa^2}{(r + 1)(r + 2)} + \dots

mit

.. math::

   e^\varkappa = 1 + \frac{\varkappa}{1!} + \frac{\varkappa^2}{1 \cdot 2} + \dots,

und sehen, dass jedes Glied der ersten Reihe kleiner als das entsprechende der zweiten ist. Der in der Klammer stehende Ausdruck ist folglich (da alle in Betracht kommenden Glieder positiv sind) kleiner als :math:`e^\varkappa`, und wir können setzen

.. math::

   e^\varkappa h^r = (h + \varkappa)^r + q_{r,\varkappa} \varkappa^r e^\varkappa,

wo unter :math:`q_{r,\varkappa}` ein echter Bruch verstanden wird. Dieselbe Spaltung denken wir uns mit jedem Gliede in :math:`e^\varkappa \sum_r c_r h^r` vollzogen. Bilden wir dann die Summe, so wird

.. math::

   e^\varkappa \sum_r c_r h^r = \sum_r c_r (h + \varkappa)^r + e^\varkappa \sum_r q_{r,\varkappa} c_r \varkappa^r.

Der erste Bestandteil rechts ist :math:`\varphi(h + \varkappa)`, also nach 2 c. eine ganze durch :math:`p` teilbare Zahl. Da ferner :math:`\varphi(\varkappa) = \sum_r |c_r \varkappa^r|` nach 2 a. ein Bruch ist, welcher mit wachsendem :math:`p` beliebig klein gemacht werden kann, so gilt dies in noch höherem Masse für :math:`\sum_r q_{r,\varkappa} c_r \varkappa^r` und auch, da :math:`e^\varkappa` eine endliche Grösse hat, für :math:`e^\varkappa \sum_r q_{r,\varkappa} c_r \varkappa^r`.

Mit dieser Spaltung

.. math::

   e^\varkappa \varphi(h) = \varphi(h + \varkappa) + e^\varkappa \sum_r q_{r,\varkappa} c_r \varkappa^r

haben wir genau das erreicht, was wir wollten. Setzen wir

.. math::

   e^\varkappa \sum_r q_{r,\varkappa} c_r \varkappa^r = \varepsilon_\varkappa,

so wird die für :math:`e` angenommene Gleichung:

.. math::

   \left.
   \begin{aligned}
   C_0 \varphi(h) &+ C_1 \varphi(h + 1) + C_2 \varphi(h + 2) + \dots + C_n \varphi(h + n) \\
                  &+ C_1 \varepsilon_1 \qquad\; + C_2 \varepsilon_2 \qquad\; + \dots + C_n \varepsilon_n
   \end{aligned}
   \right\} = 0.

In dieser Gleichung liegt ein Widerspruch. In der That: Da die Coefficienten :math:`C` endlich und in endlicher Zahl vorhanden sind, ist auch :math:`\sum C_\varkappa \varepsilon_\varkappa` ein Bruch, welcher, wenn nur :math:`p` gross genug gewählt wird, beliebig klein gemacht werden kann. Die erste Reihe aber ist eine Summe von lauter ganzen Zahlen, welche alle bis auf die erste :math:`C_0 \varphi(h)` durch :math:`p` teilbar sind. Denn nach 2 b. ist :math:`\varphi(h)` nicht durch :math:`p` teilbar, und :math:`|C_0|` ist, wie früher festgesetzt wurde, kleiner als :math:`p`. Fassen wir die Reihe in eine ganze Zahl :math:`G` zusammen, so ist

.. math::

   G \equiv C_0 \varphi(h) \gtrless 0 \ (\text{mod.}\ p).

Eine ganze Zahl aber, welche durch eine Primzahl dividiert einen Rest lässt, kann unmöglich verschwinden, wie wir schon oben bemerkten.

Andrerseits kann :math:`G` aber auch nicht durch den echten Bruch :math:`\sum C_\varkappa \varepsilon_\varkappa` aufgehoben werden. Es ist also

.. math::

   \varphi(h)\,F(e) \gtrless 0.

Demnach kann, da :math:`\varphi(h)` endlich ist,

.. math::

   F(e) = C_0 + C_1 e + C_2 e^2 + \dots + C_n e^n

nicht gleich Null sein. Damit ist die Transcendenz von :math:`e` oder, wie wir sagen wollen, der *Hermite’sche Satz* bewiesen.
