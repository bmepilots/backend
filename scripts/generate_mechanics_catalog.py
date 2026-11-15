"""Original second-midterm problems. Standard-library only; deterministic UTF-8 output.

Source scope, assumptions and independent checks: docs/STUDY_MIDTERM_2.md.
Never place solution ordinates in public visual metadata: plots reference answer fields.
"""
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
exercises = []


def num(id, label, value, unit, explanation, points=1):
    assert math.isfinite(value)
    return dict(id=id, label=label, kind="numeric", unit=unit, options=[],
                expected=format(value, ".12g"), explanation=explanation, points=points)


def choice(id, label, answer, alternatives, explanation, points=1):
    options = list(alternatives)
    random.Random(id + label).shuffle(options)
    return dict(id=id, label=label, kind="choice", unit="", options=options,
                expected=answer, explanation=explanation, points=points)


def point(x, field=None, y=None, xfield=None, slope=None):
    return dict(x=x, y=y, field=field, xField=xfield, slope=slope)


def chart(title, x, y, kind, points):
    return dict(title=title, xLabel=x, yLabel=y, kind=kind, points=points)


def visual(kind, title, caption, values=None, samples=None, charts=None):
    return dict(kind=kind, title=title, caption=caption, values=values or {},
                samples=samples or [], charts=charts or [])


def add(id, title, topic, level, prompt, hint, fields, steps, graphic=None):
    exercises.append(dict(id="m2-" + id, title=title, topic=topic, difficulty=level,
                          prompt=prompt, hint=hint, circuit=None, constants={}, fields=fields,
                          steps=steps, visual=graphic))
    return exercises[-1]["id"]


MEASURE = "Measurements"
BEAM = "Statics and beams"
MOTION = "Motion and dynamics"
SPRING = "Springs and energy"

# Six focused exercises per topic, with genuinely different methods and harder extensions.
data = [9.8, 10.1, 9.9, 10.4, 10.3, 10.1]
mean = sum(data) / len(data)
add("mean", "A repeatable measurement", MEASURE, "Foundation",
    "Six travel times are 9.8, 10.1, 9.9, 10.4, 10.3 and 10.1 s. Find their mean and range.",
    "Count repeated observations separately.",
    [num("mean", "Arithmetic mean", mean, "s", "Sum = 60.6 s; divide by 6 to obtain 10.1 s."),
     num("range", "Range", .6, "s", "10.4 - 9.8 = 0.6 s.")],
    ["Add all six observations, then divide by six.", "Subtract the minimum from the maximum."],
    visual("data", "Measured travel times", "Each value is one independent observation.", samples=data))
add("variance", "Which denominator?", MEASURE, "Developing",
    "Measured lengths are 18, 20, 20 and 22 mm. Compute the corrected sample variance and sample standard deviation, both using n - 1.",
    "Compute squared deviations from the sample mean first.",
    [num("variance", "Sample variance", 8/3, "mm2", "The mean is 20 mm; squared deviations sum to 8 mm2. Divide by 3."),
     num("sd", "Sample standard deviation", math.sqrt(8/3), "mm", "Take the square root of the sample variance. It is not generally an unbiased estimator of population standard deviation.")],
    ["Mean = 20 mm.", "s² = (4 + 0 + 0 + 4)/(4 - 1) = 8/3 mm².", "s = 1.632993 mm."])
add("error", "Signed measurement error", MEASURE, "Foundation",
    "A reference length is 200 mm; the instrument reads 203 mm. Report signed error and signed relative error as a percentage.",
    "Error means measured minus reference.",
    [num("error", "Signed error", 3, "mm", "203 - 200 = +3 mm."),
     num("relative", "Relative error", 1.5, "%", "100 × 3/200 = +1.5%.")],
    ["The instrument overreads by 3 mm.", "Relative error uses the reference value in the denominator."])
add("uncertainty", "A cylinder's uncertainty budget", MEASURE, "Challenge",
    "A cylinder has diameter 40.0 ± 0.2 mm and length 120 ± 1 mm. Use first-order WORST-CASE error bounds for V = πd²L/4. Find nominal volume in mm3 and the relative volume bound in percent. This is not a statistical root-sum-square uncertainty.",
    "For a product, add absolute relative bounds with the powers as multipliers.",
    [num("volume", "Nominal volume", math.pi*40**2*120/4, "mm3", "V = π × 40² × 120 / 4."),
     num("bound", "Worst-case relative bound", 100*(2*.2/40+1/120), "%", "ΔV/V ≈ 2Δd/d + ΔL/L = 0.0183333.")],
    ["Differentiate V with respect to d and L.", "Add absolute contributions for the stated worst-case model.", "The first-order relative bound is 1.83333%."])
