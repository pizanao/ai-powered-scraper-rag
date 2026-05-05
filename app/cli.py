import argparse
from dataclasses import replace

from app.config import Settings
from app.demo_server import run as serve
from app.workflows import scrape, ask


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('serve-demo')
    a.add_argument('--host', default='127.0.0.1')
    a.add_argument('--port', type=int, default=9000)
    b = sub.add_parser('scrape')
    b.add_argument('--base-url')
    b.add_argument('--output-dir')
    c = sub.add_parser('ask')
    c.add_argument('--question', required=True)
    c.add_argument('--output-dir')
    args = parser.parse_args()
    s = Settings()
    if getattr(args, 'output_dir', None):
        s = replace(s, output_dir=args.output_dir)
    if args.cmd == 'serve-demo':
        serve(args.host, args.port)
    elif args.cmd == 'scrape':
        if args.base_url:
            s = replace(s, base_url=args.base_url)
        print(scrape(s))
    elif args.cmd == 'ask':
        print(ask(s, args.question).model_dump_json(indent=2))


if __name__ == '__main__':
    main()
