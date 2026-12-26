'use strict';

/* The part of the DOM that the Catena page uses, under node, and a reader for
 * the page's own index.html. The markup under test is always the real file:
 * a copy of it here could keep an element the page no longer has. */

const fs = require('fs');

const ENTITIES = { amp: '&', lt: '<', gt: '>', quot: '"', nbsp: '\u00a0' };
const VOID = new Set(['meta', 'link', 'input', 'br', 'hr', 'img']);
const BUBBLES = new Set(['click', 'input', 'change', 'submit', 'keydown', 'focusin', 'pointerdown', 'mousedown', 'copy', 'toggle']);

let document = null;

class TextNode {
  constructor(text) { this.nodeType = 3; this.parentNode = null; this.data = String(text); }
  get textContent() { return this.data; }
  set textContent(value) { this.data = String(value); }
  get nextSibling() { return sibling(this, 1); }
  get previousSibling() { return sibling(this, -1); }
}

const sibling = (node, step) => {
  const all = node.parentNode ? node.parentNode.childNodes : [];
  return all[all.indexOf(node) + step] || null;
};

class ClassList {
  constructor(node) { this.node = node; }
  _names() { return this.node.className ? this.node.className.split(/\s+/).filter(Boolean) : []; }
  add(...names) {
    const held = this._names();
    for (const name of names) if (!held.includes(name)) held.push(name);
    this.node.className = held.join(' ');
  }
  remove(...names) { this.node.className = this._names().filter((one) => !names.includes(one)).join(' '); }
  contains(name) { return this._names().includes(name); }
  toggle(name, force) {
    const on = force === undefined ? !this.contains(name) : Boolean(force);
    if (on) this.add(name); else this.remove(name);
    return on;
  }
}

/* -------------------------------------------------------- selectors */

