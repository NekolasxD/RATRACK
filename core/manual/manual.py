from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
C=Canvas('core/RATRACK.pdf',pagesize=(595,842),invariant=True)
C.setTitle('RATRACK   /   Core und Tür 16 HE   /   Montage')
C.setAuthor('RATRACK')
ink='#162F40';red='#DB431D';teal='#00797F';grey='#526978';ice='#EDF3F5';white='#FFFFFF'
B='Helvetica-Bold';R='Helvetica';page=0
def rect(x,y,w,h,col):
 C.setFillColor(HexColor(col));C.rect(x,842-y-h,w,h,stroke=0,fill=1)
def txt(x,y,s,size=11,font=R,col=ink,align=0):
 C.setFont(font,size);C.setFillColor(HexColor(col));[C.drawString,C.drawCentredString,C.drawRightString][align](x,842-y,s)
def wrap(x,y,w,s,size=11,font=R,col=ink):
 for l in simpleSplit(s,font,size,w):
  txt(x,y,l,size,font,col);y+=size*1.36
 return y
def pic(n,x,y,w,h):
 C.drawImage(('core/manual/door/' if Path('core/manual/door/'+str(n)+'.png').exists() else 'renders.tmp/')+str(n)+'.png',x,842-y-h,w,h,preserveAspectRatio=True,anchor='c')
def line(x,y,a,b,col=grey,t=1):
 C.setStrokeColor(HexColor(col));C.setLineWidth(t);C.line(x,842-y,a,842-b)
def dot(x,y,r,col):
 C.setFillColor(HexColor(col));C.circle(x,842-y,r,fill=1,stroke=0)
def start(section,title,sub):
 global page
 page+=1;C.bookmarkPage(str(page));C.addOutlineEntry(title,str(page))
 rect(0,0,595,6,red);txt(34,36,'R A T R A C K',12,B);txt(561,36,section.upper(),10,B,teal,2)
 line(34,49,561,49,ice,2)
 txt(34,88,title,25,B)
 assert wrap(35,111,522,sub,11,R,grey)<150
def finish(note):
 rect(34,736,527,54,ice);rect(34,736,4,54,teal)
 assert wrap(48,756,502,note,10.6,B)<800,note
 txt(34,819,'F03.5  +  F04.2    /    16 HE     +     2020     /     PROTOTYP',9,B,grey)
 txt(561,819,'%02d'%page,12,B,red,2);C.showPage()
def rows(y,data,widths,dy=35):
 for i,rr in enumerate(data):
  rect(34,y,527,dy,ink if not i else ice if i%2 else '#F9FAFA')
  x=44
  for s,w in zip(rr,widths):
   sz=10.4 if i else 9.5
   assert C.stringWidth(s,B,sz)<w-4,s
   txt(x,y+dy/2+3.5,s,sz,B if not i or x==44 else R,white if not i else ink);x+=w
  y+=dy
def arrow(x,y,a,b):
 import math
 ang=math.atan2(b-y,a-x)
 line(x,y,a,b,red,2)
 for t in (ang-.50,ang+.50):line(a,b,a-8*math.cos(t),b-8*math.sin(t),red,2)
def instructions(items,steps,top=476):
 line(34,top,561,top,ink,1.3);txt(34,top+21,'FÜR DIESEN SCHRITT',9,B,teal);txt(231,top+21,'MONTAGE',9,B,teal)
 y=top+43
 for item in items:
  count,s=item.split('|');txt(34,y,count,11,B,red);y=wrap(72,y,143,s,10.6,B)+7
 assert y<752,items
 y=top+44
 for i,s in enumerate(steps):
  dot(239,y-4,8,ink);txt(239,y-1,str(i+1),9,B,white,1)
  y=wrap(256,y,302,s,11.3)+10
 assert y<755,(y,steps)
def step(title,sub,img,items,steps,note,detail=None):
 start(('Tür   /   %02d'%(page-22) if page>=23 else 'Core   /   %02d'%(page-10)),title,sub)
 if detail:
  pic(img,25,142,315,314);pic(detail[0],342,173,210,210)
  txt(447,410,detail[1],9,B,teal,1)
 else:pic(img,35,139,525,323)
 if img=='inner':
  txt(52,252,'VORN',9,B,red);arrow(85,250,134,229)
  txt(483,330,'HINTEN',9,B,red);arrow(478,327,437,348)
 if img=='H':
  txt(185,202,'467 mm',10,B,teal,1);line(132,209,238,209,teal)
 if img=='side':
  txt(145,318,'VORN',9,B,red);arrow(139,315,120,315)
 instructions(items.split(';'),steps);finish(note)
page=1
rect(0,0,595,160,ink);rect(34,26,32,6,red)
txt(34,92,'RATRACK',59,B,white);txt(37,130,'MONTAGEANLEITUNG    /    CORE + TÜR    /    16 HE',15,B,white)
pic('open',22,166,551,518)
rect(34,696,527,2,ink)
for x,t,s in [(35,'CORE','F03.5'),(181,'RAHMEN','2020   /   Nut 5'),(371,'TÜR   /   F04.2','530 × 760 mm')]:
 txt(x,720,t,9,B,teal);txt(x,747,s,16,B)