add("regression", "Calibrate a force sensor", MEASURE, "Challenge",
    "Fit F = a x + b by unweighted least squares to (x in mm, F in N): (0,1), (1,3), (2,4), (3,6). Find slope, intercept and predicted force at x = 4 mm.",
    "a = Σ(x-x̄)(F-F̄) / Σ(x-x̄)².",
    [num("slope", "Slope a", 1.6, "N/mm", "x̄ = 1.5, F̄ = 3.5; covariance sum = 8 and squared-x sum = 5."),
     num("intercept", "Intercept b", 1.1, "N", "b = 3.5 - 1.6 × 1.5 = 1.1 N."),
     num("prediction", "Predicted force", 7.5, "N", "1.6 × 4 + 1.1 = 7.5 N; this extrapolates beyond the data.")],
    ["Compute both means.", "Divide the cross-deviation sum by the squared-x sum.", "Find b from the means, then evaluate at x = 4 mm."])
add("density", "Unequal bins, equal meaning", MEASURE, "Challenge",
    "Twenty times fall in bins [0,1), [1,3), [3,6] s with counts 4, 8, 8. Find each relative frequency density and the probability of 2 ≤ t ≤ 4 s under the piecewise-uniform histogram model. Enter probability as a fraction.",
    "Density = count / (sample size × bin width); integrate overlap widths.",
    [num("d1", "Density: 0–1 s", .2, "1/s", "4/(20 × 1) = 0.2 per second."),
     num("d2", "Density: 1–3 s", .2, "1/s", "8/(20 × 2) = 0.2 per second."),
     num("d3", "Density: 3–6 s", 2/15, "1/s", "8/(20 × 3) = 0.133333 per second."),
     num("probability", "Model probability: 2–4 s", 1/3, "", "The overlaps are 1 s in each of the last two bins: 0.2 + 0.133333 = 1/3.")],
    ["Use area, not bar height, for probability.", "The three full-bin areas sum to 1.", "Within-bin uniformity is a model assumption, not information about exact observations."],
    visual("histogram", "Density histogram", "Bars use your answers. Bin widths are 1, 2 and 3 s.", charts=[chart("Relative frequency density", "Time (s)", "Density (1/s)", "bars", [point(0,"d1"),point(1,"d2"),point(3,"d3"),point(6,y=0)])]))

add("components", "Resolve an inclined force", BEAM, "Foundation",
    "A 200 N force points down and right, 30° below the positive horizontal axis. Take right and up as positive. Find Fx and Fy.",
    "The angle is measured from the horizontal; keep the downward sign.",
    [num("fx", "Horizontal component", 100*math.sqrt(3), "N", "Fx = 200 cos 30° = +173.205 N."),
     num("fy", "Vertical component", -100, "N", "Fy = -200 sin 30° = -100 N.")],
    ["Draw the horizontal and vertical projections.", "The horizontal component is positive and the vertical component is negative."])
add("moment", "An offset force", BEAM, "Developing",
    "A force F = (30, -40) N acts at r = (0.6, 0.2) m from O. Find its moment about O; counterclockwise is positive.",
    "Use Mz = rx Fy - ry Fx.",
    [num("moment", "Moment about O", -30, "Nm", "0.6 × (-40) - 0.2 × 30 = -30 Nm; clockwise.")],
    ["Both terms contribute a clockwise moment.", "Magnitude is 30 Nm, signed moment is -30 Nm."])
add("central-beam", "A symmetric beam", BEAM, "Foundation",
    "A weightless 4 m beam has a pin at x = 0 and roller at x = 4 m. A 600 N downward point load acts at x = 2 m. Find upward reactions and maximum sagging moment.",
    "Take moments about either support, then balance vertical forces.",
    [num("ay", "Reaction Ay", 300, "N", "Symmetry gives half the load to each support."),
     num("by", "Reaction By", 300, "N", "4By - 600 × 2 = 0."),
     num("moment", "Maximum sagging moment", 600, "Nm", "M(2) = 300 × 2 = 600 Nm.")],
    ["By = 300 N from moment equilibrium.", "Ay = 600 - By = 300 N.", "Shear changes sign at the central load, where moment is maximum."],
    visual("beam", "Symmetric beam", "Right/up positive; sagging moment positive. Beam weight neglected.", values=dict(span=4,p1=2,f1=600,fx=0)))
add("two-loads", "Two loads, one maximum", BEAM, "Challenge",
    "A weightless simply supported 6 m beam carries downward loads of 900 N at x = 1 m and 600 N at x = 4 m. Find Ay, By, and maximum sagging moment. The left support is a pin, the right a roller.",
    "Find the segment where shear changes sign; check moments at both loads.",
    [num("ay", "Reaction Ay", 950, "N", "By = (900 × 1 + 600 × 4)/6 = 550 N; Ay = 950 N."),
     num("by", "Reaction By", 550, "N", "Moment equilibrium about the left support gives 550 N."),
     num("moment", "Maximum sagging moment", 1100, "Nm", "Shear is +950, +50, -550 N; maximum occurs at x = 4 m: 950 × 4 - 900 × 3 = 1100 Nm.")],
    ["Solve support reactions.", "Construct the three constant-shear segments.", "Evaluate M at load positions; the larger value is 1100 Nm."],
    visual("beam", "Two-load beam", "Dimensions are measured from the left pin A.", values=dict(span=6,p1=1,f1=900,p2=4,f2=600,fx=0)))
