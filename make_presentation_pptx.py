#!/usr/bin/env python3
import html
import os
import re
import zipfile
import zlib
from datetime import datetime, timezone


OUT = "sensing_to_sense_making_presentation.pptx"
PAPER = "sensors-26-02034.pdf"
FIGURE = "figure1_pipeline.png"

SLIDE_W = 12192000
SLIDE_H = 6858000

COLORS = {
    "ink": "172033",
    "muted": "64748B",
    "bg": "F8FAFC",
    "paper": "FFFFFF",
    "teal": "0F766E",
    "blue": "2563EB",
    "green": "16A34A",
    "amber": "D97706",
    "violet": "7C3AED",
    "rose": "BE123C",
    "slate": "334155",
    "line": "CBD5E1",
    "soft_teal": "CCFBF1",
    "soft_blue": "DBEAFE",
    "soft_green": "DCFCE7",
    "soft_amber": "FEF3C7",
    "soft_violet": "EDE9FE",
    "soft_rose": "FFE4E6",
}


def emu(inches):
    return int(inches * 914400)


def esc(text):
    return html.escape(text, quote=False)


def extract_figure():
    if os.path.exists(FIGURE):
        return
    data = open(PAPER, "rb").read()
    # Figure 1 is embedded in the local PDF as image object 166:
    # RGB, 903 x 1216, FlateDecode.
    start = data.index(b"166 0 obj")
    s = data.index(b"stream", start) + len(b"stream")
    if data[s:s + 2] == b"\r\n":
        s += 2
    elif data[s:s + 1] == b"\n":
        s += 1
    e = data.index(b"endstream", s)
    raw = zlib.decompress(data[s:e].strip(b"\r\n"))
    ppm = "/private/tmp/bio110_figure1.ppm"
    with open(ppm, "wb") as f:
        f.write(b"P6\n903 1216\n255\n")
        f.write(raw)
    os.system(f"sips -s format png {ppm} --out {FIGURE} >/dev/null")


def paragraph(text, size=22, color="ink", bold=False, align="l", bullet=False):
    bu = ""
    if bullet:
        bu = '<a:buChar char="-"/><a:buFont typeface="Aptos"/>'
    return (
        f'<a:p><a:pPr algn="{align}">{bu}</a:pPr>'
        f'<a:r><a:rPr lang="en-US" sz="{size * 100}" b="{1 if bold else 0}">'
        f'<a:solidFill><a:srgbClr val="{COLORS[color]}"/></a:solidFill>'
        f'<a:latin typeface="Aptos"/></a:rPr><a:t>{esc(text)}</a:t></a:r></a:p>'
    )


def textbox(shape_id, x, y, w, h, lines, name="Text", fill=None, line=None, radius=False,
            font_size=22, color="ink", bold=False, align="l", anchor="t"):
    if isinstance(lines, str):
        lines = [lines]
    fill_xml = "<a:noFill/>" if fill is None else f'<a:solidFill><a:srgbClr val="{COLORS[fill]}"/></a:solidFill>'
    line_xml = '<a:ln><a:noFill/></a:ln>' if line is None else (
        f'<a:ln w="12700"><a:solidFill><a:srgbClr val="{COLORS[line]}"/></a:solidFill></a:ln>'
    )
    geom = "roundRect" if radius else "rect"
    body = "".join(paragraph(t, font_size, color, bold, align) for t in lines)
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{shape_id}" name="{esc(name)}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
      <p:spPr>
        <a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm>
        <a:prstGeom prst="{geom}"><a:avLst/></a:prstGeom>{fill_xml}{line_xml}
      </p:spPr>
      <p:txBody><a:bodyPr wrap="square" anchor="{anchor}" lIns="110000" rIns="110000" tIns="80000" bIns="80000"><a:spAutoFit/></a:bodyPr><a:lstStyle/>{body}</p:txBody>
    </p:sp>"""


def bullet_box(shape_id, x, y, w, h, title, bullets, accent="teal", fill="paper"):
    title_xml = paragraph(title, 22, accent, True)
    bullet_xml = "".join(paragraph(b, 16, "ink", False, bullet=True) for b in bullets)
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{shape_id}" name="{esc(title)}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
      <p:spPr>
        <a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm>
        <a:prstGeom prst="roundRect"><a:avLst/></a:prstGeom>
        <a:solidFill><a:srgbClr val="{COLORS[fill]}"/></a:solidFill>
        <a:ln w="19050"><a:solidFill><a:srgbClr val="{COLORS['line']}"/></a:solidFill></a:ln>
      </p:spPr>
      <p:txBody><a:bodyPr wrap="square" lIns="160000" rIns="160000" tIns="140000" bIns="100000"><a:spAutoFit/></a:bodyPr><a:lstStyle/>{title_xml}{bullet_xml}</p:txBody>
    </p:sp>"""


