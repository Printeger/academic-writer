"""Apply the inspected designer feedback as a new IAP figure edition."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import os
from pilot_calls import save, load
from illustrate import checksum, artifacts

DRONE = '''def aircraft(ax, x, y, scale=1.0):
    def p(u, v):
        return (x+scale*u, y+scale*v)
    for h in (-1,1):
        for k in (-1,1):
            hub = p(12*h, 11*k)
            line(ax,[p(0,0),hub],INK,4.0*scale,z=15)
            line(ax,[p(0,0),hub],WALL_EDGE,1.6*scale,z=16)
            circle(ax,*hub,8.6*scale,INSET,SECONDARY,0.65*scale,z=17)
            for direction in (-1,1):
                blade=[(0,0),(2,-1.4),(6,-1.1),(7,0),(4,0.8)]
                polygon(ax,[p(12*h+direction*(a*.8-b*.6*h*k),
                              11*k+direction*(a*.6*h*k+b*.8))
                            for a,b in blade],INK,z=18)
            circle(ax,*hub,1.35*scale,WHITE,INK,0.7*scale,z=19)
    polygon(ax,[p(a,b) for a,b in [(0,-11),(5,-7),(5,6),(3,9),(-3,9),(-5,6),(-5,-7)]],
            WHITE,INK,1.2*scale,z=20)
    polygon(ax,[p(-3,-4),p(0,-9),p(3,-4)],BLUE,z=21)
    line(ax,[p(0,-1),p(0,5)],SECONDARY,2*scale,z=21)


'''


def edition(art):
    before = art/"rendered"
    after = art/"final"
    original = before/"render.py"
    if checksum(original)!=load(art/"source.json")["script"]:
        raise ValueError("Source differs from inspected script")
    script=original.read_text()
    script=script[:script.index("def aircraft(")]+DRONE+script[script.index("def north_arrow("):]
    for old,new in [
        ("covariance(ax, *t(u, 165), z=7)", "covariance(ax, *t(u, 165), scale=0.82, z=7)"),
        ('65.5, 398.0, "Reflected"', '63.5, 400.0, "Reflected"'),
        ("Matched covariance","Matched variances"),
        ("with matched covariance","with matched variances"),
        ("Conceptual schematic (not literal experimental geometry)", "Schematic of the mirrored layouts"),
        ("Direct and reflected paths","c   Direct and reflected paths"),
        ("Signal arrival at the aircraft","d   Signal arrival at the drone"),
        ("reflected_path, WHITE, 2.9","reflected_path, WHITE, 4.1"),
        ("facet_width * 0.249","facet_width * 0.215"),
        ("(x1, 72.7)], RULE, 0.65","(x1, 72.7)], GRID, 0.34"),
        ("fontsize=size,","fontsize=size*1.055,"),
        ("Prescribed routes\", 10","Fixed-route trials\", 10")]:
        if old not in script:
            raise ValueError(old)
        script=script.replace(old,new)
    after.mkdir(mode=0o700)
    (after/"render.py").write_text(script)
    shutil.copyfile(before/"pairs.csv",after/"pairs.csv")
    subprocess.run([sys.executable,"-I","render.py"],cwd=after,check=True,
                   env=dict(os.environ,SOURCE_DATE_EPOCH="0",MPLBACKEND="Agg",PYTHONHASHSEED="0"))
    save(after/"manifest.json",artifacts(after,True))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("art",type=Path)
    edition(parser.parse_args().art)