add("axial-stress", "Size a tension rod", BEAM, "Developing",
    "A circular rod of diameter 10 mm carries 8 kN tension. Find its average axial stress in MPa. Ignore stress concentrations.",
    "1 N/mm2 = 1 MPa. Area = πd²/4.",
    [num("stress", "Axial stress", 8000/(25*math.pi), "MPa", "σ = 8000 / (π × 10² / 4) = 101.859 MPa.")],
    ["Convert 8 kN to 8000 N.", "The cross-sectional area is 78.5398 mm².", "Divide force by area."])
add("bending-stress", "Combine bending and tension", BEAM, "Challenge",
    "A rectangular section is 20 mm wide and 40 mm high. It carries 4 kN tension and a 120 Nm bending moment about its centroidal horizontal axis. Find the largest tensile normal stress in MPa using linear elastic superposition.",
    "I = b h³/12; add N/A and |M| (h/2)/I at the tensile extreme fibre.",
    [num("stress", "Largest tensile stress", 27.5, "MPa", "N/A = 5 MPa; bending = 120000 × 20 / (20 × 40³/12) = 22.5 MPa; total = 27.5 MPa.")],
    ["Convert the moment to 120000 Nmm.", "I = 106666.667 mm⁴.", "The extreme stresses are 5 ± 22.5 MPa; the larger tensile value is 27.5 MPa."])

add("acceleration", "A short acceleration run", MOTION, "Foundation",
    "A cart accelerates uniformly from rest to 12 m/s in 8 s. Find acceleration and distance.",
    "Distance is the area under the straight velocity-time graph.",
    [num("a", "Acceleration", 1.5, "m/s2", "(12 - 0)/8 = 1.5 m/s²."),
     num("s", "Distance", 48, "m", "Average speed = 6 m/s; distance = 6 × 8 = 48 m.")],
    ["Acceleration is the slope of v(t).", "Distance is the triangular area under v(t)."],
    visual("motion", "Velocity profile", "Velocity is given; calculate the slope and area.", charts=[chart("Velocity", "Time (s)", "Speed (m/s)", "line", [point(0,y=0),point(8,y=12)])]))
add("rolling", "Rolling without slipping", MOTION, "Developing",
    "A vehicle changes speed uniformly from 36 to 72 km/h over 150 m. Its wheel diameter is 0.6 m, rolling without slip. Find elapsed time, linear acceleration and wheel angular acceleration.",
    "Convert speeds to m/s. Use radius, not diameter, in a = αr.",
    [num("time", "Elapsed time", 10, "s", "t = 2s/(v0+v1) = 300/30 = 10 s."),
     num("a", "Linear acceleration", 1, "m/s2", "(20-10)/10 = 1 m/s²."),
     num("alpha", "Angular acceleration", 10/3, "rad/s2", "α = a/(D/2) = 1/0.3 = 3.33333 rad/s².")],
    ["36 km/h = 10 m/s and 72 km/h = 20 m/s.", "Use mean velocity for time.", "Divide linear acceleration by wheel radius."])
add("braking", "Stop before the marker", MOTION, "Developing",
    "A trolley moves at 15 m/s and brakes uniformly to rest in 75 m. Find signed acceleration and stopping time. Forward is positive.",
    "Use v² - v0² = 2aΔx before calculating time.",
    [num("a", "Braking acceleration", -1.5, "m/s2", "a = (0²-15²)/(2 × 75) = -1.5 m/s²."),
     num("time", "Stopping time", 10, "s", "t = (0-15)/(-1.5) = 10 s.")],
    ["The acceleration must be negative.", "The triangular velocity-time area is 75 m."])
add("coasting", "Infer rolling resistance", MOTION, "Challenge",
    "A 1400 kg vehicle coasts on level ground from 90 to 81 km/h in 10 s. Model resistance as a constant force and ignore rotating inertia. Find signed resistance force and distance needed to coast from 90 to 54 km/h.",
    "Infer acceleration from the first interval, then apply it to the second.",
    [num("force", "Signed resistance force", -350, "N", "Acceleration = (22.5-25)/10 = -0.25 m/s²; F = 1400a = -350 N."),
     num("distance", "Distance from 90 to 54 km/h", 800, "m", "s = (15²-25²)/(2 × -0.25) = 800 m.")],
    ["Convert all speeds to m/s.", "Use Newton's second law to infer the force.", "Reuse the constant acceleration for the requested speed change."])
add("traction", "Power while accelerating", MOTION, "Challenge",
    "A 1000 kg vehicle accelerates at 1.2 m/s2 while moving at 20 m/s on level ground. Opposing resistance is 300 N. Ignore wheel inertia. Find traction force and instantaneous mechanical power.",
    "The traction force must overcome resistance as well as accelerate the mass.",
    [num("force", "Traction force", 1500, "N", "Ftraction - 300 = 1000 × 1.2, hence Ftraction = 1500 N."),
     num("power", "Traction power", 30000, "W", "P = Ftraction v = 1500 × 20 = 30000 W.")],
    ["Write the signed force balance.", "Multiply traction force by the instantaneous speed."])