txt(35,789,'PROTOTYP    /    Keine bestätigte Traglast. Vor Betrieb mit Auszügen gegen Kippen sichern.',10,B,red)
txt(35,815,'DE     /     Alle Maße in mm     /     Darstellungen nicht maßstäblich',10,R,grey)
C.showPage()

start('Werkstatt   /   01','Zuschnitt für Core und Tür','2020 I-Typ, Nut 5, vier offene Nuten. Bestelle die angegebenen Fertiglängen. Beim eigenen Zuschnitt kommen Sägefugen und Besäumung zum Materialbedarf hinzu.')
rows(151,[('SATZ','STÜCK','LÄNGE','BAUTEIL','LEHRE','M5'),('Core','4','630','Längsträger','A bis D','ohne'),('Core','4','720','Schienenpfosten','M','beide'),('Core','4','720','Eckpfosten','-','beide'),('Core','8','490','Querträger','-','beide'),('Core','2','447','Mittelstreben','-','beide'),('Tür','2','760','Seitenprofile','T','ohne'),('Tür','2','490','Querträger','-','beide')],[71,66,74,151,82,83],36)
for x,n,v in [(35,'CORE   /   22 TEILE','13,094 m'),(215,'TÜR   /   4 TEILE','2,500 m'),(394,'GESAMT   /   26 TEILE','15,594 m')]:
 txt(x,476,n,10,B,teal);txt(x,507,v,21,B)
line(35,530,560,530,ink)
for j,(a,b) in enumerate([('Sortieren','Zehn 490er ablängen. Zwei davon für die Tür zurücklegen. Die vier Türprofile sind im Entwurf schwarz eloxiert.'),('Gewinde','„Beide“ bedeutet je ein M5 × 0,8 in beide Stirnseiten. Je 16 mm nutzbare Gewindetiefe vorsehen. Kernloch am Muster prüfen.'),('Kontrolle','40 Stirngewinde und 40 Werkzeugzugänge Ø4 für 40 Blind Joints mit M5 × 16. Davon entfallen jeweils vier auf die Tür.')]):
 txt(35,560+j*57,a,12,B);wrap(145,560+j*57,408,b,11)
finish('Vor dem Zusammenbau  /  Zusätzlich zu den 92 M4-Nutensteinen des Core brauchst du 14 für die Tür. Sechs davon kommen schon beim Einbau der Eckpfosten in den Core.')
start('Werkstatt   /   02','Sechs Bohrhilfen, drei Profillängen','Je ein Exemplar A, B, C, D, M und T drucken. Die Führung hat Ø4,2 für den Ø4-Bohrer. Die Bohrungen dienen dem Innensechskant. In diese Löcher kommt kein Gewinde.')
pic('jig',30,141,256,146);pic('M',296,144,122,137);pic('T',436,144,118,137)
for x,l in [(156,'A bis D   /   630'),(358,'M   /   720'),(495,'T   /   760')]:txt(x,304,l,11,B,teal,1)
rows(326,[('HILFE','KENNUNG','BEZUG','ABSTAND','RICHTUNG'),('A','1 Kerbe','vorn','10 und 80','oben > unten'),('B','2 Kerben','vorn','10 und 105','seitlich'),('C','3 Kerben','hinten','10 und 83','oben > unten'),('D','4 Kerben','hinten','10 und 108','seitlich'),('M','Sichtschlitz','Mitte','360 ab Ende','vorn > hinten'),('T','5 Kerben','beide Enden','je 10','seitlich')],[62,102,108,119,136],35)
txt(35,610,'Bohrungen je Profil',14,B)
for j,t in enumerate(['4 × 630   /   Je acht Zugänge. An beiden Enden kreuzen sich zwei Bohrungen bei 10 mm.','4 × 720   /   Nur Schienenpfosten mittig durchbohren. Eckpfosten bleiben seitlich intakt.','2 × 760   /   Je zwei Zugänge auf derselben Seitenfläche. Türfront bleibt unversehrt.']):
 txt(35,639+j*26,t,10.6)
finish('Erst am Reststück testen. Profil und Lehre festspannen, Schutzbrille tragen und rechtwinklig durch beide Profilwände bohren. Alle Maße in mm. Keine Vorlage zum Aufkleben.')
def fixture(y,n,title,desc,points):
 rect(34,y,28,25,ink);txt(48,y+17,n,13,B,white,1)
 txt(74,y+17,title,13,B)
 pic('fit'+n,57,y+35,480,200)
 if n=='M':
  txt(223,y+57,'360 mm',10,B,teal,1)
  line(223,y+62,281,y+92,teal,1)
  line(281,y+92,289,y+110,'#FFC928',2)
 for x,h in points:
  x+=57;h+=y+35
  dx,dy=(0,-46) if n in 'AC' else (-15 if n in 'CD' else 15,33)
  for col,w in [(white,5),(ink,2)]:
   line(x+dx,h+dy,x,h,col,w)
   for k in [-1,1]:line(x,h,x+dx*.22+k*dy*.10,h+dy*.22-k*dx*.10,col,w)
  dot(x,h,2,white)
 assert wrap(36,y+254,520,desc,11)<y+290
