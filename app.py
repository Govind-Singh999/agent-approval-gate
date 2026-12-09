"""Evaluate proposed actions against explicit permissions and approval receipts."""
def run(data):
    allowed=set(data.get('allowed',[])); required=set(data.get('requires_approval',[])); approvals={(a['id'],a['action']) for a in data.get('approvals',[])}
    results=[]; seen=set()
    for a in data['actions']:
        key=(a['id'],a['action']); status='allowed'
        if a['id'] in seen: status='duplicate'
        elif a['action'] not in allowed: status='denied'
        elif a['action'] in required and key not in approvals: status='approval_required'
        seen.add(a['id']); results.append({'id':a['id'],'status':status})
    return results

if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__ or 'JSON command line tool')
    parser.add_argument('input',nargs='?',default=str(Path(__file__).with_name('example.json')))
    args=parser.parse_args()
    print(json.dumps(run(json.loads(Path(args.input).read_text(encoding='utf-8'))),indent=2,ensure_ascii=False))
