import json
p=json.load(open('/home/claude/PP/Style/refs/Case-2019-E-Cluster.profile.json'))
p['source']='mixed references: Baincraft 2020, DoubleClick 2020, BSTORM 2024, YESS 2024, Old Driver 2016, TrueNorth 2021, Bain diagrams'
p['title'].update(x=0.45,y=0.22,w=11.9,h=0.86,text_top=0.22,text_bottom=1.08,align_to='top',pt=24.0,bold=False,colour='000000',band=None,rule=None)
p['crumb']=None
p['body'].update(pt=14.0,label_pt=12.0)
p['roles'].update(main='CD2E3A',secondary='0047A0',accent='CD2E3A',text='1A1A1A',grey1='4A4A4A',grey2='8A8A8A',grey3='C9C9C9',grey4='F2F2F2',panel='F2F2F2',tint='FBE4E6')
p['colours_ranked']=['CD2E3A','0047A0','12284C','FBE4E6','DCE6F3','8FB0DA','F3A8AE','8E1B25','121216','2F6DB5']
p['neutrals_ranked']=['F2F2F2','4A4A4A','8A8A8A','C9C9C9','FFFFFF','D9D9D9']
p['margins'].update(left=0.45,right=0.45,body_top=1.4)
p['source_line'].update(x=0.45,y=7.14,pt=9.0,colour='6A6A6A'); p['page'].update(right=12.9,y=7.14,h=0.2,colour='6A6A6A',pt=10.0); p['panel']=None
json.dump(p,open('deck.profile.json','w'),indent=1)
