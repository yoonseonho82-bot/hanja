// 곰쌤
const INK='#2c3157',CR='#fff6e4',RED='#e4483a';
const BR='#b0713f',BD='#8c5530',MU='#f6dcb4',NV='#2d4a86',ND='#1f3566',GO='#e9a93a',PK='#f08a6c',LN='#4a2c1c';
const eye={open:x=>`<ellipse cx="${x}" cy="93" rx="7.500" ry="9.500" fill="${LN}"/><circle cx="${x+2.5}" cy="89" r="3" fill="#fff"/><circle cx="${x-2.5}" cy="97" r="1.500" fill="#fff"/>`,smile:x=>`<path d="M${x-9} 96q9 -13 18 0" class="ln"/>`,up:x=>`<ellipse cx="${x}" cy="93" rx="8" ry="10" fill="#fff"/><circle cx="${x+2}" cy="88" r="5.500" fill="${LN}"/>`};
const mouth={smile:`<path d="M86 124q14 14 28 0" class="ln"/>`,open:`<path d="M85 122h30q-1 21 -15 21t-15 -21z" fill="${LN}"/><path d="M92 137q8 -7 16 0q-3 6 -8 6t-8 -6z" fill="#f4796a"/>`,flat:`<path d="M90 128q5 -5 10 0t10 0" class="ln"/>`};
const arm={down:['M68 160q-20 8 -22 26','M132 160q20 8 22 26',46,190,154,190],up:['M68 162q-28 -4 -40 -26','M132 162q28 -4 40 -26',26,131,174,131],one:['M68 160q-20 8 -22 26','M132 162q32 2 46 -18',46,190,181,139],side:['M68 160q-20 8 -22 26','M132 164q34 4 50 -10',46,190,186,150]};
const item={brush:`<g transform="translate(184 134) rotate(12)"><rect x="-5" y="-42" width="10" height="68" rx="5" fill="#d9a35b"/><rect x="-7" y="-51" width="14" height="12" rx="3" fill="${RED}"/><path d="M-7 -50C-12 -62 -5 -74 2 -84C4 -74 12 -62 7 -50Z" fill="${INK}"/></g>`,
 q:`<text x="186" y="54" font-family="J" font-size="56" fill="${RED}" text-anchor="middle" transform="rotate(10 186 54)">?</text>`,
 stamp:`<g transform="translate(190 143) rotate(8)"><rect x="-11" y="-32" width="22" height="32" rx="6" fill="#d9a35b"/><rect x="-17" y="-4" width="34" height="14" rx="4" fill="${RED}"/></g>`,
 book:`<g transform="translate(150 176) rotate(-8)"><rect x="-17" y="-22" width="36" height="44" rx="4" fill="#fff" stroke="${LN}" stroke-width="2"/><rect x="-20" y="-24" width="36" height="44" rx="4" fill="${RED}"/><rect x="-11" y="-16" width="18" height="22" rx="2" fill="${CR}"/><text x="-2" y="0" text-anchor="middle" font-family="S" font-weight="600" font-size="14" fill="${INK}">字</text></g>`,
 hat:`<g fill="#33353f"><path d="M58 52Q56 26 66 8Q82 20 100 2Q118 20 134 8Q144 26 142 52Q100 38 58 52Z"/><path d="M50 56Q46 40 50 26Q66 38 80 24Q100 42 120 24Q134 38 150 26Q154 40 150 56Q100 38 50 56Z" fill="#4d505e"/><path d="M50 56Q100 38 150 56L149 64Q100 47 51 64Z" fill="${GO}"/></g>`};
const M=(e,m,a,it='',o={})=>{const A=arm[a],held=['brush','stamp'].includes(it);return`<svg viewBox="-10 -8 224 232"><style>.ln{fill:none;stroke:${LN};stroke-width:4.500;stroke-linecap:round;stroke-linejoin:round}</style><ellipse cx="100" cy="${o.jump?219:213}" rx="${o.jump?36:52}" ry="6" fill="#0002"/><g transform="translate(0 ${o.jump?-9:0})">
<ellipse cx="81" cy="206" rx="18" ry="10" fill="${BD}"/><ellipse cx="119" cy="206" rx="18" ry="10" fill="${BD}"/>
<g fill="none" stroke="${NV}" stroke-width="19" stroke-linecap="round"><path d="${A[0]}"/><path d="${A[1]}"/></g>${held?item[it]:''}<circle cx="${A[2]}" cy="${A[3]}" r="10.500" fill="${BR}"/><circle cx="${A[4]}" cy="${A[5]}" r="10.500" fill="${BR}"/>${it==='q'?item.q:''}
<path d="M66 150Q100 138 134 150Q146 176 140 200Q100 210 60 200Q54 176 66 150Z" fill="${NV}"/><path d="M80 146L100 186L120 146Z" fill="#fff"/><path d="M80 146L100 186L86 180L82 168L74 166L72 149ZM120 146L100 186L114 180L118 168L126 166L128 149Z" fill="${ND}"/>
<path d="M95 151h10l3 8l-3 5l5 14l-10 8l-10 -8l5 -14l-3 -5z" fill="${RED}"/><circle cx="100" cy="195" r="2.800" fill="${GO}"/>
${it==='book'?item.book+`<circle cx="162" cy="184" r="9" fill="${BR}"/>`:''}
<circle cx="46" cy="42" r="21" fill="${BR}"/><circle cx="154" cy="42" r="21" fill="${BR}"/><circle cx="47" cy="44" r="11" fill="${MU}"/><circle cx="153" cy="44" r="11" fill="${MU}"/>
<path d="M100 28C146 28 170 56 170 94C170 130 140 150 100 150S30 130 30 94C30 56 54 28 100 28Z" fill="${BR}"/>
${it==='hat'?'':`<path d="M88 31q2 -13 11 -17q-1 6 3 8q3 -5 10 -5q-5 7 -2 14z" fill="${BR}"/>`}
<ellipse cx="100" cy="121" rx="33" ry="25" fill="${MU}"/><path d="M89 106q11 -5 22 0q-2 11 -11 12q-9 -1 -11 -12z" fill="${LN}"/><path d="M95 108q4 -2 7 -1" stroke="#a9806a" stroke-width="2.500" stroke-linecap="round" fill="none"/>
<ellipse cx="46" cy="118" rx="10" ry="6.500" fill="${PK}"/><ellipse cx="154" cy="118" rx="10" ry="6.500" fill="${PK}"/>
<path d="M60 ${e==='up'?63:67}q9 -6 17 -1M123 ${e==='up'?62:66}q9 -5 17 1" fill="none" stroke="${BD}" stroke-width="5" stroke-linecap="round"/>
<g fill="#fff3"><circle cx="69" cy="94" r="21"/><circle cx="131" cy="94" r="21"/></g>${eye[e](69)}${eye[e](131)}
<g fill="none" stroke="${GO}" stroke-width="5"><circle cx="69" cy="94" r="21"/><circle cx="131" cy="94" r="21"/><path d="M90 91q10 -6 20 0M48 90L33 86M152 90L167 86" fill="none" stroke-linecap="round"/></g>
${mouth[m]}${it==='hat'?item.hat:''}</g></svg>`};
module.exports=M;
