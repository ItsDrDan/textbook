"""HTML -> review text. Keeps headings, lists, tables, images (src+alt), links, details/summary, iframes, math."""
import re, json, sys, os
from bs4 import BeautifulSoup, NavigableString, Tag
BLOCK={'p','div','section','figure','figcaption','li','ul','ol','table','tr','h1','h2','h3','h4','h5','h6','details','summary','blockquote','dl','dt','dd','pre','hr','br','caption','thead','tbody','article','aside','header','footer','nav','td','th'}
def conv(html):
    soup=BeautifulSoup('<html><body>'+html+'</body></html>','lxml')
    for t in soup(['style','script']): t.decompose()
    out=[]
    def txt(node):
        # inline text
        parts=[]
        for c in node.children:
            if isinstance(c,NavigableString):
                parts.append(str(c))
            elif isinstance(c,Tag):
                n=c.name
                if n=='img':
                    parts.append(IMGFN(c))
                elif n=='a':
                    inner=txt(c)
                    href=c.get('href','')
                    parts.append(f"[{inner}]({href})" if href else inner)
                elif n=='sub': parts.append('_{'+txt(c)+'}')
                elif n=='sup': parts.append('^{'+txt(c)+'}')
                elif n=='br': parts.append('\n')
                elif n=='iframe':
                    parts.append(f" [IFRAME src={c.get('src','')} | title={c.get('title')!r}] ")
                elif n in('audio','video'):
                    parts.append(f" [{n.upper()} src={c.get('src','') or (c.find('source').get('src') if c.find('source') else '')}] ")
                elif n=='svg':
                    parts.append(f" [INLINE-SVG aria-label={c.get('aria-label')!r} role={c.get('role')!r} text={c.get_text(' ',strip=True)[:200]!r}] ")
                elif n in BLOCK:
                    parts.append('\n'+block(c)+'\n')
                else:
                    parts.append(txt(c))
        return ''.join(parts)
    def block(c):
        n=c.name
        cls=' '.join(c.get('class',[]))
        if n in('h1','h2','h3','h4','h5','h6'):
            return '\n'+'#'*int(n[1])+' '+re.sub(r'\s+',' ',txt(c)).strip()+'\n'
        if n=='li':
            par=c.parent
            mark='- '
            if par is not None and par.name=='ol':
                sibs=[x for x in par.find_all('li',recursive=False)]
                idx=sibs.index(c)+int(par.get('start',1) or 1)
                typ=par.get('type') or ''
                st=par.get('style','') or ''
                if not typ:
                    if 'upper-alpha' in st: typ='A'
                    elif 'lower-alpha' in st: typ='a'
                    elif 'lower-roman' in st: typ='i'
                    elif 'upper-roman' in st: typ='I'
                if typ=='A': mark=chr(64+idx)+'. '
                elif typ=='a': mark=chr(96+idx)+'. '
                elif typ in('i','I'):
                    rom=['','i','ii','iii','iv','v','vi','vii','viii','ix','x','xi','xii','xiii','xiv','xv'][idx] if idx<16 else str(idx)
                    mark=(rom.upper() if typ=='I' else rom)+'. '
                else: mark=str(idx)+'. '
            return mark+re.sub(r'[ \t]+',' ',txt(c)).strip()
        if n=='tr':
            cells=[]
            for cell in c.find_all(['td','th'],recursive=False):
                t=re.sub(r'\s+',' ',txt(cell)).strip()
                mark='(TH'+(' scope='+cell.get('scope') if cell.get('scope') else '')+') ' if cell.name=='th' else ''
                cells.append(mark+t)
            return '| '+' | '.join(cells)+' |'
        if n=='table':
            cap=c.find('caption')
            capt=(' '.join(cap.get_text().split()) if cap else None)
            head=f"[TABLE class={cls!r} caption={capt!r}]"
            rows=[block(r) for r in c.find_all('tr')]
            return head+'\n'+'\n'.join(rows)+'\n[/TABLE]'
        if n=='caption': return ''
        if n=='summary':
            return '[SUMMARY-BUTTON: '+re.sub(r'\s+',' ',txt(c)).strip()+']'
        if n=='details':
            return '[DETAILS]\n'+txt(c).strip()+'\n[/DETAILS]'
        if n=='figcaption':
            return '[CAPTION] '+re.sub(r'[ \t]+',' ',txt(c)).strip()
        if n=='hr': return '----'
        t=txt(c)
        tag=''
        if n in('div','section','aside') and cls and re.search(r'box|callout|note|example|exercise|answer|query|objective|showprint|hideprint|dd-|listen|lab|tryit|rosa|career|valley',cls,re.I):
            tag=f"[{n}.{cls}]\n"
            return tag+t.strip()+f"\n[/{n}]"
        return t
    body=soup.body or soup
    s=txt(body)
    s=re.sub(r'[ \t\xa0]+',' ',s)
    s=re.sub(r' *\n *','\n',s)
    s=re.sub(r'\n{3,}','\n\n',s)
    return s.strip()
if __name__=='__main__':
    print(conv(open(sys.argv[1]).read()))
