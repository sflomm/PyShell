import argparse

def agent(args):
    print('Agent:', args.remote, args.port)

def server(args):
    print('Server:', args.bind, args.port)

# Handling argparsers

parser = argparse.ArgumentParser(
    prog='PyShell',
    description='Server and agent for remote shell access',
    epilog='This program is meant to be used as a proof of concept and should never be used on systems without explicit permission from its owner.')
sub_parser = parser.add_subparsers(dest='mode', required=True)

prs_serv = sub_parser.add_parser('server')
prs_serv.add_argument('-b', '--bind', help='Local adress to bind to', default='0.0.0.0')
prs_serv.add_argument('-p', '--port', help='Local port to bind to', default=4444, type=int)
prs_serv.set_defaults(func=server)

prs_agent = sub_parser.add_parser('agent')
prs_agent.add_argument('-r', '--remote', help='Remote IP to connect to')
prs_agent.add_argument('-p', '--port', help='Remote port to connect to', type=int)
prs_agent.set_defaults(func=agent)

args = parser.parse_args()
args.func(args)