for no,end,a,b in [('03','Vorderende','A','B'),('04','Hinterende','C','D')]:
 front=a=='A'
 start('Werkstatt   /   '+no,'630er  /  Lehren am '+end,'Vorn ist im Bild links, hinten rechts. Die geschlossene orange Stirnwand ist der Anschlag. Die Pfeile zeigen, wo du den Bohrer senkrecht zur jeweiligen Fläche ansetzt.')
 fixture(142,a,'Von oben bohren   /   '+('1 Kerbe' if front else '3 Kerben'),
 'Setze die offene U-Seite von oben auf das Profil. Schiebe den Anschlag bündig ans '+end+'. Spanne die Lehre fest und bohre bei 10 und '+('80' if front else '83')+' mm ab diesem Ende.',[(86,88),(258,58)] if front else [(394,88),(215,56)])
 line(34,430,561,430,ice,2)
 fixture(441,b,'Seitlich bohren   /   '+('2 Kerben' if front else '4 Kerben'),
 'Nimm '+a+' ab. Setze '+b+' an der Außenflanke an. Der Anschlag bleibt am '+end+'. Bohre quer durch das Profil bei 10 und '+('105' if front else '108')+' mm ab diesem Ende.',[(100,158),(334,118)] if front else [(380,158),(139,116)])
 finish('Der Zugang bei 10 mm wird aus zwei Richtungen gebohrt. Prüfe vor dem Bohren, ob der Anschlag plan anliegt und die Lehre an beiden Seiten über das Profil greift.')
start('Werkstatt   /   05','Mittig oder am Ende ansetzen','Die beiden Lehren führen den Bohrer seitlich ins liegende Profil. M sitzt frei auf der Markierung. T hat einen festen Anschlag an der Stirnseite.')
fixture(142,'M','Schienenpfosten   /   720 mm   /   Vorderseite','Zeichne bei 360 mm einen Strich um den Pfosten. Richte beide Sichtschlitze am Strich aus. Spanne M fest und bohre von der späteren Vorderseite zur Rückseite.',[(251,132)])
line(34,430,561,430,ice,2)
fixture(441,'T','Türprofil   /   760 mm   /   Außenseite','Lege T mit den fünf Kerben seitlich an. Drücke die Stirnwand ans Profilende und spanne T fest. Bohre bei 10 mm. Setze T am anderen Ende auf derselben Profilseite an.',[(173,146)])
finish('Bei T bleibt die Türfront frei. Markiere vor dem Umsetzen die Bohrseite über die ganze Länge. Die beiden Zugänge liegen bei 10 und 750 mm ab Unterkante.')
start('Core   /   Vorbereitung','Was du für den Rahmen brauchst','22 Aluminiumprofile mit vier offenen Nuten. Schnittflächen entgraten und gleich lange Teile paarweise vergleichen.')
rows(148,[('ANZAHL','LÄNGE','VERWENDUNG','BEARBEITUNG'),('4 ×','630','Längsträger','A, B, C und D'),('4 ×','720','Schienenpfosten','M + beidseitig M5'),('4 ×','720','Eckpfosten','nur beidseitig M5'),('8 ×','490','Querträger','beidseitig M5'),('2 ×','447','Mittelstreben','beidseitig M5')],[79,76,176,196])
pic(22,35,370,135,105);pic(58,284,370,135,105)
txt(39,498,'36 × Inside46',14,B);txt(288,498,'4 × Foot120',14,B)
wrap(39,519,221,'Breite Dreiecksrippe auf das Druckbett. Prüfe an einem Muster beide Schrauben und die Auflageflächen.')
wrap(288,519,260,'Schraubentaschen nach oben. Füße dicht drucken. Die Montagefläche muss eben sein.')
rect(34,595,527,103,ice)
txt(46,617,'Werkzeug',13,B)
wrap(46,639,494,'Messschieber, Winkel, Maßband, Stift, Zwingen, Bohrständer, Metallbohrer Ø4, Entgrater, Gewindebohrer M5 × 0,8 mit Windeisen, Schneidmittel, Schutzbrille und gerade Innensechskantschlüssel 2,5 und 3 mm.')
finish('Die 720er sofort in zwei Gruppen markieren. Nur die vier Schienenpfosten erhalten eine mittige Querbohrung.')
start('Core   /   Vorbereitung','Schrauben und Nutensteine','Lege die Teile in getrennte Schalen. Alle Schrauben haben einen niedrigen Linsenkopf mit Innensechskant nach ISO 7380-1.')
for j,(im,n,s) in enumerate([(244,'36 × M5 × 16','Profilverbindungen'),(62,'72 × M4 × 10','Innenwinkel'),(190,'8 × M4 × 12','Standfüße'),(194,'12 × M4 × 8','Rackschienen'),(63,'92 × M4','Nutenstein für Nut 5'),(198,'12 × DIN 125','Scheibe für M4'),(196,'12 × 0,20 mm','DIN 988, 5 × 10'),(197,'12 × 0,25 mm','DIN 988, 5 × 10')]):
 x=35+(j%3)*178;y=151+j//3*180
 pic(im,x+13,y,128,100);txt(x+79,y+120,n,12,B,ink,1);txt(x+79,y+139,s,10,R,grey,1)