add("rotation", "Accelerate a rotor", MOTION, "Developing",
    "A rotor has inertia 0.8 kg m2. A 12 Nm driving torque opposes a 2 Nm friction torque. Starting at 5 rad/s, find angular acceleration and angular speed after 4 s.",
    "Use net torque in M = Iα.",
    [num("alpha", "Angular acceleration", 12.5, "rad/s2", "α = (12-2)/0.8 = 12.5 rad/s²."),
     num("omega", "Final angular speed", 55, "rad/s", "ω = 5 + 12.5 × 4 = 55 rad/s.")],
    ["The net torque is 10 Nm.", "Constant net torque gives constant angular acceleration."])

add("stiffness", "Read a spring characteristic", SPRING, "Foundation",
    "An initially unloaded linear spring extends 30 mm under 45 N. Find stiffness in N/m and elastic energy stored.",
    "Convert 30 mm to 0.030 m. Work is the triangular area under F(x).",
    [num("k", "Stiffness", 1500, "N/m", "k = 45/0.030 = 1500 N/m."),
     num("work", "Stored energy", .675, "J", "W = 0.5 × 45 × 0.030 = 0.675 J.")],
    ["Hooke's law gives stiffness.", "Integrate the linearly increasing force from zero extension."],
    visual("spring-single", "Linear spring", "Force and extension are measured from the unloaded state.", values=dict(force=45,extension=.03), charts=[chart("Force–extension characteristic", "Extension (m)", "Force (N)", "line", [point(0,y=0),point(.03,y=45)])]))
add("series", "Series springs", SPRING, "Developing",
    "Springs of 2000 and 3000 N/m are connected in series and pulled by 60 N. Find equivalent stiffness and total extension in metres.",
    "Series springs carry equal force and their extensions add.",
    [num("k", "Equivalent stiffness", 1200, "N/m", "1/k = 1/2000 + 1/3000; k = 1200 N/m."),
     num("x", "Total extension", .05, "m", "60/2000 + 60/3000 = 0.05 m.")],
    ["Find each extension under the same 60 N.", "Add extensions, or divide force by equivalent stiffness."],
    visual("spring-series", "Series connection", "Both springs carry the same force.", values=dict(k1=2000,k2=3000,force=60)))
add("parallel", "Parallel load sharing", SPRING, "Developing",
    "Springs of 1000 and 2500 N/m act in parallel under 70 N total force. Find common extension and the force in the 2500 N/m spring.",
    "Parallel springs have equal extension; their forces add.",
    [num("x", "Common extension", .02, "m", "x = 70/(1000+2500) = 0.02 m."),
     num("f2", "Force in spring 2", 50, "N", "F2 = 2500 × 0.02 = 50 N.")],
    ["The equivalent stiffness is 3500 N/m.", "Multiply the common extension by each stiffness to find force sharing."],
    visual("spring-parallel", "Parallel connection", "Both springs connect the same two rigid plates.", values=dict(k1=1000,k2=2500,force=70)))
extension = (20*9.81 + math.sqrt((20*9.81)**2 + 2*1000*20*9.81*.1))/1000
add("drop", "A falling test mass", SPRING, "Challenge",
    "A 20 kg test mass is released from rest 0.10 m above an unloaded vertical spring (k = 1000 N/m). It then compresses the spring by x. Neglect losses; use g = 9.81 m/s2. Find maximum compression. Model the mass as a point and the spring as massless.",
    "Gravity does work during both the free fall and compression: mg(h+x) = kx²/2.",
    [num("x", "Maximum compression", extension, "m", "Solve 500x² - 196.2x - 19.62 = 0 and retain the positive root, use the positive root.")],
    ["Initial and final speeds are zero.", "Total vertical travel is 0.10 + x, not just 0.10 m.", f"The physical root is x = {extension:.8g} m."])
add("oscillator", "A mass–spring oscillator", SPRING, "Challenge",
    "An ideal 2 kg mass on a 800 N/m spring oscillates about equilibrium with amplitude 0.03 m. Find natural angular frequency, period and maximum speed.",
    "ω = √(k/m), T = 2π/ω and vmax = ωA.",
    [num("omega", "Angular frequency", 20, "rad/s", "√(800/2) = 20 rad/s."),
     num("period", "Period", math.pi/10, "s", "T = 2π/20 = 0.314159 s."),
     num("speed", "Maximum speed", .6, "m/s", "vmax = 20 × 0.03 = 0.6 m/s at equilibrium.")],
    ["Measure displacement relative to equilibrium.", "The natural frequency depends on stiffness and mass, not amplitude in this ideal model.", "Peak speed occurs where elastic potential relative to equilibrium is smallest."])
