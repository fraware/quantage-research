"""One-packet development investigator. No source names or labels are supplied."""
import ast
import json
from hashlib import sha256
from pathlib import Path
import re
import sys
import tokenize
from core.folds import questions
from core.estimators import threshold_questions, erased_phase
from phase17.pilot import decide as literal_law
from core.dependencies import aliases, repetitions
from core.infer import trajectories, phase_question
from core.states import states, event
from phase15.custody import fields, unique
from phase15.extract import UNSUPPORTED

ERRORS = (SyntaxError,tokenize.TokenError,AttributeError,StopIteration,*UNSUPPORTED)


def failed(path):
    return any(t['status']=='contradiction' for t in path.get('tests',[]))


def distinct_paths(rows):
    return [(x['scope'],x['origin'],x['n'],x['bindings'],x['stage'],x['stop'],
             x['classical'],x['mapping'],x['stages']) for x in rows]


def propose(src,context,rows):
    """Replace one controlled gate. Require a strict all-cut improvement everywhere affected."""
    if not any(map(failed,rows)) or any('unsupported' in r or 'limit' in r for r in rows):
        return None
    lines = src.splitlines(True)
    for pos in sorted({g[3] for r in rows if failed(r) for g in r['gates']}):
        line = lines[pos-1]
        match = re.fullmatch(r'\s*\w+\.(cx|cz|cnot)\([^()]+\)\s*(?:#.*)?',line)
        if not match:
            continue
        op = match[1]
        replacement = line.replace('.'+op+'(','.cx(' if op=='cz' else '.cz(',1)
        edited = ''.join(lines[:pos-1]+[replacement]+lines[pos:])
        try:
            after = trajectories(edited,context)
        except ERRORS:
            continue
        if any('unsupported' in r for r in after) or distinct_paths(after)!=distinct_paths(rows):
            continue
        comparisons = []
        for before,new in zip(rows,after,strict=True):
            if not failed(before):
                if before!=new:
                    break
                continue
            if (new['state']!='all cuts entangled' or not before.get('probe') or not new['tests']
                or any(t['status']!='compatible' for t in new['tests'])):
                break
            v = list(states(new['n'],new['gates']))[-1]
            comparisons.append(dict(width=new['n'],state=new['state'],law=new['readout'],
                                    probe_probability_after=str(event(v,before['probe']))))
        else:
            return dict(line=pos,before=line,after=replacement,sha256=sha256(edited.encode()).hexdigest(),
                        comparisons=comparisons,scope='ideal measured prefixes only, changed output law')
    return None


def investigate(src,context=''):
    """Separate ideal predicate diagnoses from unverified workflow-level claims."""
    try:
        tree = ast.parse(src)
        rows = trajectories(src,context)
        local = list(aliases(src,tree))
        repeat = list(repetitions(tree))
        folds = list(questions(tree))
        witnesses = list(threshold_questions(src,tree))
        ambiguity = list(erased_phase(tree))
    except ERRORS as exc:
        return dict(decision='abstain',reason=type(exc).__name__,paths=[],edit=None)
    for p in rows:
        question = phase_question(p)
        if question:
            p['measurement_ambiguity'] = question
    # Comparisons must see the same schema on original and edited traces.
    stripped = [{k:v for k,v in p.items() if k!='measurement_ambiguity'} for p in rows]
    edit = propose(src,context,stripped)
    decision,reason = 'abstain','no supported claim'
    if any(failed(p) and p.get('probe') and 'limit' not in p for p in rows):
        decision,reason = 'contradiction','ideal nonproduct claim'
    elif any(x['fidelity']==0.5 for item in local for x in item['records']):
        decision,reason = 'conditional conflict','local preparation interpretation'
    elif witnesses:
        decision,reason = 'conditional conflict','separable score above certification threshold'
    elif any(x['normalization'] for x in ambiguity):
        decision,reason = 'conditional conflict','unnormalized amplitude interpretation'
    elif ambiguity:
        decision,reason = 'ambiguous','counts alone under arbitrary-state interpretation'
    elif repeat:
        decision,reason = 'conditional conflict','literal copy count'
    elif any(p.get('stages') or p.get('tests') for p in rows):
        decisions = [t['status'] for p in rows for t in p.get('tests',[])]
        if any(s!='compatible' for s in decisions) or any(t['fidelity']!='1' for p in rows for t in p.get('stages',[])):
            reason = 'scope or stage needs review'
        else:
            decision,reason = 'compatible','selected predicates only'
    elif any(f.get('agrees') is False for f in folds):
        decision,reason = 'conditional conflict','unitary action or exposure'
    elif any(f.get('agrees') for f in folds):
        decision,reason = 'compatible','ideal exposure and action on supported paths'
    elif re.search(r'(?i)from (?:only )?(?:Z |computational.basis )?(?:counts|populations)',context) and any(
            p.get('measurement_ambiguity') for p in rows):
        decision,reason = 'ambiguous','Z law alone leaves phase undetermined'
    elif rows:
        reason = 'unbound statement'
    return dict(decision=decision,reason=reason,paths=rows,local=local,witnesses=witnesses,ambiguity=ambiguity,folds=folds,repetitions=repeat,edit=edit)


def packet(raw):
    obj = json.loads(raw.decode('utf8'),object_pairs_hook=unique)
    fields(obj,'source context domain environment')
    if not all(type(v)==str and v.strip() for v in obj.values()):
        raise ValueError('incomplete packet')
    report = investigate(obj['source'],obj['context'])
    # A literal distribution is an independent obligation. Block automatic
    # editing when the same packet already carries a specified readout.
    try:
        fallback = literal_law(raw)
    except ERRORS:
        fallback = dict(decision='abstain')
    if fallback['decision']=='contradiction':
        report.update(decision='contradiction', reason='literal ideal Z law', literal=fallback, edit=None)
    if report['edit'] and re.search(r'(?i)expected|outcomes|histogram|probabilit|counts',obj['context']):
        report.update(edit=None,blocked='dependent output contract needs review')
    if obj['domain'] not in ('ideal','diagnostic') or obj['environment'] not in ('ideal','static'):
        report.update(decision='abstain',reason='domain not supported',edit=None)
    return dict(packet=sha256(raw).hexdigest(),claim_domain='ideal zero-input, sampled bindings only',
                domain_supplied=obj['domain'],environment_supplied=obj['environment'],
                workflow='unverified',**report)


if __name__=='__main__':
    print(json.dumps(packet(Path(sys.argv[1]).read_bytes()),indent=2))