pic('rails',397,505,135,111);txt(464,631,'4 × 16 HE',12,B,ink,1);txt(464,650,'R0863/2MM-16',10,R,grey,1)
finish('Die Passscheiben gleichen das gemessene Spaltmaß aus. 0,45 mm je Seite sind der Sollwert im CAD. Die tatsächliche Kombination kann abweichen.')
start('Bohren   /   01','Die Anschläge zuordnen','Jede Lehre liegt mit ihrer U-förmigen Öffnung auf dem Profil. Die Kerben am Rand kennzeichnen die Ausführung.')
pic('jig',40,139,515,291)
rows(441,[('LEHRE','KERBEN','ANSCHLAG','ACHSE','AB ANSCHLAG'),('A','1','vorn','Z','10 und 80'),('B','2','vorn','X','10 und 105'),('C','3','hinten','Z','10 und 83'),('D','4','hinten','X','10 und 108')],[79,84,119,76,169],31)
wrap(38,625,510,'A bis D jeweils einmal drucken. Schiebe den Anschlag bündig gegen die Stirnseite und mittle das Spiel im 20,4 mm breiten Kanal aus. Markiere durch die Führungen. Prüfe die Maße vor dem Bohren.',12)
finish('Die separate Lehre T mit fünf Kerben ist für die Tür. Du brauchst sie für den Core nicht. M kommt bei den Schienenpfosten zum Einsatz.')
start('Bohren   /   02','Vier Längsträger bohren','Alle Zahlen an den beiden Maßbildern gelten ab der markierten Vorderkante. Die Kerbenlehren C und D setzt du trotzdem hinten an.')
def drill(y,label,points):
 txt(35,y,label,13,B)
 x=44;w=500
 rect(x,y+45,w,25,ink);rect(x,y+54,w,7,grey)
 for i,t in enumerate(points):
  xx=x+w*t/630
  dot(xx,y+57.5,4,white);dot(xx,y+57.5,2.4,red)
  line(xx,y+52,xx,y+28,red)
  txt(xx,y+24,str(t),11,B,red,1)
 txt(44,y+88,'VORNE',9,B,teal);txt(544,y+88,'HINTEN',9,B,teal,2)
