package app.lastlantern.core;
import java.util.*;
/** A small strict reader: maps, lists, strings, doubles, booleans and null. */
public final class Json {
    private final String s; private int i;
    private Json(String s) { this.s = s; }
    public static Object read(String s) { Json j = new Json(s); Object o = j.value(0); j.gap(); if (j.i != s.length()) throw j.bad(); return o; }
    private RuntimeException bad() { return new IllegalArgumentException("bad JSON at " + i); }
    private void gap() { while (i < s.length() && s.charAt(i) <= ' ') i++; }
    private char at() { if (i >= s.length()) throw bad(); return s.charAt(i); }
    private Object value(int deep) {
        if (deep > 40) throw bad(); gap(); char c = at();
        if (c == '{') { i++; Map<String, Object> m = new HashMap<String, Object>(); gap(); if (at() == '}') { i++; return m; } while (true) { gap(); String k = str(); gap(); if (at() != ':') throw bad(); i++; m.put(k, value(deep + 1)); gap(); c = at(); i++; if (c == '}') return m; if (c != ',') throw bad(); } }
        if (c == '[') { i++; List<Object> l = new ArrayList<Object>(); gap(); if (at() == ']') { i++; return l; } while (true) { l.add(value(deep + 1)); gap(); c = at(); i++; if (c == ']') return l; if (c != ',') throw bad(); } }
        if (c == '"') return str(); if (s.startsWith("true", i)) { i += 4; return true; } if (s.startsWith("false", i)) { i += 5; return false; } if (s.startsWith("null", i)) { i += 4; return null; }
        int a = i; while (i < s.length() && "+-.eE0123456789".indexOf(s.charAt(i)) >= 0) i++; if (a == i) throw bad(); return Double.valueOf(s.substring(a, i));
    }
    private String str() {
        if (at() != '"') throw bad(); i++; StringBuilder b = new StringBuilder();
        while (true) { char c = at(); i++; if (c == '"') return b.toString(); if (c != '\\') { b.append(c); continue; } c = at(); i++; if (c == 'u') { if (i + 4 > s.length()) throw bad(); b.append((char) Integer.parseInt(s.substring(i, i + 4), 16)); i += 4; } else b.append(c == 'n' ? '\n' : c == 't' ? '\t' : c == 'r' ? '\r' : c == 'b' ? '\b' : c == 'f' ? '\f' : c); }
    }
}