def rect(shape_id, x, y, w, h, fill, line="line", radius=True):
    geom = "roundRect" if radius else "rect"
    return f"""
    <p:sp><p:nvSpPr><p:cNvPr id="{shape_id}" name="Shape {shape_id}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
    <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm>
    <a:prstGeom prst="{geom}"><a:avLst/></a:prstGeom>
    <a:solidFill><a:srgbClr val="{COLORS[fill]}"/></a:solidFill>
    <a:ln w="12700"><a:solidFill><a:srgbClr val="{COLORS[line]}"/></a:solidFill></a:ln></p:spPr></p:sp>"""


def arrow(shape_id, x, y, w, h, fill="slate"):
    return f"""
    <p:sp><p:nvSpPr><p:cNvPr id="{shape_id}" name="Arrow {shape_id}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
    <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm>
    <a:prstGeom prst="rightArrow"><a:avLst/></a:prstGeom>
    <a:solidFill><a:srgbClr val="{COLORS[fill]}"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr></p:sp>"""


def left_arrow(shape_id, x, y, w, h, fill="slate"):
    return f"""
    <p:sp><p:nvSpPr><p:cNvPr id="{shape_id}" name="Arrow {shape_id}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
    <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm>
    <a:prstGeom prst="leftArrow"><a:avLst/></a:prstGeom>
    <a:solidFill><a:srgbClr val="{COLORS[fill]}"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr></p:sp>"""


def image(shape_id, r_id, x, y, w, h, name="Image"):
    return f"""
    <p:pic>
      <p:nvPicPr><p:cNvPr id="{shape_id}" name="{esc(name)}"/><p:cNvPicPr/><p:nvPr/></p:nvPicPr>
      <p:blipFill><a:blip r:embed="{r_id}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>
      <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr>
    </p:pic>"""


def title_band(title, subtitle=None):
    shapes = [
        textbox(2, emu(0.45), emu(0.22), emu(12.4), emu(0.42), title, font_size=24, bold=True, color="ink"),
    ]
    if subtitle:
        shapes.append(textbox(3, emu(0.48), emu(0.66), emu(12.0), emu(0.32), subtitle, font_size=12, color="muted"))
    shapes.append(rect(4, emu(0.45), emu(1.02), emu(12.45), emu(0.02), "teal", "teal", radius=False))
    return shapes


def slide_xml(shapes):
    shape_xml = "\n".join(shapes)
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:bg><p:bgPr><a:solidFill><a:srgbClr val="{COLORS['bg']}"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
      {shape_xml}
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>"""


def slide_rels(image_rel=False):
    rels = [
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
    ]
    if image_rel:
        rels.append('<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/figure1_pipeline.png"/>')
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{''.join(rels)}</Relationships>"""