drill(173,'Z   /   Von oben nach unten     ·     A + C',[10,80,547,620])
drill(305,'X   /   Von außen nach innen     ·     B + D',[10,105,522,620])
instructions(['4 ×|630 mm','1 ×|A, B, C, D','Ø4|Metallbohrer'],['Kennzeichne vorn und oben. Bohre zuerst die Z-Achse. Die Bohrmitte liegt 10 mm von der Profilkante entfernt.','Drehe das Profil um 90° und bohre die X-Achse. An beiden Enden kreuzen sich die Zugänge bei 10 mm ab Stirnseite.','Alle acht Bohrungen je Profil gehen ganz durch. Leicht entgraten und Späne entfernen.'],438)
finish('Schutzbrille tragen. Werkstück und Lehre festspannen. Keine Handschuhe an rotierenden Werkzeugen. Späne nur bei Stillstand entfernen.')
start('Bohren   /   03','Pfosten und Gewinde vorbereiten','Lehre M hat zwei gegenüberliegende Sichtschlitze. Sie sitzt nur auf den vier Schienenpfosten.')
pic('M',36,145,240,175);pic('hidden',282,144,272,179)
txt(153,344,'MITTENLEHRE M',10,B,teal,1);txt(423,344,'M5 IN DEN PROFILKERN',10,B,teal,1)
rect(51,398,493,16,ink);dot(297.5,406,4,red)
for x,t in [(51,'0'),(297.5,'360'),(544,'720')]:line(x,391,x,419,red);txt(x,385,t,11,B,red,1)
instructions(['4 ×|Schienenpfosten','4 ×|Eckpfosten','8 ×|Querträger','2 ×|Mittelstreben'],['Auf jedes Schienenprofil bei 360 mm einen Strich über beide Seiten ziehen. Schlitze von M ausrichten. Von vorn nach hinten Ø4 durchbohren.','Prüfe am Reststück den Kern für M5. Schneide in beide Enden aller links genannten Profile M5 × 0,8. Ziel sind mindestens 16 mm nutzbares Gewinde.','Teste eine Verbindung. Dann die 36 M5-Schrauben nur lose eindrehen.'],451)
finish('Kontrolle vor der Montage  /  36 Durchgangsbohrungen und 36 Stirngewinde. Die vier Längsträger erhalten keine Gewinde.')
start('Montage   /   01','Die verdeckte Verbindung','Der Schraubenkopf läuft von der offenen Stirnseite her in die Nut. Der Innensechskant bleibt durch das Querloch erreichbar.')
pic('hidden',35,148,250,183);pic('joint',313,148,246,183)
txt(157,353,'1    VORMONTIEREN',10,B,teal,1);txt(431,353,'2    EINSCHIEBEN',10,B,teal,1)
rect(50,378,492,55,ice);rect(191,379,45,53,'#364F60');rect(191,399,45,12,white);rect(225,390,9,30,red);rect(234,401,50,8,red);rect(238,382,95,18,teal);rect(238,410,95,18,teal)
rect(93,403,132,4,ink);rect(91,389,4,18,ink)
txt(344,409,'3 mm durch den Ø4-Zugang',11,B)
instructions(['1 ×|M5 × 16 je Ende','1 ×|Schlüssel SW 3','2 ×|Profilrest für Probe'],['Lass unter dem Kopf etwas mehr Luft als die gemessene Nutlippendicke. Prüfe, ob der Kopf in die Nut passt.','Schiebe beide Teile von der offenen Nutseite zusammen. Der Schraubenkopf muss hinter beiden Lippen sitzen.','Halte die Stirnfläche bündig. Führe den geraden Schlüssel durch die gegenüberliegende Bohrung. Ziehe zunächst nur leicht an.'],459)
finish('Erst eine Ecke mit zwei rechtwinklig angeordneten Köpfen testen. Bei klemmendem Kopf oder schlechtem Werkzeugzugang die Profilserie prüfen.')
start('Montage   /   02','Nutensteine vor dem Schließen','Die Tabelle zählt pro einzelnem Profil. Am besten bereitest du alle Nutensteine in Gruppen vor und schiebst sie beim jeweiligen Montageschritt ein.')
rows(151,[('TEIL','JE PROFIL','NUT UND VERTEILUNG'),('4 × Längsträger','6','4 zur Rahmenmitte in Z, 2 in X'),('2 × untere Träger','+4','zusätzlich unten für je zwei Füße'),('4 × Schienenpfosten','7','4 zur Mittelstrebe, 3 zur Schiene'),('2 × Mittelstreben','4','je 2 oben und unten'),('2 × Eckpfosten vorn','2','zur Mitte der Seitenfläche'),('2 × Eckpfosten hinten','4','2 zur Seite, 2 zur Rückwandmitte'),('2 × Querträger vorn','2','zur Mitte der Tiefe'),('2 × Querträger hinten','4','2 nach vorn, 2 zur Rahmenmitte in Z'),('4 × Querträger innen','0','nur Blind Joints')],[154,82,291],34)
pic('l',34,508,208,169)
wrap(251,533,296,'Jeder Innenwinkel erhält je Schenkel eine M4 × 10 und einen M4-Nutenstein. Die Schraubenachsen liegen jeweils 35 mm vom Innenknick entfernt.',11.5)
wrap(251,634,290,'Erst beide Schrauben ansetzen. Dann abwechselnd anziehen, ohne den Kunststoff zu quetschen.',11.5)
finish('Reihenfolge in einer gemeinsamen Nut beachten. Ein bereits eingefädelter Schraubenkopf versperrt den Weg für weitere Nutensteine.')
step('Zwei H-Rahmen bauen','Die Mengen gelten zusammen für beide Seiten. Die Querbohrung jedes Schienenpfostens zeigt in Richtung der Mittelstrebe.','H','4 ×|720 mit Bohrung;2 ×|447;4 ×|M5 × 16, lose;8 ×|Inside46;16 ×|M4 × 10 + Stein',['Lege zwei Pfosten parallel. Schiebe in die zugewandten Nuten je zwei Steine für die unteren Winkel. Bereite die Nuten der Mittelstrebe vor.','Fädle die Köpfe der Mittelstrebe gleichzeitig ein. Schiebe die Strebe bis zur 360er Markierung. Setze darüber je zwei weitere Steine ein.','Ziehe über die Querbohrungen an. Setze oben und unten an beiden Enden je einen Winkel. Baue die zweite Seite spiegelbildlich.'],'Je H-Rahmen beträgt der Achsabstand 467 mm. Die drei Steine der Rackschiene gehören in die zum Geräteraum gerichtete Nut.',('mid','ZWEI WINKEL JE ENDE'))
step('Längsträger aufschieben','Seitenansicht von rechts. Vorn ist links. Achte auf die unterschiedliche Lage der Bohrungen an beiden Enden.','side','2 ×|H-Rahmen;4 ×|630;8 ×|M5 × 16, lose;8 ×|Inside46;16 ×|M4 × 10 + Stein',['Lege einen H-Rahmen flach. Richte beide 630er mit derselben Vorderkante aus. Die Bohrungen bei 80 und 547 zeigen zu den Pfosten.','Schiebe beide Träger parallel auf. Reihenfolge je Nut ab dem offenen Ende ist ein Stein, erster Kopf, zwei Steine, zweiter Kopf, Stein.','Justiere die Pfostenachsen auf 80 und 547. Setze an den vier Anschlüssen je einen Winkel zur Mitte hin. Wiederhole das spiegelbildlich.'],'Die äußeren Steine bleiben für die Eckpfosten. Die zwei unteren Längsträger brauchen zusätzlich vier Steine je Unterseite.')
step('Innere Querträger einsetzen','Stelle die Seitenteile parallel auf eine ebene Fläche. Sichere sie mit einer zweiten Person oder geeigneten Stützen gegen Umfallen.','inner','2 ×|Seitenteile;4 ×|490;8 ×|M5 × 16, lose',['Halte zwischen den Seitenrahmen 490 mm Abstand. Die Nuten für die Querträger zeigen zueinander.','Führe die ersten beiden Querträger von vorn ein. Schiebe die Köpfe gleichmäßig bis zu den Bohrungen bei 105 mm.','Führe die übrigen beiden von hinten ein. Ihre Achsen liegen 522 mm ab vorn. Über die seitlichen Zugänge locker fixieren.'],'Vor den äußeren Querträgern je einen Stein von jedem Ende in die inneren seitlichen Nuten legen. Sie werden für die waagerechten Winkel benötigt.')
step('Vier Eckpfosten einschieben','Verwende jetzt die vier 720er ohne Querbohrung. Die Stirngewinde sind bereits mit den M5-Schrauben bestückt.','posts','4 ×|720 ohne Querloch;8 ×|M5 × 16, lose;8 ×|Inside46;16 ×|M4 × 10 + Stein;6 ×|M4-Stein für Tür',['Je zwei Steine in die zur Seitenmitte gerichtete Nut einsetzen. Die hinteren Pfosten erhalten je zwei weitere für die Rückseite.','Schiebe jeden Eckpfosten mit beiden Köpfen gleichzeitig zwischen oberen und unteren Längsträger. Die Stirnseiten stehen bündig.','Richte auf 10 und 620 mm aus. Setze je einen senkrechten Winkel oben und unten an jedem Eckpfosten.'],'Vor dem Einschieben für die Tür sechs zusätzliche M4-Steine in die linke Außennut des vorderen linken Eckpfostens setzen. Diese gehören nicht zu den 92 Core-Steinen.')
step('Boden und Deckel schließen','Die letzten vier Querträger sitzen an den Außenkanten. Die waagerechten Winkel liegen innerhalb des Boden- und Deckenrahmens.','end','4 ×|490;8 ×|M5 × 16, lose;8 ×|Inside46;16 ×|M4 × 10 + Stein',['Lege zwei Steine pro Querträger für die waagerechten Winkel ein. Beide hinteren Profile brauchen je zwei weitere für die Rückseite.','Schiebe die Querträger auf die Achsen 10 und 620. Prüfe die Außenbreite von 530 mm vorn und hinten.','Verbinde die inneren Nuten der Quer- und Längsträger an jeder Ecke mit einem Winkel. Ziehe die Schrauben vorerst nur leicht an.'],'Boden und Deckel erhalten je vier waagerechte Winkel. Die beiden inneren Querträger jeder Ebene bleiben ohne Winkel.',('deck','DETAIL  /  BODENECKE'))
step('Rückseite ausrichten','Vier weitere Inside46 stabilisieren die hinteren Ecken. Die Detailansicht zeigt die Verbindung von innen.','rear','4 ×|Inside46;8 ×|M4 × 10 + Stein;1 ×|Winkel und Maßband',['Verbinde jeden hinteren Eckpfosten oben und unten mit dem benachbarten äußeren Querträger.','Miss die beiden Diagonalen jeder Rahmenfläche zwischen denselben Bezugspunkten. Richte den Rahmen aus, bis die Maße jeweils übereinstimmen.','Ziehe zuerst die Blind Joints, danach die Winkel schrittweise an. Beachte die Vorgaben der gewählten Hardware. Erneut nachmessen.'],'Winkelkontrolle  /  8 an den Mittelstreben + 8 an den Schienenpfosten + 8 an den Eckpfosten + 8 waagerecht + 4 hinten = 36.',('rearzoom','HINTEN LINKS  /  UNTEN'))
step('Füße unter den Lastpfad setzen','Ansicht von unten. Die Füße sitzen direkt unter den vier Schienenpfosten. Der Rahmen muss für diesen Schritt sicher abgestützt sein.','feet','4 ×|Foot120;8 ×|M4 × 12;8 ×|Nutenstein M4',['Richte die längliche Seite parallel zum unteren 630er aus. Die Schraubentaschen zeigen zum Boden.','Zentriere die Füße bei 80 und 547 mm ab Vorderkante. Die Schrauben liegen bei 62 und 98 bzw. 529 und 565 mm.','Ziehe beide Schrauben gleichmäßig an. Die Köpfe dürfen nicht herausstehen. Durch die mittlere Öffnung bleibt der Blind Joint erreichbar.'],'Rahmen aufstellen und prüfen, ob alle vier Füße vollflächig aufliegen. Kippeln vor dem Einbau der Schienen beheben.',('foot','SCHRAUBENTASCHEN UNTEN'))
step('Rackschienen positionieren','Die beiden Lochflächen vorne zeigen nach vorn, die hinteren nach hinten. Beide Paare haben ihre seitlichen Schenkel im Rackinneren.','rails','4 ×|Penn Elcom 16 HE;12 ×|M4 × 8 + Stein;12 ×|DIN 125 M4;12 ×|0,20 mm;12 ×|0,25 mm',['Miss ab der Unterkante des Aluminiumrahmens, ohne Füße. Die Schienen beginnen bei 22,8 mm.','Zähle die runden Seitenlöcher von unten. Nutze Nummer 2, 8 und 15. Die Achsen liegen auf 91,08 / 357,78 / 668,93 mm.','Schiebe die drei vorbereiteten Nutensteine pro Pfosten auf Höhe. Halte die erste Schiene mit einer Klemme. Der Scheibenaufbau folgt auf der nächsten Seite.'],'Die 48 quadratischen Geräteöffnungen je Schiene bleiben frei. Nur die runden Seitenlöcher dienen zur Befestigung am Profil.')
start('Montage   /   11','Den Schienenspalt ausgleichen','Explosionsansicht des linken vorderen Pfostens. Die Abstände sind zur besseren Sicht vergrößert. Die Schraube kommt von rechts aus dem Geräteraum.')
pic('stack',38,138,519,305)
for a,y,x,t in [(179,346,75,'Profil'),(226,305,144,'Stein'),(259,312,236,'Passscheiben'),(327,345,338,'Schiene'),(379,319,422,'DIN 125'),(437,324,508,'M4 × 8')]:
 line(a,y,x,437,teal,.85);dot(a,y,2,teal);txt(x,456,t,10,B,teal,1)
