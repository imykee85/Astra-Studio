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
const S=[
['0.0','Black. One red dot pulses.','Low hum',()=>{F('#000');glow(640,360,90,'rgba(255,40,30,.6)');C(640,360,14,'#e21414')}],
['1.5','The dot throws a beam that starts to turn.','“You’ve…”',()=>sweep(-.35)],
['3.0','Beam sweeps across the screen and wipes to the next shot.','“…seen it.”',()=>{sweep(1.9);beam(640,360,.2,900,.16,.8)}],
['4.0','Flash 1: a lantern room, very close, soft.','Camera shutter',()=>flash(3.4,9,.25,-2.6,640,820)],
['5.3','Flash 2: red stripes, out of focus.','“Only…”',()=>flash(3,20,.35,-2.6,640,-120)],
['6.6','Flash 3: the whole tower, gone before it sharpens.','“…you.” then silence',()=>flash(1,14,.55)],
['8.0','An empty prompt box. The cursor blinks.','Silence, one tick',()=>type('')],
['9.3','The idea is typed.','Typing sounds',()=>type('a lighthouse in the')],
['11.0','Line finished, the cursor presses Generate.','Click; the beat starts',()=>type('a lighthouse in the middle of a desert',1)],
['12.0','Atlas appears, thinking.','Soft chime',()=>atlas(0,0,0,1)],
['13.3','The plan writes itself, line by line.','“Say it…”',()=>atlas(3)],
['15.3','The cursor taps Approve plan.','“…once.” Click',()=>atlas(4,0,1)],
['16.5','The four steps tick off and the card flies away.','Four ticks on the beat',()=>atlas(4,4,2)],
['17.0','Image Studio: a flat midday picture appears.','“See it.”',()=>{sky();day()}],
['19.0','A relight line wipes across: day turns to dusk.','Riser',()=>dusk(640)],
['21.0','Full dusk. The lamp switches on.','Low hit',()=>{dusk(0,0);glow(820,205,200,'rgba(255,210,130,.75)')}],
['22.0','The picture drains to a grey 3D model.','Music drops to a pulse',()=>map(0,0)],
['23.5','The camera circles the tower on a red path.','“Move through it.”',()=>map(2.2)],
['26.0','Audio Studio: the wind track draws in.','Wind rises',()=>waves([['Wind',360,0]],520)],
['27.5','A voice track joins underneath.','“Hear it.”',()=>waves([['Wind',250,0],['Voice',480,1]],880)],
['29.0','Hard cut to the finished shot. The traveller enters.','Music opens up',()=>film(-.3,150)],
['31.0','Camera pushes in as the beam swings round to him.','Footsteps in sand',()=>{film(2.86,430,1.18,700,420)}],
['33.0','The beam fills the lens and becomes the red dot.','Whoosh',()=>{logo(0);glow(640,290,520,'rgba(255,225,170,.9)');C(640,290,46,'#e21414')}],
['34.5','Nine nodes open out; the name, then the line.','“Eclipse. Now everyone can see it.”',()=>logo(9,1,1)]];
window.go=async()=>{for(const s of['400 30px In','600 30px In','700 30px In'])await document.fonts.load(s);S.forEach(([t,d,v,f],i)=>{const e=document.createElement('div'),c=document.createElement('canvas');c.width=W;c.height=H;e.append(c);e.insertAdjacentHTML('beforeend',`<b>${i+1}. ${t} s</b><p>${d}</p><p><i>${v}</i></p>`);document.getElementById('g').append(e);g=c.getContext('2d');g.save();f();g.restore()})};
