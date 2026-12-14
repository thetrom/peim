"""RunPod API v2 helper for the PDF bake-off. Needs PEIM_RUNPOD_KEY in the environment.

Usage: rp.py create "NVIDIA L40S" 200 | list | balance | exec <pod> <cmd> | put <pod> <local> <remote>
       | getfile <pod> <remote> <local> | delete <pod>
Exec calls are capped at 25 s by the API: start long jobs with nohup and poll their log.
"""
import sys, os, json, urllib.request, urllib.error, base64, time

H = {'Authorization': 'Bearer ' + os.environ['PEIM_RUNPOD_KEY'], 'Content-Type': 'application/json'}
B = 'https://api.runpod.io/v2'
CHUNK = int(os.environ.get('RP_CHUNK', '3800'))


def call(method, path, body=None, timeout=120):
    req = urllib.request.Request(B + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers=H, method=method)
    for attempt in range(4):
        try:
            raw = urllib.request.urlopen(req, timeout=timeout).read()
            return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as e:
            return {'http': e.code, 'body': e.read()[:800].decode(errors='replace')}
        except Exception as e:  # network hiccup: retry with backoff
            err = repr(e)
            time.sleep(2 * (attempt + 1))
    return {'http': 0, 'body': err}


def ex(pid, cmd, t=25):
    return call('POST', f'/pods/{pid}/exec', {'command': ['bash', '-lc', cmd], 'timeoutSeconds': min(t, 25)}, timeout=60)


if __name__ == '__main__':
    op = sys.argv[1]
    if op == 'create':
        print(call('POST', '/pods', {'name': 'peim-bakeoff', 'image': 'runpod/pytorch:1.0.2-cu1281-torch280-ubuntu2404',
                                     'gpu': {'id': sys.argv[2], 'count': 1}, 'disk': int(sys.argv[3]), 'cloud': 'SECURE'}))
    elif op == 'list':
        print(json.dumps(call('GET', '/pods')))
    elif op == 'balance':
        print(call('GET', '/billing/balance'))
    elif op == 'exec':
        r = ex(sys.argv[2], sys.argv[3])
        if 'http' in r: print(r)
        print(r.get('stdout', ''), r.get('stderr', '')[-3000:], 'EXIT', r.get('exitCode'))
    elif op == 'delete':
        print(call('DELETE', '/pods/' + sys.argv[2]))
    elif op == 'put':
        d = base64.b64encode(open(sys.argv[3], 'rb').read()).decode(); p, dst = sys.argv[2], sys.argv[4]
        ex(p, f'mkdir -p $(dirname {dst}); rm -f {dst}.b64')
        per = CHUNK * 200  # the API allows 256 arguments of 4,096 characters per call
        for i in range(0, len(d), per):
            parts = [d[j:j+CHUNK] for j in range(i, min(i + per, len(d)), CHUNK)]
            r = call('POST', f'/pods/{p}/exec', {'command': ['bash', '-c', f'printf %s "$@" >> {dst}.b64', '_'] + parts, 'timeoutSeconds': 25})
            if r.get('exitCode') != 0: print('chunk failed', i, r); sys.exit(1)
        print(ex(p, f'base64 -d {dst}.b64 > {dst} && rm {dst}.b64 && wc -c {dst}').get('stdout'))
    elif op == 'getfile':
        p, src, out = sys.argv[2:5]; size = int(ex(p, f'stat -c %s {src}')['stdout']); c = 600000; buf = b''
        for off in range(0, size, c):
            buf += base64.b64decode(ex(p, f'dd if={src} bs={c} skip={off//c} count=1 status=none | base64 -w0')['stdout'])
        open(out, 'wb').write(buf); print(len(buf), 'bytes ->', out)
