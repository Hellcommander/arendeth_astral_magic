"""Build the vanilla preparation data locally against installed Core 2."""
from pathlib import Path
import argparse, copy, json, math, re
from PIL import Image

PREFIX = 'arendeth_astral_magic'
ACTION = PREFIX + '_prepare_armor_for_binding'
WISP = PREFIX + '_Crystalized_Astral_Wisp'
SETS = {
    'Bone': ('core_2_Bone_Armor', 'core_2_Bone_Helmet', '2362'),
    'Chain': ('175', '389', '571'),
    'Iron': ('166', '169', '439'),
    'Noble': ('398', '393', '452'),
    'Scale': ('2222', '2220', '2361'),
}

def load(p): return json.loads(p.read_text(encoding='utf-8-sig'))

def save(p, data, like=None):
    ending = b'\r\n' if (like or p).exists() and b'\r\n' in (like or p).read_bytes() else b'\n'
    indent = '\t' if (like or p).exists() and b'\n\t"' in (like or p).read_bytes() else 2
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes((json.dumps(data, indent=indent, ensure_ascii=False) + '\n').encode().replace(b'\n', ending))

def sheet(root, meta, key):
    entry = next(x for x in meta['graphics']['tilesheets'] if x['name'] == key)
    im = Image.open(root / entry['file']).convert('RGBA')
    cols, rows = entry['tiles']
    assert im.width % cols == im.height % rows == 0
    return im, (cols, rows, im.width // cols, im.height // rows)

def tile(im, grid, index):
    cols, rows, w, h = grid
    assert 0 <= index < cols * rows, index
    x, y = index % cols * w, (rows - 1 - index // cols) * h
    r = im.crop((x, y, x+w, y+h))
    assert r.getbbox(), index
    return r

def expand_sheet(base, grid, tiles, root, filename, dest_entry, key):
    old_cols, old_rows, w, h = grid
    original_count = old_rows * old_cols
    if min(tiles) < original_count:
        raise ValueError("Core 2 sprite index collides with an Astral Magic sprite")
    cols = 64
    rows = math.ceil((max(tiles)+1)/cols)
    out = Image.new('RGBA', (cols*w, rows*h))
    def insert(i, image):
        out.paste(image.resize((w,h), Image.Resampling.NEAREST),
                  ((i%cols)*w, (rows-1-i//cols)*h))
    for i in range(original_count):
        x, y = i % old_cols * w, (old_rows-1-i//old_cols)*h
        insert(i, base.crop((x,y,x+w,y+h)))
    for i, image in tiles.items():
        insert(i,image)
    out.save(root / filename)
    dest_entry['file'], dest_entry['tiles'] = filename, [cols, rows]
    print(f'{key}: preserved {original_count} local slots and {len(tiles)} stock indices')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('core',type=Path,help='Installed Soulash 2 data/mods/core_2')
    ap.add_argument('--mod',type=Path,default=Path(__file__).resolve().parents[1])
    args=ap.parse_args()
    core, mod = args.core, args.mod
    ids = [i for equipment in SETS.values() for i in equipment]
    assert len(set(ids))==15
    stock={}
    for p in (core/'entities').glob('*.json'):
        try: d=load(p)
        except ValueError: continue
        if isinstance(d,dict) and d.get('id') in ids: stock[d['id']]=p,d
    assert set(stock)==set(ids)
    for p in ['assets.json','character.json']:
        assert (mod/p).is_file()
    cmeta, ameta = load(core/'assets.json'), load(mod/'assets.json')
    base = copy.deepcopy(ameta)
    for x in base['graphics']['tilesheets']:
        if x['name']=='items': x.update(file='assets/items.png',tiles=[16,1])
        if x['name']=='glyph32': x.update(file='assets/glyphs.png',tiles=[16,4])
    index={}
    for key, filename in [('items','assets/armor_binding_items.png'),('glyph32','assets/armor_binding_glyphs.png')]:
        ai,ag=sheet(mod,base,key); ci,cg=sheet(core,cmeta,key); tiles={}
        for eid in ids:
            _, d=stock[eid]
            images=[d['item']['image']] if key=='items' else [f['index'] for f in d['glyph']['frames']]
            index[key,eid]=images
            for i in images:
                tiles[i]=tile(ci,cg,i)
        expand_sheet(ai,ag,tiles,mod,filename,next(x for x in ameta['graphics']['tilesheets'] if x['name']==key),key)
    save(mod/'assets.json',ameta)
    char=load(mod/'character.json'); acts=char.get('production_actions',[])
    char['production_actions']=[x for x in acts if x.get('id')!=ACTION]+[{
        'animation':'','askey':-1,'description':'Prepare a finished armor piece at an Alchemy Table for an Astral-Bound Armor recipe. This consumes the piece.',
        'equipment':False,'id':ACTION,'image':41,'key':'','name':'Prepare Armor for Binding',
        'required_tool':15,'sound':'','time_statistic_multiplier':0,'time_statistic_scale':0,'time_weight_scale':0
    }]
    save(mod/'character.json',char)
    totals=[]
    for kind,gear in SETS.items():
        expected_types=[4,1,7]
        names=[]
        res=[]
        for eid,typ,part in zip(gear,expected_types,('Torso','Head','Legs')):
            src,d=stock[eid]
            assert 'producer' not in d['components'] and d['item']['type']==typ and 'glyph_top' not in d
            names.append(d['name'])
            tokenid=f'{PREFIX}_Prepared_{kind}_{part}'
            res.append({'amount':1,'id':tokenid})
            overwrite=copy.deepcopy(d)
            overwrite['components'].append('producer')
            overwrite['producer']={'products':{ACTION:[{'amount':[1,1],'id':tokenid,'percent_chance':100}]},'time':1}
            overwrite['item']['image']=index['items',eid][0]
            for f,i in zip(overwrite['glyph']['frames'],index['glyph32',eid]):f['index']=i
            out=mod/'entities'/f'ArmorBindingStock_{kind}_{part}.json'
            save(out,overwrite,src)
            token={'components':['glyph','item','name','position_2d','value','weight'],'id':tokenid,
                'description':f'A finished {d["name"]} prepared at an Alchemy Table. Used to bind an animated suit of armor.',
                'name':f'Prepared {d["name"]}','glyph':copy.deepcopy(overwrite['glyph']),
                'item':{'image':overwrite['item']['image'],'type':16},
                'value':0,'weight':d['weight']}
            save(mod/'entities'/f'ArmorBindingPrepared_{kind}_{part}.json',token,src)
        p=mod/'entities'/f'Astral_Bound_{kind}_Armor.json'
        old=load(p); patched=copy.deepcopy(old)
        assert [r['id'] for r in old['craftable']['resources']] in [list(gear)+[WISP],[r['id'] for r in res]+[WISP]]
        patched['craftable']['resources']=res+[{'amount':1,'id':WISP}]
        patched['description']=f'At an Alchemy Table, use Prepare Armor for Binding on a finished {names[0]}, {names[1]}, and {names[2]}. Combine the prepared pieces and a Crystalized Astral Wisp to awaken Animated Armor for your settlement.'
        save(p,patched)
        totals.append((kind,names))
    print('Five original recipes and 15 one-for-one preparation actions:')
    for kind,names in totals:print(kind,', '.join(names))

if __name__=='__main__':main()

