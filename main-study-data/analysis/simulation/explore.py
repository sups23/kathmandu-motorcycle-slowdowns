"""Reproduce supplementary descriptive analyses after running run.py."""
import csv
import io
import itertools
import json
import math
import statistics as st
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

import run

OUT = run.OUT / 'exploratory'
DIRS = ('A_TO_B', 'B_TO_A')


def load(name):
    with (run.OUT / (name + '.csv')).open(newline='') as f:
        return list(csv.DictReader(f))


def group(rows, key):
    out = defaultdict(list)
    for r in rows:
        out[key(r)].append(r)
    return out


def main():
    OUT.mkdir(exist_ok=True)
    commands, episodes = load('commands'), load('episodes')
    ec, ee = (group(rows, lambda r:r['trip']) for rows in (commands,episodes))
    durations, spatial, pairs, co, stability, timing, provenance = [], [], [], [], [], [], []
    rank = []
    stopped_time_delay = []
    with zipfile.ZipFile(run.DATA / 'roadlog-corridor-64-final.zip') as z:
        with z.open('trips/trips.csv') as f:
            trips = {r['trip_uuid']:r for r in csv.DictReader(io.TextIOWrapper(f))}
    source = json.loads((run.DATA / 'roadlog-corridor-64-final.provenance.json').read_text())
    seen = set()
    for entry in source['sessions']:
        a,b = sorted((trips[u] for u in entry['trip_uuids']),key=lambda t:t['direction'])
        s=entry['session']
        assert (a['direction'],b['direction'])==DIRS
        assert a['observation_period']==b['observation_period']==s['period']
        assert a['study_date_local']==b['study_date_local']==s['date']
        assert int(b['start_time_ms'])>=int(a['end_time_ms']) and not ({a['id'],b['id']}&seen)
        seen.update((a['id'],b['id']))
        def metrics(t):
            c,e=ec[t['id']],ee[t['id']]
            return ((int(t['end_time_ms'])-int(t['start_time_ms']))/60000,len(c),len(c)*1000/float(t['distance_meters']),len(e),sum(float(r['positive_burden_s']) for r in e))
        x,y=metrics(a),metrics(b)
        pairs.append((s['id'],s['date'],s['period'],a['id'],b['id'],*x,*y,*(u-v for u,v in zip(x,y))))
    assert len(seen)==len(trips)==64
    pair_summary=[]
    for period in ['ALL']+sorted({r[2] for r in pairs}):
        for i,metric in enumerate(['travel_min','commands','commands_per_km','episodes','burden_s']):
            v=[r[15+i] for r in pairs if period in ('ALL',r[2])]
            pair_summary.append((period,metric,len(v),st.median(v),*st.quantiles(v,n=4,method='inclusive')[::2],sum(x>0 for x in v),sum(x<0 for x in v),sum(x==0 for x in v)))

    diagnostics={r['event_id']:r['timing_class'] for r in load('link_diagnostics')}
    classes=sorted(set(diagnostics.values()))
    config=source['configuration']
    grid=load('marker_persistence')
    frequency={(r['direction'],r['period']):r for r in load('cause_frequency') if r['cause']=='QUEUE'}
    outcomes={(r['direction'],r['period']):r for r in load('episode_summary') if r['cause_combination']=='ALL'}
    gothatar={(r['direction'],r['period']):r for r in grid if r['grid_m']=='0' and r['unit']=='10'}
    period_results=[]
    for period in ('MORNING','OFF_PEAK','EVENING'):
        for direction in DIRS:
            key=direction,period
            f,e,g=frequency[key],outcomes[key],gothatar[key]
            assert f['traversals']==e['traversals']==g['total_traversals']
            period_results.append((*key,e['traversals'],f['commands'],f['all_commands'],e['episodes'],e['delay_median_s'],g['presence'],g['qualified_traversals']))
    for d in DIRS:
        es=[r for r in episodes if r['direction']==d]
        cs=[r for r in commands if r['direction']==d]
        for subset,rows in [('all',es),('complete', [r for r in es if r['recovery_complete']=='True'])]:
            values=sorted((float(r['positive_burden_s']) for r in rows),reverse=True)
            total=sum(values)
            zero_stopped = [r for r in rows if float(r['stopped_s']) == 0]
            zero_delay = sum(float(r['positive_burden_s']) for r in zero_stopped)
            stopped_time_delay.append((
                d, subset, len(rows), len(zero_stopped), zero_delay, total,
                len(zero_stopped) / len(rows), zero_delay / total,
            ))
            k=math.ceil(len(values)/10)
            durations.append((d,subset,len(values),k,sum(values[:k]),total,sum(values[:k])/total))
            running=0
            for i,v in enumerate(values,1):
                running+=v
                rank.append((d,subset,i,i/len(values),running/total))
        for c in run.CAUSES:
            a=[r for r in cs if r['cause']==c]
            n=Counter(diagnostics[r['event_id']] for r in a)
            timing.append((d,c,len(a),*(n[k] for k in classes)))
        label_pairs=defaultdict(list)
        for r in es:
            for pair in itertools.combinations(r['cause_combination'].split('+'),2):
                label_pairs[pair].append(r)
        for (a,b),rows in sorted(label_pairs.items()):
            co.append((d,a,b,len(rows),len({r['trip'] for r in rows}),len(es)))
        for r in grid:
            if r['direction']!=d or r['period']!='ALL':
                continue
            lo,hi=float(r['start_m']),float(r['end_m'])
            matches=[a for a in cs if a['chainage_m'] and (lo<=float(a['chainage_m'])<hi or float(a['chainage_m'])==hi==7512)]
            # Density uses all eligible route traversals; persistence keeps its independent coverage denominator.
            spatial.append((d,int(r['grid_m']),int(r['unit']),lo,hi,len(matches),r['presence'],r['qualified_traversals'],r['total_traversals'],len(matches)/(int(r['total_traversals'])*(hi-lo)/1000)))
        for period, spec in sorted(config['periods'].items()):
            selected=[r for r in trips.values() if r['direction']==d and r['observation_period']==period]
            provenance.append(('period',d,period,spec['speed_factor'],len(selected),st.median((int(r['end_time_ms'])-int(r['start_time_ms']))/60000 for r in selected)))
        for r in load('reference_speeds'):
            if r['direction']==d:
                key=f"S{int(r['segment']):03}"
                provenance.append(('segment',d,key,config['cruise_mps'][key]*3.6,r['observations'],r['speed_kmh']))

    by_scenario=group(load('scenario_links'),lambda r:r['scenario'])
    command_direction={r['event_id']:r['direction'] for r in commands}
    for d in DIRS:
        def links(name):
            return {r['event_id']:r['episode_id'] for r in by_scenario[name] if r['episode_id'] and command_direction[r['event_id']]==d}
        base=links('primary')
        for scenario in by_scenario:
            if scenario=='primary':
                continue
            alt=links(scenario)
            common=base.keys()&alt.keys()
            cross=defaultdict(set)
            reverse=defaultdict(set)
            for e in common:
                cross[base[e]].add(alt[e])
                reverse[alt[e]].add(base[e])
            bg,ag=(group(m.items(),lambda x:x[1]) for m in (base,alt))
            exact=sum(any({e for e,_ in bg[b]}=={e for e,_ in ag[a]} for a in dest) for b,dest in cross.items())
            stability.append((d,scenario,len(bg),len(ag),len(common),len(base)-len(common),len(alt)-len(common),exact,sum(len(v)>1 for v in cross.values()),sum(len(v)>1 for v in reverse.values()),len(bg.keys()-cross.keys()),len(ag.keys()-reverse.keys())))

    run.OUT=OUT
    run.table('period_results','direction period traversals queue_commands all_commands linked_episodes median_excess_delay_s i5_present_traversals i5_qualified_traversals',period_results)
    run.table('paired_sessions','session date period trip_a trip_b a_travel_min a_commands a_commands_per_km a_episodes a_burden_s b_travel_min b_commands b_commands_per_km b_episodes b_burden_s delta_travel_min delta_commands delta_commands_per_km delta_episodes delta_burden_s',pairs)
    run.table('paired_summary','period metric pairs median_A_minus_B q1 q3 A_larger B_larger ties',pair_summary)
    run.table('delay_concentration','direction subset episodes top_count top_burden_s total_burden_s top_share',durations)
    run.table('delay_rank','direction subset rank ranked_episode_share cumulative_delay_share',rank)
    run.table('stopped_time_delay',
              'direction subset episodes zero_stopped_episodes zero_stopped_delay_s total_positive_delay_s '
              'zero_stopped_episode_share zero_stopped_delay_share', stopped_time_delay)
    run.table('linkage_by_label','direction label markers '+' '.join(classes),timing)
    run.table('shared_label_pairs','direction label_a label_b episodes distinct_trips all_episodes',co)
    run.table('chainage_density','direction grid_m unit start_m end_m markers presence qualified_trips route_trips markers_per_traversal_km',spatial)
    run.table('scenario_stability','direction scenario primary_episodes alternative_episodes common_linked_markers lost_linked_markers gained_linked_markers exact_marker_sets primary_split alternative_merged primary_no_shared_marker alternative_no_shared_marker',stability)
    run.table('input_comparison','comparison direction unit configured_value n processed_value',provenance)
    colours=['#087f8c','#a54821']
    run.svg('delay_concentration','Delay accounted for by the highest tenth of episodes (%)',['All episodes','Complete recovery only'],[(d,[round(100*r[-1],1) for r in durations if r[0]==d],c) for d,c in zip(DIRS,colours)])
    top_causes=[c for c in run.CAUSES if any(r[1]==c and r[2]>=20 for r in timing)]
    linked_col=3+classes.index('linked')
    run.svg('linkage_by_label','Command markers linked to episodes (%)',top_causes,[(d,[round(100*r[linked_col]/r[2],1) if r[2] else 0 for r in timing if r[0]==d and r[1] in top_causes],c) for d,c in zip(DIRS,colours)])
    run.svg('functional_density','Marker density (commands per traversal km)',[f'S{i:03}' for i in range(1,12)],[(d,[round(r[-1],1) for r in spatial if r[:2]==(d,0)],c) for d,c in zip(DIRS,colours)])
    run.svg('pair_direction','Sessions with the larger value in each direction (count)',['Travel time','Commands','Commands / km','Episodes','Delay burden'],[(d,[r[i] for r in pair_summary if r[0]=='ALL'],c) for i,d,c in zip((6,7),DIRS,colours)])


if __name__=='__main__':
    main()