add("flywheel", "Smooth a machine cycle", SPRING, "Challenge",
    "A machine's peak-to-peak energy fluctuation is 120 J. Mean angular speed is 100 rad/s and allowable speed-fluctuation coefficient δ = (ωmax-ωmin)/ωmean is 0.02. Existing inertia is 0.3 kg m2. Find additional flywheel inertia using ΔE = I δωmean².",
    "First find total required inertia, then subtract existing inertia. Never add negative inertia.",
    [num("inertia", "Additional inertia", .3, "kgm2", "Irequired = 120/(0.02 × 100²) = 0.6 kg m²; Iextra = 0.6 - 0.3 = 0.3 kg m².")],
    ["Use peak-to-peak energy, not half its value.", "The specified relation uses the arithmetic mean of extreme angular speeds.", "Subtract the existing inertia from the total requirement."])


def histogram_paper(letter, samples, lo, width, level):
    counts = [sum(1 for x in samples if lo+i*width <= x < lo+(i+1)*width or i==2 and x==lo+3*width) for i in range(3)]
    assert sum(counts) == len(samples)
    fields = [choice("kind", "Is speed an extensive quantity?", "No", ["Yes", "No"], "Speed does not add when two systems are combined; it is not extensive.", 2),
              num("total", "Sum of frequency counts", len(samples), "", "Every observation belongs to exactly one bin.", 1),
              num("mean", "Mean speed", sum(samples)/len(samples), "km/h", "Add all observations and divide by the number of measurements.", 2),
              num("range", "Measurement range", max(samples)-min(samples), "km/h", "Range = largest observation - smallest observation.", 2)]
    for i,n in enumerate(counts):
        fields.append(num(f"n{i+1}", f"Bin {i+1}: frequency count", n, "", f"There are {n} values in this bin. Internal boundaries belong to the bin on their right.", 3))
        fields.append(num(f"d{i+1}", f"Bin {i+1}: relative frequency density", n/len(samples)/width, "h/km", f"Density = {n}/({len(samples)} × {width}) = {n/len(samples)/width:.7g} h/km.", 3))
    return add(f"{letter}-measure", f"Paper {letter.upper()} · Measurements and histograms", MEASURE, level,
        f"The table shows {len(samples)} measured speeds in km/h. Use three bins: [{lo:g}, {lo+width:g}), [{lo+width:g}, {lo+2*width:g}), [{lo+2*width:g}, {lo+3*width:g}]. The final upper endpoint is included. Complete the statistics and both histograms. Each full task is worth 25 practice points.",
        "Count boundary values carefully. Frequency density is count divided by sample size and bin width.", fields,
        [f"Mean = {sum(samples)/len(samples):.8g} km/h; range = {max(samples)-min(samples):.8g} km/h.",
         f"Bin counts = {counts}; their sum is {len(samples)}.", "A frequency histogram's bar heights sum to n. A density histogram has total AREA 1; its heights need not sum to 1."],
        visual("histogram", "Speed measurements", "Charts update from your entries. Heights are not evaluated until you submit.", samples=samples,
               charts=[chart("Frequency histogram", "Speed (km/h)", "Count", "bars", [*[point(lo+i*width,f"n{i+1}") for i in range(3)],point(lo+3*width,y=0)]),
                       chart("Relative frequency density", "Speed (km/h)", "Density (h/km)", "bars", [*[point(lo+i*width,f"d{i+1}") for i in range(3)],point(lo+3*width,y=0)])]))


