import json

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

data = open("companies.json").read()
tpl = open("template.html").read()
html = (tpl.replace("__DATA__", data)
           .replace("__SECTORS__", json.dumps(SECTORS))
           .replace("__TYPES__", json.dumps(TYPES)))
out = "../index.html"
open(out, "w").write(html)
print(out, len(html), "bytes")
