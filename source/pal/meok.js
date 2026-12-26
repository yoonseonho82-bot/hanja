// 먹방울
const INK='#2c3157',CR='#fff6e4',RED='#e4483a';
const eye={open:x=>`<ellipse cx="${x}" cy="128" rx="10" ry="13" fill="${CR}"/><ellipse cx="${x}" cy="130" rx="6.5" ry="9" fill="#171a33"/><circle cx="${x-2.5}" cy="125.5" r="3" fill="#fff"/>`,
 smile:x=>`<path d="M${x-11} 131q11 -15 22 0" class="ln"/>`,up:x=>`<ellipse cx="${x}" cy="128" rx="10" ry="13" fill="${CR}"/><ellipse cx="${x+2}" cy="123" rx="6" ry="7" fill="#171a33"/><circle cx="${x}" cy="120" r="2.5" fill="#fff"/>`,
 sleep:x=>`<path d="M${x-10} 127q10 9 20 0" class="ln"/>`};
const mouth={smile:'<path d="M90 146q10 10 20 0" class="ln"/>',open:`<path d="M86 143h28q-2 21 -14 21t-14 -21z" fill="${CR}"/><path d="M92 157q8 -6 16 0q-3 7 -8 7t-8 -7z" fill="${RED}"/>`,small:`<ellipse cx="100" cy="149" rx="5" ry="6" fill="${CR}"/>`,flat:'<path d="M92 149q4 -5 8 0t8 0" class="ln"/>'};
const arm={down:'M36 150q-15 8 -17 22M164 150q15 8 17 22',up:'M38 132q-20 -14 -22 -38M162 132q20 -14 22 -38',one:'M36 150q-15 8 -17 22M162 134q20 -12 24 -34',fist:'M40 156q-12 10 0 20M160 134q22 -8 22 -30',chin:'M36 150q-15 8 -17 22M160 160q-6 12 -30 10'};
const item={brush:`<g transform="translate(187 98) rotate(14)"><rect x="-5.5" y="-44" width="11" height="70" rx="5" fill="#d9a35b"/><rect x="-8" y="-54" width="16" height="13" rx="3" fill="${RED}"/><path d="M-8 -53C-14 -68 -6 -80 3 -92C4 -80 14 -68 8 -53Z" fill="${INK}"/><path d="M-3 -58q-3 -9 2 -17" stroke="#7a84c9" stroke-width="3" fill="none" stroke-linecap="round"/></g>`,
 gat:`<g><path d="M62 78q-2 60 34 106M138 78q2 60 -34 106" stroke="#6f5743" stroke-width="0" fill="none"/><ellipse cx="100" cy="72" rx="86" ry="15" fill="#4b3a2e"/><ellipse cx="100" cy="69" rx="86" ry="14" fill="#7b614c"/><path d="M71 68L76 14Q100 6 124 14L129 68Q100 78 71 68Z" fill="#5a4636"/><ellipse cx="100" cy="14" rx="24" ry="5" fill="#7b614c"/><path d="M70.500 58Q100 68 129.500 58L130 68Q100 78 70 68Z" fill="${RED}"/></g>`,
 scarf:`<path d="M136 172l26 4l2 34l-24 2z" fill="#f0a21c"/><path d="M141 207l1 8M149 207l1 8M157 206l1 8" stroke="#f0a21c" stroke-width="4" stroke-linecap="round"/><path d="M29 160Q100 188 171 160Q178 170 168 180Q100 206 32 180Q22 170 29 160Z" fill="#ffc64a"/><path d="M58 173l-4 15M84 178l-2 15M112 178l2 15" stroke="#f0a21c" stroke-width="5" stroke-linecap="round"/><circle cx="142" cy="178" r="13" fill="#ffb632"/>`,
 q:`<text x="184" y="66" font-family="J" font-size="60" fill="#f5a623" text-anchor="middle" transform="rotate(10 184 60)">?</text>`,
 stamp:`<g transform="translate(186 86)"><rect x="-13" y="-34" width="26" height="34" rx="6" fill="#d9a35b"/><rect x="-19" y="-4" width="38" height="16" rx="4" fill="${RED}"/></g>`};
const M=(e,m,a,it='',o={})=>`<svg viewBox="-10 -8 224 232" style="${o.s||''}"><style>.ln{fill:none;stroke:${CR};stroke-width:5;stroke-linecap:round;stroke-linejoin:round}</style><ellipse cx="100" cy="${o.jump?218:212}" rx="${o.jump?40:58}" ry="6" fill="#0002"/><g transform="translate(0 ${o.jump?-10:0})">
<path d="${arm[a]}" fill="none" stroke="${INK}" stroke-width="17" stroke-linecap="round"/>${['brush','stamp','q'].includes(it)?item[it]:''}
<ellipse cx="74" cy="202" rx="19" ry="11" fill="#1f2342"/><ellipse cx="126" cy="202" rx="19" ry="11" fill="#1f2342"/>
<path d="M100 44C114 68 174 90 174 144C174 184 142 204 100 204S26 184 26 144C26 90 86 68 100 44Z" fill="${INK}"/>
${it==='gat'?'':`<path d="M92 62C86 40 96 20 122 10C116 22 122 30 116 44C113 52 108 58 108 64Z" fill="${INK}"/><path d="M103 50C102 38 107 28 114 21" stroke="#5f68a8" stroke-width="4" fill="none" stroke-linecap="round"/>`}
<path d="M46 122q6 -24 28 -36" stroke="#5f68a8" stroke-width="9" fill="none" stroke-linecap="round"/>
${eye[e](74)}${eye[e](126)}
<g fill="${RED}"><rect x="43" y="141" width="18" height="16" rx="4" transform="rotate(-6 52 149)"/><rect x="139" y="141" width="18" height="16" rx="4" transform="rotate(6 148 149)"/></g><path d="M48 146h8M48 152h8M144 146h8M144 152h8" stroke="#ffb3a6" stroke-width="2.4" stroke-linecap="round"/>
${mouth[m]}${it==='gat'||it==='scarf'?item[it]:''}</g></svg>`;
module.exports=M;