def beam_paper(letter, span, p1, f1, fx, level, p2=None, f2=0):
    by = (f1*p1 + f2*(p2 or 0))/span
    ay = f1+f2-by
    fields = [choice("roller", "A frictionless roller on a horizontal surface exerts…", "A vertical reaction only", ["A vertical reaction only", "Horizontal and vertical reactions", "A reaction moment only"], "The roller reaction is normal to its horizontal supporting surface.", 2)]
    if p2 is None:
        fields += [num("fx", "Applied horizontal component Fx", fx, "N", "Resolve the given force horizontally; right is positive.", 2),num("fy", "Applied vertical component Fy", -f1, "N", "The vertical component points downward.", 2),
                   num("ax", "Support Ax", -fx, "N", "ΣFx = 0 gives Ax = -Fx.", 2),num("ay", "Support Ay", ay, "N", "Ay = downward load - By.", 3),num("by", "Support By", by, "N", f"ΣMA = 0: By × {span} = {f1} × {p1}.", 3),
                   num("n1", "Normal force before the load (tension positive)", fx, "N", "N = -Ax on a cut to the left of the applied force.", 2),num("v1", "Shear before the load", ay, "N", "V = Ay to the left of the load.", 2),num("v2", "Shear after the load", -by, "N", "V = Ay - downward load = -By.", 2),num("m1", "Bending moment at the load", ay*p1, "Nm", "M = Ay × load position; sagging positive.", 5)]
        force=math.hypot(f1,fx); angle=math.degrees(math.atan2(f1,fx))
        prompt=f"A weightless beam has pin A at x = 0 and roller B at x = {span} m. A {force:.10g} N force acts at x = {p1} m, directed down-right at {angle:.10g}° below horizontal."
    else:
        fields += [num("ax", "Support Ax", -fx, "N", "ΣFx = 0 gives Ax = -Fx.", 3),num("ay", "Support Ay", ay, "N", "Ay = F1 + F2 - By.", 3),num("by", "Support By", by, "N", f"By = ({f1} × {p1} + {f2} × {p2})/{span}.", 3),
                   num("n1", "Normal force before x1 (tension positive)", fx, "N", "N = -Ax to the left of the horizontal point force.", 2),num("n2", "Normal force after x1", 0, "N", "Ax and the applied horizontal component cancel to the right of x1.", 2),
                   num("v1", "Shear: 0 < x < x1", ay, "N", "V = Ay.", 2),num("v2", "Shear: x1 < x < x2", ay-f1, "N", "V = Ay - F1.", 2),num("v3", "Shear: x2 < x < L", -by, "N", "V = Ay - F1 - F2 = -By.", 2),
                   num("m1", "Bending moment at x1", ay*p1, "Nm", "M1 = Ay × x1.", 2),num("m2", "Bending moment at x2", ay*p2-f1*(p2-p1), "Nm", "M2 = Ay × x2 - F1 × (x2-x1).", 2)]
        prompt=f"A weightless beam has pin A at x = 0 and roller B at x = {span} m. Downward loads are F1 = {f1} N at x1 = {p1} m and F2 = {f2} N at x2 = {p2} m. An additional rightward force of {fx} N acts at x1 along the beam axis."
    shear=[point(0,"v1"),point(p1,"v2")]
    moment=[point(0,y=0),point(p1,"m1")]
    if p2 is not None: shear.append(point(p2,"v3"));moment.append(point(p2,"m2"))
    shear.append(point(span,y=0));moment.append(point(span,y=0))
    return add(f"{letter}-beam",f"Paper {letter.upper()} · Reactions and internal forces",BEAM,level,
        prompt+" Right/up are positive, normal force is positive in tension, V is the sum of upward forces to the left of a cut, and sagging M is positive. Use one-sided shear values. Beam self-weight is neglected.",
        "Take moments about A to find By. Then use force equilibrium and section cuts.",fields,
        [f"By = {by:.8g} N; Ay = {ay:.8g} N; Ax = {-fx:.8g} N.", "Normal and shear forces are constant between point loads; a point load creates a jump.", "Moment is continuous, linear between loads, and zero at both simple supports. Its slope is V."],
        visual("beam","Simply supported beam","The horizontal arrow is the applied rightward component; vertical arrows show downward components. Diagram ordinates use your entries.", values=(dict(span=span,p1=p1,force=force,angle=angle) if p2 is None else dict(span=span,p1=p1,f1=f1,fx=fx,p2=p2,f2=f2)),charts=[
            chart("Normal force N", "Position (m)", "Force (N)", "step", [point(0,"n1"),point(p1,"n2") if p2 is not None else point(p1,y=0),point(span,y=0)]),
            chart("Shear force V","Position (m)","Force (N)","step",shear),chart("Bending moment M","Position (m)","Moment (Nm)","line",moment)]))


def motion_paper(letter, top, low, t1, boundary, brake_distance, level):
    v=top/3.6; w=low/3.6; s1=v*t1/2; cruise=boundary-brake_distance-s1
    assert cruise>0 and 0<w<v
    tc=cruise/v; tb=2*brake_distance/(v+w); t2=t1+tc; total=t2+tb; ab=(w-v)/tb
    fields=[choice("newton","For a constant mass, Newton's second law is…","Net force = mass × acceleration",["Net force = mass × acceleration","Net force = mass × speed","Net force = acceleration / mass"],"Use the vector sum of external forces, not just one force.",3),
            choice("area","The signed area under v(t) equals…","Displacement",["Displacement","Acceleration","Force"],"Displacement is the time integral of velocity. Here velocity stays positive, so it also equals distance.",2),
            num("a1","Initial acceleration",v/t1,"m/s2","a1 = (v1 - 0)/t1 after converting km/h to m/s.",3),num("s1","Position after acceleration",s1,"m","x1 = 0.5 × v1 × t1.",3),
            num("t2","Time when braking starts (from departure)",t2,"s","t2 = t1 + (boundary - braking distance - x1)/v1.",3),num("ab","Braking acceleration",ab,"m/s2","ab = (v2²-v1²)/(2 × braking distance), which is negative.",3),
            num("tb","Duration of braking",tb,"s","tb = 2 × braking distance / (v1+v2).",3),num("total","Total time to the boundary",total,"s","Total time = t2 + tb.",3),num("cruise","Cruising distance",cruise,"m","Cruising distance = boundary position - braking distance - acceleration distance.",2)]
    return add(f"{letter}-motion",f"Paper {letter.upper()} · Accelerate, cruise, brake",MOTION,level,
        f"A tram starts at x = 0 from rest and accelerates uniformly to {top} km/h in {t1} s. A {low} km/h limit begins at x = {boundary} m. The tram cruises, then starts constant braking {brake_distance} m before that boundary and reaches the lower speed exactly there. Build x(t), v(t), a(t) from the requested values. Ignore transition time between phases.",
        "Separate the three phases. Find acceleration distance before calculating cruising time.",fields,
        [f"Convert speeds: {v:.8g} and {w:.8g} m/s; x1 = {s1:.8g} m.",f"Cruise for {tc:.8g} s over {cruise:.8g} m; braking starts at t = {t2:.8g} s.",f"Braking takes {tb:.8g} s with a = {ab:.8g} m/s²; total = {total:.8g} s.","x(t) is quadratic, then linear, then quadratic. v(t) is continuous and piecewise linear; a(t) jumps between three constants."],
        visual("motion","Three phases of motion","Enter values to build the graphs. Position curves use the given endpoint velocities; phase times must increase.", charts=[
            chart("Position x(t)","Time (s)","Position (m)","curve",[point(0,y=0,slope=0),point(t1,"s1",slope=v),point(0,y=boundary-brake_distance,xfield="t2",slope=v),point(0,y=boundary,xfield="total",slope=w)]),
            chart("Velocity v(t)","Time (s)","Speed (m/s)","line",[point(0,y=0),point(t1,y=v),point(0,y=v,xfield="t2"),point(0,y=w,xfield="total")]),
            chart("Acceleration a(t)","Time (s)","Acceleration (m/s2)","step",[point(0,"a1"),point(t1,y=0),point(0,"ab",xfield="t2"),point(0,"ab",xfield="total")])]))


