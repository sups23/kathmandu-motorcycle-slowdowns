"""Reproduce the simulation tables and SVGs with Python 3.11+; no dependencies."""
import bisect
import csv
import hashlib
import io
import json
import math
import statistics as st
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

OUT = Path(__file__).resolve().parent
DATA = OUT.parents[1]
ROOT = DATA.parent
CAUSES = 'SIGNAL QUEUE BUS PED ROUGH CONSTRUCTION FRICTION TURNING MARKET SLOW_LEAD_VEHICLE MERGING LEAD_TURN CROSSING_TURN PARKED_BIKE PARKED_CAR DELIVERY_STOP SPEED_BREAKER UNKNOWN'.split()


def table(name, header, rows):
    with (OUT / (name + '.csv')).open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(header.split())
        w.writerows(rows)


def runs(points, condition, duration):
    """Previous sample held until next fix, never across a gap >5 s."""
    out, start = [], None
    for i, (a, b) in enumerate(zip(points, points[1:])):
        ok = 0 < b[0] - a[0] <= 5 and condition(a)
        if ok and start is None:
            start = i
        if start is not None and (not ok or i == len(points)-2):
            end = i + int(ok)
            if points[end][0] - points[start][0] >= duration:
                out.append((start, end))
            start = None
    return out


def svg(name, title, labels, series, width=880):
    h = 105 + 28 * len(labels)
    peak = max(1, max(v for _, values, _ in series for v in values))
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" viewBox="0 0 {width} {h}">',
             '<rect width="100%" height="100%" fill="white"/>',
             f'<g font-family="sans-serif" fill="#172a40"><text x="24" y="30" font-size="22">{title}</text>',
             '<text x="24" y="51" font-size="13">Source: RoadLog corridor simulation, 64 traversals.</text>']
    for j, (label, values, colour) in enumerate(series):
        lines.append(f'<text x="{24+j*240}" y="76" fill="{colour}" font-size="13">{label}</text>')
        for i, (row, value) in enumerate(zip(labels, values)):
            y = 88 + 28*i + 11*j
            if j == 0:
                lines.append(f'<text x="24" y="{y+14}" font-size="12">{row}</text>')
            w = value*(width-280)/peak
            lines.append(f'<rect x="190" y="{y}" width="{w:.2f}" height="8" fill="{colour}"/><text x="{196+w:.2f}" y="{y+8}" font-size="10">{value:g}</text>')
    (OUT / (name + '.svg')).write_text('\n'.join(lines + ['</g></svg>']))


def cause_passages(events, qualified, inside):
    counts, links, passages = Counter(), Counter(), defaultdict(set)
    for trip, _, _, _, cause, chainage, _, episode in events:
        if trip in qualified and chainage != '' and inside(chainage):
            counts[cause] += 1
            links[cause] += bool(episode)
            passages[cause].add(trip)
    return counts, links, passages


def segment_delay(episodes, points, bounds, speeds, segments, directions):
    """Partition the existing linked windows; interpolate time only between GPS fixes."""
    totals = defaultdict(lambda: [0.0, 0.0, 0])
    times = {trip: [fix[0] for fix in fixes] for trip, fixes in points.items()}
    for episode in episodes:
        episode_id, trip, direction, _, start, end = episode[:6]
        start_index = bisect.bisect_left(times[trip], start)
        end_index = bisect.bisect_left(times[trip], end)
        fixes = points[trip][start_index:end_index + 1]
        assert fixes[0][0] == start and fixes[-1][0] == end
        portions = defaultdict(lambda: [0.0, 0.0])
        for first, last in zip(fixes, fixes[1:]):
            elapsed = last[0] - first[0]
            low, high = sorted((first[1], last[1]))
            if low == high:
                portions[first[2]][0] += elapsed
                continue
            for idx, (left, right) in enumerate(zip(bounds, bounds[1:])):
                distance = min(high, right) - max(low, left)
                if distance <= 0:
                    continue
                portions[idx][0] += elapsed * distance / (high - low)
                portions[idx][1] += distance * 3.6 / speeds[direction, idx]
        observed = sum(part[0] for part in portions.values())
        net = sum(actual - expected for actual, expected in portions.values())
        assert math.isclose(observed, episode[8], abs_tol=1e-6), episode_id
        assert math.isclose(net, episode[11], abs_tol=1e-6), episode_id
        for idx, (actual, expected) in portions.items():
            item = totals[direction, idx]
            item[0] += actual
            item[1] += expected
            item[2] += 1
    rows = []
    for direction in directions:
        for idx, segment in enumerate(segments):
            actual, expected, count = totals[direction, idx]
            rows.append((direction, idx + 1, segment['name'].split()[0], bounds[idx],
                         bounds[idx + 1], count, actual, expected, actual - expected))
    table('segment_delay', 'direction unit segment start_m end_m episodes_touching observed_s expected_s net_delay_s', rows)


