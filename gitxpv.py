import requests as rq
import argparse
from colorama import Fore, Back, Style

# REFERENCIA https://github.com/shubham0d/dotGit-Expose-Scanner/blob/master/script.py

#.git Directories
g_drc = ['/logs', '/logs/..', '/logs/refs/../..', 
        '/info', '/info/..', 
        '/refs', '/refs/heads', '/refs/heads/../..', 
        '/objects', '/objects/..',
        '/hooks', '/hooks/..',
        ]
g_drc = dict.fromkeys(g_drc, "Index of")

#.git Files
g_drc['/HEAD'] = 'ref: refs/heads/main'

# Variáveis globais
vuln = []
tout = 4


def test_vuln(url):
    # Trying access /.git if True is vulnerable
    try:
        if v: print(f'Trying: {url}')
        r = rq.get(url, timeout=tout)
        if 'Index of /.git' in r.text:
            print(f'{Fore.GREEN}[*]\t{url} - VULNERABLE{Style.RESET_ALL}')
            vuln.append(url)
            return
    except:
        print(f'{Fore.RED}{url} --> AN EXCEPTION HAS OCURRED{Style.RESET_ALL}')

    # Try directory bypass?
    if bp is not True: return

    # Trying directory bypass
    for k in g_drc.keys():
        nurl = url + k
        if v: print(f'Trying: {nurl}')
        try:
            r = rq.get(nurl, timeout=tout)
            if g_drc[k] in r.text:
                vuln.append(nurl)
                print(f'{Fore.YELLOW}[*] {nurl}  --> POSSIBLE VULNERABLE{Style.RESET_ALL}')
            pass
        except:
            print(f'{Fore.RED}{url} --> AN EXCEPTION HAS OCURRED{Style.RESET_ALL}')

    
def git_url_check(url_list_file):
    target = []
    with open(url_list_file) as file:
        for i in file:
            l = i.strip()
            target.append(l)
    
        for link in target:
            test_vuln(link + '/.git')

        if v:
            print('\n######################## VULNERABLE HOSTS ########################')
            for i in vuln:
                print(f'{i} --> VULNERABLE')
        

if __name__ == '__main__':
    parser = argparse.ArgumentParser(prog='gitxpv', description='Check if a list of url\'s is vulnerable to git exposed.',
                                     usage='python3 gitxpv -l urls_file.txt')
    parser.add_argument('-l', '--list', required=True, help='File of the urls to test')
    parser.add_argument('-bp', '--bypass', action='store_true', help='Try directory bypass')
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose active')
    parser.add_argument('-o', '--out', help='txt output file')
    parser.add_argument('-t', '--timeout', help='request timeout')
    args = parser.parse_args()
    v = args.verbose
    bp = args.bypass
    if args.timeout == None:
        tout = 4
    else:
        tout = int(args.timeout)
    git_url_check(args.list)

    if args.out != None:
        with open(args.out, mode='w') as file:
            for i in vuln:
                file.write(i + '\n')