def spring_paper(letter, force, extension, ratio, connection, level, k3=None):
    total=force/extension
    branch=1/(1/total-1/k3) if k3 else total
    if connection=="series": k2=total*(ratio+1)/ratio; k1=ratio*k2
    else: k2=branch/(ratio+1); k1=ratio*k2
    f1=force if connection=="series" else force*k1/branch
    law={"parallel":"Stiffnesses add", "series":"Reciprocals of stiffness add", "mixed":"Add k1 and k2, then combine that result in series with k3"}[connection]
    desc={"parallel":"Two springs are connected in parallel.","series":"Two springs are connected in series.","mixed":f"Springs k1 and k2 are in parallel; that pair is connected in series with k3 = {k3} N/m."}[connection]
    fields=[choice("unit","The SI unit of spring stiffness is…","N/m",["N/m","Nm","N/s"],"Stiffness is force per unit extension.",2),
            choice("law","Which equivalent-stiffness rule applies?",law,["Stiffnesses add","Reciprocals of stiffness add","Add k1 and k2, then combine that result in series with k3"],"Parallel branches share extension; series branches share force.",3),
            num("total","Equivalent stiffness",total,"N/m",f"keq = {force}/{extension} = {total:g} N/m.",5),num("k1","Stiffness k1",k1,"N/m",f"Use the connection rule and k1 = {ratio}k2 to obtain k1 = {k1:.8g} N/m.",4),num("k2","Stiffness k2",k2,"N/m",f"k2 = {k2:.8g} N/m from the stiffness ratio and equivalent stiffness.",4),
            num("work","Total elastic energy",.5*force*extension,"J","For the entire linear assembly, W = 0.5 F x; use total extension.",4),num("f1","Force in spring 1",f1,"N","In series the force is common; in a parallel pair, divide force in proportion to stiffness.",3)]
    return add(f"{letter}-spring",f"Paper {letter.upper()} · Spring network and work",SPRING,level,
        f"{desc} All springs are linear, massless and initially unloaded. k1 = {ratio}k2. A total force of {force} N produces total extension {extension*1000:g} mm. Find the stiffnesses, force sharing and total work. The force increases quasistatically from zero.",
        "Find total stiffness from F/x first, then work backwards through the connections.",fields,
        [f"keq = {total:.8g} N/m.",f"The inferred stiffnesses are k1 = {k1:.8g} and k2 = {k2:.8g} N/m.",f"F1 = {f1:.8g} N; total elastic energy = {0.5*force*extension:.8g} J.","The total F–x characteristic is a straight line through the origin; its triangular area is stored energy."],
        visual("spring-"+connection,"Spring assembly","Labels show unknown stiffnesses where they must be calculated. The plotted characteristic is for the entire assembly.",values=dict(force=force,extension=extension,**(dict(k3=k3) if k3 else {})),charts=[chart("Total force–extension characteristic","Extension (m)","Force (N)","line",[point(0,y=0),point(extension,y=force)])]))


papers=[]
configs=[("a","Developing",[18,18.2,18.4,18.5,18.7,18.9,19,19.1,19.3,19.5,19.7,19.8,20.1,20.6,21],18,1),
         ("b","Developing",[24,24.25,24.5,24.5,24.75,24.9,25,25.1,25.2,25.25,25.3,25.4,25.45,25.5,25.5],24,.5),
         ("c","Challenge",[30,30.1,30.2,30.25,30.4,30.5,30.5,30.6,30.75,30.8,30.9,31,31.25,31.4,31.5],30,.5)]
