"""Approximation model for the OPEN oil/coolant claims (Cowork, 2026-12-13).
Fuel CH1.87 (petrol, Hcv 1.87, Ocv 0). Dry-basis exhaust, water-gas K=3.5. Brettschneider analyser lambda,
HC as n-hexane ppm with K1=6 and an NDIR response factor r (fraction of real HC the bench reads)."""
import math
H=1.87; K=3.5
def burn(lam):
    """moles per mole fuel carbon: returns dry fractions CO2, CO, O2, H2 (rich via water-gas)."""
    a=(1+H/4)*lam  # O2 per C
    if lam>=1:
        co2,co,h2,h2o=1,0,0,H/2; o2=a-(1+H/4)
    else:
        # solve CO, H2 with O balance and water-gas K = (CO*H2O)/(CO2*H2)
        def f(co):
            co2=1-co; o_avail=2*a; h2o=o_avail-2*co2-co; h2=H/2-h2o
            return co*h2o-K*co2*h2, co2,h2,h2o
        lo,hi=0.0,1.0
        for _ in range(200):
            m=(lo+hi)/2; v=f(m)[0]
            if v>0: hi=m
            else: lo=m
        co=lo; _,co2,h2,h2o=f(co); o2=0
    n2=3.76*a
    dry=co2+co+o2+h2+n2
    return dict(CO2=co2/dry*100,CO=co/dry*100,O2=o2/dry*100,H2=h2/dry*100,dry=dry)
def brett(CO2,CO,O2,HCppm):
    hc=HCppm*1e-4
    num=CO2+CO/2+O2+((H/4)*(3.5/(3.5+CO/CO2)))*(CO2+CO)
    den=(1+H/4)*(CO2+CO+6*hc)
    return num/den
def mix(parts):
    """parts: list of (weight_by_carbon, dict) -> combine dry streams; unburned charge carries fuel as HC."""
    pass
if __name__=="__main__":
    print("true lam -> dry CO2 CO O2 , analyser lam (HC=0)")
    for lam in (0.94,0.95,0.96,0.97,0.98,1.0,1.02,1.05,1.085,1.3,1.5,2.5):
        g=burn(lam); print(f"{lam:5.3f} CO2 {g['CO2']:5.2f} CO {g['CO']:5.2f} O2 {g['O2']:5.2f} -> {brett(g['CO2'],g['CO'],g['O2'],0):.3f}")
    # misfire: fraction m of cylinders pass unburned stoich charge; others burn at lam_b. Fuel in unburned as HC (C6H14 equiv: ppm hexane = C atoms/6)
    print("\nmisfire fraction m, burning cyl lam_b, NDIR response r -> O2, HC ppm hex, analyser lam")
    for m in (0.02,0.05,0.25):
      for lam_b in (1.0,0.95):
        for r in (1.0,0.5):
            g=burn(lam_b); a_b=(1+H/4)*lam_b
            # per mole C total: burned (1-m) mol C, unburned m mol C with air (1+H/4)*1.0*m O2
            dryb=g['dry']*(1-m)
            o2u=(1+H/4)*m; n2u=3.76*o2u
            dry=dryb+o2u+n2u+m/6  # hexane-equivalent molecules
            CO2=g['CO2']/100*dryb/dry*100; CO=g['CO']/100*dryb/dry*100; O2=(g['O2']/100*dryb+o2u)/dry*100
            HC=(m/6)/dry*1e6*r
            print(f"m {m:4.2f} lam_b {lam_b:4.2f} r {r:3.1f} -> O2 {O2:5.2f} CO {CO:4.2f} HC {HC:7.0f} lam {brett(CO2,CO,O2,HC):.3f}")