def main():
    archive = DATA / 'roadlog-corridor-64-final.zip'
    report = json.loads(archive.with_suffix('.report.json').read_text())
    with archive.open('rb') as f:
        assert hashlib.file_digest(f, 'sha256').hexdigest() == report['archive_sha256']
    route = json.loads((ROOT / 'trip_coords.json').read_text())
    bounds = [0] + [p['distance_from_a_m'] for p in route['intersections']] + [route['corridor']['route_distance_m']]
    edges = []
    for s, seg in enumerate(route['segments']):
        xy = [(p['lng'] * 98500, p['lat'] * 111195) for p in seg['coordinates']]
        pieces = [(x, y, xx-x, yy-y, math.hypot(xx-x, yy-y)) for (x,y),(xx,yy) in zip(xy,xy[1:]) if (x,y)!=(xx,yy)]
        scale = (bounds[s+1]-bounds[s])/sum(p[-1] for p in pieces)
        c = bounds[s]
        for x,y,dx,dy,length in pieces:
            edges.append((x,y,dx,dy,length*length,c,length*scale))
            c += length*scale

    def project(lat, lon):
        x,y = lon*98500,lat*111195
        best,c = math.inf,0
        for xx,yy,dx,dy,d2,start,length in edges:
            u,v = x-xx,y-yy
            t = min(1,max(0,(u*dx+v*dy)/d2))
            d = (u-t*dx)**2+(v-t*dy)**2
            if d < best:
                best,c = d,start+t*length
        return c,math.sqrt(best)

    pts, commands, qa, refs, counts = {}, defaultdict(list), {}, defaultdict(list), Counter()
    with zipfile.ZipFile(archive) as z:
        def records(name):
            with z.open(name) as f:
                yield from csv.DictReader(io.TextIOWrapper(f, newline=''))
        trips = {r['id']:r for r in records('trips/trips.csv')}
        for r in records('events/events.csv'):
            assert r['trip_uuid'] == trips[r['trip_id']]['trip_uuid']
            assert r['primary_cause_code'] in CAUSES
            commands[r['trip_id']].append(r)
        for tid, tr in trips.items():
            assert not tr['exclusion_code'] and tr['route_diversion'] == 'false' and tr['non_traffic_stop'] == 'NONE' and tr['partial_traversal'] == 'false'
            p, streams = [], Counter()
            with z.open(f'sensors/trip_{tid}.csv') as f:
                reader = csv.reader(io.TextIOWrapper(f, newline=''))
                ix = {k:i for i,k in enumerate(next(reader))}
                for r in reader:
                    typ = r[ix['source_type']]
                    streams[typ] += 1
                    if typ != 'LOCATION' or r[ix['provider']].lower() != 'gps' or not r[ix['horizontal_accuracy_meters']] or float(r[ix['horizontal_accuracy_meters']]) > 25:
                        continue
                    t = int(r[ix['timestamp_ms']])/1000
                    if not int(tr['start_time_ms'])/1000 <= t <= int(tr['end_time_ms'])/1000:
                        continue
                    c, offset = project(float(r[ix['latitude']]),float(r[ix['longitude']]))
                    if offset > 50:
                        continue
                    s = min(10,bisect.bisect_right(bounds,c)-1)
                    v = float(r[ix['speed_kmh']]) if r[ix['speed_valid']].lower() in ('true','1') and r[ix['speed_kmh']] else None
                    p.append((t,c,s,v))
                    if v is not None:
                        refs[tr['direction'],s].append((v,tid))
            counts.update(streams)
            p.sort()
            pts[tid] = p
            gap = max((b[0]-a[0] for a,b in zip(p,p[1:])), default=math.inf)
            first,last = (0,bounds[-1]) if tr['direction']=='A_TO_B' else (bounds[-1],0)
            boundary = bool(p and abs(p[0][1]-first)<=50 and abs(p[-1][1]-last)<=50 and p[0][0]-int(tr['start_time_ms'])/1000<=5 and int(tr['end_time_ms'])/1000-p[-1][0]<=5)
            qa[tid] = (len(p),gap,boundary,streams)
    assert dict(counts) == report['stream_counts']
    assert sum(map(len,commands.values())) == report['event_count']

    dirs = sorted({r['direction'] for r in trips.values()})
    located, matched = {}, defaultdict(list)
    for tid,p in pts.items():
        ts = [a[0] for a in p]
        for e in commands[tid]:
            t = int(e['marker_time_ms'])/1000
            i = bisect.bisect_left(ts,t)
            candidates = ts[max(0,i-1):i+1]
            if candidates:
                f = min(candidates,key=lambda v:(abs(v-t),v))
                if abs(f-t)<=5:
                    located[e['event_id']] = p[bisect.bisect_left(ts,f)]
            if e['event_id'] in located:
                matched[tid].append(located[e['event_id']])
    table('traversal_quality','trip direction period date eligible_fixes longest_internal_gap_s boundaries all_markers_located strict_coverage locations accel gyro rotation marker_stream',
          ([tid,tr['direction'],tr['observation_period'],tr['study_date_local'],*qa[tid][:3],len(matched[tid])==len(commands[tid]),qa[tid][1]<=5 and qa[tid][2] and len(matched[tid])==len(commands[tid]),*(qa[tid][3][k] for k in ('LOCATION','ACCELEROMETER','GYROSCOPE','ROTATION','EVENT'))] for tid,tr in trips.items()))

    scenarios = [('primary',.70,.50,.80,.20),('stricter',.65,.45,.85,.20),('looser',.75,.55,.75,.20),('fastest_10pct',.70,.50,.80,.10),('fastest_30pct',.70,.50,.80,.30)]
    sensitivity=[]
    scenario_links=[]
    link_diagnostics=[]
    for name, start_f, core_f, end_f, fraction in scenarios:
        speeds = {k:st.median(sorted(v for v,_ in a)[-math.ceil(fraction*len(a)):]) for k,a in refs.items() if len(a)>=100 and len({tid for _,tid in a})>=5}
        events, episodes = [], []
        for tid,p in pts.items():
            d=trips[tid]['direction']
            tlist = [a[0] for a in p]
            ref = lambda a: speeds.get((d,a[2]))
            valid = lambda a: a[3] is not None and ref(a) is not None
            starts = runs(p,lambda a:valid(a) and a[3]<start_f*ref(a),5)
            cores = sorted(set(runs(p,lambda a:valid(a) and a[3]<core_f*ref(a),10)+runs(p,lambda a:valid(a) and a[3]<5,20)))
            ends = runs(p,lambda a:valid(a) and a[3]>end_f*ref(a),10)
            blocks = [i for i,(a,b) in enumerate(zip(p,p[1:])) if not valid(a) or b[0]-a[0]>5]
            windows=[]
            for a,_ in starts:
                if any(lo<=a<hi for lo,hi in ends):
                    continue
                j=bisect.bisect_left(blocks,a)
                limit=blocks[j] if j<len(blocks) else len(p)-1
                b=next((lo for lo,hi in ends if lo>a and hi<=limit),limit)
                complete=any(lo==b and hi<=limit for lo,hi in ends)
                core=[(lo,hi) for lo,hi in cores if a<=lo<hi<=b]
                if core:
                    windows.append((a,b,complete,max(hi-1 for _,hi in core),not complete and j<len(blocks)))
            groups=[]
            for e in sorted(commands[tid],key=lambda r:int(r['marker_time_ms'])):
                t=int(e['marker_time_ms'])/1000
                eligible=[w for w in windows if abs(tlist[w[0]]-t)<=3]
                if name=='primary':
                    nearest=min(windows,key=lambda w:abs(t-tlist[w[0]]),default=None)
                    lag=t-tlist[nearest[0]] if nearest else None
                    state=('linked' if eligible else 'inside_qualifying_window' if any(tlist[w[0]]<=t<tlist[w[1]] for w in windows)
                           else 'within_10s_of_qualifying_onset' if lag is not None and abs(lag)<=10
                           else 'within_3s_of_start_without_qualified_window' if any(abs(t-tlist[a])<=3 for a,_ in starts)
                           else 'other')
                    link_diagnostics.append((e['event_id'],state,lag))
                if eligible:
                    w=min(eligible,key=lambda w:(tlist[w[0]]>t,abs(tlist[w[0]]-t)))
                    groups.append((w,[e]))
                else:
                    events.append((tid,d,trips[tid]['observation_period'],e['event_id'],e['primary_cause_code'],*(located[e['event_id']][1:3] if e['event_id'] in located else ('','')),''))
            merged=[]
            for w,es in sorted(groups,key=lambda g:g[0][0]):
                if merged and w[0]<merged[-1][0][1]:
                    prev,pe=merged.pop()
                    end=max((prev,w),key=lambda x:(x[1],x[2]))
                    merged.append(((prev[0],end[1],end[2],max(prev[3],w[3]),end[4]),pe+es))
                else:
                    merged.append((w,es))
            for i,((a,b,complete,last_core,interrupted),es) in enumerate(merged,1):
                eid=f'{tid}-{i}'
                observed=tlist[b]-tlist[a]
                expected=0
                for u,v in zip(p[a:b],p[a+1:b+1]):
                    low,high=sorted((u[1],v[1]))
                    expected+=sum(max(0,min(high,hi)-max(low,lo))*3.6/speeds[d,s] for s,(lo,hi) in enumerate(zip(bounds,bounds[1:])) if min(high,hi)>max(low,lo) and (d,s) in speeds)
                delay=observed-expected
                stopped=sum(v[0]-u[0] for u,v in zip(p[a:b],p[a+1:b+1]) if u[3]<=1)
                episodes.append((eid,tid,d,trips[tid]['observation_period'],tlist[a],tlist[b],complete,interrupted,observed,stopped,tlist[b]-tlist[last_core] if complete else '',delay,max(0,delay),len(es),'+'.join(sorted({e['primary_cause_code'] for e in es}))))
                for e in es:
                    events.append((tid,d,trips[tid]['observation_period'],e['event_id'],e['primary_cause_code'],*(located[e['event_id']][1:3] if e['event_id'] in located else ('','')),eid))
        assert len(events)==report['event_count'] and sum(bool(e[-1]) for e in events)==sum(r[13] for r in episodes)
        scenario_links.extend((name,e[3],e[-1]) for e in events)
        for d in dirs:
            ep=[r for r in episodes if r[2]==d]
            sensitivity.append((name,d,len(ep),sum(r[13] for r in ep),sum(not r[6] for r in ep),sum(r[7] for r in ep),st.median(r[11] for r in ep) if ep else '',sum(r[11] for r in ep),sum(r[12] for r in ep)))
        if name=='primary':
            table('reference_speeds','direction segment speed_kmh observations contributing_trips',((d,s+1,v,len(refs[d,s]),len({t for _,t in refs[d,s]})) for (d,s),v in sorted(speeds.items())))
            table('commands','trip direction period event_id cause chainage_m segment_zero_based episode_id',events)
            table('episodes','episode_id trip direction period start_epoch_s end_epoch_s recovery_complete data_interrupted duration_s stopped_s recovery_s signed_delay_s positive_burden_s commands cause_combination',episodes)
            segment_delay(episodes, pts, bounds, speeds, route['segments'], dirs)
            primary_events,primary_episodes=events,episodes
            first=next((r for r in episodes if r[6]),None)
            if first:
                _,tid,d,_,a,b,*_=first
                table('example_speed_trace','epoch_s chainage_m speed_kmh reference_kmh',((t,c,v,speeds.get((d,s))) for t,c,s,v in pts[tid] if a-10<=t<=b+10))
    table('episode_sensitivity','scenario direction episodes linked_commands incomplete interrupted median_signed_delay_s sum_signed_delay_s positive_burden_s',sensitivity)
    table('scenario_links','scenario event_id episode_id',scenario_links)
    table('link_diagnostics','event_id timing_class marker_minus_nearest_qualifying_onset_s',link_diagnostics)

    cause_rows, episode_rows, recurrence, h1 = [], [], [], []
    cause_recurrence = []
    for d in dirs:
        periods=sorted({r['observation_period'] for r in trips.values() if r['direction']==d})
        for period in ['ALL']+periods:
            ids={tid for tid,tr in trips.items() if tr['direction']==d and (period=='ALL' or tr['observation_period']==period)}
            km=sum(float(trips[t]['distance_meters']) for t in ids)/1000
            ev=[e for e in primary_events if e[0] in ids]
            ep=[e for e in primary_episodes if e[1] in ids]
            known=sum(e[4]!='UNKNOWN' for e in ev)
            for c in CAUSES:
                a=[e for e in ev if e[4]==c]
                cause_rows.append((d,period,c,len(ids),km,len(a),len(ev),known,len(a)/len(ev) if ev else '',len(a)/known if known and c!='UNKNOWN' else '',len(a)/km,sum(bool(e[-1]) for e in a),sum(e[5]!='' for e in a)))
            for c in ['ALL']+sorted({r[-1] for r in ep}):
                a=[r for r in ep if c=='ALL' or r[-1]==c]
                summary=[]
                for col in (8,9,10,11):
                    vs=[r[col] for r in a if r[col]!='']
                    q=st.quantiles(vs,n=4,method='inclusive') if len(vs)>1 else [None]*3
                    summary.extend([len(vs),st.median(vs) if vs else '',q[0],q[2]])
                episode_rows.append((d,period,c,len(ids),km,len(a),len(a)/km,sum(r[13]>1 for r in a),sum(not r[6] for r in a),sum(r[11]<=0 for r in a),sum(r[11] for r in a),sum(r[12] for r in a),*summary))
            for grid in (0,50,100):
                cuts=bounds if not grid else list(range(0,bounds[-1],grid))+[bounds[-1]]
                for s,(lo,hi) in enumerate(zip(cuts,cuts[1:])):
                    # Require supported passage across the unit, allowing 50 m only at corridor endpoints.
                    qualified=set()
                    for tid in ids:
                        chunks=[]
                        for t,c,*_ in pts[tid]:
                            if not chunks or t-chunks[-1][0]>5:
                                chunks.append([t,c,c])
                            else:
                                part=chunks[-1]
                                part[:]=[t,min(part[1],c),max(part[2],c)]
                        if any(l<=lo+(50 if lo==0 else 0) and u>=hi-(50 if hi==bounds[-1] else 0) for _,l,u in chunks):
                            qualified.add(tid)
                    inside=lambda c: lo<=c<hi or c==hi==bounds[-1]
                    n=sum(any(inside(p[1]) for p in matched[t]) for t in qualified)
                    recurrence.append((d,period,grid,s+1,lo,hi,n,len(qualified),len(ids),n/len(qualified) if qualified else ''))
                    if grid == 0:
                        markers, links, passages = cause_passages(ev, qualified, inside)
                        assert len(set().union(*passages.values())) == n
                        for cause in CAUSES:
                            present = len(passages[cause])
                            cause_recurrence.append((d,period,s+1,route['segments'][s]['segment_id'],cause,markers[cause],present,len(qualified),links[cause],present/len(qualified) if qualified else ''))
        eligible=[tid for tid,tr in trips.items() if tr['direction']==d and qa[tid][1]<=5 and qa[tid][2] and len(matched[tid])==len(commands[tid])]
        dates={trips[t]['study_date_local'] for t in eligible}
        for s in range(11):
            h1.append((d,s+1,len(dates),len(eligible),sum(any(p[2]==s for p in matched[t]) for t in eligible),sum(tr['direction']==d for tr in trips.values())-len(eligible),'NOT_EVALUATED: generated days do not establish independence for field inference'))
    table('cause_frequency','direction period cause traversals exported_km commands all_commands known_commands share_all share_known commands_per_km linked spatial',cause_rows)
    table('episode_summary','direction period cause_combination traversals exported_km episodes episodes_per_km multi_command incomplete signed_nonpositive signed_total_s positive_burden_s duration_n duration_median_s duration_q1_s duration_q3_s stopped_n stopped_median_s stopped_q1_s stopped_q3_s recovery_n recovery_median_s recovery_q1_s recovery_q3_s delay_n delay_median_s delay_q1_s delay_q3_s',episode_rows)
    table('marker_persistence','direction period grid_m unit start_m end_m presence qualified_traversals total_traversals persistence',recurrence)
    table('marker_persistence_by_cause','direction period unit segment_id cause marker_count present_traversals qualified_traversals linked_marker_count persistence',cause_recurrence)
    table('h1_coverage','direction segment eligible_days eligible_traversals presence excluded_traversals assessment',h1)
    colours=['#087f8c','#a54821']
    svg('cause_frequency','Command labels by direction (count)',CAUSES,[(d,[r[5] for r in cause_rows if r[0]==d and r[1]=='ALL'],c) for d,c in zip(dirs,colours)])
    svg('marker_persistence','Marker persistence (% of qualified traversals)',[f'S{i:03}' for i in range(1,12)],[(d,[round(100*r[-1],1) if r[-1]!='' else 0 for r in recurrence if r[:3]==(d,'ALL',0)],c) for d,c in zip(dirs,colours)])
    svg('episode_sensitivity','Derived episodes by scenario (count)',[s[0] for s in scenarios],[(d,[r[2] for r in sensitivity if r[1]==d],c) for d,c in zip(dirs,colours)])


if __name__ == '__main__':
    main()