def make_title():
    return [
        rect(2, emu(0), emu(0), SLIDE_W, SLIDE_H, "bg", "bg", False),
        rect(3, emu(0.65), emu(0.55), emu(5.5), emu(0.12), "teal", "teal", False),
        textbox(4, emu(0.65), emu(1.05), emu(11.8), emu(1.15), "From Sensing to Sense-Making", font_size=42, bold=True, color="ink"),
        textbox(5, emu(0.7), emu(2.25), emu(8.8), emu(0.55), "Wearable biosensors, edge AI, and local LLMs as on-person cognitive co-pilots", font_size=20, color="slate"),
        textbox(6, emu(0.75), emu(3.15), emu(5.0), emu(1.1), ["Sensors 2026, 26(7), 2034", "Tad T. Brunye, Mitchell V. Petrimoulx, Julie A. Cantelon", "DOI: 10.3390/s26072034"], font_size=14, color="muted"),
        rect(7, emu(7.1), emu(3.0), emu(4.9), emu(2.55), "soft_teal", "teal"),
        textbox(8, emu(7.35), emu(3.22), emu(4.3), emu(0.5), "Central question", font_size=20, color="teal", bold=True),
        textbox(9, emu(7.35), emu(3.82), emu(4.25), emu(1.15), "How can noisy, continuous biosensor data become timely, trustworthy decisions?", font_size=22, color="ink", bold=True),
        textbox(10, emu(0.75), emu(6.25), emu(10.9), emu(0.35), "Assignment fit: wearable biosensors / AI-enabled digital health; article published in 2026; 19-slide deck plus references.", font_size=12, color="muted"),
    ]


def make_pipeline_visual():
    y = [emu(1.35), emu(2.55), emu(3.75), emu(4.95)]
    colors = ["soft_blue", "soft_amber", "soft_green", "soft_violet"]
    accents = ["blue", "amber", "green", "violet"]
    titles = ["1. Multimodal sensing", "2. Signal-to-state", "3. State-to-insight", "4. Insight-to-action"]
    text = [
        "Wearables, e-textiles, eye tracking, environmental and task context; plus signal-quality metadata.",
        "On-device models estimate fatigue, stress, alertness, hydration and heat risk with uncertainty.",
        "A local, grounded LLM synthesizes states with task goals, history, policies and guardrails.",
        "Recommendations are delivered as haptic, visual, auditory or multimodal cues with rationale."
    ]
    shapes = title_band("Figure 1 Pipeline: From Sensing to Action", "Simplified redraw of the paper's on-person cognitive co-pilot framework")
    for i in range(4):
        x = emu(0.75)
        w = emu(10.65)
        shapes.append(rect(10 + i, x, y[i], w, emu(0.86), colors[i], accents[i]))
        shapes.append(textbox(20 + i, x + emu(0.18), y[i] + emu(0.08), emu(3.0), emu(0.28), titles[i], font_size=18, bold=True, color=accents[i]))
        shapes.append(textbox(30 + i, x + emu(3.2), y[i] + emu(0.08), emu(7.0), emu(0.55), text[i], font_size=14, color="ink"))
        if i < 3:
            shapes.append(arrow(40 + i, emu(5.72), y[i] + emu(0.9), emu(0.65), emu(0.28), "slate"))
    shapes.append(left_arrow(50, emu(8.85), emu(5.85), emu(1.0), emu(0.25), "rose"))
    shapes.append(rect(51, emu(9.55), emu(5.75), emu(2.3), emu(0.55), "soft_rose", "rose"))
    shapes.append(textbox(52, emu(9.65), emu(5.84), emu(2.1), emu(0.3), "Feedback + control loop", font_size=14, bold=True, color="rose"))
    shapes.append(textbox(53, emu(0.85), emu(6.05), emu(7.9), emu(0.38), "Human operator: updates context, queries rationale, overrides recommendations, and provides feedback for calibration.", font_size=13, color="slate"))
    return shapes


