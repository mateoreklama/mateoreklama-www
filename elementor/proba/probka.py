import json,secrets
def i(): return secrets.token_hex(4)
def c(cls,els,**s): return dict(id=i(),elType='container',isInner=False,settings=dict(css_classes=cls,content_width='full',**s),elements=els)
def w(t,**s): return dict(id=i(),elType='widget',widgetType=t,isInner=False,settings=s,elements=[])
C=lambda x:'globals/colors?id='+x; T=lambda x:'globals/typography?id='+x
new=c('nowa',[w('heading',title='Włączamy firmy w Łodzi',header_size='h1',__globals__={'title_color':C('wlbialy'),'typography_typography':T('wlh1')}),
 w('text-editor',editor='<p>Na ulicy i w internecie.</p>',__globals__={'text_color':C('wlcichyc'),'typography_typography':T('wllead')}),
 w('button',text='Wyceń projekt',link={'url':'#kontakt'},__globals__={'background_color':C('wlzolty'),'button_text_color':C('wlczarny'),'typography_typography':T('wlprzyc')},custom_css='selector .elementor-button:hover{box-shadow:0 0 0 .3rem color-mix(in oklch,var(--e-global-color-wlzolty) 30%,transparent)}')],
 html_tag='section',background_background='classic',__globals__={'background_color':C('wlnoc')},custom_css='selector{min-height:300px;outline:5px solid var(--e-global-color-wlzolty)}\n@media(max-width:60rem){selector{min-height:200px}}')
tabs=w('nested-tabs',tabs=[{'tab_title':n,'_id':'t%06d'%k} for k,n in enumerate(['Dozorca','Strażnik','Opiekun','Konsjerż'])],breakpoint_selector='none',tabs_direction='inline-start')
tabs['elements']=[c('',[w('text-editor',editor='<p>karta %d</p>'%k)]) for k in range(4)]
old=c('stara',[w('heading',title='Stary H1',header_size='h2'),w('text-editor',editor='<p>Stary tekst</p>'),w('button',text='Stary',link={'url':'#'})])
json.dump(dict(version='0.4',title='G',type='page',page_settings=[],content=[new,c('zak',[tabs]),old]),open('g.json','w'))
