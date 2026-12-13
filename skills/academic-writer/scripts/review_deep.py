"""Deep collaborative review. Preview is offline, --authorized sends, --replay is offline."""
import argparse
from pathlib import Path
from author_calls import encode, load
from deep_session import open_run, images, overview, route, PURPOSE


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pdf',type=Path)
    p.add_argument('run',type=Path)
    p.add_argument('--skim',type=Path,required=True)
    p.add_argument('--language',default='简体中文')
    p.add_argument('--workers',type=int,default=4)
    p.add_argument('--preview-images',type=Path)
    p.add_argument('--until',choices=['overview','sections','read','final'],default='final')
    p.add_argument("--index",action="store_true",help="Offline page:line index and editable section template")
    p.add_argument('--plan',type=Path)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument('--authorized',action='store_true')
    mode.add_argument('--replay',action='store_true')
    a = p.parse_args()
    if a.workers<1 or a.preview_images and (a.authorized or a.replay):
        p.error('Check workers or preview mode')
    skim = a.skim.read_text(encoding='utf8')
    run,pages,identity = open_run(a.pdf,a.run,skim,a.language,a.authorized,a.replay)
    if a.index:
        from reading_map import lines, propose
        print(encode(dict(lines=lines(pages),plan=propose(pages))))
        return
    if a.preview_images:
        a.preview_images.mkdir(mode=0o700,parents=True)
        for small in (False,True):
            images(a.pdf,a.preview_images,list(pages),small)
    if a.until=='overview':
        if not a.authorized and not a.replay:
            print(encode(dict(**identity,pages=pages,jobs={k+'0':[route(k+'0'),v] for k,v in PURPOSE.items()})))
            return
        overview(a.pdf,run,pages,skim,a.language,a.workers)
        return
    from deep_panel import panel
    panel(a,run,pages,identity)


if __name__=='__main__':
    main()
