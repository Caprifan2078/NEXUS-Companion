"""Native startup, local search and persistence. No AI engines required."""
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

BASE = 'http://127.0.0.1:18765'


def run(executable: pathlib.Path) -> None:
    with tempfile.TemporaryDirectory(prefix='nexus-smoke-') as tmp:
        root = pathlib.Path(tmp)
        docs = root / 'docs'
        docs.mkdir()
        report = docs / 'Smoke report.txt'
        report.write_text('synthetic test document', encoding='utf-8')
        config = root / 'config'
        config.mkdir()
        env = dict(os.environ, APPDATA=str(config), XDG_CONFIG_HOME=str(config))
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

        def start():
            process = subprocess.Popen([str(executable)], env=env,
                                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            try:
                for _ in range(100):
                    if process.poll() is not None:
                        raise RuntimeError(f'application exited: {process.returncode}')
                    try:
                        with opener.open(BASE, timeout=.3) as response:
                            html = response.read().decode('utf-8')
                        token = re.search(r"token='([0-9a-f]{32})'", html)
                        if token:
                            return process, token[1]
                    except OSError:
                        pass
                    time.sleep(.1)
                raise RuntimeError('startup timed out')
            except BaseException:
                stop(process)
                raise

        def stop(process):
            process.terminate()
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=10)

        def call(token, path, body=None):
            request = urllib.request.Request(BASE + '/api/' + path,
                data=None if body is None else json.dumps(body).encode(),
                headers={'X-Nexus-Token': token, 'Content-Type': 'application/json'})
            with opener.open(request, timeout=5) as response:
                return json.load(response)

        p, token = start()
        try:
            try:
                call('bad', 'jobs')
            except urllib.error.HTTPError as error:
                assert error.code == 403
            else:
                raise AssertionError('unauthenticated request accepted')
            assert call(token, 'jobs') == []
            j = call(token, 'jobs', {'query': 'Open document Smoke report', 'root': str(docs)})
            for _ in range(100):
                result = call(token, 'jobs')[0]
                if result['status'] in {'done', 'failed', 'cancelled'}:
                    break
                time.sleep(.1)
            assert result['status'] == 'done', result
            assert pathlib.Path(result['matches'][0]['path']).samefile(report), result
        finally:
            stop(p)
        p, token = start()
        try:
            result = call(token, 'jobs')[0]
            assert result['id'] == j['id'] and result['status'] == 'done', result
            call(token, 'clear', {})
            assert call(token, 'jobs') == []
        finally:
            stop(p)
    print('PASS: native startup, authentication, file search, restart persistence')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: startup_smoke.py EXECUTABLE')
    run(pathlib.Path(sys.argv[1]).resolve())
