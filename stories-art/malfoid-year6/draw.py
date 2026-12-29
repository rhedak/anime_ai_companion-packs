"""Draw Year Five's pictures with gflow-cli (Google Flow), one at a time.

    python3 draw.py sheets.json [name ...]      (first: the owner approves the new people)
    python3 draw.py scenes.json [name ...]      (backgrounds, scenes and endings, in the order to draw them)

Each entry of the JSON list is {name, refs, prompt, aspect}; refs are paths relative to this folder.
A picture whose file is already in originals/ is skipped. Draws are 30 s apart (Flow's bot check came from parallel bursts),
and the run stops on the first failure other than a refused prompt, which is reported and skipped.
"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
PAUSE = 30


def main():
    jobs = json.load(open(os.path.join(HERE, sys.argv[1])))
    only = set(sys.argv[2:])
    first = True
    timeouts = 0
    skip = set(os.environ.get('SKIP', '').split(','))
    for job in jobs:
        if job['name'] in skip:
            continue
        if only and job['name'] not in only:
            continue
        out = os.path.join(HERE, 'originals', job['name'] + '.jpg')
        if os.path.exists(out):
            print('have', job['name'], flush=True)
            continue
        if not first:
            time.sleep(PAUSE)
        first = False
        # GFLOW names another gflow to run, e.g. "uv run --project ~/git/gflow-cli gflow" for a checkout
        # whose fix hides Chrome's window on macOS (gflow-cli PR #2080)
        gflow = os.path.expanduser(os.environ.get('GFLOW', 'gflow')).split()
        cmd = [os.path.expanduser(w) for w in gflow] + ['image', 'i2i' if job['refs'] else 't2i', job['prompt']]
        for r in job['refs']:
            cmd += ['--ref', os.path.normpath(os.path.join(HERE, r))]
        cmd += ['--model', 'nano3', '--aspect', job.get('aspect', '4:3'), '--count', '1', '--out-file', out]
        # GFLOW_PROJECT draws into an existing Flow project instead of creating one per picture
        # (2026-12-14: Flow's projects page changed and gflow 0.118 could not find its "add" button, exit 23)
        if os.environ.get('GFLOW_PROJECT'):
            cmd += ['--project', os.environ['GFLOW_PROJECT']]
        print('draw', job['name'], flush=True)
        # another gflow run (another session) may hold the signed-in profile: wait for it, never take it
        env = dict(os.environ, GFLOW_CLI_LEASE_WAIT_SECONDS='900')
        for attempt in range(6):
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=1800, env=env)
            tail = (p.stdout + p.stderr)[-1500:]
            if 'ProfileLockedError' not in tail:
                break
            print('profile busy, waiting', flush=True)
            time.sleep(PAUSE)
        if p.returncode == 47 or 'ModelQuotaReachedError' in tail:
            # gflow 0.118+ reads Flow's "usage limit" reply: the model's quota is used up, nothing charged
            print('LIMIT', job['name'], 'exit', p.returncode, '(Flow usage limit, not charged)\n' + tail[-600:], flush=True)
            sys.exit(2)
        if p.returncode == 10 or 'unusual activity' in tail:
            # Flow's bot check: no draw of any kind for an hour, so stop the whole run here
            print('BOT CHECK', job['name'], 'exit', p.returncode, '(not charged)\n' + tail[-600:], flush=True)
            sys.exit(3)
        if p.returncode != 0 or not os.path.exists(out):
            refused = 'FILTER' in tail or 'refus' in tail.lower() or 'policy' in tail.lower()
            # no picture within Flow's wait after submit: a silent refusal or the day's allowance;
            # skip it once, stop on the second in a row
            timeout = 'TransportTimeoutError' in tail
            if timeout:
                timeouts += 1
            print(('REFUSED ' if refused else 'TIMEOUT ' if timeout else 'FAILED ') + job['name'], 'exit', p.returncode,
                  '\n' + tail[-600:], flush=True)
            if not refused and not (timeout and timeouts < 2):
                sys.exit(1)
            continue
        timeouts = 0
        print('done', job['name'], flush=True)
    print('all done', flush=True)


if __name__ == '__main__':
    main()
