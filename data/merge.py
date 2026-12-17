import importlib.util, json, collections, re

FILES = ['chunk_a1','chunk_a2','chunk_b1','chunk_b2','chunk_c1','chunk_c2','chunk_c3','chunk_d1','chunk_d2','chunk_e1','chunk_e2','chunk_f']

DROP = {"Anduril (Lattice)", "Mitsubishi Heavy Industries Aero", "Tesla (Optimus)"}

SECTORS = {
 "ai":      ("Artificial intelligence", "Foundation models, applied AI and AI services."),
 "compute": ("AI chips & compute", "CPUs, GPUs, accelerators and accelerator interconnects."),
 "semi":    ("Semiconductors & foundry", "Chip manufacturing, memory and specialty processes."),
 "semieq":  ("Chip equipment & materials", "Lithography, deposition, inspection, EDA and wafer materials."),
 "quantum": ("Quantum technology", "Quantum computing, control, sensing and quantum-safe networking."),
 "space":   ("Space launch & satellites", "Launchers, satellites, constellations and in-orbit services."),
 "aero":    ("Aerospace & aviation", "Aircraft, engines, structures and advanced air mobility."),
 "drone":   ("Drones & autonomous flight", "Uncrewed aircraft, delivery drones and counter-UAS."),
 "robot":   ("Robotics & humanoids", "Humanoids, mobile manipulators, surgical and field robots."),
 "auto":    ("Industrial automation & logistics", "Factory automation, cobots and warehouse robotics."),
 "ev":      ("Electric vehicles & autonomy", "EV makers, robotaxis and autonomous driving software."),
 "charge":  ("Charging & mobility", "Charging hardware, networks and mobility infrastructure."),
 "battery": ("Batteries & storage", "Cell manufacturing, next-gen chemistry, long-duration storage and recycling."),
 "nuclear": ("Nuclear fission & SMRs", "Reactor vendors, fuel cycle, microreactors and regulators."),
 "fusion":  ("Fusion & artificial sun", "Private fusion ventures, national tokamaks and laser ignition."),
 "solar":   ("Solar & renewables", "Silicon, thin film, perovskite tandems and trackers."),
 "power":   ("Wind, hydro & geothermal", "Turbines, tidal, hydro and geothermal developers."),
 "hydrogen":("Hydrogen & clean fuels", "Electrolysers, fuel cells and hydrogen supply chains."),
 "grid":    ("Grid & power electronics", "HVDC, transmission, inverters and SiC/GaN power devices."),
 "materials":("Materials & metallurgy", "Green steel, aluminium, composites, graphene and specialty materials."),
 "mining":  ("Mining & critical minerals", "Rare earths, lithium, nickel, copper and processing."),
 "mfg":     ("Advanced manufacturing", "Metal additive manufacturing, cold spray and digital production."),
 "bio":     ("Biotech & health", "AI drug discovery, gene editing, RNA and vaccines."),
 "climate": ("Climate, agri & food", "Carbon removal, microbial inputs, alt-protein and water."),
 "defence": ("Defence & dual-use", "Primes, autonomy, missiles, electronic warfare and directed energy."),
 "fintech": ("Fintech & digital commerce", "Payments, banking, marketplaces and logistics platforms."),
 "lab":     ("National labs & agencies", "Public research institutes, space agencies and regulators."),
}
TYPES = {"st":"Startup","pv":"Private company","pub":"Public company","gov":"Government","lab":"Research institute"}

def load():
    rows = []
    for f in FILES:
        spec = importlib.util.spec_from_file_location(f, f + '.py')
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        rows.extend(m.DATA)
    return rows

rows = load()
print("raw", len(rows))
clean, seen = [], set()
for t in rows:
    assert len(t) == 8, t
    name, country, region, sector, typ, what, edge, site = [x.strip() for x in t]
    if name in DROP: continue
    assert sector in SECTORS, (name, sector)
    assert typ in TYPES, (name, typ)
    assert site.startswith("http"), (name, site)
    if name in seen:
        print("DUP SKIPPED", name); continue
    seen.add(name)
    clean.append({"n":name,"c":country,"r":region,"s":sector,"t":typ,"w":what,"e":edge,"u":site})

print("clean", len(clean))
print("countries", len(set(x["c"] for x in clean)))
print("sectors", len(set(x["s"] for x in clean)))
print(collections.Counter(x["r"] for x in clean).most_common())
print(collections.Counter(x["t"] for x in clean))
print(sorted(set(x["c"] for x in clean)))
for x in clean:
    if x["r"] == "Israel": x["r"] = "Middle East"
    if x["c"] in ("Russia","Kazakhstan"): x["r"] = "Eurasia"
print(collections.Counter(x["r"] for x in clean).most_common())
json.dump(clean, open("companies.json","w"), ensure_ascii=False, separators=(",",":"))
print("bytes", len(open("companies.json").read()))
