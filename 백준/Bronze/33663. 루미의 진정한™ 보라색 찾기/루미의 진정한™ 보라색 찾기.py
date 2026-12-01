h_lo, h_hi = map(int, input().split())
s_lo, s_hi = map(int, input().split())
v_lo, v_hi = map(int, input().split())

r, g, b = map(int, input().split())

v = max(r, g, b)
m = min(r, g, b)

s = 255 * (v - m) / v

if v == r:
    h = 60 * (g - b) / (v - m)
elif v == g:
    h = 120 + 60 * (b - r) / (v - m)
else:
    h = 240 + 60 * (r - g) / (v - m)

if h < 0:
    h += 360

if h_lo <= h <= h_hi and s_lo <= s <= s_hi and v_lo <= v <= v_hi:
    print("Lumi will like it.")
else:
    print("Lumi will not like it.")