function compound(node, text) {
  const pieces = text.match(/^[a-z0-9*]+|[#.][\w-]+|\[[^\]]+\]|:[\w-]+(?:\([^)]*\))?/gi) || [];
  if (pieces.join('') !== text) throw new Error('selector not supported: ' + text);
  return pieces.every((one) => {
    if (one === '*') return true;
    if (one[0] === '#') return node.id === one.slice(1);
    if (one[0] === '.') return node.classList.contains(one.slice(1));
    if (one[0] === '[') {
      const [, name, , value] = /^\[([\w-]+)(=["']?([^"'\]]*)["']?)?\]$/.exec(one);
      const held = name === 'hidden' ? (node.hidden ? '' : null) : node.getAttribute(name);
      return held !== null && (value === undefined || held === value);
    }
    if (one === ':checked') {
      return node.localName === 'option' ? Boolean(node.closest('select')) && node.closest('select')._chosen() === node : Boolean(node.checked);
    }
    if (one[0] === ':') throw new Error('selector not supported: ' + text);
    return node.localName === one.toLowerCase();
  });
}

function selects(node, selector, scope) {
  return selector.split(',').some((alone) => {
    const steps = alone.trim().replace(/\s*>\s*/g, ' > ').split(/\s+/);
    const back = (at, i) => {
      if (steps[i] === ':scope') return at === scope && i === 0;
      if (!at || at.nodeType !== 1 || !compound(at, steps[i])) return false;
      if (i === 0) return true;
      if (steps[i - 1] === '>') return back(at.parentNode, i - 2);
      for (let up = at.parentNode; up; up = up.parentNode) if (back(up, i - 1)) return true;
      return false;
    };
    return back(node, steps.length - 1);
  });
}

/* --------------------------------------------------------- elements */

class Element {
  constructor(tag) {
    this.nodeType = 1;
    this.localName = String(tag).toLowerCase();
    this.tagName = this.localName.toUpperCase();
    this.childNodes = [];
    this.parentNode = null;
    this.attributes = Object.create(null);
    this.listeners = Object.create(null);
    this.className = '';
    this.hidden = false;
    this.disabled = false;
    this.style = { setProperty(name, value) { this[name] = value; } };
    this.scrollTop = this.scrollHeight = this.clientHeight = this.offsetHeight = 0;
    this.dataset = new Proxy({}, {
      get: (_, name) => { const held = this.getAttribute(dashed(name)); return held === null ? undefined : held; },
      set: (_, name, value) => { this.setAttribute(dashed(name), value); return true; }
    });
  }
  get classList() { return new ClassList(this); }
  get firstChild() { return this.childNodes[0] || null; }
  get lastChild() { return this.childNodes[this.childNodes.length - 1] || null; }
  get children() { return this.childNodes.filter((one) => one.nodeType === 1); }
  get nextSibling() { return sibling(this, 1); }
  get previousSibling() { return sibling(this, -1); }
  get isConnected() { return Boolean(document) && document.documentElement.contains(this); }
  get id() { return this.attributes.id || ''; }
  set id(value) { this.attributes.id = String(value); }
  /* `lang` REFLECTS: the setter writes the content attribute and makes a string
   * of whatever it is given. A shim that kept it as a plain property hid
   * `lang="[object Object]"` from every test while a browser showed it. */
  get lang() { return this.attributes.lang || ''; }
  set lang(value) { this.attributes.lang = String(value); }
  append(...nodes) { for (const node of nodes) this.appendChild(typeof node === 'string' ? new TextNode(node) : node); }
  appendChild(child) { return this.insertBefore(child, null); }
  insertBefore(child, before) {
    if (child.parentNode) child.parentNode.removeChild(child);
    const at = before ? this.childNodes.indexOf(before) : this.childNodes.length;
    if (at < 0) throw new Error('insertBefore: the reference node is not a child of this node');
    child.parentNode = this;
    this.childNodes.splice(at, 0, child);
    this._childrenChanged();
    return child;
  }
  removeChild(child) {
    const at = this.childNodes.indexOf(child);
    if (at < 0) throw new Error('removeChild: not a child of this node');
    // A browser moves focus to the body when what holds it goes away.
    if (document && child.nodeType === 1 && child.contains(document.activeElement)) document.activeElement = document.body;
    this.childNodes.splice(at, 1);
    child.parentNode = null;
    this._childrenChanged();
    return child;
  }
  remove() { if (this.parentNode) this.parentNode.removeChild(this); }
  _childrenChanged() {}
  setAttribute(name, value) { this.attributes[name] = String(value); }
  getAttribute(name) { return name in this.attributes ? this.attributes[name] : null; }
  hasAttribute(name) { return name in this.attributes; }
  removeAttribute(name) { delete this.attributes[name]; }
  contains(node) {
    while (node) { if (node === this) return true; node = node.parentNode; }
    return false;
  }
  matches(selector) { return selects(this, selector); }
  closest(selector) {
    for (let node = this; node && node.nodeType === 1; node = node.parentNode) if (selects(node, selector)) return node;
    return null;
  }
  querySelectorAll(selector) { return this.descendants().filter((one) => selects(one, selector, this)); }
  querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
  focus() {
    if (this.disabled || this.closest('[hidden]')) return;
    document.activeElement = this;
    this.dispatch('focus');
    this.dispatch('focusin');
  }
  blur() { if (document.activeElement === this) document.activeElement = document.body; }
  select() {}
  click() { if (!this.disabled) this.dispatch('click'); }
  scrollIntoView() {}
  getBoundingClientRect() { return { top: 0, left: 0, right: 0, bottom: 0, width: 0, height: 0 }; }
  getClientRects() { return this.isConnected && !this.closest('[hidden]') ? [this.getBoundingClientRect()] : []; }
  addEventListener(type, handler) { (this.listeners[type] = this.listeners[type] || []).push(handler); }
  removeEventListener(type, handler) { this.listeners[type] = (this.listeners[type] || []).filter((one) => one !== handler); }
  dispatch(type, more) {
    let stopped = false;
    const event = Object.assign({ type, target: this, defaultPrevented: false,
      preventDefault() { event.defaultPrevented = true; }, stopPropagation() { stopped = true; } }, more);
    for (let node = this; node && !stopped; node = BUBBLES.has(type) ? node.parentNode || (node === document ? null : document) : null) {
      for (const handler of node.listeners[type] || []) handler.call(node, event);
      if (node === document) break;
    }
    return event;
  }
  get textContent() { return this.childNodes.map((one) => one.textContent).join(''); }
  set textContent(value) {
    while (this.childNodes.length) this.removeChild(this.childNodes[0]);
    if (value !== '' && value !== null && value !== undefined) this.appendChild(new TextNode(value));
  }
  descendants() {
    const out = [];
    const walk = (node) => {
      for (const child of node.childNodes) if (child.nodeType === 1) { out.push(child); walk(child); }
    };
    walk(this);
    return out;
  }
}

const dashed = (name) => 'data-' + String(name).replace(/[A-Z]/g, (one) => '-' + one.toLowerCase());

/* The one element that needs real semantics: assigning a value no option
 * carries selects nothing and reads back empty. */
class SelectElement extends Element {
  constructor(tag) { super(tag); this.selectedIndex = -1; }
  get options() { return this.descendants().filter((one) => one.localName === 'option'); }
  _chosen() { return this.options[this.selectedIndex] || null; }
  _childrenChanged() {
    const options = this.options;
    if (!options.length) this.selectedIndex = -1;
    else if (this.selectedIndex < 0 && options.length === 1) this.selectedIndex = 0;
  }
  get value() {
    const one = this._chosen();
    return !one || one.value === undefined ? '' : String(one.value);
  }
  set value(wanted) {
    this.selectedIndex = this.options.findIndex((one) => String(one.value === undefined ? '' : one.value) === String(wanted));
  }
}

const createElement = (tag) => (String(tag).toLowerCase() === 'select' ? new SelectElement(tag) : new Element(tag));

/* -------------------------------------------------------- the page */

const plain = (text) => text.replace(/&([a-z]+|#\d+);/gi, (whole, name) => {
  if (name[0] === '#') return String.fromCodePoint(Number(name.slice(1)));
  if (!(name in ENTITIES)) throw new Error('entity not supported: ' + whole);
  return ENTITIES[name];
});

function parseInto(root, html) {
  let at = root;
  for (const [whole, shut, tag, inside, text] of html.matchAll(/<!--[\s\S]*?-->|<!DOCTYPE[^>]*>|<(\/?)([a-z][a-z0-9]*)((?:[^>"']|"[^"]*"|'[^']*')*)>|([^<]+)/gi)) {
    if (text !== undefined) { at.appendChild(new TextNode(plain(text))); continue; }
    if (tag === undefined) continue;
    const name = tag.toLowerCase();
    if (shut) {
      if (at.localName !== name) throw new Error('index.html closes <' + name + '> inside <' + at.localName + '>');
      at = at.parentNode;
      continue;
    }
    const node = createElement(name);
    for (const [, key, , said] of inside.matchAll(/([\w-]+)(\s*=\s*"([^"]*)")?/g)) {
      const value = plain(said || '');
      if (key === 'class') node.className = value;
      else if (['hidden', 'disabled', 'checked', 'open'].includes(key)) node[key] = true;
      else {
        node.setAttribute(key, value);
        if (['value', 'name', 'type', 'href', 'src'].includes(key)) node[key] = value;
      }
    }
    if (name === 'input' && node.value === undefined) node.value = '';
    at.appendChild(node);
    if (!VOID.has(name)) at = node;
  }
  if (at !== root) throw new Error('index.html leaves <' + at.localName + '> open');
}

/** A document made from a page's own HTML file, and the scripts it names, in order. */
function openPage(path) {
  const holder = new Element('#document');
  document = {
    documentElement: holder, body: holder, activeElement: null, title: '',
    listeners: Object.create(null),
    createElement, createTextNode: (text) => new TextNode(text),
    getElementById: (id) => holder.descendants().find((one) => one.id === id) || null,
    querySelector: (selector) => holder.querySelector(selector),
    querySelectorAll: (selector) => holder.querySelectorAll(selector),
    addEventListener: (type, handler) => { (document.listeners[type] = document.listeners[type] || []).push(handler); },
    execCommand: () => false
  };
  parseInto(holder, fs.readFileSync(path, 'utf8'));
  document.documentElement = holder.children[0];
  document.head = document.documentElement.children[0];
  document.body = document.activeElement = document.documentElement.children[1];
  document.title = document.querySelector('title').textContent;
  return { document, scripts: document.querySelectorAll('script').map((one) => one.src) };
}

module.exports = { openPage, Element, TextNode };