for letter,level,samples,lo,width in configs:
    ids=[histogram_paper(letter,samples,lo,width,level)]
    if letter=="a":
        ids += [beam_paper(letter,4,1,60,80,level),motion_paper(letter,54,18,12,420,90,level),spring_paper(letter,72,.012,2,"parallel",level)]
    elif letter=="b":
        ids += [beam_paper(letter,5,2,120,50,level),motion_paper(letter,72,36,16,700,150,level),spring_paper(letter,48,.024,3,"series",level)]
    else:
        ids += [beam_paper(letter,6,1,900,200,level,4,600),motion_paper(letter,90,36,18,1100,175,level),spring_paper(letter,90,.03,2,"mixed",level,6000)]
    papers.append(dict(id="mechanics-"+letter,title=f"Paper {letter.upper()} · {'Challenge' if letter=='c' else 'Sample format'}",description="Four tasks × 25 points: measurements, beams, motion and springs. " + ("Two beam loads and a mixed spring network." if letter=='c' else "New values and worked solutions; the supplied sample's topic structure."),exerciseIds=ids))

lessons=[
 ("Measurements", "Mean, spread and error", "mean = Σx/n; s² = Σ(x-mean)²/(n-1)", "Mean describes the centre; range is maximum minus minimum. Signed measurement error is measured minus reference. Corrected sample variance uses n-1.", "The square root of an unbiased variance estimate is not generally an unbiased standard-deviation estimate."),
 ("Measurements", "Histograms", "density = count / (n × bin width); probability = area", "A count histogram counts observations. Relative frequencies sum to 1. A relative-frequency density histogram integrates to 1, including unequal-width bins.", "Do not add density heights to obtain probability. A partial-bin probability assumes a within-bin model."),
 ("Measurements", "Propagation and calibration", "ΔV/V ≈ 2Δd/d + ΔL/L; a = Σ(x-x̄)(y-ȳ)/Σ(x-x̄)²", "First-order worst-case bounds add absolute derivative contributions. Linear least squares minimises squared vertical residuals; b = ȳ - ax̄.", "Worst-case bounds, signed errors and statistical standard uncertainties are different quantities."),
 ("Statics and beams", "Force and moment balance", "ΣFx = 0; ΣFy = 0; ΣMO = 0; Mz = rxFy - ryFx", "A planar pin supplies two force components. A frictionless roller supplies one force normal to its surface. Take moments about a support to eliminate its reactions.", "A distance along the beam is not automatically the perpendicular lever arm for an inclined force."),
 ("Statics and beams", "Internal force diagrams", "N = -ΣFx,left; V = ΣFy,left; dM/dx = V", "Here tension and sagging are positive. With point loads, N and V are constant between loads; M is linear and continuous unless an applied couple creates a jump.", "Use one-sided shear values at a point load. The course may plot positive moment downward; always declare your convention."),
 ("Statics and beams", "Stress superposition", "σ = N/A ± My/I; rectangle I = bh³/12", "Axial loading produces uniform normal stress. Linear elastic bending adds stress proportional to distance from the neutral axis.", "Use consistent units: N and mm give N/mm² = MPa. Convert Nm to Nmm before combining."),
 ("Motion and dynamics", "Motion graphs", "v = dx/dt; a = dv/dt; Δx = ∫v dt", "For constant acceleration, v = v0+at and x = x0+v0t+at²/2. Join phases with continuous position and velocity.", "Convert km/h to m/s by dividing by 3.6. Braking acceleration is signed; duration remains positive."),
 ("Motion and dynamics", "Dynamics, rolling and power", "ΣF = ma; ΣM = Iα; v = rω; P = F·v", "Use net external force or torque. Rolling without slip links translation to rotation. Mechanical power depends on the component of force along velocity.", "Use wheel radius, not diameter. Traction must also overcome resistance."),
 ("Springs and energy", "Spring connections and work", "F = kx; W = kx²/2; kparallel = Σk; 1/kseries = Σ(1/k)", "Parallel springs share extension; series springs share force. Energy is the area under the force–extension characteristic.", "For an initially unloaded linear spring the work is Fx/2, not Fx. Convert millimetres before using N/m."),
 ("Springs and energy", "Oscillations and energy storage", "ω = √(k/m); T = 2π/ω; vmax = Aω; ΔE = Iδωmean²", "Ideal small oscillations are measured from equilibrium. A flywheel stores kinetic energy; extra required inertia is the positive difference between required and existing inertia.", "A falling mass loses gravitational energy during spring deformation too. Keep total travel distinct from free-fall travel."),
]
# Topic appears in title metadata via the frontend title map; lesson schema stays backward compatible.
bank=dict(id="basics-of-engineering",title="Basics of (Mechanical) Engineering",version="mechanics-2026-11-v1",
          lessons=[dict(title=t,formula=f,text=text,trap=trap) for _,t,f,text,trap in lessons],exercises=exercises,papers=papers)
assert len(exercises)==36 and len({e['id'] for e in exercises})==36
for paper in papers:
    for id in paper['exerciseIds']:
        assert sum(f['points'] for f in next(e for e in exercises if e['id']==id)['fields'])==25
if __name__ == "__main__":
    output=ROOT/'src/main/resources/study/mechanics-v1.json'
    output.write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f"Generated {len(exercises)} exercises and {len(papers)} 100-point papers.")