def make_figure_slide():
    shapes = title_band("Paper Figure 1: Conceptual Framework", "Original figure extracted from the article PDF")
    shapes.append(rect(10, emu(0.55), emu(1.2), emu(5.25), emu(5.85), "paper", "line"))
    shapes.append(image(11, "rId2", emu(0.72), emu(1.3), emu(4.75), emu(5.55), "Figure 1"))
    shapes.append(textbox(12, emu(6.15), emu(1.35), emu(6.1), emu(0.45), "How to read the figure", font_size=24, bold=True, color="teal"))
    shapes.append(bullet_box(13, emu(6.1), emu(2.0), emu(5.9), emu(1.0), "Top-to-bottom flow", ["environment and task context", "biosensing", "state estimation", "LLM-mediated insight", "attention-aware action"], "blue", "soft_blue"))
    shapes.append(bullet_box(14, emu(6.1), emu(3.25), emu(5.9), emu(1.0), "Side loops matter", ["feedback loop supports calibration", "control loop preserves user agency", "context injection keeps advice relevant"], "green", "soft_green"))
    shapes.append(bullet_box(15, emu(6.1), emu(4.5), emu(5.9), emu(1.0), "Main design principle", ["carry uncertainty forward", "avoid raw dashboard overload", "recommend only when evidence and timing justify it"], "violet", "soft_violet"))
    shapes.append(textbox(16, emu(6.2), emu(6.05), emu(5.7), emu(0.45), "This slide anchors the deck visually; the next slide translates the figure into a clean verbal pipeline.", font_size=13, color="muted"))
    return shapes


def make_topic_slide(num, title, subtitle, boxes):
    shapes = title_band(title, subtitle)
    for i, box in enumerate(boxes):
        x, y, w, h, heading, bullets, accent, fill = box
        shapes.append(bullet_box(10 + i, emu(x), emu(y), emu(w), emu(h), heading, bullets, accent, fill))
    return shapes


