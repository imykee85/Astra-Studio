const card=()=>F('#0b0a0a');
const sweep=(a,al=1)=>{F('#000');for(let i=0;i<14;i++){g.fillStyle=`rgba(192,7,7,${.34*al*(1-i/14)})`;g.beginPath();g.moveTo(640,360);g.arc(640,360,560,a-i*.07-.07,a-i*.07);g.fill()}glow(640,360,120,'rgba(255,40,30,.7)');C(640,360,18,'#e21414')};
const word=(s,y=620,z=52)=>{g.shadowColor='#000';g.shadowBlur=18;T(s,640,y,z,'#fff',600);g.shadowBlur=0};
const flash=(z,blur,dim,a=-2.6,x=640,y=360)=>{g.save();g.filter=`blur(${blur}px)`;g.translate(x,y);g.scale(z,z);g.translate(-820,-360);scene(a);g.restore();F(`rgba(0,0,0,${dim})`)};
const type=(s,press)=>{card();F('#161514',190,250,900,220,30);if(s)T(s,240,330,38,'#f3f1ee',400,'left');else T('Describe your shot…',240,330,38,'#777',400,'left');g.font='400 38px In';F('#fff',242+(s?g.measureText(s).width:0),295,3,44);T('+',250,436,44,'#888',300);btn('Generate ↑',850,385,200,56,24);if(press){glow(950,413,120,'rgba(255,40,30,.55)');cur(985,430)}};
const cur=(x,y)=>{P([[x,y],[x,y+46],[x+12,y+35],[x+22,y+56],[x+32,y+51],[x+22,y+31],[x+38,y+30]],'#fff')};
const atlas=(rows,done=0,press=0,typing=0)=>{card();F('#171615',340,70,600,580,30);C(400,135,28,'#eee');C(392,132,4,'#111');C(408,132,4,'#111');T('Atlas',445,147,36,'#fff',700,'left');if(typing){[0,1,2].forEach(i=>C(402+i*34,215,9,i==1?'#eee':'#666'));return}T('Here is the plan.',390,220,28,'#ccc',400,'left');['Hero picture at dusk','Camera path around the tower','Wind and a voice','One 8 second shot'].slice(0,rows).forEach((s,i)=>{const y=290+i*62;if(i<done){C(402,y-9,13,'#c00707');T('✓',402,y-1,22,'#fff',700)}else{g.strokeStyle='#777';g.lineWidth=3;g.beginPath();g.arc(402,y-9,12,0,7);g.stroke()}T(s,436,y,28,'#eee',400,'left')});if(rows>3){btn(press>1?'Approved':'Approve plan',390,545,500,66);if(press==1)cur(760,585)}};
const day=()=>{F('rgba(150,190,220,.72)');dunes();F('rgba(235,200,140,.5)',0,460,W,260);house(820,575,1,'#fff','#c00707',0)};
const dusk=(x,knob=1)=>{scene();g.save();g.beginPath();g.rect(0,0,x,H);g.clip();day();g.restore();if(knob){F('#fff',x-3,0,6,720);C(x,360,26,'#fff');T('‹ ›',x,371,30,'#111',700)}F('rgba(0,0,0,.6)',40,40,270,56,28);T('Relight: Dusk',175,78,28)};
const map=(a,path=1)=>{F('#2b2d30');g.strokeStyle='#4a4d52';g.lineWidth=2;for(let i=-12;i<=12;i++){g.beginPath();g.moveTo(640+i*45,430);g.lineTo(640+i*170,720);g.stroke()}for(let j=0;j<7;j++){g.beginPath();g.moveTo(0,430+j*j*8);g.lineTo(W,430+j*j*8);g.stroke()}house(640,580,1,'#cfd2d6','#9a9ea4',0);if(path){g.strokeStyle='#e21414';g.lineWidth=6;g.setLineDash([18,14]);g.beginPath();g.ellipse(640,520,390,120,0,0,7);g.stroke();g.setLineDash([]);const x=640+390*Math.cos(a),y=520+120*Math.sin(a);F('#111',x-34,y-24,56,42,8);P([[x+22,y-12],[x+48,y-24],[x+48,y+12],[x+22,y]],'#111');C(x-20,y-28,8,'#e21414')}T('ShotMap',40,70,34,'#fff',700,'left')};
const waves=(rows,head)=>{card();rows.forEach(([n,y,k])=>{T(n,150,y+10,34,'#aaa',600,'right');for(let i=0;i<90;i++){const h=k?14+Math.abs(Math.sin(i*.33)*Math.sin(i*.09))*150*(.4+R()):20+R()*44+Math.sin(i*.12)*16;F(190+i*11<head?'#c00707':'#555',190+i*11,y-h/2,6,h,3)}});F('#fff',head,130,3,470)};
const film=(a,tx,z=1,cx=640,cy=360)=>{g.save();g.translate(cx,cy);g.scale(z,z);g.translate(-cx,-cy);scene(a);if(tx)traveller(tx,610);g.restore();F('#000',0,0,W,64);F('#000',0,656,W,64)};
const logo=(n,name,line)=>{F('#000');g.setLineDash([10,8]);g.strokeStyle='#777';g.lineWidth=3;for(let i=0;i<n;i++){const a=i*.698-1.4,x=640+Math.cos(a)*150,y=290+Math.sin(a)*150;g.beginPath();g.moveTo(640,290);g.lineTo(x,y);g.stroke();C(x,y,14,'#fff')}g.setLineDash([]);C(640,290,46,'#e21414');T('⊏',640,307,48,'#fff',700);if(name)T('Eclipse Studio',640,540,60,'#fff',600);if(line)T('Now everyone can see it.',640,620,36,'#bbb',400)};
const flow=(n)=>{card();const N=[['Prompt',120,300],['Picture',400,140],['3D shot',400,460],['Sound',700,460],['Film',960,300]];g.strokeStyle='#c00707';g.lineWidth=4;[[0,1],[0,2],[2,3],[1,4],[3,4]].slice(0,n).forEach(([i,j])=>{g.beginPath();g.moveTo(N[i][1]+200,N[i][2]+60);g.lineTo(N[j][1],N[j][2]+60);g.stroke()});N.forEach(([t,x,y])=>{F('#1b1a19',x,y,200,120,20);T(t,x+100,y+70,30,'#eee',600)});T('Canvas',40,70,34,'#fff',700,'left')};
const mem=()=>{card();glow(640,360,260,'rgba(224,18,18,.55)');C(640,360,90,'#c00707');[['Red and white tower',280,190],['Dusk light',1000,200],['Lone traveller',300,540],['Slow camera',980,530]].forEach(([t,x,y])=>{F('#1b1a19',x-170,y-34,340,68,34);T(t,x,y+10,28,'#eee',500)});T('Memory',40,70,34,'#fff',700,'left')};
const S=[
['0.0','Black. One red dot pulses.','Low hum',()=>{F('#000');glow(640,360,90,'rgba(255,40,30,.6)');C(640,360,14,'#e21414')}],
['1.0','The dot throws a beam that turns.','Beat starts',()=>sweep(-.35)],
['1.7','Flash: lantern room, very close. One word over it.','“You’ve”',()=>{flash(3.4,9,.25,-2.6,640,820);word('You’ve',390,90)}],
['2.4','Flash: red stripes.','“seen”',()=>{flash(3,14,.35,-2.6,640,-120);word('seen',390,90)}],
['3.1','Flash: the whole tower, still soft.','“it.”',()=>{flash(1,10,.45);word('it.',390,90)}],
['4.0','Teaser: the finished film, for a moment. This is the payoff up front.','Music hits',()=>film(-.3,250)],
['6.0','Push in toward the traveller and the beam.','“Only you have seen it.”',()=>film(2.86,430,1.2,700,420)],
['8.5','The picture blurs and breaks up: it was only in your head.','Sound sucks out',()=>{g.filter='blur(14px)';film(2.86,430,1.2,700,420);g.filter='none';F('rgba(0,0,0,.55)')}],
['10.0','Black. The nine-node logo assembles.','Low hit',()=>logo(9)],
['11.5','The name appears.','“Meet Eclipse Studio.”',()=>logo(9,1)],
['13.0','A warm horizon rises behind one line.','“Every picture in your head,”',()=>{F('#000');glow(640,900,620,'rgba(230,110,40,.8)');T('One studio for',640,310,70,'#fff',600);T('what you imagine',640,400,70,'#e21414',600)}],
['15.0','Studio names flick past in one row.','“made real.”',()=>{card();['Image','Video','Audio','Design'].forEach((t,i)=>{F(i==0?'#c00707':'#1b1a19',130+i*265,310,230,100,50);T(t,245+i*265,372,36,'#fff',600)})}],
['17.0','An empty prompt box. The cursor blinks.','Silence, one tick',()=>type('')],
['18.3','The idea is typed.','Typing sounds',()=>type('a lighthouse in the')],
['20.0','The cursor presses Generate.','Click; the beat returns',()=>type('a lighthouse in the middle of a desert',1)],
['21.0','Atlas appears, thinking.','Soft chime',()=>atlas(0,0,0,1)],
['22.3','The plan writes itself.','“Say it…”',()=>atlas(3)],
['24.0','The cursor taps Approve plan.','“…once.”',()=>atlas(4,0,1)],
['25.5','Steps tick off and the card flies away.','Four ticks',()=>atlas(4,4,2)],
['27.0','Image Studio: a flat midday picture.','“See it.”',()=>{sky();day()}],
['29.0','A relight line wipes day into dusk.','Riser',()=>dusk(640)],
['31.0','Full dusk. The lamp switches on.','Low hit',()=>{dusk(0,0);glow(820,205,200,'rgba(255,210,130,.75)')}],
['32.5','Memory keeps the look for the next shots.','“It remembers.”',()=>mem()],
['34.5','The picture drains to a grey 3D model.','Music drops to a pulse',()=>map(0,0)],
['36.0','The camera circles the tower.','“Move through it.”',()=>map(2.2)],
['38.5','Audio Studio: wind and voice tracks draw in.','“Hear it.”',()=>waves([['Wind',250,0],['Voice',480,1]],700)],
['41.0','Canvas: the pieces wire together.','Clicks on each wire',()=>flow(3)],
['43.0','The last wire lands on Film. The node glows.','Riser builds',()=>{flow(5);glow(1060,360,220,'rgba(255,60,40,.55)')}],
['45.0','Hard cut to the finished film. The traveller walks in.','Music opens up',()=>film(-.3,150)],
['47.0','Wide drift along the dunes.','Wind and footsteps',()=>film(.05,260,1.08,300,520)],
['48.5','Close on the traveller lifting their head.','Breath',()=>film(2.9,330,2.6,330,580)],
['50.0','The beam swings round and lands on them.','Big swell',()=>{film(2.86,430,1.18,700,420);beam(820,235,2.55,700,.14,.85)}],
['52.0','The beam fills the lens and becomes the red dot.','Whoosh',()=>{logo(0);glow(640,290,520,'rgba(255,225,170,.9)');C(640,290,46,'#e21414')}],
['53.0','Nine nodes open out, then the name.','“Eclipse.”',()=>logo(9,1)],
['54.0','The line lands under the name.','“Now everyone can see it.”',()=>logo(9,1,1)],
['55.5','Button and address. Hold to the end.','Last note rings out',()=>{F('#000');T('Eclipse Studio',640,270,80,'#fff',600);btn('Start creating',480,340,320,84,34);T('eclipse.cosmoslabsai.com',640,510,34,'#bbb',400)}]];
window.go=async()=>{for(const s of['400 30px In','600 30px In','700 30px In'])await document.fonts.load(s);S.forEach(([t,d,v,f],i)=>{const e=document.createElement('div'),c=document.createElement('canvas');c.width=W;c.height=H;e.append(c);e.insertAdjacentHTML('beforeend',`<b>${i+1}. ${t} s</b><p>${d}</p><p><i>${v}</i></p>`);document.getElementById('g').append(e);g=c.getContext('2d');g.save();f();g.restore()})};
