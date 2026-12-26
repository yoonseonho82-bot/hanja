// 범이
const INK='#2c3157',CR='#fff6e4',RED='#e4483a';
const OR='#ff9d42',OD='#f07f22',PK='#ffb7a8';
const eye={open:x=>`<ellipse cx="${x}" cy="100" rx="9" ry="11.5" fill="${INK}"/><circle cx="${x+3}" cy="95.5" r="3.6" fill="#fff"/><circle cx="${x-3}" cy="104" r="1.8" fill="#fff"/>`,smile:x=>`<path d="M${x-10} 103q10 -14 20 0" class="ln"/>`,up:x=>`<ellipse cx="${x}" cy="100" rx="9" ry="11.5" fill="#fff" stroke="${INK}" stroke-width="3"/><circle cx="${x+3}" cy="95" r="5.5" fill="${INK}"/>`};
const nose=`<path d="M93 112q7 -4 14 0q-2 7 -7 8q-5 -1 -7 -8z" fill="${INK}"/>`;
const mouth={smile:`<path d="M87 122q6 8 13 0q7 8 13 0" class="ln"/><path d="M106 126l5 -1l-2 6z" fill="#fff"/>`,open:`<path d="M86 122q7 5 14 0q7 5 14 0q0 19 -14 19t-14 -19z" fill="${INK}"/><path d="M92 135q8 -7 16 0q-3 6 -8 6t-8 -6z" fill="#ff7d6e"/><path d="M90 124l6 0l-3 6zM104 124l6 0l-3 6z" fill="#fff"/>`,flat:`<path d="M90 127q5 -5 10 0t10 0" class="ln"/>`};
const arm={side:'M70 160q-18 8 -20 24M130 162q34 6 54 -10',down:'M70 160q-18 8 -20 24M130 160q18 8 20 24',up:'M70 160q-26 -8 -36 -30M130 160q26 -8 36 -30',one:'M70 160q-18 8 -20 24M130 160q28 -4 38 -26'};
const item={brush:`<g transform="translate(170 126) rotate(16)"><rect x="-5" y="-40" width="10" height="64" rx="5" fill="#8a5a3a"/><rect x="-7" y="-49" width="14" height="12" rx="3" fill="#2f8fd0"/><path d="M-7 -48C-12 -60 -5 -72 2 -82C4 -72 12 -60 7 -48Z" fill="${INK}"/></g>`,
 q:`<text x="188" y="52" font-family="J" font-size="56" fill="#2f8fd0" text-anchor="middle" transform="rotate(10 188 52)">?</text>`,
 stamp:`<g transform="translate(190 140) rotate(8)"><rect x="-11" y="-32" width="22" height="32" rx="6" fill="#8a5a3a"/><rect x="-17" y="-4" width="34" height="14" rx="4" fill="${RED}"/></g>`,
 cape:`<path d="M66 152Q34 176 30 208Q62 214 78 202L122 202Q138 214 170 208Q166 176 134 152Z" fill="#2f8fd0"/>`,
 tag:`<path d="M80 150Q100 178 120 150" stroke="#2f8fd0" stroke-width="4" fill="none"/><rect x="89" y="164" width="22" height="30" rx="5" fill="#e9c58d" stroke="#b98a4e" stroke-width="2.500"/><text x="100" y="185" text-anchor="middle" font-family="S" font-weight="600" font-size="16" fill="${INK}">王</text>`,
 book:`<g transform="translate(100 180)"><path d="M0 -14Q-18 -24 -36 -16V14Q-18 6 0 16Z" fill="#fff" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/><path d="M0 -14Q18 -24 36 -16V14Q18 6 0 16Z" fill="#fff" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/><path d="M-28 -8q10 -4 20 1M-28 0q10 -4 20 1M8 -7q10 -5 20 -1M8 1q10 -5 20 -1" stroke="#9fb6d8" stroke-width="3" fill="none" stroke-linecap="round"/></g>`};
const M=(e,m,a,it='',o={})=>`<svg viewBox="-10 -8 224 232"><style>.ln{fill:none;stroke:${INK};stroke-width:4.500;stroke-linecap:round;stroke-linejoin:round}</style><ellipse cx="100" cy="${o.jump?219:213}" rx="${o.jump?36:52}" ry="6" fill="#0002"/><g transform="translate(0 ${o.jump?-9:0})">
<path d="M66 190Q14 200 14 158" fill="none" stroke="${OR}" stroke-width="15" stroke-linecap="round"/><path d="M22 184l-10 9M9 170l13 -4" stroke="${INK}" stroke-width="5" stroke-linecap="round"/><path d="M5 158Q-6 134 16 112Q18 126 26 134Q32 148 23 158Q14 164 5 158Z" fill="${INK}"/><path d="M4 159q10 6 20 0" stroke="#fff" stroke-width="6" stroke-linecap="round" fill="none"/>
${it==='cape'?item.cape:''}<ellipse cx="80" cy="205" rx="17" ry="11" fill="${OD}"/><ellipse cx="120" cy="205" rx="17" ry="11" fill="${OD}"/>
<path d="${arm[a]}" fill="none" stroke="${OR}" stroke-width="17" stroke-linecap="round"/>${['brush','stamp','q'].includes(it)?item[it]:''}
<ellipse cx="100" cy="172" rx="41" ry="35" fill="${OR}"/><ellipse cx="100" cy="178" rx="25" ry="25" fill="${CR}"/><path d="M61 166h11M61 178h9M139 166h-11M139 178h-9" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>
<circle cx="46" cy="48" r="21" fill="${OR}"/><circle cx="154" cy="48" r="21" fill="${OR}"/><circle cx="47" cy="50" r="11" fill="${PK}"/><circle cx="153" cy="50" r="11" fill="${PK}"/>
<path d="M100 32C146 32 172 60 172 96C172 132 140 150 100 150S28 132 28 96C28 60 54 32 100 32Z" fill="${OR}"/>
<path d="M100 104C116 92 142 104 142 122C142 140 122 147 100 147S58 140 58 122C58 104 84 92 100 104Z" fill="${CR}"/>
<path d="M82 45q18 -4 36 0M85 58q15 -3 30 0M80 71q20 -4 40 0M100 44v26" fill="none" stroke="${INK}" stroke-width="6" stroke-linecap="round"/>
<path d="M30 88q9 0 15 4M30 104q8 -1 14 1M170 88q-9 0 -15 4M170 104q-8 -1 -14 1" fill="none" stroke="${INK}" stroke-width="6" stroke-linecap="round"/>
<ellipse cx="52" cy="122" rx="9" ry="6" fill="${PK}"/><ellipse cx="148" cy="122" rx="9" ry="6" fill="${PK}"/>
${eye[e](70)}${eye[e](130)}${nose}${mouth[m]}
${it==='cape'?`<path d="M64 150q36 14 72 0" stroke="#2f8fd0" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M100 157l-13 9l3 -13zM100 157l13 9l-3 -13z" fill="#1f6fa8"/>`:''}${it==='tag'?item.tag:''}${it==='book'?item.book+`<circle cx="62" cy="184" r="9" fill="${OR}"/><circle cx="138" cy="184" r="9" fill="${OR}"/>`:''}</g></svg>`;
module.exports=M;
