// farmdata dashboard. Vanilla JS, no dependency, no network access beyond
// the API of the server that delivered this page.
//
// Layout rule: one chart per selected metric (small multiples), stacked, all
// on one shared time axis with a synchronized crosshair. A chart never has a
// second y-axis. Zones are the series inside a chart; a zone keeps its color
// whatever else is selected.
(function () {
  'use strict';

  var SVG_NS = 'http://www.w3.org/2000/svg';
  var DAY = 86400;
  var COLOR_SLOTS = 8;
  var DEFAULT_METRICS = ['inside_temp_c', 'inside_humidity_pct', 'co2_ppm', 'substrate_ec_ds_m'];
  var CATEGORY_ORDER = ['environment', 'weather', 'rootzone', 'actuator', 'fertigation', 'growth', 'other'];
  var TABLE_ROW_LIMIT = 5000;

  // Offset of the server's local time; every time on the page is shown in it.
  var TZ = Number(document.body.getAttribute('data-tz-seconds')) || 0;
  var TZ_LABEL = document.body.getAttribute('data-tz-label') || '+00:00';

  var state = {
    farms: [],
    farm: null,
    zones: [],            // all zone ids of the farm; the index fixes the color
    metrics: [],          // registry rows with has_data for the farm
    selectedZones: [],
    selectedMetrics: [],
    range: 'all',
    from: '',
    to: '',
    bucket: 'auto',
    charts: [],
    events: [],
    eventsError: null,
    domain: null,         // [t0, t1] shared by every chart
    hover: null,          // { t, chart, clientX, clientY }
    focusZone: null,      // zone highlighted from the legend
    requestId: 0,
    pending: {}           // selection restored from the URL hash
  };

  // --- Small helpers -------------------------------------------------------

  function $(id) { return document.getElementById(id); }

  // Builds an element. Text always goes in through textContent, never as HTML.
  function el(tag, attrs, children) {
    var node = document.createElement(tag);
    var key;
    for (key in attrs || {}) {
      if (key === 'text') node.textContent = attrs[key];
      else if (key === 'class') node.className = attrs[key];
      else node.setAttribute(key, attrs[key]);
    }
    (children || []).forEach(function (child) {
      node.appendChild(typeof child === 'string' ? document.createTextNode(child) : child);
    });
    return node;
  }

  function svgEl(tag, attrs, text) {
    var node = document.createElementNS(SVG_NS, tag);
    for (var key in attrs || {}) node.setAttribute(key, attrs[key]);
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function pad2(n) { return (n < 10 ? '0' : '') + n; }

  function localParts(ts) {
    var d = new Date((ts + TZ) * 1000);
    return {
      y: d.getUTCFullYear(), mo: d.getUTCMonth() + 1, d: d.getUTCDate(),
      h: d.getUTCHours(), mi: d.getUTCMinutes(), s: d.getUTCSeconds()
    };
  }

  function fmtDate(ts) {
    var p = localParts(ts);
    return p.y + '-' + pad2(p.mo) + '-' + pad2(p.d);
  }

  function fmtClock(ts) {
    var p = localParts(ts);
    return pad2(p.h) + ':' + pad2(p.mi) + (p.s ? ':' + pad2(p.s) : '');
  }

  function fmtDateTime(ts) { return fmtDate(ts) + ' ' + fmtClock(ts); }

  // "YYYY-MM-DDTHH:MM" of a datetime-local input, read in the server offset.
  function inputToTs(text) {
    var m = /^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?/.exec(text || '');
    if (!m) return null;
    return Date.UTC(+m[1], +m[2] - 1, +m[3], +m[4], +m[5], +(m[6] || 0)) / 1000 - TZ;
  }

  function tsToInput(ts) {
    var p = localParts(ts);
    return p.y + '-' + pad2(p.mo) + '-' + pad2(p.d) + 'T' + pad2(p.h) + ':' + pad2(p.mi);
  }

  function fmtValue(v) {
    if (v === null || v === undefined || !isFinite(v)) return 'n/a';
    var a = Math.abs(v);
    var digits = a >= 1000 ? 0 : a >= 100 ? 1 : a >= 10 ? 2 : 3;
    var s = v.toFixed(digits);
    if (s.indexOf('.') >= 0) s = s.replace(/0+$/, '').replace(/\.$/, '');
    return s === '-0' ? '0' : s;
  }

  function fmtCount(n) { return Number(n).toLocaleString('en-US'); }

  function bucketText(seconds) {
    if (!seconds) return 'raw samples';
    if (seconds % DAY === 0) return (seconds / DAY) + (seconds === DAY ? ' day' : ' days');
    if (seconds % 3600 === 0) return (seconds / 3600) + ' h';
    if (seconds % 60 === 0) return (seconds / 60) + ' min';
    return seconds + ' s';
  }

  function zoneColor(zone) {
    var index = state.zones.indexOf(zone);
    return index >= 0 && index < COLOR_SLOTS ? 'var(--series-' + (index + 1) + ')' : 'var(--series-other)';
  }

  function keySwatch(color, extraClass) {
    var key = el('span', { 'class': 'key' + (extraClass ? ' ' + extraClass : ''), 'aria-hidden': 'true' });
    if (color) key.style.setProperty('--key', color);
    return key;
  }

  function metricById(id) {
    for (var i = 0; i < state.metrics.length; i++) {
      if (state.metrics[i].metric_id === id) return state.metrics[i];
    }
    return null;
  }

  function api(path, params) {
    var query = new URLSearchParams();
    for (var key in params || {}) {
      var value = params[key];
      if (value !== undefined && value !== null && value !== '') query.set(key, value);
    }
    var qs = query.toString();
    return fetch(path + (qs ? '?' + qs : ''), { headers: { Accept: 'application/json' } })
      .then(function (response) {
        return response.json().catch(function () { return null; }).then(function (body) {
          if (!response.ok) throw new Error(body && body.error ? body.error : 'HTTP ' + response.status);
          return body;
        });
      });
  }

  function showStatus(text, isError) {
    var node = $('status');
    node.hidden = !text;
    node.textContent = text || '';
    node.className = 'status' + (isError ? ' error' : '');
  }

  // --- URL hash: keeps the selection across reloads ------------------------

  function readHash() {
    var params = new URLSearchParams(location.hash.replace(/^#/, ''));
    var list = function (name) {
      var raw = params.get(name);
      return raw ? raw.split(',').filter(Boolean) : null;
    };
    state.pending = { farm: params.get('farm'), zones: list('zones'), metrics: list('metrics') };
    if (['all', '7d', '30d', 'custom'].indexOf(params.get('range')) >= 0) state.range = params.get('range');
    if (['auto', 'raw', 'hour', 'day'].indexOf(params.get('bucket')) >= 0) state.bucket = params.get('bucket');
    state.from = params.get('from') || '';
    state.to = params.get('to') || '';
  }

  function writeHash() {
    if (!state.farm) return;
    var params = new URLSearchParams();
    params.set('farm', state.farm.farm_id);
    params.set('zones', state.selectedZones.join(','));
    params.set('metrics', state.selectedMetrics.join(','));
    params.set('range', state.range);
    params.set('bucket', state.bucket);
    if (state.range === 'custom') {
      if (state.from) params.set('from', state.from);
      if (state.to) params.set('to', state.to);
    }
    history.replaceState(null, '', '#' + params.toString());
  }

  // --- Controls ------------------------------------------------------------

  var refreshTimer = null;
  function scheduleRefresh() {
    clearTimeout(refreshTimer);
    refreshTimer = setTimeout(refresh, 150);
  }

  function syncRangeControls() {
    $('range').value = state.range;
    $('bucket').value = state.bucket;
    $('from').value = state.from;
    $('to').value = state.to;
    var custom = state.range === 'custom';
    Array.prototype.forEach.call(document.querySelectorAll('.custom-range'), function (node) {
      node.hidden = !custom;
    });
  }

  function bindControls() {
    $('filters').addEventListener('submit', function (event) { event.preventDefault(); });
    $('farm').addEventListener('change', function () {
      state.pending = {};
      selectFarm($('farm').value);
    });
    $('range').addEventListener('change', function () {
      state.range = $('range').value;
      if (state.range === 'custom' && !state.from && !state.to && state.farm && state.farm.last_ts !== null) {
        // Start the custom range from what is on screen.
        var domain = state.domain || [state.farm.first_ts, state.farm.last_ts];
        state.from = tsToInput(domain[0]);
        state.to = tsToInput(domain[1]);
      }
      syncRangeControls();
      scheduleRefresh();
    });
    $('bucket').addEventListener('change', function () {
      state.bucket = $('bucket').value;
      scheduleRefresh();
    });
    ['from', 'to'].forEach(function (id) {
      $(id).addEventListener('change', function () {
        state[id] = $(id).value;
        scheduleRefresh();
      });
    });
    // A click outside an open picker closes it.
    document.addEventListener('click', function (event) {
      Array.prototype.forEach.call(document.querySelectorAll('details.picker[open]'), function (picker) {
        if (!picker.contains(event.target)) picker.open = false;
      });
    });
    document.addEventListener('keydown', function (event) {
      if (event.key !== 'Escape') return;
      Array.prototype.forEach.call(document.querySelectorAll('details.picker[open]'), function (picker) {
        picker.open = false;
      });
      clearHover();
    });
    window.addEventListener('scroll', function () { if (state.hover) clearHover(); }, { passive: true });
  }

  function renderZonePicker() {
    var panel = $('zones');
    panel.textContent = '';
    state.zones.forEach(function (zone) {
      var box = el('input', { type: 'checkbox' });
      box.checked = state.selectedZones.indexOf(zone) >= 0;
      box.addEventListener('change', function () {
        state.selectedZones = state.zones.filter(function (candidate) {
          return candidate === zone ? box.checked : state.selectedZones.indexOf(candidate) >= 0;
        });
        updatePickerSummaries();
        scheduleRefresh();
      });
      panel.appendChild(el('label', { 'class': 'option' }, [box, keySwatch(zoneColor(zone)), el('span', { text: 'Zone ' + zone })]));
    });
    if (state.zones.length > COLOR_SLOTS) {
      panel.appendChild(el('p', {
        'class': 'panel-note',
        text: 'Only the first ' + COLOR_SLOTS + ' zones have a color of their own; the others share one gray.'
      }));
    }
  }

  function renderMetricPicker() {
    var panel = $('metrics');
    panel.textContent = '';
    var withData = state.metrics.filter(function (metric) { return metric.has_data; });
    var actions = el('div', { 'class': 'panel-actions' });
    var clear = el('button', { type: 'button', text: 'Clear' });
    clear.addEventListener('click', function () {
      state.selectedMetrics = [];
      renderMetricPicker();
      updatePickerSummaries();
      scheduleRefresh();
    });
    actions.appendChild(clear);
    panel.appendChild(actions);

    var categories = CATEGORY_ORDER.slice();
    withData.forEach(function (metric) {
      if (categories.indexOf(metric.category) < 0) categories.push(metric.category);
    });
    categories.forEach(function (category) {
      var members = withData.filter(function (metric) { return metric.category === category; });
      if (!members.length) return;
      panel.appendChild(el('div', { 'class': 'group-title', text: category }));
      members.forEach(function (metric) {
        var box = el('input', { type: 'checkbox' });
        box.checked = state.selectedMetrics.indexOf(metric.metric_id) >= 0;
        box.addEventListener('change', function () {
          var id = metric.metric_id;
          if (box.checked && state.selectedMetrics.indexOf(id) < 0) state.selectedMetrics.push(id);
          if (!box.checked) state.selectedMetrics = state.selectedMetrics.filter(function (other) { return other !== id; });
          // Charts follow the registry order, not the click order.
          state.selectedMetrics = orderedMetrics(state.selectedMetrics);
          updatePickerSummaries();
          scheduleRefresh();
        });
        var note = (metric.unit ? metric.unit + ' · ' : '') + metric.description;
        panel.appendChild(el('label', { 'class': 'option' }, [
          box,
          el('span', { text: metric.metric_id }),
          el('span', { 'class': 'option-note', text: note })
        ]));
      });
    });
    var without = state.metrics.length - withData.length;
    if (!withData.length) {
      panel.appendChild(el('p', { 'class': 'panel-note', text: 'This farm has no sample yet.' }));
    } else if (without > 0) {
      panel.appendChild(el('p', {
        'class': 'panel-note',
        text: without + ' registered metrics have no data for this farm and are not listed.'
      }));
    }
  }

  function orderedMetrics(ids) {
    var rank = {};
    var position = 0;
    CATEGORY_ORDER.concat(['']).forEach(function (category) {
      state.metrics.forEach(function (metric) {
        if ((metric.category === category || (category === '' && CATEGORY_ORDER.indexOf(metric.category) < 0)) &&
            rank[metric.metric_id] === undefined) {
          rank[metric.metric_id] = position++;
        }
      });
    });
    return ids.slice().sort(function (a, b) { return (rank[a] || 0) - (rank[b] || 0); });
  }

  function updatePickerSummaries() {
    var zones = state.selectedZones;
    $('zone-summary').textContent = !zones.length ? 'None'
      : zones.length === state.zones.length ? 'All (' + zones.length + ')'
      : zones.join(', ');
    var metrics = state.selectedMetrics;
    $('metric-summary').textContent = !metrics.length ? 'None'
      : metrics.length === 1 ? metrics[0]
      : metrics.length + ' selected';
  }

  function renderFarmFacts() {
    var farm = state.farm;
    var parts = [];
    if (farm.name) parts.push(farm.name);
    parts.push(farm.zones + (farm.zones === 1 ? ' zone' : ' zones'));
    if (farm.first_ts !== null && farm.last_ts !== null) {
      parts.push('data from ' + fmtDateTime(farm.first_ts) + ' to ' + fmtDateTime(farm.last_ts));
    } else {
      parts.push('no sample yet');
    }
    [['cultivation_system', 'system'], ['farming_practice', 'practice'], ['cultivar', 'cultivar'],
     ['cropping_type', 'cropping type'], ['note', 'note']].forEach(function (facet) {
      if (farm[facet[0]]) parts.push(facet[1] + ': ' + farm[facet[0]]);
    });
    $('farm-facts').textContent = 'Farm ' + farm.farm_id + ' · ' + parts.join(' · ');
  }

  // --- Loading -------------------------------------------------------------

  function selectFarm(farmId) {
    state.farm = state.farms.filter(function (farm) { return farm.farm_id === farmId; })[0];
    $('farm').value = farmId;
    showStatus('');
    return Promise.all([
      api('/api/zones', { farm: farmId }),
      api('/api/metrics', { farm: farmId })
    ]).then(function (loaded) {
      state.zones = loaded[0].map(function (zone) { return zone.zone_id; });
      state.metrics = loaded[1];
      var pending = state.pending || {};
      state.pending = {};

      var zones = (pending.zones || []).filter(function (zone) { return state.zones.indexOf(zone) >= 0; });
      state.selectedZones = zones.length ? state.zones.filter(function (zone) { return zones.indexOf(zone) >= 0; })
        : state.zones.slice(0, COLOR_SLOTS);

      var available = state.metrics.filter(function (metric) { return metric.has_data; })
        .map(function (metric) { return metric.metric_id; });
      var metrics = (pending.metrics || []).filter(function (id) { return available.indexOf(id) >= 0; });
      if (!metrics.length) metrics = DEFAULT_METRICS.filter(function (id) { return available.indexOf(id) >= 0; });
      if (!metrics.length) metrics = available.slice(0, 3);
      state.selectedMetrics = orderedMetrics(metrics);

      renderZonePicker();
      renderMetricPicker();
      updatePickerSummaries();
      renderFarmFacts();
      return refresh();
    }).catch(function (error) {
      showStatus('Failed to load farm ' + farmId + ': ' + error.message, true);
    });
  }

  function currentRange() {
    var last = state.farm.last_ts;
    if (state.range === '7d' && last !== null) return { from: last - 7 * DAY, to: last };
    if (state.range === '30d' && last !== null) return { from: last - 30 * DAY, to: last };
    if (state.range === 'custom') return { from: inputToTs(state.from), to: inputToTs(state.to) };
    return { from: null, to: null };
  }

  function refresh() {
    if (!state.farm) return Promise.resolve();
    writeHash();
    clearHover();
    var requestId = ++state.requestId;
    var farmId = state.farm.farm_id;
    var range = currentRange();
    var zones = state.selectedZones.slice();
    var metricIds = state.selectedMetrics.slice();

    if (range.from !== null && range.to !== null && range.from > range.to) {
      state.results = [];
      state.events = [];
      renderAll();
      showStatus('The start of the custom range lies after its end.', true);
      return Promise.resolve();
    }

    // Keep the previous frame, dimmed, while the new data loads.
    $('charts').classList.add('loading');

    var eventsRequest = api('/api/events', { farm: farmId, from: range.from, to: range.to })
      .then(function (events) { return { events: events }; },
            function (error) { return { events: [], error: error.message }; });
    var seriesRequests = (zones.length ? metricIds : []).map(function (metricId) {
      return api('/api/series', {
        farm: farmId, zone: zones.join(','), metric: metricId,
        from: range.from, to: range.to, bucket: state.bucket
      }).then(function (data) { return { metricId: metricId, data: data }; },
              function (error) { return { metricId: metricId, error: error.message }; });
    });

    return Promise.all([eventsRequest].concat(seriesRequests)).then(function (loaded) {
      if (requestId !== state.requestId) return;   // a newer request superseded this one
      state.events = loaded[0].events.filter(function (event) {
        return event.zone_id === null || zones.indexOf(event.zone_id) >= 0;
      });
      state.eventsError = loaded[0].error || null;
      state.results = loaded.slice(1);
      state.requestedRange = range;
      $('charts').classList.remove('loading');
      renderAll();
    });
  }

  // --- Chart model ---------------------------------------------------------

  function median(values) {
    if (!values.length) return 0;
    var sorted = values.slice().sort(function (a, b) { return a - b; });
    return sorted[Math.floor(sorted.length / 2)];
  }

  function buildChart(result) {
    var metric = metricById(result.metricId) || { metric_id: result.metricId, unit: '', description: '' };
    var chart = {
      metric: metric, error: result.error || null, bucket: 0, series: [], times: [],
      showTable: false, geom: null
    };
    if (result.data) {
      chart.bucket = result.data.bucket_seconds;
      // A bucket is drawn at its middle, so charts with different bucket
      // widths line up on the shared time axis.
      var half = chart.bucket / 2;
      var seen = {};
      result.data.series.forEach(function (entry) {
        if (!entry.points.length) return;
        var points = entry.points.map(function (p) {
          return { ts: p[0], t: p[0] + half, avg: p[1], min: p[2], max: p[3], n: p[4] };
        });
        var steps = [];
        for (var i = 1; i < points.length; i++) steps.push(points[i].t - points[i - 1].t);
        var series = { zone: entry.zone, color: zoneColor(entry.zone), points: points, step: median(steps), byTime: {} };
        points.forEach(function (point) {
          series.byTime[point.t] = point;
          seen[point.t] = true;
        });
        chart.series.push(series);
      });
      chart.times = Object.keys(seen).map(Number).sort(function (a, b) { return a - b; });
    }
    // Half the spacing of the chart's own points: the resolution at which a
    // crosshair set from this chart names a time.
    var steps = chart.series.map(function (series) { return series.step; }).filter(Boolean);
    chart.reach = Math.max(chart.bucket, steps.length ? median(steps) : 0) / 2 + 1;

    var title = el('h2', {}, [metric.metric_id]);
    var subText = (metric.description || '') +
      (result.data ? ' · ' + (chart.bucket ? bucketText(chart.bucket) + ' buckets: average line, min–max band' : 'raw samples') : '');
    var toggle = el('button', { type: 'button', text: 'Show table', 'aria-pressed': 'false' });
    chart.readout = el('div', { 'class': 'readout', 'aria-live': 'off' });
    chart.plot = el('div', { 'class': 'plot' });
    chart.tableWrap = el('div', { 'class': 'table-wrap', hidden: '' });
    chart.card = el('section', { 'class': 'card' }, [
      el('div', { 'class': 'card-head' }, [title, el('p', { 'class': 'sub', text: subText }), toggle]),
      chart.readout, chart.plot, chart.tableWrap
    ]);
    toggle.addEventListener('click', function () {
      chart.showTable = !chart.showTable;
      toggle.textContent = chart.showTable ? 'Show chart' : 'Show table';
      toggle.setAttribute('aria-pressed', String(chart.showTable));
      chart.plot.hidden = chart.showTable;
      chart.tableWrap.hidden = !chart.showTable;
      if (chart.showTable) fillTable(chart); else drawChart(chart);
    });
    if (chart.error || !chart.series.length) toggle.hidden = true;
    return chart;
  }

  function computeDomain() {
    var lo = Infinity, hi = -Infinity;
    state.charts.forEach(function (chart) {
      if (!chart.times.length) return;
      lo = Math.min(lo, chart.times[0]);
      hi = Math.max(hi, chart.times[chart.times.length - 1]);
    });
    var range = state.requestedRange || { from: null, to: null };
    var t0 = range.from !== null ? Math.min(range.from, lo) : lo;
    var t1 = range.to !== null ? Math.max(range.to, hi) : hi;
    if (!isFinite(t0) || !isFinite(t1)) { state.domain = null; return; }
    if (t1 - t0 < 60) { t0 -= 1800; t1 += 1800; }
    state.domain = [t0, t1];
  }

  // --- Scales and ticks ----------------------------------------------------

  function niceScale(lo, hi, target) {
    if (lo === hi) {
      var padding = lo !== 0 ? Math.abs(lo) * 0.1 : 1;
      lo -= padding;
      hi += padding;
    }
    var rough = (hi - lo) / target;
    var magnitude = Math.pow(10, Math.floor(Math.log10(rough)));
    var normalized = rough / magnitude;
    var step = (normalized <= 1 ? 1 : normalized <= 2 ? 2 : normalized <= 5 ? 5 : 10) * magnitude;
    var first = Math.floor(lo / step + 1e-9) * step;
    var last = Math.ceil(hi / step - 1e-9) * step;
    var ticks = [];
    for (var i = 0; first + i * step <= last + step * 1e-6; i++) ticks.push(first + i * step);
    var decimals = Math.max(0, Math.min(6, Math.ceil(-Math.log10(step) - 1e-9)));
    var compact = Math.max(Math.abs(first), Math.abs(last)) >= 10000;
    return {
      lo: first, hi: last, ticks: ticks,
      label: function (value) {
        if (compact) return (value / 1000).toFixed(step >= 1000 ? 0 : 1) + 'K';
        return value.toFixed(decimals);
      }
    };
  }

  var TIME_STEPS = [60, 300, 900, 1800, 3600, 3 * 3600, 6 * 3600, 12 * 3600,
    DAY, 2 * DAY, 7 * DAY, 14 * DAY, 30 * DAY, 90 * DAY, 180 * DAY, 365 * DAY];

  function timeTicks(t0, t1, maxCount) {
    var span = t1 - t0;
    var step = TIME_STEPS[TIME_STEPS.length - 1];
    for (var i = 0; i < TIME_STEPS.length; i++) {
      if (span / TIME_STEPS[i] <= maxCount) { step = TIME_STEPS[i]; break; }
    }
    // Align to local time so that day ticks sit on local midnight.
    var first = Math.ceil((t0 + TZ) / step) * step - TZ;
    var ticks = [];
    var year = null;
    for (var t = first; t <= t1; t += step) {
      var p = localParts(t);
      var label;
      if (step < DAY && (p.h !== 0 || p.mi !== 0)) label = pad2(p.h) + ':' + pad2(p.mi);
      else label = (p.y !== year ? p.y + '-' : '') + pad2(p.mo) + '-' + pad2(p.d);
      if (step >= DAY || (p.h === 0 && p.mi === 0)) year = p.y;
      ticks.push({ t: t, label: label });
    }
    return ticks;
  }

  // --- Drawing -------------------------------------------------------------

  var clipCounter = 0;

  function linePath(points, xs, ys, pick, gapLimit) {
    var d = '';
    for (var i = 0; i < points.length; i++) {
      var broken = i === 0 || points[i].t - points[i - 1].t > gapLimit;
      d += (broken ? 'M' : 'L') + xs(points[i].t).toFixed(1) + ' ' + ys(pick(points[i])).toFixed(1);
    }
    return d;
  }

  // Runs of points without a gap; a line or a band never bridges a gap.
  function runs(points, gapLimit) {
    var out = [];
    var current = [];
    points.forEach(function (point, i) {
      if (i > 0 && point.t - points[i - 1].t > gapLimit) {
        out.push(current);
        current = [];
      }
      current.push(point);
    });
    if (current.length) out.push(current);
    return out;
  }

  function drawChart(chart) {
    var plot = chart.plot;
    plot.textContent = '';
    chart.geom = null;
    if (chart.error) {
      plot.appendChild(el('p', { 'class': 'message error', text: 'Failed to load ' + chart.metric.metric_id + ': ' + chart.error }));
      return;
    }
    if (!chart.series.length || !state.domain) {
      plot.appendChild(el('p', { 'class': 'message', text: 'No data for ' + chart.metric.metric_id + ' in the selected zones and time range.' }));
      return;
    }
    if (chart.showTable) return;

    var width = Math.max(320, Math.floor(plot.clientWidth || 800));
    var margin = { l: 58, r: 16, t: 20, b: 26 };
    var height = 210;                       // includes the x-axis band
    var pw = width - margin.l - margin.r;
    var ph = height - margin.t - margin.b;
    var t0 = state.domain[0], t1 = state.domain[1];
    var xs = function (t) { return margin.l + (t - t0) / (t1 - t0) * pw; };

    var lo = Infinity, hi = -Infinity;
    chart.series.forEach(function (series) {
      series.points.forEach(function (point) {
        if (point.min < lo) lo = point.min;
        if (point.max > hi) hi = point.max;
      });
    });
    var scale = niceScale(lo, hi, 4);
    var ys = function (v) { return margin.t + (1 - (v - scale.lo) / (scale.hi - scale.lo)) * ph; };

    var unit = chart.metric.unit || 'unit not stated';
    var svg = svgEl('svg', {
      viewBox: '0 0 ' + width + ' ' + height, height: height, role: 'img', tabindex: '0',
      'aria-label': 'Line chart of ' + chart.metric.metric_id + ' (' + unit + ') over time, one line per zone. ' +
        'Use the left and right arrow keys to read values; the table view lists them all.'
    });

    // Grid and y-axis labels.
    scale.ticks.forEach(function (value) {
      var y = Math.round(ys(value)) + 0.5;
      svg.appendChild(svgEl('line', { 'class': 'grid', x1: margin.l, x2: width - margin.r, y1: y, y2: y }));
      svg.appendChild(svgEl('text', { x: margin.l - 8, y: y + 3.5, 'text-anchor': 'end' }, scale.label(value)));
    });
    svg.appendChild(svgEl('text', { x: margin.l, y: 11, 'text-anchor': 'start' }, unit));

    // X axis: baseline, ticks, labels.
    var baseline = margin.t + ph + 0.5;
    svg.appendChild(svgEl('line', { 'class': 'axis-line', x1: margin.l, x2: width - margin.r, y1: baseline, y2: baseline }));
    timeTicks(t0, t1, Math.max(2, Math.floor(pw / 72))).forEach(function (tick) {
      var x = Math.round(xs(tick.t)) + 0.5;
      svg.appendChild(svgEl('line', { 'class': 'axis-line', x1: x, x2: x, y1: baseline, y2: baseline + 4 }));
      var anchor = x > width - margin.r - 30 ? 'end' : 'middle';
      svg.appendChild(svgEl('text', { x: x, y: baseline + 17, 'text-anchor': anchor }, tick.label));
    });

    // Cultivation events: dashed reference lines in the secondary ink.
    state.events.forEach(function (event) {
      if (event.ts < t0 || event.ts > t1) return;
      var x = xs(event.ts);
      var group = svgEl('g');
      group.appendChild(svgEl('line', { 'class': 'event-line', x1: x, x2: x, y1: margin.t, y2: margin.t + ph }));
      var mark = svgEl('path', {
        'class': 'event-mark',
        d: 'M' + x + ' ' + (margin.t - 6) + 'l5 5l-5 5l-5 -5z'
      });
      group.appendChild(mark);
      svg.appendChild(group);
    });

    // Data, clipped to the plot area.
    var clipId = 'clip-' + (++clipCounter);
    var defs = svgEl('defs');
    var clip = svgEl('clipPath', { id: clipId });
    clip.appendChild(svgEl('rect', { x: margin.l - 5, y: margin.t - 5, width: pw + 10, height: ph + 10 }));
    defs.appendChild(clip);
    svg.appendChild(defs);
    var dataLayer = svgEl('g', { 'clip-path': 'url(#' + clipId + ')' });
    svg.appendChild(dataLayer);

    var bands = svgEl('g');
    // Overlapping bands add up; with several zones each band gets lighter.
    bands.style.opacity = Math.min(1, 2 / chart.series.length);
    var lines = svgEl('g');
    var dots = svgEl('g');
    dataLayer.appendChild(bands);
    dataLayer.appendChild(lines);
    dataLayer.appendChild(dots);

    chart.series.forEach(function (series) {
      var points = series.points;
      var gapLimit = Math.max(chart.bucket, series.step) * 1.5 + 1;
      var segments = runs(points, gapLimit);
      if (chart.bucket) {
        segments.forEach(function (run) {
          if (run.length < 2) return;
          var d = linePath(run, xs, ys, function (p) { return p.max; }, Infinity);
          for (var i = run.length - 1; i >= 0; i--) {
            d += 'L' + xs(run[i].t).toFixed(1) + ' ' + ys(run[i].min).toFixed(1);
          }
          var band = svgEl('path', { 'class': 'series-band', d: d + 'Z', 'data-zone': series.zone });
          band.style.fill = series.color;
          bands.appendChild(band);
        });
      }
      var line = svgEl('path', {
        'class': 'series-line', 'data-zone': series.zone,
        d: linePath(points, xs, ys, function (p) { return p.avg; }, gapLimit)
      });
      line.style.stroke = series.color;
      lines.appendChild(line);
      // Sparse series show every observation; a lone point always gets a dot.
      var sparse = points.length <= 40;
      segments.forEach(function (run) {
        if (!sparse && run.length > 1) return;
        run.forEach(function (point) {
          var dot = svgEl('circle', {
            'class': 'series-dot', 'data-zone': series.zone,
            cx: xs(point.t).toFixed(1), cy: ys(point.avg).toFixed(1), r: 4
          });
          dot.style.fill = series.color;
          dots.appendChild(dot);
        });
      });
    });

    // Crosshair layer: one hairline and one focus dot per series.
    var cross = svgEl('g', { visibility: 'hidden' });
    var hair = svgEl('line', { 'class': 'crosshair', y1: margin.t, y2: margin.t + ph });
    cross.appendChild(hair);
    var focusDots = chart.series.map(function (series) {
      var dot = svgEl('circle', { 'class': 'series-dot', 'data-zone': series.zone, r: 4.5 });
      dot.style.fill = series.color;
      cross.appendChild(dot);
      return dot;
    });
    svg.appendChild(cross);

    // The whole plot is the hit target; the pointer never has to meet a line.
    var hit = svgEl('rect', { 'class': 'hit', x: margin.l, y: 0, width: pw, height: height });
    svg.appendChild(hit);

    chart.geom = { xs: xs, ys: ys, margin: margin, pw: pw, ph: ph, t0: t0, t1: t1, cross: cross, hair: hair, focusDots: focusDots };
    chart.svg = svg;

    hit.addEventListener('pointermove', function (event) { hoverAt(chart, event.clientX, event.clientY); });
    hit.addEventListener('pointerdown', function (event) { hoverAt(chart, event.clientX, event.clientY); });
    hit.addEventListener('pointerleave', clearHover);
    svg.addEventListener('keydown', function (event) { onChartKey(chart, event); });
    svg.addEventListener('focus', function () {
      if (svg.matches(':focus-visible') && !(state.hover && state.hover.chart === chart)) moveHover(chart, chart.times.length - 1);
    });
    svg.addEventListener('blur', clearHover);

    plot.appendChild(svg);
  }

  function drawAll() {
    state.charts.forEach(drawChart);
    applyFocusZone();
    updateReadouts();
  }

  // Highlights one zone in every chart by letting the others recede. Color
  // alone need not tell two zones apart.
  function applyFocusZone() {
    var zone = state.focusZone;
    Array.prototype.forEach.call($('charts').querySelectorAll('[data-zone]'), function (node) {
      node.classList.toggle('dim', zone !== null && node.getAttribute('data-zone') !== zone);
    });
  }

  function setFocusZone(zone) {
    if (state.focusZone === zone) return;
    state.focusZone = zone;
    applyFocusZone();
  }

  // --- Hover, crosshair, tooltip -------------------------------------------

  function nearestIndex(times, t) {
    var lo = 0, hi = times.length - 1;
    while (hi - lo > 1) {
      var mid = (lo + hi) >> 1;
      if (times[mid] < t) lo = mid; else hi = mid;
    }
    return Math.abs(times[lo] - t) <= Math.abs(times[hi] - t) ? lo : hi;
  }

  // The point of a series that the crosshair at time t reads, if any.
  function pointAt(series, t, reach) {
    var exact = series.byTime[t];
    if (exact) return exact;
    var points = series.points;
    var lo = 0, hi = points.length - 1;
    while (hi - lo > 1) {
      var mid = (lo + hi) >> 1;
      if (points[mid].t < t) lo = mid; else hi = mid;
    }
    var best = Math.abs(points[lo].t - t) <= Math.abs(points[hi].t - t) ? points[lo] : points[hi];
    return Math.abs(best.t - t) <= reach ? best : null;
  }

  // How far from the crosshair a chart still reads a point: the finer of the
  // two resolutions (this chart, and the chart the crosshair was set from),
  // but never less than half of this chart's own bucket. A sparse raw series
  // (growth observations) is therefore not stretched over the gap between
  // two observations.
  function reachOf(chart, hover) {
    return Math.max(Math.min(hover.chart.reach, chart.reach), chart.bucket / 2 + 1);
  }

  function hoverAt(chart, clientX, clientY) {
    if (!chart.geom || !chart.times.length) return;
    var rect = chart.svg.getBoundingClientRect();
    var g = chart.geom;
    var t = g.t0 + (clientX - rect.left - g.margin.l) / g.pw * (g.t1 - g.t0);
    var snapped = chart.times[nearestIndex(chart.times, t)];
    state.hover = { t: snapped, chart: chart, clientX: clientX, clientY: clientY, pointerT: t };
    updateHover();
  }

  function moveHover(chart, index) {
    if (!chart.geom || !chart.times.length) return;
    index = Math.max(0, Math.min(chart.times.length - 1, index));
    var t = chart.times[index];
    var rect = chart.svg.getBoundingClientRect();
    state.hover = {
      t: t, chart: chart, pointerT: t,
      clientX: rect.left + chart.geom.xs(t),
      clientY: rect.top + chart.geom.margin.t + chart.geom.ph / 2
    };
    updateHover();
  }

  function onChartKey(chart, event) {
    if (!chart.times.length) return;
    var current = state.hover && state.hover.chart === chart
      ? nearestIndex(chart.times, state.hover.t) : chart.times.length - 1;
    var step = event.shiftKey ? 10 : 1;
    if (event.key === 'ArrowLeft') moveHover(chart, current - step);
    else if (event.key === 'ArrowRight') moveHover(chart, current + step);
    else if (event.key === 'Home') moveHover(chart, 0);
    else if (event.key === 'End') moveHover(chart, chart.times.length - 1);
    else return;
    event.preventDefault();
  }

  function clearHover() {
    if (!state.hover) return;
    state.hover = null;
    updateHover();
  }

  function timeLabel(chart, point) {
    if (!chart.bucket) return fmtDateTime(point.ts);
    if (chart.bucket % DAY === 0) {
      return chart.bucket === DAY ? fmtDate(point.ts) + ' (1 day bucket)'
        : fmtDate(point.ts) + ' to ' + fmtDate(point.ts + chart.bucket - 1) + ' (' + bucketText(chart.bucket) + ' bucket)';
    }
    return fmtDateTime(point.ts) + ' to ' + fmtClock(point.ts + chart.bucket) + ' (' + bucketText(chart.bucket) + ' bucket)';
  }

  function updateReadouts() {
    var hover = state.hover;
    state.charts.forEach(function (chart) {
      var readout = chart.readout;
      readout.textContent = '';
      if (!chart.series.length) return;
      var reach = hover ? reachOf(chart, hover) : 0;
      var points = chart.series.map(function (series) {
        return hover ? pointAt(series, hover.t, reach) : series.points[series.points.length - 1];
      });
      readout.appendChild(el('span', { text: hover ? fmtDateTime(hover.t) : 'Latest' }));
      if (!points.some(Boolean)) {
        readout.appendChild(el('span', { text: 'no sample at this time' }));
        return;
      }
      chart.series.forEach(function (series, i) {
        readout.appendChild(el('span', { 'class': 'item' }, [
          keySwatch(series.color),
          el('span', { text: 'Zone ' + series.zone }),
          el('strong', { text: points[i] ? fmtValue(points[i].avg) : 'n/a' })
        ]));
      });
    });
  }

  function updateHover() {
    var hover = state.hover;
    state.charts.forEach(function (chart) {
      var g = chart.geom;
      if (!g) return;
      if (!hover) { g.cross.setAttribute('visibility', 'hidden'); return; }
      var x = g.xs(hover.t);
      var inside = x >= g.margin.l - 1 && x <= g.margin.l + g.pw + 1;
      g.cross.setAttribute('visibility', inside ? 'visible' : 'hidden');
      g.hair.setAttribute('x1', Math.round(x) + 0.5);
      g.hair.setAttribute('x2', Math.round(x) + 0.5);
      var reach = reachOf(chart, hover);
      chart.series.forEach(function (series, i) {
        var point = pointAt(series, hover.t, reach);
        var dot = g.focusDots[i];
        if (!point) { dot.setAttribute('visibility', 'hidden'); return; }
        dot.setAttribute('visibility', 'inherit');
        dot.setAttribute('cx', g.xs(point.t));
        dot.setAttribute('cy', g.ys(point.avg));
      });
    });
    updateReadouts();
    updateTooltip();
  }

  function updateTooltip() {
    var tip = $('tooltip');
    var hover = state.hover;
    if (!hover) { tip.hidden = true; return; }
    var chart = hover.chart;
    var g = chart.geom;
    tip.textContent = '';

    var first = null;
    var rows = [];
    chart.series.forEach(function (series) {
      var point = pointAt(series, hover.t, chart.reach);
      if (!point) return;
      first = first || point;
      // The value leads; the series name follows.
      var row = el('div', { 'class': 'tip-row' }, [
        keySwatch(series.color),
        el('strong', { text: fmtValue(point.avg) + (chart.metric.unit ? ' ' + chart.metric.unit : '') }),
        el('span', { 'class': 'tip-name', text: 'Zone ' + series.zone })
      ]);
      if (chart.bucket && point.n > 1) {
        row.appendChild(el('span', { 'class': 'tip-range', text: 'min ' + fmtValue(point.min) + ' · max ' + fmtValue(point.max) + ' · n ' + point.n }));
      }
      rows.push(row);
    });
    tip.appendChild(el('div', { 'class': 'tip-time', text: chart.metric.metric_id + ' · ' + (first ? timeLabel(chart, first) : fmtDateTime(hover.t)) }));
    rows.forEach(function (row) { tip.appendChild(row); });

    // Events within a few pixels of the pointer or of the crosshair.
    var pxPerSecond = g.pw / (g.t1 - g.t0);
    state.events.forEach(function (event) {
      var near = Math.min(Math.abs(event.ts - hover.t), Math.abs(event.ts - hover.pointerT)) * pxPerSecond <= 7;
      if (!near) return;
      tip.appendChild(el('div', { 'class': 'tip-event' }, [
        el('div', { 'class': 'tip-kind', text: 'Event · ' + event.kind + ' · ' + fmtDateTime(event.ts) +
          (event.zone_id === null ? ' · whole farm' : ' · zone ' + event.zone_id) }),
        el('div', { text: event.text })
      ]));
    });

    tip.hidden = false;
    var box = tip.getBoundingClientRect();
    var left = hover.clientX + 16;
    if (left + box.width > window.innerWidth - 8) left = hover.clientX - 16 - box.width;
    var top = hover.clientY + 16;
    if (top + box.height > window.innerHeight - 8) top = hover.clientY - 16 - box.height;
    tip.style.left = Math.max(8, left) + 'px';
    tip.style.top = Math.max(8, top) + 'px';
  }

  // --- Table views ---------------------------------------------------------

  function fillTable(chart) {
    var wrap = chart.tableWrap;
    wrap.textContent = '';
    var head = el('tr', {}, [el('th', { text: chart.bucket ? 'Bucket start' : 'Time' })]);
    chart.series.forEach(function (series) {
      var label = 'Zone ' + series.zone + (chart.bucket ? ' avg (min to max)' : '') +
        (chart.metric.unit ? ', ' + chart.metric.unit : '');
      head.appendChild(el('th', { 'class': 'num' }, [el('span', { 'class': 'th-key' }, [keySwatch(series.color), label])]));
    });
    var body = el('tbody');
    // Newest first, as the latest values are read most often.
    var times = chart.times.slice().reverse();
    times.slice(0, TABLE_ROW_LIMIT).forEach(function (t) {
      var row = el('tr');
      var any = null;
      var cells = chart.series.map(function (series) {
        var point = series.byTime[t];
        any = any || point;
        var text = !point ? '' : chart.bucket && point.n > 1
          ? fmtValue(point.avg) + ' (' + fmtValue(point.min) + ' to ' + fmtValue(point.max) + ')'
          : fmtValue(point.avg);
        return el('td', { 'class': 'num', text: text });
      });
      row.appendChild(el('td', { text: fmtDateTime(any.ts) }));
      cells.forEach(function (cell) { row.appendChild(cell); });
      body.appendChild(row);
    });
    wrap.appendChild(el('table', {}, [el('thead', {}, [head]), body]));
    if (times.length > TABLE_ROW_LIMIT) {
      wrap.appendChild(el('p', { 'class': 'message', text: 'Showing the newest ' + TABLE_ROW_LIMIT + ' of ' + times.length + ' rows. Narrow the time range or use "farmdata query" for the rest.' }));
    }
  }

  function simpleTable(headers, rows) {
    var head = el('tr');
    headers.forEach(function (header) {
      head.appendChild(el('th', { 'class': header.num ? 'num' : '', text: header.label }));
    });
    var body = el('tbody');
    rows.forEach(function (cells) {
      var row = el('tr');
      cells.forEach(function (cell, i) {
        row.appendChild(el('td', { 'class': headers[i].num ? 'num' : headers[i].wrap ? 'wrap' : '', text: String(cell) }));
      });
      body.appendChild(row);
    });
    return el('div', { 'class': 'table-wrap' }, [el('table', {}, [el('thead', {}, [head]), body])]);
  }

  function renderEvents() {
    var section = $('events-section');
    var target = $('events');
    target.textContent = '';
    section.hidden = !state.farm;
    if (state.eventsError) {
      target.appendChild(el('p', { 'class': 'message error', text: 'Failed to load the events: ' + state.eventsError }));
    } else if (!state.events.length) {
      target.appendChild(el('p', { 'class': 'message', text: 'No cultivation event for the selected zones in this time range. Record one with "farmdata event add" or ingest an event CSV.' }));
    } else {
      target.appendChild(simpleTable(
        [{ label: 'Time' }, { label: 'Zone' }, { label: 'Kind' }, { label: 'Text', wrap: true }, { label: 'Source' }],
        state.events.map(function (event) {
          return [fmtDateTime(event.ts), event.zone_id === null ? 'whole farm' : event.zone_id, event.kind, event.text, event.source];
        })
      ));
    }
  }

  function renderLegend() {
    var legend = $('legend');
    legend.textContent = '';
    var shown = {};
    var bucketed = false;
    state.charts.forEach(function (chart) {
      chart.series.forEach(function (series) { shown[series.zone] = true; });
      if (chart.bucket && chart.series.length) bucketed = true;
    });
    state.focusZone = null;
    var zoneCount = 0;
    state.zones.forEach(function (zone) {
      if (!shown[zone]) return;
      zoneCount++;
      var item = el('button', { type: 'button', 'class': 'legend-item', title: 'Highlight zone ' + zone + ' in every chart' },
        [keySwatch(zoneColor(zone)), 'Zone ' + zone]);
      item.addEventListener('pointerenter', function () { setFocusZone(zone); });
      item.addEventListener('pointerleave', function () { setFocusZone(null); });
      item.addEventListener('focus', function () { setFocusZone(zone); });
      item.addEventListener('blur', function () { setFocusZone(null); });
      legend.appendChild(item);
    });
    if (zoneCount > 1) {
      legend.appendChild(el('span', { 'class': 'legend-item', text: '(point at a zone to highlight it)' }));
    }
    if (bucketed) {
      legend.appendChild(el('span', { 'class': 'legend-item' }, [keySwatch(null, 'band'), 'Minimum to maximum inside a bucket']));
    }
    if (state.events.length) {
      legend.appendChild(el('span', { 'class': 'legend-item' }, [keySwatch(null, 'event'), 'Cultivation event']));
    }
  }

  function renderAll() {
    var container = $('charts');
    container.textContent = '';
    container.classList.remove('loading');
    state.hover = null;
    $('tooltip').hidden = true;
    state.charts = (state.results || []).map(buildChart);
    computeDomain();
    state.charts.forEach(function (chart) { container.appendChild(chart.card); });
    renderLegend();
    drawAll();
    renderEvents();

    if (!state.zones.length) showStatus('Farm ' + state.farm.farm_id + ' has no zone and no sample yet.');
    else if (!state.selectedZones.length) showStatus('Select at least one zone.');
    else if (!state.selectedMetrics.length) {
      var any = state.metrics.some(function (metric) { return metric.has_data; });
      showStatus(any ? 'Select at least one metric.' : 'Farm ' + state.farm.farm_id + ' has no sample yet.');
    } else showStatus('');
  }

  // --- Database summary and ingest log -------------------------------------

  function loadSummary() {
    api('/api/stats').then(function (stats) {
      var range = stats.first_ts !== null && stats.last_ts !== null
        ? fmtDate(stats.first_ts) + ' to ' + fmtDate(stats.last_ts) : 'no sample yet';
      $('summary').textContent = fmtCount(stats.farms) + ' farms · ' + fmtCount(stats.zones) + ' zones · ' +
        fmtCount(stats.samples) + ' samples · ' + fmtCount(stats.events) + ' events · ' + range +
        ' · times in UTC' + TZ_LABEL;
      var target = $('database');
      target.textContent = '';
      target.appendChild(el('p', { 'class': 'muted', text: 'Schema version ' + stats.schema_version + ' · ' +
        fmtCount(stats.metrics) + ' registered metrics · ' + fmtCount(stats.ingest.files) + ' ingests logged, ' +
        fmtCount(stats.ingest.values_written) + ' values written, ' + fmtCount(stats.ingest.values_skipped) + ' values skipped.' }));
      if (stats.categories.length) {
        target.appendChild(simpleTable(
          [{ label: 'Category' }, { label: 'Metrics with data', num: true }, { label: 'Samples', num: true }, { label: 'First sample' }, { label: 'Last sample' }],
          stats.categories.map(function (c) {
            return [c.category, fmtCount(c.metrics_with_data), fmtCount(c.samples), fmtDateTime(c.first_ts), fmtDateTime(c.last_ts)];
          })
        ));
      }
    }).catch(function (error) {
      $('summary').textContent = 'Failed to load the database summary: ' + error.message;
    });

    api('/api/ingests', { limit: 200 }).then(function (rows) {
      var target = $('ingests');
      target.textContent = '';
      if (!rows.length) {
        target.appendChild(el('p', { 'class': 'message', text: 'Nothing was ingested yet.' }));
        return;
      }
      target.appendChild(el('p', { 'class': 'muted', text: 'The ' + rows.length + ' most recent ingests, newest first.' }));
      target.appendChild(simpleTable(
        [{ label: 'At' }, { label: 'Format' }, { label: 'Rows', num: true }, { label: 'Written', num: true },
         { label: 'Skipped', num: true }, { label: 'File', wrap: true }, { label: 'Note', wrap: true }],
        rows.map(function (row) {
          return [fmtDateTime(row.at), row.format, fmtCount(row.rows_read), fmtCount(row.values_written),
            fmtCount(row.values_skipped), row.path, row.note];
        })
      ));
    }).catch(function (error) {
      $('ingests').textContent = 'Failed to load the ingest log: ' + error.message;
    });
  }

  // --- Start ---------------------------------------------------------------

  function init() {
    bindControls();
    readHash();
    syncRangeControls();
    loadSummary();
    api('/api/farms').then(function (farms) {
      state.farms = farms;
      var select = $('farm');
      select.textContent = '';
      if (!farms.length) {
        showStatus('The database holds no farm yet. Add data with "farmdata ingest <path>" and reload this page.');
        return;
      }
      farms.forEach(function (farm) {
        var label = farm.farm_id + (farm.name ? ' · ' + farm.name : '');
        select.appendChild(el('option', { value: farm.farm_id, text: label }));
      });
      select.disabled = false;
      var wanted = state.pending.farm;
      var known = farms.some(function (farm) { return farm.farm_id === wanted; });
      if (!known) state.pending = {};
      return selectFarm(known ? wanted : farms[0].farm_id);
    }).catch(function (error) {
      showStatus('Failed to load the farms: ' + error.message, true);
    });

    // Redraw (no refetch) when the width changes.
    var lastWidth = 0;
    var frame = null;
    if (window.ResizeObserver) {
      new ResizeObserver(function () {
        var width = $('charts').clientWidth;
        if (width === lastWidth) return;
        lastWidth = width;
        cancelAnimationFrame(frame);
        frame = requestAnimationFrame(function () {
          clearHover();
          drawAll();
        });
      }).observe($('charts'));
    }
  }

  init();
})();
