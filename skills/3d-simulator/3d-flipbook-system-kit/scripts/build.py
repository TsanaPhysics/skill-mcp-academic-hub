import base64,sys
fs='node_modules/@fontsource/'
TH='U+02D7, U+0303, U+0331, U+0E01-0E5B, U+200C-200D, U+25CC'
LA='U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'
css=[]
for fam,slug,ws in [('Sarabun','sarabun',[400,600,700]),('Noto Serif Thai','noto-serif-thai',[600,700])]:
  for w in ws:
    for sub,rng in [('thai',TH),('latin',LA)]:
      b=base64.b64encode(open(f'{fs}{slug}/files/{slug}-{sub}-{w}-normal.woff2','rb').read()).decode()
      css.append(f'@font-face{{font-family:"{fam}";font-style:normal;font-weight:{w};font-display:block;src:url(data:font/woff2;base64,{b}) format("woff2");unicode-range:{rng}}}')
s=open(sys.argv[2] if len(sys.argv)>2 else 'book.src.html',encoding='utf-8').read().replace('/*FONTS*/','\n'.join(css))
open(sys.argv[1],'w',encoding='utf-8').write(s)