def slides():
    return [
        (make_title(), False),
        (make_topic_slide(2, "Why This Paper Matters", "The bottleneck is no longer data collection", [
            (0.65, 1.35, 3.75, 4.6, "Wearables are mature", ["HR/HRV, PPG, EDA", "IMU movement streams", "skin temperature, respiration", "sleep, EEG, eye tracking"], "teal", "soft_teal"),
            (4.8, 1.35, 3.75, 4.6, "Dashboards are not enough", ["scores and traffic lights still require interpretation", "threshold alarms miss context", "users face uncertainty under time pressure"], "amber", "soft_amber"),
            (8.95, 1.35, 3.75, 4.6, "High-stakes need", ["fast interpretation", "trustworthy uncertainty", "low-latency local support", "attention-aware guidance"], "rose", "soft_rose"),
        ]), False),
        (make_topic_slide(3, "Research Problem", "How can wearable biosensors become decision-support partners?", [
            (0.75, 1.35, 5.5, 4.5, "Signal ambiguity", ["high heart rate can mean stress, heat, exercise or dehydration", "motion, sweat and poor contact can distort measurements", "real-world field data are messy by default"], "blue", "soft_blue"),
            (6.75, 1.35, 5.5, 4.5, "Decision ambiguity", ["when should the system alert?", "when should it defer?", "when should it abstain?", "how can it support without replacing judgment?"], "violet", "soft_violet"),
        ]), False),
        (make_topic_slide(4, "Methodology of the Article", "A Perspective article and conceptual synthesis, not a new dataset or trial", [
            (0.75, 1.3, 3.7, 4.7, "What the authors do", ["synthesize existing studies", "connect sensor, AI and human-factors literature", "propose a layered architecture"], "teal", "soft_teal"),
            (4.85, 1.3, 3.7, 4.7, "Fields combined", ["wearable biosensors", "edge computing and TinyML", "probabilistic inference", "local LLMs", "cognitive engineering"], "green", "soft_green"),
            (8.95, 1.3, 3.7, 4.7, "Output", ["technical framework", "research agenda", "governance concerns", "deployment constraints"], "amber", "soft_amber"),
        ]), False),
        (make_figure_slide(), True),
        (make_pipeline_visual(), False),
        (make_topic_slide(7, "Layer 1: Multimodal Sensing", "Sensors must measure data quality, not only data", [
            (0.75, 1.3, 3.7, 4.7, "Physiology", ["PPG, HR/HRV", "EDA and skin temperature", "respiration, EEG", "biochemical signals"], "blue", "soft_blue"),
            (4.85, 1.3, 3.7, 4.7, "Context", ["movement and posture", "task phase", "environmental conditions", "individual baselines"], "green", "soft_green"),
            (8.95, 1.3, 3.7, 4.7, "Quality metadata", ["contact quality", "motion artifact", "missingness", "interference and drift"], "rose", "soft_rose"),
        ]), False),
        (make_topic_slide(8, "Layer 2: Probabilistic State Estimates", "The system should estimate states with uncertainty", [
            (0.75, 1.35, 5.5, 4.5, "State estimates", ["fatigue", "thermal strain", "stress or workload", "hydration", "alertness and stability"], "amber", "soft_amber"),
            (6.75, 1.35, 5.5, 4.5, "Safety outputs", ["uncertainty interval", "signal-quality flag", "drift or out-of-distribution flag", "abstain when confidence is too low"], "teal", "soft_teal"),
        ]), False),
        (make_topic_slide(9, "Layer 3: From States to Insights", "Local LLMs synthesize structured evidence; they do not replace physiological inference", [
            (0.75, 1.3, 3.7, 4.7, "Inputs", ["state estimates", "uncertainty", "task phase", "role constraints", "history and policies"], "blue", "soft_blue"),
            (4.85, 1.3, 3.7, 4.7, "Reasoning role", ["generate options", "explain tradeoffs", "retrieve trusted guidance", "produce audit trails"], "violet", "soft_violet"),
            (8.95, 1.3, 3.7, 4.7, "Guardrails", ["strict schemas", "bounded retrieval", "tool checks", "refusal and abstention"], "rose", "soft_rose"),
        ]), False),
        (make_topic_slide(10, "Layer 4: From Insight to Action", "The hardest design question may be when to interrupt", [
            (0.75, 1.35, 3.7, 4.5, "Action channels", ["haptic cue", "visual cue", "auditory cue", "multimodal cue"], "green", "soft_green"),
            (4.85, 1.35, 3.7, 4.5, "Policy choices", ["alert", "defer", "ask for context", "log silently", "abstain"], "amber", "soft_amber"),
            (8.95, 1.35, 3.7, 4.5, "Risks", ["alarm fatigue", "automation bias", "false reassurance", "attention disruption"], "rose", "soft_rose"),
        ]), False),
        (make_topic_slide(11, "What Is a Cognitive Co-Pilot?", "A bounded reasoning partner, not a replacement for judgment", [
            (0.75, 1.35, 5.5, 4.5, "What it does", ["integrates sensing, inference and reasoning", "reduces interpretive burden", "turns uncertain signals into structured guidance"], "teal", "soft_teal"),
            (6.75, 1.35, 5.5, 4.5, "What it must preserve", ["human autonomy", "user override", "calibrated trust", "after-action explanation", "privacy boundaries"], "violet", "soft_violet"),
        ]), False),
        (make_topic_slide(12, "Recent Technological Advancements", "Why this framework is becoming feasible now", [
            (0.75, 1.25, 3.7, 4.9, "Hardware and sensing", ["mature wearable streams", "e-textiles and smart garments", "edge AI accelerators", "companion devices"], "blue", "soft_blue"),
            (4.85, 1.25, 3.7, 4.9, "Model efficiency", ["TinyML", "quantization", "compression", "event-triggered inference"], "green", "soft_green"),
            (8.95, 1.25, 3.7, 4.9, "Trust infrastructure", ["open-weight local LLMs", "retrieval-augmented generation", "federated learning", "secure enclaves and differential privacy"], "amber", "soft_amber"),
        ]), False),
        (make_topic_slide(13, "Example Deployment Architecture", "Split the work across wearable and companion devices", [
            (0.75, 1.35, 3.7, 4.5, "Wearable", ["continuous sensing", "light preprocessing", "short-window features", "signal-quality summaries"], "teal", "soft_teal"),
            (4.85, 1.35, 3.7, 4.5, "Companion device", ["state estimation", "personalized models", "drift detection", "low-latency updates"], "blue", "soft_blue"),
            (8.95, 1.35, 3.7, 4.5, "Local reasoning", ["event-triggered LLM use", "retrieval and guardrails", "recommendation and rationale", "minimal off-person transfer"], "violet", "soft_violet"),
        ]), False),
        (make_topic_slide(14, "Example Walkthroughs", "A useful co-pilot is defined by choosing the right intervention level", [
            (0.75, 1.35, 3.7, 4.5, "Recommend", ["heat strain + fatigue risk is high", "confidence is sufficient", "next feasible rest/cooling point exists"], "green", "soft_green"),
            (4.85, 1.35, 3.7, 4.5, "Defer", ["risk is elevated", "critical task phase is underway", "avoid interrupting attention"], "amber", "soft_amber"),
            (8.95, 1.35, 3.7, 4.5, "Abstain", ["signal quality is poor", "uncertainty is too high", "request sensor adjustment or keep monitoring"], "rose", "soft_rose"),
        ]), False),
        (make_topic_slide(15, "Practical Limitations", "Deployment constraints remain substantial", [
            (0.75, 1.35, 3.7, 4.5, "Data reality", ["user baselines vary", "missing and contaminated data are normal", "field conditions shift constantly"], "rose", "soft_rose"),
            (4.85, 1.35, 3.7, 4.5, "Model reality", ["training data may not match deployment", "models can drift", "generative outputs need verification"], "amber", "soft_amber"),
            (8.95, 1.35, 3.7, 4.5, "Device reality", ["battery limits", "memory limits", "latency constraints", "thermal and bandwidth budgets"], "blue", "soft_blue"),
        ]), False),
        (make_topic_slide(16, "Governance, Privacy, and Autonomy", "Local processing reduces risk but does not remove it", [
            (0.75, 1.35, 3.7, 4.5, "Governance questions", ["who owns data?", "who can access readiness scores?", "how long are data retained?", "what decisions may use them?"], "rose", "soft_rose"),
            (4.85, 1.35, 3.7, 4.5, "Technical protections", ["data minimization", "secure enclaves", "access controls", "audit logs", "differential privacy"], "green", "soft_green"),
            (8.95, 1.35, 3.7, 4.5, "Human protections", ["consent where feasible", "clear explanations", "graded control", "override and opt-out paths"], "violet", "soft_violet"),
        ]), False),
        (make_topic_slide(17, "Future Outlook and Research Agenda", "Progress should be measured by human-system performance", [
            (0.75, 1.2, 3.7, 5.0, "Validate in the field", ["motion, heat, sweat", "poor contact", "environmental interference", "failure characterization"], "blue", "soft_blue"),
            (4.85, 1.2, 3.7, 5.0, "Evaluate robustness", ["distribution shift", "user variability", "calibrated uncertainty", "abstention quality"], "teal", "soft_teal"),
            (8.95, 1.2, 3.7, 5.0, "Measure outcomes", ["decision quality", "workload", "trust calibration", "skill retention", "long-term reliance"], "amber", "soft_amber"),
        ]), False),
        (make_topic_slide(18, "Take-Home Message", "The future of wearable biosensors is sense-making", [
            (0.75, 1.25, 5.5, 4.9, "Main conclusion", ["wearable AI should not merely display physiological data", "it should convert uncertain signals into context-aware support", "edge computing and local LLMs make this possible with guardrails"], "teal", "soft_teal"),
            (6.75, 1.25, 5.5, 4.9, "Best one-sentence summary", ["The paper is a roadmap for trustworthy on-person cognitive co-pilots that preserve uncertainty, privacy and human autonomy while improving decisions."], "violet", "soft_violet"),
        ]), False),
        (make_topic_slide(19, "References and Disclosure", "Sources used for the presentation", [
            (0.75, 1.2, 5.7, 4.9, "Primary article", ["Brunye, Petrimoulx, & Cantelon (2026)", "From Sensing to Sense-Making", "Sensors, 26(7), 2034", "DOI: 10.3390/s26072034"], "teal", "soft_teal"),
            (6.75, 1.2, 5.5, 4.9, "Notes", ["Original Figure 1 embedded from the article PDF", "Assignment file consulted for requirements", "AI assistance used to draft and format the deck; review before submission"], "slate", "paper"),
        ]), False),
    ]


