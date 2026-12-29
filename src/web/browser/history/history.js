/* ===========================================================================
 * How the Missal changed — the map, and what each act did to the text
 * ===========================================================================
 *
 * WHAT A READER PAYS FOR. The map file is a SPINE: every station's act, date,
 * authority, instrument, line, parents, and a count of what it changed. It
 * carries no prayer text and no diff at all. Opening a station fetches that
 * station's change set; asking to read the missal as it stood fetches that
 * state; following one prayer fetches that prayer's history. A reader who only
 * looks at the map downloads the map.
 *
 * WHAT THIS FILE DOES NOT DO, AND MUST NOT START DOING:
 *
 *   It does not work out what an act changed. `act-history structure` derives
 *   that from the same state computation `emit` commits, and writes it. If this
 *   file ever diffed two states itself there would be two answers to "what
 *   changed in 1955" inside one artifact, and the wrong one would be the one on
 *   screen.
 *
 *   It does not decide whether a station is `promulgated` or `printed`. That is
 *   read from the file. Inferring it from whether an instrument string happens
 *   to be present would turn "nobody has read the decree yet" into "no decree
 *   is claimed", which are different statements about evidence.
 *
 *   It does not name a station, a line, or a count of either. The act data is
 *   being extended — earlier missals, further rites, parallel lines — and every
 *   loop below reads what the file gives.
 *
 * ABSENCE STAYS ON SCREEN. A connector crossing an edition this record does not
 * carry is drawn broken. A unit whose words the tracer never read says so where
 * the words would stand. A unit whose state an act left unestablished prints its
 * marker rather than falling back to the inherited text. A station that changed
 * nothing says that too: an authority acted and this slice did not move.
 * ======================================================================== */

(function () {
  'use strict';

  const T = window.Triptych;

  /* ========================================================================
   * THE MODEL — the drawing's arithmetic, and nothing else
   * ========================================================================
   *
   * Three things, and the rest of the file owns none of them:
   *
   *   lanes      where each station sits on the canvas, from the graph alone
   *   afterBase  which stations on a line stand below a given one
   *   kinds      whether a station is `promulgated` or `printed`
   *
   * IT DOES NOT WORK OUT WHAT TWO LINES SHARE. `act-history` derives the shared
   * base from the act graph, proves that derivation against `git merge-base` on
   * the repository it emits, and writes the answer into the map file. This
   * reads it. A second search for a merge base here is the two-tables defect
   * with extra steps, and the wrong table would be the one on screen.
   *
   * IT DOES NOT DERIVE WHAT AN ACT CHANGED. That is computed once, by
   * `act-history structure`, out of the same state computation `emit` commits,
   * and arrives as a fragment this page reads. A second derivation here is how
   * two answers to "what changed in 1955" ship inside one artifact, and
   * guidance/the-shape.md section 2 is about exactly that pair.
   *
   * THE GRAPH IS A FOREST, NOT A TREE. Before Trent there are missals whose
   * descent is genuinely uncertain, and inventing an edge there is forbidden,
   * so the honest graph has several origins with no parent at all. Everything
   * below is written against that: no root is privileged, no station id is
   * named, no count of lines or stations is assumed.
   * ===================================================================== */

  const M = (function () {
    /* ------------------------------------------------------------------------
     * Two kinds of station
     *
     * `promulgated` against `printed` is a statement about EVIDENCE, it is read
     * and never inferred, and the rule now lives in the shared machinery
     * because a second page reads it too. This page names it and keeps its own
     * copy of nothing.
     * --------------------------------------------------------------------- */

    const KIND = T.stationKind;
    const PROMULGATED = KIND.PROMULGATED;
    const PRINTED = KIND.PRINTED;
    const UNSTATED = KIND.UNSTATED;
    const kindsAreStated = KIND.stated;
    const kindOf = KIND.of;

    /* ------------------------------------------------------------------------
     * Lanes
     *
     * The same shape a git graph uses, with two rules and no more.
     *
     * ROW. A station continues the track of a parent that is still that track's
     * head and stands on its own line; among several it takes the lowest such
     * track, which is what pulls a rejoining branch back toward the trunk instead
     * of leaving the trunk stranded. Anything else opens a track: a fork, a merge
     * arriving from elsewhere, and every root. Rows are never re-used once a
     * track has ended, because dropping an unrelated station into a dead row
     * would draw it as that line continuing.
     *
     * COLUMN. One to the right of every parent, and one to the right of whatever
     * already stands in this row. Columns are therefore compact rather than one
     * per station, and a forest of roots all begins at the left edge. The column
     * is a position in the descent, not a date -- the year under each station is
     * what carries time, and two stations sharing a column are two stations at
     * the same remove from their origins, which is what a transit map says.
     * --------------------------------------------------------------------- */

    function layout(stations) {
      const rows = [];        // row -> id currently at the end of that track
      const ends = [];        // row -> rightmost column used in that track
      const lineOf = new Map();
      const at = new Map();
      (stations || []).forEach(function (station) { lineOf.set(station.id, station.line); });

      (stations || []).forEach(function (station) {
        const parents = station.parents || [];
        let row = -1;
        parents.forEach(function (parent) {
          const found = rows.indexOf(parent);
          if (found === -1) return;
          if (lineOf.get(parent) !== station.line) return;
          if (row === -1 || found < row) row = found;
        });
        if (row === -1) row = rows.length;

        let col = 0;
        parents.forEach(function (parent) {
          const placed = at.get(parent);
          if (placed && placed.col + 1 > col) col = placed.col + 1;
        });
        const end = ends[row];
        if (end !== undefined && end + 1 > col) col = end + 1;

        rows[row] = station.id;
        ends[row] = col;
        at.set(station.id, { col: col, row: row });
      });
      return at;
    }

    // A readable reflow of the existing graph tracks, not a second ancestry
    // computation. Dates order labels within each line; distance is not time.
    // Print consumes this exact model. Browser-measured label heights may expand
    // a row, but never change its identity, order, track, or parent links.
    function wrapLabel(value, width) {
      const result = [];
      String(value || '').split(/\s+/).forEach(function (word) {
        const last = result.length - 1;
        if (last < 0 || result[last].length + word.length + 1 > width) result.push(word);
        else result[last] += ' ' + word;
      });
      return result;
    }

    function panelLayout(stations, lines, heights) {
      const at = layout(stations);
      const index = new Map(stations.map(function (s, i) { return [s.id, i]; }));
      const stationById = new Map(stations.map(function (s) { return [s.id, s]; }));
      const order = Array.from(new Set(stations.map(function (s) { return s.line; })));
      const panels = order.map(function (line, i) {
        const definition = (lines || []).find(function (row) { return row.id === line; });
        const members = stations.filter(function (s) { return s.line === line; })
          .sort(function (a, b) { return a.date.localeCompare(b.date) || index.get(a.id) - index.get(b.id); });
        const tracks = Array.from(new Set(members.map(function (s) { return at.get(s.id).row; }))).sort(function (a,b) { return a-b; });
        let top = 12;
        const nodes = members.map(function (s) {
          const height = Math.max(104, (heights && heights[s.id]) || 104);
          const node = {id: s.id, x: 40 + tracks.indexOf(at.get(s.id).row) * 28,
            y: top + 52, top: top, height: height, date: s.date, title: s.title,
            titleLines: wrapLabel(s.title, 80), track: tracks.indexOf(at.get(s.id).row)};
          top += height;
          return node;
        });
        return {id: 'line-' + line, line: line, label: definition ? definition.label : line,
          number: i + 1, width: 1000, textX: Math.max(130, 68 + tracks.length * 28),
          height: top + 12, tracks: tracks.length, nodes: nodes, edges: []};
      });
      const panelByStation = new Map();
      panels.forEach(function (p) { p.nodes.forEach(function (n) { panelByStation.set(n.id, p); }); });
      panels.forEach(function (panel) {
        const local = new Map(panel.nodes.map(function (n) { return [n.id,n]; }));
        panel.nodes.forEach(function (to) {
          const station = stationById.get(to.id);
          (station.parents || []).forEach(function (parent) {
            const origin = panelByStation.get(parent);
            if (!origin) return;
            const external = origin !== panel;
            const from = external ? {x: to.x + 28, y: to.y - 32} : local.get(parent);
            const bend = Math.min(28, Math.abs(to.y - from.y) / 2);
            const path = from.x === to.x
              ? 'M ' + from.x + ' ' + from.y + ' L ' + to.x + ' ' + to.y
              : from.x < to.x
                ? 'M ' + from.x + ' ' + from.y + ' L ' + to.x + ' ' + (from.y + bend) +
                  ' L ' + to.x + ' ' + to.y
                : 'M ' + from.x + ' ' + from.y + ' L ' + from.x + ' ' + (to.y - bend) +
                  ' L ' + to.x + ' ' + to.y;
            panel.edges.push({from: parent, to: to.id, path: path, external: external,
              fromPanel: origin.number, toPanel: panel.number,
              fromTitle: stationById.get(parent).title, toTitle: station.title,
              reception: (station.receptions || []).some(function (r) { return r.from === parent; })});
          });
        });
      });
      return panels;
    }

    // Presentation groups are declared by the source owner. No UI alias table
    // turns similar names into a new historical claim or a census of rites.
    function overviewModel(data) {
      const groups = new Map();
      (data.presentation_groups || []).forEach(function (g) {
        groups.set(g.id, {id:g.id, label:g.label, note:g.note || '', entries:[], entities:[]});
      });
      const endpoints = new Map();
      (data.entries || []).concat(data.relationship_entities || []).forEach(function (row) {
        const declared = row.presentation_group;
        const group = declared || {id:'unmapped:' + row.family, label:row.family + ' (unmapped)'};
        if (!groups.has(group.id)) groups.set(group.id, {id:group.id, label:group.label, note:'', entries:[], entities:[]});
        const entity = row.kind === 'textual-tradition';
        groups.get(group.id)[entity ? 'entities' : 'entries'].push(row);
        endpoints.set(row.id, {id:row.id, title:row.title || row.label,
          group:group.label, groupId:group.id, entity:entity,
          date:entity ? 'No dated book shown' : row.date_label,
          chronology:entity ? null : row.chronology, record:row});
      });
      const relations = (data.relationships || []).map(function (row, i) {
        return {id:row.id, number:i+1, label:row.label || row.kind, kind:row.kind,
          from:endpoints.get(row.from), to:endpoints.get(row.to), record:row};
      });
      return {groups:Array.from(groups.values()).filter(function (g) { return g.entries.length || g.entities.length; })
        .sort(function (a,b) { return a.label.localeCompare(b.label); }), relations:relations};
    }

    // A conventional radial network of declared presentation groups. Position
    // encodes connectivity only, never time, ancestry, or admission as an act.
    // Browser and print share this geometry and its complete relationship keys.
    function networkStyle(kind) {
      return {
        borrowing:{color:'#a4482d',dash:'',label:'Borrowing',width:6},
        reception:{color:'#176c79',dash:'16 5',label:'Reception',width:6},
        'shared-text':{color:'#715091',dash:'3 6',label:'Shared wording',width:6},
        'common-ancestry':{color:'#65742c',dash:'14 5 3 5',label:'Common ancestry',width:6},
        'edition-succession':{color:'#3c5f91',dash:'',label:'Edition succession',width:3}
      }[kind];
    }

    function networkLayout(data) {
      const model = overviewModel(data);
      const byGroup = new Map(model.groups.map(function (g) { return [g.id,g]; }));
      const adjacent = new Map();
      model.relations.forEach(function (r) {
        [r.from.groupId,r.to.groupId].forEach(function (id) { if (!adjacent.has(id)) adjacent.set(id,new Set()); });
        adjacent.get(r.from.groupId).add(r.to.groupId);
        adjacent.get(r.to.groupId).add(r.from.groupId);
      });
      const components = [], seen = new Set();
      Array.from(adjacent.keys()).sort().forEach(function (id) {
        if (seen.has(id)) return;
        const members = [], queue = [id]; seen.add(id);
        while (queue.length) {
          const next = queue.shift(); members.push(next);
          adjacent.get(next).forEach(function (other) { if (!seen.has(other)) { seen.add(other); queue.push(other); } });
        }
        components.push(members);
      });
      components.sort(function (a,b) { return b.length-a.length || a[0].localeCompare(b[0]); });
      return components.map(function (members, componentIndex) {
        members.sort(function (a,b) { return adjacent.get(b).size-adjacent.get(a).size || byGroup.get(a).label.localeCompare(byGroup.get(b).label); });
        const small = members.length <= 3;
        const width = small ? 1000 : 1800, height = small ? 480 : Math.max(1500,Math.ceil((members.length-1)/2)*126+180);
        const cx = width/2, cy = height/2, radius = Math.min(490,cy-180);
        const nodes = members.map(function (id,i) {
          const group = byGroup.get(id), angle = -Math.PI/2 + (i-1)*2*Math.PI/(members.length-1 || 1);
          const x = small ? members.length === 3 ? [500,220,780][i] : width*(i+1)/(members.length+1) : i === 0 ? cx : cx+radius*Math.cos(angle);
          const y = small ? members.length === 3 ? [70,290,290][i] : 170 : i === 0 ? cy : cy+radius*Math.sin(angle);
          return {id:id,label:group.label,x:x,y:y,labelX:x,labelY:y+50,anchor:'middle',
            labelLines:wrapLabel(group.label,small ? 20 : 25),hub:!small && i === 0,
            recordCount:group.entries.length,contextCount:group.entities.length,
            within:model.relations.filter(function (r) { return r.from.groupId === id && r.to.groupId === id; }).map(function (r) { return r.number; })};
        });
        nodes.forEach(function (node) {
          node.caption = node.recordCount ? node.recordCount+' record'+(node.recordCount === 1 ? '' : 's')
            : node.contextCount+' textual reference'+(node.contextCount === 1 ? '' : 's');
          if (node.within.length) node.caption += ' · '+node.within.length+' within-group link'+(node.within.length === 1 ? '' : 's');
        });
        if (!small) {
          [-1,1].forEach(function (side) {
            const sideNodes = nodes.slice(1).filter(function (n) { return (n.x < cx ? -1 : 1) === side; }).sort(function (a,b) { return a.y-b.y; });
            sideNodes.forEach(function (n,i) {
              n.labelX = side < 0 ? 30 : width-30;
              n.labelY = 80 + i*(height-280)/Math.max(1,sideNodes.length-1);
              n.anchor = side < 0 ? 'start' : 'end';
              const endX = side < 0 ? 365 : width-365;
              n.leader = 'M '+n.x+' '+n.y+' L '+endX+' '+n.labelY;
            });
          });
          nodes[0].labelY = cy-75;
        }
        const local = new Map(nodes.map(function (n) { return [n.id,n]; })), bundles = new Map();
        const relations = model.relations.filter(function (r) { return local.has(r.from.groupId); });
        relations.forEach(function (r) {
          if (r.from.groupId === r.to.groupId) return;
          let from = r.from.groupId, to = r.to.groupId;
          if (!r.record.directed && from > to) { const swap = from; from = to; to = swap; }
          const key = [from,to,r.kind,r.record.certainty].join('|');
          if (!bundles.has(key)) bundles.set(key,{from:from,to:to,kind:r.kind,certainty:r.record.certainty,directed:r.record.directed,numbers:[],ids:[]});
          bundles.get(key).numbers.push(r.number); bundles.get(key).ids.push(r.id);
        });
        const edges = Array.from(bundles.values());
        edges.forEach(function (e) {
          const a = local.get(e.from), b = local.get(e.to);
          const siblings = edges.filter(function (other) { return [other.from,other.to].sort().join('|') === [e.from,e.to].sort().join('|'); });
          const offset = (siblings.indexOf(e)-(siblings.length-1)/2)*34;
          const dx = b.x-a.x, dy = b.y-a.y, length = Math.hypot(dx,dy)||1;
          const ax = a.x+dx/length*16, ay = a.y+dy/length*16, bx = b.x-dx/length*20, by = b.y-dy/length*20;
          const orientation = e.from < e.to ? 1 : -1;
          let mx = (ax+bx)/2-dy/length*offset*orientation, my = (ay+by)/2+dx/length*offset*orientation;
          // Peripheral routes must not appear to stop at the central group.
          if (!small && !a.hub && !b.hub && Math.hypot(mx-cx,my-cy) < 180) {
            const distance = Math.hypot(mx-cx,my-cy);
            if (distance > 10) { mx += (mx-cx)/distance*300; my += (my-cy)/distance*300; }
            else { mx += -dy/length*300; my += dx/length*300; }
          }
          e.path = 'M '+ax+' '+ay+' Q '+mx+' '+my+' '+bx+' '+by;
          e.label = a.label+(e.directed ? ' → ' : ' ↔ ')+b.label+' · '+e.kind+' · '+e.certainty+' · '+e.numbers.map(function (n) { return 'R'+String(n).padStart(2,'0'); }).join(', ');
        });
        return {number:componentIndex+1,width:width,height:height,nodes:nodes,edges:edges,relations:relations.map(function (r) { return r.number; })};
      });
    }

    // An act of Church government (a diocese erected, a union, a bishop named) is a date in a
    // Church's life and not a change to its books. Such a record names no part of the Mass.
    function isChurchEvent(stage) {
      const held = stage.components || [];
      return held.length === 1 && held[0] === 'governance';
    }
    function partsLine(stage, say) {
      if (isChurchEvent(stage)) return 'Church government: no change to the Mass recorded';
      return 'Parts: ' + (stage.components || []).filter(function (one) { return one !== 'governance'; })
        .map(function (one) { return say ? say(one) : one; }).join(', ');
    }
    /** The transitions a layout may draw: with Church events off, none that ends at one. */
    function drawable(history, options) {
      const all = history.transitions || [];
      if (!options.hideChurchEvents) return all;
      const events = new Set((history.stages || []).filter(isChurchEvent).map(function (s) { return s.id; }));
      return all.filter(function (t) { return !events.has(t.from_stage) && !events.has(t.to_stage); });
    }

    // The data's own terms, in words a reader knows.
    const SAID = {
      'text-collated':'words compared', 'primary-description':'described in a source of the time',
      'scholarly-description':'described by a scholar', 'bibliographic-only':'known from book lists only',
      'documented':'shown by a source', 'provisional':'not yet confirmed',
      'not-transcribed':'text not read here', 'partial':'part of the text read here', 'complete':'whole text read here',
      'established':'made from the earlier book', 'attributed':'said by scholars to come from the earlier book',
      'unestablished':'not known to come from the earlier book',
      'attestation':'first known witness', 'publication':'published', 'approval':'approved',
      'effective':'in force', 'reconstruction':'date worked out by scholars',
      'witness-succession':'next known book', 'recension-branch':'new form of the book',
      'revision':'revision', 'reception':'taken over from elsewhere'
    };
    function say(term) { return SAID[term] || String(term || '').replace(/-/g,' '); }

    function stageStyle(level, status) {
      const styles = {
        'text-collated':{dash:'',width:3,label:'Words compared'},
        'primary-description':{dash:'',width:2,label:'Described in a source of the time'},
        'scholarly-description':{dash:'8 5',width:2,label:'Described by a scholar'},
        'bibliographic-only':{dash:'2 5',width:2,label:'Known from book lists only'}
      };
      const style = styles[level] || styles['bibliographic-only'];
      return {dash:status === 'provisional' ? '2 7' : style.dash,width:style.width,
        label:style.label+(status === 'provisional' ? ' · not yet confirmed' : '')};
    }

    // A dated chart, not an ancestry layout: equal years share x coordinates.
    // Vertical subrows only prevent label collisions. Only source transitions
    // supply connecting paths; sorting never supplies a historical parent.
    function stageLayout(history, options) {
      options = options || {};
      const stages = history.stages || [], transitions = drawable(history, options);
      const stageKeys = new Map(stages.map(function (s,i) { return [s.id,'S'+String(i+1).padStart(3,'0')]; }));
      const transitionKeys = new Map((history.transitions || []).map(function (t,i) { return [t.id,'T'+String(i+1).padStart(3,'0')]; }));
      const byId = new Map(stages.map(function (s) { return [s.id,s]; }));
      const sourceKeys=new Map((history.sources || []).map(function (s,i) { return [s.id,'C'+String(i+1).padStart(3,'0')]; }));
      const selected = options.traditions || (options.tradition ? [options.tradition] : null);
      const traditions = (history.traditions || []).filter(function (t) { return !selected || selected.includes(t.id); });
      const traditionIds = new Set(traditions.map(function (t) { return t.id; }));
      const inLanes = stages.filter(function (s) { return traditionIds.has(s.tradition_id); });
      const eligible = inLanes.filter(function (s) { return (options.includeProvisional || s.status === 'documented') && !(options.hideChurchEvents && isChurchEvent(s)); });
      const dated = eligible.filter(function (s) { return Number.isFinite(s.start_year) && Number.isFinite(s.end_year); });
      const allDated = stages.filter(function (s) { return Number.isFinite(s.start_year) && Number.isFinite(s.end_year) && (options.includeProvisional || s.status === 'documented'); });
      const min = allDated.length ? Math.min.apply(null,allDated.map(function (s) { return s.start_year; })) : null;
      const max = allDated.length ? Math.max.apply(null,allDated.map(function (s) { return s.end_year; })) : null;
      const start = Number.isFinite(options.start) ? options.start : min === null ? null : Math.floor(min/50)*50;
      let end = Number.isFinite(options.end) ? options.end : max === null ? null : Math.ceil(max/50)*50;
      if (end !== null && start !== null && end <= start) end = start+50;
      const width = Math.max(1000,options.width || 1600), x0 = 360, x1 = width-35;
      const x = function (year) { return x0+(year-start)/(end-start)*(x1-x0); };
      const clamp = function (value) { return Math.max(x0,Math.min(x1,value)); };
      const inWindow = start === null ? [] : dated.filter(function (s) { return s.end_year >= start && s.start_year <= end; });
      const visible = inWindow.filter(function (s) { return !options.stageIds || options.stageIds.includes(s.id); });
      const visibleIds=new Set(visible.map(function (s) { return s.id; }));
      const pairKey=function (a,b) { return JSON.stringify([a,b].sort()); };
      const pairCounts=new Map();
      transitions.forEach(function (t) {
        if ((!options.includeProvisional && t.status!=='documented') ||
            (!visibleIds.has(t.from_stage) && !visibleIds.has(t.to_stage))) return;
        const key=pairKey(t.from_stage,t.to_stage);
        pairCounts.set(key,(pairCounts.get(key) || 0)+1);
      });
      const nodeById = new Map(), cardWidth = 260, leading = 20;
      let top = 90;
      const lanes = traditions.map(function (tradition,laneIndex) {
        const rows = [];
        const nodes = visible.filter(function (s) { return s.tradition_id === tradition.id; })
          .sort(function (a,b) { return a.start_year-b.start_year || a.end_year-b.end_year || stages.indexOf(a)-stages.indexOf(b); })
          .map(function (stage) {
            const incoming = transitions.filter(function (t) { return t.to_stage === stage.id && (options.includeProvisional || t.status === 'documented'); })
              .map(function (t) { return {key:transitionKeys.get(t.id),transition:t}; });
            const year = (stage.start_year+stage.end_year)/2;
            const labelX = Math.max(x0,Math.min(x1-cardWidth,clamp(x(year))-20));
            const labelLines = wrapLabel(stage.label,26);
            const dateLines = wrapLabel(compactDateLine(stage),34).concat(
              stage.start_year<start || stage.end_year>end ? ['Its dates run past the years shown'] : []);
            const fullScopeLines = wrapLabel(partsLine(stage),34);
            const scopeLines=options.compact && !options.inlineSummary ? [] : fullScopeLines;
            const coverageLines = wrapLabel((stage.status === 'provisional' ? 'Not yet confirmed' : 'Shown by a source')+' · '+say(stage.text_coverage),34);
            const fullChangeLines = incoming.flatMap(function (entry) {
              const transition=entry.transition;
              const origin=byId.get(transition.from_stage);
              const fromLines=origin ? wrapLabel('From '+stageKeys.get(origin.id)+' · '+
                (Number.isFinite(origin.start_year) ? origin.date_label : 'unpositioned')+' · '+origin.label,34) : [];
              const change=(transition.changes || [])[0];
              const excerpt=function (label,text) {
                const clipped=text.length>220;
                return wrapLabel(label+(clipped ? ' (excerpt)' : '')+': '+(clipped ? text.slice(0,217)+'…' : text),34);
              };
              const details=change ? excerpt('Before',change.before).concat(excerpt('After',change.after)) : [];
              if ((transition.changes || []).length>1) details.push('More parts changed: open the entry.');
              const evidence=(transition.evidence || []).concat(change ? change.evidence || [] : []);
              const refs=Array.from(new Set(evidence.map(function (e) { return (sourceKeys.get(e.source_id) || e.source_id)+' · '+e.locus; })));
              return fromLines.concat(wrapLabel(entry.key+' · '+say(transition.kind)+' · '+
                say(transition.evidence_level)+(transition.status==='provisional' ? ' · not yet confirmed' : ''),34))
                .concat(wrapLabel(transition.summary,34),details,wrapLabel('Evidence: '+refs.join('; '),34));
            });
            const changeLines=options.compact
              ? (options.inlineSummary ? incoming.flatMap(function (entry) {
                const summary=entry.transition.summary;
                return wrapLabel(entry.key+' · '+(summary.length>180 ? summary.slice(0,177)+'… (excerpt)' : summary),34);
              }) : []) : fullChangeLines;
            const lineCount = labelLines.length+dateLines.length+scopeLines.length+coverageLines.length+changeLines.length;
            const cardHeight = 20+lineCount*leading+Math.max(0,incoming.length)*5;
            const left = Math.min(labelX,clamp(x(stage.start_year))), right = Math.max(labelX+cardWidth,clamp(x(stage.end_year)));
            let row = rows.findIndex(function (r) { return r.right+22 < left; });
            if (row < 0) { row=rows.length; rows.push({right:-Infinity,height:0,portClearance:0}); }
            rows[row].right=right; rows[row].height=Math.max(rows[row].height,cardHeight+55);
            const external=transitions.some(function (t) {
              return (options.includeProvisional || t.status==='documented') &&
                ((t.to_stage===stage.id && !visibleIds.has(t.from_stage)) || (t.from_stage===stage.id && !visibleIds.has(t.to_stage)));
            });
            if (external) rows[row].portClearance=45;
            transitions.forEach(function (t) {
              if (t.from_stage===stage.id || t.to_stage===stage.id) {
                const count=pairCounts.get(pairKey(t.from_stage,t.to_stage)) || 1;
                rows[row].portClearance=Math.max(rows[row].portClearance,(external ? 45 : 0)+(count-1)*32);
              }
            });
            return {id:stage.id,key:stageKeys.get(stage.id),stage:stage,row:row,x:clamp(x(year)),
              xStart:clamp(x(stage.start_year)),xEnd:clamp(x(stage.end_year)),
              clippedStart:stage.start_year<start,clippedEnd:stage.end_year>end,
              labelX:labelX,labelLines:labelLines,dateLines:dateLines,scopeLines:scopeLines,
              coverageLines:coverageLines,changeLines:changeLines,fullScopeLines:fullScopeLines,fullChangeLines:fullChangeLines,incoming:incoming,
              cardWidth:cardWidth,cardHeight:cardHeight,leading:leading};
          });
        // Pre-calculate same-row arc headroom so 4+ overlapping arcs expand the shared
        // row band cleanly without colliding with prior cards or clipping in print.
        const rowArcDepth = new Map();
        const localSet = new Set(nodes.map(function (n) { return n.id; }));
        const nodeRow = new Map(nodes.map(function (n) { return [n.id, n.row]; }));
        const nodeX = new Map(nodes.map(function (n) { return [n.id, n.x]; }));
        const rowSpans = new Map();
        transitions.forEach(function (t) {
          if (!options.includeProvisional && t.status !== 'documented') return;
          if (!localSet.has(t.from_stage) || !localSet.has(t.to_stage)) return;
          const r1 = nodeRow.get(t.from_stage), r2 = nodeRow.get(t.to_stage);
          if (r1 !== r2) return;
          const spans = rowSpans.get(r1) || [];
          const span = { left: Math.min(nodeX.get(t.from_stage), nodeX.get(t.to_stage)), right: Math.max(nodeX.get(t.from_stage), nodeX.get(t.to_stage)) };
          let trk = spans.findIndex(function (list) { return list.every(function (s) { return span.right < s.left || span.left > s.right; }); });
          if (trk < 0) { trk = spans.length; spans.push([]); }
          spans[trk].push(span);
          rowSpans.set(r1, spans);
          rowArcDepth.set(r1, Math.max(rowArcDepth.get(r1) || 0, spans.length));
        });
        const offsets=[], headrooms=[]; let cursor=top+50;
        rows.forEach(function (r, idx) {
          const depth = rowArcDepth.get(idx) || 0;
          const headroom = Math.max(80, 32 + Math.max(0, depth - 1) * 24);
          const clearance = headroom > 80 ? Math.max(r.portClearance, headroom - 44) : r.portClearance;
          cursor += clearance;
          offsets.push(cursor);
          headrooms.push(headroom);
          cursor += r.height;
        });
        nodes.forEach(function (node) {
          node.y=offsets[node.row]; node.labelY=node.y+30;
          node.rowHeadroom=headrooms[node.row]; node.rowBandTop=node.y-node.rowHeadroom;
          nodeById.set(node.id,node);
        });
        const height = Math.max(120,cursor-top+15);
        const lane = {id:tradition.id,label:tradition.label,tradition:tradition,index:(history.traditions || []).indexOf(tradition),
          top:top,height:height,nodes:nodes,labelLines:wrapLabel(tradition.label,27),
          visibleCount:nodes.length,totalCount:inLanes.filter(function (s) { return s.tradition_id===tradition.id; }).length};
        top+=height; return lane;
      });
      const edges = [], corridors=[], arcRows=new Map();
      transitions.forEach(function (transition) {
        if (!options.includeProvisional && transition.status !== 'documented') return;
        const fromNode=nodeById.get(transition.from_stage),toNode=nodeById.get(transition.to_stage);
        if (!fromNode && !toNode) return;
        const fromStage=byId.get(transition.from_stage),toStage=byId.get(transition.to_stage);
        if (!fromStage || !toStage) return;
        const port = function (stage,other) {
          const before = Number.isFinite(stage.end_year) && stage.end_year<start;
          const after = Number.isFinite(stage.start_year) && stage.start_year>end;
          const year=Number.isFinite(stage.start_year) && Number.isFinite(stage.end_year) ? (stage.start_year+stage.end_year)/2 : null;
          return {x:before ? x0 : after ? x1 : year===null ? other.x : clamp(x(year)),y:other.y-30};
        };
        const from=fromNode || port(fromStage,toNode),to=toNode || port(toStage,fromNode);
        const low=Math.min(from.y,to.y)-45,high=Math.max(from.y,to.y);
        let track=corridors.findIndex(function (ranges) { return ranges.every(function (r) { return high<r.low || low>r.high; }); });
        if (track<0) { track=corridors.length; corridors.push([]); }
        corridors[track].push({low:low,high:high});
        const gutter=x0-18-track*11;
        const clearance=22+(track%5)*5;
        const hasCorridor=fromNode && toNode && from.y!==to.y;
        const parallel=hasCorridor ? 0 : edges.filter(function (edge) {
          return pairKey(edge.from,edge.to)===pairKey(transition.from_stage,transition.to_stage);
        }).length;
        const sameRow=fromNode && toNode && from.y===to.y;
        let arcTrack=parallel;
        if (sameRow) {
          const tracks=arcRows.get(from.y) || [];
          const span={left:Math.min(from.x,to.x),right:Math.max(from.x,to.x)};
          let track=tracks.findIndex(function (ranges) {
            return ranges.every(function (r) { return span.right<r.left || span.left>r.right; });
          });
          if (track<0) { track=tracks.length; tracks.push([]); }
          tracks[track].push(span); arcRows.set(from.y,tracks); arcTrack=track;
        }
        const lift=Math.min(from.y,to.y)-28-arcTrack*32;
        const keyLabel=hasCorridor ? {x:gutter-5,y:(from.y+to.y)/2} : {x:(from.x+to.x)/2,y:sameRow ? from.y-3-arcTrack*24 : lift-5};
        const pairCount=pairCounts.get(pairKey(transition.from_stage,transition.to_stage)) || 1;
        const externalParallel=(!fromNode || !toNode) && from.x===to.x && pairCount>1;
        const side=from.x-x0>x1-from.x ? -1 : 1;
        const bend=from.x+side*(parallel+1)*60;
        if (externalParallel) {
          keyLabel.x=from.x+side*(parallel+1)*45+17;
          keyLabel.y=(from.y+to.y)/2+4;
        }
        if (hasCorridor) {
          const middle=keyLabel.y;
          const available=function (y) { return y>Math.min(from.y,to.y)+18 && y<Math.max(from.y,to.y)-18 &&
            edges.every(function (e) { return Math.abs(e.keyLabel.x-keyLabel.x)>=60 || Math.abs(e.keyLabel.y-y)>=24; }); };
          for (let offset=0;offset<Math.abs(from.y-to.y);offset+=24) {
            if (available(middle+offset)) { keyLabel.y=middle+offset; break; }
            if (available(middle-offset)) { keyLabel.y=middle-offset; break; }
          }
        }
        // Include the cubic extremum, key knockout and a four-unit paint margin.
        const arcBounds=sameRow ? {
          left:Math.min(from.x,to.x,keyLabel.x-43)-4,
          right:Math.max(from.x,to.x,keyLabel.x+3)+4,
          top:Math.min(from.y*.25+lift*.75-4,keyLabel.y-16),bottom:from.y+4
        } : null;
        // Every same-row arc must stay inside its row's reserved headroom band.
        const reservedBand = fromNode && fromNode.rowHeadroom ? fromNode.rowHeadroom : 80;
        if (arcBounds && arcBounds.top<from.y-reservedBand)
          throw Error('Chronology same-row arc tracks exceed the reserved row band: '+transitionKeys.get(transition.id));
        edges.push({id:transition.id,key:transitionKeys.get(transition.id),transition:transition,
          from:transition.from_stage,to:transition.to_stage,fromKey:stageKeys.get(transition.from_stage),toKey:stageKeys.get(transition.to_stage),
          fromStage:fromStage,toStage:toStage,fromPoint:{x:from.x,y:from.y},toPoint:{x:to.x,y:to.y},fromOutside:!fromNode,toOutside:!toNode,external:!fromNode || !toNode,
          keyLabel:keyLabel,arcTrack:sameRow ? arcTrack : null,arcBounds:arcBounds,
          path:fromNode && toNode && from.y!==to.y
            ? 'M '+from.x+' '+from.y+' V '+(from.y-clearance)+' H '+gutter+' V '+(to.y-clearance)+' H '+to.x+' V '+to.y
            : externalParallel
              ? 'M '+from.x+' '+from.y+' C '+bend+' '+from.y+' '+bend+' '+to.y+' '+to.x+' '+to.y
            : (!fromNode || !toNode) && from.x===to.x
              ? 'M '+from.x+' '+from.y+' L '+to.x+' '+to.y
              : 'M '+from.x+' '+from.y+' C '+from.x+' '+lift+' '+to.x+' '+lift+' '+to.x+' '+to.y,
          style:stageStyle(transition.evidence_level,transition.status)});
      });
      const ticks=[];
      if (start !== null) {
        const step=[1,5,10,25,50,100,200,500,1000,2000].find(function (s) { return (end-start)/s<=10; }) || 5000;
        for(let year=Math.ceil(start/step)*step;year<=end;year+=step) ticks.push({year:year,x:x(year)});
      }
      return {start:start,end:end,width:width,height:top+20,axis:{x0:x0,x1:x1,y:48,ticks:ticks},lanes:lanes,edges:edges,
        stageKeys:Object.fromEntries(stageKeys),transitionKeys:Object.fromEntries(transitionKeys),
        sourceKeys:Object.fromEntries((history.sources || []).map(function (s,i) { return [s.id,'C'+String(i+1).padStart(3,'0')]; })),
        unpositioned:eligible.filter(function (s) { return !Number.isFinite(s.start_year) || !Number.isFinite(s.end_year); }),
        provisional:inLanes.filter(function (s) { return s.status==='provisional'; }),
        counts:{visible:visible.length,dated:dated.length,outsideWindow:dated.length-inWindow.length,omittedFromPanel:inWindow.length-visible.length,
          documented:inLanes.filter(function (s) { return s.status==='documented'; }).length,
          provisional:inLanes.filter(function (s) { return s.status==='provisional'; }).length}};
    }

    function compactDateLine(stage) {
      const label = String(stage.date_label || '').trim();
      const kind = String(stage.date_kind || '').trim();
      if (!kind) return label;
      if (label.toLowerCase().indexOf(kind.toLowerCase()) !== -1) return label;
      return label + ' · ' + say(kind);
    }

    // Interactive Chronicle rail layout: compact typographic milestone cards on
    // a shared proportional year axis with clean arched top connectors and
    // smooth forward Bezier bridges (no backward left-gutter hairpins).
    // Print previews continue to use `stageLayout` unchanged.
    function railLayout(history, options) {
      options = options || {};
      const stages = history.stages || [], transitions = drawable(history, options);
      const stageKeys = new Map(stages.map(function (s, i) { return [s.id, 'S' + String(i + 1).padStart(3, '0')]; }));
      const transitionKeys = new Map((history.transitions || []).map(function (t, i) { return [t.id, 'T' + String(i + 1).padStart(3, '0')]; }));
      const byId = new Map(stages.map(function (s) { return [s.id, s]; }));
      const selected = options.traditions || (options.tradition ? [options.tradition] : null);
      const rawTraditions = (history.traditions || []).filter(function (t) { return !selected || selected.includes(t.id); });
      const traditions = selected
        ? selected.map(function (id) { return rawTraditions.find(function (t) { return t.id === id; }); }).filter(Boolean)
        : rawTraditions;
      const traditionIds = new Set(traditions.map(function (t) { return t.id; }));
      const inLanes = stages.filter(function (s) { return traditionIds.has(s.tradition_id); });
      const eligible = inLanes.filter(function (s) { return (options.includeProvisional || s.status === 'documented') && !(options.hideChurchEvents && isChurchEvent(s)); });
      const dated = eligible.filter(function (s) { return Number.isFinite(s.start_year) && Number.isFinite(s.end_year); });
      const allDated = stages.filter(function (s) { return Number.isFinite(s.start_year) && Number.isFinite(s.end_year) && (options.includeProvisional || s.status === 'documented'); });
      const min = allDated.length ? Math.min.apply(null, allDated.map(function (s) { return s.start_year; })) : null;
      const max = allDated.length ? Math.max.apply(null, allDated.map(function (s) { return s.end_year; })) : null;
      const start = Number.isFinite(options.start) ? options.start : min === null ? null : Math.floor(min / 50) * 50;
      let end = Number.isFinite(options.end) ? options.end : max === null ? null : Math.ceil(max / 50) * 50;
      if (end !== null && start !== null && end <= start) end = start + 50;
      const width = Math.max(1080, options.width || 1320), x0 = 240, x1 = width - 24;
      const x = function (year) { return x0 + (year - start) / (end - start) * (x1 - x0); };
      const clamp = function (value) { return Math.max(x0, Math.min(x1, value)); };
      const inWindow = start === null ? [] : dated.filter(function (s) { return s.end_year >= start && s.start_year <= end; });
      const visible = inWindow.filter(function (s) { return !options.stageIds || options.stageIds.includes(s.id); });
      const visibleIds = new Set(visible.map(function (s) { return s.id; }));
      const pairKey = function (a, b) { return JSON.stringify([a, b].sort()); };
      const pairCounts = new Map();
      transitions.forEach(function (t) {
        if ((!options.includeProvisional && t.status !== 'documented') ||
            (!visibleIds.has(t.from_stage) && !visibleIds.has(t.to_stage))) return;
        const key = pairKey(t.from_stage, t.to_stage);
        pairCounts.set(key, (pairCounts.get(key) || 0) + 1);
      });
      const nodeById = new Map(), cardWidth = 198, leading = 16;
      const shortCardDate = function (stage) {
        const full = compactDateLine(stage);
        if (full.length <= 27) return full;
        const yr = stage.start_year === stage.end_year ? String(stage.start_year) : (stage.start_year + '–' + stage.end_year);
        const kind = String(stage.date_kind || '').trim();
        const brief = kind ? yr + ' · ' + say(kind) : yr;
        return brief.length <= 28 ? brief : brief.slice(0, 27) + '…';
      };
      let top = 72;
      const lanes = traditions.map(function (tradition) {
        const rows = [];
        const nodes = visible.filter(function (s) { return s.tradition_id === tradition.id; })
          .sort(function (a, b) { return a.start_year - b.start_year || a.end_year - b.end_year || stages.indexOf(a) - stages.indexOf(b); })
          .map(function (stage) {
            const incoming = transitions.filter(function (t) { return t.to_stage === stage.id && (options.includeProvisional || t.status === 'documented'); })
              .map(function (t) { return { key: transitionKeys.get(t.id), transition: t }; });
            const year = (stage.start_year + stage.end_year) / 2;
            const rawX = clamp(x(year));
            const labelX = Math.max(x0, Math.min(x1 - cardWidth - 10, rawX - 16));
            const wrapped = wrapLabel(stage.label, 23);
            const labelLines = wrapped.length > 2 ? [wrapped[0], wrapped[1].slice(0, 20) + '…'] : wrapped;
            const dateText = shortCardDate(stage);
            const clipped = stage.start_year < start || stage.end_year > end;
            const rawHint = isChurchEvent(stage) ? 'Church government' : incoming.length === 1
              ? incoming[0].key + ' · ' + say(incoming[0].transition.kind)
              : incoming.length > 1
                ? incoming.length + ' recorded changes'
                : '';
            const changeHint = rawHint.length <= 28 ? rawHint : rawHint.slice(0, 27) + '…';
            const cardHeight = 16 + labelLines.length * leading + 15 + (clipped ? 14 : 0) + (changeHint ? 14 : 0);
            const left = Math.min(labelX, clamp(x(stage.start_year)));
            const right = Math.max(labelX + cardWidth, clamp(x(stage.end_year)));
            let row = rows.findIndex(function (r) { return r.right + 14 < left; });
            if (row < 0) { row = rows.length; rows.push({ right: -Infinity, height: 0, topPad: 38 }); }
            rows[row].right = right;
            rows[row].height = Math.max(rows[row].height, cardHeight + 24);
            const hasExt = transitions.some(function (t) {
              return (options.includeProvisional || t.status === 'documented') &&
                ((t.to_stage === stage.id && !visibleIds.has(t.from_stage)) || (t.from_stage === stage.id && !visibleIds.has(t.to_stage)));
            });
            const extDirs = new Set();
            transitions.forEach(function (t) {
              if (!options.includeProvisional && t.status !== 'documented') return;
              if (t.from_stage === stage.id && !visibleIds.has(t.to_stage)) extDirs.add('out');
              if (t.to_stage === stage.id && !visibleIds.has(t.from_stage)) extDirs.add('in');
            });
            if (hasExt) rows[row].topPad = Math.max(rows[row].topPad, extDirs.size > 1 ? 94 : 68);
            return {
              id: stage.id, key: stageKeys.get(stage.id), stage: stage, row: row,
              x: rawX, xStart: clamp(x(stage.start_year)), xEnd: clamp(x(stage.end_year)),
              clippedStart: stage.start_year < start, clippedEnd: stage.end_year > end,
              labelX: labelX, labelLines: labelLines, dateText: dateText,
              clippedNote: clipped ? 'Its dates run past the years shown' : '',
              changeHint: changeHint, incoming: incoming,
              cardWidth: cardWidth, cardHeight: cardHeight, leading: leading
            };
          });
        // Pre-calculate overhead arc clearance needed per row in this lane
        const rowArcDepth = new Map();
        const localSet = new Set(nodes.map(function (n) { return n.id; }));
        const nodeRow = new Map(nodes.map(function (n) { return [n.id, n.row]; }));
        const nodeX = new Map(nodes.map(function (n) { return [n.id, n.x]; }));
        const rowSpans = new Map();
        transitions.forEach(function (t) {
          if (!options.includeProvisional && t.status !== 'documented') return;
          if (!localSet.has(t.from_stage) || !localSet.has(t.to_stage)) return;
          const r1 = nodeRow.get(t.from_stage), r2 = nodeRow.get(t.to_stage);
          if (r1 !== r2) return;
          const spans = rowSpans.get(r1) || [];
          const span = { left: Math.min(nodeX.get(t.from_stage), nodeX.get(t.to_stage)), right: Math.max(nodeX.get(t.from_stage), nodeX.get(t.to_stage)) };
          let trk = spans.findIndex(function (list) { return list.every(function (s) { return span.right < s.left || span.left > s.right; }); });
          if (trk < 0) { trk = spans.length; spans.push([]); }
          spans[trk].push(span);
          rowSpans.set(r1, spans);
          rowArcDepth.set(r1, Math.max(rowArcDepth.get(r1) || 0, spans.length));
        });
        const offsets = [];
        let cursor = top + 14;
        rows.forEach(function (r, idx) {
          const depth = rowArcDepth.get(idx) || 0;
          const neededPad = Math.max(r.topPad, 40 + depth * 22);
          cursor += neededPad;
          offsets.push(cursor);
          cursor += r.height;
        });
        nodes.forEach(function (node) {
          node.y = offsets[node.row];
          node.labelY = node.y + 28;
          nodeById.set(node.id, node);
        });
        const height = Math.max(108, cursor - top + 14);
        const lane = {
          id: tradition.id, label: tradition.label, tradition: tradition,
          index: (history.traditions || []).indexOf(tradition),
          top: top, height: height, nodes: nodes,
          labelLines: wrapLabel(tradition.label, 22),
          visibleCount: nodes.length,
          totalCount: inLanes.filter(function (s) { return s.tradition_id === tradition.id; }).length
        };
        top += height;
        return lane;
      });
      const edges = [], bundles = [], arcRows = new Map(), placedKeyLabels = [];
      const decollideLabel = function (lx, ly) {
        let bestX = Math.max(x0 + 22, Math.min(x1 - 22, lx));
        let bestY = ly;
        const collides = function (cx, cy) {
          return placedKeyLabels.some(function (p) { return Math.abs(p.x - cx) < 42 && Math.abs(p.y - cy) < 19; });
        };
        if (!collides(bestX, bestY)) { placedKeyLabels.push({ x: bestX, y: bestY }); return { x: bestX, y: bestY }; }
        for (let step = 1; step <= 8; step += 1) {
          const candidates = [
            { x: bestX, y: bestY - step * 19 },
            { x: bestX, y: bestY + step * 19 },
            { x: Math.min(x1 - 22, bestX + step * 26), y: bestY },
            { x: Math.max(x0 + 22, bestX - step * 26), y: bestY }
          ];
          for (let i = 0; i < candidates.length; i += 1) {
            if (candidates[i].y > 58 && !collides(candidates[i].x, candidates[i].y)) {
              placedKeyLabels.push(candidates[i]);
              return candidates[i];
            }
          }
        }
        placedKeyLabels.push({ x: bestX, y: bestY });
        return { x: bestX, y: bestY };
      };
      // Group off-window / cross-tradition external transitions sharing a hub
      // stage and direction so dense hubs (e.g. 1570 Pius V, 1604 Clement VIII)
      // bundle >=2 external continuations into one interactive chip instead of
      // crossing curves and colliding pills. Keep a deep-linked selected
      // transition unbundled so keyboard focus return lands on its exact ID.
      const selectedTransitionId = options.selectedTransitionId || null;
      const extGroups = new Map();
      transitions.forEach(function (transition) {
        if (!options.includeProvisional && transition.status !== 'documented') return;
        const fromNode = nodeById.get(transition.from_stage), toNode = nodeById.get(transition.to_stage);
        if ((!fromNode && !toNode) || (fromNode && toNode)) return;
        const fromStage = byId.get(transition.from_stage), toStage = byId.get(transition.to_stage);
        if (!fromStage || !toStage) return;
        if (transition.id === selectedTransitionId) return;
        const hubNode = fromNode || toNode;
        const dir = fromNode ? 'out' : 'in';
        const gKey = hubNode.id + '|' + dir;
        if (!extGroups.has(gKey)) extGroups.set(gKey, { hubNode: hubNode, dir: dir, items: [] });
        extGroups.get(gKey).items.push({
          id: transition.id,
          key: transitionKeys.get(transition.id),
          transition: transition,
          fromStage: fromStage,
          toStage: toStage,
          otherStage: fromNode ? toStage : fromStage,
          otherKey: stageKeys.get(fromNode ? transition.to_stage : transition.from_stage),
          style: stageStyle(transition.evidence_level, transition.status)
        });
      });
      const bundledIds = new Set();
      extGroups.forEach(function (grp) {
        if (grp.items.length < 2) return;
        grp.items.sort(function (a, b) {
          const ay = Number.isFinite(a.otherStage.start_year) ? a.otherStage.start_year : 99999;
          const by = Number.isFinite(b.otherStage.start_year) ? b.otherStage.start_year : 99999;
          return ay - by || a.key.localeCompare(b.key);
        });
        grp.items.forEach(function (item) { bundledIds.add(item.id); });
        bundles.push({
          id: grp.hubNode.id + '-' + grp.dir,
          hubId: grp.hubNode.id,
          hubKey: grp.hubNode.key,
          hubStage: grp.hubNode.stage,
          hubNode: grp.hubNode,
          direction: grp.dir,
          hubPoint: { x: grp.hubNode.x, y: grp.hubNode.y },
          edges: grp.items,
          count: grp.items.length,
          label: grp.dir === 'in'
            ? ('← +' + grp.items.length + ' outside view')
            : ('+' + grp.items.length + ' outside view →')
        });
      });
      transitions.forEach(function (transition) {
        if (!options.includeProvisional && transition.status !== 'documented') return;
        if (bundledIds.has(transition.id)) return;
        const fromNode = nodeById.get(transition.from_stage), toNode = nodeById.get(transition.to_stage);
        if (!fromNode && !toNode) return;
        const fromStage = byId.get(transition.from_stage), toStage = byId.get(transition.to_stage);
        if (!fromStage || !toStage) return;
        const port = function (stage, other) {
          const before = Number.isFinite(stage.end_year) && stage.end_year < start;
          const after = Number.isFinite(stage.start_year) && stage.start_year > end;
          const yr = Number.isFinite(stage.start_year) && Number.isFinite(stage.end_year) ? (stage.start_year + stage.end_year) / 2 : null;
          return { x: before ? x0 : after ? x1 : yr === null ? other.x : clamp(x(yr)), y: other.y - 34 };
        };
        const from = fromNode || port(fromStage, toNode), to = toNode || port(toStage, fromNode);
        const parallel = edges.filter(function (edge) {
          return pairKey(edge.from, edge.to) === pairKey(transition.from_stage, transition.to_stage);
        }).length;
        const sameRow = Boolean(fromNode && toNode && from.y === to.y);
        const crossLane = Boolean(fromNode && toNode && fromStage.tradition_id !== toStage.tradition_id);
        let path = '', keyLabel = { x: (from.x + to.x) / 2, y: (from.y + to.y) / 2 }, bezier = null;
        if (sameRow) {
          const tracks = arcRows.get(from.y) || [];
          const span = { left: Math.min(from.x, to.x), right: Math.max(from.x, to.x) };
          let trk = tracks.findIndex(function (ranges) {
            return ranges.every(function (r) { return span.right < r.left || span.left > r.right; });
          });
          if (trk < 0) { trk = tracks.length; tracks.push([]); }
          tracks[trk].push(span);
          arcRows.set(from.y, tracks);
          const spanPx = Math.abs(to.x - from.x);
          const archHeight = Math.min(54, Math.max(28, spanPx * 0.18)) + trk * 22;
          const lift = from.y - archHeight;
          path = 'M ' + from.x + ' ' + from.y + ' C ' + from.x + ' ' + lift + ' ' + to.x + ' ' + lift + ' ' + to.x + ' ' + to.y;
          bezier = { p0: { x: from.x, y: from.y }, p1: { x: from.x, y: lift }, p2: { x: to.x, y: lift }, p3: { x: to.x, y: to.y } };
          const crestY = from.y * 0.25 + lift * 0.75;
          keyLabel = decollideLabel((from.x + to.x) / 2, crestY - 4);
        } else if (fromNode && toNode) {
          const dx = to.x - from.x, dy = to.y - from.y;
          let cx1, cy1, cx2, cy2;
          if (Math.abs(dx) < 34) {
            const bow = (36 + parallel * 26) * (from.x + 80 > x1 ? -1 : 1);
            cx1 = from.x + bow; cy1 = from.y + dy * 0.28;
            cx2 = to.x + bow; cy2 = to.y - dy * 0.28;
          } else {
            const reach = Math.min(180, Math.max(44, Math.abs(dx) * 0.42));
            const dir = dx >= 0 ? 1 : -1;
            cx1 = from.x + dir * reach;
            cy1 = from.y - 26 - parallel * 14;
            cx2 = to.x - dir * reach;
            cy2 = to.y - 30 - parallel * 14;
          }
          path = 'M ' + from.x + ' ' + from.y + ' C ' + cx1 + ' ' + cy1 + ' ' + cx2 + ' ' + cy2 + ' ' + to.x + ' ' + to.y;
          bezier = { p0: { x: from.x, y: from.y }, p1: { x: cx1, y: cy1 }, p2: { x: cx2, y: cy2 }, p3: { x: to.x, y: to.y } };
          const mx = 0.125 * from.x + 0.375 * cx1 + 0.375 * cx2 + 0.125 * to.x;
          const my = 0.125 * from.y + 0.375 * cy1 + 0.375 * cy2 + 0.125 * to.y;
          keyLabel = decollideLabel(mx, my);
        } else {
          const pairCount = pairCounts.get(pairKey(transition.from_stage, transition.to_stage)) || 1;
          const externalParallel = from.x === to.x && pairCount > 1;
          const side = from.x - x0 > x1 - from.x ? -1 : 1;
          const bend = from.x + side * (parallel + 1) * 54;
          if (externalParallel) {
            path = 'M ' + from.x + ' ' + from.y + ' C ' + bend + ' ' + from.y + ' ' + bend + ' ' + to.y + ' ' + to.x + ' ' + to.y;
            bezier = { p0: { x: from.x, y: from.y }, p1: { x: bend, y: from.y }, p2: { x: bend, y: to.y }, p3: { x: to.x, y: to.y } };
            keyLabel = decollideLabel(from.x + side * (parallel + 1) * 40, (from.y + to.y) / 2);
          } else if (from.x === to.x) {
            path = 'M ' + from.x + ' ' + from.y + ' L ' + to.x + ' ' + to.y;
            keyLabel = decollideLabel(from.x + side * 24, (from.y + to.y) / 2);
          } else {
            const lift = Math.min(from.y, to.y) - 24 - parallel * 22;
            path = 'M ' + from.x + ' ' + from.y + ' C ' + from.x + ' ' + lift + ' ' + to.x + ' ' + lift + ' ' + to.x + ' ' + to.y;
            bezier = { p0: { x: from.x, y: from.y }, p1: { x: from.x, y: lift }, p2: { x: to.x, y: lift }, p3: { x: to.x, y: to.y } };
            keyLabel = decollideLabel((from.x + to.x) / 2, (from.y * 0.25 + lift * 0.75) - 4);
          }
        }
        edges.push({
          id: transition.id, key: transitionKeys.get(transition.id), transition: transition,
          from: transition.from_stage, to: transition.to_stage,
          fromKey: stageKeys.get(transition.from_stage), toKey: stageKeys.get(transition.to_stage),
          fromStage: fromStage, toStage: toStage,
          fromPoint: { x: from.x, y: from.y }, toPoint: { x: to.x, y: to.y },
          fromOutside: !fromNode, toOutside: !toNode, external: !fromNode || !toNode,
          crossLane: crossLane, keyLabel: keyLabel, path: path, bezier: bezier,
          style: stageStyle(transition.evidence_level, transition.status)
        });
      });
      const ticks = [];
      if (start !== null) {
        const step = [1, 5, 10, 25, 50, 100, 200, 500, 1000, 2000].find(function (s) { return (end - start) / s <= 10; }) || 5000;
        for (let year = Math.ceil(start / step) * step; year <= end; year += step) ticks.push({ year: year, x: x(year) });
      }
      return {
        mode: 'rail', start: start, end: end, width: width, height: top + 20,
        axis: { x0: x0, x1: x1, y: 42, ticks: ticks }, lanes: lanes, edges: edges, bundles: bundles,
        stageKeys: Object.fromEntries(stageKeys), transitionKeys: Object.fromEntries(transitionKeys),
        sourceKeys: Object.fromEntries((history.sources || []).map(function (s, i) { return [s.id, 'C' + String(i + 1).padStart(3, '0')]; })),
        unpositioned: eligible.filter(function (s) { return !Number.isFinite(s.start_year) || !Number.isFinite(s.end_year); }),
        provisional: inLanes.filter(function (s) { return s.status === 'provisional'; }),
        counts: {
          visible: visible.length, dated: dated.length, outsideWindow: dated.length - inWindow.length,
          omittedFromPanel: inWindow.length - visible.length,
          documented: inLanes.filter(function (s) { return s.status === 'documented'; }).length,
          provisional: inLanes.filter(function (s) { return s.status === 'provisional'; }).length
        }
      };
    }

    // Macro All-Rite / Regional Swimlane Atlas layout: groups traditions into
    // collapsible super-lanes on a shared proportional year axis, hides empty
    // 0-stage traditions from visual bands while reporting them honestly, and
    // draws ONLY explicitly recorded cross-tradition transition arcs.
    function atlasLayout(history, options) {
      options = options || {};
      const stages = history.stages || [], transitions = drawable(history, options);
      const stageKeys = new Map(stages.map(function (s, i) { return [s.id, 'S' + String(i + 1).padStart(3, '0')]; }));
      const transitionKeys = new Map((history.transitions || []).map(function (t, i) { return [t.id, 'T' + String(i + 1).padStart(3, '0')]; }));
      const byId = new Map(stages.map(function (s) { return [s.id, s]; }));
      const taxonomy = options.taxonomy || null;
      const taxMap = (taxonomy && taxonomy.traditions) || {};
      const groupBy = options.groupBy === 'region' ? 'region' : 'rite';
      const selected = options.traditions || null;
      const traditions = (history.traditions || []).filter(function (t) { return !selected || selected.includes(t.id); });
      const traditionIds = new Set(traditions.map(function (t) { return t.id; }));
      const inLanes = stages.filter(function (s) { return traditionIds.has(s.tradition_id); });
      const eligible = inLanes.filter(function (s) { return (options.includeProvisional || s.status === 'documented') && !(options.hideChurchEvents && isChurchEvent(s)); });
      const dated = eligible.filter(function (s) { return Number.isFinite(s.start_year) && Number.isFinite(s.end_year); });
      const allDated = stages.filter(function (s) { return Number.isFinite(s.start_year) && Number.isFinite(s.end_year) && (options.includeProvisional || s.status === 'documented'); });
      const min = allDated.length ? Math.min.apply(null, allDated.map(function (s) { return s.start_year; })) : null;
      const max = allDated.length ? Math.max.apply(null, allDated.map(function (s) { return s.end_year; })) : null;
      const start = Number.isFinite(options.start) ? options.start : min === null ? null : Math.floor(min / 50) * 50;
      let end = Number.isFinite(options.end) ? options.end : max === null ? null : Math.ceil(max / 50) * 50;
      if (end !== null && start !== null && end <= start) end = start + 50;
      const width = Math.max(1080, options.width || 1320), x0 = 248, x1 = width - 36;
      const x = function (year) { return x0 + (year - start) / (end - start) * (x1 - x0); };
      const clamp = function (value) { return Math.max(x0, Math.min(x1, value)); };
      const inWindow = start === null ? [] : dated.filter(function (s) { return s.end_year >= start && s.start_year <= end; });
      const textSet = options.textStages || new Set();
      const diffSet = options.diffStages || new Set();
      const expanded = options.expandedGroups || new Set();

      const orderedMeta = groupBy === 'region'
        ? ((taxonomy && taxonomy.regions) || []).map(function (r) { return { id: r.id, label: r.label, color: '#2c7a51', ink: '#1d5739', wash: '#eef6f1' }; })
        : ((taxonomy && taxonomy.rite_families) || []).map(function (r) { return { id: r.id, label: r.label, color: r.color || '#2c7a51', ink: r.ink || '#1d5739', wash: r.wash || '#eef6f1' }; });
      const groupsById = new Map();
      orderedMeta.forEach(function (meta) {
        groupsById.set(meta.id, { id: meta.id, label: meta.label, color: meta.color, ink: meta.ink, wash: meta.wash, traditions: [] });
      });
      traditions.forEach(function (t) {
        const info = taxMap[t.id] || {};
        const gid = groupBy === 'region' ? (info.region || 'other') : (info.rite_family || 'other');
        if (!groupsById.has(gid)) {
          groupsById.set(gid, { id: gid, label: gid === 'other' ? 'Other traditions' : gid, color: '#2c7a51', ink: '#1d5739', wash: '#eef6f1', traditions: [] });
        }
        groupsById.get(gid).traditions.push(t);
      });

      const stageByTrad = new Map();
      inWindow.forEach(function (s) {
        if (!stageByTrad.has(s.tradition_id)) stageByTrad.set(s.tradition_id, []);
        stageByTrad.get(s.tradition_id).push(s);
      });

      const bands = [];
      const nodeById = new Map();
      let top = 74;
      let totalHiddenEmptyTraditions = 0;

      Array.from(groupsById.values()).forEach(function (grp) {
        if (!grp.traditions.length) return;
        const nonEmpty = grp.traditions.filter(function (t) { return (stageByTrad.get(t.id) || []).length > 0; });
        const emptyCount = grp.traditions.length - nonEmpty.length;
        totalHiddenEmptyTraditions += emptyCount;
        const groupStages = nonEmpty.flatMap(function (t) { return stageByTrad.get(t.id) || []; })
          .sort(function (a, b) { return a.start_year - b.start_year || a.end_year - b.end_year; });
        if (!groupStages.length) return;
        const isExpanded = expanded.has(grp.id);
        const textCount = groupStages.filter(function (s) { return textSet.has(s.id); }).length;

        if (!isExpanded) {
          // Pack stages onto up to 3 compact micro-tracks within a single super-lane
          const trackEnds = [-Infinity, -Infinity, -Infinity];
          const packed = groupStages.map(function (stage) {
            const yr = (stage.start_year + stage.end_year) / 2;
            const sx = clamp(x(yr));
            let trk = trackEnds.findIndex(function (endX) { return sx - endX >= 14; });
            if (trk < 0) {
              trk = 0;
              for (let i = 1; i < trackEnds.length; i += 1) {
                if (trackEnds[i] < trackEnds[trk]) trk = i;
              }
            }
            trackEnds[trk] = sx;
            return {
              id: stage.id, key: stageKeys.get(stage.id), stage: stage,
              x: sx, xStart: clamp(x(stage.start_year)), xEnd: clamp(x(stage.end_year)),
              clippedStart: stage.start_year < start, clippedEnd: stage.end_year > end,
              microRow: trk, bandId: grp.id, hasText: textSet.has(stage.id), hasDiff: diffSet.has(stage.id)
            };
          });
          const usedRows = Math.max(1, Math.max.apply(null, packed.map(function (n) { return n.microRow; })) + 1);
          const height = usedRows === 1 ? 66 : usedRows === 2 ? 78 : 92;
          const midY = top + height / 2;
          const rowStep = 18;
          const baseY = midY - ((usedRows - 1) * rowStep) / 2;
          packed.forEach(function (n) {
            n.y = baseY + n.microRow * rowStep;
            nodeById.set(n.id, n);
          });
          bands.push({
            kind: 'super', id: grp.id, groupId: grp.id, label: grp.label,
            color: grp.color, ink: grp.ink, wash: grp.wash,
            top: top, height: height, midY: midY, expanded: false,
            traditionCount: grp.traditions.length, activeTraditionCount: nonEmpty.length,
            emptyTraditionCount: emptyCount, stageCount: groupStages.length, textCount: textCount,
            nodes: packed
          });
          top += height;
        } else {
          // Expanded super-lane header + constituent non-empty tradition sub-lanes
          const headerH = 42;
          bands.push({
            kind: 'super-header', id: grp.id, groupId: grp.id, label: grp.label,
            color: grp.color, ink: grp.ink, wash: grp.wash,
            top: top, height: headerH, expanded: true,
            traditionCount: grp.traditions.length, activeTraditionCount: nonEmpty.length,
            emptyTraditionCount: emptyCount, stageCount: groupStages.length, textCount: textCount,
            nodes: []
          });
          top += headerH;
          nonEmpty.sort(function (a, b) {
            const aS = stageByTrad.get(a.id) || [], bS = stageByTrad.get(b.id) || [];
            const aText = aS.some(function (s) { return textSet.has(s.id); }) ? 1 : 0;
            const bText = bS.some(function (s) { return textSet.has(s.id); }) ? 1 : 0;
            return bText - aText || bS.length - aS.length || a.label.localeCompare(b.label);
          }).forEach(function (trad) {
            const tStages = (stageByTrad.get(trad.id) || []).slice().sort(function (a, b) {
              return a.start_year - b.start_year || a.end_year - b.end_year;
            });
            const rowEnds = [-Infinity, -Infinity];
            const nodes = tStages.map(function (stage) {
              const yr = (stage.start_year + stage.end_year) / 2;
              const sx = clamp(x(yr));
              let r = rowEnds.findIndex(function (endX) { return sx - endX >= 14; });
              if (r < 0) r = rowEnds[0] <= rowEnds[1] ? 0 : 1;
              rowEnds[r] = sx;
              return {
                id: stage.id, key: stageKeys.get(stage.id), stage: stage,
                x: sx, xStart: clamp(x(stage.start_year)), xEnd: clamp(x(stage.end_year)),
                clippedStart: stage.start_year < start, clippedEnd: stage.end_year > end,
                microRow: r, bandId: trad.id, hasText: textSet.has(stage.id), hasDiff: diffSet.has(stage.id)
              };
            });
            const usedRows = Math.max(1, Math.max.apply(null, nodes.map(function (n) { return n.microRow; })) + 1);
            const subH = usedRows === 1 ? 52 : 64;
            const midY = top + subH / 2;
            const baseY = midY - ((usedRows - 1) * 16) / 2;
            nodes.forEach(function (n) {
              n.y = baseY + n.microRow * 16;
              nodeById.set(n.id, n);
            });
            bands.push({
              kind: 'tradition', id: trad.id, groupId: grp.id, tradition: trad, label: trad.label,
              subregion: (taxMap[trad.id] && taxMap[trad.id].subregion) || '',
              color: grp.color, ink: grp.ink, wash: grp.wash,
              top: top, height: subH, midY: midY,
              stageCount: nodes.length,
              textCount: nodes.filter(function (n) { return n.hasText; }).length,
              nodes: nodes
            });
            top += subH;
          });
        }
      });

      // Strictly explicit cross-tradition (or cross-band) transitions — NEVER inferred
      const edges = [];
      const placedLabels = [];
      const allDotCoords = Array.from(nodeById.values()).map(function (n) { return { x: n.x, y: n.y }; });
      const hitsDot = function (px, py) {
        return allDotCoords.some(function (d) { return Math.abs(d.x - px) < 22 && Math.abs(d.y - py) < 12; });
      };
      const hitsLabel = function (px, py) {
        return placedLabels.some(function (p) { return Math.abs(p.x - px) < 36 && Math.abs(p.y - py) < 16; });
      };
      transitions.forEach(function (transition) {
        if (!options.includeProvisional && transition.status !== 'documented') return;
        const fromNode = nodeById.get(transition.from_stage), toNode = nodeById.get(transition.to_stage);
        if (!fromNode || !toNode) return;
        const fromStage = byId.get(transition.from_stage), toStage = byId.get(transition.to_stage);
        if (!fromStage || !toStage) return;
        const crossTrad = fromStage.tradition_id !== toStage.tradition_id;
        if (!crossTrad && fromNode.bandId === toNode.bandId) return;
        const dx = toNode.x - fromNode.x, dy = toNode.y - fromNode.y;
        const span = Math.hypot(dx, dy) || 1;
        const curve = Math.min(90, Math.max(28, span * 0.24));
        const cx = (fromNode.x + toNode.x) / 2 - (dy / span) * curve * (dy >= 0 ? 0.55 : -0.55);
        const cy = (fromNode.y + toNode.y) / 2 - (Math.abs(dy) < 12 ? curve : 14);
        const path = 'M ' + fromNode.x + ' ' + fromNode.y + ' Q ' + cx + ' ' + cy + ' ' + toNode.x + ' ' + toNode.y;
        const baseX = Math.max(x0 + 22, Math.min(x1 - 22, 0.25 * fromNode.x + 0.5 * cx + 0.25 * toNode.x));
        const baseY = 0.25 * fromNode.y + 0.5 * cy + 0.25 * toNode.y;
        let lx = baseX, ly = baseY, foundSpot = false;
        const offsets = [
          [0, 0], [-28, -14], [0, -18], [-44, 0], [0, 18], [-28, 14],
          [-56, -16], [-56, 16], [0, -34], [0, 34], [-72, 0], [-40, -30]
        ];
        for (let oi = 0; oi < offsets.length; oi += 1) {
          const tx = Math.max(x0 + 20, Math.min(x1 - 20, baseX + offsets[oi][0]));
          const ty = Math.max(76, baseY + offsets[oi][1]);
          if (!hitsLabel(tx, ty) && !hitsDot(tx, ty)) {
            lx = tx; ly = ty; foundSpot = true; break;
          }
        }
        if (!foundSpot) {
          for (let step = 0; step < 8; step += 1) {
            const ty = Math.max(76, baseY - step * 17);
            if (!hitsLabel(lx, ty)) { ly = ty; break; }
          }
        }
        placedLabels.push({ x: lx, y: ly });
        edges.push({
          id: transition.id, key: transitionKeys.get(transition.id), transition: transition,
          from: transition.from_stage, to: transition.to_stage,
          fromStage: fromStage, toStage: toStage,
          fromPoint: { x: fromNode.x, y: fromNode.y }, toPoint: { x: toNode.x, y: toNode.y },
          crossTradition: crossTrad, keyLabel: { x: lx, y: ly }, path: path,
          style: stageStyle(transition.evidence_level, transition.status)
        });
      });

      const ticks = [];
      if (start !== null) {
        const step = [1, 5, 10, 25, 50, 100, 200, 500, 1000, 2000].find(function (s) { return (end - start) / s <= 10; }) || 5000;
        for (let year = Math.ceil(start / step) * step; year <= end; year += step) ticks.push({ year: year, x: x(year) });
      }
      return {
        mode: 'atlas', groupBy: groupBy, start: start, end: end, width: width, height: Math.max(180, top + 24),
        axis: { x0: x0, x1: x1, y: 42, ticks: ticks }, bands: bands, edges: edges,
        hiddenEmptyTraditions: totalHiddenEmptyTraditions,
        stageKeys: Object.fromEntries(stageKeys), transitionKeys: Object.fromEntries(transitionKeys),
        unpositioned: eligible.filter(function (s) { return !Number.isFinite(s.start_year) || !Number.isFinite(s.end_year); }),
        provisional: inLanes.filter(function (s) { return s.status === 'provisional'; }),
        counts: {
          visible: inWindow.length, dated: dated.length, outsideWindow: dated.length - inWindow.length,
          omittedFromPanel: 0,
          documented: inLanes.filter(function (s) { return s.status === 'documented'; }).length,
          provisional: inLanes.filter(function (s) { return s.status === 'provisional'; }).length
        }
      };
    }

    // Rite Family x Geographic Region facet coverage table for instant 1-click
    // cross-rite and regional navigation.
    function matrixSummary(history, taxonomy, options) {
      options = options || {};
      if (!taxonomy || !Array.isArray(taxonomy.rite_families) || !Array.isArray(taxonomy.regions)) return null;
      const taxMap = taxonomy.traditions || {};
      const stages = (history.stages || []).filter(function (s) { return (options.includeProvisional || s.status === 'documented') && !(options.hideChurchEvents && isChurchEvent(s)); });
      const textSet = options.textStages || new Set();
      const diffSet = options.diffStages || new Set();
      const stagesByTrad = new Map();
      stages.forEach(function (s) {
        if (!stagesByTrad.has(s.tradition_id)) stagesByTrad.set(s.tradition_id, []);
        stagesByTrad.get(s.tradition_id).push(s);
      });
      const rows = taxonomy.rite_families;
      const cols = taxonomy.regions;
      const cells = {};
      const rowTotals = {};
      const colTotals = {};
      rows.forEach(function (r) {
        cells[r.id] = {};
        rowTotals[r.id] = { traditions: 0, stages: 0, textStages: 0, diffStages: 0 };
        cols.forEach(function (c) {
          cells[r.id][c.id] = { riteId: r.id, regionId: c.id, traditionIds: [], stages: 0, textStages: 0, diffStages: 0, subregions: {} };
        });
      });
      cols.forEach(function (c) {
        colTotals[c.id] = { traditions: 0, stages: 0, textStages: 0, diffStages: 0 };
      });
      let maxStages = 0;
      (history.traditions || []).forEach(function (t) {
        const info = taxMap[t.id];
        if (!info || !cells[info.rite_family] || !cells[info.rite_family][info.region]) return;
        const cell = cells[info.rite_family][info.region];
        const tStages = stagesByTrad.get(t.id) || [];
        const tText = tStages.filter(function (s) { return textSet.has(s.id); }).length;
        const tDiff = tStages.filter(function (s) { return diffSet.has(s.id); }).length;
        cell.traditionIds.push(t.id);
        cell.stages += tStages.length;
        cell.textStages += tText;
        cell.diffStages += tDiff;
        if (info.subregion) {
          if (!cell.subregions[info.subregion]) cell.subregions[info.subregion] = { label: info.subregion, traditions: 0, stages: 0, textStages: 0 };
          cell.subregions[info.subregion].traditions += 1;
          cell.subregions[info.subregion].stages += tStages.length;
          cell.subregions[info.subregion].textStages += tText;
        }
        rowTotals[info.rite_family].traditions += 1;
        rowTotals[info.rite_family].stages += tStages.length;
        rowTotals[info.rite_family].textStages += tText;
        rowTotals[info.rite_family].diffStages += tDiff;
        colTotals[info.region].traditions += 1;
        colTotals[info.region].stages += tStages.length;
        colTotals[info.region].textStages += tText;
        colTotals[info.region].diffStages += tDiff;
        if (cell.stages > maxStages) maxStages = cell.stages;
      });
      return { rows: rows, cols: cols, cells: cells, rowTotals: rowTotals, colTotals: colTotals, maxStages: maxStages };
    }

    function extent(at) {
      let cols = 0;
      let rows = 0;
      at.forEach(function (place) {
        if (place.col + 1 > cols) cols = place.col + 1;
        if (place.row + 1 > rows) rows = place.row + 1;
      });
      return { cols: cols, rows: rows };
    }

    /* ------------------------------------------------------------------------
     * Junctions — where two lines part, and what they parted from
     *
     * A fork's base needs no merge-base search: a station whose line differs from
     * its parent's line parted there, and the parent IS the shared base, by
     * construction. So this reads the same edges the map draws and computes no
     * table of its own. Where a MERGE's base is wanted -- the latest act two
     * differing parents both descend from -- that is `act-history commonality`'s
     * answer, taken from `git merge-base` against the emitted repository, and
     * this file does not compute a second one.
     * --------------------------------------------------------------------- */

    function childrenOf(stations) {
      const kids = new Map();
      (stations || []).forEach(function (station) {
        (station.parents || []).forEach(function (parent) {
          if (!kids.has(parent)) kids.set(parent, []);
          kids.get(parent).push(station.id);
        });
      });
      return kids;
    }

    /** Every station reachable downward from `from`, itself excluded. */
    function descendants(stations, from) {
      const kids = childrenOf(stations);
      const seen = new Set();
      const pending = (kids.get(from) || []).slice();
      while (pending.length) {
        const current = pending.pop();
        if (seen.has(current)) continue;
        seen.add(current);
        (kids.get(current) || []).forEach(function (child) { pending.push(child); });
      }
      return seen;
    }

    /**
     * What one line did after a given station, in the graph's own order.
     *
     * The BASE is not worked out here. `act-history` derives it from the act
     * graph and proves that derivation against `git merge-base` on the repository
     * it emits, and the map file carries the answer; a second search for it in
     * this file would be the two-tables defect with extra steps. This walks
     * downward from the base the file gives and reports which stations on a line
     * stand below it, which is reading the same edges the map draws.
     */
    function afterBase(stations, base, line) {
      const reach = descendants(stations, base);
      return (stations || [])
        .filter(function (station) { return station.line === line && reach.has(station.id); })
        .map(function (station) { return station.id; });
    }

    /* ------------------------------------------------------------------------
     * Names
     *
     * A station's short name is taken from its id rather than composed: the id is
     * the act's own slug, and the trailing year is already shown beneath it.
     * --------------------------------------------------------------------- */

    function shortName(id) {
      const parts = String(id).split('-');
      if (/^\d{4}$/.test(parts[parts.length - 1])) parts.pop();
      const words = parts.join(' ');
      return words.charAt(0).toUpperCase() + words.slice(1);
    }

    function year(date) {
      return String(date || '').slice(0, 4);
    }

    return {
        PROMULGATED: PROMULGATED,
        PRINTED: PRINTED,
        UNSTATED: UNSTATED,
        kindsAreStated: kindsAreStated,
        kindOf: kindOf,
        layout: layout,
        panelLayout: panelLayout,
        overviewModel: overviewModel,
        networkLayout: networkLayout,
        networkStyle: networkStyle,
        stageLayout: stageLayout,
        stageStyle: stageStyle,
        isChurchEvent: isChurchEvent,
        partsLine: partsLine,
        say: say,
        railLayout: railLayout,
        atlasLayout: atlasLayout,
        matrixSummary: matrixSummary,
        compactDateLine: compactDateLine,
        wrapLabel: wrapLabel,
        extent: extent,
        afterBase: afterBase,
        shortName: shortName,
        year: year
      };
  }());

  /* ------------------------------------------------------------------------
   * Where the map and its fragments live
   * --------------------------------------------------------------------- */

  /* One slice is drawn at a time, and which one is a parameter rather than a
   * fact about this file. The record is meant to grow past Holy Week, and a
   * second slice should be reachable by asking for it rather than by editing a
   * page. Everything below reads the file the slice names; nothing here knows
   * what is in it. */
  const MANIFEST = 'structure/act-history/index.json';
  const ASKED = new URLSearchParams(window.location.search).get('slice');
  let SLICE = '';
  let ROOT = '';
  const NS = 'http://www.w3.org/2000/svg';

  const COL = 190;   // horizontal distance between stations
  const ROW = 104;   // vertical distance between tracks
  const PAD = 68;

  const map = document.getElementById('map');
  const tally = document.getElementById('tally');
  const legend = document.getElementById('legend');
  const detail = document.getElementById('detail');
  const follow = document.getElementById('follow');
  const unitSelect = document.getElementById('unit-select');
  const indexButton = document.getElementById('unit-index-button');
  const unitView = document.getElementById('unit-view');
  const linesPanel = document.getElementById('lines');
  const linesView = document.getElementById('lines-view');

  // The whole history in this session: one promise per fragment, so a reader
  // who walks back and forth across the map pays for each station once.
  const fragments = new Map();
  const unitPackLoader = typeof T.createPackLoader === 'function' ? T.createPackLoader(16) : null;
  let indexUnitPacks = null;

  function fragment(path) {
    if (!fragments.has(path)) {
      const pending = T.loadJSON(path);
      const guarded = pending.catch(function (err) {
        if (fragments.get(path) === guarded) fragments.delete(path);
        throw err;
      });
      fragments.set(path, guarded);
    }
    return fragments.get(path);
  }

  let spine = null;
  let byId = new Map();
  let kindsStated = false;
  let selected = null;
  let openedUnit = null;
  const unitIndex = new Map();

  function svg(name, attrs) {
    const node = document.createElementNS(NS, name);
    for (const key of Object.keys(attrs || {})) node.setAttribute(key, String(attrs[key]));
    return node;
  }

  function nameOf(station) {
    return (station && (station.title || M.shortName(station.id))) || '';
  }

  function lineLabel(id) {
    const line = ((spine && spine.lines) || []).find(function (row) { return row.id === id; });
    return (line && line.label) || id;
  }

  // Only a declared reception changes the edge's meaning. A crossing or a
  // parent on another line alone is not evidence of reception.
  function receptionsOf(station) {
    return (station.receptions || []).filter(function (row) {
      return (station.parents || []).indexOf(row.from) !== -1;
    });
  }

  const RECEPTION_WORDS = {
    'translates-typical-edition': 'Translation of a typical edition',
    'receives-into-wider-use': 'Reception into wider use'
  };

  /* ------------------------------------------------------------------------
   * What this slice calls things
   *
   * The spine declares its base unit's word, its container's word, and the key
   * its containers arrive under. Nothing here invents any of the three. A page
   * that read `masses` and said "liturgies" regardless counted a Code's
   * divisions under a key its files do not carry — printing `undefined` for a
   * number it held, listing none of the 83 it was handed — and offered a reader
   * "follow this prayer" over a canon of the Code. The missal's words stay as
   * the fallback because a slice written before the vocabulary existed carries
   * none of them, and that slice is a missal.
   *
   * A SLICE THAT DECLARES THE GENERIC NOUN HAS DECLARED NOTHING. `unit` is the
   * word this page reaches for when it has NOT been told what a thing is, so
   * reading it back out of a file says no more than silence. A reader follows
   * a prayer through the Missal; a state fold shows recorded units, because
   * the record does not carry a complete missal. Neither label implies that
   * an indexed unit has been transcribed in full.
   * --------------------------------------------------------------------- */

  const DEFAULT_WORDS = { unit_word: 'unit', group_word: 'mass', group_key: 'masses' };
  // Nouns that name a category rather than a thing. A slice offering one of
  // these has told a reader nothing they did not have without it.
  const GENERIC_WORDS = ['unit', 'units', 'group', 'groups', 'item', 'items'];
  let words = { unit_named: '', group_named: '', group_key: DEFAULT_WORDS.group_key };

  /** What the slice SAID a thing is called, or '' where it said nothing. */
  function declaredWord(value) {
    const word = String(value || '').trim();
    return GENERIC_WORDS.indexOf(word.toLowerCase()) === -1 ? word : '';
  }

  function readVocabulary(data) {
    words = {
      unit_named: declaredWord(data && data.unit_word),
      group_named: declaredWord(data && data.group_word),
      group_key: (data && data.group_key) || DEFAULT_WORDS.group_key
    };
    return words;
  }

  /** The word for a base unit where counting it needs one either way. */
  function unitWord() {
    return words.unit_named || DEFAULT_WORDS.unit_word;
  }

  function groupWord() {
    return words.group_named || DEFAULT_WORDS.group_word;
  }

  /* What a reader follows through the record. Where the slice named its base
   * unit, that is the word; where it offered the generic, this page's own is
   * kept, because "follow this prayer" is what the Missal's reader is doing and
   * "follow this unit" would be a placeholder standing where a word had been. */
  function followWord() {
    return words.unit_named || 'prayer';
  }

  function plural(word) {
    if (/(?:s|x|z|ch|sh)$/.test(word)) return word + 'es';
    if (/[^aeiou]y$/.test(word)) return word.slice(0, -1) + 'ies';
    return word + 's';
  }

  /** A count and the word for what is counted, in the number the count needs. */
  function tallyOf(count, word) {
    return count + ' ' + (count === 1 ? word : plural(word));
  }

  /** The containers a fragment carries, under whichever key it keeps them. */
  function groupsIn(payload) {
    const held = payload && payload[words.group_key];
    return Array.isArray(held) ? held : [];
  }

  /** How many containers an act touched, under whichever key it counted them. */
  function groupsTouched(changed) {
    return (changed && changed[words.group_key + '_touched']) || 0;
  }

  /* ------------------------------------------------------------------------
   * The drawing
   * --------------------------------------------------------------------- */

  /* One bend at the octilinear 45°, covering the whole vertical change, with a
   * straight run into each end. A curve would suggest a gradual change where
   * the record has a single act; a diagonal that covered only part of the drop
   * would leave a kink that reads as a station nobody drew. Where the columns
   * are too close for 45°, the diagonal simply runs steeper — that is honest
   * about the crowding rather than overshooting into the next track. */
  function connector(from, to) {
    const x1 = PAD + from.col * COL;
    const y1 = PAD + from.row * ROW;
    const x2 = PAD + to.col * COL;
    const y2 = PAD + to.row * ROW;
    if (y1 === y2) return 'M ' + x1 + ' ' + y1 + ' L ' + x2 + ' ' + y2;
    const drop = Math.abs(y2 - y1);
    const run = Math.min(drop, Math.abs(x2 - x1));
    const a = x1 + (x2 - x1 - run) / 2;
    const b = a + run;
    return 'M ' + x1 + ' ' + y1 + ' L ' + a + ' ' + y1 + ' L ' + b + ' ' + y2 + ' L ' + x2 + ' ' + y2;
  }

  /* How many BASE UNITS an act moved. The containers it touched are not added
   * in: a liturgy is not a unit, and one unit entering a liturgy touches both,
   * so summing the two counted the same act twice and printed a number under
   * the station that answered to nothing — "42 changed" over a station whose
   * own summary said "38 entered, 4 liturgies touched". The containers are
   * counted, and said, separately. */
  function magnitude(station) {
    const changed = station.changed || {};
    return (changed.units_entered || 0) + (changed.units_gone || 0) +
      (changed.units_changed || 0) + (changed.unestablished || 0);
  }

  const catalogueHaystacks = new WeakMap();

  function batchHost(target) {
    return typeof document.createDocumentFragment === 'function' ? document.createDocumentFragment() : target;
  }

  function flushBatch(target, host) {
    if (host !== target) target.appendChild(host);
  }

  function catalogueHaystack(row) {
    let text = catalogueHaystacks.get(row);
    if (text === undefined) {
      text = [row.title, row.family, row.presentation_group && row.presentation_group.label, row.date_label, row.id,
        JSON.stringify(row.source_record)].join(' ').toLocaleLowerCase();
      catalogueHaystacks.set(row, text);
    }
    return text;
  }

  function draw() {
    const stations = spine.stations || [];
    T.clear(map);
    if (!stations.length) {
      map.appendChild(T.el('p', 'placeholder', 'This slice records no stations.'));
      map.setAttribute('aria-busy', 'false');
      return;
    }
    const panels = M.panelLayout(stations, spine.lines);
    const outgoingExternal = new Map();
    panels.forEach(function (other) {
      other.edges.forEach(function (edge) {
        if (!edge.external) return;
        let bucket = outgoingExternal.get(edge.from);
        if (!bucket) { bucket = []; outgoingExternal.set(edge.from, bucket); }
        bucket.push(edge);
      });
    });
    const fragment = batchHost(map);
    map.setAttribute('aria-label', 'The acts this record carries: ' + stations.length + ' stations in dated line panels');
    fragment.appendChild(T.el('h2', null, 'Recorded historical lines'));
    fragment.appendChild(T.el('p', 'panel-note',
      'Read dates downward within each line. Spacing separates recorded stations, not elapsed years. ' +
      'Separate starting points mark the limits of this record, not independent historical origins. ' +
      'An ending here does not establish suppression or extinction.'));
    const contents = T.el('nav', 'line-index');
    contents.setAttribute('aria-label', 'Recorded line index');
    panels.forEach(function (panel) {
      const link = T.el('a', null, panel.number + '. ' + panel.label);
      link.href = '#' + panel.id;
      link.addEventListener('click', function (event) {
        event.preventDefault();
        document.getElementById(panel.id).scrollIntoView({block:'start'});
        document.getElementById(panel.id).focus();
      });
      contents.appendChild(link);
    });
    fragment.appendChild(contents);
    const panelViews = [];
    panels.forEach(function (panel) {
      const section = T.el('section', 'route-panel');
      section.id = panel.id;
      section.tabIndex = -1;
      section.appendChild(T.el('h3', null, panel.number + '. ' + panel.label));
      section.appendChild(T.el('p', 'panel-note', panel.nodes.length + ' recorded stations · ' +
        panel.nodes[0].date + ' – ' + panel.nodes[panel.nodes.length-1].date + ' · dates increase ↓'));
      const body = T.el('div', 'route-body');
      const canvas = svg('svg', {class:'route-geometry', width:panel.textX, height:panel.height,
        viewBox:'0 0 ' + panel.textX + ' ' + panel.height, 'aria-hidden':'true',
        'aria-label':'The acts this record carries: ' + stations.length + ' stations across the map; this panel is ' + panel.label});
      const labels = T.el('ol', 'route-labels');
      labels.style.marginLeft = panel.textX + 'px';
      panel.nodes.forEach(function (node) {
        const station = byId.get(node.id);
        const item = T.el('li', 'route-stop');
        item.setAttribute('data-label-for', node.id);
        item.appendChild(T.el('p', 'route-date', station.date + ' · ' + M.kindOf(station, kindsStated)));
        const button = T.el('button', 'station route-title' +
          (receptionsOf(station).length ? ' station-interchange' : ''));
        button.appendChild(T.el('span', 'route-title-text', station.title));
        const moved = magnitude(station);
        const count = M.kindOf(station, kindsStated) === M.PROMULGATED
          ? (moved ? moved + ' changed' : 'nothing changed')
          : (moved ? moved + ' differ' : 'nothing differs');
        const caption = T.el('span', 'route-count-caption', 'Recorded units: ');
        caption.appendChild(T.el('span', 'station-count', count));
        button.appendChild(caption);
        button.type = 'button';
        button.setAttribute('data-station', node.id);
        button.setAttribute('aria-label', station.title + ', ' + station.date + ', ' +
          M.kindOf(station, kindsStated) + ', ' + changeSummary(station) +
          (receptionsOf(station).length ? ', documented reception from ' +
          receptionsOf(station).map(function (r) { return byId.get(r.from).title; }).join('; ') : ''));
        button.addEventListener('click', function () { open(node.id); revealDetail(); });
        item.appendChild(button);
        const incoming = panel.edges.filter(function (edge) { return edge.to === node.id && edge.external; });
        incoming.forEach(function (edge) {
          const ref = T.el('a', 'route-reference',
            (edge.reception ? 'Reception from ' : 'Parent link from ') + edge.fromTitle + ' · line ' + edge.fromPanel);
          ref.href = '#station=' + encodeURIComponent(edge.from);
          ref.addEventListener('click', function (event) { event.preventDefault(); open(edge.from); revealDetail(); });
          item.appendChild(ref);
        });
        (outgoingExternal.get(node.id) || []).forEach(function (edge) {
          const ref = T.el('a', 'route-reference', 'Linked to ' + edge.toTitle + ' · line ' + edge.toPanel);
          ref.href = '#station=' + encodeURIComponent(edge.to);
          ref.addEventListener('click', function (event) { event.preventDefault(); open(edge.to); revealDetail(); });
          item.appendChild(ref);
        });
        if (station.parent_kind === 'use-continuity' || station.parent_kind === 'line-order') item.appendChild(
          T.el('p', 'route-reference', 'Sequence in this record; textual descent is not established by this link.'));
        if ((station.via_unrepresented || []).length) item.appendChild(T.el('p', 'route-reference',
          'Broken link: intervening edition or act not represented here.'));
        labels.appendChild(item);
      });
      body.appendChild(canvas);
      body.appendChild(labels);
      section.appendChild(body);
      fragment.appendChild(section);
      panelViews.push({ panel: panel, canvas: canvas, labels: labels });
    });
    flushBatch(map, fragment);
    function paintCanvas(canvas, measured) {
      T.clear(canvas);
      canvas.setAttribute('height', measured.height);
      canvas.setAttribute('viewBox', '0 0 ' + measured.textX + ' ' + measured.height);
      measured.edges.forEach(function (edge) {
        const station = byId.get(edge.to);
        const classes = 'track track-evidence-' + (station.parent_kind || 'unstated') + (edge.reception ? ' track-reception' : '') +
          ((station.via_unrepresented || []).length ? ' track-gap' : '');
        const path = svg('path', {d:edge.path, class:classes, 'data-from':edge.from, 'data-to':edge.to,
          'aria-label': (edge.reception ? 'Documented reception' : 'Recorded parent link') +
            ' from ' + edge.fromTitle + ' to ' + edge.toTitle});
        canvas.appendChild(path);
        if (edge.reception) canvas.appendChild(svg('path', {d:edge.path, class:'track-reception-core'}));
      });
      measured.nodes.forEach(function (node) {
        const station = byId.get(node.id);
        const group = svg('g', {class:'kind-' + M.kindOf(station, kindsStated)});
        if (receptionsOf(station).length) group.appendChild(svg('circle', {cx:node.x,cy:node.y,r:14,class:'station-interchange-ring'}));
        group.appendChild(svg('circle', {cx:node.x,cy:node.y,r:8,class:'station-mark'}));
        canvas.appendChild(group);
      });
    }
    function paintAll() {
      const heights = {};
      panelViews.forEach(function (view) {
        Array.from(view.labels.children).forEach(function (item, i) {
          heights[view.panel.nodes[i].id] = item.getBoundingClientRect().height;
        });
      });
      const measuredByLine = new Map(
        M.panelLayout(stations, spine.lines, heights).map(function (p) { return [p.line, p]; })
      );
      panelViews.forEach(function (view) {
        const measured = measuredByLine.get(view.panel.line);
        if (measured) paintCanvas(view.canvas, measured);
      });
    }
    paintAll();
    if (typeof ResizeObserver !== 'undefined') {
      let paintQueued = false;
      const observer = new ResizeObserver(function () {
        if (paintQueued) return;
        paintQueued = true;
        requestAnimationFrame(function () {
          paintQueued = false;
          paintAll();
        });
      });
      panelViews.forEach(function (view) { observer.observe(view.labels); });
    }
    map.setAttribute('aria-busy', 'false');
  }

  /* What the count under a station means depends on what kind of station it is.
   * At a promulgated station an authority changed the book, and `changed` is
   * the right word. At a printed one nobody has located an act, so the count is
   * a difference between what two books hold and no more than that. Printing
   * the same word over both would launder the weaker claim into the stronger. */
  function changeSummary(station) {
    const changed = station.changed;
    if (!changed) return 'what it changed is not carried in this file';
    if (M.kindOf(station, kindsStated) !== M.PROMULGATED) {
      const moved = magnitude(station);
      if (!moved) return 'nothing in this slice differs from what stood before';
      return moved + (moved === 1 ? ' difference' : ' differences') +
        ' from what stood before, with no act behind them';
    }
    const parts = [];
    if (changed.units_entered) parts.push(changed.units_entered + ' entered');
    if (changed.units_gone) parts.push(changed.units_gone + ' gone');
    if (changed.units_changed) parts.push(changed.units_changed + ' altered');
    const touched = groupsTouched(changed);
    if (touched) parts.push(tallyOf(touched, groupWord()) + ' touched');
    if (changed.unestablished) parts.push(changed.unestablished + ' left unestablished');
    if (!parts.length) return 'nothing in this slice changed here';
    return parts.join(', ');
  }

  /* ------------------------------------------------------------------------
   * The station panel
   * --------------------------------------------------------------------- */

  function section(title) {
    const node = T.el('section', 'detail-section');
    node.appendChild(T.el('h3', 'detail-section-title', title));
    return node;
  }

  /* Every value `act_citation` takes, glossed. `none-claimed` was missing here
   * and present in `law.js`, and this table is a copy of that one: 26 of the 59
   * stations in the default slice are printed stations whose `act_citation` is
   * `none-claimed`, and every one of them rendered `none-claimed — ` with
   * nothing after the dash. The wording is `law.js`'s, unchanged, because the
   * two pages gloss one vocabulary and must not gloss it two ways. It is also
   * the distinction the record insists on: `none-claimed` is NOT `not-found` —
   * not-found means an instrument is believed to exist and nobody has read it;
   * none-claimed means no instrument is asserted at all, which is what a
   * printed station says and the only value such a station may carry
   * (guidance/act-histories.md, section 10). */
  const CITATION_WORDS = {
    'cited-in-corpus': 'the instrument was read in this project’s own corpus',
    'cited-externally': 'the instrument was read, in a witness held elsewhere',
    'not-found': 'the instrument was searched for and not found',
    'none-claimed': 'no instrument is claimed at all'
  };

  function facts(station) {
    const kind = M.kindOf(station, kindsStated);
    const rows = [
      ['Date', station.date + (station.date_precision && station.date_precision !== 'day'
        ? ' (' + station.date_precision + ')' : '')],
      ['Station', kind],
      ['Authority', station.authority],
      ['Instrument', station.instrument],
      ['Act', station.kind],
      ['Printing', station.printing],
      ['Line', lineLabel(station.line)],
      ['Descent', station.parent_kind],
      ['Instrument read', station.act_citation
        ? station.act_citation + ' — ' + (CITATION_WORDS[station.act_citation] || '')
        : null],
      ['Citation', station.citation],
      ['Effect', station.effect
        ? station.effect + (station.effect_established
          ? '' : ' (what it changed here is not established)')
        : null]
    ];
    const list = T.el('dl', 'detail-list');
    rows.forEach(function (row) {
      if (!row[1]) return;
      list.appendChild(T.el('dt', null, row[0]));
      list.appendChild(T.el('dd', null, String(row[1])));
    });
    return list;
  }

  /** What a word in the record means, said once, where it is used. */
  function kindNote(kind) {
    if (kind === M.PRINTED) {
      // NOT "a missal survives". This page draws whatever act-keyed slice it
      // is handed, and on the Code slice the artifact behind a printed station
      // is Friedberg's Decretum or the Editio Romana — calling either one a
      // missal is simply false. The slice declares no word for the artifact
      // and none is invented here: what every printed station does carry, and
      // what `act-history check` requires of it, is the PRINTING it stands on,
      // which is the word the row above already prints.
      return T.el('p', 'detail-weak',
        'A printed station. The printing it stands on survives and no act has ' +
        'been located for it, so nothing here claims one. That is a statement ' +
        'about the evidence and not about the size of the change: the printing ' +
        'is present, the instrument is missing.');
    }
    if (kind === M.UNSTATED) {
      return T.el('p', 'detail-weak',
        'This file states which kind the other stations are and states nothing ' +
        'for this one, so it is left unsaid rather than assumed.');
    }
    return null;
  }

  /* Three states, never two. Words present; words this record never read; and
   * words that exist and may not be printed here. A renderer that showed the
   * last two alike would tell a reader nobody had looked, which is false, or
   * that the prayer was blank, which is worse. */
  function value(text, missing, withheld) {
    if (text) return T.el('span', 'value', text);
    if (withheld) {
      return T.el('span', 'value value-absent', 'withheld here: ' + withheld);
    }
    return T.el('span', 'value value-absent', missing);
  }

  const FIELD_NAMES = {
    mass: 'liturgy', slot: 'place', name: 'heading', incipit: 'incipit',
    text: 'text', order: 'order', title: 'title', day: 'day', hour: 'hour',
    withheld: 'withheld because'
  };

  function fieldRow(field, before, after, wasSide, nowSide) {
    const row = T.el('div', 'change-field');
    row.appendChild(T.el('span', 'change-field-name', FIELD_NAMES[field] || field));
    const pair = T.el('div', 'change-field-pair');
    const long = field === 'text' || field === 'incipit';
    const missing = long
      ? 'this record does not carry these words'
      : 'not established';
    const shown = function (raw, side) {
      const text = raw === undefined || raw === null ? '' : String(raw);
      return value(text, missing, long ? (side || {}).withheld : '');
    };
    const was = T.el('div', 'change-field-side change-field-before');
    was.appendChild(shown(before, wasSide));
    const now = T.el('div', 'change-field-side change-field-after');
    now.appendChild(shown(after, nowSide));
    pair.appendChild(was);
    pair.appendChild(T.el('div', 'change-field-arrow', '→'));
    pair.appendChild(now);
    if (long) pair.className = 'change-field-pair change-field-pair-long';
    row.appendChild(pair);
    return row;
  }

  const STATE_WORDS = {
    entered: 'enters the record',
    gone: 'leaves the liturgy',
    changed: 'altered'
  };

  function whatHappened(row) {
    if (row.kinds && row.kinds.length) return row.kinds.join(', ');
    if (row.state === 'entered') {
      // No departure stands behind it: this is the earliest act for which the
      // tracer read the unit, which is a statement about the reading and not a
      // claim that the act introduced it.
      return 'first carried here';
    }
    return STATE_WORDS[row.state] || row.state;
  }

  function citations(row) {
    const held = (row.cited || []).filter(function (entry) { return entry.basis || entry.note; });
    if (!held.length) return null;
    const wrap = T.el('div', 'basis');
    held.forEach(function (entry) {
      const block = T.el('p', 'basis-entry');
      block.appendChild(T.el('span', 'basis-kind', entry.kind || 'basis'));
      block.appendChild(document.createTextNode(' ' + (entry.basis || entry.note)));
      wrap.appendChild(block);
    });
    return wrap;
  }

  function unitCard(row) {
    const card = T.el('article', 'change change-' + row.state);
    const head = T.el('h4', 'change-head');
    const after = row.after || {};
    const before = row.before || {};
    head.appendChild(T.el('span', 'change-title', after.name || before.name || row.unit));
    head.appendChild(T.el('span', 'change-kinds', whatHappened(row)));
    card.appendChild(head);
    card.appendChild(T.el('p', 'change-where',
      (after.mass || before.mass || '') + ' · ' + (after.slot || before.slot || '') +
      ' · ' + row.unit));

    if (row.state === 'changed') {
      (row.fields || []).forEach(function (field) {
        card.appendChild(fieldRow(field, before[field], after[field], before, after));
      });
      if (!(row.fields || []).length) {
        card.appendChild(T.el('p', 'detail-weak',
          'The act records a departure here and the state it leaves is the same ' +
          'in every field this record carries.'));
      }
    } else {
      const side = row.state === 'gone' ? before : after;
      card.appendChild(standing(side));
    }

    // Rule 3 of guidance/recensions.md on screen: where an act left a unit's
    // state unestablished, the marker prints in place of the inherited words.
    if (row.marker) card.appendChild(T.el('pre', 'marker', row.marker));

    const basis = citations(row);
    if (basis) card.appendChild(basis);

    const link = T.el('button', 'link-button', 'Follow this ' + followWord());
    link.type = 'button';
    link.addEventListener('click', function () { openUnit(row.unit); });
    card.appendChild(link);
    return card;
  }

  /** One side of a unit, printed whole — used where there is no other side. */
  function standing(side) {
    const wrap = T.el('div', 'standing');
    const line = T.el('p', 'standing-incipit');
    line.appendChild(value(side.incipit || '',
      'this record does not carry these words', side.withheld));
    wrap.appendChild(line);
    if (side.text) wrap.appendChild(T.el('p', 'standing-text', side.text));
    return wrap;
  }

  function massCard(row) {
    const card = T.el('article', 'change change-' + row.state);
    const head = T.el('h4', 'change-head');
    const after = row.after || {};
    const before = row.before || {};
    head.appendChild(T.el('span', 'change-title', after.title || before.title || row.mass));
    head.appendChild(T.el('span', 'change-kinds', whatHappened(row)));
    card.appendChild(head);
    card.appendChild(T.el('p', 'change-where', row.mass));
    (row.fields || []).forEach(function (field) {
      card.appendChild(fieldRow(field, before[field], after[field]));
    });
    const basis = citations(row);
    if (basis) card.appendChild(basis);
    return card;
  }

  const EDGE_WORDS = {
    root_basis: 'Why the record starts here',
    parent_basis: 'Why it descends from what it descends from',
    reception_basis: 'The reception this merge asserts',
    via_unrepresented_basis: 'What sits in the gap',
    printing_basis: 'What is known of this printing',
    act_citation_note: 'On the instrument'
  };

  function renderReceptions(host, rows) {
    T.clear(host);
    host.appendChild(T.el('h3', 'detail-section-title', 'Documented reception'));
    host.appendChild(T.el('p', 'detail-weak',
      'These links record reception between lines. They carry ancestry, not a ' +
      'copy of the received parent’s text; this station’s own changes are shown below.'));
    rows.forEach(function (row) {
      const head = T.el('h4', 'edge-title', 'Receives from ');
      head.appendChild(stationLink(row.from));
      host.appendChild(head);
      const list = T.el('dl', 'detail-list');
      [['Relationship', RECEPTION_WORDS[row.kind] || row.kind],
        ['Instrument', row.instrument], ['Citation', row.citation], ['Basis', row.basis]]
        .forEach(function (entry) {
          if (!entry[1]) return;
          list.appendChild(T.el('dt', null, entry[0]));
          list.appendChild(T.el('dd', null, entry[1]));
        });
      host.appendChild(list);
    });
  }

  function renderChanges(host, payload, station) {
    T.clear(host);
    const totals = payload.totals || {};
    host.appendChild(T.el('p', 'detail-summary', changeSummary(station) + '.'));

    // A printed station's diff is a difference between two books, and this
    // project's own measurement of that is unsparing: a comparison of two text
    // layers is worth nothing on its own as evidence about the printings, and
    // is worth something only where an act stands behind it. So the caveat is
    // printed above the differences rather than left for a reader to supply.
    if (M.kindOf(station, kindsStated) !== M.PROMULGATED) {
      host.appendChild(T.el('p', 'detail-weak',
        'No act has been located for this station, so nothing below was ordered ' +
        'by anybody as far as this record knows. What is shown is how this book ' +
        'differs from the one before it — a difference between printings, which ' +
        'is a far weaker thing than a change an authority made, and is not ' +
        'evidence that anyone decided it.'));
    }

    const edges = payload.edges || {};
    const named = Object.keys(EDGE_WORDS).filter(function (key) { return edges[key]; });
    if (named.length) {
      const block = section('On what this station rests');
      named.forEach(function (key) {
        block.appendChild(T.el('h4', 'edge-title', EDGE_WORDS[key]));
        block.appendChild(T.el('p', 'edge-basis', edges[key]));
      });
      host.appendChild(block);
    }

    const groups = groupsIn(payload);
    if (groups.length) {
      const block = section('The ' + plural(groupWord()));
      groups.forEach(function (row) { block.appendChild(massCard(row)); });
      host.appendChild(block);
    }
    if (payload.units && payload.units.length) {
      const block = section('The ' + plural(unitWord()));
      payload.units.forEach(function (row) { block.appendChild(unitCard(row)); });
      host.appendChild(block);
    }
    if (payload.unestablished && payload.unestablished.length) {
      const block = section('Left unestablished');
      block.appendChild(T.el('p', 'detail-weak',
        'The act is known to have acted on these and this record does not know ' +
        'what it left. They are removed rather than carried forward, because ' +
        'carrying them forward would assert that nothing changed.'));
      payload.unestablished.forEach(function (row) {
        const card = T.el('article', 'change change-unestablished');
        card.appendChild(T.el('h4', 'change-head', row.unit));
        card.appendChild(T.el('pre', 'marker', row.marker));
        card.appendChild((function () {
          const link = T.el('button', 'link-button', 'Follow this ' + followWord());
          link.type = 'button';
          link.addEventListener('click', function () { openUnit(row.unit); });
          return link;
        }()));
        block.appendChild(card);
      });
      host.appendChild(block);
    }
    if (!groups.length && !(payload.units || []).length &&
        !(payload.unestablished || []).length) {
      const standing = totals.standing || 0;
      const held = tallyOf(standing, unitWord()) +
        (standing === 1 ? ' stands after it.' : ' stand after it.');
      host.appendChild(T.el('p', 'detail-weak',
        M.kindOf(station, kindsStated) === M.PROMULGATED
          ? 'This act moved nothing in this slice. It keeps its station because ' +
            'an authority acted: a history keyed on diffs would have dropped it, ' +
            'and a history keyed on acts records that the authority spoke and ' +
            'this part of the book did not move. ' + held
          : 'Nothing in this slice differs from what stood before. The book is ' +
            'here because it survives, and this part of it reads as the last one ' +
            'did. ' + held));
    }
  }

  function renderState(host, payload) {
    T.clear(host);
    const totals = payload.totals || {};
    const groups = groupsIn(payload);
    host.appendChild(T.el('p', 'detail-summary',
      tallyOf(totals.units || 0, unitWord()) + ' across ' +
      tallyOf(totals[words.group_key] || 0, groupWord()) +
      ', as this record holds them after ' + payload.title + '.'));
    host.appendChild(T.el('p', 'detail-weak',
      'These counts describe recorded units, not complete transcriptions. ' +
      'A unit may carry only its heading or incipit; unread and withheld words ' +
      'are marked where the text would stand.'));
    if (payload.station_kind && payload.station_kind !== M.PROMULGATED) {
      host.appendChild(T.el('p', 'detail-weak',
        'This is what the surviving book prints at this point. No act stands ' +
        'behind it in this record, so it is a state witnessed and not a state ' +
        'ordered.'));
    }
    groups.forEach(function (mass) {
      const block = T.el('section', 'mass');
      block.appendChild(T.el('h4', 'mass-title',
        mass.title || mass[groupWord()] || ''));
      const meta = [mass.day, mass.hour].filter(Boolean).join(' · ');
      if (meta) block.appendChild(T.el('p', 'mass-meta', meta));
      if (!(mass.units || []).length) {
        block.appendChild(T.el('p', 'detail-weak',
          'This record carries no ' + unitWord() + ' standing in this ' +
          groupWord() + ' at this point.'));
      }
      (mass.units || []).forEach(function (unit) {
        const row = T.el('article', 'held');
        const head = T.el('h5', 'held-name');
        head.appendChild(document.createTextNode(unit.name || unit.slot));
        head.appendChild(T.el('span', 'held-slot', unit.slot));
        row.appendChild(head);
        const line = T.el('p', 'held-incipit');
        line.appendChild(value(unit.incipit || '',
          'this record read the heading of this unit and not its words',
          unit.withheld));
        row.appendChild(line);
        if (unit.text) row.appendChild(T.el('p', 'held-text', unit.text));
        const link = T.el('button', 'link-button', 'Follow this ' + followWord());
        link.type = 'button';
        link.addEventListener('click', function () { openUnit(unit.unit); });
        row.appendChild(link);
        block.appendChild(row);
      });
      host.appendChild(block);
    });
    if ((payload.unestablished || []).length) {
      const block = section('Not established at this point');
      payload.unestablished.forEach(function (row) {
        block.appendChild(T.el('pre', 'marker', row.marker));
      });
      host.appendChild(block);
    }
  }

  /** A fold that fetches its own fragment the first time it is opened. */
  function lazyBlock(summaryText, path, render) {
    const block = T.el('details', 'fold');
    const summary = T.el('summary', 'fold-summary', summaryText);
    block.appendChild(summary);
    const host = T.el('div', 'fold-body');
    const progress=T.el('p','panel-note fragment-status');
    progress.setAttribute('role','status'); progress.setAttribute('aria-live','polite');
    block.appendChild(progress);
    host.appendChild(T.el('p', 'placeholder', 'Not fetched yet.'));
    block.appendChild(host);
    let started = false;
    function load() {
      if (started) return;
      started = true;
      progress.textContent='Loading source text…'; host.setAttribute('aria-busy','true');
      T.clear(host);
      host.appendChild(T.el('p', 'placeholder', 'Loading…'));
      fragment(path).then(function (payload) {
        if (block.isConnected === false) { started = false; return; }
        render(host, payload);
        host.setAttribute('aria-busy','false'); progress.textContent='Source text loaded.';
      }).catch(function (error) {
        started = false;
        if (block.isConnected === false) return;
        T.clear(host);
        host.appendChild(T.el('p', 'error',
          path + ' could not be read: ' + String(error.message || error)));
        const retry = T.el('button', 'link-button', 'Retry');
        retry.type = 'button';
        retry.addEventListener('click', load);
        host.appendChild(retry);
        host.setAttribute('aria-busy','false'); progress.textContent='Source text could not be loaded.';
      });
    }
    block.addEventListener('toggle', function () {
      if (!block.open || started) return;
      load();
    });
    return block;
  }

  /**
   * A station id this record does not carry.
   *
   * It is NOT the newest station. Falling through to the last row answered a
   * stale or mistyped citation with a real act and then rewrote the hash to
   * name that act, so the address bar came to agree with a page the reader had
   * never asked for and nothing on screen said the citation had failed. This
   * refuses in the same terms the law page refuses a canon its record does not
   * carry: the id is quoted back, nothing is opened, and nothing is written to
   * the hash, so the link the reader followed stays exactly as they sent it.
   */
  function reportUnknownStation(id) {
    selected = null;
    Array.prototype.forEach.call(document.querySelectorAll('.station'), function (node) {
      node.classList.remove('station-selected');
    });
    T.clear(detail);
    detail.hidden = false;
    detail.appendChild(T.el('h2', 'detail-title', id));
    detail.appendChild(T.el('p', 'error',
      'This record carries no station with the id “' + id + '”. That is a ' +
      'statement about this record and not about the history: nothing here ' +
      'hands you a neighbouring act instead, because a neighbouring act is a ' +
      'different act.'));
    T.statusLine('This record carries no station with the id ' + id + '.');
  }

  function revealDetail() {
    detail.tabIndex = -1;
    detail.scrollIntoView({block:'start'});
    detail.focus();
  }

  function open(id) {
    const station = byId.get(id);
    if (!station) return;
    selected = id;
    Array.prototype.forEach.call(document.querySelectorAll('.station'), function (node) {
      node.classList.toggle('station-selected', node.getAttribute('data-station') === id);
    });

    T.clear(detail);
    detail.hidden = false;
    const returnToMap = T.el('button', 'link-button', 'Back to this station on the map');
    returnToMap.type = 'button';
    returnToMap.addEventListener('click', function () {
      const button = Array.from(document.querySelectorAll('.route-title')).find(function (node) {
        return node.getAttribute('data-station') === id;
      });
      if (button) { button.scrollIntoView({block:'center'}); button.focus(); }
    });
    detail.appendChild(returnToMap);
    detail.appendChild(T.el('h2', 'detail-title', nameOf(station)));
    detail.appendChild(facts(station));
    const received = receptionsOf(station);
    const receptionHost = received.length ? T.el('section', 'detail-section detail-receptions') : null;
    if (receptionHost) {
      renderReceptions(receptionHost, received);
      detail.appendChild(receptionHost);
    }
    const note = kindNote(M.kindOf(station, kindsStated));
    if (note) detail.appendChild(note);
    if ((station.via_unrepresented || []).length) {
      detail.appendChild(T.el('p', 'detail-gap',
        'The descent into this station runs through ' +
        station.via_unrepresented.join(', ') +
        ', which this record does not carry. The connector is drawn broken for ' +
        'that reason: the edge means “descends from”, not “immediately follows”.'));
    }
    if ((station.departures || []).length) {
      detail.appendChild(T.el('p', 'detail-departures',
        'Departures recorded at this act: ' + station.departures.join(', ') + '.'));
    }

    if ((station.parents || []).length > 1) {
      const note = T.el('p', 'detail-weak');
      note.appendChild(document.createTextNode(
        'This station records ' + station.parents.length + ' parents. Its own ' +
        'changes are shown below; the parent stations are '));
      station.parents.forEach(function (parent, index) {
        if (index) note.appendChild(document.createTextNode(index === station.parents.length - 1
          ? ' and ' : ', '));
        note.appendChild(stationLink(parent));
      });
      note.appendChild(document.createTextNode('.'));
      detail.appendChild(note);
    }

    // The generator names the fragment; the page never composes its path. Two
    // naming rules is one naming rule too many.
    const changes = T.el('div', 'detail-changes');
    changes.appendChild(T.el('p', 'placeholder', 'Loading what changed…'));
    detail.appendChild(changes);
    if (station.station_path) {
      fragment('structure/act-history/' + station.station_path).then(function (payload) {
        if (receptionHost && (payload.edges || {}).receptions) {
          renderReceptions(receptionHost, payload.edges.receptions);
        }
        renderChanges(changes, payload, station);
      }).catch(function (error) {
        T.clear(changes);
        changes.appendChild(T.el('p', 'error',
          'What changed here could not be read: ' + String(error.message || error)));
      });
    } else {
      T.clear(changes);
      changes.appendChild(T.el('p', 'detail-weak',
        'This map file names no change set for this station, so none is shown. ' +
        'Working one out here would be a second answer to a question the ' +
        'generator already answers.'));
    }

    if (station.state_path) {
      detail.appendChild(lazyBlock(
        words.unit_named
          ? 'Read the ' + plural(words.unit_named) + ' as they stood after this act'
          : 'Read the recorded units as they stood after this act',
        'structure/act-history/' + station.state_path,
        renderState));
    }

    T.statusLine(nameOf(station) + ': ' + changeSummary(station));
    T.writeHash([['station', id], ['unit', openedUnit]]);
  }

  /* ------------------------------------------------------------------------
   * One prayer through time
   * --------------------------------------------------------------------- */

  function renderUnit(payload) {
    T.clear(unitView);
    const head = T.el('p', 'detail-summary');
    head.appendChild(document.createTextNode(
      (payload.name || payload.unit) + ' — ' +
      payload.stations.length + ' act' + (payload.stations.length === 1 ? '' : 's') +
      ' touched it. It enters this record at ' + payload.entered_at + '. '));
    head.appendChild(document.createTextNode(payload.standing
      ? 'It still stands at the end of the line drawn here.'
      : 'It leaves the liturgy at ' + payload.left_at + '.'));
    unitView.appendChild(head);

    payload.stations.forEach(function (stop) {
      const card = T.el('article', 'stop change-' + stop.state);
      const title = T.el('h4', 'change-head');
      title.appendChild(T.el('span', 'change-title', stop.title || stop.act));
      title.appendChild(T.el('span', 'change-kinds', whatHappened(stop)));
      card.appendChild(title);
      card.appendChild(T.el('p', 'change-where',
        stop.date + ' · ' + (stop.instrument || 'instrument not carried here')));
      if (stop.state === 'changed') {
        (stop.fields || []).forEach(function (field) {
          card.appendChild(fieldRow(field, (stop.before || {})[field],
            (stop.after || {})[field], stop.before, stop.after));
        });
      } else {
        card.appendChild(standing(stop.state === 'gone' ? (stop.before || {}) : (stop.after || {})));
      }
      const basis = citations(stop);
      if (basis) card.appendChild(basis);
      const go = T.el('button', 'link-button', 'Go to this station');
      go.type = 'button';
      go.addEventListener('click', function () {
        open(stop.act);
        detail.scrollIntoView({ block: 'start' });
      });
      card.appendChild(go);
      unitView.appendChild(card);
    });
  }

  function loadUnitFragment(id) {
    const loadFromPacks = function (packs) {
      const packPath = packs.prefix + T.bucketName(id, packs.buckets) + packs.suffix;
      const fetchPack = unitPackLoader
        ? unitPackLoader.load('structure/act-history/' + packPath)
        : fragment('structure/act-history/' + packPath);
      return fetchPack.then(function (pack) {
        if (!pack || !Object.prototype.hasOwnProperty.call(pack, id)) {
          throw new Error(id + ' was not found in ' + packPath);
        }
        return pack[id];
      });
    };
    const isValidPacks = function (packs) {
      return Boolean(packs && packs.schema === 'triptych-hash-packs/v1' &&
        Number.isInteger(packs.buckets) && packs.buckets > 0);
    };
    const directFallback = function () {
      const row = unitIndex.get(id);
      const path = row && row.path ? row.path : SLICE + '/unit/' + id + '.json';
      return fragment('structure/act-history/' + path);
    };
    if (isValidPacks(indexUnitPacks)) return loadFromPacks(indexUnitPacks);
    if ((spine && spine.units_path) || indexPending) {
      return loadIndex().then(function () {
        if (isValidPacks(indexUnitPacks)) return loadFromPacks(indexUnitPacks);
        return directFallback();
      });
    }
    return directFallback();
  }

  let unitRequestToken = 0;

  function openUnit(id) {
    const token = ++unitRequestToken;
    openedUnit = id;
    follow.hidden = false;
    T.clear(unitView);
    unitView.appendChild(T.el('p', 'placeholder', 'Loading ' + id + '…'));
    loadUnitFragment(id).then(function (payload) {
      if (token !== unitRequestToken || openedUnit !== id) return;
      renderUnit(payload);
    }).catch(function (error) {
      if (token !== unitRequestToken || openedUnit !== id) return;
      T.clear(unitView);
      unitView.appendChild(T.el('p', 'error',
        'That unit’s history could not be read: ' + String(error.message || error)));
    });
    if (unitSelect.value !== id) unitSelect.value = id;
    T.writeHash([['station', selected], ['unit', id]]);
    follow.scrollIntoView({ block: 'nearest' });
  }

  /* The index of every unit is itself a file, and it grows with the record, so
   * it is fetched when a reader asks to browse rather than at load. */
  let indexPending = null;

  function loadIndex() {
    if (indexPending) return indexPending;
    indexButton.hidden = true;
    const unitsPath = (spine && spine.units_path) || (SLICE + '/units.json');
    indexPending = fragment('structure/act-history/' + unitsPath).then(function (payload) {
      indexUnitPacks = (payload && payload.unit_packs) || null;
      const units = payload.units || [];
      units.forEach(function (unit) { unitIndex.set(unit.unit, unit); });
      T.fillSelect(unitSelect, units.map(function (unit) {
        return {
          value: unit.unit,
          group: unit.mass,
          label: (unit.name || unit.slot) + ' — ' + unit.slot +
            (unit.standing ? '' : ' (absent by ' + unit.left_at + ')')
        };
      }));
      unitSelect.disabled = !units.length;
      return units;
    }).catch(function (error) {
      indexPending = null;
      throw error;
    });
    return indexPending;
  }

  function fillUnits() {
    follow.hidden = false;
    unitSelect.addEventListener('change', function () { openUnit(unitSelect.value); });
    const wake = function () {
      loadIndex().catch(function (error) {
        T.clear(unitView);
        unitView.appendChild(T.el('p', 'error',
          'The unit index could not be read: ' + String(error.message || error)));
      });
    };
    ['mousedown', 'focus', 'keydown'].forEach(function (event) {
      unitSelect.addEventListener(event, wake);
    });
    indexButton.addEventListener('click', wake);
  }

  /* ------------------------------------------------------------------------
   * Where the lines part
   *
   * A fork's shared base is its parent, by construction, so this needs no table
   * and computes none: it reads the same edges the map draws, and points at the
   * base station's own state for what the two lines held in common.
   * --------------------------------------------------------------------- */

  function stationLink(id) {
    const button = T.el('button', 'link-button', nameOf(byId.get(id)) || id);
    button.type = 'button';
    button.addEventListener('click', function () {
      open(id);
      detail.scrollIntoView({ block: 'start' });
    });
    return button;
  }

  function sideOfJunction(base, line) {
    const block = T.el('div', 'junction-side');
    const stations = spine.stations || [];
    block.appendChild(T.el('h4', 'junction-side-title', lineLabel(line)));
    // With no shared base there is nothing to stand below, so the line is shown
    // whole: what it holds is what it holds independently.
    const after = base
      ? M.afterBase(stations, base, line)
      : stations.filter(function (station) { return station.line === line; })
        .map(function (station) { return station.id; });
    if (!after.length) {
      block.appendChild(T.el('p', 'detail-weak',
        'Nothing below the base stands on this line in this record. An empty ' +
        'branch that is honestly empty measures what this corpus holds, not ' +
        'what happened.'));
      return block;
    }
    const list = T.el('ul', 'junction-list');
    after.forEach(function (id) {
      const item = T.el('li', null);
      item.appendChild(stationLink(id));
      const station = byId.get(id);
      item.appendChild(T.el('span', 'junction-count', station ? changeSummary(station) : ''));
      list.appendChild(item);
    });
    block.appendChild(list);
    return block;
  }

  function renderJunctions() {
    const pairs = spine.commonality || [];
    T.clear(linesView);
    linesPanel.hidden = false;
    if (!pairs.length) {
      linesView.appendChild(T.el('p', 'detail-weak',
        'This record holds one line, so there is no pair to compare.'));
      return;
    }
    const unconnected = pairs.filter(function (pair) { return !(pair.shared_base || []).length; });
    if (unconnected.length) {
      const fold = T.el('details', 'unconnected-pairs');
      fold.appendChild(T.el('summary', null, unconnected.length + ' line pairs have no shared act recorded'));
      fold.appendChild(T.el('p', 'panel-note', 'Earlier ancestry and shared wording are not established by this graph. ' +
        'These are gaps in the encoded evidence, not proof of isolation. The traditions and connections overview ' +
        'carries separate source-cited research claims and bounded text comparisons.'));
      const list = T.el('ul', null);
      unconnected.forEach(function (pair) {
        list.appendChild(T.el('li', null, lineLabel(pair.a) + ' / ' + lineLabel(pair.b)));
      });
      fold.appendChild(list);
      linesView.appendChild(fold);
    }
    pairs.filter(function (pair) { return (pair.shared_base || []).length; }).forEach(function (pair) {
      const card = T.el('article', 'junction');
      card.appendChild(T.el('h3', 'junction-head',
        lineLabel(pair.a) + ' and ' + lineLabel(pair.b)));

      const bases = pair.shared_base || [];
      const parted = pair.diverged_at || bases[bases.length - 1];
      const base = T.el('p', 'junction-base');
      base.appendChild(document.createTextNode(
        'The last act both lines descend from is '));
      base.appendChild(stationLink(parted));
      base.appendChild(document.createTextNode(
        '. This is shared ancestry in the recorded graph. A reception does ' +
        'not copy text between lines, so a shared ancestor alone does not ' +
        'establish identical texts. The stations below show each line’s later record.'));
      card.appendChild(base);
      if (bases.length > 1) {
        card.appendChild(T.el('p', 'detail-weak',
          'This pair has more than one best common ancestor — ' +
          bases.join(', ') + ' — which means the descent above them is itself ' +
          'branched. All of them are shown as bases rather than one being ' +
          'picked.'));
      }

      card.appendChild(sideOfJunction(parted, pair.a));
      card.appendChild(sideOfJunction(parted, pair.b));

      const at = byId.get(parted);
      if (at && at.state_path) {
        card.appendChild(lazyBlock(
          'Read the recorded state at this shared ancestor',
          'structure/act-history/' + at.state_path,
          renderState));
      }
      linesView.appendChild(card);
    });
  }

  /* ------------------------------------------------------------------------
   * Boot
   * --------------------------------------------------------------------- */

  function describeLegend() {
    T.clear(legend);
    const stations = spine.stations || [];
    const counts = new Map();
    stations.forEach(function (station) {
      const kind = M.kindOf(station, kindsStated);
      counts.set(kind, (counts.get(kind) || 0) + 1);
    });
    const shown = [M.PROMULGATED, M.PRINTED, M.UNSTATED].filter(function (kind) {
      return counts.get(kind);
    });
    shown.forEach(function (kind) {
      const item = T.el('span', 'legend-item legend-' + kind);
      item.appendChild(T.el('span', 'legend-mark'));
      item.appendChild(document.createTextNode(
        counts.get(kind) + ' ' + kind +
        (kind === M.PROMULGATED ? ' — an act stands behind it'
          : kind === M.PRINTED ? ' — a printing survives and no act has been located'
            : ' — this file says nothing about which')));
      legend.appendChild(item);
    });
    const receptionCount = stations.reduce(function (count, station) {
      return count + receptionsOf(station).length;
    }, 0);
    if (receptionCount) {
      const item = T.el('span', 'legend-item legend-reception');
      const mark = T.el('span', 'legend-mark');
      mark.setAttribute('aria-hidden', 'true');
      item.appendChild(mark);
      item.appendChild(document.createTextNode(
        receptionCount + ' documented reception' + (receptionCount === 1 ? '' : 's') +
        ' — a hollow track enters a double-ring station; open it for the instrument and evidence'));
      legend.appendChild(item);
    }
    legend.appendChild(T.el('span', 'legend-item',
      'A crossing without a station marker asserts no connection. Parent links ' +
      'follow the recorded evidence; order alone does not establish textual descent.'));
    [['stated', 'Wider line: an act or book states the parent link'],
      ['attributed', 'Medium line: a cited scholarly attribution'],
      ['sequence', 'Narrower line: recorded sequence; textual descent not established']].forEach(function (entry) {
      const item = T.el('span', 'legend-item legend-' + entry[0]);
      item.appendChild(T.el('span', 'legend-mark'));
      item.appendChild(document.createTextNode(entry[1]));
      legend.appendChild(item);
    });
    const broken = stations.filter(function (station) {
      return (station.via_unrepresented || []).length;
    }).length;
    if (broken) {
      const item = T.el('span', 'legend-item legend-gap');
      item.appendChild(T.el('span', 'legend-mark'));
      item.appendChild(document.createTextNode(
        broken + ' broken connector' + (broken === 1 ? '' : 's') +
        ' — the descent crosses an edition this record does not carry'));
      legend.appendChild(item);
    }
  }

  function fromHash(params) {
    const state = params || T.readHash();
    return { station: state.get('station'), unit: state.get('unit') };
  }

  function start(data) {
    spine = data;
    readVocabulary(data);
    const scope = document.getElementById('map-scope');
    if (scope) scope.hidden = data.vocabulary !== 'liturgy';
    const stations = data.stations || [];
    byId = new Map(stations.map(function (station) { return [station.id, station]; }));
    kindsStated = M.kindsAreStated(stations);
    draw();
    describeLegend();

    const lines = (data.lines || []).map(function (line) { return line.label; });
    const roots = stations.filter(function (station) {
      return !(station.parents || []).length;
    }).length;
    tally.textContent = stations.length + ' stations on ' + (data.lines || []).length +
      ' recorded lines; ' + roots + ' unconnected starting points in this record. ' +
      'This is the selected historical slice, not a comprehensive history.';

    fillUnits();
    renderJunctions();

    // The last station in topological order is the furthest the record reaches,
    // which is where a reader with no other instruction should arrive.
    const wanted = fromHash();
    if (wanted.unit) openUnit(wanted.unit);
    if (wanted.station) {
      if (byId.has(wanted.station)) open(wanted.station);
      else reportUnknownStation(wanted.station);
      revealDetail();
    }
    else if (stations.length) open(stations[stations.length - 1].id);

    T.onHashChange(function (params) {
      const next = fromHash(params);
      if (next.unit && next.unit !== openedUnit) openUnit(next.unit);
      if (!next.station || next.station === selected) return;
      if (byId.has(next.station)) open(next.station);
      else reportUnknownStation(next.station);
      revealDetail();
    });
  }

  /**
   * Which slice this page opens on.
   *
   * `act-history structure` writes the manifest beside the map files it writes,
   * naming exactly the slices that are THERE, and declaring which one to open.
   * This page used to name one in its own source, which meant the landing slice
   * was a fact about a browser file rather than about the record: it opened on
   * the twelve-station tracer, two lines and one fork, which is the shape this
   * drawing is least needed for.
   *
   * `default` is read, NEVER inferred from row order. The manifest does put the
   * landing slice first, and relying on that would work today and break
   * silently the day the rows were sorted for some unrelated reason.
   *
   * `?slice=` still overrides, and overrides without consulting the manifest —
   * a slice built into a data root of one's own is reachable before anything
   * lists it, which is what the parameter was for.
   */
  async function chosenSlice() {
    if (/^[a-z0-9][a-z0-9-]*$/.test(ASKED || '')) return ASKED;
    const file = await T.loadJSON(MANIFEST);
    const slices = (file && file.slices) || [];
    const declared = (file && file.default) || '';
    if (slices.some(function (row) { return row && row.id === declared; })) return declared;
    return (slices.length && slices[0] && slices[0].id) || '';
  }

  /* The catalogue is a second view of the research, not another act graph.
   * Its chronology and source states come from the generator. In particular,
   * sorting records never supplies a parent edge or admits a new station. */
  const CATALOGUE = 'structure/act-history/catalogue.json';
  const STAGE_HISTORY = 'structure/act-history/stage-history.json';
  const MASS_PARTS = 'structure/act-history/mass-parts.json';
  let catalogueData = null;

  function safeManifestPath(manifest, field, fallback) {
    const value = manifest && typeof manifest[field] === 'string' ? manifest[field] : '';
    if (value && /^[a-z0-9][a-z0-9._/-]*\.json(?:\.gz)?$/.test(value) && value.indexOf('..') === -1) {
      return 'structure/act-history/' + value;
    }
    return fallback;
  }

  function catalogueValid(data) {
    const object = function (value) { return value && typeof value === 'object' && !Array.isArray(value); };
    const string = function (value) { return typeof value === 'string'; };
    const ids = new Set();
    if (!object(data) || data.schema !== 'triptych-eucharistic-history/v1' ||
        !Array.isArray(data.entries) || !Array.isArray(data.limitations) ||
        !data.limitations.every(string) || !Array.isArray(data.text_sets)) return false;
    const entriesValid = data.entries.every(function (row) {
      if (!object(row) || !row.id || ids.has(row.id)) return false;
      ids.add(row.id);
      if (!['id', 'family', 'title', 'date_label', 'record_kind', 'evidence_status',
        'text_status', 'substantive_status'].every(function (key) { return string(row[key]); })) return false;
      if (!object(row.origin) || !object(row.source_record) || !Array.isArray(row.sources) ||
          !Array.isArray(row.links)) return false;
      if (!row.sources.every(object) || !row.links.every(object)) return false;
      if (row.chronology !== null && (!object(row.chronology) ||
          !Number.isFinite(row.chronology.start) || !Number.isFinite(row.chronology.end) ||
          row.chronology.end < row.chronology.start)) return false;
      if (row.act_ref !== null && (!object(row.act_ref) ||
          !/^[a-z0-9][a-z0-9-]*$/.test(row.act_ref.slice || '') ||
          !/^[a-z0-9][a-z0-9-]*$/.test(row.act_ref.station_id || ''))) return false;
      return true;
    }) && data.text_sets.every(object);
    if (!entriesValid) return false;
    if (data.presentation_groups !== undefined && (!Array.isArray(data.presentation_groups) ||
        !data.presentation_groups.every(function (g) { return object(g) && string(g.id) && string(g.label); }))) return false;
    for (const entity of data.relationship_entities || []) {
      if (!object(entity) || !string(entity.id) || ids.has(entity.id) ||
          entity.kind !== 'textual-tradition' || entity.chronology !== null ||
          !string(entity.label) || !string(entity.family) || !Array.isArray(entity.evidence)) return false;
      ids.add(entity.id);
    }
    if (data.relationships === undefined) return true;
    if (!Array.isArray(data.relationships)) return false;
    const relationshipIds = new Set();
    return data.relationships.every(function (row) {
      if (!object(row) || !string(row.id) || relationshipIds.has(row.id)) return false;
      relationshipIds.add(row.id);
      return ids.has(row.from) && ids.has(row.to) && row.from !== row.to &&
        ['borrowing','reception','shared-text','common-ancestry','edition-succession'].includes(row.kind) &&
        ['sourced','attributed','disputed','unresolved'].includes(row.certainty) &&
        row.directed === ['borrowing','reception','edition-succession'].includes(row.kind) && row.git_ancestry === false && row.text_inheritance === false &&
        ['scope','basis','limitations'].every(function (key) { return string(row[key]) && row[key].trim(); }) &&
        Array.isArray(row.evidence) && row.evidence.length > 0 && row.evidence.every(function (e) {
          return object(e) && string(e.source_id) && string(e.locus) && object(e.source) &&
            string(e.source.title) && ['inspected','not-inspected'].includes(e.source.inspection_status) &&
            (row.certainty !== 'sourced' || e.source.inspection_status === 'inspected');
        }) && Array.isArray(row.comparison_links) && row.comparison_links.every(function (c) {
          return object(c) && /^[a-z0-9][a-z0-9-]*$/.test(c.id || '') &&
            (c.projection_path === 'comparisons/' + c.id + '.json' ||
             c.projection_path === 'comparisons/' + c.id + '.json.gz');
        });
    });
  }

  function catalogueText(value) {
    if (value === null || value === undefined || value === '') return 'Not recorded';
    return typeof value === 'object' ? JSON.stringify(value, null, 2) : String(value);
  }

  function catalogueURL(value) {
    // Source-controlled URLs still cross a trust boundary. Reject executable
    // schemes, credentials, local file paths, and protocol-relative URLs.
    if (typeof value !== 'string' || !/^https?:\/\//i.test(value)) return null;
    try {
      const url = new URL(value);
      return !url.username && !url.password ? url.href : null;
    } catch (_) { return null; }
  }

  function catalogueLink(url, label) {
    const safe = catalogueURL(url);
    if (!safe) return T.el('span', null, catalogueText(label) + ' — link unavailable');
    const link = T.el('a', null, catalogueText(label));
    link.href = safe;
    link.rel = 'noopener noreferrer';
    return link;
  }

  function sourceLibraryLink(link, row) {
    const id=link.edition_id, label='Open edition in the Source Library';
    if (typeof id!=='string' || id!==id.trim() || !/^edition\.[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$/.test(id) ||
        id!==row.source_record.source_library_edition_id || link.url!=='../sources/#edition='+encodeURIComponent(id))
      return T.el('span',null,label+' — link unavailable');
    const anchor=T.el('a',null,label);
    anchor.href=link.url;
    return anchor;
  }

  function safeHref(url) {
    if (typeof T.safeHref === 'function') return T.safeHref(url);
    const value = String(url === null || url === undefined ? '' : url).trim();
    if (!value || /[\u0000-\u001f\u007f]/.test(value)) return null;
    if (/^https:\/\/[^/\\]/i.test(value)) return value;
    return /^[a-z][a-z0-9+.-]*:/i.test(value) || /^[/\\]{2}/.test(value) ? null : value;
  }

  function historyURL(view, slice, hash) {
    const query = new URLSearchParams(window.location.search);
    ['use', 'books', 'prayer', 'spell', 'rubrics', 'theme', 'rite', 'from', 'to',
      'story', 'family', 'chain', 'step', 'text', 'part', 'at', 'events', 'q'].forEach(function (k) {
      query.delete(k);
    });
    if (view === 'time') {
      query.delete('view');
      query.delete('slice');
    } else if (view === 'books' || view === 'churches' || view === 'connections') {
      query.set('view', view);
      query.delete('slice');
    } else {
      query.set('view', view);
      if (slice) query.set('slice', slice);
      else if (slice === '' || slice === false) query.delete('slice');
    }
    const text = query.toString();
    // Relative to this route, including under a project-path deployment.
    return (text ? '?' + text : '?') + (hash || '');
  }

  function catalogueHash(family, query, record) {
    const params = new URLSearchParams();
    if (family) params.set('family', family);
    if (query) params.set('q', query);
    if (record) params.set('record', record);
    return '#' + params.toString();
  }

  function catalogueRecord(row, target) {
    T.clear(target);
    target.hidden = false;
    const back = T.el('button', 'link-button', 'Back to source results');
    back.type = 'button';
    back.addEventListener('click', function () {
      const previous = document.getElementById('catalogue-entry-' + row.id);
      (previous || document.getElementById('catalogue-family')).focus();
    });
    target.appendChild(back);
    target.appendChild(T.el('h3', 'panel-title', row.title));
    const fields = T.el('dl', 'catalogue-facts');
    const add = function (label, value) {
      fields.appendChild(T.el('dt', null, label));
      fields.appendChild(T.el('dd', null, catalogueText(value)));
    };
    add('Record group', row.presentation_group ? row.presentation_group.label : row.family);
    add('Family in source inventory', row.family);
    add('Language as recorded', row.source_record.language || row.source_record.languages);
    if (row.source_record.language_scope || row.source_record.inclusion_status) {
      add('Language scope', row.source_record.language_scope || row.source_record.inclusion_status);
    }
    add('Date as recorded', row.date_label);
    if (row.chronology) {
      add('Date interpretation', [row.chronology.kind, row.chronology.certainty].filter(Boolean).join(' · '));
    } else add('Chronology', 'Undated or unresolved; no year has been inferred.');
    add('Record kind', row.record_kind);
    add('Evidence status', row.evidence_status);
    add('Source acquisition', row.acquisition_status);
    add('Text status', row.text_status);
    add('Substantive-version status', row.substantive_status);
    target.appendChild(fields);
    target.appendChild(T.el('p', 'detail-weak',
      'The statuses above are separate findings. A catalogue identification or a held scan does not ' +
      'establish a substantive version, a collated text, or a complete book. The original record below ' +
      'preserves the stated basis and unresolved work.'));
    if (row.act_ref) {
      const paragraph = T.el('p', null);
      const link = T.el('a', null, 'Open the recorded station in the historical map');
      link.href = historyURL('map', row.act_ref.slice,
        '#station=' + encodeURIComponent(row.act_ref.station_id));
      paragraph.appendChild(link);
      target.appendChild(paragraph);
    } else target.appendChild(T.el('p', 'panel-note',
      'No accepted act-history station is linked to this record.'));
    appendRecordRelations(row, target);
    const xref = catalogueData && catalogueData.cross_references && catalogueData.cross_references.by_record_id &&
      catalogueData.cross_references.by_record_id[row.id];
    if (xref && ((xref.stages && xref.stages.length) || (xref.comparisons && xref.comparisons.length))) {
      const box = T.el('section', 'history-xref-box');
      box.appendChild(T.el('h4', null, 'Elsewhere in this Missal Timeline'));
      const list = T.el('ul', 'history-xref-list');
      (xref.stages || []).forEach(function (st) {
        const item = T.el('li', null);
        const link = T.el('a', null, st.tradition_label + ' — ' + st.label + ' (' + st.date_label + ')');
        link.href = historyURL('timeline', null, '#' + new URLSearchParams([['tradition', st.tradition_id], ['stage', st.id]]).toString());
        item.appendChild(link);
        if (st.text_coverage && st.text_coverage !== 'not-transcribed') {
          item.appendChild(T.el('span', 'stage-badge stage-badge-text', ' ' + M.say(st.text_coverage)));
        }
        list.appendChild(item);
      });
      (xref.comparisons || []).forEach(function (comp) {
        const item = T.el('li', null);
        const link = T.el('a', null, 'Witness comparison: ' + comp.title);
        link.href = historyURL('catalogue', null, '#compare=' + encodeURIComponent(comp.id));
        item.appendChild(link);
        list.appendChild(item);
      });
      box.appendChild(list);
      target.appendChild(box);
    }
    target.appendChild(T.el('h4', null, 'Sources and access'));
    const sources = T.el('ul', 'catalogue-sources');
    row.sources.forEach(function (source) {
      const item = T.el('li', null);
      item.appendChild(catalogueLink(source.url, source.label || source.id || source.url));
      item.appendChild(T.el('p', 'panel-note', 'Inspection: ' + catalogueText(source.inspection)));
      sources.appendChild(item);
    });
    row.links.forEach(function (link) {
      if (link.kind!=='source-library-edition' && row.sources.some(function (source) { return source.url === link.url; })) return;
      const item = T.el('li', null);
      item.appendChild(link.kind==='source-library-edition' ? sourceLibraryLink(link,row)
        : catalogueLink(link.url, link.label || link.kind || link.url));
      sources.appendChild(item);
    });
    if (!sources.childNodes.length) sources.appendChild(T.el('li', null, 'No source access link is recorded.'));
    target.appendChild(sources);
    const original = T.el('details', 'catalogue-original');
    original.appendChild(T.el('summary', null, 'Original inventory metadata'));
    original.appendChild(T.el('p', 'panel-note', [row.origin.inventory, row.origin.table, row.origin.id]
      .map(catalogueText).join(' · ')));
    original.appendChild(T.el('pre', null, JSON.stringify(row.source_record, null, 2)));
    target.appendChild(original);
  }

  const RELATION_WORDS = {
    borrowing:'Borrowing', reception:'Reception', 'shared-text':'Shared wording',
    'common-ancestry':'Common ancestry', 'edition-succession':'Edition succession'
  };

  function endpointLink(endpoint) {
    if (endpoint.entity) return T.el('span', 'relation-entity', endpoint.title);
    const link = T.el('a', null, endpoint.title);
    link.href = historyURL('catalogue', null, catalogueHash('', '', endpoint.id));
    return link;
  }

  function relationshipEvidence(relation, target, data) {
    const row = relation.record;
    target.appendChild(T.el('p', 'relation-claim', row.basis));
    target.appendChild(T.el('p', 'panel-note', 'Scope: ' + row.scope));
    target.appendChild(T.el('p', 'detail-weak', row.limitations));
    target.appendChild(T.el('p', 'panel-note',
      'This research relationship does not create a historical station, a Git parent, or inherited text.'));
    const citations = T.el('ul', 'catalogue-sources');
    row.evidence.forEach(function (evidence) {
      const item = T.el('li', null);
      item.appendChild(catalogueLink(evidence.source.url, evidence.source.title));
      item.appendChild(T.el('p', null, evidence.locus));
      item.appendChild(T.el('p', 'panel-note', 'Source inspection: ' + evidence.source.inspection_status +
        ' · ' + catalogueText(evidence.source.inspection)));
      citations.appendChild(item);
    });
    target.appendChild(citations);
    (row.comparison_links || []).forEach(function (link) {
      const declaration = (data.comparisons || []).find(function (c) { return c.id === link.id; });
      if (!declaration) return;
      const fold = lazyBlock('Read linked text comparison: ' + (declaration.label || declaration.title || declaration.id),
        'structure/act-history/' + link.projection_path, function (host,payload) {
          renderComparison(host,payload,declaration,data && data.git_repository);
        });
      fold.classList.add('comparison-fold');
      target.appendChild(fold);
    });
    target.appendChild(T.el('p', 'panel-note', 'Relationship ID: ' + row.id));
  }

  function relationDiagram(relation, data, overviewAnchor) {
    const row = relation.record;
    const article = T.el('article', 'research-connection relation-' + row.kind);
    article.setAttribute('data-relationship', row.id);
    if (overviewAnchor) article.id = 'research-R' + String(relation.number).padStart(2,'0');
    const caption = T.el('h4', null, 'R' + String(relation.number).padStart(2,'0') + ' · ' +
      RELATION_WORDS[row.kind] + ' · ' + row.certainty);
    article.appendChild(caption);
    if (row.label && row.label !== row.kind) article.appendChild(T.el('p', 'relation-subtitle', row.label));
    const diagram = T.el('div', 'relationship-diagram');
    [relation.from,relation.to].forEach(function (endpoint,i) {
      if (i) {
        const bridge = T.el('span', 'relationship-bridge' + (row.directed ? ' directed' : ''));
        bridge.setAttribute('aria-label', row.directed ? 'directed relationship' : 'symmetric relationship');
        bridge.appendChild(T.el('span', null, row.directed ? '→' : '↔'));
        diagram.appendChild(bridge);
      }
      const stop = T.el('div', 'relationship-endpoint' + (endpoint.entity ? ' conceptual-endpoint' : ''));
      stop.appendChild(T.el('p', 'endpoint-group', endpoint.group));
      stop.appendChild(endpointLink(endpoint));
      stop.appendChild(T.el('p', 'panel-note', endpoint.date));
      if (endpoint.entity) {
        const qualification = T.el('details', 'entity-evidence');
        qualification.appendChild(T.el('summary', null, 'Why this textual tradition is named'));
        ['scope','basis','limitations'].forEach(function (key) {
          if (endpoint.record[key]) qualification.appendChild(T.el('p', 'panel-note', endpoint.record[key]));
        });
        (endpoint.record.evidence || []).forEach(function (evidence) {
          if (!evidence.source) return;
          const source = T.el('p', 'panel-note');
          source.appendChild(catalogueLink(evidence.source.url, evidence.source.title));
          source.appendChild(T.el('span', null, ' · ' + evidence.locus + ' · ' + evidence.source.inspection_status));
          qualification.appendChild(source);
        });
        stop.appendChild(qualification);
      }
      stop.appendChild(T.el('p', 'endpoint-status', endpoint.entity
        ? 'Textual reference, shown without a date axis'
        : endpoint.record.act_ref ? 'Recorded edition or reform'
          : 'Historical book candidate'));
      if (!endpoint.entity) stop.appendChild(T.el('p', 'panel-note',
        endpoint.record.record_kind + ' · Evidence: ' + endpoint.record.evidence_status));
      diagram.appendChild(stop);
    });
    article.appendChild(diagram);
    const evidence = T.el('details', 'relation-evidence');
    evidence.appendChild(T.el('summary', null, 'Evidence, scope, and limits' +
      (row.comparison_links.length ? ' · linked text comparison' : '')));
    relationshipEvidence(relation,evidence,data);
    article.appendChild(evidence);
    return article;
  }

  function appendRecordRelations(row, target) {
    if (!catalogueData) return;
    const relations = M.overviewModel(catalogueData).relations.filter(function (r) {
      return r.from.id === row.id || r.to.id === row.id;
    });
    target.appendChild(T.el('h4', null, 'Recorded research connections'));
    if (!relations.length) target.appendChild(T.el('p', 'panel-note',
      'Connections for this record have not yet been investigated or established here. This does not establish historical isolation.'));
    relations.forEach(function (r) { target.appendChild(relationDiagram(r,catalogueData)); });
  }

  function renderNetwork(data, selectedFamily) {
    const host = document.getElementById('overview-network');
    if (!host) return;
    T.clear(host);
    const panels = M.networkLayout(data);
    host.appendChild(T.el('h3', null, 'Traditions and documented connections'));
    host.appendChild(T.el('p', 'panel-note',
      'Follow the colored routes between named groups, then open an R reference for the exact books, evidence, and text comparisons. ' +
      'Positions show connections, not dates or historical origins. A crossing without a circle is not a connection. ' +
      'Groups without a recorded relationship remain in the coverage index; their connections have not yet been investigated or established here.'));
    const legend = T.el('ul', 'network-legend');
    ['borrowing','reception','shared-text','common-ancestry','edition-succession'].forEach(function (kind) {
      const style = M.networkStyle(kind), item = T.el('li');
      const sample = svg('svg',{viewBox:'0 0 64 14',width:64,height:14,'aria-hidden':'true'});
      sample.appendChild(svg('path',{d:'M 2 7 L 62 7',stroke:style.color,'stroke-width':style.width,'stroke-dasharray':style.dash,fill:'none'}));
      item.appendChild(sample); item.appendChild(T.el('span',null,style.label)); legend.appendChild(item);
    });
    host.appendChild(legend);
    host.appendChild(T.el('p','panel-note',
      'Arrowheads mark direction of borrowing, reception, or edition succession. Shared wording and common ancestry have no arrow. ' +
      'Each route lists its evidence qualification: sourced, attributed, disputed, or unresolved. Within-group references describe relationships inside one named group.'));
    panels.forEach(function (panel) {
      const section = T.el('section','network-component');
      section.appendChild(T.el('h4',null,'Network ' + panel.number + ' · ' + panel.nodes.length + ' connected groups · ' + panel.relations.length + ' relationships'));
      const viewport = T.el('div','network-viewport');
      viewport.setAttribute('tabindex','0');
      viewport.setAttribute('aria-label','Connected traditions map; scroll horizontally on a narrow screen. Full route references follow the diagram.');
      const drawing = svg('svg',{viewBox:'0 0 '+panel.width+' '+panel.height,'class':'tradition-network',role:'group','aria-label':'Connected traditions; positions do not represent dates'});
      const defs = svg('defs',{});
      ['borrowing','reception','edition-succession'].forEach(function (kind) {
        const marker = svg('marker',{id:'network-arrow-'+panel.number+'-'+kind,viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:6,markerHeight:6,orient:'auto-start-reverse'});
        marker.appendChild(svg('path',{d:'M 0 0 L 10 5 L 0 10 z',fill:M.networkStyle(kind).color})); defs.appendChild(marker);
      });
      drawing.appendChild(defs);
      panel.nodes.forEach(function (node) { if (node.leader) drawing.appendChild(svg('path',{d:node.leader,stroke:'#a6a19a','stroke-width':2,fill:'none'})); });
      const focusRelation = function (number,event) {
        event.preventDefault();
        const key = 'research-R'+String(number).padStart(2,'0');
        let target = document.getElementById(key);
        if (!target) {
          const relation = M.overviewModel(data).relations.find(function (r) { return r.number === number; });
          if (relation) {
            target = relationDiagram(relation,data,true);
            document.getElementById('overview-connections').appendChild(target);
          }
        }
        if (target) { target.setAttribute('tabindex','-1'); target.scrollIntoView({block:'start'}); target.focus({preventScroll:true}); }
      };
      panel.edges.forEach(function (edge) {
        const style = M.networkStyle(edge.kind), link = svg('a',{'href':'#research-R'+String(edge.numbers[0]).padStart(2,'0'),'aria-label':edge.label});
        const path = svg('path',{d:edge.path,stroke:style.color,'stroke-width':style.width,'stroke-dasharray':style.dash,fill:'none','data-relationships':edge.ids.join(' ')});
        if (edge.directed) path.setAttribute('marker-end','url(#network-arrow-'+panel.number+'-'+edge.kind+')');
        const title = svg('title',{}); title.textContent=edge.label; path.appendChild(title); link.appendChild(path);
        link.addEventListener('click',function (event) { focusRelation(edge.numbers[0],event); }); drawing.appendChild(link);
      });
      panel.nodes.forEach(function (node) {
        const link = svg('a',{href:historyURL('catalogue',null,catalogueHash('group:'+node.id,'','')),'aria-label':node.label+'; '+node.caption});
        link.appendChild(svg('circle',{cx:node.x,cy:node.y,r:13,fill:'#fffdf8',stroke:'#34302c','stroke-width':4}));
        node.labelLines.forEach(function (line,i) {
          const text = svg('text',{x:node.labelX,y:node.labelY+i*31,'text-anchor':node.anchor,'font-size':26,'font-weight':600,'class':'network-node-label'});
          text.textContent=line; link.appendChild(text);
        });
        const caption = svg('text',{x:node.labelX,y:node.labelY+node.labelLines.length*31,'text-anchor':node.anchor,'font-size':20,'class':'network-node-label'});
        caption.textContent=node.caption; link.appendChild(caption);
        drawing.appendChild(link);
      });
      viewport.appendChild(drawing); section.appendChild(viewport);
      // Readable narrow-screen stacked fallback below 48rem (replaces sideways-scrolled 1000px SVG)
      const fallback = T.el('div', 'overview-network-fallback');
      fallback.setAttribute('aria-label', 'Connected traditions list for narrow screens');
      const nodeById = new Map(panel.nodes.map(function (n) { return [n.id, n]; }));
      panel.nodes.forEach(function (node) {
        const grp = T.el('article', 'overview-fallback-group');
        const head = T.el('div', 'overview-fallback-head');
        const gLink = T.el('a', 'overview-fallback-title', node.label);
        gLink.href = historyURL('catalogue', null, catalogueHash('group:' + node.id, '', ''));
        head.appendChild(gLink);
        head.appendChild(T.el('span', 'overview-fallback-caption', node.caption));
        grp.appendChild(head);
        const relEdges = panel.edges.filter(function (edge) { return edge.from === node.id || edge.to === node.id; });
        if (relEdges.length || node.within.length) {
          const rList = T.el('ul', 'overview-fallback-routes');
          relEdges.forEach(function (edge) {
            const style = M.networkStyle(edge.kind);
            const li = T.el('li', null);
            if (li.style) li.style.setProperty('--fallback-color', style.color);
            const otherId = edge.from === node.id ? edge.to : edge.from;
            const other = nodeById.get(otherId);
            const arrow = !edge.directed ? '↔' : (edge.from === node.id ? '→' : '←');
            const rLink = T.el('a', null, arrow + ' ' + (other ? other.label : otherId) + ' · ' + edge.label);
            rLink.href = '#research-R' + String(edge.numbers[0]).padStart(2, '0');
            rLink.addEventListener('click', function (event) { focusRelation(edge.numbers[0], event); });
            li.appendChild(rLink);
            rList.appendChild(li);
          });
          if (node.within.length) {
            const li = T.el('li', null, 'Within group: ');
            node.within.forEach(function (number, idx) {
              if (idx) li.appendChild(T.el('span', null, ', '));
              const wLink = T.el('a', null, 'R' + String(number).padStart(2, '0'));
              wLink.href = '#research-R' + String(number).padStart(2, '0');
              wLink.addEventListener('click', function (event) { focusRelation(number, event); });
              li.appendChild(wLink);
            });
            rList.appendChild(li);
          }
          grp.appendChild(rList);
        }
        fallback.appendChild(grp);
      });
      section.appendChild(fallback);
      const references = T.el('details','network-references');
      references.appendChild(T.el('summary',null,'Route references and evidence qualifications ('+panel.edges.length+' routes)'));
      const list = T.el('ul');
      panel.edges.forEach(function (edge) {
        const item = T.el('li'), link = T.el('a',null,edge.label);
        link.href='#research-R'+String(edge.numbers[0]).padStart(2,'0');
        link.addEventListener('click',function (event) { focusRelation(edge.numbers[0],event); }); item.appendChild(link); list.appendChild(item);
      });
      panel.nodes.filter(function (node) { return node.within.length; }).forEach(function (node) {
        const item = T.el('li',null,node.label+' · within group: ');
        node.within.forEach(function (number) {
          const link = T.el('a',null,' R'+String(number).padStart(2,'0'));
          link.href='#research-R'+String(number).padStart(2,'0');
          link.addEventListener('click',function (event) { focusRelation(number,event); }); item.appendChild(link);
        }); list.appendChild(item);
      });
      references.appendChild(list); section.appendChild(references); host.appendChild(section);
    });
    if (selectedFamily) host.appendChild(T.el('p','panel-note','The network retains the full context. The evidence diagrams below follow your selected group.'));
  }

  function renderOverview(data, selectedFamily) {
    const host = document.getElementById('history-overview');
    if (!host) return;
    host.hidden = !overviewMode;
    if (!overviewMode) return;
    const model = M.overviewModel(data);
    renderNetwork(data,selectedFamily);
    const connections = document.getElementById('overview-connections');
    T.clear(connections);
    const matches = function (endpoint) {
      return !selectedFamily || 'group:' + endpoint.groupId === selectedFamily || endpoint.record.family === selectedFamily;
    };
    const relations = model.relations.filter(function (r) { return matches(r.from) || matches(r.to); });
    if (!relations.length) connections.appendChild(T.el('p', 'panel-note',
      'Cross-tradition relationships have not yet been investigated or established in this projection.'));
    relations.forEach(function (relation) { connections.appendChild(relationDiagram(relation,data,true)); });
    const groups = document.getElementById('overview-groups');
    T.clear(groups);
    model.groups.filter(function (group) {
      return !selectedFamily || 'group:' + group.id === selectedFamily || group.entries.some(function (r) { return r.family === selectedFamily; });
    }).forEach(function (group) {
      const item = T.el('li', 'overview-group');
      const link = T.el('a', 'overview-group-title', group.label);
      link.href = historyURL('catalogue', null, catalogueHash('group:' + group.id, '', ''));
      item.appendChild(link);
      const linked = model.relations.filter(function (r) { return r.from.groupId === group.id || r.to.groupId === group.id; });
      item.appendChild(T.el('p', 'panel-note', group.entries.length + ' catalogue records' +
        (group.entities.length ? ' · ' + group.entities.length + ' undated textual-tradition references' : '')));
      const dated = group.entries.filter(function (row) { return row.chronology; });
      if (dated.length) item.appendChild(T.el('p', 'panel-note', 'Recorded date bounds: ' +
        Math.min.apply(null,dated.map(function (r) { return r.chronology.start; })) + '–' +
        Math.max.apply(null,dated.map(function (r) { return r.chronology.end; })) +
        '; ' + (group.entries.length-dated.length) + ' undated or unresolved. Coverage dates, not a historical lifespan.'));
      else item.appendChild(T.el('p', 'panel-note', 'No catalogue dates are positioned in this group.'));
      const accepted = group.entries.filter(function (r) { return r.act_ref; }).length;
      item.appendChild(T.el('p', 'panel-note', accepted + ' linked to historical stations · ' +
        (group.entries.length-accepted) + ' research records without an accepted station link'));
      ['acquisition_status','text_status'].forEach(function (key) {
        const statuses = new Map();
        group.entries.forEach(function (row) { const value = row[key] || 'not recorded'; statuses.set(value,(statuses.get(value)||0)+1); });
        item.appendChild(T.el('p', 'panel-note', (key === 'text_status' ? 'Text: ' : 'Acquisition: ') +
          Array.from(statuses.entries()).map(function (pair) { return pair[1] + ' ' + pair[0]; }).join('; ')));
      });
      item.appendChild(T.el('p', 'panel-note', linked.length
        ? 'Connections: ' + linked.map(function (r) { return 'R' + String(r.number).padStart(2,'0'); }).join(', ')
        : 'Connections not yet investigated or established here.'));
      if (group.note) item.appendChild(T.el('p', 'panel-note', group.note));
      groups.appendChild(item);
    });
  }

  function comparisonValid(payload, declared) {
    if (!payload || payload.schema !== 'triptych-eucharistic-witness-comparison/v1' ||
        payload.id !== declared.id || (declared.kind && payload.kind !== declared.kind) || !['same-prayer-witness-comparison','parallel-liturgical-unit-comparison'].includes(payload.kind) ||
        (payload.kind === 'parallel-liturgical-unit-comparison' && payload.identity_claim !== 'parallel-function-not-same-composition') ||
        payload.membership_status !== 'established' || payload.historical_ancestry_claimed !== false ||
        payload.historical_act_claimed !== false || payload.introduction_date_inferred !== false ||
        typeof payload.basis !== 'string' || !payload.basis.trim() ||
        typeof payload.apparatus_caveat !== 'string' || !payload.apparatus_caveat.trim() ||
        typeof payload.unified_diff !== 'string' || !Array.isArray(payload.sources) ||
        !Array.isArray(payload.limitations) || !payload.limitations.every(function (text) { return typeof text === 'string'; })) return false;
    return ['left', 'right'].every(function (name) {
      const side = payload[name];
      const selection = declared[name];
      return side && selection && side.text_set === selection.text_set &&
        typeof side.title === 'string' && typeof side.joined_source_text === 'string' &&
        side.join_rule === 'insert-one-space-between-exact-source-bodies' &&
        Array.isArray(side.members) && side.members.length > 0 && Array.isArray(selection.unit_ids) &&
        side.members.length === selection.unit_ids.length && side.members.every(function (member, index) {
          return member && member.unit_id === selection.unit_ids[index] &&
            typeof member.source_text === 'string' && typeof member.source_id === 'string' &&
            typeof member.text_edition_id === 'string' &&
            typeof member.language === 'string' && member.publication && member.publication.status === 'permitted';
        });
    });
  }

  const DEFAULT_GIT_REPO = 'https://github.com/spincyc/acta-missalis';
  const SYRIAC_RUN_RE = /([\u0700-\u074F][\u0700-\u074F\u0300-\u036F\s]*[\u0700-\u074F]|[\u0700-\u074F])/g;

  function appendBidiText(parent, value) {
    const text = String(value || '');
    if (!/[\u0700-\u074F]/.test(text)) {
      parent.textContent = text;
      return parent;
    }
    const parts = text.split(SYRIAC_RUN_RE);
    parts.forEach(function (part) {
      if (!part) return;
      if (/[\u0700-\u074F]/.test(part)) {
        const span = T.el('span', 'inline-script-syr', part);
        span.setAttribute('lang', 'syr');
        span.setAttribute('dir', 'rtl');
        parent.appendChild(span);
      } else {
        parent.appendChild(T.el('span', null, part));
      }
    });
    return parent;
  }

  function bidiEl(tag, className, value) {
    const text = String(value === undefined || value === null ? '' : value);
    if (!/[\u0700-\u074F]/.test(text)) return T.el(tag, className, text);
    const node = T.el(tag, className);
    appendBidiText(node, text);
    return node;
  }

  function resolveGitRepo(meta) {
    let rawUrl = '';
    if (typeof meta === 'string') rawUrl = meta;
    else if (meta && typeof meta === 'object') {
      rawUrl = meta.web_url || meta.html_url || meta.url || meta.remote_url || '';
    }
    const safe = catalogueURL(rawUrl ? rawUrl.replace(/\.git\/?$/i, '').replace(/\/+$/, '') : '');
    const baseUrl = safe || DEFAULT_GIT_REPO;
    const obj = (meta && typeof meta === 'object') ? meta : {};
    return {
      slug: typeof obj.slug === 'string' && obj.slug ? obj.slug : 'spincyc/acta-missalis',
      baseUrl: baseUrl,
      defaultBranch: typeof obj.default_branch === 'string' && obj.default_branch ? obj.default_branch : 'main',
      actBranches: (obj.act_branches && typeof obj.act_branches === 'object') ? obj.act_branches : {},
      versionBranches: (obj.version_branches && typeof obj.version_branches === 'object') ? obj.version_branches : {},
      lineageBranches: (obj.lineage_branches && typeof obj.lineage_branches === 'object') ? obj.lineage_branches : {},
      reconstructionBranches: (obj.reconstruction_branches && typeof obj.reconstruction_branches === 'object') ? obj.reconstruction_branches : {},
      stageVersions: (obj.stage_versions && typeof obj.stage_versions === 'object') ? obj.stage_versions : {},
      stageComparisons: (obj.stage_comparisons && typeof obj.stage_comparisons === 'object') ? obj.stage_comparisons : {},
      branches: (obj.branches && typeof obj.branches === 'object') ? obj.branches : null
    };
  }

  function encodeGitRef(ref) {
    return String(ref || '').split('/').map(encodeURIComponent).join('/');
  }

  function gitTreeURL(repo, ref) {
    return repo.baseUrl + '/tree/' + encodeGitRef(ref);
  }

  function findVersionMeta(repo, branchRef, fallbackSlug) {
    if (!repo || !repo.versionBranches) return null;
    if (typeof branchRef === 'string' && branchRef.startsWith('version/')) {
      const vid = branchRef.slice('version/'.length);
      if (repo.versionBranches[vid]) return { id: vid, meta: repo.versionBranches[vid] };
    }
    if (typeof fallbackSlug === 'string' && repo.versionBranches[fallbackSlug]) {
      return { id: fallbackSlug, meta: repo.versionBranches[fallbackSlug] };
    }
    if (typeof branchRef === 'string') {
      const keys = Object.keys(repo.versionBranches);
      for (let i = 0; i < keys.length; i += 1) {
        const entry = repo.versionBranches[keys[i]];
        if (entry && entry.branch === branchRef) return { id: keys[i], meta: entry };
      }
    }
    return null;
  }

  function lineagesForVersion(repo, versionId) {
    const hits = [];
    if (!repo || !repo.lineageBranches || !versionId) return hits;
    Object.keys(repo.lineageBranches).forEach(function (chainId) {
      const lin = repo.lineageBranches[chainId];
      if (lin && Array.isArray(lin.versions) && lin.versions.indexOf(versionId) !== -1) {
        hits.push({ id: chainId, meta: lin });
      }
    });
    return hits;
  }

  function formatUnitHeading(member, orderNum) {
    const num = String(orderNum).padStart(2, '0');
    let raw = '';
    if (Array.isArray(member.native_path) && member.native_path.length) {
      raw = member.native_path[member.native_path.length - 1];
    } else if (typeof member.element_key === 'string' && member.element_key) {
      raw = member.element_key;
    } else {
      const parts = String(member.unit_id || '').split(/[./]/).filter(Boolean);
      raw = parts[parts.length - 1] || member.unit_id || 'Unit';
    }
    const cleaned = String(raw).replace(/[-_]+/g, ' ').trim();
    const titled = cleaned ? cleaned.charAt(0).toUpperCase() + cleaned.slice(1) : 'Unit';
    const kind = member.kind ? ' (' + String(member.kind).replace(/-/g, ' ') + ')' : '';
    return num + ' · ' + titled + kind;
  }

  /** The build's own pairing and word runs (scripts/_mass_parts.py): Git's answer under
      the project's one comparison form. Without them nothing is marked, and that is said. */
  function comparedUnits(payload) {
    const words = payload.words, left = payload.left.members, right = payload.right.members;
    if (!words || typeof words.form !== 'string' || !Array.isArray(words.units)) return null;
    const covers = function (name, members) {
      const seen = words.units.flatMap(function (unit) { return unit[name]; });
      return seen.length === members.length && members.every(function (_, index) { return seen.indexOf(index) >= 0; });
    };
    if (!covers('left', left) || !covers('right', right) || !words.units.every(function (unit) { return Array.isArray(unit.runs) && Number.isInteger(unit.words) && Number.isInteger(unit.rules); })) return null;
    return words.units.map(function (unit, index) {
      const first = unit.left.length ? left[unit.left[0]] : right[unit.right[0]];
      const several = unit.left.length > 1 || unit.right.length > 1;
      return {
        title: formatUnitHeading(first, index + 1) + (several ? ' (' + unit.left.length + ' and ' + unit.right.length + ' source units)' : ''),
        status: unit.left.length && unit.right.length ? 'matched' : unit.left.length ? 'left-only' : 'right-only',
        runs: unit.runs, words: unit.words, rules: unit.rules, language: first.language || ''
      };
    });
  }

  function copyCommandButton(cmdText) {
    const btn = T.el('button', 'diff-copy-btn', 'Copy git diff');
    btn.type = 'button';
    btn.addEventListener('click', function () {
      const markCopied = function () {
        btn.textContent = 'Copied ✓';
        if (typeof setTimeout === 'function') {
          setTimeout(function () { btn.textContent = 'Copy git diff'; }, 2000);
        }
      };
      if (typeof navigator !== 'undefined' && navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
        navigator.clipboard.writeText(cmdText).then(markCopied, function () {
          btn.textContent = 'Select command above';
        });
      } else {
        btn.textContent = 'Select command above';
      }
    });
    return btn;
  }

  const RTL_LANGS = ['ar', 'arc', 'he', 'syc', 'syr'];
  function isRtlLang(language) {
    return RTL_LANGS.indexOf(String(language || '').toLowerCase().split('-')[0]) !== -1;
  }
  let comparisonInstanceSeq = 0;

  function renderComparison(host, payload, declared, gitRepoMeta, kept) {
    if (!comparisonValid(payload, declared)) throw new Error('The witness comparison is malformed or does not match its declared source members.');
    T.clear(host);
    host.appendChild(T.el('p', 'comparison-identity', payload.kind === 'parallel-liturgical-unit-comparison'
      ? 'Parallel liturgical function; different compositions. This is not a same-prayer revision comparison.'
      : 'Witnesses of the same prayer; differences do not establish an act of revision.'));
    host.appendChild(bidiEl('p', 'comparison-basis', payload.basis));
    host.appendChild(bidiEl('p', 'detail-weak comparison-caveat', payload.apparatus_caveat));

    const compIdPrefix = 'comparison-' + payload.id + '-' + (++comparisonInstanceSeq);
    const allLangs = [];
    ['left', 'right'].forEach(function (name) {
      payload[name].members.forEach(function (member) {
        if (allLangs.indexOf(member.language) === -1) allLangs.push(member.language);
      });
    });

    // Four-mode studio bar at the top of every opened comparison
    const studioWrap = T.el('div', 'comparison-studio-wrap');
    const modeBar = T.el('div', 'diff-mode-bar');
    modeBar.setAttribute('role', 'tablist');
    modeBar.setAttribute('aria-label', 'Comparison display mode');

    const panelVisual = T.el('div', 'diff-mode-panel');
    panelVisual.setAttribute('role', 'tabpanel');
    panelVisual.appendChild(renderVisualDiff(payload, allLangs, gitRepoMeta, kept));

    // Side-by-side parallel witness columns wrapped in a CSS container query box
    const panelParallel = T.el('div', 'diff-mode-panel comparison-pair-wrap');
    panelParallel.setAttribute('role', 'tabpanel');
    panelParallel.hidden = true;
    const pair = T.el('div', 'comparison-pair');
    ['left', 'right'].forEach(function (name) {
      const side = payload[name];
      const column = T.el('section', 'comparison-witness');
      const heading = T.el('h4', null, (name === 'left' ? 'Left witness: ' : 'Right witness: ') + side.title);
      heading.id = compIdPrefix + '-' + name;
      column.setAttribute('aria-labelledby', heading.id);
      column.appendChild(heading);
      column.appendChild(T.el('p', 'panel-note', 'Printed edition / target date: ' + catalogueText(side.target_date) +
        '. Represented witness date: ' + catalogueText(side.witness_date) + '.'));
      const text = T.el('p', 'held-text comparison-text', side.joined_source_text);
      const languages = Array.from(new Set(side.members.map(function (member) { return member.language; })));
      if (languages.length === 1) {
        text.lang = languages[0];
        if (isRtlLang(languages[0])) text.setAttribute('dir', 'rtl');
      }
      column.appendChild(text);
      column.appendChild(T.el('p', 'panel-note', side.members.length === 1
        ? 'One source unit; exact stored wording.'
        : side.members.length + ' source units in their declared order, joined with one space. Source wording is unchanged.'));
      pair.appendChild(column);
    });
    panelParallel.appendChild(pair);

    // Unified diff panel (syntax-highlighted lines + exact raw unified diff <pre>)
    const panelUnified = T.el('div', 'diff-mode-panel comparison-diff');
    panelUnified.setAttribute('role', 'tabpanel');
    panelUnified.hidden = true;
    panelUnified.appendChild(T.el('p', 'panel-note',
      'Minus marks the left witness; plus marks the right. Lines follow the generator’s mechanical clause breaks. ' +
      'These marks compare wording, spelling, and punctuation; they do not establish historical additions or deletions.'));
    const rawLines = (payload.unified_diff || '').split('\n');
    const bodyLines = rawLines.filter(function (line, index) {
      if (index === rawLines.length - 1 && line === '') return false;
      return !line.startsWith('--- ') && !line.startsWith('+++ ');
    });
    if (bodyLines.length) {
      const uList = T.el('ol', 'diff-lines');
      if (allLangs.length === 1) {
        uList.setAttribute('lang', allLangs[0]);
        if (isRtlLang(allLangs[0])) uList.setAttribute('dir', 'rtl');
      }
      bodyLines.forEach(function (line) {
        const kind = line.startsWith('@@') ? 'hunk' : line.startsWith('-') ? 'del' : line.startsWith('+') ? 'add' : 'ctx';
        const sign = kind === 'hunk' ? '§' : kind === 'del' ? '−' : kind === 'add' ? '+' : ' ';
        const item = T.el('li', 'diff-line diff-line-' + kind);
        item.appendChild(T.el('span', 'diff-line-sign', sign));
        item.appendChild(T.el('span', null, kind === 'hunk' ? line : (line.slice(1) || line)));
        uList.appendChild(item);
      });
      panelUnified.appendChild(uList);
    }
    const rawFold = T.el('details', 'catalogue-original');
    rawFold.appendChild(T.el('summary', null, 'Raw unified text diff'));
    rawFold.appendChild(T.el('pre', null, payload.unified_diff || 'The serialized texts are identical.'));
    panelUnified.appendChild(rawFold);

    // Provenance & JSON panel
    const panelProvenance = T.el('div', 'diff-mode-panel');
    panelProvenance.setAttribute('role', 'tabpanel');
    panelProvenance.hidden = true;
    ['left', 'right'].forEach(function (name) {
      const side = payload[name];
      const provBlock = T.el('section', 'diff-prov-block');
      provBlock.appendChild(T.el('h4', null, (name === 'left' ? 'Left witness units: ' : 'Right witness units: ') + side.title));
      const members = T.el('ol', 'comparison-members');
      side.members.forEach(function (member) {
        const item = T.el('li', null);
        item.appendChild(T.el('p', 'panel-note', 'Source: ' + member.source_id +
          ' · Edition: ' + member.text_edition_id + ' · Artifact: ' + catalogueText(member.source_artifact_id ||
            (member.provenance && member.provenance.artifact_provenance_source_id))));
        if (member.printed_page) item.appendChild(T.el('p', 'panel-note', 'Printed page: ' + member.printed_page));
        item.appendChild(T.el('p', 'panel-note', 'Transcription: ' + catalogueText(member.provenance && member.provenance.status) +
          ' · Publication basis: ' + catalogueText(member.publication.basis)));
        const evidence = T.el('details', 'catalogue-original');
        evidence.appendChild(T.el('summary', null, 'Unit identity, wording, and provenance'));
        evidence.appendChild(T.el('pre', null, JSON.stringify(member, null, 2)));
        item.appendChild(evidence);
        members.appendChild(item);
      });
      provBlock.appendChild(members);
      panelProvenance.appendChild(provBlock);
    });
    payload.limitations.forEach(function (limit) { panelProvenance.appendChild(bidiEl('p', 'panel-note', limit)); });
    const sources = T.el('details', 'catalogue-original');
    sources.appendChild(T.el('summary', null, 'Source records and access'));
    payload.sources.forEach(function (source) {
      if (!source || typeof source !== 'object') return;
      if (source.source_url) {
        const item = T.el('p', null);
        item.appendChild(catalogueLink(source.source_url, source.title || source.id));
        sources.appendChild(item);
      }
    });
    sources.appendChild(T.el('pre', null, JSON.stringify(payload.sources, null, 2)));
    panelProvenance.appendChild(sources);

    const tabs = [
      { id: 'visual', label: 'Unit-by-unit visual diff', panel: panelVisual },
      { id: 'parallel', label: 'Side-by-side parallel', panel: panelParallel },
      { id: 'unified', label: 'Unified diff', panel: panelUnified },
      { id: 'provenance', label: 'Provenance & JSON', panel: panelProvenance }
    ];
    const tabButtons = [];
    const openTab = function (chosen) {
      tabs.forEach(function (t, j) {
        t.panel.hidden = j !== chosen;
        tabButtons[j].setAttribute('aria-selected', j === chosen ? 'true' : 'false');
        tabButtons[j].tabIndex = j === chosen ? 0 : -1;
      });
    };
    tabs.forEach(function (tab, idx) {
      const btn = T.el('button', 'diff-mode-tab', tab.label);
      btn.type = 'button';
      btn.setAttribute('role', 'tab');
      btn.setAttribute('aria-selected', idx === 0 ? 'true' : 'false');
      btn.id = compIdPrefix + '-tab-' + tab.id;
      tab.panel.id = compIdPrefix + '-panel-' + tab.id;
      tab.panel.setAttribute('aria-labelledby', btn.id);
      btn.setAttribute('aria-controls', tab.panel.id);
      btn.tabIndex = idx === 0 ? 0 : -1;
      btn.addEventListener('click', function () { openTab(idx); if (kept) kept.set({ show: idx ? tab.id : '' }); });
      btn.addEventListener('keydown', function (event) {
        const to = { ArrowRight: idx + 1, ArrowLeft: idx - 1, Home: 0, End: tabs.length - 1 }[event.key];
        if (to === undefined) return;
        event.preventDefault();
        const at = (to + tabs.length) % tabs.length;
        openTab(at);
        tabButtons[at].focus();
        if (kept) kept.set({ show: at ? tabs[at].id : '' });
      });
      tabButtons.push(btn);
      modeBar.appendChild(btn);
    });
    studioWrap.appendChild(modeBar);
    studioWrap.appendChild(panelVisual);
    studioWrap.appendChild(panelParallel);
    studioWrap.appendChild(panelUnified);
    studioWrap.appendChild(panelProvenance);
    host.appendChild(studioWrap);
    const asked = kept ? tabs.findIndex(function (tab) { return tab.id === kept.choice.show; }) : 0;
    if (asked > 0) openTab(asked);
  }

  function renderVisualDiff(payload, languages, gitRepoMeta, kept) {
    const studio = T.el('section', 'diff-studio');
    const head = T.el('div', 'diff-studio-head');
    head.appendChild(T.el('p', 'diff-studio-title', 'Visual word-by-word witness diff'));
    const stats = T.el('p', 'diff-studio-stats');
    const units = comparedUnits(payload);
    const size = function (text) { return text ? text.split(' ').length : 0; };
    head.appendChild(stats);
    studio.appendChild(head);
    if (!units) {
      stats.appendChild(T.el('span', null, 'The differences are not marked in this data. Both texts are given in full in the next two views.'));
    } else {
      // A run is [class, left, right]: = the same, s spelling or punctuation, w other words,
      // d a direction to the priest; =d and sd are the first two inside a direction.
      let wording = 0, spelling = 0, rules = 0, changed = 0;
      const results = units.map(function (unit) {
        // The counts are the build's: one printed word can stand for two compared ones.
        const sum = { w: unit.words, s: 0, d: unit.rules };
        unit.runs.forEach(function (run) { if (run[0].charAt(0) === 's') sum.s += Math.max(size(run[1]), size(run[2])); });
        wording += sum.w; spelling += sum.s; rules += sum.d;
        const same = unit.status === 'matched' && !sum.w && !sum.d;
        if (!same) changed += 1;
        return { unit: unit, sum: sum, same: same };
      });
      const said = function (count, one, many) { return count + ' ' + (count === 1 ? one : many); };
      stats.appendChild(T.el('span', wording ? 'diff-stat-mod' : null, wording ? said(wording, 'word differs', 'words differ') : 'The same words'));
      if (rules) stats.appendChild(T.el('span', null, rules + ' in directions to the priest'));
      if (spelling) stats.appendChild(T.el('span', 'diff-stat-ortho', spelling + ' in spelling or punctuation only'));

      const toolbar = T.el('div', 'diff-studio-controls');
      const keyRow = T.el('div', 'diff-witness-key');
      keyRow.appendChild(T.el('span', 'diff-key-left', '− ' + payload.left.title));
      keyRow.appendChild(T.el('span', 'diff-key-right', '+ ' + payload.right.title));
      toolbar.appendChild(keyRow);
      const toggles = T.el('div', 'diff-toggle-group');
      const toggle = function (label, name, act) {
        const button = T.el('button', 'diff-filter-btn', label);
        let on = false;
        button.type = 'button';
        button.setAttribute('aria-pressed', 'false');
        const turn = function () { on = !on; button.setAttribute('aria-pressed', on ? 'true' : 'false'); act(on); };
        button.addEventListener('click', function () { turn(); if (kept) kept.set({ [name]: on ? '1' : '' }); });
        toggles.appendChild(button);
        if (kept && kept.choice[name]) asked.push(turn);
      };
      const cards = [], asked = [];  // what the link asks for is applied once the prayers are drawn
      if (spelling) toggle('Show spelling and punctuation', 'spell', function (on) { studio.className = on ? 'diff-studio diff-show-spelling' : 'diff-studio'; });
      if (results.length > 3 && changed < results.length) {
        toggle('Changed prayers only (' + changed + ' of ' + results.length + ')', 'changed', function (on) {
          cards.forEach(function (entry) { entry.card.hidden = on && entry.same; });
        });
      }
      toolbar.appendChild(toggles);
      studio.appendChild(toolbar);

      const list = T.el('div', 'diff-unit-list');
      results.forEach(function (res) {
        const card = T.el('article', 'diff-unit-card' + (res.same ? ' diff-unit-identical' : ''));
        const top = T.el('div', 'diff-unit-head');
        top.appendChild(T.el('h5', 'diff-unit-title', res.unit.title));
        top.appendChild(res.unit.status === 'left-only' ? T.el('span', 'diff-unit-badge diff-unit-badge-del', 'Only in the first')
          : res.unit.status === 'right-only' ? T.el('span', 'diff-unit-badge diff-unit-badge-add', 'Only in the second')
          : res.same ? T.el('span', 'diff-unit-badge diff-unit-badge-eq', 'The same words')
          : T.el('span', 'diff-unit-badge diff-unit-badge-mod', res.sum.w ? said(res.sum.w, 'word differs', 'words differ') : 'Only the directions differ'));
        card.appendChild(top);
        const language = res.unit.language || (languages && languages.length === 1 ? languages[0] : '');
        const flow = T.el('div', 'diff-word-flow');
        if (language) {
          flow.setAttribute('lang', language);
          if (isRtlLang(language)) flow.setAttribute('dir', 'rtl');
        }
        res.unit.runs.forEach(function (run, index) {
          const kind = run[0], extra = (kind.charAt(0) === 's' ? ' diff-word-ortho' : '') + (kind.slice(-1) === 'd' ? ' diff-word-direction' : '');
          if (index) flow.appendChild(T.el('span', null, ' '));
          if (kind.charAt(0) === '=') { flow.appendChild(T.el('span', 'diff-word-eq' + extra, run[2])); return; }
          if (run[1]) flow.appendChild(T.el('del', 'diff-word-del' + extra, run[1]));
          if (run[1] && run[2]) flow.appendChild(T.el('span', null, ' '));
          if (run[2]) flow.appendChild(T.el('ins', 'diff-word-add' + extra, run[2]));
        });
        card.appendChild(flow);
        cards.push({ card: card, same: res.same });
        list.appendChild(card);
      });
      studio.appendChild(list);
      asked.forEach(function (turn) { turn(); });
    }

    if (payload.left && payload.right && (payload.left.text_set || payload.right.text_set || (gitRepoMeta && gitRepoMeta.stage_comparisons && gitRepoMeta.stage_comparisons[payload.id]))) {
      const repo = resolveGitRepo(gitRepoMeta);
      const compMeta = (payload.id && repo.stageComparisons[payload.id]) || null;
      const leftTs = (compMeta && compMeta.left_text_set) || (payload.left && payload.left.text_set) || '';
      const rightTs = (compMeta && compMeta.right_text_set) || (payload.right && payload.right.text_set) || '';
      const bothNative = typeof payload.left.adapter === 'string' && payload.left.adapter.startsWith('native-book:') &&
        typeof payload.right.adapter === 'string' && payload.right.adapter.startsWith('native-book:');
      const fallbackPrefix = bothNative ? 'version/' : 'reconstruction/';
      const leftRef = (compMeta && compMeta.left_branch) ||
        (repo.reconstructionBranches[leftTs]) ||
        (repo.branches && repo.branches[leftTs]) ||
        (leftTs ? fallbackPrefix + leftTs : '');
      const rightRef = (compMeta && compMeta.right_branch) ||
        (repo.reconstructionBranches[rightTs]) ||
        (repo.branches && repo.branches[rightTs]) ||
        (rightTs ? fallbackPrefix + rightTs : '');
      const gitCmd = (compMeta && compMeta.git_diff_command) ||
        (leftRef && rightRef ? 'git diff --word-diff=color ' + leftRef + ' ' + rightRef + ' -- ' + (bothNative ? 'text/native/' : 'text/') : '');
      const verifiedCompareUrl = (compMeta && compMeta.shares_verified_ancestry && compMeta.compare_url)
        ? catalogueURL(compMeta.compare_url)
        : '';

      const leftVer = findVersionMeta(repo, leftRef, leftTs);
      const rightVer = findVersionMeta(repo, rightRef, rightTs);
      const leftUrl = (leftVer && catalogueURL(leftVer.meta.browse_url || leftVer.meta.branch_url)) || (leftRef ? gitTreeURL(repo, leftRef) : '');
      const rightUrl = (rightVer && catalogueURL(rightVer.meta.browse_url || rightVer.meta.branch_url)) || (rightRef ? gitTreeURL(repo, rightRef) : '');

      if (gitCmd || verifiedCompareUrl || leftUrl || rightUrl) {
        const gitBar = T.el('div', 'diff-git-bar');
        if (gitCmd) {
          const cmdRow = T.el('div', 'diff-git-cmd');
          cmdRow.appendChild(T.el('span', null, 'Reproduce in ' + repo.slug + ': '));
          cmdRow.appendChild(T.el('code', null, gitCmd));
          cmdRow.appendChild(copyCommandButton(gitCmd));
          gitBar.appendChild(cmdRow);
        }
        const linkRow = T.el('div', 'diff-git-links');
        if (verifiedCompareUrl) {
          const compareLink = catalogueLink(verifiedCompareUrl, 'View GitHub diff ↗');
          compareLink.className = 'diff-git-link diff-git-link-primary';
          linkRow.appendChild(compareLink);
        }
        if (leftUrl) {
          const leftLink = catalogueLink(leftUrl, 'Browse left text ↗');
          leftLink.className = 'diff-git-link';
          if (leftRef) leftLink.setAttribute('title', repo.slug + ' · ' + leftRef);
          linkRow.appendChild(leftLink);
        }
        if (rightUrl) {
          const rightLink = catalogueLink(rightUrl, 'Browse right text ↗');
          rightLink.className = 'diff-git-link';
          if (rightRef) rightLink.setAttribute('title', repo.slug + ' · ' + rightRef);
          linkRow.appendChild(rightLink);
        }
        if (linkRow.childNodes.length) gitBar.appendChild(linkRow);
        if (compMeta && compMeta.shares_verified_ancestry === false && !verifiedCompareUrl) {
          gitBar.appendChild(T.el('p', 'diff-git-note',
            'Independent root branches without a shared Git ancestor: compare locally with the git diff command above or browse each witness on GitHub.'));
        }
        studio.appendChild(gitBar);
      }
    }
    return studio;
  }

  function nativeTextBindings(stage) {
    const routed=function (row) {
      if (!row || typeof row.text_binding!=='string') return false;
      const id=row.text_binding.replace(/^native-book:/,'');
      return /^[a-z0-9][a-z0-9-]*$/.test(id) && row.text_binding==='native-book:'+id &&
        (row.text_projection_path==='native-texts/'+id+'.json' ||
         row.text_projection_path==='native-texts/'+id+'.json.gz') &&
        /^[0-9a-f]{64}$/.test(row.text_binding_sha256);
    };
    if (Object.hasOwn(stage,'text_bindings')) {
      if (Object.hasOwn(stage,'text_binding') || stage.text_coverage!=='partial' ||
          !Array.isArray(stage.text_bindings) || !stage.text_bindings.length ||
          new Set(stage.text_bindings).size!==stage.text_bindings.length ||
          !Array.isArray(stage.text_projections) || stage.text_projections.length!==stage.text_bindings.length ||
          !stage.text_projections.every(function (row,index) {
            return routed(row) && row.text_binding===stage.text_bindings[index] &&
              typeof row.title==='string' && row.title.trim().length>0;
          })) throw Error('invalid native text routing metadata');
      return stage.text_projections;
    }
    if (Object.hasOwn(stage,'text_projections') || (Object.hasOwn(stage,'text_binding') && !routed(stage)))
      throw Error('invalid native text routing metadata');
    return stage.text_binding ? [stage] : [];
  }

  function nativeTextValid(payload, stage, binding) {
    binding=binding || stage;
    const strings=function (items) { return Array.isArray(items) && items.every(function (s) { return typeof s==='string' && s.length>0; }); };
    const unique=function (items) { return strings(items) && new Set(items).size===items.length; };
    if (!payload || payload.schema!=='triptych-eucharistic-native-text/v1' ||
        payload.adapter_id!==binding.text_binding || payload.adapter_id!=='native-book:'+payload.id ||
        !/^[0-9a-f]{64}$/.test(binding.text_binding_sha256) || payload.binding_sha256!==binding.text_binding_sha256 ||
        (binding!==stage && payload.title!==binding.title) ||
        typeof payload.title!=='string' || !unique(payload.stage_ids) || !payload.stage_ids.includes(stage.id) ||
        !unique(payload.catalogue_witness_ids) || !payload.catalogue_witness_ids.length ||
        (payload.scope && payload.scope.whole_book_complete
          ? JSON.stringify(payload.catalogue_witness_ids.slice().sort())!==JSON.stringify(stage.witness_ids.slice().sort())
          : !payload.catalogue_witness_ids.every(function (wid) { return stage.witness_ids.includes(wid); })) ||
        !payload.scope || payload.scope.complete_declared_extent!==true ||
        !['constituent','whole-book'].includes(payload.scope.extent_kind) ||
        payload.scope.whole_book_complete!==(payload.scope.extent_kind==='whole-book') ||
        stage.text_coverage!==(payload.scope.whole_book_complete ? 'complete' : 'partial') ||
        typeof payload.scope.description!=='string' || !strings(payload.scope.omitted_book_divisions) ||
        (payload.scope.whole_book_complete ? payload.scope.omitted_book_divisions.length!==0 : payload.scope.omitted_book_divisions.length===0) ||
        !Array.isArray(payload.sources) || !unique(payload.sources.map(function (s) { return s && s.id; })) ||
        !Array.isArray(payload.witnesses) || !unique(payload.witnesses.map(function (w) { return w && w.id; })) ||
        !Array.isArray(payload.units) || !payload.units.length || !unique(payload.units.map(function (u) { return u && u.unit_id; })) ||
        !payload.counts || payload.counts.units!==payload.units.length || payload.scope.known_extent_units!==payload.units.length) return false;
    const sources=new Map(payload.sources.map(function (s) { return [s.id,s]; }));
    const witnesses=new Map(payload.witnesses.map(function (w) { return [w.id,w]; }));
    return payload.units.every(function (unit,index) {
      const artifact=sources.get(unit.source_artifact_id),edition=sources.get(unit.text_edition_id),witness=witnesses.get(unit.witness_id),passage=sources.get(unit.source_id);
      return unit.source_order===index+1 && typeof unit.text==='string' && unit.text.trim().length>0 &&
        typeof unit.kind==='string' && strings(unit.native_path) && typeof unit.source_locator==='string' &&
        /^[a-z]{2,3}(?:-[A-Za-z0-9]+)*$/.test(unit.language) &&
        unit.direction===(['ar','arc','he','syc','syr'].includes(unit.language.toLowerCase().split('-')[0]) ? 'rtl' : 'ltr') &&
        artifact && artifact.record_type==='artifact' && artifact.rights_status==='public-domain' &&
        artifact.edition_id===unit.text_edition_id &&
        artifact.rights_jurisdiction==='United States' && typeof artifact.rights_basis==='string' && artifact.rights_basis.length>0 &&
        edition && edition.record_type==='edition' && typeof edition.title==='string' &&
        witness && witness.edition_id===unit.text_edition_id && sources.has(witness.artifact_id) &&
        sources.get(witness.artifact_id).record_type==='artifact' &&
        passage && passage.record_type==='passage' && passage.edition_id===unit.text_edition_id && passage.artifact_id===unit.source_artifact_id &&
        unit.publication && unit.publication.status==='permitted' && unit.publication.basis==='public-domain' &&
        unit.publication.jurisdiction==='United States' && Array.isArray(unit.publication.surfaces) &&
        ['public-git','corpus-data'].every(function (surface) { return unit.publication.surfaces.includes(surface); });
    });
  }

  function nativeTextSourceLink(unit,sources,witnesses) {
    const edition=sources.get(unit.text_edition_id),passage=sources.get(unit.source_id),artifact=sources.get(unit.source_artifact_id);
    const label=edition.title+(edition.date ? ' ('+edition.date+')' : '');
    const identifier=function (value,prefix) {
      return typeof value==='string' && value===value.trim() && value.startsWith(prefix+'.') &&
        /^[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$/.test(value.slice(prefix.length+1));
    };
    // A source route names this exact literal controller, never an edition
    // inferred from its title or from the facsimile container's ID.
    if (!identifier(unit.text_edition_id,'edition') || !identifier(unit.source_id,'passage') ||
        !identifier(unit.source_artifact_id,'artifact') || edition.record_type!=='edition' ||
        !passage || passage.record_type!=='passage' || passage.edition_id!==unit.text_edition_id ||
        passage.artifact_id!==unit.source_artifact_id || !artifact || artifact.record_type!=='artifact' ||
        artifact.edition_id!==unit.text_edition_id)
      return T.el('span',null,label+' — link unavailable');
    const witness=witnesses.get(unit.witness_id),facsimile=witness && sources.get(witness.artifact_id);
    if (witness && witness.edition_id===unit.text_edition_id && facsimile && facsimile.record_type==='artifact' &&
        facsimile.edition_id===unit.text_edition_id && catalogueURL(facsimile.source_url))
      return catalogueLink(facsimile.source_url,label);
    const nativeLink=T.el('a',null,label+' — Source Library passage');
    nativeLink.href='../sources/#edition='+encodeURIComponent(unit.text_edition_id)+'&passage='+encodeURIComponent(unit.source_id);
    return nativeLink;
  }

  function renderNativeText(host,payload,stage,binding) {
    if (!nativeTextValid(payload,stage,binding)) throw Error('The source text is malformed or does not match this state’s accepted binding and extent.');
    T.clear(host);
    const sources=new Map(payload.sources.map(function (s) { return [s.id,s]; }));
    const witnesses=new Map(payload.witnesses.map(function (w) { return [w.id,w]; }));
    host.appendChild(T.el('h4',null,payload.title));
    host.appendChild(T.el('p','native-text-extent',
      'Given here in full, in '+payload.counts.units+(payload.counts.units===1 ? ' passage. ' : ' passages. ')+
      (payload.scope.whole_book_complete ? 'This is the whole book.' : 'This is only part of the book.')));
    host.appendChild(T.el('p','native-text-scope',payload.scope.description));
    if (payload.scope.omitted_book_divisions.length) {
      host.appendChild(T.el('p',null,'Parts of the book not given here:'));
      const exclusions=T.el('ul','native-text-exclusions');
      payload.scope.omitted_book_divisions.forEach(function (text) { exclusions.appendChild(T.el('li',null,text)); });
      host.appendChild(exclusions);
    }
    const unitParts = [];
    if (payload.units.length > 3) {
      const toc = T.el('div', 'native-text-toc');
      toc.setAttribute('role', 'navigation');
      toc.setAttribute('aria-label', 'Jump to liturgical unit');
      payload.units.forEach(function (unit, idx) {
        const leaf = (unit.native_path && unit.native_path[unit.native_path.length - 1]) || unit.kind;
        const shortLabel = unit.source_order + ' · ' + String(leaf).replace(/[-_]+/g, ' ');
        const pill = T.el('button', 'native-text-toc-pill', shortLabel);
        pill.type = 'button';
        pill.addEventListener('click', function () {
          const target = unitParts[idx];
          if (target && typeof target.scrollIntoView === 'function') {
            target.scrollIntoView({ block: 'start' });
          }
        });
        toc.appendChild(pill);
      });
      host.appendChild(toc);
    }
    payload.units.forEach(function (unit) {
      const part=T.el('section','native-text-unit');
      part.appendChild(T.el('h5',null,unit.source_order+' · '+unit.kind.replace(/-/g,' ')));
      const text=T.el('p','held-text native-text-body',unit.text);
      text.setAttribute('data-unit-id',unit.unit_id);
      text.setAttribute('lang',unit.language); text.setAttribute('dir',unit.direction);
      part.appendChild(text);
      const citation=T.el('p','panel-note native-text-source');
      citation.appendChild(nativeTextSourceLink(unit,sources,witnesses));
      citation.appendChild(T.el('span',null,' · '+unit.source_locator));
      part.appendChild(citation);
      unitParts.push(part);
      host.appendChild(part);
    });
    Array.from(new Set(payload.units.map(function (u) { return u.source_artifact_id; }))).forEach(function (id) {
      const source=sources.get(id);
      host.appendChild(T.el('p','panel-note native-text-rights','Public domain · United States. '+source.rights_basis));
      if (source.transformation) {
        const normalization=T.el('details','catalogue-original native-text-normalization');
        normalization.appendChild(T.el('summary',null,'Transcription and normalization'));
        normalization.appendChild(T.el('p',null,source.transformation)); host.appendChild(normalization);
      }
    });
  }

  // One search rule for every list on these pages. Accents, case and apostrophes are ignored, a
  // hyphen is a space, and a typed word must begin a word of the name: "Paris" is not "comparison".
  const FOLDED = { 'ł': 'l', 'ø': 'o', 'đ': 'd', 'ð': 'd', 'æ': 'ae', 'œ': 'oe', 'ß': 'ss', 'ı': 'i', 'þ': 'th' };
  function searchWords(value) {
    const plain = String(value === null || value === undefined ? '' : value).normalize('NFD')
      .replace(/\p{M}/gu, '').toLowerCase().replace(/[łøđðæœßıþ]/g, function (c) { return FOLDED[c]; })
      .replace(/['\u2018\u2019\u02bb\u02bc`]/g, '');
    const joined = plain.match(/[\p{L}\p{N}]+(?:-[\p{L}\p{N}]+)+/gu) || [];
    return (plain.match(/[\p{L}\p{N}]+/gu) || []).concat(joined.map(function (w) { return w.replace(/-/g, ''); }));
  }
  // 0 no match; 1 found in the description; 2 found in the name; 3 the name begins with it.
  function searchRank(query, name, description) {
    const terms = String(query || '').split(/\s+/).flatMap(function (part) {
      const words = searchWords(part);
      return part.indexOf('-') > 0 && words.length > 1 ? words.slice(0, -1) : words;
    });
    if (!terms.length) return 1;
    const own = searchWords(name), rest = own.concat(searchWords(description));
    const starts = function (words) {
      return terms.every(function (t) { return words.some(function (w) { return w.indexOf(t) === 0; }); });
    };
    if (starts(own)) return own[0].indexOf(terms[0]) === 0 ? 3 : 2;
    return starts(rest) ? 1 : 0;
  }

  // What is open among the comparisons, and how it is shown, belongs to the link too.
  // These keys are written beside the source filters and never replace them.
  const comparisonLink = {
    choice: {},
    read: function (hash) {
      comparisonLink.choice = { group: hash.get('group') || '', find: (hash.get('find') || '').slice(0, 120), compare: hash.get('compare') || '',
        show: hash.get('show') || '', spell: hash.get('spell') === '1' ? '1' : '', changed: hash.get('changed') === '1' ? '1' : '' };
    },
    set: function (change) {
      const choice = Object.assign(comparisonLink.choice, change || {}), hash = T.readHash();
      if (typeof T.replaceHash !== 'function') return;
      T.replaceHash(['family', 'q', 'record'].map(function (key) { return [key, hash.get(key)]; })
        .concat(['group', 'find', 'compare', 'show', 'spell', 'changed'].map(function (key) { return [key, choice[key]]; })));
    }
  };

  function catalogueComparisons(data) {
    const rows = data.comparisons;
    if (!Array.isArray(rows) || !rows.length) return;
    const container = document.getElementById('catalogue-comparisons');
    const list = document.getElementById('catalogue-comparison-list');
    const filterHost = document.getElementById('catalogue-comparison-filter');
    container.hidden = false;
    const entries = [];
    const byRecord = new Map((data.entries || []).map(function (entry) { return [entry.id, entry]; }));
    rows.forEach(function (row) {
      if (!row || !/^[a-z0-9][a-z0-9-]*$/.test(row.id || '') ||
          !row.left || !row.right || typeof row.apparatus_caveat !== 'string' ||
          (row.projection_path !== 'comparisons/' + row.id + '.json' &&
           row.projection_path !== 'comparisons/' + row.id + '.json.gz')) {
        list.appendChild(T.el('p', 'error', 'A configured witness comparison has invalid metadata and cannot be opened.'));
        return;
      }
      const title = row.title || row.label || row.id.replace(/-/g, ' ');
      const path = 'structure/act-history/' + row.projection_path;
      const item = T.el('div', 'cat-comp-item');
      const fold = lazyBlock('Read comparison: ' + title, path, function (host, payload) {
        renderComparison(host, payload, row, data && data.git_repository, {
          choice: comparisonLink.choice.compare === row.id ? comparisonLink.choice : {},
          set: function (change) { comparisonLink.set(Object.assign({ compare: row.id }, change)); }
        });
      });
      fold.classList.add('comparison-fold');
      // The link names the comparison opened last; another one opens as it always does.
      fold.addEventListener('toggle', function () {
        const named = comparisonLink.choice.compare === row.id;
        if (fold.open && !named) comparisonLink.set({ compare: row.id, show: '', spell: '', changed: '' });
        else if (!fold.open && named) comparisonLink.set({ compare: '', show: '', spell: '', changed: '' });
      });
      item.appendChild(fold);
      item.appendChild(bidiEl('p', 'panel-note', row.apparatus_caveat));
      list.appendChild(item);
      // The records compared say which Churches they belong to. Free text does not: a caveat
      // may name a book only to say that it was not used.
      const groups = new Map();
      ['left', 'right'].forEach(function (side) {
        const entry = byRecord.get(row[side].record_id);
        const group = entry && entry.presentation_group;
        if (group) groups.set(group.id, group.label);
      });
      entries.push({ item: item, row: row, fold: fold, groups: groups,
        name: [title, row.id.replace(/-/g, ' ')].concat(Array.from(groups.values())).join(' '),
        rest: [row.left.text_set, row.right.text_set].join(' ').replace(/-/g, ' ') });
    });

    if (filterHost && entries.length > 3) {
      T.clear(filterHost);
      const bar = T.el('div', 'cat-comp-bar');
      const searchLabel = T.el('label', 'cat-comp-search-label');
      searchLabel.appendChild(T.el('span', null, 'Filter comparisons'));
      const searchInput = T.el('input', 'cat-comp-search');
      searchInput.type = 'search';
      searchInput.setAttribute('placeholder', 'Rite, prayer, language, or edition…');
      searchLabel.appendChild(searchInput);
      bar.appendChild(searchLabel);

      const labels = new Map();
      entries.forEach(function (e) { e.groups.forEach(function (label, id) { labels.set(id, label); }); });
      const facets = [{ id: '', label: 'All' }].concat(Array.from(labels, function (pair) {
        return { id: pair[0], label: pair[1], count: entries.filter(function (e) { return e.groups.has(pair[0]); }).length };
      }).sort(function (a, b) { return b.count - a.count || a.label.localeCompare(b.label); }));

      let activeFacet = labels.has(comparisonLink.choice.group) ? comparisonLink.choice.group : '';
      const selectLabel = T.el('label', 'cat-comp-select-label');
      selectLabel.appendChild(T.el('span', null, 'Tradition or group'));
      const groupSelect = T.el('select', 'cat-comp-select');
      groupSelect.id = 'catalogue-comparison-group';
      facets.forEach(function (f) {
        const opt = T.el('option', null, f.label + ' (' + (f.id ? f.count : entries.length) + ')');
        opt.value = f.id;
        groupSelect.appendChild(opt);
      });
      groupSelect.value = activeFacet;
      selectLabel.appendChild(groupSelect);

      const countEl = T.el('p', 'cat-comp-count');
      const countText = T.el('span', null, 'Showing ' + entries.length + ' of ' + entries.length + ' witness comparisons.');
      const jumpLink = T.el('a', null, 'Jump to source records ↓');
      jumpLink.href = '#catalogue-status';
      countEl.appendChild(countText);
      countEl.appendChild(jumpLink);

      const applyCompFilter = function () {
        let shown = 0;
        entries.forEach(function (entry) {
          const visible = (!activeFacet || entry.groups.has(activeFacet)) &&
            searchRank(searchInput.value, entry.name, entry.rest) > 0;
          entry.item.hidden = !visible;
          if (visible) shown += 1;
        });
        countText.textContent = 'Showing ' + shown + ' of ' + entries.length + ' witness comparisons.';
      };

      groupSelect.addEventListener('change', function () {
        activeFacet = groupSelect.value || '';
        applyCompFilter();
        comparisonLink.set({ group: activeFacet });
      });

      searchInput.value = comparisonLink.choice.find || '';
      searchInput.addEventListener('input', function () { applyCompFilter(); comparisonLink.set({ find: searchInput.value.trim() }); });
      bar.appendChild(selectLabel);
      filterHost.appendChild(bar);
      filterHost.appendChild(countEl);
      filterHost.hidden = false;
      if (activeFacet || searchInput.value) applyCompFilter();
    }
    const openComparison = function (id) {
      if (!id) return null;
      const found = entries.find(function (entry) { return entry.row.id === id; });
      if (!found) return null;
      found.item.hidden = false;
      found.fold.open = true;
      if (typeof found.fold.scrollIntoView === 'function') found.fold.scrollIntoView({ block: 'start' });
      return found.fold;
    };
    comparisonLink.open = openComparison;
    const asked = comparisonLink.choice.compare, held = openComparison(asked);
    if (held) return held;
    if (asked) list.insertBefore(T.el('p', 'error', 'This link names a comparison that is not here: ' + asked), list.firstChild);
    return null;
  }

  async function startCatalogue() {
    const results = document.getElementById('catalogue-results');
    const status = document.getElementById('catalogue-status');
    const family = document.getElementById('catalogue-family');
    const query = document.getElementById('catalogue-query');
    const panel = document.getElementById('catalogue-detail');
    try {
      const manifest = await T.loadJSON(MANIFEST).catch(function () { return null; });
      const data = await T.loadJSON(safeManifestPath(manifest, 'catalogue_path', CATALOGUE));
      if (!catalogueValid(data)) throw new Error('The source catalogue has an unsupported or malformed record.');
      T.doneBootstrapping();
      catalogueData = data;
      comparisonLink.read(T.readHash());
      const linked = catalogueComparisons(data);
      const groups = M.overviewModel(data).groups;
      const families = groups.map(function (g) { return 'group:' + g.id; });
      groups.forEach(function (group) {
        const option = T.el('option', null, group.label);
        option.value = 'group:' + group.id;
        family.appendChild(option);
      });
      family.disabled = query.disabled = document.getElementById('catalogue-search').disabled = false;
      tally.textContent = data.entries.length + ' source records across ' + families.length +
        ' source-defined record groups. These are navigation groups, not a census of rites and not a count of complete books.';
      const limits = document.getElementById('catalogue-limits');
      data.limitations.forEach(function (limit) { limits.appendChild(T.el('p', null, limit)); });
      limits.appendChild(T.el('h3', null, 'Configured text sets'));
      limits.appendChild(T.el('p', null, 'Configuration does not mean that a text set has been generated or verified.'));
      const sets = T.el('ul', null);
      data.text_sets.forEach(function (set) {
        sets.appendChild(T.el('li', null, catalogueText(set.id) + ' · ' + catalogueText(set.adapter) +
          ' · ' + catalogueText(set.status)));
      });
      if (!data.text_sets.length) sets.appendChild(T.el('li', null, 'No text sets are configured.'));
      limits.appendChild(sets);
      document.getElementById('catalogue-coverage').hidden = false;

      function render(params, focusRecord) {
        const selectedFamily = params.get('family') || '';
        renderOverview(data, selectedFamily);
        const search = (params.get('q') || '').slice(0, 200);
        const record = params.get('record');
        // Preserve unknown filters visibly, rather than silently broadening a
        // shared URL to all traditions.
        let unknown = document.getElementById('catalogue-unknown-family');
        if (unknown) unknown.remove();
        if (selectedFamily && families.indexOf(selectedFamily) === -1) {
          const legacy = data.entries.some(function (row) { return row.family === selectedFamily; });
          unknown = T.el('option', null, selectedFamily + (legacy ? ' (source family)' : ' (not in this catalogue)'));
          unknown.id = 'catalogue-unknown-family';
          unknown.value = selectedFamily;
          family.appendChild(unknown);
        }
        family.value = selectedFamily;
        query.value = search;
        const terms = search.toLocaleLowerCase().split(/\s+/).filter(Boolean);
        const rows = data.entries.filter(function (row) {
          if (selectedFamily && row.family !== selectedFamily &&
              'group:' + (row.presentation_group ? row.presentation_group.id : 'unmapped:' + row.family) !== selectedFamily) {
            return false;
          }
          if (!terms.length) return true;
          const haystack = catalogueHaystack(row);
          return terms.every(function (term) { return haystack.indexOf(term) !== -1; });
        });
        T.clear(results);
        status.textContent = rows.length + ' of ' + data.entries.length + ' source records shown.';
        const fragment = batchHost(results);
        if (!rows.length) fragment.appendChild(T.el('p', null, 'No records match these filters. Clear the search or choose another tradition.'));
        const sections = [
          { title: 'Chronological books and reforms', rows: rows.filter(function (row) { return row.chronology; })
            .sort(function (a, b) { return a.chronology.start - b.chronology.start || a.title.localeCompare(b.title); }) },
          { title: 'Undated or unresolved', rows: rows.filter(function (row) { return !row.chronology; }) }
        ];
        sections.forEach(function (section) {
          if (!section.rows.length) return;
          fragment.appendChild(T.el('h3', 'catalogue-period', section.title + ' (' + section.rows.length + ')'));
          if (section.title === 'Chronological books and reforms') fragment.appendChild(T.el('p','panel-note',
            'Read from earlier to later recorded dates. ○ marks a historical book candidate; ● marks an edition or reform linked to a historical line. ' +
            'Date ranges retain their source qualifications. Adjacent entries do not imply descent.'));
          const list = T.el('ul', 'catalogue-list');
          section.rows.forEach(function (row) {
            const item = T.el('li', 'catalogue-entry');
            item.appendChild(T.el('span', 'catalogue-date', row.date_label || 'Date unresolved'));
            const body = T.el('div', 'catalogue-entry-body');
            const link = T.el('a', 'catalogue-title', row.title);
            link.id = 'catalogue-entry-' + row.id;
            link.href = catalogueHash(selectedFamily, search, row.id);
            if (record === row.id) link.setAttribute('aria-current', 'true');
            link.addEventListener('click', function (event) {
              if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button) return;
              event.preventDefault();
              T.writeHash([['family', selectedFamily], ['q', search], ['record', row.id]]);
              comparisonLink.set();
              // Keep the list's DOM and keyboard focus intact on selection.
              catalogueRecord(row, panel);
              results.querySelectorAll('[aria-current]').forEach(function (node) { node.removeAttribute('aria-current'); });
              link.setAttribute('aria-current', 'true');
              panel.focus();
            });
            body.appendChild(link);
            body.appendChild(T.el('p','catalogue-entry-meta',row.act_ref ? '● Recorded edition or reform' : '○ Historical book candidate'));
            if (row.chronology) body.appendChild(T.el('p','catalogue-entry-meta',
              'Date basis: '+[row.chronology.kind,row.chronology.certainty].filter(Boolean).join(' · ')));
            body.appendChild(T.el('p', 'catalogue-entry-meta', (row.presentation_group ? row.presentation_group.label : row.family) + ' · ' + row.record_kind));
            body.appendChild(T.el('p', 'catalogue-entry-meta', 'Evidence: ' + row.evidence_status + ' · Acquisition: '+(row.acquisition_status || 'not recorded')+
              ' · Text: ' + row.text_status + ' · Version: ' + row.substantive_status));
            item.appendChild(body);
            list.appendChild(item);
          });
          fragment.appendChild(list);
        });
        flushBatch(results, fragment);
        const selectedRow = data.entries.find(function (row) { return row.id === record; });
        T.clear(panel);
        panel.hidden = !record;
        if (selectedRow) {
          catalogueRecord(selectedRow, panel);
          if (!rows.some(function (row) { return row.id === record; })) {
            panel.appendChild(T.el('p', 'detail-weak', 'This linked record is outside the current filters.'));
          }
          if (focusRecord) panel.focus();
        } else if (record) panel.appendChild(T.el('p', null, 'This source record is not in the catalogue: ' + record));
      }

      function filter(event) {
        event.preventDefault();
        T.writeHash([['family', family.value], ['q', query.value.trim()]]);
        comparisonLink.set();
        render(T.readHash(), false);
      }
      document.getElementById('catalogue-filter').addEventListener('submit', filter);
      family.addEventListener('change', filter);
      T.onHashChange(function (params) {
        comparisonLink.read(params);
        render(params, false);
        if (comparisonLink.choice.compare && typeof comparisonLink.open === 'function') {
          comparisonLink.open(comparisonLink.choice.compare);
        }
      });
      render(T.readHash(), false);
      if (linked) linked.scrollIntoView({ block: 'start' });
    } catch (error) {
      T.doneBootstrapping();
      T.clear(results);
      status.textContent = 'Source catalogue unavailable.';
      results.appendChild(T.el('p', null, 'The source catalogue could not be loaded: ' + String(error.message || error)));
      const retry = T.el('a', null, 'Reload the source catalogue');
      retry.href = historyURL('catalogue', null, window.location.hash);
      results.appendChild(retry);
      tally.textContent = 'Catalogue coverage could not be read; no completeness claim is available.';
    } finally {
      results.setAttribute('aria-busy', 'false');
    }
  }

  function stageHistoryEnvelopeValid(data) {
    if (catalogueValid(data)) return true;
    const object = function (value) { return value && typeof value === 'object' && !Array.isArray(value); };
    const string = function (value) { return typeof value === 'string'; };
    if (!object(data) || data.schema !== 'triptych-eucharistic-stage-history/v1' ||
        !Array.isArray(data.entries) || !Array.isArray(data.comparisons)) return false;
    const ids = new Set();
    return data.entries.every(function (row) {
      if (!object(row) || !row.id || ids.has(row.id)) return false;
      ids.add(row.id);
      if (!string(row.id) || !string(row.title) || !string(row.date_label)) return false;
      if (row.act_ref !== null && (!object(row.act_ref) ||
          !/^[a-z0-9][a-z0-9-]*$/.test(row.act_ref.slice || '') ||
          !/^[a-z0-9][a-z0-9-]*$/.test(row.act_ref.station_id || ''))) return false;
      return true;
    });
  }

  function stageHistoryValid(history) {
    if (!history || history.schema !== 'triptych-eucharistic-stages/v1' ||
        !['traditions','sources','stages','transitions','gaps'].every(function (key) { return Array.isArray(history[key]); })) return false;
    const unique = function (rows) { return rows.every(function (r) { return r && typeof r.id==='string'; }) && new Set(rows.map(function (r) { return r.id; })).size===rows.length; };
    if (!['traditions','sources','stages','transitions','gaps'].every(function (key) { return unique(history[key]); })) return false;
    const traditions=new Set(history.traditions.map(function (t) { return t.id; }));
    const sources=new Set(history.sources.map(function (s) { return s.id; }));
    const stages=new Set(history.stages.map(function (s) { return s.id; }));
    const evidence=function (items) { return Array.isArray(items) && items.length>0 && items.every(function (e) {
      return e && sources.has(e.source_id) && typeof e.locus==='string' && typeof e.claim==='string';
    }); };
    return history.traditions.every(function (t) { return typeof t.label==='string' && typeof t.scope==='string'; }) &&
      history.sources.every(function (s) { return typeof s.title==='string' && typeof s.inspection==='string' && ['inspected','lead'].includes(s.status); }) &&
      history.stages.every(function (s) {
        return traditions.has(s.tradition_id) && ['documented','provisional'].includes(s.status) &&
          ['attestation','publication','approval','effective','reconstruction'].includes(s.date_kind) &&
          ['not-transcribed','partial','complete'].includes(s.text_coverage) &&
          ['label','date_label','scope','summary','witness_label','limitations','reception'].every(function (key) { return typeof s[key]==='string'; }) &&
          Array.isArray(s.components) && Array.isArray(s.witness_ids) && evidence(s.evidence) &&
          ((s.start_year===null && s.end_year===null) || (Number.isInteger(s.start_year) && Number.isInteger(s.end_year) && s.end_year>=s.start_year));
      }) && history.transitions.every(function (t) {
        return stages.has(t.from_stage) && stages.has(t.to_stage) && t.from_stage!==t.to_stage &&
          ['revision','recension-branch','reception','witness-succession'].includes(t.kind) &&
          ['documented','provisional'].includes(t.status) &&
          ['text-collated','primary-description','scholarly-description','bibliographic-only'].includes(t.evidence_level) &&
          ['established','attributed','unestablished'].includes(t.historical_parentage) &&
          t.git_ancestry===false && t.text_inheritance===false && typeof t.summary==='string' &&
          typeof t.limitations==='string' && Array.isArray(t.components) && Array.isArray(t.comparison_ids) && evidence(t.evidence) &&
          Array.isArray(t.changes) && t.changes.every(function (c) {
            return c && ['component','before','after','locus_before','locus_after'].every(function (key) { return typeof c[key]==='string'; }) && evidence(c.evidence);
          });
      }) && history.gaps.every(function (g) { return traditions.has(g.tradition_id) && ['period','missing','next_source','consequence'].every(function (key) { return typeof g[key]==='string'; }); });
  }

  function timelineState(params) {
    const number=function (raw) { return raw !== null && /^-?\d+$/.test(raw) ? Number(raw) : null; };
    const rawPin = params.get('pin') || '';
    const pin = rawPin
      ? Array.from(new Set(rawPin.split(',').map(function (s) { return s.trim(); }).filter(Boolean))).slice(0, 4)
      : [];
    const rawLens = params.get('lens');
    const lens = ['chronicle', 'atlas', 'matrix'].includes(rawLens) ? rawLens : null;
    return {
      tradition: params.get('tradition'),
      start: number(params.get('start')),
      end: number(params.get('end')),
      stage: params.get('stage'),
      transition: params.get('transition'),
      leads: params.get('leads') === '1',
      events: params.get('events') === '0' ? '0' : '',
      presentation: params.get('presentation'),
      rite: params.get('rite') || '',
      region: params.get('region') || '',
      subregion: params.get('subregion') || '',
      q: (params.get('q') || '').slice(0, 120),
      text: params.get('text') === '1',
      pin: pin,
      lens: lens,
      by: params.get('by') === 'region' ? 'region' : '',
      open: params.get('open') === null ? null
        : params.get('open').split(',').filter(function (id) { return /^[a-z0-9-]+$/.test(id) && id !== 'none'; })
    };
  }

  function timelinePairs(state) {
    const pinVal = Array.isArray(state.pin) && state.pin.length
      ? state.pin.slice(0, 4).join(',')
      : (typeof state.pin === 'string' ? state.pin : '');
    // Years the page chose for itself are not the reader's choice, so they stay out of the link.
    const own = state.fitted && state.fitted.start === state.start && state.fitted.end === state.end;
    const year = function (value) { return own || value === null || value === undefined ? '' : String(value); };
    return [
      ['tradition', state.tradition],
      ['start', year(state.start)],
      ['end', year(state.end)],
      ['leads', state.leads ? '1' : ''],
      ['events', state.events || ''],
      ['stage', state.stage],
      ['transition', state.transition],
      ['presentation', state.presentation],
      ['rite', state.rite || ''],
      ['region', state.region || ''],
      ['subregion', state.subregion || ''],
      ['q', state.q || ''],
      ['text', state.text ? '1' : ''],
      ['pin', pinVal],
      ['lens', state.lens || ''],
      ['by', state.by || ''],
      ['open', Array.isArray(state.open) ? (state.open.length ? state.open.join(',') : 'none') : '']
    ];
  }

  async function startTimeline() {
    const chart=document.getElementById('timeline-chart'), list=document.getElementById('timeline-list');
    const matrixHost=document.getElementById('timeline-matrix');
    const status=document.getElementById('timeline-status'), detail=document.getElementById('timeline-detail');
    const readingShell=document.getElementById('timeline-reading');
    const traditionControl=document.getElementById('timeline-tradition');
    const startControl=document.getElementById('timeline-start'),endControl=document.getElementById('timeline-end');
    const eventControl=document.getElementById('timeline-events');
    const leadControl=document.getElementById('timeline-leads'),presentation=document.getElementById('timeline-presentation');
    let data,history,current,model;
    let activeBundle = null;
    let dossierDocked = false;
    let chosenLayout = null;
    let fillList = function () {};
    // Both follow the address: `by` and `open` are part of the state, so Back restores them.
    let atlasGroupBy = 'rite';
    let expandedGroups = new Set();
    let activeLens = 'chronicle';
    let searchTimer = null;
    try {
      const manifest = await T.loadJSON(MANIFEST).catch(function () { return null; });
      const stagePath = safeManifestPath(manifest, 'stage_history_path', STAGE_HISTORY);
      const cataloguePath = safeManifestPath(manifest, 'catalogue_path', CATALOGUE);
      try {
        data=await T.loadJSON(stagePath);
      } catch (_fallbackError) {
        data=await T.loadJSON(cataloguePath);
      }
      T.doneBootstrapping();
      if (!stageHistoryEnvelopeValid(data) || !stageHistoryValid(data.stage_history)) throw Error('The historical stage projection is missing or malformed.');
      history=data.stage_history;
      if (!history.stages.length) {
        status.textContent='No historical book stages have yet been established in this projection.';
        T.clear(chart); chart.setAttribute('aria-busy','false'); return;
      }
      const byStage=new Map(history.stages.map(function (s) { return [s.id,s]; }));
      const eventChoice=document.getElementById('timeline-events-choice'), eventLegend=document.getElementById('timeline-events-legend');
      [eventChoice,eventLegend].forEach(function (node) { if (node) node.hidden=!history.stages.some(M.isChurchEvent); });
      const byTransition=new Map(history.transitions.map(function (t) { return [t.id,t]; }));
      const bySource=new Map(history.sources.map(function (s) { return [s.id,s]; }));
      const byEntry=new Map(data.entries.map(function (e) { return [e.id,e]; }));
      const byTradition=new Map(history.traditions.map(function (t) { return [t.id,t]; }));
      const words=function (value) { return String(value || '').replace(/-/g,' '); };
      const keys=M.stageLayout(history);
      const taxonomy = data.tradition_taxonomy && typeof data.tradition_taxonomy === 'object' ? data.tradition_taxonomy : null;
      const riteMap = new Map(((taxonomy && taxonomy.rite_families) || []).map(function (r) { return [r.id, r]; }));
      const regionMap = new Map(((taxonomy && taxonomy.regions) || []).map(function (r) { return [r.id, r]; }));
      const taxByTradition = (taxonomy && taxonomy.traditions) || {};
      const namesByTradition = {};
      if (manifest && manifest.mass_parts_path) {
        const parts = await T.loadJSON(safeManifestPath(manifest, 'mass_parts_path', MASS_PARTS)).catch(function () { return null; });
        ((parts && parts.names) || []).forEach(function (row) {
          namesByTradition[row.tradition] = (namesByTradition[row.tradition] || []).concat(row.names);
        });
      }
      const defaultRite = {id:'default',label:'Tradition',color:'#2c7a51',ink:'#1d5739',wash:'#eef6f1'};
      const riteOf = function (tid) {
        const info = taxByTradition[tid];
        return (info && riteMap.get(info.rite_family)) || defaultRite;
      };
      const regionOf = function (tid) {
        const info = taxByTradition[tid];
        return (info && info.region) || '';
      };
      const subregionOf = function (tid) {
        const info = taxByTradition[tid];
        return (info && info.subregion) || '';
      };
      // The names people use for a Church or a Mass, where a record supports them.
      const alsoCalled = function (tid) {
        const info = taxByTradition[tid];
        return ((info && info.also_called) || []).concat(namesByTradition[tid] || []);
      };
      const stageHasText = function (stage) {
        return Boolean(stage && (stage.text_binding || (stage.text_bindings && stage.text_bindings.length) || stage.text_coverage !== 'not-transcribed'));
      };
      // Index ALL comparisons by left/right record_id to unlock witness-matched diffs in Stage Dossier
      const comparisonsByRecordId = new Map();
      (data.comparisons || []).forEach(function (comp) {
        if (!comp || !comp.id) return;
        ['left', 'right'].forEach(function (side) {
          const rid = comp[side] && comp[side].record_id;
          if (!rid) return;
          if (!comparisonsByRecordId.has(rid)) comparisonsByRecordId.set(rid, []);
          const bucket = comparisonsByRecordId.get(rid);
          if (!bucket.some(function (c) { return c.id === comp.id; })) bucket.push(comp);
        });
      });
      const witnessComparisonsForStage = function (stage) {
        if (!stage || !Array.isArray(stage.witness_ids)) return [];
        const found = [];
        const seen = new Set();
        stage.witness_ids.forEach(function (wid) {
          (comparisonsByRecordId.get(wid) || []).forEach(function (comp) {
            if (!seen.has(comp.id)) { seen.add(comp.id); found.push(comp); }
          });
        });
        return found;
      };
      const transitionCompStages = new Set();
      history.transitions.forEach(function (t) {
        if ((t.comparison_ids || []).length > 0) {
          transitionCompStages.add(t.from_stage);
          transitionCompStages.add(t.to_stage);
        }
      });
      const textStageSet = new Set();
      const diffStageSet = new Set();
      history.stages.forEach(function (s) {
        if (stageHasText(s)) textStageSet.add(s.id);
        if (transitionCompStages.has(s.id) || witnessComparisonsForStage(s).length > 0) diffStageSet.add(s.id);
      });
      const stageHasComparison = function (stageId) { return diffStageSet.has(stageId); };
      const traditionHasTextOrDiff = function (tid) {
        return history.stages.some(function (s) { return s.tradition_id === tid && (textStageSet.has(s.id) || diffStageSet.has(s.id)); });
      };

      const pillsHost = document.getElementById('timeline-rite-pills');
      const discoverHost = document.getElementById('timeline-discover');
      const regionControl = document.getElementById('timeline-region');
      const subregionControl = document.getElementById('timeline-subregion');
      const subregionWrap = document.getElementById('timeline-subregion-wrap');
      const searchControl = document.getElementById('timeline-search');
      const hasTextControl = document.getElementById('timeline-has-text');
      const moreSummary = document.getElementById('timeline-more-summary');
      const erasHost = document.getElementById('timeline-eras');
      const minimapHost = document.getElementById('timeline-minimap');
      const compareBar = document.getElementById('timeline-compare-bar');
      const comparePins = document.getElementById('timeline-compare-pins');
      const lensChronicleBtn = document.getElementById('timeline-lens-chronicle');
      const lensAtlasBtn = document.getElementById('timeline-lens-atlas');
      const lensMatrixBtn = document.getElementById('timeline-lens-matrix');

      const ERAS = [
        {label:'All eras',short:'All eras',start:null,end:null},
        {label:'Patristic (50–900)',short:'Patristic',start:50,end:900},
        {label:'Medieval (900–1470)',short:'Medieval',start:900,end:1470},
        {label:'Print & Trent (1470–1650)',short:'Print & Trent',start:1470,end:1650},
        {label:'Baroque & Missions (1650–1900)',short:'Baroque',start:1650,end:1900},
        {label:'Modern & Reform (1900–2026)',short:'Modern',start:1900,end:2026}
      ];

      const COMPARE_PRESETS = [
        {label:'Western Latin Rites',ids:['roman-stages-pian','ambrosian-milan','dominican','sarum']},
        {label:'Eastern Families',ids:['byzantine-ruthenian','armenian-eucharistic-stages:catholic','chaldean-catholic','maronite-antiochene']},
        {label:'Roman Reform Arc',ids:['roman-stages-curial','roman-stages-pian','roman-stages-postconciliar','zaire-roman-adaptation']},
        {label:'Monastic & Local Uses',ids:['carthusian','premonstratensian','lyon-romano-lugdunense','braga']}
      ].map(function (p) {
        return { label: p.label, ids: p.ids.filter(function (id) { return byTradition.has(id); }) };
      }).filter(function (p) { return p.ids.length >= 2; });

      function matchingTraditions(stateObj) {
        const st = stateObj || current || {};
        const q = (st.q || '').trim();
        const rank = new Map();
        const found = history.traditions.filter(function (t) {
          if (st.rite && ((taxByTradition[t.id] || {}).rite_family !== st.rite)) return false;
          if (st.region && regionOf(t.id) !== st.region) return false;
          if (st.subregion && subregionOf(t.id) !== st.subregion) return false;
          if (st.text && !traditionHasTextOrDiff(t.id)) return false;
          if (q) {
            const score = searchRank(q, [t.label].concat(alsoCalled(t.id)).join(' '),
              [t.id.replace(/[:-]/g, ' '), t.scope, t.family, riteOf(t.id).label, subregionOf(t.id)].join(' '));
            if (!score) return false;
            rank.set(t.id, score);
          }
          return true;
        });
        return q ? found.sort(function (a, b) { return rank.get(b.id) - rank.get(a.id); }) : found;
      }

      function isDiscoveryFiltered(st) {
        return Boolean(st && (st.rite || st.region || st.subregion || (st.q && st.q.trim()) || st.text));
      }

      function populateSubregions(regionId, activeSubregion) {
        if (!subregionControl || !subregionWrap || !taxonomy) return;
        T.clear(subregionControl);
        const def = T.el('option', null, regionId ? 'All subregions in region' : 'All subregions');
        def.value = '';
        subregionControl.appendChild(def);
        const counts = new Map();
        history.traditions.forEach(function (t) {
          if (regionId && regionOf(t.id) !== regionId) return;
          const sub = subregionOf(t.id);
          if (sub) counts.set(sub, (counts.get(sub) || 0) + 1);
        });
        const sorted = Array.from(counts.entries()).sort(function (a, b) { return a[0].localeCompare(b[0]); });
        sorted.forEach(function (pair) {
          const opt = T.el('option', null, pair[0] + ' (' + pair[1] + ')');
          opt.value = pair[0];
          subregionControl.appendChild(opt);
        });
        if (activeSubregion && !counts.has(activeSubregion)) {
          const extra = T.el('option', null, activeSubregion);
          extra.value = activeSubregion;
          subregionControl.appendChild(extra);
        }
        subregionWrap.hidden = !regionId && !activeSubregion;
        subregionControl.value = activeSubregion || '';
      }

      function populateTraditionSelect(activeValue, st) {
        T.clear(traditionControl);
        const filtered = matchingTraditions(st);
        const isFiltered = isDiscoveryFiltered(st);
        const allOption = T.el('option', null, isFiltered
          ? 'All matching traditions (' + filtered.length + ')'
          : 'All traditions (' + history.traditions.length + ') — Atlas');
        allOption.value = 'all';
        traditionControl.appendChild(allOption);
        if (taxonomy && (taxonomy.rite_families || []).length) {
          const grouped = new Map();
          filtered.forEach(function (t) {
            const r = riteOf(t.id);
            if (!grouped.has(r.id)) grouped.set(r.id, {rite: r, items: []});
            grouped.get(r.id).items.push(t);
          });
          taxonomy.rite_families.forEach(function (r) {
            const bucket = grouped.get(r.id);
            if (!bucket || !bucket.items.length) return;
            const groupEl = T.el('optgroup', null);
            groupEl.setAttribute('label', r.label + ' (' + bucket.items.length + ')');
            bucket.items.forEach(function (t) {
              const mark = traditionHasTextOrDiff(t.id) ? ' [text]' : '';
              const o = T.el('option', null, t.label + mark);
              o.value = t.id;
              groupEl.appendChild(o);
            });
            traditionControl.appendChild(groupEl);
          });
        } else {
          filtered.forEach(function (t) {
            const o = T.el('option', null, t.label);
            o.value = t.id;
            traditionControl.appendChild(o);
          });
        }
        if (activeValue && activeValue !== 'all' && !filtered.some(function (t) { return t.id === activeValue; })) {
          const held = history.traditions.find(function (t) { return t.id === activeValue; });
          if (held) {
            const extra = T.el('option', null, held.label + ' (current selection)');
            extra.value = held.id;
            traditionControl.appendChild(extra);
          }
        }
        if (activeValue) traditionControl.value = activeValue;
      }

      // Build Rite Family chips (fixing the All-Rites collapse bug!)
      const pillButtons = [];
      if (taxonomy && pillsHost && history.traditions.length > 2) {
        const riteCounts = new Map();
        history.traditions.forEach(function (t) {
          const rid = (taxByTradition[t.id] || {}).rite_family;
          if (rid) riteCounts.set(rid, (riteCounts.get(rid) || 0) + 1);
        });
        const shortRiteLabel = function (lbl) {
          if (lbl === 'Western Local Uses') return 'Local Uses';
          if (lbl === 'Western Non-Roman Rites') return 'Non-Roman West';
          if (lbl === 'Missionary & Personal Uses') return 'Missionary';
          if (lbl === 'Religious Orders') return 'Orders';
          return lbl;
        };
        const makePill = function (id, label, count, color, wash) {
          const btn = T.el('button', 'timeline-rite-pill');
          btn.type = 'button';
          btn.setAttribute('aria-pressed', id === '' ? 'true' : 'false');
          const shown = id ? shortRiteLabel(label) : label;
          if (shown !== label) {
            btn.setAttribute('title', label + ' (' + count + ')');
            btn.setAttribute('aria-label', label + ', ' + count + ' traditions');
          }
          if (color && btn.style) btn.style.setProperty('--pill-color', color);
          if (wash && btn.style) btn.style.setProperty('--pill-wash', wash);
          btn.appendChild(T.el('span', null, shown));
          btn.appendChild(T.el('span', 'timeline-rite-pill-count', String(count)));
          btn.addEventListener('click', function () {
            const nextRite = id === '' ? '' : (current.rite === id ? '' : id);
            const nextState = {
              ...current,
              rite: nextRite,
              tradition: 'all',
              pin: [],
              lens: 'atlas',
              start: null,
              end: null,
              stage: null,
              transition: null
            };
            const matched = matchingTraditions(nextState);
            if (nextRite && matched.length === 1) {
              nextState.tradition = matched[0].id;
              nextState.lens = 'chronicle';
            }
            nextState.by = '';
            nextState.open = nextRite ? [nextRite] : null;
            update(nextState);
          });
          pillButtons.push({id: id, button: btn});
          pillsHost.appendChild(btn);
        };
        makePill('', 'All rites', history.traditions.length, '#2c7a51', '#eef6f1');
        (taxonomy.rite_families || []).forEach(function (r) {
          const count = riteCounts.get(r.id) || 0;
          if (count > 0) makePill(r.id, r.label, count, r.color, r.wash);
        });
        pillsHost.hidden = false;
        if (lensMatrixBtn) lensMatrixBtn.hidden = false;
      }

      if (taxonomy && discoverHost && regionControl && searchControl && hasTextControl && history.traditions.length > 2) {
        const regionCounts = new Map();
        history.traditions.forEach(function (t) {
          const rid = regionOf(t.id);
          if (rid) regionCounts.set(rid, (regionCounts.get(rid) || 0) + 1);
        });
        (taxonomy.regions || []).forEach(function (reg) {
          const c = regionCounts.get(reg.id) || 0;
          if (!c) return;
          const opt = T.el('option', null, reg.label + ' (' + c + ')');
          opt.value = reg.id;
          regionControl.appendChild(opt);
        });
        discoverHost.hidden = false;
        const applyDiscover = function (replaceHashMode) {
          const nextRegion = regionControl.value || '';
          const regionChanged = current && nextRegion !== current.region;
          const nextSub = regionChanged ? '' : (subregionControl ? (subregionControl.value || '') : '');
          const nextQ = (searchControl.value || '').trim().slice(0, 120);
          const nextText = Boolean(hasTextControl.checked);
          const draft = { ...current, region: nextRegion, subregion: nextSub, q: nextQ, text: nextText };
          const filtered = matchingTraditions(draft);
          const filteredActive = isDiscoveryFiltered(draft);
          const nextTradition = filteredActive
            ? (filtered.length === 1 ? filtered[0].id : 'all')
            : current.tradition;
          const nextLens = filteredActive
            ? (filtered.length === 1 ? 'chronicle' : (current.lens === 'matrix' ? 'matrix' : 'atlas'))
            : current.lens;
          if (nextRegion) {
            const rids = Array.from(new Set(filtered.map(function (t) { return riteOf(t.id).id; })));
            draft.by = '';
            draft.open = rids.length <= 2 ? rids : null;
          }
          update({
            ...draft,
            tradition: nextTradition,
            pin: filteredActive ? [] : current.pin,
            lens: nextLens,
            start: null,
            end: null,
            stage: null,
            transition: null
          }, replaceHashMode);
        };
        regionControl.addEventListener('change', function () { applyDiscover(false); });
        if (subregionControl) subregionControl.addEventListener('change', function () { applyDiscover(false); });
        hasTextControl.addEventListener('change', function () { applyDiscover(false); });
        searchControl.addEventListener('input', function () {
          if (typeof setTimeout === 'function') {
            if (searchTimer) clearTimeout(searchTimer);
            searchTimer = setTimeout(function () { applyDiscover(true); }, 200);
          } else {
            applyDiscover(true);
          }
        });
      } else if (hasTextControl) {
        hasTextControl.addEventListener('change', function () {
          update({ ...current, text: Boolean(hasTextControl.checked), start: null, end: null });
        });
      }

      const asChart = function () { chosenLayout = 'chart'; return { presentation: null }; };
      if (lensChronicleBtn) {
        lensChronicleBtn.addEventListener('click', function () {
          let nextTrad = current.tradition;
          if (nextTrad === 'all' && !(current.pin && current.pin.length)) {
            const matched = matchingTraditions(current);
            const preferred = matched.find(function (t) { return t.id === history.default_tradition_id; }) ||
              matched.find(function (t) { return history.stages.some(function (s) { return s.tradition_id === t.id && s.status === 'documented'; }); }) ||
              matched[0] || history.traditions[0];
            nextTrad = preferred ? preferred.id : (history.default_tradition_id || 'all');
          }
          update({ ...current, lens: 'chronicle', tradition: nextTrad, ...asChart(), start: null, end: null });
        });
      }
      if (lensAtlasBtn) {
        lensAtlasBtn.addEventListener('click', function () {
          update({ ...current, lens: 'atlas', tradition: 'all', pin: [], ...asChart(), start: null, end: null });
        });
      }
      if (lensMatrixBtn) {
        lensMatrixBtn.addEventListener('click', function () {
          update({ ...current, lens: 'matrix', ...asChart() });
        });
      }

      populateTraditionSelect(null, {});
      ['timeline-tradition','timeline-start','timeline-end','timeline-leads','timeline-apply','timeline-all-years','timeline-local-years','timeline-earlier','timeline-later','timeline-zoom-in','timeline-zoom-out']
        .forEach(function (id) { document.getElementById(id).disabled=false; });
      const defaultPresentation=window.matchMedia && window.matchMedia('(max-width: 800px)').matches ? 'list' : 'chart';
      presentation.value=defaultPresentation;

      function citation(items,target) {
        const citations=T.el('ul','stage-citations');
        (items || []).forEach(function (e) {
          const source=bySource.get(e.source_id), item=T.el('li');
          if (!source) return;
          item.appendChild(catalogueLink(source.url,source.title));
          item.appendChild(bidiEl('p',null,e.locus+' — '+e.claim));
          item.appendChild(T.el('p','panel-note',words(source.kind)+' · '+source.status+' · '+source.inspection));
          if (source.limitations) item.appendChild(bidiEl('p','panel-note',source.limitations));
          citations.appendChild(item);
        });
        target.appendChild(citations);
      }

      function select(kind,id) {
        activeBundle = null;
        current={...current,stage:kind==='stage' ? id : null,transition:kind==='transition' ? id : null};
        if (kind==='stage') {
          const selected=byStage.get(id);
          if (selected) {
            const pinned = current.pin || [];
            const inPinned = pinned.length > 0 && pinned.includes(selected.tradition_id);
            const anotherLane = current.tradition !== 'all' && !inPinned && current.tradition !== selected.tradition_id;
            const outside = Number.isFinite(selected.start_year) && (selected.end_year < current.start || selected.start_year > current.end);
            if (anotherLane || outside) {
              current = {
                ...current,
                tradition: anotherLane ? selected.tradition_id : current.tradition,
                pin: anotherLane ? [] : current.pin,
                lens: anotherLane ? 'chronicle' : (current.lens === 'matrix' ? 'chronicle' : current.lens),
                start: null,
                end: null
              };
            }
          }
        }
        render(current); T.writeHash(timelinePairs(current));
        revealSelection();
      }

      function revealSelection() {
        if (detail.hidden) return;
        detail.scrollIntoView({block:'start'}); detail.focus({preventScroll:true});
      }

      function stageButton(stage,label) {
        const button=T.el('button','stage-select',label || stage.label);
        button.type='button'; button.setAttribute('data-stage',stage.id);
        button.addEventListener('click',function () { select('stage',stage.id); }); return button;
      }

      function pinTradition(tid) {
        if (!byTradition.has(tid)) return;
        const base = (current.pin && current.pin.length)
          ? current.pin.slice()
          : (current.tradition && current.tradition !== 'all' && byTradition.has(current.tradition) ? [current.tradition] : []);
        if (base.includes(tid) || base.length >= 4) return;
        base.push(tid);
        update({ ...current, pin: base, tradition: base[0], lens: 'chronicle', start: null, end: null });
      }

      function unpinTradition(tid) {
        const next = (current.pin || []).filter(function (id) { return id !== tid; });
        const nextTrad = next.length ? next[0] : (current.tradition === 'all' ? (history.default_tradition_id || history.traditions[0].id) : current.tradition);
        update({ ...current, pin: next.length >= 2 ? next : [], tradition: nextTrad, lens: 'chronicle', start: null, end: null });
      }

      function transitionContent(transition,target) {
        const from=byStage.get(transition.from_stage),to=byStage.get(transition.to_stage);
        const card = T.el('article', 'dossier-transition-card');
        const head = T.el('div', 'dossier-transition-head');
        head.appendChild(T.el('span', 'dossier-key-chip', keys.transitionKeys[transition.id]));
        head.appendChild(T.el('h4', 'dossier-transition-title', M.say(transition.kind)));
        head.appendChild(T.el('span', 'stage-badge stage-badge-evidence', M.say(transition.evidence_level)));
        card.appendChild(head);
        card.appendChild(bidiEl('p','stage-transition-summary',transition.summary));
        card.appendChild(T.el('p','panel-note','This step is '+M.say(transition.status)+'. The later book is '+M.say(transition.historical_parentage)+'.'));
        const endpoints=T.el('div','stage-endpoints');
        endpoints.appendChild(stageButton(from,from.date_label+' · '+from.label));
        endpoints.appendChild(T.el('span','stage-endpoints-arrow',' → '));
        endpoints.appendChild(stageButton(to,to.date_label+' · '+to.label));
        card.appendChild(endpoints);
        (transition.changes || []).forEach(function (change) {
          const part=T.el('section','stage-change');
          part.appendChild(T.el('h5',null,words(change.component)));
          const baGrid = T.el('div', 'stage-change-ba');
          const beforeBox = T.el('div', 'stage-change-col stage-change-before');
          beforeBox.appendChild(bidiEl('p',null,'Before: '+change.before));
          beforeBox.appendChild(bidiEl('p','panel-note','Where: '+change.locus_before));
          const afterBox = T.el('div', 'stage-change-col stage-change-after');
          afterBox.appendChild(bidiEl('p',null,'After: '+change.after));
          afterBox.appendChild(bidiEl('p','panel-note','Where: '+change.locus_after));
          baGrid.appendChild(beforeBox);
          baGrid.appendChild(afterBox);
          part.appendChild(baGrid);
          citation(change.evidence,part);
          card.appendChild(part);
        });
        if (!transition.changes.length) card.appendChild(T.el('p','panel-note','We have not recorded what changed between these two books.'));
        card.appendChild(bidiEl('p','detail-weak',transition.limitations));
        citation(transition.evidence,card);
        (transition.comparison_ids || []).forEach(function (id) {
          const declaration=(data.comparisons || []).find(function (c) { return c.id===id; });
          if (!declaration) return;
          const fold=lazyBlock('Read linked source-text comparison: '+(declaration.label || declaration.title || id),
            'structure/act-history/'+declaration.projection_path,function (host,payload) {
              renderComparison(host,payload,declaration,data && data.git_repository);
            });
          fold.classList.add('comparison-fold');
          card.appendChild(fold);
        });
        target.appendChild(card);
      }

      function openBundle(bundle) {
        activeBundle = bundle;
        showBundleDetail(bundle);
        revealSelection();
      }

      function showBundleDetail(bundle) {
        T.clear(detail);
        detail.hidden = false;
        if (readingShell) {
          readingShell.className = dossierDocked ? 'timeline-reading timeline-reading-docked' : 'timeline-reading';
        }
        const dirWord = bundle.direction === 'in' ? 'Incoming continuations into ' : 'Outgoing continuations from ';
        detail.setAttribute('aria-label', dirWord + bundle.hubKey + ': ' + bundle.count + ' transitions outside this view');
        const back = T.el('button', 'link-button dossier-back-btn', 'Back to the timeline');
        back.type = 'button';
        back.addEventListener('click', function () {
          activeBundle = null;
          const chip = document.getElementById('timeline-chart-bundle-' + bundle.id);
          showDetail();
          if (chip) { chip.focus(); chip.scrollIntoView({ block: 'center', inline: 'center' }); }
          else { chart.setAttribute('tabindex', '-1'); chart.focus(); }
        });
        detail.appendChild(back);

        const eyebrow = T.el('div', 'dossier-eyebrow');
        eyebrow.appendChild(T.el('span', 'dossier-key-chip', bundle.hubKey));
        eyebrow.appendChild(T.el('span', 'stage-badge stage-badge-evidence', bundle.count + ' outside this view'));
        detail.appendChild(eyebrow);

        detail.appendChild(bidiEl('h3', 'dossier-title', dirWord + bundle.hubStage.label));
        detail.appendChild(T.el('p', 'panel-note',
          'These explicitly recorded transitions connect ' + bundle.hubKey + ' (' + bundle.hubStage.date_label +
          ') to book states in other traditions or outside the current year window. Choose any entry to inspect its evidence or open its tradition.'));

        const bList = T.el('ul', 'bundle-continuation-list');
        bundle.edges.forEach(function (item) {
          const li = T.el('li', 'bundle-continuation-item');
          const other = item.otherStage;
          const otherTrad = byTradition.get(other.tradition_id);
          li.appendChild(T.el('p', 'stage-relationship-head',
            item.key + ' · ' + M.say(item.transition.kind) + ' · ' + M.say(item.transition.evidence_level)));
          li.appendChild(bidiEl('p', null, item.transition.summary));
          li.appendChild(T.el('p', 'panel-note',
            (bundle.direction === 'in' ? 'From ' : 'To ') + item.otherKey + ' · ' + other.date_label + ' · ' + other.label +
            (otherTrad ? ' (' + otherTrad.label + ')' : '')));
          const acts = T.el('div', 'bundle-continuation-actions');
          const trBtn = T.el('button', 'stage-select', 'Inspect transition ' + item.key);
          trBtn.type = 'button';
          trBtn.addEventListener('click', function () { select('transition', item.id); });
          acts.appendChild(trBtn);
          const stBtn = T.el('button', 'stage-select', 'Open ' + item.otherKey + (otherTrad ? ' in ' + otherTrad.label : ''));
          stBtn.type = 'button';
          stBtn.addEventListener('click', function () { select('stage', other.id); });
          acts.appendChild(stBtn);
          li.appendChild(acts);
          bList.appendChild(li);
        });
        detail.appendChild(bList);

        chart.querySelectorAll('a[data-continuation-bundle]').forEach(function (node) {
          if (node.getAttribute('data-continuation-bundle') === bundle.id) node.setAttribute('aria-current', 'true');
          else node.removeAttribute('aria-current');
        });
      }

      function showDetail() {
        if (activeBundle && !current.stage && !current.transition) {
          showBundleDetail(activeBundle);
          return;
        }
        const focused = document.activeElement;
        const heldFocus = !!focused && (focused === detail || (typeof detail.contains === 'function' && detail.contains(focused)));
        T.clear(detail); detail.hidden=!current.stage && !current.transition;
        // A closed panel must not keep the keyboard: the line that says what is shown takes it.
        if (detail.hidden && heldFocus) { status.setAttribute('tabindex','-1'); status.focus(); }
        detail.setAttribute('aria-label','Selected state or transition evidence');
        if (readingShell) {
          readingShell.className = dossierDocked ? 'timeline-reading timeline-reading-docked' : 'timeline-reading';
        }
        if (detail.hidden) return;
        // Direct first button inside #timeline-detail MUST stay the focus-restoration Back button
        const back=T.el('button','link-button dossier-back-btn','Back to the timeline'); back.type='button';
        back.addEventListener('click',function () {
          const host=presentation.value==='list' ? list : chart;
          const kind=current.transition ? 'transition' : 'stage';
          const id=current.transition || current.stage;
          let target=document.getElementById(host.id+'-'+kind+'-'+id);
          if (!target) ['timeline-unpositioned','timeline-provisional'].some(function (context) {
            target=document.getElementById(context+'-list-'+kind+'-'+id);
            if (target) document.getElementById(context).open=true;
            return !!target;
          });
          target=target || host;
          if (target===host) target.setAttribute('tabindex','-1');
          target.focus(); target.scrollIntoView({block:'center',inline:'center'});
        });
        detail.appendChild(back);

        const utilBar = T.el('div', 'dossier-util-bar');
        const dockBtn = T.el('button', 'dossier-dock-btn', dossierDocked ? '◧ Side by side' : '⤢ Open wide');
        dockBtn.type = 'button';
        dockBtn.addEventListener('click', function () {
          dossierDocked = !dossierDocked;
          if (readingShell) {
            readingShell.className = dossierDocked ? 'timeline-reading timeline-reading-docked' : 'timeline-reading';
          }
          dockBtn.textContent = dossierDocked ? '◧ Side by side' : '⤢ Open wide';
        });
        utilBar.appendChild(dockBtn);
        detail.appendChild(utilBar);

        if (current.transition) {
          const transition=byTransition.get(current.transition);
          if (!transition) { detail.appendChild(T.el('p',null,'We have no change with this address: '+current.transition)); return; }
          detail.setAttribute('aria-label','Selected transition: '+transition.summary);
          transitionContent(transition,detail); return;
        }
        const stage=byStage.get(current.stage);
        if (!stage) { detail.appendChild(T.el('p',null,'We have no book with this address: '+current.stage)); return; }
        detail.setAttribute('aria-label','Selected state: '+stage.label+'; '+stage.date_label);

        const stageRite = riteOf(stage.tradition_id);
        const eyebrow = T.el('div', 'dossier-eyebrow');
        eyebrow.appendChild(T.el('span', 'dossier-key-chip', keys.stageKeys[stage.id]));
        if (taxonomy && taxByTradition[stage.tradition_id]) {
          const riteBadge = T.el('span', 'stage-badge stage-badge-rite', stageRite.label);
          if (riteBadge.style) {
            riteBadge.style.setProperty('--badge-color', stageRite.color);
            riteBadge.style.setProperty('--badge-ink', stageRite.ink);
            riteBadge.style.setProperty('--badge-wash', stageRite.wash);
          }
          eyebrow.appendChild(riteBadge);
          const reg = regionMap.get(regionOf(stage.tradition_id));
          if (reg) eyebrow.appendChild(T.el('span', 'stage-badge stage-badge-region', reg.label));
          const sub = subregionOf(stage.tradition_id);
          if (sub) eyebrow.appendChild(T.el('span', 'stage-badge stage-badge-subregion', sub));
        }
        if (stageHasText(stage)) eyebrow.appendChild(T.el('span', 'stage-badge stage-badge-text', M.say(stage.text_coverage).replace(/^./, function (c) { return c.toUpperCase(); })));
        if (stageHasComparison(stage.id)) eyebrow.appendChild(T.el('span', 'stage-badge stage-badge-diff', 'Compared with another book'));
        if (history.traditions.length > 1) {
          const isPinned = (current.pin || []).includes(stage.tradition_id);
          const pinBtn = T.el('button', 'dossier-pin-btn', isPinned ? 'Pinned ✓' : '+ Pin tradition');
          pinBtn.type = 'button';
          if (isPinned || (current.pin && current.pin.length >= 4)) pinBtn.disabled = true;
          pinBtn.addEventListener('click', function () { pinTradition(stage.tradition_id); });
          eyebrow.appendChild(pinBtn);
        }
        detail.appendChild(eyebrow);

        detail.appendChild(bidiEl('h3', 'dossier-title', stage.label));
        const trad = byTradition.get(stage.tradition_id);
        const dateLine = M.compactDateLine(stage) + ' · ' + M.say(stage.status) + (trad ? ' · ' + trad.label : '');
        detail.appendChild(T.el('p', 'dossier-date-line', dateLine));

        // Structured metadata grid
        const metaGrid = T.el('dl', 'dossier-meta-grid');
        const addMeta = function (dt, dd, cls) {
          metaGrid.appendChild(T.el('dt', null, dt));
          metaGrid.appendChild(bidiEl('dd', cls || null, dd));
        };
        addMeta('Date', stage.start_year === null
          ? 'No year is known.'
          : (stage.start_year === stage.end_year ? String(stage.start_year) : 'Between ' + stage.start_year + ' and ' + stage.end_year) +
            '. This dates the book or act; it does not say how long it was used.');
        addMeta('Its words', M.say(stage.text_coverage).replace(/^./, function (c) { return c.toUpperCase(); }) + '.', 'stage-coverage');
        if (M.isChurchEvent(stage)) addMeta('Kind of entry', M.partsLine(stage));
        else addMeta('Parts of the Mass', M.partsLine(stage, words).replace(/^Parts: /, ''));
        addMeta('Book or document', stage.witness_label);
        addMeta('What it covers', stage.scope);
        addMeta('Who used it', stage.reception);
        detail.appendChild(metaGrid);

        detail.appendChild(bidiEl('p', 'dossier-summary', stage.summary));
        detail.appendChild(bidiEl('p', 'detail-weak', stage.limitations));

        // Original Texts (lazy native-text disclosures + Lane GIT-1 Git corpus chips)
        let bindings = [];
        let bindingError = false;
        try {
          bindings = nativeTextBindings(stage);
        } catch (error) {
          bindingError = true;
        }
        const repo = resolveGitRepo(data && data.git_repository);
        const stageVersionIds = Array.isArray(repo.stageVersions[stage.id]) && repo.stageVersions[stage.id].length
          ? repo.stageVersions[stage.id].slice()
          : bindings.map(function (b) { return String(b.text_binding || '').replace(/^native-book:/, ''); }).filter(Boolean);
        const uniqueVersionIds = Array.from(new Set(stageVersionIds));

        if (bindingError) {
          detail.appendChild(T.el('p','error','The available source text has invalid routing metadata and cannot be opened.'));
        } else if (bindings.length || uniqueVersionIds.length) {
          const textSec = T.el('section', 'dossier-section');
          textSec.appendChild(T.el('h4', 'dossier-section-head', bindings.length ? 'The text in its own language' : 'The text as a Git history'));
          bindings.forEach(function (binding) {
            const label=binding===stage ? 'Read the text' : 'Read the text: '+binding.title;
            const fold=lazyBlock(label,'structure/act-history/'+binding.text_projection_path,
              function (host,payload) { renderNativeText(host,payload,stage,binding); });
            fold.classList.add('native-text-fold'); fold.setAttribute('data-text-binding',binding.text_binding);
            textSec.appendChild(fold);
          });
          if (uniqueVersionIds.length) {
            const gitChipsWrap = T.el('div', 'dossier-git-chips');
            uniqueVersionIds.forEach(function (vid) {
              const vMeta = repo.versionBranches[vid] || null;
              const chipGroup = T.el('div', 'dossier-git-group');
              if (uniqueVersionIds.length > 1) {
                chipGroup.appendChild(T.el('span', 'dossier-git-vid', vid));
              }
              const browseUrl = (vMeta && catalogueURL(vMeta.browse_url)) || gitTreeURL(repo, 'version/' + vid);
              const branchUrl = (vMeta && catalogueURL(vMeta.branch_url)) || gitTreeURL(repo, 'version/' + vid);
              const browseChip = catalogueLink(browseUrl, 'Browse on GitHub (' + repo.slug.split('/').pop() + ') ↗');
              browseChip.className = 'dossier-git-chip dossier-git-chip-primary';
              if (vMeta && vMeta.browse_path) browseChip.setAttribute('title', repo.slug + '/' + vMeta.browse_path);
              chipGroup.appendChild(browseChip);

              const branchChip = catalogueLink(branchUrl, 'Git branch ↗');
              branchChip.className = 'dossier-git-chip';
              branchChip.setAttribute('title', (vMeta && vMeta.branch) || ('version/' + vid));
              chipGroup.appendChild(branchChip);

              lineagesForVersion(repo, vid).forEach(function (lin) {
                const linUrl = catalogueURL(lin.meta.branch_url) || (lin.meta.branch ? gitTreeURL(repo, lin.meta.branch) : '');
                if (!linUrl) return;
                const linChip = catalogueLink(linUrl, 'Lineage history ↗');
                linChip.className = 'dossier-git-chip';
                linChip.setAttribute('title', (lin.meta.branch || ('lineage/' + lin.id)) + ' (' + lin.meta.versions.length + ' versions)');
                chipGroup.appendChild(linChip);
              });
              gitChipsWrap.appendChild(chipGroup);
            });
            textSec.appendChild(gitChipsWrap);
          }
          detail.appendChild(textSec);
        }

        // Evidence citations
        const evSec = T.el('section', 'dossier-section');
        evSec.appendChild(T.el('h4', 'dossier-section-head', 'How we know'));
        citation(stage.evidence, evSec);
        detail.appendChild(evSec);

        // Witness-matched comparisons NOT already shown under transitions (unlocks 31+ comparisons!)
        const incoming=history.transitions.filter(function (t) { return t.to_stage===stage.id; });
        const outgoing=history.transitions.filter(function (t) { return t.from_stage===stage.id; });
        const transitionCompIds = new Set();
        incoming.concat(outgoing).forEach(function (t) {
          (t.comparison_ids || []).forEach(function (cid) { transitionCompIds.add(cid); });
        });
        const extraComparisons = witnessComparisonsForStage(stage).filter(function (c) {
          return !transitionCompIds.has(c.id);
        });
        if (extraComparisons.length) {
          const compSec = T.el('section', 'dossier-section dossier-witness-diffs');
          compSec.appendChild(T.el('h4', 'dossier-section-head', 'Bounded witness comparisons (' + extraComparisons.length + ')'));
          compSec.appendChild(T.el('p', 'dossier-epistemic-badge',
            'Bounded witness comparison — not an asserted revision act'));
          extraComparisons.forEach(function (comp) {
            const title = comp.title || comp.label || comp.id.replace(/-/g, ' ');
            const fold = lazyBlock('Read bounded witness comparison: ' + title,
              'structure/act-history/' + comp.projection_path,
              function (host, payload) {
                renderComparison(host, payload, comp, data && data.git_repository);
              });
            fold.classList.add('comparison-fold');
            compSec.appendChild(fold);
          });
          detail.appendChild(compSec);
        }

        // Changes: Incoming & Outgoing Transitions
        const changeSec = T.el('section', 'dossier-section');
        changeSec.appendChild(T.el('h3', 'dossier-section-head', 'What changed before it'));
        if (!incoming.length) changeSec.appendChild(T.el('p','panel-note','No transition into this state has been established here. Its position in date order does not supply a parent.'));
        incoming.forEach(function (transition) { transitionContent(transition, changeSec); });
        changeSec.appendChild(T.el('h3', 'dossier-section-head', 'What came after it'));
        if (!outgoing.length) changeSec.appendChild(T.el('p','panel-note','No onward transition is established here. This does not establish an end to its use.'));
        outgoing.forEach(function (transition) { transitionContent(transition, changeSec); });
        detail.appendChild(changeSec);

        // Cross-tradition research relationships: full catalogue, projected per-stage summaries, or lazy fallback for pre-existing shards
        if (Array.isArray(data.relationships) && data.relationships.length && stage.witness_ids.length) {
          const widSet = new Set(stage.witness_ids);
          const rels = M.overviewModel(data).relations.filter(function (r) {
            return widSet.has(r.from.id) || widSet.has(r.to.id);
          });
          if (rels.length) {
            const relSec = T.el('section', 'dossier-section');
            relSec.appendChild(T.el('h4', 'dossier-section-head', 'Cross-tradition research connections (' + rels.length + ')'));
            rels.forEach(function (r) { relSec.appendChild(relationDiagram(r, data)); });
            detail.appendChild(relSec);
          }
        } else if (data.stage_relationships && typeof data.stage_relationships === 'object') {
          const stageRels = data.stage_relationships[stage.id] || [];
          if (stageRels.length) {
            const relSec = T.el('section', 'dossier-section');
            relSec.appendChild(T.el('h4', 'dossier-section-head', 'Cross-tradition research connections (' + stageRels.length + ')'));
            const relList = T.el('ul', 'stage-relationship-list');
            stageRels.forEach(function (r) {
              const item = T.el('li', 'stage-relationship-item');
              const num = 'R' + String(r.number).padStart(2, '0');
              const kindLabel = RELATION_WORDS[r.kind] || r.kind;
              item.appendChild(T.el('p', 'stage-relationship-head', num + ' · ' + kindLabel + ' · ' + r.certainty));
              if (r.label && r.label !== r.kind) item.appendChild(T.el('p', 'relation-subtitle', r.label));
              item.appendChild(T.el('p', 'panel-note',
                (r.from_label || r.from_id) + (r.directed ? ' → ' : ' ↔ ') + (r.to_label || r.to_id)));
              const overLink = T.el('a', null, 'Open connection & evidence (' + num + ')');
              overLink.href = historyURL('overview', null, '#' + (r.anchor || ('research-' + num)));
              item.appendChild(overLink);
              relList.appendChild(item);
            });
            relSec.appendChild(relList);
            detail.appendChild(relSec);
          }
        } else if (data.counts && data.counts.relationships > 0 && stage.witness_ids.length) {
          const widSet = new Set(stage.witness_ids);
          const relSec = T.el('section', 'dossier-section');
          relSec.appendChild(T.el('h4', 'dossier-section-head', 'Cross-tradition research connections'));
          const fold = lazyBlock('Check cross-tradition connections for this state', cataloguePath, function (host, fullCatalogue) {
            T.clear(host);
            const rels = Array.isArray(fullCatalogue && fullCatalogue.relationships)
              ? M.overviewModel(fullCatalogue).relations.filter(function (r) {
                  return r.from && r.to && (widSet.has(r.from.id) || widSet.has(r.to.id));
                })
              : [];
            if (!rels.length) {
              host.appendChild(T.el('p', 'panel-note', 'No cross-tradition research connections are recorded for this state yet.'));
              const allLink = T.el('a', null, 'Browse all traditions and connections');
              allLink.href = historyURL('overview');
              host.appendChild(allLink);
              return;
            }
            rels.forEach(function (r) { host.appendChild(relationDiagram(r, fullCatalogue)); });
          });
          relSec.appendChild(fold);
          detail.appendChild(relSec);
        }

        // Elsewhere in Triptych & Witness Catalogue links
        const stageXref = data.cross_references && data.cross_references.by_stage_id && data.cross_references.by_stage_id[stage.id];
        if (stageXref && ((stageXref.source_library_editions && stageXref.source_library_editions.length) ||
            (stageXref.related_routes && stageXref.related_routes.length))) {
          const xBox = T.el('section', 'history-xref-box');
          xBox.appendChild(T.el('h4', null, 'Elsewhere in Triptych'));
          const xList = T.el('ul', 'history-xref-list');
          (stageXref.source_library_editions || []).forEach(function (ed) {
            const item = T.el('li', null);
            const href = safeHref(ed && ed.url);
            const text = 'Open in the Source Library: ' + ((ed && ed.title) || '');
            if (href) {
              const a = T.el('a', null, text);
              a.href = href;
              if (/^https:\/\//i.test(href)) a.rel = 'noopener noreferrer';
              item.appendChild(a);
            } else {
              item.appendChild(T.el('span', null, text));
            }
            xList.appendChild(item);
          });
          (stageXref.related_routes || []).forEach(function (route) {
            const item = T.el('li', null);
            const href = safeHref(route && route.href);
            const text = (route && route.label) || '';
            if (href) {
              const a = T.el('a', null, text);
              a.href = href;
              if (/^https:\/\//i.test(href)) a.rel = 'noopener noreferrer';
              item.appendChild(a);
            } else {
              item.appendChild(T.el('span', null, text));
            }
            xList.appendChild(item);
          });
          xBox.appendChild(xList);
          detail.appendChild(xBox);
        }

        const witnessLinks=T.el('ul','stage-witness-links');
        stage.witness_ids.forEach(function (id) {
          const row=byEntry.get(id);
          const item=T.el('li');
          if (row) {
            const link=T.el('a',null,row.title+' · '+row.date_label); link.href=historyURL('catalogue',null,catalogueHash('','',id)); item.appendChild(link);
            if (row.act_ref) { const act=T.el('a',null,' Recorded act and text state'); act.href=historyURL('map',row.act_ref.slice,'#'+new URLSearchParams([['station',row.act_ref.station_id]])); item.appendChild(act); }
          } else item.appendChild(T.el('span',null,'Witness reference not available in this catalogue: '+id));
          witnessLinks.appendChild(item);
        });
        if (witnessLinks.childNodes.length) {
          const wSec = T.el('section', 'dossier-section');
          wSec.appendChild(T.el('h4', 'dossier-section-head', 'Books in the catalogue'));
          wSec.appendChild(witnessLinks);
          detail.appendChild(wSec);
        }

        const inVisibleChart = model && model.lanes
          ? model.lanes.some(function (lane) { return lane.nodes.some(function (node) { return node.id === stage.id; }); })
          : model && model.bands
            ? model.bands.some(function (band) { return (band.nodes || []).some(function (node) { return node.id === stage.id; }); })
            : false;
        if (!inVisibleChart && Number.isFinite(stage.start_year)) {
          detail.appendChild(stageButton(stage,'Show this state on its timeline'));
        }
      }

      function readingCard(stage,context) {
        context=context || 'timeline-list';
        const article=T.el('article',M.isChurchEvent(stage) ? 'timeline-list-card is-church-event' : 'timeline-list-card'); article.setAttribute('data-stage',stage.id);
        const cardRite = riteOf(stage.tradition_id);
        if (article.style) article.style.setProperty('--card-accent', cardRite.color);
        const selection=stageButton(stage,keys.stageKeys[stage.id]+' · '+stage.label);
        selection.id=context+'-stage-'+stage.id;
        if (current.stage===stage.id) selection.setAttribute('aria-current','true');
        article.appendChild(selection);
        if (stageHasText(stage) || stageHasComparison(stage.id)) {
          const rowBadges = T.el('div', 'timeline-detail-badges');
          if (stageHasText(stage)) rowBadges.appendChild(T.el('span', 'stage-badge stage-badge-text', 'Original text'));
          if (stageHasComparison(stage.id)) rowBadges.appendChild(T.el('span', 'stage-badge stage-badge-diff', 'Diff'));
          article.appendChild(rowBadges);
        }
        article.appendChild(T.el('p','stage-date',M.compactDateLine(stage)));
        article.appendChild(T.el('p','panel-note',M.say(stage.status)+' · '+M.partsLine(stage,words)+(M.isChurchEvent(stage) ? '' : ' · '+M.say(stage.text_coverage))));
        article.appendChild(bidiEl('p',null,stage.scope));
        history.transitions.filter(function (t) { return t.to_stage===stage.id && (current.leads || t.status==='documented'); }).forEach(function (transition) {
          const summary=T.el('button','timeline-change-link',keys.transitionKeys[transition.id]+' · '+M.say(transition.kind)+' · '+transition.summary);
          summary.type='button'; summary.setAttribute('data-transition',transition.id);
          summary.id=context+'-transition-'+transition.id;
          if (current.transition===transition.id) summary.setAttribute('aria-current','true');
          summary.addEventListener('click',function () { select('transition',transition.id); }); article.appendChild(summary);
          article.appendChild(T.el('p','panel-note',M.say(transition.evidence_level)+' · '+M.say(transition.status)));
        }); return article;
      }

      function scopeTraditionIds(st) {
        if (st.pin && st.pin.length) return st.pin.filter(function (id) { return byTradition.has(id); });
        if (st.tradition && st.tradition !== 'all') return [st.tradition];
        if (isDiscoveryFiltered(st)) return matchingTraditions(st).map(function (t) { return t.id; });
        return null;
      }

      function dateBounds(tradition, global, st) {
        const stateRef = st || current || {};
        const scopeIds = global ? null : (stateRef.pin && stateRef.pin.length
          ? new Set(stateRef.pin)
          : tradition === 'all'
            ? (isDiscoveryFiltered(stateRef) ? new Set(matchingTraditions(stateRef).map(function (t) { return t.id; })) : null)
            : new Set([tradition]));
        const dated = history.stages.filter(function (s) {
          return (s.status === 'documented' || stateRef.leads) && Number.isFinite(s.start_year) &&
            (!scopeIds || scopeIds.has(s.tradition_id));
        });
        if (!dated.length) return { start: keys.start, end: keys.end };
        const first = Math.min.apply(null, dated.map(function (s) { return s.start_year; }));
        const last = Math.max.apply(null, dated.map(function (s) { return s.end_year; }));
        return { start: Math.floor(first / 50) * 50, end: Math.max(Math.floor(first / 50) * 50 + 50, Math.ceil(last / 50) * 50) };
      }

      function renderErasAndMinimap(scopedStages) {
        if (erasHost && keys.start !== null && keys.end !== null && (keys.end - keys.start) > 150) {
          T.clear(erasHost);
          const datedScope = scopedStages.filter(function (s) {
            return Number.isFinite(s.start_year) && Number.isFinite(s.end_year) && (current.leads || s.status === 'documented');
          });
          ERAS.forEach(function (era) {
            const count = era.start === null
              ? datedScope.length
              : datedScope.filter(function (s) { return s.end_year >= era.start && s.start_year <= era.end; }).length;
            const whole = era.start === null ? dateBounds(current.tradition, true, current) : era;
            const isActive = current.start === whole.start && current.end === whole.end;
            const cls = 'timeline-era-btn' + (era.start !== null && count === 0 ? ' is-empty' : '');
            const btn = T.el('button', cls);
            btn.type = 'button';
            btn.setAttribute('aria-pressed', isActive ? 'true' : 'false');
            btn.setAttribute('title', era.label + ' — ' + count + ' dated books and acts in view');
            btn.appendChild(T.el('span', null, era.short));
            btn.appendChild(T.el('span', 'timeline-era-count', String(count)));
            btn.addEventListener('click', function () {
              if (era.start === null) {
                update({ ...current, ...dateBounds(current.tradition, true, current) });
              } else {
                update({ ...current, start: era.start, end: era.end });
              }
            });
            erasHost.appendChild(btn);
          });
          erasHost.hidden = false;
        }

        if (minimapHost && keys.start !== null && keys.end !== null && (keys.end - keys.start) > 150 && activeLens !== 'matrix' && presentation.value === 'chart') {
          T.clear(minimapHost);
          const gStart = keys.start, gEnd = keys.end, span = gEnd - gStart;
          const bins = 36;
          const counts = new Array(bins).fill(0);
          const textCounts = new Array(bins).fill(0);
          const datedScope = scopedStages.filter(function (s) {
            return Number.isFinite(s.start_year) && Number.isFinite(s.end_year) && (current.leads || s.status === 'documented');
          });
          datedScope.forEach(function (s) {
            const yr = (s.start_year + s.end_year) / 2;
            const idx = Math.max(0, Math.min(bins - 1, Math.floor((yr - gStart) / span * bins)));
            counts[idx] += 1;
            if (textStageSet.has(s.id)) textCounts[idx] += 1;
          });
          const maxCount = Math.max(1, Math.max.apply(null, counts));

          const track = T.el('div', 'minimap-track');
          track.setAttribute('title', 'Click to jump or drag across years to magnify a period');
          const bars = T.el('div', 'minimap-bars');
          for (let i = 0; i < bins; i += 1) {
            const bStart = Math.round(gStart + (i / bins) * span);
            const bEnd = Math.round(gStart + ((i + 1) / bins) * span);
            const col = T.el('button', 'minimap-bin' + (textCounts[i] > 0 ? ' minimap-bin-has-text' : ''));
            col.type = 'button';
            col.setAttribute('aria-label', bStart + '–' + bEnd + ': ' + counts[i] + ' books and acts');
            const pct = counts[i] ? Math.max(16, Math.round((counts[i] / maxCount) * 100)) : 4;
            if (col.style) col.style.setProperty('--bin-h', pct + '%');
            col.addEventListener('click', function () {
              const half = Math.max(50, Math.round((current.end - current.start) / 2));
              const mid = Math.round((bStart + bEnd) / 2);
              update({ ...current, start: Math.max(gStart, mid - half), end: Math.min(gEnd, mid + half) });
            });
            bars.appendChild(col);
          }
          track.appendChild(bars);

          // Active window bracket overlay
          if (current.start !== null && current.end !== null) {
            const leftPct = Math.max(0, Math.min(100, ((current.start - gStart) / span) * 100));
            const rightPct = Math.max(0, Math.min(100, ((current.end - gStart) / span) * 100));
            const win = T.el('div', 'minimap-window');
            if (win.style) {
              win.style.left = leftPct + '%';
              win.style.width = Math.max(2, rightPct - leftPct) + '%';
            }
            track.appendChild(win);
          }

          // Pointer brush-to-zoom interaction (browser-only, safe in mock DOM)
          let brushOrigin = null;
          let brushBox = null;
          if (typeof track.getBoundingClientRect === 'function') {
            track.addEventListener('mousedown', function (ev) {
              const rect = track.getBoundingClientRect();
              if (!rect || rect.width <= 0) return;
              brushOrigin = Math.max(0, Math.min(1, (ev.clientX - rect.left) / rect.width));
              brushBox = T.el('div', 'minimap-brush');
              if (brushBox.style) { brushBox.style.left = (brushOrigin * 100) + '%'; brushBox.style.width = '0%'; }
              track.appendChild(brushBox);
              const onMove = function (mv) {
                if (brushOrigin === null || !brushBox) return;
                const pos = Math.max(0, Math.min(1, (mv.clientX - rect.left) / rect.width));
                const lo = Math.min(brushOrigin, pos), hi = Math.max(brushOrigin, pos);
                if (brushBox.style) { brushBox.style.left = (lo * 100) + '%'; brushBox.style.width = ((hi - lo) * 100) + '%'; }
              };
              const onUp = function (up) {
                if (typeof window !== 'undefined' && window.removeEventListener) {
                  window.removeEventListener('mousemove', onMove);
                  window.removeEventListener('mouseup', onUp);
                }
                if (brushBox && brushBox.remove) brushBox.remove();
                brushBox = null;
                if (brushOrigin === null) return;
                const endPos = Math.max(0, Math.min(1, (up.clientX - rect.left) / rect.width));
                const lo = Math.min(brushOrigin, endPos), hi = Math.max(brushOrigin, endPos);
                brushOrigin = null;
                if (hi - lo > 0.025) {
                  const sYr = Math.floor((gStart + lo * span) / 10) * 10;
                  const eYr = Math.max(sYr + 20, Math.ceil((gStart + hi * span) / 10) * 10);
                  update({ ...current, start: sYr, end: eYr });
                }
              };
              if (typeof window !== 'undefined' && window.addEventListener) {
                window.addEventListener('mousemove', onMove);
                window.addEventListener('mouseup', onUp);
              }
            });
          }

          const labels = T.el('div', 'minimap-axis-labels');
          labels.appendChild(T.el('span', null, String(gStart)));
          labels.appendChild(T.el('span', 'minimap-axis-caption', 'Density · drag to zoom'));
          labels.appendChild(T.el('span', null, String(gEnd)));

          minimapHost.appendChild(track);
          minimapHost.appendChild(labels);
          minimapHost.hidden = false;
        } else if (minimapHost) {
          minimapHost.hidden = true;
        }
      }

      function renderCompareOrAtlasBar() {
        if (!compareBar) return;
        T.clear(compareBar);
        if (comparePins) { T.clear(comparePins); comparePins.hidden = true; }
        if (presentation.value === 'list' || activeLens === 'matrix' || history.traditions.length <= 2) {
          compareBar.hidden = true;
          return;
        }
        if (activeLens === 'atlas') {
          const left = T.el('div', 'compare-bar-group');
          [['rite', 'By rite'], ['region', 'By region']].forEach(function (pair) {
            const btn = T.el('button', 'compare-chip-btn', pair[1]);
            btn.type = 'button';
            btn.setAttribute('aria-pressed', atlasGroupBy === pair[0] ? 'true' : 'false');
            btn.addEventListener('click', function () {
              update({ ...current, by: pair[0] === 'region' ? 'region' : '', open: null });
            });
            left.appendChild(btn);
          });
          const expAll = T.el('button', 'compare-action-btn', 'Expand all');
          expAll.type = 'button';
          expAll.addEventListener('click', function () {
            const listMeta = atlasGroupBy === 'region' ? ((taxonomy && taxonomy.regions) || []) : ((taxonomy && taxonomy.rite_families) || []);
            update({ ...current, open: listMeta.map(function (m) { return m.id; }) });
          });
          const colAll = T.el('button', 'compare-action-btn', 'Collapse');
          colAll.type = 'button';
          colAll.addEventListener('click', function () {
            update({ ...current, open: isDiscoveryFiltered(current) ? [] : null });
          });
          left.appendChild(expAll);
          left.appendChild(colAll);
          if (isDiscoveryFiltered(current)) {
            const reset = T.el('button', 'compare-clear-btn', 'Reset');
            reset.type = 'button';
            reset.addEventListener('click', function () {
              update({ ...current, rite: '', region: '', subregion: '', q: '', text: false, tradition: 'all', lens: 'atlas', start: null, end: null, open: null });
            });
            left.appendChild(reset);
          }
          compareBar.appendChild(left);
          compareBar.hidden = false;
          return;
        }

        // Chronicle lens: compact inline Pin + Compare Presets disclosure, with pinned chips in dedicated strip when active
        const pins = (current.pin || []).filter(function (id) { return byTradition.has(id); });
        const controls = T.el('div', 'compare-bar-group');
        if (current.tradition && current.tradition !== 'all' && byTradition.has(current.tradition) && !pins.includes(current.tradition) && pins.length < 4) {
          const pinCur = T.el('button', 'compare-action-btn', '+ Pin');
          pinCur.type = 'button';
          pinCur.setAttribute('title', 'Pin current tradition to compare side by side (up to 4)');
          pinCur.addEventListener('click', function () { pinTradition(current.tradition); });
          controls.appendChild(pinCur);
        }
        if (COMPARE_PRESETS.length) {
          const disc = T.el('details', 'compare-disclosure');
          disc.appendChild(T.el('summary', null, pins.length ? 'Compare (' + pins.length + '/4)' : 'Compare'));
          const menu = T.el('div', 'compare-disclosure-menu');
          menu.appendChild(T.el('span', 'compare-bar-label', 'Side-by-side presets:'));
          COMPARE_PRESETS.forEach(function (preset) {
            const active = pins.length === preset.ids.length && preset.ids.every(function (id) { return pins.includes(id); });
            const btn = T.el('button', 'compare-chip-btn', preset.label);
            btn.type = 'button';
            btn.setAttribute('aria-pressed', active ? 'true' : 'false');
            btn.addEventListener('click', function () {
              disc.open = false;
              update({
                ...current,
                rite: '', region: '', subregion: '', q: '', text: false,
                pin: preset.ids.slice(0, 4),
                tradition: preset.ids[0],
                lens: 'chronicle',
                start: null, end: null, stage: null, transition: null
              });
            });
            menu.appendChild(btn);
          });
          disc.appendChild(menu);
          controls.appendChild(disc);
        }
        compareBar.appendChild(controls);
        compareBar.hidden = false;

        if (pins.length && comparePins) {
          comparePins.appendChild(T.el('span', 'compare-bar-label', 'Comparing (' + pins.length + '/4):'));
          pins.forEach(function (pid) {
            const t = byTradition.get(pid);
            const r = riteOf(pid);
            const chip = T.el('span', 'compare-pin-chip');
            if (chip.style) chip.style.setProperty('--pin-color', r.color);
            chip.appendChild(T.el('span', null, t.label));
            const rm = T.el('button', 'compare-pin-remove', '×');
            rm.type = 'button';
            rm.setAttribute('aria-label', 'Remove ' + t.label + ' from comparison');
            rm.addEventListener('click', function () { unpinTradition(pid); });
            chip.appendChild(rm);
            comparePins.appendChild(chip);
          });
          const clearBtn = T.el('button', 'compare-clear-btn', 'Clear');
          clearBtn.type = 'button';
          clearBtn.addEventListener('click', function () {
            update({ ...current, pin: [], start: null, end: null });
          });
          comparePins.appendChild(clearBtn);
          comparePins.hidden = false;
        }
      }

      function drawEraBands(drawing, m, svgHeight) {
        if (m.start === null || m.end === null || m.end <= m.start) return;
        const h = svgHeight || m.height;
        const bands = [
          {name:'Patristic',s:50,e:900,fill:'#f5f2eb'},
          {name:'Medieval',s:900,e:1470,fill:'#faf7f0'},
          {name:'Print & Trent',s:1470,e:1650,fill:'#f2f6f3'},
          {name:'Baroque & Missions',s:1650,e:1900,fill:'#f7f4ee'},
          {name:'Modern',s:1900,e:2100,fill:'#f1f4f7'}
        ];
        const xAt = function (yr) { return m.axis.x0 + (yr - m.start) / (m.end - m.start) * (m.axis.x1 - m.axis.x0); };
        bands.forEach(function (band) {
          const bs = Math.max(m.start, band.s);
          const be = Math.min(m.end, band.e);
          if (be <= bs) return;
          const bx = xAt(bs), bw = xAt(be) - bx;
          drawing.appendChild(svg('rect',{x:bx,y:50,width:bw,height:Math.max(0,h-58),fill:band.fill}));
          if (bw >= 96) {
            const bl = svg('text',{x:bx+8,y:66,'font-size':11,'font-weight':700,'letter-spacing':'0.06em',fill:'#5a534b'});
            bl.textContent = band.name.toUpperCase();
            drawing.appendChild(bl);
          }
        });
      }

      // Boxes already spoken for, bounded strictly to the chart area, with
      // guaranteed collision-free placement.
      function placer(minX, maxX, minY) {
        const taken = [];
        let deepest = minY || 72;
        const pad = 2;
        const inBounds = function (b) {
          if (Number.isFinite(minX) && b.x < minX) return false;
          if (Number.isFinite(maxX) && b.x + b.w > maxX) return false;
          if (Number.isFinite(minY) && b.y < minY) return false;
          return true;
        };
        const free = function (b) {
          if (!inBounds(b)) return false;
          return taken.every(function (t) {
            return b.x + b.w + pad <= t.x || t.x + t.w + pad <= b.x || b.y + b.h + pad <= t.y || t.y + t.h + pad <= b.y;
          });
        };
        const claim = function (x, y, w, h) {
          taken.push({ x: x, y: y, w: w, h: h });
          if (y + h > deepest) deepest = y + h;
        };
        return {
          take: claim,
          maxY: function () { return deepest; },
          find: function (places, w, h) {
            const spot = places.find(function (p) { return free({ x: p.x, y: p.y, w: w, h: h }); });
            if (spot) claim(spot.x, spot.y, w, h);
            return spot || null;
          },
          findOrExpand: function (places, w, h, fallbackX) {
            const spot = places.find(function (p) { return free({ x: p.x, y: p.y, w: w, h: h }); });
            if (spot) { claim(spot.x, spot.y, w, h); return spot; }
            const fx = Math.max(minX || 0, Math.min((maxX || 1320) - w, Number.isFinite(fallbackX) ? fallbackX : (minX || 0)));
            for (let row = 0; row < 40; row += 1) {
              const fy = deepest + 4 + row * (h + 6);
              const attempts = [fx, minX || 0, Math.max(minX || 0, fx - w - 8), Math.min((maxX || 1320) - w, fx + w + 8)];
              for (let ai = 0; ai < attempts.length; ai += 1) {
                const cand = { x: attempts[ai], y: fy };
                if (free({ x: cand.x, y: cand.y, w: w, h: h })) {
                  claim(cand.x, cand.y, w, h);
                  return cand;
                }
              }
            }
            const last = { x: fx, y: deepest + 6 };
            claim(last.x, last.y, w, h);
            return last;
          }
        };
      }

      function cubicPoint(b, t) {
        const u = 1 - t;
        return {
          x: u * u * u * b.p0.x + 3 * u * u * t * b.p1.x + 3 * u * t * t * b.p2.x + t * t * t * b.p3.x,
          y: u * u * u * b.p0.y + 3 * u * u * t * b.p1.y + 3 * u * t * t * b.p2.y + t * t * t * b.p3.y
        };
      }

      function renderChronicleSVG(m) {
        const minX = m.axis.x0 + 4, maxX = m.width - 8, minY = 74;
        const room = placer(minX, maxX, minY);
        room.take(0, 0, m.width, 72); // the years and the names of the periods
        room.take(0, 0, m.axis.x0, m.height); // left tradition lane headers
        m.lanes.forEach(function (lane) {
          lane.nodes.forEach(function (node) {
            const stage = node.stage;
            const hasText = textStageSet.has(stage.id);
            const hasDiff = diffStageSet.has(stage.id);
            const keyLeft = node.x + 110 > m.width;
            const keySpan = Math.max(38, Math.ceil(node.key.length * 7.5 + 8));
            const badgesW = (hasText ? 41 : 0) + (hasDiff ? 40 : 0);
            const totalKeyW = 14 + keySpan + badgesW + 6;
            // Reserve card box, marker dot, date uncertainty bracket, and key+badges strip
            room.take(node.labelX - 8, node.labelY - 18, node.cardWidth + 16, node.cardHeight + 6);
            room.take(node.x - 10, node.y - 10, 20, 20);
            if (stage.start_year !== stage.end_year) {
              room.take(node.xStart - 4, node.y - 8, Math.max(16, node.xEnd - node.xStart + 8), 16);
            }
            room.take(keyLeft ? node.x - totalKeyW : node.x + 8, node.y - 22, totalKeyW, 22);
          });
        });
        // Reserve hollow continuation endpoints of unbundled external edges
        m.edges.forEach(function (edge) {
          if (edge.fromOutside) room.take(edge.fromPoint.x - 7, edge.fromPoint.y - 7, 14, 14);
          if (edge.toOutside) room.take(edge.toPoint.x - 7, edge.toPoint.y - 7, 14, 14);
        });
        // Place continuation bundle chips near their hub stage cleanly without
        // overlap, preferring vertical stacking directly above the hub when
        // near the left gutter so stub lines never cross through sibling chips.
        const bundlePlacements = (m.bundles || []).map(function (bundle) {
          const pillW = Math.max(108, Math.ceil(bundle.label.length * 6.5 + 22));
          const pillH = 20;
          const hx = bundle.hubPoint.x, hy = bundle.hubPoint.y;
          const canSitLeft = hx - pillW - 14 >= minX;
          const places = [];
          if (bundle.direction === 'in' && canSitLeft) {
            [-46, -24, -70, -94].forEach(function (dy) {
              [-pillW - 14, -pillW - 34, 14].forEach(function (dx) {
                places.push({ x: Math.max(minX, Math.min(maxX - pillW, hx + dx)), y: hy + dy });
              });
            });
          } else {
            // Stack cleanly right above the hub first so both in/out chips align
            // over the hub dot with short, non-crossing curved stubs.
            [14, -pillW / 2, 46, -pillW - 14, 96, 150, 210].forEach(function (dx) {
              [-44, -68, -24, -92, 22, -116].forEach(function (dy) {
                places.push({ x: Math.max(minX, Math.min(maxX - pillW, hx + dx)), y: hy + dy });
              });
            });
          }
          const spot = room.findOrExpand(places, pillW, pillH, Math.max(minX, hx));
          return { bundle: bundle, x: spot.x, y: spot.y, w: pillW, h: pillH };
        });
        // Place unbundled transition key pills cleanly along their curves or nearby free tracks
        m.edges.forEach(function (edge) {
          const pillW = Math.max(42, Math.ceil(edge.key.length * 7.5 + 12));
          const pillH = 18;
          const halfW = pillW / 2;
          const at = edge.keyLabel;
          const places = [{ x: Math.max(minX, Math.min(maxX - pillW, at.x - halfW)), y: at.y - 12 }];
          if (edge.bezier) {
            for (let step = 1; step <= 14; step += 1) {
              [1, -1].forEach(function (side) {
                const t = 0.5 + side * step * 0.028;
                if (t > 0.08 && t < 0.92) {
                  const p = cubicPoint(edge.bezier, t);
                  places.push({ x: Math.max(minX, Math.min(maxX - pillW, p.x - halfW)), y: p.y - pillH / 2 });
                }
              });
            }
          }
          const line = svg('path', { d: edge.path });
          if (typeof line.getPointAtLength === 'function') {
            const total = line.getTotalLength();
            for (let step = 0; step <= 18; step += 1) {
              [1, -1].forEach(function (side) {
                const p = line.getPointAtLength(total * (0.5 + side * step * 0.022));
                places.push({ x: Math.max(minX, Math.min(maxX - pillW, p.x - halfW)), y: p.y - pillH / 2 });
              });
            }
          }
          for (let far = 1; far <= 10; far += 1) {
            for (let turn = 0; turn < 12; turn += 1) {
              places.push({
                x: Math.max(minX, Math.min(maxX - pillW, at.x - halfW + Math.cos(turn * Math.PI / 6) * far * 24)),
                y: at.y - 12 + Math.sin(turn * Math.PI / 6) * far * 20
              });
            }
          }
          const spot = room.findOrExpand(places, pillW, pillH, at.x - halfW);
          edge.keyLabel = { x: spot.x + halfW, y: spot.y + 12, pillW: pillW };
        });
        // Pre-place unbundled single external endpoint text labels so we know final svgHeight
        const outside = new Set();
        const extLabels = [];
        m.edges.forEach(function (edge) {
          [['from',edge.fromOutside,edge.fromPoint,edge.fromStage,edge.fromKey],['to',edge.toOutside,edge.toPoint,edge.toStage,edge.toKey]].forEach(function (end) {
            if (!end[1]) return;
            const point = end[2], st = end[3], left = point.x + 240 > m.width;
            const year = st.start_year === null ? 'undated' : st.start_year === st.end_year ? String(st.start_year) : st.start_year + '–' + st.end_year;
            const words = (end[0] === 'from' ? 'From ' : 'To ') + end[4] + ' · ' + year + ' · outside this view';
            const spotKey = words + Math.round(point.x) + ' ' + Math.round(point.y);
            if (outside.has(spotKey)) return;
            outside.add(spotKey);
            const wide = Math.ceil(words.length * 7.2 + 12), h = 16;
            const places = [];
            for (let row = 0; row < 10; row += 1) {
              [-1, 1].forEach(function (way) {
                const rawX = left ? point.x - 10 - wide : point.x + 10;
                places.push({ x: Math.max(minX, Math.min(maxX - wide, rawX)), y: point.y + (way < 0 ? -24 - row * 18 : 10 + row * 18) });
              });
            }
            const at = room.find(places, wide, h);
            if (at) extLabels.push({ edgeId: edge.id, endKind: end[0], words: words, x: at.x, y: at.y, wide: wide, left: left });
          });
        });

        const svgHeight = Math.max(m.height, Math.ceil(room.maxY() + 18));
        const drawing=svg('svg',{viewBox:'0 0 '+m.width+' '+svgHeight,width:m.width,height:svgHeight,'class':'stage-timeline',role:'group','aria-label':'Book states on a proportional year axis'});
        const defs=svg('defs',{});
        const marker=svg('marker',{id:'stage-arrow',viewBox:'0 0 12 12',refX:21,refY:6,markerWidth:12,markerHeight:12,markerUnits:'userSpaceOnUse',orient:'auto'});
        marker.appendChild(svg('path',{d:'M 0 0 L 12 6 L 0 12 z',fill:'#4f4a44'}));
        defs.appendChild(marker);
        const crossMarker=svg('marker',{id:'stage-arrow-accent',viewBox:'0 0 12 12',refX:21,refY:6,markerWidth:12,markerHeight:12,markerUnits:'userSpaceOnUse',orient:'auto'});
        crossMarker.appendChild(svg('path',{d:'M 0 0 L 12 6 L 0 12 z',fill:'#2c7a51'}));
        defs.appendChild(crossMarker);
        drawing.appendChild(defs);

        drawEraBands(drawing, m, svgHeight);
        m.axis.ticks.forEach(function (tick) {
          drawing.appendChild(svg('path',{d:'M '+tick.x+' 50 V '+svgHeight,stroke:'#dfd8cc','stroke-width':1}));
          const label=svg('text',{x:tick.x,y:34,'text-anchor':'middle','font-size':14,'font-weight':600,fill:'#453f38','class':'svg-tabular'});
          label.textContent=String(tick.year);
          drawing.appendChild(label);
        });
        const axisTitle=svg('text',{x:20,y:34,'font-size':13,'font-weight':700,fill:'#453f38'});
        axisTitle.textContent='Years, to scale';
        drawing.appendChild(axisTitle);

        m.lanes.forEach(function (lane, laneIdx) {
          const lRite = riteOf(lane.id);
          if (laneIdx % 2 === 1) {
            drawing.appendChild(svg('rect',{x:12,y:lane.top,width:m.width-24,height:lane.height,fill:'rgba(48,45,41,0.02)'}));
          }
          drawing.appendChild(svg('path',{d:'M 12 '+lane.top+' H '+(m.width-12),stroke:'#d5cdc0','stroke-width':1}));
          drawing.appendChild(svg('rect',{x:12,y:lane.top+6,width:4,height:Math.max(24,lane.height-12),rx:2,fill:lRite.color}));
          lane.labelLines.forEach(function (line,i) {
            const label=svg('text',{x:24,y:lane.top+28+i*20,'font-size':15,'font-weight':700,fill:lRite.ink});
            label.textContent=line;
            drawing.appendChild(label);
          });
          const metaY = lane.top + 32 + lane.labelLines.length * 20;
          const count=svg('text',{x:24,y:metaY,'font-size':12,fill:'#5e5850'});
          const sub = subregionOf(lane.id);
          count.textContent=lane.visibleCount+' state'+(lane.visibleCount===1?'':'s')+(taxonomy && taxByTradition[lane.id] ? ' · '+lRite.label : '');
          drawing.appendChild(count);
          if (sub) {
            const subTxt = svg('text',{x:24,y:metaY+16,'font-size':11.5,fill:'#5e5850'});
            subTxt.textContent = sub.length > 28 ? sub.slice(0, 26) + '…' : sub;
            drawing.appendChild(subTxt);
          }
          // Subtle horizontal spine lines for each occupied sub-row in the lane
          const rowYs = Array.from(new Set(lane.nodes.map(function (n) { return n.y; })));
          rowYs.forEach(function (ry) {
            drawing.appendChild(svg('path',{d:'M '+m.axis.x0+' '+ry+' H '+m.axis.x1,stroke:lRite.color,'stroke-opacity':'0.22','stroke-width':1.5}));
          });
        });

        const transitionKeys=svg('g',{'data-layer':'transition-keys'});
        m.edges.forEach(function (edge) {
          const linkAttrs={
            href:'#'+new URLSearchParams(timelinePairs({...current,stage:null,transition:edge.id}).filter(function (p) { return p[1]; })),
            'aria-label':edge.key+' '+M.say(edge.transition.kind)+': '+edge.transition.summary+'; '+edge.style.label
          };
          // Non-tabbable clickable curve group; single keyboard Tab stop lives on keyLink below.
          const edgeGroup=svg('g',{'class':'stage-edge-group','aria-hidden':'true'});
          edgeGroup.addEventListener('click',function (event) { event.preventDefault(); select('transition',edge.id); });
          const edgeStroke = edge.crossLane ? '#2c7a51' : '#58524b';
          const edgeMarker = edge.crossLane ? 'url(#stage-arrow-accent)' : 'url(#stage-arrow)';
          edgeGroup.appendChild(svg('path',{
            d:edge.path,fill:'none',stroke:edgeStroke,'stroke-width':edge.crossLane ? Math.max(2.2, edge.style.width) : edge.style.width,
            'stroke-dasharray':edge.style.dash,'marker-end':edgeMarker,'data-transition':edge.id,'class':'stage-edge-path'
          }));

          const keyLink=svg('a',{...linkAttrs,'class':'stage-edge-pill'});
          keyLink.id='timeline-chart-transition-'+edge.id;
          if (current.transition===edge.id) {
            keyLink.setAttribute('aria-current','true');
            edgeGroup.setAttribute('data-hot','true');
          }
          keyLink.addEventListener('click',function (event) { event.preventDefault(); select('transition',edge.id); });
          const setHot = function (hot) {
            if (hot) {
              edgeGroup.setAttribute('data-hot','true');
              keyLink.setAttribute('data-hot','true');
            } else if (current.transition!==edge.id) {
              edgeGroup.removeAttribute('data-hot');
              keyLink.removeAttribute('data-hot');
            }
          };
          edgeGroup.addEventListener('mouseenter',function () { setHot(true); });
          edgeGroup.addEventListener('mouseleave',function () { setHot(false); });
          keyLink.addEventListener('mouseenter',function () { setHot(true); });
          keyLink.addEventListener('mouseleave',function () { setHot(false); });
          keyLink.addEventListener('focus',function () { setHot(true); });
          keyLink.addEventListener('blur',function () { setHot(false); });
          const title=svg('title',{});
          title.textContent=edge.key+' · '+edge.transition.summary+' · '+edge.style.label;
          keyLink.appendChild(title);
          const pillW = edge.keyLabel.pillW || Math.max(42, Math.ceil(edge.key.length * 7.5 + 12));
          keyLink.appendChild(svg('rect',{
            x:edge.keyLabel.x - pillW / 2,y:edge.keyLabel.y-11,width:pillW,height:16,rx:8,
            fill:edge.crossLane ? '#e7f4ec' : '#fffdf8',stroke:edge.crossLane ? '#2c7a51' : '#cbc2b4','stroke-width':1
          }));
          const key=svg('text',{
            x:edge.keyLabel.x,y:edge.keyLabel.y,'text-anchor':'middle','font-size':11,'font-weight':700,
            fill:edge.crossLane ? '#1d5739' : '#302d29','data-transition-key':edge.id,'class':'svg-tabular'
          });
          key.textContent=edge.key;
          keyLink.appendChild(key);
          transitionKeys.appendChild(keyLink);

          [['from',edge.fromOutside,edge.fromPoint,edge.fromStage,edge.fromKey],['to',edge.toOutside,edge.toPoint,edge.toStage,edge.toKey]].forEach(function (end) {
            if (!end[1]) return;
            const point=end[2],st=end[3];
            const year=st.start_year===null ? 'undated' : st.start_year===st.end_year ? String(st.start_year) : st.start_year+'–'+st.end_year;
            const dot=edgeGroup.appendChild(svg('circle',{cx:point.x,cy:point.y,r:4,fill:'#fffdf8',stroke:'#4f4a44','stroke-width':1.5,'data-continuation':st.id}));
            const words=(end[0]==='from' ? 'From ' : 'To ')+end[4]+' · '+year+' · outside this view';
            const note=svg('title',{}); note.textContent=words+': '+st.label;
            dot.appendChild(note);
            const placed = extLabels.find(function (item) { return item.edgeId === edge.id && item.endKind === end[0]; });
            if (placed) {
              const label=svg('text',{x:placed.x + 2,y:placed.y + 12,'font-size':11.5,'text-anchor':'start',fill:'#453f38','data-continuation-label':'true'});
              label.textContent=placed.words;
              edgeGroup.appendChild(label);
            }
          });
          drawing.appendChild(edgeGroup);
        });

        // Bundled off-window continuation chips (single crisp stub + interactive pill)
        const bundleStubs = svg('g', {'data-layer': 'continuation-stubs', 'aria-hidden': 'true'});
        const bundleLayer = svg('g', {'data-layer': 'continuation-bundles'});
        bundlePlacements.forEach(function (bp) {
          const b = bp.bundle;
          const chipAbove = bp.y + bp.h <= b.hubPoint.y - 4;
          const anchorX = bp.x + bp.w < b.hubPoint.x ? bp.x + bp.w
            : bp.x > b.hubPoint.x + 16 ? bp.x
            : Math.max(bp.x + 12, Math.min(bp.x + bp.w - 12, b.hubPoint.x + 8));
          const anchorY = chipAbove && Math.abs(anchorX - b.hubPoint.x) <= 24 ? bp.y + bp.h : bp.y + bp.h / 2;
          const ctrlX = Math.min(b.hubPoint.x, anchorX) - (chipAbove ? 8 : 0);
          const ctrlY = (b.hubPoint.y + anchorY) / 2;
          bundleStubs.appendChild(svg('path', {
            d: 'M ' + b.hubPoint.x + ' ' + b.hubPoint.y + ' Q ' + ctrlX + ' ' + ctrlY + ' ' + anchorX + ' ' + anchorY,
            fill: 'none', stroke: '#635c54', 'stroke-width': 1.35, 'stroke-dasharray': '4 3'
          }));
          bundleStubs.appendChild(svg('circle', { cx: anchorX, cy: anchorY, r: 3.2, fill: '#fffdf8', stroke: '#4f4a44', 'stroke-width': 1.3 }));
          const dirDesc = b.direction === 'in' ? 'incoming' : 'outgoing';
          const chipLink = svg('a', {
            href: '#bundle-' + encodeURIComponent(b.id),
            'class': 'continuation-bundle-link',
            'data-continuation-bundle': b.id,
            'aria-label': b.count + ' ' + dirDesc + ' continuations outside this view for ' + b.hubKey + ' ' + b.hubStage.label + '. Activate to inspect all ' + b.count + '.'
          });
          chipLink.id = 'timeline-chart-bundle-' + b.id;
          if (activeBundle && activeBundle.id === b.id) chipLink.setAttribute('aria-current', 'true');
          chipLink.addEventListener('click', function (ev) { ev.preventDefault(); openBundle(b); });
          const bTitle = svg('title', {});
          bTitle.textContent = b.count + ' ' + dirDesc + ' continuations outside this view (' + b.edges.slice(0, 4).map(function (e) { return e.key; }).join(', ') + (b.count > 4 ? '…' : '') + ')';
          chipLink.appendChild(bTitle);
          chipLink.appendChild(svg('rect', {
            x: bp.x, y: bp.y, width: bp.w, height: bp.h, rx: 10,
            fill: '#f6f3ec', stroke: '#7c7469', 'stroke-width': 1.15, 'stroke-dasharray': '3 2'
          }));
          const bTxt = svg('text', {
            x: bp.x + bp.w / 2, y: bp.y + 13.5, 'text-anchor': 'middle',
            'font-size': 11, 'font-weight': 600, fill: '#3a352f', 'class': 'svg-tabular'
          });
          bTxt.textContent = b.label;
          chipLink.appendChild(bTxt);
          bundleLayer.appendChild(chipLink);
        });
        drawing.appendChild(bundleStubs);
        drawing.appendChild(transitionKeys);
        drawing.appendChild(bundleLayer);

        m.lanes.forEach(function (lane) {
          const lRite = riteOf(lane.id);
          lane.nodes.forEach(function (node) {
            const stage=node.stage;
            const link=svg('a',{
              href:'#'+new URLSearchParams(timelinePairs({...current,stage:stage.id,transition:null}).filter(function (p) { return p[1]; })),
              'data-stage':stage.id,'aria-label':stage.label+'; '+stage.date_label+'; '+M.say(stage.status)+(M.isChurchEvent(stage) ? '; '+M.partsLine(stage) : '; '+M.say(stage.text_coverage))
            });
            const quiet = M.isChurchEvent(stage);
            link.id='timeline-chart-stage-'+stage.id;
            if (current.stage===stage.id) link.setAttribute('aria-current','true');
            link.addEventListener('click',function (event) { event.preventDefault(); select('stage',stage.id); });
            const nTitle = svg('title', {});
            nTitle.textContent = node.key + ' · ' + stage.date_label + ' · ' + stage.label + (node.clippedNote ? ' · ' + node.clippedNote : '');
            link.appendChild(nTitle);

            const hasText = textStageSet.has(stage.id);
            const hasDiff = diffStageSet.has(stage.id);
            const isSelected = current.stage === stage.id;

            // Compact typographic milestone card
            link.appendChild(svg('rect',{
              x:node.labelX-6,y:node.labelY-16,width:node.cardWidth+12,height:node.cardHeight,rx:5,
              fill:isSelected ? '#f4faf6' : '#fffefb',
              stroke:isSelected ? lRite.ink : (hasText ? lRite.color : '#d7d0c4'),
              'stroke-width':isSelected ? 2 : (hasText ? 1.4 : 1),'stroke-dasharray':quiet && !isSelected ? '2 3' : 'none','class':'stage-card-box'
            }));
            if (!quiet) link.appendChild(svg('rect',{x:node.labelX-6,y:node.labelY-16,width:3.5,height:node.cardHeight,rx:1.5,fill:lRite.color}));

            // Date uncertainty bracket
            if (stage.start_year!==stage.end_year) {
              link.appendChild(svg('path',{
                d:(node.clippedStart ? 'M '+(node.xStart+4)+' '+(node.y-5)+' l -4 5 4 5' : 'M '+node.xStart+' '+(node.y-6)+' V '+(node.y+6))+
                  ' M '+node.xStart+' '+node.y+' H '+node.xEnd+
                  (node.clippedEnd ? ' M '+(node.xEnd-4)+' '+(node.y-5)+' l 4 5 -4 5' : ' M '+node.xEnd+' '+(node.y-6)+' V '+(node.y+6)),
                fill:'none',stroke:lRite.color,'stroke-width':1.8,'stroke-dasharray':'4 3',
                'data-date-range':'date-uncertainty','data-date-clipped':(node.clippedStart ? 'start ' : '')+(node.clippedEnd ? 'end' : '')
              }));
            }

            // Milestone marker dot (r=6 for documented, diamond for provisional)
            if (quiet) link.appendChild(svg('rect',{x:node.x-4,y:node.y-4,width:8,height:8,fill:'#fffdf8',stroke:'#6b645a','stroke-width':1.5}));
            else link.appendChild(svg(stage.status==='provisional' ? 'path' : 'circle',stage.status==='provisional'
              ? {d:'M '+node.x+' '+(node.y-7)+' l 7 7 -7 7 -7 -7 z',fill:'#fff',stroke:lRite.color,'stroke-width':2}
              : {cx:node.x,cy:node.y,r:6,fill:lRite.color,stroke:'#fffdf8','stroke-width':1.8}));

            // Crisp tabular stage key cleanly offset from marker center (> 6px)
            const keyLeft = node.x + 110 > m.width;
            const keyX = node.x + (keyLeft ? -14 : 14);
            const key = svg('text',{
              x:keyX,y:node.y-9,'text-anchor':keyLeft ? 'end' : 'start',
              'font-size':11,'font-weight':700,fill:lRite.ink,'class':'svg-tabular'
            });
            key.textContent = node.key;
            link.appendChild(key);

            // Micro-badges (TEXT / DIFF)
            const keySpan = Math.max(38, Math.ceil(node.key.length * 7.5 + 8));
            let badgeCursor = keyLeft ? node.x - (16 + keySpan) : node.x + (14 + keySpan);
            if (hasText) {
              const bx = keyLeft ? badgeCursor - 36 : badgeCursor;
              link.appendChild(svg('rect',{x:bx,y:node.y-20,width:37,height:15,rx:3,fill:'#e3f3ea',stroke:'#96c7ac','stroke-width':0.9}));
              const pill=svg('text',{x:bx+18.5,y:node.y-8.5,'text-anchor':'middle','font-size':11,'font-weight':700,fill:'#165434'});
              pill.textContent='TEXT'; link.appendChild(pill);
              badgeCursor = keyLeft ? bx - 4 : bx + 41;
            }
            if (hasDiff) {
              const bx = keyLeft ? badgeCursor - 36 : badgeCursor;
              link.appendChild(svg('rect',{x:bx,y:node.y-20,width:36,height:15,rx:3,fill:'#eaf1f8',stroke:'#a8c4df','stroke-width':0.9}));
              const pill=svg('text',{x:bx+18,y:node.y-8.5,'text-anchor':'middle','font-size':11,'font-weight':700,fill:'#1f4870'});
              pill.textContent='DIFF'; link.appendChild(pill);
            }

            // Card typography: year/date + 1-2 line concise title + optional clipped/transition hint
            let ty = node.labelY - 1;
            const dateEl = svg('text',{x:node.labelX+3,y:ty,'font-size':11.5,'font-weight':600,fill:lRite.ink,'class':'svg-tabular'});
            dateEl.textContent = node.dateText;
            link.appendChild(dateEl);
            ty += 16;
            node.labelLines.forEach(function (line) {
              const text=svg('text',{x:node.labelX+3,y:ty,'font-size':13.5,'font-weight':600,fill:'#1d1b17'});
              text.textContent=line;
              link.appendChild(text);
              ty += node.leading;
            });
            if (node.clippedNote) {
              const clipEl = svg('text',{x:node.labelX+3,y:ty,'font-size':11,'font-style':'italic',fill:'#5e5850'});
              clipEl.textContent = node.clippedNote;
              link.appendChild(clipEl);
              ty += 15;
            }
            if (node.changeHint) {
              const hintEl = svg('text',{x:node.labelX+3,y:ty,'font-size':11,fill:'#55504a'});
              hintEl.textContent = '↳ ' + node.changeHint;
              link.appendChild(hintEl);
            }
            drawing.appendChild(link);
          });
        });
        chart.appendChild(drawing);
      }

      function renderAtlasSVG(m) {
        const minX = m.axis.x0 + 4, maxX = m.width - 8, minY = 74;
        const room = placer(minX, maxX, minY);
        room.take(0, 0, m.width, 72);
        room.take(0, 0, m.axis.x0, m.height);
        const nodeBand = new Map();
        const bandById = new Map();
        m.bands.forEach(function (band) {
          bandById.set(band.id, band);
          (band.nodes || []).forEach(function (node) {
            nodeBand.set(node.id, band.id);
            room.take(node.x - 9, node.y - 9, 18, 18);
          });
        });
        // In unfiltered macro Atlas (>24 cross-tradition edges), bundle edges
        // sharing the same (fromBand, toBand) pair into one clean macro bridge
        // + interactive count chip so the diagram stays crisp and compact.
        const macroBundleMode = m.edges.length > 24;
        let drawnEdges = m.edges;
        const atlasBundles = [];
        if (macroBundleMode) {
          const pairBuckets = new Map();
          drawnEdges = [];
          m.edges.forEach(function (edge) {
            if (current.transition && edge.id === current.transition) {
              drawnEdges.push(edge);
              return;
            }
            const fb = nodeBand.get(edge.from) || 'a';
            const tb = nodeBand.get(edge.to) || 'b';
            const bKey = fb + '|' + tb;
            if (!pairBuckets.has(bKey)) pairBuckets.set(bKey, { fb: fb, tb: tb, edges: [] });
            pairBuckets.get(bKey).edges.push(edge);
          });
          pairBuckets.forEach(function (bucket) {
            if (bucket.edges.length === 1) {
              drawnEdges.push(bucket.edges[0]);
              return;
            }
            const sorted = bucket.edges.slice().sort(function (a, b) {
              return (a.fromPoint.x + a.toPoint.x) - (b.fromPoint.x + b.toPoint.x);
            });
            const rep = sorted[Math.floor(sorted.length / 2)];
            const fromB = bandById.get(bucket.fb), toB = bandById.get(bucket.tb);
            const hubStage = rep.fromStage;
            const bundleItems = sorted.map(function (e) {
              return {
                id: e.id, key: e.key, transition: e.transition,
                fromStage: e.fromStage, toStage: e.toStage,
                otherStage: e.toStage, otherKey: m.stageKeys[e.to] || e.to,
                style: e.style
              };
            });
            atlasBundles.push({
              id: 'atlas-' + bucket.fb + '-to-' + bucket.tb,
              hubId: rep.from,
              hubKey: (fromB ? fromB.label : bucket.fb) + ' → ' + (toB ? toB.label : bucket.tb),
              hubStage: { label: (fromB ? fromB.label : bucket.fb) + ' → ' + (toB ? toB.label : bucket.tb), date_label: m.start + '–' + m.end },
              direction: 'out',
              path: rep.path,
              keyLabel: { x: rep.keyLabel.x, y: rep.keyLabel.y },
              edges: bundleItems,
              count: bundleItems.length,
              label: '+' + bundleItems.length + ' links'
            });
          });
        }
        const placeAtlasPill = function (at, pillW, pillH) {
          const halfW = pillW / 2;
          const places = [{ x: Math.max(minX, Math.min(maxX - pillW, at.x - halfW)), y: at.y - pillH / 2 }];
          for (let far = 1; far <= 12; far += 1) {
            for (let turn = 0; turn < 12; turn += 1) {
              places.push({
                x: Math.max(minX, Math.min(maxX - pillW, at.x - halfW + Math.cos(turn * Math.PI / 6) * far * 26)),
                y: at.y - pillH / 2 + Math.sin(turn * Math.PI / 6) * far * 20
              });
            }
          }
          return room.findOrExpand(places, pillW, pillH, at.x - halfW);
        };
        drawnEdges.forEach(function (edge) {
          const pillW = Math.max(42, Math.ceil(edge.key.length * 7.5 + 12));
          const spot = placeAtlasPill(edge.keyLabel, pillW, 18);
          edge.keyLabel = { x: spot.x + pillW / 2, y: spot.y + 10, pillW: pillW };
        });
        const atlasBundlePlacements = atlasBundles.map(function (b) {
          const pillW = Math.max(58, Math.ceil(b.label.length * 6.8 + 14));
          const spot = placeAtlasPill(b.keyLabel, pillW, 18);
          return { bundle: b, x: spot.x, y: spot.y, w: pillW, h: 18 };
        });
        const svgHeight = Math.max(m.height, Math.ceil(room.maxY() + 18));
        const drawing=svg('svg',{viewBox:'0 0 '+m.width+' '+svgHeight,width:m.width,height:svgHeight,'class':'stage-timeline atlas-timeline',role:'group','aria-label':'Multi-rite historical atlas on a proportional year axis'});
        const defs=svg('defs',{});
        const marker=svg('marker',{id:'stage-arrow',viewBox:'0 0 12 12',refX:18,refY:6,markerWidth:10,markerHeight:10,markerUnits:'userSpaceOnUse',orient:'auto'});
        marker.appendChild(svg('path',{d:'M 0 0 L 12 6 L 0 12 z',fill:'#4f4a44'}));
        defs.appendChild(marker);
        drawing.appendChild(defs);

        drawEraBands(drawing, m, svgHeight);
        m.axis.ticks.forEach(function (tick) {
          drawing.appendChild(svg('path',{d:'M '+tick.x+' 50 V '+svgHeight,stroke:'#dfd8cc','stroke-width':1}));
          const label=svg('text',{x:tick.x,y:34,'text-anchor':'middle','font-size':14,'font-weight':600,fill:'#453f38','class':'svg-tabular'});
          label.textContent=String(tick.year);
          drawing.appendChild(label);
        });
        const axisTitle=svg('text',{x:20,y:34,'font-size':13,'font-weight':700,fill:'#453f38'});
        axisTitle.textContent = m.groupBy === 'region' ? 'Geographic regions · shared year scale' : 'Rite families · shared year scale';
        drawing.appendChild(axisTitle);

        m.bands.forEach(function (band, idx) {
          if (band.kind === 'super' || band.kind === 'super-header') {
            drawing.appendChild(svg('rect',{
              x:12,y:band.top,width:m.width-24,height:band.height,
              fill:band.kind === 'super-header' ? band.wash : (idx % 2 === 1 ? 'rgba(48,45,41,0.022)' : 'transparent')
            }));
            drawing.appendChild(svg('path',{d:'M 12 '+band.top+' H '+(m.width-12),stroke:'#cfc7ba','stroke-width':1}));
            drawing.appendChild(svg('rect',{x:12,y:band.top+4,width:4.5,height:Math.max(24,band.height-8),rx:2,fill:band.color}));

            const toggle = svg('a', { href: '#expand-' + band.groupId, 'class': 'atlas-band-toggle', 'aria-label': (band.expanded ? 'Collapse ' : 'Expand ') + band.label });
            toggle.addEventListener('click', function (ev) {
              ev.preventDefault();
              const open = new Set(expandedGroups);
              if (open.has(band.groupId)) open.delete(band.groupId);
              else open.add(band.groupId);
              update({ ...current, open: open.size || isDiscoveryFiltered(current) ? Array.from(open) : null });
            });
            toggle.appendChild(svg('rect',{x:18,y:band.top+4,width:m.axis.x0-28,height:Math.max(30,band.height-8),rx:4,fill:'transparent','class':'atlas-toggle-hit'}));
            const chevron = band.expanded ? '▾ ' : '▸ ';
            const title = svg('text',{x:26,y:band.top+(band.kind==='super-header' ? 21 : 28),'font-size':14,'font-weight':700,fill:band.ink});
            title.textContent = chevron + band.label;
            toggle.appendChild(title);
            const sub = svg('text',{x:26,y:band.top+(band.kind==='super-header' ? 35 : 46),'font-size':11.5,fill:'#5e5850','class':'svg-tabular'});
            sub.textContent = band.activeTraditionCount + ' uses · ' + band.stageCount + ' entries' +
              (band.textCount ? ' · ' + band.textCount + ' text' : '') +
              (band.emptyTraditionCount ? ' (+' + band.emptyTraditionCount + ' empty)' : '');
            toggle.appendChild(sub);
            drawing.appendChild(toggle);
            if (band.kind === 'super') {
              drawing.appendChild(svg('path',{d:'M '+m.axis.x0+' '+band.midY+' H '+m.axis.x1,stroke:band.color,'stroke-opacity':'0.22','stroke-width':1.5}));
            }
          } else {
            // Constituent tradition sub-lane inside an expanded super-lane
            drawing.appendChild(svg('path',{d:'M 24 '+band.top+' H '+(m.width-12),stroke:'#e6dfd3','stroke-width':1}));
            const focusLink = svg('a',{
              href:'#'+new URLSearchParams(timelinePairs({...current,tradition:band.id,lens:'chronicle',pin:[],start:null,end:null}).filter(function (p) { return p[1]; })),
              'class':'atlas-trad-focus','aria-label':'Focus ' + band.label + ' in Chronicle'
            });
            focusLink.addEventListener('click', function (ev) {
              ev.preventDefault();
              update({ ...current, tradition: band.id, lens: 'chronicle', pin: [], start: null, end: null, stage: null, transition: null });
            });
            const lbl = band.label.length > 26 ? band.label.slice(0, 24) + '…' : band.label;
            const title = svg('text',{x:32,y:band.top+22,'font-size':12.5,'font-weight':600,fill:'#2c2925'});
            title.textContent = lbl;
            const fTitle = svg('title',{}); fTitle.textContent = 'Focus ' + band.label + ' in Chronicle';
            focusLink.appendChild(fTitle);
            focusLink.appendChild(title);
            const meta = svg('text',{x:32,y:band.top+37,'font-size':11,fill:'#5e5850'});
            meta.textContent = (band.subregion ? band.subregion.slice(0, 24) + ' · ' : '') + band.stageCount + ' st' + (band.textCount ? ' · TEXT' : '');
            focusLink.appendChild(meta);
            drawing.appendChild(focusLink);
            drawing.appendChild(svg('path',{d:'M '+m.axis.x0+' '+band.midY+' H '+m.axis.x1,stroke:band.color,'stroke-opacity':'0.2','stroke-width':1.2}));
          }
        });

        // Explicit cross-tradition / cross-band transition arcs (clickable non-tabbable paths first, then dots, then single-tab-stop key pills)
        const transitionKeys = svg('g', {'data-layer': 'transition-keys'});
        const atlasBundleLayer = svg('g', {'data-layer': 'continuation-bundles'});
        atlasBundlePlacements.forEach(function (bp) {
          const b = bp.bundle;
          const bGroup = svg('g', { 'class': 'atlas-edge-group', 'aria-hidden': 'true' });
          bGroup.addEventListener('click', function (ev) { ev.preventDefault(); openBundle(b); });
          bGroup.appendChild(svg('path', {
            d: b.path, fill: 'none', stroke: '#2c7a51', 'stroke-width': 2.2,
            'marker-end': 'url(#stage-arrow)', 'class': 'atlas-edge-path'
          }));
          drawing.appendChild(bGroup);
          const chip = svg('a', {
            href: '#bundle-' + encodeURIComponent(b.id),
            'class': 'continuation-bundle-link',
            'data-continuation-bundle': b.id,
            'aria-label': b.hubKey + ': ' + b.count + ' recorded cross-tradition transitions. Activate to inspect.'
          });
          chip.id = 'timeline-chart-bundle-' + b.id;
          chip.addEventListener('click', function (ev) { ev.preventDefault(); openBundle(b); });
          const bTitle = svg('title', {});
          bTitle.textContent = b.hubKey + ' (' + b.count + ' transitions)';
          chip.appendChild(bTitle);
          chip.appendChild(svg('rect', {
            x: bp.x, y: bp.y, width: bp.w, height: bp.h, rx: 9,
            fill: '#eef6f1', stroke: '#2c7a51', 'stroke-width': 1.1
          }));
          const txt = svg('text', {
            x: bp.x + bp.w / 2, y: bp.y + 12.5, 'text-anchor': 'middle',
            'font-size': 11, 'font-weight': 700, fill: '#1d5739', 'class': 'svg-tabular'
          });
          txt.textContent = b.label;
          chip.appendChild(txt);
          atlasBundleLayer.appendChild(chip);
        });
        drawnEdges.forEach(function (edge) {
          const linkAttrs = {
            href:'#'+new URLSearchParams(timelinePairs({...current,stage:null,transition:edge.id}).filter(function (p) { return p[1]; })),
            'aria-label':edge.key+' '+M.say(edge.transition.kind)+': '+edge.transition.summary+'; '+edge.style.label
          };
          const edgeGroup = svg('g', { 'class': 'atlas-edge-group', 'aria-hidden': 'true' });
          edgeGroup.addEventListener('click', function (ev) { ev.preventDefault(); select('transition', edge.id); });
          edgeGroup.appendChild(svg('path',{
            d:edge.path,fill:'none',stroke:edge.crossTradition ? '#2c7a51' : '#58524b',
            'stroke-width':edge.crossTradition ? 1.8 : 1.4,'stroke-dasharray':edge.style.dash,
            'marker-end':'url(#stage-arrow)','data-transition':edge.id,'class':'atlas-edge-path'
          }));
          const keyLink = svg('a', { ...linkAttrs, 'class': 'atlas-key-link' });
          keyLink.id = 'timeline-chart-transition-' + edge.id;
          if (current.transition === edge.id) {
            edgeGroup.setAttribute('data-hot', 'true');
            keyLink.setAttribute('aria-current', 'true');
          }
          keyLink.addEventListener('click', function (ev) { ev.preventDefault(); select('transition', edge.id); });
          const setHot = function (hot) {
            if (hot) {
              edgeGroup.setAttribute('data-hot', 'true');
              keyLink.setAttribute('data-hot', 'true');
            } else if (current.transition !== edge.id) {
              edgeGroup.removeAttribute('data-hot');
              keyLink.removeAttribute('data-hot');
            }
          };
          edgeGroup.addEventListener('mouseenter', function () { setHot(true); });
          edgeGroup.addEventListener('mouseleave', function () { setHot(false); });
          keyLink.addEventListener('mouseenter', function () { setHot(true); });
          keyLink.addEventListener('mouseleave', function () { setHot(false); });
          keyLink.addEventListener('focus', function () { setHot(true); });
          keyLink.addEventListener('blur', function () { setHot(false); });
          const title = svg('title', {});
          title.textContent = edge.key + ' · ' + edge.transition.summary + ' · ' + edge.style.label;
          keyLink.appendChild(title);
          const pillW = edge.keyLabel.pillW || Math.max(42, Math.ceil(edge.key.length * 7.5 + 12));
          keyLink.appendChild(svg('rect',{x:edge.keyLabel.x - pillW / 2,y:edge.keyLabel.y-10,width:pillW,height:16,rx:8,fill:'#fffdf8',stroke:'#2c7a51','stroke-width':0.9}));
          const kText = svg('text',{x:edge.keyLabel.x,y:edge.keyLabel.y+2,'text-anchor':'middle','font-size':11,'font-weight':700,fill:'#1d5739','data-transition-key':edge.id,'class':'svg-tabular'});
          kText.textContent = edge.key;
          keyLink.appendChild(kText);
          transitionKeys.appendChild(keyLink);
          drawing.appendChild(edgeGroup);
        });

        // Plot compact milestone dots across all bands
        m.bands.forEach(function (band) {
          (band.nodes || []).forEach(function (node) {
            const stage = node.stage;
            const nRite = riteOf(stage.tradition_id);
            const link = svg('a',{
              href:'#'+new URLSearchParams(timelinePairs({...current,stage:stage.id,transition:null}).filter(function (p) { return p[1]; })),
              'data-stage':stage.id,'aria-label':stage.label+'; '+stage.date_label+'; '+M.say(stage.status)+(M.isChurchEvent(stage) ? '; '+M.partsLine(stage) : '; '+M.say(stage.text_coverage))
            });
            link.id = 'timeline-chart-stage-' + stage.id;
            if (current.stage === stage.id) link.setAttribute('aria-current', 'true');
            link.addEventListener('click', function (ev) { ev.preventDefault(); select('stage', stage.id); });
            const trad = byTradition.get(stage.tradition_id);
            const tip = svg('title', {});
            tip.textContent = node.key + ' · ' + stage.date_label + ' · ' + stage.label + (trad ? ' (' + trad.label + ')' : '') +
              (node.hasText ? ' [TEXT]' : '') + (node.hasDiff ? ' [DIFF]' : '') + (M.isChurchEvent(stage) ? ' · ' + M.partsLine(stage) : '');
            link.appendChild(tip);

            if (stage.start_year !== stage.end_year) {
              link.appendChild(svg('path',{
                d:'M '+node.xStart+' '+node.y+' H '+node.xEnd,
                fill:'none',stroke:nRite.color,'stroke-opacity':'0.55','stroke-width':1.5,'stroke-dasharray':'3 2',
                'data-date-range':'date-uncertainty','data-date-clipped':(node.clippedStart ? 'start ' : '')+(node.clippedEnd ? 'end' : '')
              }));
            }
            const isSel = current.stage === stage.id;
            if (M.isChurchEvent(stage)) link.appendChild(svg('rect',{x:node.x-3.5,y:node.y-3.5,width:7,height:7,fill:'#fffdf8',stroke:isSel ? '#1d1b17' : '#6b645a','stroke-width':isSel ? 2 : 1.4}));
            else link.appendChild(svg(stage.status === 'provisional' ? 'path' : 'circle', stage.status === 'provisional'
              ? {d:'M '+node.x+' '+(node.y-6)+' l 6 6 -6 6 -6 -6 z',fill:'#fffdf8',stroke:nRite.color,'stroke-width':1.8}
              : {cx:node.x,cy:node.y,r:isSel ? 6 : 5,fill:nRite.color,stroke:isSel ? '#1d1b17' : '#fffdf8','stroke-width':isSel ? 2 : 1.3}));
            if (node.hasText) {
              link.appendChild(svg('circle',{cx:node.x+4.5,cy:node.y-5,r:2.3,fill:'#165434',stroke:'#fffdf8','stroke-width':0.7}));
            } else if (node.hasDiff) {
              link.appendChild(svg('circle',{cx:node.x+4.5,cy:node.y-5,r:2.3,fill:'#1f4870',stroke:'#fffdf8','stroke-width':0.7}));
            }
            drawing.appendChild(link);
          });
        });
        drawing.appendChild(transitionKeys);
        drawing.appendChild(atlasBundleLayer);
        chart.appendChild(drawing);
      }

      function renderMatrixView() {
        if (!matrixHost) return;
        T.clear(matrixHost);
        const summary = M.matrixSummary(history, taxonomy, {
          includeProvisional: current.leads, hideChurchEvents: current.events === '0',
          textStages: textStageSet,
          diffStages: diffStageSet
        });
        if (!summary) {
          matrixHost.appendChild(T.el('p', 'panel-note', 'Rite × Region matrix metadata is not carried in this projection.'));
          return;
        }
        matrixHost.appendChild(T.el('p', 'matrix-intro',
          'Open a number to see those traditions on one year scale. The line just above the table names the places. In each cell: traditions, then dated books and acts, then those with a checked text (green dot).'));

        const scrollWrap = T.el('div', 'matrix-scroll');
        const table = T.el('table', 'matrix-table');
        const thead = T.el('thead', null);
        const headRow = T.el('tr', null);
        headRow.appendChild(T.el('th', 'matrix-corner', 'Rite family \\ Region'));
        const heads = [];
        summary.cols.forEach(function (col) {
          const th = T.el('th', 'matrix-col-head');
          const btn = T.el('button', 'matrix-axis-btn', col.label);
          heads.push(btn);
          btn.type = 'button';
          btn.setAttribute('title', 'Filter Atlas by ' + col.label + ' (' + summary.colTotals[col.id].traditions + ' traditions)');
          btn.addEventListener('click', function () {
            update({ ...current, by: '', open: null, rite: '', region: col.id, subregion: '', tradition: 'all', pin: [], lens: 'atlas', start: null, end: null, stage: null, transition: null });
          });
          th.appendChild(btn);
          th.appendChild(T.el('span', 'matrix-axis-total', String(summary.colTotals[col.id].traditions)));
          headRow.appendChild(th);
        });
        headRow.appendChild(T.el('th', 'matrix-total-head', 'Total'));
        thead.appendChild(headRow);
        table.appendChild(thead);

        // It stands above the table, so nothing below it moves out of view, and the table is one
        // Tab stop: arrows move between cells, Shift+Tab goes back to these places.
        const subDrawer = T.el('div', 'matrix-subregions');
        subDrawer.id = 'matrix-places';
        subDrawer.appendChild(T.el('p', 'matrix-sub-head', 'Move to a number to see its places.'));
        const grid = [];
        const reach = function (btn, row, column) {
          (grid[row] = grid[row] || [])[column] = btn;
          btn.tabIndex = row === 1 && column === 0 ? 0 : -1;
          btn.addEventListener('focus', function () {
            grid.forEach(function (line) { line.forEach(function (b) { b.tabIndex = b === btn ? 0 : -1; }); });
          });
          btn.addEventListener('keydown', function (event) {
            const move = { ArrowRight: [0, 1], ArrowLeft: [0, -1], ArrowDown: [1, 0], ArrowUp: [-1, 0] }[event.key];
            const line = event.key === 'Home' ? 0 : event.key === 'End' ? grid[row].length - 1 : -1;
            let r = row, c = column;
            if (!move && line < 0) return;
            event.preventDefault();
            if (!move) {
              const across = grid[row].filter(Boolean);
              across[line ? across.length - 1 : 0].focus(); return;
            }
            do { r += move[0]; c += move[1]; } while (grid[r] && c >= 0 && c < 40 && !grid[r][c]);
            if (grid[r] && grid[r][c]) grid[r][c].focus();
          });
        };

        heads.forEach(function (btn, index) { reach(btn, 0, index + 1); });
        const tbody = T.el('tbody', null);
        summary.rows.forEach(function (row, rowIndex) {
          const tr = T.el('tr', null);
          const th = T.el('th', 'matrix-row-head');
          if (th.style) th.style.setProperty('--row-color', row.color || '#2c7a51');
          const rBtn = T.el('button', 'matrix-axis-btn', row.label);
          rBtn.type = 'button';
          rBtn.addEventListener('click', function () {
            update({ ...current, by: '', open: [row.id], rite: row.id, region: '', subregion: '', tradition: 'all', pin: [], lens: 'atlas', start: null, end: null, stage: null, transition: null });
          });
          reach(rBtn, rowIndex + 1, 0);
          th.appendChild(rBtn);
          tr.appendChild(th);

          summary.cols.forEach(function (col, colIndex) {
            const cell = summary.cells[row.id][col.id];
            const td = T.el('td', 'matrix-cell' + (cell.traditionIds.length ? ' matrix-cell-active' : ' matrix-cell-empty'));
            if (!cell.traditionIds.length) {
              td.appendChild(T.el('span', 'matrix-dash', '—'));
            } else {
              const heat = summary.maxStages ? Math.min(18, Math.max(5, Math.round((cell.stages / summary.maxStages) * 18))) : 8;
              const btn = T.el('button', 'matrix-cell-btn');
              btn.type = 'button';
              if (btn.style) {
                btn.style.setProperty('--cell-color', row.color || '#2c7a51');
                btn.style.setProperty('--cell-heat', heat + '%');
              }
              btn.setAttribute('aria-label', row.label + ' in ' + col.label + ': ' + cell.traditionIds.length + ' traditions, ' + cell.stages + ' states, ' + cell.textStages + ' with original text');
              btn.appendChild(T.el('span', 'matrix-cell-trads', String(cell.traditionIds.length)));
              btn.appendChild(T.el('span', 'matrix-cell-stages', cell.stages + ' st'));
              if (cell.textStages > 0) {
                btn.appendChild(T.el('span', 'matrix-cell-text', '● ' + cell.textStages));
              }
              btn.addEventListener('click', function () {
                if (cell.traditionIds.length === 1) {
                  update({ ...current, rite: row.id, region: col.id, subregion: '', tradition: cell.traditionIds[0], pin: [], lens: 'chronicle', start: null, end: null, stage: null, transition: null });
                } else {
                  update({ ...current, by: '', open: [row.id], rite: row.id, region: col.id, subregion: '', tradition: 'all', pin: [], lens: 'atlas', start: null, end: null, stage: null, transition: null });
                }
              });
              reach(btn, rowIndex + 1, colIndex + 1);
              btn.setAttribute('aria-describedby', 'matrix-places');
              const showPlaces = function () {
                const subList = Object.values(cell.subregions || {}).sort(function (a, b) { return b.stages - a.stages || a.label.localeCompare(b.label); });
                T.clear(subDrawer);
                subDrawer.appendChild(T.el('p', 'matrix-sub-head', row.label + ' × ' + col.label + ' — ' + cell.traditionIds.length + ' traditions, ' + cell.stages + ' books and acts'));
                if (subList.length) {
                  const chipWrap = T.el('div', 'matrix-sub-chips');
                  subList.forEach(function (sub) {
                    const sBtn = T.el('button', 'matrix-sub-chip', sub.label + ' (' + sub.traditions + ' · ' + sub.stages + ' st)');
                    sBtn.type = 'button';
                    sBtn.addEventListener('click', function () {
                      update({ ...current, by: '', open: [row.id], rite: row.id, region: col.id, subregion: sub.label, tradition: 'all', pin: [], lens: 'atlas', start: null, end: null, stage: null, transition: null });
                    });
                    chipWrap.appendChild(sBtn);
                  });
                  subDrawer.appendChild(chipWrap);
                }
              };
              btn.addEventListener('mouseenter', showPlaces);
              btn.addEventListener('focus', showPlaces);
              td.appendChild(btn);
            }
            tr.appendChild(td);
          });

          const tot = summary.rowTotals[row.id];
          const totTd = T.el('td', 'matrix-row-total');
          totTd.appendChild(T.el('span', 'matrix-cell-trads', String(tot.traditions)));
          totTd.appendChild(T.el('span', 'matrix-cell-stages', tot.stages + ' st'));
          tr.appendChild(totTd);
          tbody.appendChild(tr);
        });
        table.appendChild(tbody);
        scrollWrap.appendChild(table);
        matrixHost.appendChild(subDrawer);
        matrixHost.appendChild(scrollWrap);
      }

      function update(state, replace) {
        activeBundle = null;
        current = state;
        if (replace && typeof T.replaceHash === 'function') T.replaceHash(timelinePairs(state));
        else T.writeHash(timelinePairs(state));
        render(state);
      }

      function render(state) {
        current = {
          rite: '', region: '', subregion: '', q: '', text: false, pin: [], lens: null,
          ...state
        };
        if (!Array.isArray(current.pin)) current.pin = [];
        atlasGroupBy = current.by === 'region' ? 'region' : 'rite';
        expandedGroups = new Set(Array.isArray(current.open) ? current.open : []);
        // A link never settles the layout for another reader's screen. The list may be asked for
        // anywhere; the wide chart, only by the reader who has this screen before them.
        const asked = current.presentation === 'list' ? 'list' : (chosenLayout || defaultPresentation);
        presentation.value = asked;
        current.presentation = asked === 'list' && defaultPresentation === 'chart' ? 'list' : null;

        // Sync discovery controls from state (so Back/Forward always stays coherent)
        pillButtons.forEach(function (entry) {
          entry.button.setAttribute('aria-pressed', entry.id === (current.rite || '') ? 'true' : 'false');
        });
        if (regionControl) regionControl.value = current.region || '';
        populateSubregions(current.region || '', current.subregion || '');
        if (searchControl && searchControl.value !== (current.q || '')) searchControl.value = current.q || '';
        if (hasTextControl) hasTextControl.checked = Boolean(current.text);
        // A link to a Church event shows it, whatever the switch says.
        if (current.events && byStage.has(current.stage) && M.isChurchEvent(byStage.get(current.stage))) current.events = '';
        if (eventControl) eventControl.checked = !current.events;
        if (moreSummary) {
          const activeOpts = (current.rite ? 1 : 0) + (current.region ? 1 : 0) + (current.subregion ? 1 : 0) +
            ((current.q && current.q.trim()) ? 1 : 0) + (current.leads ? 1 : 0) + (current.text ? 1 : 0) +
            (current.events ? 1 : 0) + ((current.pin && current.pin.length) ? 1 : 0);
          moreSummary.textContent = activeOpts ? 'Filters & compare (' + activeOpts + ')' : 'Filters & compare';
        }

        if (!current.tradition) {
          const selectedTransition = byTransition.get(current.transition);
          const selected = byStage.get(current.stage) || (selectedTransition && byStage.get(selectedTransition.to_stage));
          if (selected) {
            current.tradition = selected.tradition_id;
          } else if (current.pin.length) {
            current.tradition = current.pin[0];
          } else if (isDiscoveryFiltered(current) || current.lens === 'atlas') {
            const matched = matchingTraditions(current);
            current.tradition = matched.length === 1 ? matched[0].id : 'all';
          } else {
            current.tradition = history.default_tradition_id ||
              (history.traditions.find(function (t) { return history.stages.some(function (s) { return s.tradition_id === t.id && s.status === 'documented'; }); }) || history.traditions[0]).id;
          }
        }

        // Resolve active lens cleanly
        if (current.lens === 'matrix' && taxonomy) {
          activeLens = 'matrix';
        } else if (current.lens === 'atlas' && taxonomy) {
          activeLens = 'atlas';
        } else if (current.lens === 'chronicle') {
          activeLens = 'chronicle';
        } else if (current.tradition === 'all' && !current.pin.length && taxonomy && history.traditions.length > 2) {
          activeLens = 'atlas';
        } else {
          activeLens = 'chronicle';
        }

        if (lensChronicleBtn) lensChronicleBtn.setAttribute('aria-pressed', activeLens === 'chronicle' ? 'true' : 'false');
        if (lensAtlasBtn) lensAtlasBtn.setAttribute('aria-pressed', activeLens === 'atlas' ? 'true' : 'false');
        if (lensMatrixBtn) lensMatrixBtn.setAttribute('aria-pressed', activeLens === 'matrix' ? 'true' : 'false');

        // Years arrive in either order, and one of them is enough.
        const oneYear = (current.start === null) !== (current.end === null);
        if (current.start !== null && current.end !== null && current.end < current.start) {
          [current.start, current.end] = [current.end, current.start];
        }
        if (current.start !== null && current.start === current.end) { current.start -= 5; current.end += 5; }
        if (oneYear) {
          const bounds = dateBounds(current.tradition, false, current);
          if (current.start === null) current.start = Math.min(bounds.start, current.end - 50);
          else current.end = Math.max(bounds.end, current.start + 50);
        } else if (current.start === null) {
          const bounds = dateBounds(current.tradition, false, current);
          current.start = bounds.start;
          current.end = bounds.end;
          if (current.tradition !== 'all' && !current.pin.length && current.end - current.start > 600) {
            current.start = current.end - 600;
            const selected = byStage.get(current.stage);
            if (selected && Number.isFinite(selected.start_year) && selected.end_year < current.start) {
              current.start = Math.floor(selected.start_year / 50) * 50;
              current.end = Math.max(current.start + 600, Math.ceil(selected.end_year / 50) * 50);
            }
          }
          current.fitted = { start: current.start, end: current.end };
        }
        const isFiltered = isDiscoveryFiltered(current);
        const scopedTradIds = scopeTraditionIds(current);
        const options = { start: current.start, end: current.end, includeProvisional: current.leads, hideChurchEvents: current.events === '0', width: 1320, selectedTransitionId: current.transition || null };
        if (current.pin.length) options.traditions = current.pin;
        else if (current.tradition !== 'all') options.tradition = current.tradition;
        else if (isFiltered) options.traditions = matchingTraditions(current).map(function (t) { return t.id; });

        if (activeLens === 'atlas' && presentation.value === 'chart') {
          const matchedT = options.traditions ? options.traditions : null;
          // Auto-expand when filtered to a single rite/region bucket
          if (isFiltered && !Array.isArray(current.open) && taxonomy) {
            const matchedObjs = matchingTraditions(current);
            const gids = Array.from(new Set(matchedObjs.map(function (t) {
              return atlasGroupBy === 'region' ? regionOf(t.id) : riteOf(t.id).id;
            }).filter(Boolean)));
            if (gids.length === 1) expandedGroups = new Set(gids);
          }
          model = M.atlasLayout(history, {
            taxonomy: taxonomy, groupBy: atlasGroupBy, traditions: matchedT,
            expandedGroups: expandedGroups, start: current.start, end: current.end,
            includeProvisional: current.leads, hideChurchEvents: current.events === '0', width: 1320,
            textStages: textStageSet, diffStages: diffStageSet
          });
        } else {
          model = M.railLayout(history, options);
        }

        ['timeline-start','timeline-end','timeline-apply','timeline-all-years','timeline-local-years','timeline-earlier','timeline-later','timeline-zoom-in','timeline-zoom-out'].forEach(function (id) {
          document.getElementById(id).disabled = model.start === null;
        });
        populateTraditionSelect(current.tradition, current);
        traditionControl.value = current.tradition;
        startControl.value = current.start === null ? '' : String(current.start);
        endControl.value = current.end === null ? '' : String(current.end);
        leadControl.checked = current.leads;
        T.clear(chart); T.clear(list);

        const activeTradSet = scopedTradIds ? new Set(scopedTradIds) : null;
        const scopedStages = history.stages.filter(function (s) {
          return !activeTradSet || activeTradSet.has(s.tradition_id);
        });
        const scopedIds = new Set(scopedStages.map(function (s) { return s.id; }));
        const churchEvents = scopedStages.filter(function (s) { return s.status === 'documented' && M.isChurchEvent(s); }).length;
        const documented = history.transitions.filter(function (t) { return t.status === 'documented' && scopedIds.has(t.to_stage) && !M.isChurchEvent(byStage.get(t.to_stage)); });
        const substantive = documented.filter(function (t) { return t.kind !== 'witness-succession'; }).length;
        const unchangedLater = documented.length - substantive;
        tally.textContent = model.counts.documented + (model.counts.documented === 1 ? ' book or act' : ' books and acts') + ' shown by a source · ' +
          substantive + (substantive === 1 ? ' change' : ' changes') + ' between them · ' +
          unchangedLater + (unchangedLater === 1 ? ' later book' : ' later books') + ' with no change shown · ' +
          model.counts.provisional + (model.counts.provisional === 1 ? ' entry' : ' entries') + ' not yet confirmed.' +
          (churchEvents ? ' ' + churchEvents + (churchEvents === 1 ? ' of them is an act' : ' of them are acts') + ' of Church government, not a change to the Mass.' : '');

        const emptyNote = model.mode === 'atlas' && model.hiddenEmptyTraditions > 0
          ? ' ' + model.hiddenEmptyTraditions + ' traditions with nothing dated in these years are left out.'
          : '';
        status.textContent = (current.start === null ? 'Nothing here has a year; see the entries without a date below. ' : 'Showing ' + current.start + '–' + current.end + ': ') +
          model.counts.visible + ' dated books and acts; ' + model.counts.outsideWindow + ' more outside these years.' + emptyNote +
          ' A bracket shows how sure the date is, not how long a book was used.' + (current.events && churchEvents ? ' Church events are hidden.' : '');

        const hasVisibleContent = model.mode === 'atlas' ? model.bands.length > 0 : model.lanes.length > 0;
        if (!hasVisibleContent) {
          status.textContent = (current.tradition === 'all' && isFiltered)
            ? 'No traditions match the active rite, region, search, or text filters.'
            : 'We have no tradition with this address: ' + current.tradition;
        }

        renderCompareOrAtlasBar();
        renderErasAndMinimap(scopedStages.filter(function (s) { return !(current.events && M.isChurchEvent(s)); }));

        fillList = function () {
          const listModel = model.lanes ? model : M.railLayout(history, options);
          const listFragment = batchHost(list);
          listModel.lanes.forEach(function (lane) {
            if (!lane.nodes.length && listModel.lanes.length > 1) return;
            const section = T.el('section', 'timeline-list-lane');
            section.appendChild(T.el('h3', null, lane.label));
            section.appendChild(bidiEl('p', 'panel-note', lane.tradition.scope));
            if (lane.tradition.coverage_note) section.appendChild(bidiEl('p', 'panel-note', lane.tradition.coverage_note));
            lane.nodes.forEach(function (node) { section.appendChild(readingCard(node.stage)); });
            listFragment.appendChild(section);
          });
          flushBatch(list, listFragment);
        };
        if (presentation.value === 'list') {
          fillList();
        } else if (activeLens === 'matrix') {
          renderMatrixView();
        } else if (model.mode === 'atlas') {
          renderAtlasSVG(model);
        } else {
          renderChronicleSVG(model);
        }

        chart.setAttribute('aria-busy', 'false');
        const showMatrix = presentation.value === 'chart' && activeLens === 'matrix';
        chart.hidden = presentation.value === 'list' || showMatrix;
        list.hidden = presentation.value !== 'list';
        if (matrixHost) matrixHost.hidden = !showMatrix;

        [['timeline-unpositioned-list', model.unpositioned], ['timeline-provisional-list', model.provisional]].forEach(function (pair) {
          const host = document.getElementById(pair[0]); T.clear(host);
          if (!pair[1].length) host.appendChild(T.el('p', 'panel-note', 'None recorded in this selection.'));
          pair[1].forEach(function (stage) { host.appendChild(readingCard(stage, pair[0])); });
        });

        const gaps = document.getElementById('timeline-gaps'); T.clear(gaps);
        gaps.appendChild(T.el('h3', null, 'What this history does not yet establish'));
        const selectedGaps = history.gaps.filter(function (g) {
          return !activeTradSet || activeTradSet.has(g.tradition_id);
        });
        selectedGaps.forEach(function (gap) {
          const section = T.el('section', 'timeline-gap');
          section.appendChild(T.el('h4', null, gap.period));
          section.appendChild(bidiEl('p', null, gap.missing));
          section.appendChild(bidiEl('p', null, gap.consequence));
          section.appendChild(bidiEl('p', 'panel-note', 'Next source to examine: ' + gap.next_source));
          gaps.appendChild(section);
        });
        if (!selectedGaps.length) gaps.appendChild(T.el('p', 'panel-note', 'No specific gap is listed for this selection. This does not establish complete coverage.'));
        showDetail();
        centerSelectedInChart();
      }

      // Paper: a chart too tall for one sheet gives way to the list of the same books.
      if (typeof window.addEventListener === 'function') {
        window.addEventListener('beforeprint', function () {
          if (chart.hidden || !model || model.height <= model.width * 0.62) return;
          chart.setAttribute('data-print', 'list');
          fillList(); list.hidden = false;
        });
        window.addEventListener('afterprint', function () {
          if (!chart.getAttribute('data-print')) return;
          chart.removeAttribute('data-print');
          T.clear(list); list.hidden = true;
        });
      }

      function centerSelectedInChart() {
        if (!current || (!current.stage && !current.transition) || chart.hidden || !model) return;
        if (typeof chart.clientWidth !== 'number' || typeof chart.scrollWidth !== 'number') return;
        let targetX = null, targetY = null;
        if (current.stage) {
          const buckets = model.lanes || model.bands || [];
          for (let i = 0; i < buckets.length; i += 1) {
            const nodes = buckets[i].nodes || [];
            for (let j = 0; j < nodes.length; j += 1) {
              if (nodes[j].id === current.stage) {
                targetX = Number.isFinite(nodes[j].labelX) ? nodes[j].labelX + ((nodes[j].cardWidth || 180) / 2) : nodes[j].x;
                targetY = nodes[j].y;
                break;
              }
            }
            if (targetX !== null) break;
          }
        } else if (current.transition && Array.isArray(model.edges)) {
          const edge = model.edges.find(function (e) { return e.id === current.transition; });
          if (edge && edge.keyLabel) { targetX = edge.keyLabel.x; targetY = edge.keyLabel.y; }
        }
        if (targetX === null) return;
        const stillness = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        const align = function () {
          if (chart.scrollWidth > chart.clientWidth) {
            const desiredLeft = Math.max(0, Math.min(chart.scrollWidth - chart.clientWidth, Math.round(targetX - chart.clientWidth / 2)));
            if (typeof chart.scrollTo === 'function') chart.scrollTo({ left: desiredLeft, behavior: stillness ? 'auto' : 'smooth' });
            else chart.scrollLeft = desiredLeft;
          }
          if (targetY !== null && chart.scrollHeight > chart.clientHeight) {
            const visibleTop = chart.scrollTop, visibleBot = chart.scrollTop + chart.clientHeight;
            if (targetY < visibleTop + 40 || targetY > visibleBot - 60) {
              const desiredTop = Math.max(0, Math.min(chart.scrollHeight - chart.clientHeight, Math.round(targetY - chart.clientHeight * 0.35)));
              chart.scrollTop = desiredTop;
            }
          }
        };
        if (typeof requestAnimationFrame === 'function') requestAnimationFrame(align);
        else align();
      }

      document.getElementById('timeline-filter').addEventListener('submit', function (event) {
        event.preventDefault();
        const year = function (control) { return control.value === '' ? null : Number(control.value); };
        const first = year(startControl), last = year(endControl);
        if ([first, last].some(function (y) { return y !== null && !Number.isInteger(y); })) {
          status.textContent = 'Enter whole years. One year alone is enough.'; return;
        }
        const swap = first !== null && last !== null && last < first;
        update({ ...current, tradition: traditionControl.value, start: swap ? last : first, end: swap ? first : last, leads: leadControl.checked });
      });
      traditionControl.addEventListener('change', function () {
        const val = traditionControl.value;
        const nextLens = val === 'all' && taxonomy ? 'atlas' : 'chronicle';
        update({ ...current, tradition: val, pin: [], lens: nextLens, start: null, end: null, stage: null, transition: null });
      });
      leadControl.addEventListener('change', function () { update({ ...current, leads: leadControl.checked }); });
      if (eventControl) eventControl.addEventListener('change', function () { update({ ...current, events: eventControl.checked ? '' : '0' }); });
      presentation.addEventListener('change', function () {
        chosenLayout = presentation.value === 'chart' ? 'chart' : null;
        update({ ...current, presentation: presentation.value === 'list' && defaultPresentation === 'chart' ? 'list' : null });
      });
      document.getElementById('timeline-all-years').addEventListener('click', function () { update({ ...current, ...dateBounds(current.tradition, true, current) }); });
      document.getElementById('timeline-local-years').addEventListener('click', function () { update({ ...current, ...dateBounds(current.tradition, false, current) }); });
      [['timeline-earlier', -1], ['timeline-later', 1]].forEach(function (pair) {
        document.getElementById(pair[0]).addEventListener('click', function () {
          const step = Math.max(1, Math.round((current.end - current.start) / 2)) * pair[1];
          update({ ...current, start: current.start + step, end: current.end + step });
        });
      });
      [['timeline-zoom-in', 0.5], ['timeline-zoom-out', 2]].forEach(function (pair) {
        document.getElementById(pair[0]).addEventListener('click', function () {
          const span = Math.max(10, Math.round((current.end - current.start) * pair[1])), center = (current.end + current.start) / 2;
          update({ ...current, start: Math.floor(center - span / 2), end: Math.ceil(center + span / 2) });
        });
      });
      T.onHashChange(function (params) { render(timelineState(params)); revealSelection(); });
      render(timelineState(T.readHash())); revealSelection();
    } catch(error) {
      T.doneBootstrapping(); T.clear(chart); chart.setAttribute('aria-busy','false');
      status.textContent='Historical timeline unavailable: '+String(error.message || error);
    }
  }

  const catalogueMode = new URLSearchParams(window.location.search).get('view') === 'catalogue';
  const overviewMode = new URLSearchParams(window.location.search).get('view') === 'overview';
  const requestedView = new URLSearchParams(window.location.search).get('view');
  const KNOWN_VIEWS = new Set(['time', 'books', 'churches', 'connections', 'timeline', 'map', 'catalogue', 'overview']);
  const legacyMapAddress = !requestedView && (new URLSearchParams(window.location.search).has('slice') || T.readHash().has('station') || T.readHash().has('unit'));
  // The Mass pages (mass.js) are the front of this reader. The year line keeps
  // `?view=timeline` and every bare link that names one of its own choices.
  const massPage = window.MassPages && !legacyMapAddress ? window.MassPages.wanted(requestedView, T.readHash()) : null;
  const timelineMode = !massPage && (requestedView === 'timeline' || requestedView === 'time' || (!requestedView && !legacyMapAddress));
  const changesNav = document.getElementById('history-changes-link');
  const booksNav = document.getElementById('history-books-link');
  const churchesNav = document.getElementById('history-churches-link');
  const connectionsNav = document.getElementById('history-connections-link');
  if (changesNav) changesNav.href = historyURL('time');
  if (booksNav) booksNav.href = historyURL('books');
  if (churchesNav) churchesNav.href = historyURL('churches');
  if (connectionsNav) connectionsNav.href = historyURL('connections');
  const timelineNav=document.getElementById('history-timeline-link');
  if (timelineNav) timelineNav.href=historyURL('timeline');
  const mapLink = document.getElementById('history-map-link');
  const catalogueNav = document.getElementById('history-catalogue-link');
  if (mapLink) mapLink.href = historyURL('map');
  if (catalogueNav) catalogueNav.href = historyURL('catalogue');
  const overviewNav = document.getElementById('history-overview-link');
  const overviewScope = document.getElementById('map-overview-link');
  if (overviewScope) overviewScope.href = historyURL('overview');
  if (overviewNav) overviewNav.href = historyURL('overview');
  const studyBar = document.getElementById('history-study-bar');
  const studyTimelineNav = document.getElementById('history-study-timeline-link');
  const studyOverviewNav = document.getElementById('history-study-overview-link');
  const studyCatalogueNav = document.getElementById('history-study-catalogue-link');
  const studyMapNav = document.getElementById('history-study-map-link');
  if (studyTimelineNav) studyTimelineNav.href = historyURL('timeline');
  if (studyOverviewNav) studyOverviewNav.href = historyURL('overview');
  if (studyCatalogueNav) studyCatalogueNav.href = historyURL('catalogue');
  if (studyMapNav) studyMapNav.href = historyURL('map');
  const studyPairs = [
    [timelineNav, studyTimelineNav],
    [overviewNav, studyOverviewNav],
    [catalogueNav, studyCatalogueNav],
    [mapLink, studyMapNav]
  ];
  const allViewLinks = [
    changesNav, booksNav, churchesNav, connectionsNav,
    timelineNav, mapLink, overviewNav, catalogueNav,
    studyTimelineNav, studyOverviewNav, studyCatalogueNav, studyMapNav
  ];
  const markCurrentNav = function (active) {
    const studyMatch = studyPairs.find(function (pair) { return pair[0] && pair[0] === active; });
    const studyPeer = studyMatch ? studyMatch[1] : null;
    allViewLinks.forEach(function (node) {
      if (!node) return;
      if (node === active || (studyPeer && node === studyPeer)) node.setAttribute('aria-current', 'page');
      else node.removeAttribute('aria-current');
    });
    if (studyBar) studyBar.hidden = !studyMatch;
  };
  markCurrentNav(null);
  if (requestedView && !KNOWN_VIEWS.has(requestedView)) {
    document.getElementById('historical-map').hidden = true;
    document.getElementById('catalogue').hidden = true;
    document.getElementById('timeline').hidden = true;
    const massHost = document.getElementById('mass');
    if (massHost) massHost.hidden = true;
    T.doneBootstrapping();
    const message = 'Unknown view “' + requestedView + '”. Choose one of the views in the navigation bar to browse this history.';
    const banner = document.getElementById('banner');
    if (banner) { banner.textContent = message; banner.hidden = false; }
    const reading = document.getElementById('reading');
    if (reading) {
      const panel = T.el('section', 'panel');
      panel.id = 'history-unknown-view';
      panel.setAttribute('role', 'status');
      panel.appendChild(T.el('h2', 'panel-title', 'View not recognized'));
      panel.appendChild(T.el('p', null, message));
      const links = T.el('p', null);
      [['Through time', 'time'], ['Every book by year', 'timeline'], ['Map of the rites', 'map'], ['All sources', 'catalogue']].forEach(function (pair, idx) {
        if (idx) links.appendChild(T.el('span', null, ' · '));
        const a = T.el('a', null, pair[0]);
        a.href = historyURL(pair[1]);
        links.appendChild(a);
      });
      panel.appendChild(links);
      reading.appendChild(panel);
    }
    if (tally) tally.textContent = message;
    return;
  }
  if (catalogueMode || overviewMode) {
    markCurrentNav(overviewMode ? overviewNav : catalogueNav);
    document.getElementById('historical-map').hidden = true;
    document.getElementById('catalogue').hidden = false;
    T.setInlineNotice('The source catalogue could not be reached. Serve this page over HTTP with its generated data.');
    startCatalogue();
    return;
  }
  const openTimeline = function () {
    markCurrentNav(timelineNav);
    document.getElementById('historical-map').hidden=true;
    document.getElementById('catalogue').hidden=true;
    document.getElementById('timeline').hidden=false;
    T.setInlineNotice('The historical timeline could not be reached. Serve this page with its generated source data.');
    startTimeline();
  };
  if (massPage) {
    document.getElementById('historical-map').hidden=true;
    // Data built before these pages existed still opens the year line.
    window.MassPages.start(massPage, { searchRank: searchRank }).catch(function () { return false; })
      .then(function (held) { if (!held) openTimeline(); });
    return;
  }
  if (timelineMode) { openTimeline(); return; }
  markCurrentNav(mapLink);

  if (ASKED === 'code-of-canon-law') {
    const incoming = T.readHash();
    const mapped = new URLSearchParams();
    const actId = incoming.get('act') || incoming.get('station') || '';
    if (incoming.get('canon')) mapped.set('canon', incoming.get('canon'));
    if (incoming.get('unit')) mapped.set('unit', incoming.get('unit'));
    if (incoming.get('line')) mapped.set('line', incoming.get('line'));
    if (actId) mapped.set('act', actId);
    const forwardedQuery = new URLSearchParams(window.location.search);
    forwardedQuery.delete('slice');
    const qStr = forwardedQuery.toString() ? '?' + forwardedQuery.toString() : '';
    const base = /\/index\.html$/i.test(window.location.pathname) ? '../law/index.html' : '../law/';
    const target = base + qStr + (mapped.toString() ? '#' + mapped.toString() : '');
    T.doneBootstrapping();
    T.clear(map);
    map.setAttribute('aria-busy', 'false');
    const notice = T.el('p', 'placeholder', 'Canon law has moved to its dedicated workspace: ');
    const link = T.el('a', null, 'Open The Code, Canon by Canon');
    link.href = target;
    notice.appendChild(link);
    map.appendChild(notice);
    window.location.replace(target);
    return;
  }

  document.getElementById('history-act-note').hidden=false;
  T.setInlineNotice(
    'The act history could not be reached, so this page has nothing to show. ' +
    'Serve the pages over HTTP with the data at "' + T.dataRoot + '".'
  );
  chosenSlice().then(function (slice) {
    if (!slice) throw new Error(T.dataPath(MANIFEST) + ' names no slice to open');
    SLICE = slice;
    ROOT = 'structure/act-history/' + SLICE;
    return T.loadJSON(ROOT + '.json').then(function (data) {
      // Bootstrapping ends the moment the spine is in hand, exactly as the
      // other pages end it. Left on, the shared loader treats EVERY later
      // fetch failure as proof that no data root exists and banners it, so a
      // station fragment that goes missing halfway through a session was
      // reported as a missing corpus rather than as the error it was.
      T.doneBootstrapping();
      start(data);
    });
  }).catch(function (error) {
    T.doneBootstrapping();
    T.clear(map);
    map.setAttribute('aria-busy', 'false');
    map.appendChild(T.el('p', 'placeholder',
      'The line could not be loaded: ' + String(error.message || error)));
  });
}());
