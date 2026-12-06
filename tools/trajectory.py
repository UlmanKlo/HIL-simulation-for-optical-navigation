import spiceypy as spice

META_KERNEL = "hera.mk"
# Load files
spice.furnsh(META_KERNEL)


utc_time = "2027 july 24 12:00:00"

print(f"Converting UTC Time: {utc_time}")
# Convert utctime to ET.
et = spice.str2et(utc_time)
print(f"   ET seconds past J2000: {et:16.3f}")

cov = spice.cell_double(2) # coverage
#           file                                        ID for HERA     out
spice.spkcov("/home/adam/fit/bp/hera/kernels/spk/hera_sc_PO_LPO_EMA_2024_v05.bsp", spice.bods2c("HERA"), cov)

# Add 1 mim margin to the window to prevent errors
a, b = spice.wnfetd(cov, 0)
window = spice.cell_double(2)
spice.wninsd(a + 60, b - 60, window)

result = spice.cell_double(200)
#            target       abcorr  observer relation  dist[km] adjust step[s] intervals
spice.gfdist("DIMORPHOS", "NONE", "HERA",    "=",       5.0,    0.0,   600.0,  1000,   window, result)

print(f"Num of findings: {len(result)}")

for i in range(spice.wncard(result)):
    et, _ = spice.wnfetd(result, i)
    pos, _ = spice.spkpos("HERA", et, "ECLIPJ2000", "NONE", "DIMORPHOS")