line(285,314,236,437,teal,.85);dot(285,314,2,teal)
arrow(502,303,466,303)
instructions(['1 ×|Schraube je Loch','1 ×|DIN 125 M4','2 ×|Passscheiben nach Maß','1 ×|Nutenstein'],['Stecke die normale Unterlegscheibe auf die M4-Schraube. Führe die Schraube durch die Seitenbohrung der Schiene.','Lege die gemessene Ausgleichsdicke zwischen Blech und Profil. Beginne mit 0,20 + 0,25 mm, wenn der Spalt 0,45 mm beträgt.','Drehe die Schraube in den Nutenstein und prüfe den Gewindeeingriff. Alle zwölf Stellen zunächst locker montieren.'],477)
finish('Die 0,45 mm sind ein CAD-Sollwert. Die Schiene darf sich beim Festziehen nicht verbiegen. Das Maß am tatsächlichen Schienenpaar prüfen.')
step('Core prüfen und abnehmen','Der Aufbau ist jetzt vollständig. Nutze eine echte 19-Zoll-Frontplatte oder eine passende Prüflehre, bevor du Geräte einsetzt.','done','16 HE|freie Einbauhöhe;465,1|Lochmitten quer;500|Tiefe der Ebenen;558|Breite mit Füßen;771|Höhe mit Füßen',['Kontrolliere den Lochabstand links/rechts oben, mittig und unten. Die Frontplatte muss spannungsfrei passen. Ziehe die Schienen danach fest.','Prüfe alle Verbindungen, Füße und Druckteile auf Spiel, Risse und Verformung. Die hinteren Winkel beginnen 610,5 mm ab vorn.','Lass die Kippsicherung und die zulässige Last vor dem Einsatz beurteilen. Dokumentiere Abweichungen für den nächsten Aufbau.'],'STOPP  /  Der Core hat keine integrierte Kippsicherung. Keine Geräte am ungesicherten Rack ausziehen. Eine Tragfähigkeit von 100 kg ist nicht nachgewiesen.')

