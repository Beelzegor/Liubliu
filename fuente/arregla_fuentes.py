"""A las fuentes les faltaba dónde poner el acento en algunas vocales (ы en Golos; э ю я en Sofia). Aquí se les añade.
Uso único: python3 fuente/arregla_fuentes.py entrada.woff2 salida.woff2"""
import sys
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables as ot
from fontTools.varLib.instancer import instantiateVariableFont
a,b=sys.argv[1:]; t=TTFont(a); cm=t.getBestCmap(); m=cm[0x301]
w=instantiateVariableFont(TTFont(a),{"wght":700})["hmtx"]
for l in t["GPOS"].table.LookupList.Lookup:
    for s in l.SubTable:
        s=getattr(s,"ExtSubTable",s)
        if s.LookupType!=4 or m not in s.MarkCoverage.glyphs: continue
        d=dict(zip(s.BaseCoverage.glyphs,s.BaseArray.BaseRecord))
        for c in "аеиоуыэюяАЕИОУЫЭЮЯ":
            g=cm[ord(c)]
            if g in d: continue
            q=ot.Anchor(); q.Format=1; q.XCoordinate=round(w[g][0]/2); q.YCoordinate=d[cm[ord("о" if c.islower() else "О")]].BaseAnchor[0].YCoordinate
            r=ot.BaseRecord(); r.BaseAnchor=[q]; d[g]=r; print(c,q.XCoordinate,q.YCoordinate)
        o=sorted(d,key=t.getGlyphID); s.BaseCoverage.glyphs=o; s.BaseArray.BaseRecord=[d[g] for g in o]; s.BaseArray.BaseCount=len(o)
t.flavor="woff2"; t.save(b)