def content_types(n):
    overrides = [
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
        '<Default Extension="xml" ContentType="application/xml"/>',
        '<Default Extension="png" ContentType="image/png"/>',
        '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>',
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
        '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
        '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
        '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
        '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
    ]
    for i in range(1, n + 1):
        overrides.append(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>')
    return f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">{"".join(overrides)}</Types>'


def presentation_xml(n):
    sld_ids = "".join(f'<p:sldId id="{255 + i}" r:id="rId{i}"/>' for i in range(1, n + 1))
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId{n + 1}"/></p:sldMasterIdLst>
  <p:sldIdLst>{sld_ids}</p:sldIdLst>
  <p:sldSz cx="{SLIDE_W}" cy="{SLIDE_H}" type="wide"/>
  <p:notesSz cx="6858000" cy="9144000"/>
</p:presentation>"""


def presentation_rels(n):
    rels = []
    for i in range(1, n + 1):
        rels.append(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>')
    rels.append(f'<Relationship Id="rId{n + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>')
    rels.append(f'<Relationship Id="rId{n + 2}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>')
    return f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{"".join(rels)}</Relationships>'


def static_files(n):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    files = {}
    files["_rels/.rels"] = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/><Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/></Relationships>"""
    files["docProps/core.xml"] = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><dc:title>From Sensing to Sense-Making</dc:title><dc:creator>Codex</dc:creator><cp:lastModifiedBy>Codex</cp:lastModifiedBy><dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created><dcterms:modified xsi:type="dcterms:W3CDTF">{now}</dcterms:modified></cp:coreProperties>"""
    files["docProps/app.xml"] = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"><Application>Codex OOXML Generator</Application><PresentationFormat>On-screen Show (16:9)</PresentationFormat><Slides>{n}</Slides></Properties>"""
    files["ppt/theme/theme1.xml"] = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Clean"><a:themeElements><a:clrScheme name="Clean"><a:dk1><a:srgbClr val="172033"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="334155"/></a:dk2><a:lt2><a:srgbClr val="F8FAFC"/></a:lt2><a:accent1><a:srgbClr val="0F766E"/></a:accent1><a:accent2><a:srgbClr val="2563EB"/></a:accent2><a:accent3><a:srgbClr val="16A34A"/></a:accent3><a:accent4><a:srgbClr val="D97706"/></a:accent4><a:accent5><a:srgbClr val="7C3AED"/></a:accent5><a:accent6><a:srgbClr val="BE123C"/></a:accent6><a:hlink><a:srgbClr val="2563EB"/></a:hlink><a:folHlink><a:srgbClr val="7C3AED"/></a:folHlink></a:clrScheme><a:fontScheme name="Aptos"><a:majorFont><a:latin typeface="Aptos Display"/></a:majorFont><a:minorFont><a:latin typeface="Aptos"/></a:minorFont></a:fontScheme><a:fmtScheme name="Clean"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst><a:lnStyleLst><a:ln w="12700"/></a:lnStyleLst><a:effectStyleLst><a:effectStyle/></a:effectStyleLst><a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst></a:fmtScheme></a:themeElements><a:objectDefaults/><a:extraClrSchemeLst/></a:theme>"""
    files["ppt/slideMasters/slideMaster1.xml"] = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/><p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst><p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles></p:sldMaster>"""
    files["ppt/slideMasters/_rels/slideMaster1.xml.rels"] = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/></Relationships>"""
    files["ppt/slideLayouts/slideLayout1.xml"] = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank" preserve="1"><p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>"""
    files["ppt/slideLayouts/_rels/slideLayout1.xml.rels"] = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/></Relationships>"""
    return files


def build():
    extract_figure()
    deck = slides()
    n = len(deck)
    with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types(n))
        for name, data in static_files(n).items():
            z.writestr(name, data)
        z.writestr("ppt/presentation.xml", presentation_xml(n))
        z.writestr("ppt/_rels/presentation.xml.rels", presentation_rels(n))
        z.write(FIGURE, "ppt/media/figure1_pipeline.png")
        for idx, (shapes, has_image) in enumerate(deck, start=1):
            z.writestr(f"ppt/slides/slide{idx}.xml", slide_xml(shapes))
            z.writestr(f"ppt/slides/_rels/slide{idx}.xml.rels", slide_rels(has_image))
    print(f"Wrote {OUT} with {n} slides")


if __name__ == "__main__":
    build()