start('Tür   /   01','Die Seitenprofile bohren','Lehre T erkennst du an fünf Kerben. Beide 760er stehen später durchgehend von unten bis oben. Die Bohrungen zeigen nach links und rechts.')
pic('T',42,141,200,155);pic('drill',320,137,205,172)
txt(145,318,'T   /   ENDANSCHLAG',10,B,teal,1);txt(421,318,'SEITLICHER ZUGANG',10,B,teal,1)
rect(46,386,503,24,ink);rect(46,394,503,7,grey)
for x,t,k in [(53,'10',83),(542,'750',512)]:
 dot(x,398,4,white);dot(x,398,2,red);line(x,391,k,365,red);txt(k,359,t,11,B,red,1)
txt(46,431,'0   /   UNTEN',9,B,teal);txt(549,431,'760   /   OBEN',9,B,teal,2)
instructions(['2 ×|760 mm','1 ×|Lehre T','1 ×|Bohrer Ø4','2 ×|490 mm','1 ×|Gewindebohrer M5'],['Markiere an jedem langen Profil die äußere Seitenfläche. Schiebe T bis zum Anschlag auf das untere Ende. Spanne beides fest.','Bohre mittig in der Nut durch beide Wände. Setze T am anderen Ende auf dieselbe Fläche. Wiederhole das am zweiten Profil und entgrate alle vier Zugänge.','Schneide nur an den zwei kurzen Profilen beidseitig M5 × 0,8 in den Kern. Prüfe 16 mm nutzbare Tiefe.'])
finish('Probe  /  Der gerade SW3-Schlüssel muss von der Seite bis zum Schraubenkopf des Querträgers reichen. Die Vorderseite bleibt für Scharniere und Griff frei.')
step('Türrahmen zusammenstecken','Vorderansicht. Die beiden 490er liegen zwischen den langen Seitenprofilen. Orange markiert die Querträger.','frame','2 ×|760 mit Bohrungen;2 ×|490 mit Gewinde;4 ×|M5 × 16 ISO 7380-1;8 ×|M4-Stein Nut 5;1 ×|SW3',['Lege beide 760er mit der Front nach oben aus. Schiebe links sechs und rechts zwei Steine in die nach oben offene Frontnut.','Drehe die M5 lose in die vier Stirngewinde. Fädle die Köpfe von oben und unten in die einander zugewandten Nuten der 760er ein.','Stelle beide Querträger außen bündig. Miss beide Diagonalen und ziehe die Schrauben durch die seitlichen Zugänge über Kreuz fest.'],'Außen 530 × 760 mm   /   Innen 490 × 720 mm. Beide Außendiagonalen sollen gleich lang sein und jeweils etwa 926,6 mm messen.')
step('Türflügel und Griff befestigen','Alle Höhen beziehen sich auf die Unterkante der Tür. Miss bis zur Schraubenmitte. Die Druckteile werden direkt in der vorderen Nut befestigt.','leaf','3 ×|Leaf;1 ×|Grip;8 ×|M4-Schraube;8 ×|Stein im Rahmen',['Setze links je zwei Steine auf 101 und 113, 381 und 393 sowie 661 und 673 mm. Die Scharnierrollen ragen über den linken Rand hinaus.','Schraube die drei Leaf-Teile lose an. Prüfe, ob beide Steine je Paar bei 12 mm Lochabstand nebeneinander passen.','Setze den Griff rechts auf 320 und 440 mm. Wähle die Schraubenlängen am Muster so, dass die Steine greifen und die Spitzen den Nutgrund nicht berühren.'],'Die Ø4,5-Löcher sitzen im Druckteil. Keine zusätzlichen Profilbohrungen setzen. Die M4-Längen für Griff und Scharnier sind noch nicht am realen Aufbau bestätigt.',('handle','GRIFF   /   120 mm LOCHABSTAND'))
step('Tür zur Probe einhängen','Die festen Hälften sitzen außen links am vorderen Eckpfosten. Bezug ist die Unterkante des Core ohne Füße. Die Tür zunächst ohne Scheibe anpassen.','gasket','3 ×|Fixed;6 ×|M4-Schraube;6 ×|Stein im Eckpfosten;3 ×|Bolzen Ø5 × 54;3 ×|Bolzensicherung',['Befestige Fixed an den vorbereiteten Steinen. Schraubenmitten ab Core-Unterkante bei 76 und 88, 356 und 368 sowie 636 und 648 mm.','Stütze die Tür unten bündig zum Core ab. Richte alle Rollen auf einer Achse aus. Leaf sitzt jeweils 1 mm oberhalb von Fixed.','Stecke die Bolzen probeweise durch die Rollen. Prüfe den Schwenkweg und nimm den Flügel zum Verkleben wieder ab.'],'Bolzensicherung und Schraubenlängen sind offen. Die Tür bis zur gesicherten Montage abstützen. Die orange Dichtung im Bild folgt später.',('hinge','BOLZEN   /   VON OBEN'))
step('Scheibe von hinten aufkleben','Rückansicht. Die transparente Scheibe liegt auf der Rückseite des Türrahmens. Die orange markierten Streifen zeigen die Klebeflächen.','glass','1 ×|Polycarbonat 512 × 742 × 3;2 ×|Klebeband 10 × 1, Länge 738;2 ×|Klebeband 10 × 1, Länge 490',['Lege den Rahmen mit der Front nach unten auf Abstandsklötze. Entlaste Griff und Scharniere. Lege die Scheibe trocken auf und markiere rundum 9 mm Rand.','Reinige nach Vorgabe des Klebebandherstellers. Klebe die Streifen innen bündig an die lichte Öffnung. Die langen Streifen beginnen 11 mm über der Unterkante.','Richte die Scheibe an den Markierungen aus. Ziehe die Schutzstreifen ab und drücke die Scheibe gleichmäßig an. Beachte die vorgeschriebene Wartezeit.'],'Nur ein für Polycarbonat und eloxiertes Aluminium geeignetes, ausreichend tragfähiges Klebesystem verwenden. Die Scheibe erhält keine Bohrungen.')
step('Dichtung und Verschluss prüfen','Die Dichtung sitzt auf dem Core. Rechts liegen die Gegenbleche an der Rückseite der Tür. Die Magnetmaße beschreiben den vorgesehenen Bauraum.','gasket','1 ×|Schaumband 4 × 1, ca. 2,47 m;4 ×|Magnetplatz 8 × 24 × 3,75;4 ×|Gegenblech 8 × 24 × 1',['Klebe das Band als Rechteck mit Außenmaß 501 × 731 mm auf die Front. Halte ringsum 14,5 mm Abstand zur Außenkante. Stoßstellen ohne Überlappung schließen.','Teste die Magnetpaare rechts mit Unterkanten bei 90, 275, 485 und 670 mm ab Rahmenunterkante. Prüfe die Gesamtdicke einschließlich Befestigung.','Hänge die abgestützte Tür ein und sichere die Bolzen. Prüfe den Anpressdruck ringsum mit einem Papierstreifen. Die Dichtung ist geschlossen mit 0,75 mm geplant.'],'Prototyp  /  Haltekraft, Befestigung und Dichtheit sind noch nicht erprobt. Prüfe vor dem Betrieb, ob die Tür frei schwenkt und alle Auszüge passieren können.',('catch','RECHTS   /   MAGNETPAAR'))
C.save()
