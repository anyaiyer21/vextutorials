from PIL import Image, ImageDraw, ImageFont
import os
import math

# ─── Color palette ───────────────────────────────────────────────────────────
COLOR_BG        = "#FFFFFF"
COLOR_HAT       = "#2E7D32"   # dark green – "when started"
COLOR_DRIVE     = "#1565C0"   # blue – drivetrain
COLOR_MOTOR     = "#00695C"   # teal – motors
COLOR_SENSOR    = "#E65100"   # orange – sensors
COLOR_CONTROL   = "#F57F17"   # golden – control / loops
COLOR_WAIT      = "#6A1B9A"   # purple – wait/timing
COLOR_VAR       = "#BF360C"   # deep orange – variables
COLOR_FUNC      = "#1B5E20"   # dark green – functions
COLOR_CONFIG    = "#37474F"   # blue-gray – device config
COLOR_NOTE      = "#FFF9C4"   # light yellow – comment/note
COLOR_NOTE_BDR  = "#F9A825"   # note border
COLOR_TEXT_W    = "#FFFFFF"
COLOR_TEXT_D    = "#212121"
COLOR_SHADOW    = "#00000022"

BLOCK_W   = 420
BLOCK_H   = 44
INDENT    = 28
RADIUS    = 9
PAD_LEFT  = 14
PAD_TOP   = 14
GAP       = 4     # gap between stacked blocks
NOTCH_W   = 20
NOTCH_H   = 6
CAP_H     = 10    # extra height on hat block

# ─── Font helpers ────────────────────────────────────────────────────────────
def get_font(size=15, bold=False):
    candidates_bold = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial Bold.ttf",
    ]
    candidates_reg = [
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Geneva.ttf",
    ]
    paths = candidates_bold if bold else candidates_reg
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

FONT_BLOCK  = get_font(15, bold=True)
FONT_SMALL  = get_font(12, bold=False)
FONT_NOTE   = get_font(13, bold=False)

# ─── Low-level drawing ───────────────────────────────────────────────────────
def rounded_rect(draw, xy, radius, fill, outline=None, width=1):
    x0,y0,x1,y1 = xy
    r = radius
    draw.rounded_rectangle([x0,y0,x1,y1], radius=r, fill=fill,
                           outline=outline, width=width)

def notch_tab(draw, x, y, color):
    """Small downward connector tab at (x,y)."""
    draw.rectangle([x, y, x+NOTCH_W, y+NOTCH_H], fill=color)

# ─── Block spec helpers ──────────────────────────────────────────────────────
# Each block is a dict:
#   type: 'hat' | 'block' | 'nested_open' | 'nested_close' | 'note'
#   color: hex
#   label: string
#   indent: extra x indent

def hat(label, color=COLOR_HAT):
    return {"type":"hat","color":color,"label":label,"indent":0}

def block(label, color=COLOR_DRIVE, indent=0):
    return {"type":"block","color":color,"label":label,"indent":indent}

def nest_open(label, color=COLOR_CONTROL, indent=0):
    return {"type":"nest_open","color":color,"label":label,"indent":indent}

def nest_close(indent=0, color=COLOR_CONTROL):
    return {"type":"nest_close","color":color,"label":"","indent":indent}

def note(text, indent=0):
    return {"type":"note","color":COLOR_NOTE,"label":text,"indent":indent}

def config(label):
    return {"type":"block","color":COLOR_CONFIG,"label":label,"indent":0}

def sensor_block(label, indent=0):
    return block(label, COLOR_SENSOR, indent)

def wait_block(label, indent=0):
    return block(label, COLOR_WAIT, indent)

def var_block(label, indent=0):
    return block(label, COLOR_VAR, indent)

def func_hat(label):
    return hat(label, COLOR_FUNC)

# ─── Renderer ────────────────────────────────────────────────────────────────
def render(specs, outpath, canvas_w=500):
    # Calculate height
    total_h = PAD_TOP
    for s in specs:
        if s["type"] == "note":
            # estimate note height
            words = s["label"].split()
            chars_per_line = max(1, (canvas_w - PAD_LEFT*2 - s["indent"]*2 - 20) // 8)
            lines = math.ceil(len(s["label"]) / chars_per_line)
            total_h += max(40, lines * 18 + 16) + GAP
        elif s["type"] == "hat":
            total_h += BLOCK_H + CAP_H + GAP
        elif s["type"] == "nest_close":
            total_h += 16 + GAP
        else:
            total_h += BLOCK_H + GAP
    total_h += PAD_TOP

    img = Image.new("RGBA", (canvas_w, total_h), COLOR_BG)
    draw = ImageDraw.Draw(img)

    # Light drop shadow for the whole stack
    shadow_off = 4
    draw.rounded_rectangle(
        [PAD_LEFT+shadow_off, PAD_TOP+shadow_off,
         PAD_LEFT+BLOCK_W+shadow_off, total_h-PAD_TOP+shadow_off],
        radius=RADIUS, fill="#00000018"
    )

    cy = PAD_TOP
    for s in specs:
        x0 = PAD_LEFT + s.get("indent",0)
        color = s["color"]
        label = s["label"]
        btype = s["type"]
        bw = BLOCK_W - s.get("indent",0)

        if btype == "note":
            # wrap text
            max_chars = max(1,(bw-20)//7)
            words = label.split()
            lines = []
            cur = ""
            for w in words:
                test = (cur+" "+w).strip()
                if len(test) <= max_chars:
                    cur = test
                else:
                    if cur: lines.append(cur)
                    cur = w
            if cur: lines.append(cur)
            nh = max(40, len(lines)*18+16)
            draw.rounded_rectangle([x0,cy,x0+bw,cy+nh], radius=6,
                                   fill=COLOR_NOTE, outline=COLOR_NOTE_BDR, width=2)
            for i,ln in enumerate(lines):
                draw.text((x0+10, cy+8+i*18), ln, fill="#5D4037", font=FONT_NOTE)
            cy += nh + GAP

        elif btype == "hat":
            # Hat shape: slightly taller, curved top
            h = BLOCK_H + CAP_H
            draw.rounded_rectangle([x0,cy,x0+bw,cy+h], radius=RADIUS, fill=color)
            # connector tab at bottom
            notch_tab(draw, x0+12, cy+h, color)
            draw.text((x0+PAD_LEFT, cy+CAP_H//2+8), label,
                      fill=COLOR_TEXT_W, font=FONT_BLOCK)
            cy += h + GAP

        elif btype == "nest_open":
            draw.rounded_rectangle([x0,cy,x0+bw,cy+BLOCK_H], radius=RADIUS, fill=color)
            notch_tab(draw, x0+12, cy+BLOCK_H, color)
            # mouth indent indicator
            draw.rectangle([x0, cy+BLOCK_H, x0+INDENT//2, cy+BLOCK_H+GAP*2], fill=color)
            draw.text((x0+PAD_LEFT, cy+12), label, fill=COLOR_TEXT_W, font=FONT_BLOCK)
            cy += BLOCK_H + GAP

        elif btype == "nest_close":
            h = 16
            draw.rounded_rectangle([x0,cy,x0+bw,cy+h], radius=6, fill=color)
            cy += h + GAP

        else:  # normal block
            draw.rounded_rectangle([x0,cy,x0+bw,cy+BLOCK_H], radius=RADIUS, fill=color)
            notch_tab(draw, x0+12, cy+BLOCK_H, color)
            draw.text((x0+PAD_LEFT, cy+12), label, fill=COLOR_TEXT_W, font=FONT_BLOCK)
            cy += BLOCK_H + GAP

    # Convert to RGB and save
    rgb = Image.new("RGB", img.size, COLOR_BG)
    rgb.paste(img, mask=img.split()[3])
    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    rgb.save(outpath)
    return outpath

# ─── Image definitions ───────────────────────────────────────────────────────
BASE = "/Users/jarvis/projects/vextutorials/public/images/blocks"

images = {

# ══════════════════════════════════════════════════════════
# GETTING STARTED
# ══════════════════════════════════════════════════════════

"getting-started/starter-code": [
    hat("when started"),
    config("Brain  ◀  Port 1"),
],

"getting-started/robot-configuration-setup": [
    hat("when started"),
    config("Motor  ◀  Port 1  (forward)"),
    config("Motor  ◀  Port 6  (reverse)"),
    config("Drivetrain  ◀  Motor 1 & 6"),
],

"getting-started/drive-forward-basic": [
    hat("when started"),
    block("drive for  [ FORWARD ▼ ]  [ 12 ]  [ inches ▼ ]"),
],

"getting-started/drive-forward-and-turn": [
    hat("when started"),
    block("drive for  [ FORWARD ▼ ]  [ 12 ]  [ inches ▼ ]"),
    wait_block("wait  [ 0.5 ]  [ seconds ▼ ]"),
    block("turn for  [ RIGHT ▼ ]  [ 90 ]  [ degrees ▼ ]"),
],

"getting-started/controlling-speed": [
    hat("when started"),
    block("set drive velocity to  [ 50 ]  [ % ▼ ]"),
    block("set turn velocity to  [ 30 ]  [ % ▼ ]"),
    block("drive for  [ FORWARD ▼ ]  [ 12 ]  [ inches ▼ ]"),
    block("turn for  [ RIGHT ▼ ]  [ 90 ]  [ degrees ▼ ]"),
],

"getting-started/drive-in-square": [
    hat("when started"),
    nest_open("repeat  [ 4 ]  times"),
    block("drive for  [ FORWARD ▼ ]  [ 12 ]  [ inches ▼ ]", COLOR_DRIVE, INDENT),
    wait_block("wait  [ 0.3 ]  [ seconds ▼ ]", INDENT),
    block("turn for  [ RIGHT ▼ ]  [ 90 ]  [ degrees ▼ ]", COLOR_DRIVE, INDENT),
    nest_close(),
],

"getting-started/motor-direction-fix": [
    hat("when started"),
    config("Motor  ◀  Port 1  (forward)"),
    config("Motor  ◀  Port 6  (reverse)  ← reversed"),
    config("Drivetrain  ◀  Motor 1 (L)  Motor 6 (R)"),
],

# ══════════════════════════════════════════════════════════
# BEGINNER
# ══════════════════════════════════════════════════════════

"beginner/motor-and-drivetrain-config": [
    hat("when started"),
    config("Motor  ◀  Port 1  (forward)"),
    config("Motor  ◀  Port 6  (reverse)"),
    config("Drivetrain  ◀  Motor 1 & 6"),
],

"beginner/drive-for-command": [
    hat("when started"),
    block("drive for  [ FORWARD ▼ ]  [ 12 ]  [ inches ▼ ]"),
],

"beginner/turn-for-command": [
    hat("when started"),
    block("turn for  [ RIGHT ▼ ]  [ 90 ]  [ degrees ▼ ]"),
],

"beginner/set-drive-velocity": [
    hat("when started"),
    block("set drive velocity to  [ 50 ]  [ % ▼ ]"),
],

"beginner/set-turn-velocity": [
    hat("when started"),
    block("set turn velocity to  [ 30 ]  [ % ▼ ]"),
],

"beginner/continuous-driving": [
    hat("when started"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait  [ 2 ]  [ seconds ▼ ]"),
    block("stop driving"),
],

"beginner/starting-speed-config": [
    hat("when started"),
    block("set drive velocity to  [ 40 ]  [ % ▼ ]"),
    block("set turn velocity to  [ 25 ]  [ % ▼ ]"),
],

"beginner/l-shape-pattern": [
    hat("when started"),
    block("set drive velocity to  [ 50 ]  [ % ▼ ]"),
    block("set turn velocity to  [ 30 ]  [ % ▼ ]"),
    block("drive for  [ FORWARD ▼ ]  [ 24 ]  [ inches ▼ ]"),
    block("turn for  [ RIGHT ▼ ]  [ 90 ]  [ degrees ▼ ]"),
    block("drive for  [ FORWARD ▼ ]  [ 12 ]  [ inches ▼ ]"),
],

"beginner/square-pattern": [
    hat("when started"),
    block("set drive velocity to  [ 50 ]  [ % ▼ ]"),
    block("set turn velocity to  [ 30 ]  [ % ▼ ]"),
    nest_open("repeat  [ 4 ]  times"),
    block("drive for  [ FORWARD ▼ ]  [ 12 ]  [ inches ▼ ]", COLOR_DRIVE, INDENT),
    block("turn for  [ RIGHT ▼ ]  [ 90 ]  [ degrees ▼ ]", COLOR_DRIVE, INDENT),
    nest_close(),
],

"beginner/distance-sensor-setup": [
    hat("when started"),
    config("Distance Sensor  ◀  Port 2"),
],

"beginner/distance-reading-values": [
    hat("when started"),
    var_block("set  [ dist ▼ ]  to  [ Distance Sensor ] distance [ MM ▼ ]"),
],

"beginner/drive-until-near-wall": [
    hat("when started"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait until  ( [Distance Sensor] distance [MM▼] ) ≤ [100]"),
    block("stop driving"),
],

"beginner/bumper-sensor-setup": [
    hat("when started"),
    config("Bumper Sensor  ◀  Port 4"),
],

"beginner/bumper-pressing-check": [
    hat("when started"),
    nest_open("if  [ Bumper Sensor ]  is pressing", COLOR_CONTROL),
    block("stop driving", COLOR_DRIVE, INDENT),
    nest_close(color=COLOR_CONTROL),
],

"beginner/wall-alignment": [
    hat("when started"),
    block("set drive velocity to  [ 20 ]  [ % ▼ ]"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait until  [ Bumper Sensor ]  is pressing"),
    block("stop driving"),
],

"beginner/color-sensor-setup": [
    hat("when started"),
    config("Color Sensor  ◀  Port 5"),
],

"beginner/color-detection": [
    hat("when started"),
    nest_open("if  [ Color Sensor ]  color =  [ RED ▼ ]", COLOR_CONTROL),
    block("drive for  [ FORWARD ▼ ]  [ 6 ]  [ inches ▼ ]", COLOR_DRIVE, INDENT),
    nest_close(color=COLOR_CONTROL),
    nest_open("else if  [ Color Sensor ]  color =  [ BLUE ▼ ]", COLOR_CONTROL),
    block("turn for  [ RIGHT ▼ ]  [ 90 ]  [ degrees ▼ ]", COLOR_DRIVE, INDENT),
    nest_close(color=COLOR_CONTROL),
],

"beginner/near-object-detection": [
    hat("when started"),
    nest_open("if  [ Color Sensor ]  is near object", COLOR_CONTROL),
    block("stop driving", COLOR_DRIVE, INDENT),
    nest_close(color=COLOR_CONTROL),
],

"beginner/inertial-sensor-setup": [
    hat("when started"),
    config("Inertial Sensor  ◀  Port 3"),
],

"beginner/inertial-calibration": [
    hat("when started"),
    sensor_block("calibrate  [ Inertial Sensor ]"),
    wait_block("wait  [ 2 ]  [ seconds ▼ ]"),
],

"beginner/inertial-heading": [
    hat("when started"),
    var_block("set  [ heading ▼ ]  to  [ Inertial Sensor ]  heading"),
],

"beginner/inertial-based-turn": [
    hat("when started"),
    sensor_block("calibrate  [ Inertial Sensor ]"),
    wait_block("wait  [ 2 ]  [ seconds ▼ ]"),
    var_block("set  [ heading ▼ ]  to  0"),
    block("turn  [ RIGHT ▼ ]"),
    wait_block("wait until  [ Inertial Sensor ]  heading  ≥  90"),
    block("stop driving"),
],

"beginner/combined-sensor-routine": [
    hat("when started"),
    sensor_block("calibrate  [ Inertial Sensor ]"),
    wait_block("wait  [ 2 ]  [ seconds ▼ ]"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait until  [Distance Sensor] distance [MM▼]  ≤  100"),
    block("stop driving"),
    var_block("set  [ heading ▼ ]  to  0"),
    block("turn  [ RIGHT ▼ ]"),
    wait_block("wait until  [ Inertial Sensor ]  heading  ≥  90"),
    block("stop driving"),
    block("drive for  [ FORWARD ▼ ]  [ 18 ]  [ inches ▼ ]"),
],

"beginner/sensor-timeout-backup": [
    hat("when started"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait until  (distance ≤ 100)  OR  (timer > 5 sec)"),
    block("stop driving"),
],

# ══════════════════════════════════════════════════════════
# INTERMEDIATE — simple gyro + alignment only
# ══════════════════════════════════════════════════════════

"intermediate/simple-gyro-turn": [
    hat("when started"),
    sensor_block("calibrate  [ Inertial Sensor ]"),
    wait_block("wait  [ 2 ]  [ seconds ▼ ]"),
    block("turn for  [ RIGHT ▼ ]  [ 90 ]  [ degrees ▼ ]"),
],

"intermediate/full-auto-gyro": [
    hat("when started"),
    sensor_block("calibrate  [ Inertial Sensor ]"),
    wait_block("wait  [ 2 ]  [ seconds ▼ ]"),
    block("drive for  [ FORWARD ▼ ]  [ 24 ]  [ inches ▼ ]"),
    block("turn for  [ RIGHT ▼ ]  [ 90 ]  [ degrees ▼ ]"),
    block("drive for  [ FORWARD ▼ ]  [ 12 ]  [ inches ▼ ]"),
    block("turn for  [ LEFT ▼ ]  [ 45 ]  [ degrees ▼ ]"),
    block("drive for  [ FORWARD ▼ ]  [ 18 ]  [ inches ▼ ]"),
],

"intermediate/inertial-setup": [
    hat("when started"),
    config("Inertial Sensor  ◀  Port 3"),
    sensor_block("calibrate  [ Inertial Sensor ]"),
    wait_block("wait  [ 2 ]  [ seconds ▼ ]"),
],

"intermediate/wall-align": [
    hat("when started"),
    block("set drive velocity to  [ 20 ]  [ % ▼ ]"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait until  [ Bumper Sensor ]  is pressing"),
    block("stop driving"),
],

"intermediate/bumper-align": [
    hat("when started"),
    block("set drive velocity to  [ 15 ]  [ % ▼ ]"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait until  [ Bumper Sensor ]  is pressing"),
    block("stop driving"),
    block("drive for  [ REVERSE ▼ ]  [ 2 ]  [ inches ▼ ]"),
],

"intermediate/distance-align": [
    hat("when started"),
    block("set drive velocity to  [ 20 ]  [ % ▼ ]"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait until  [Distance Sensor] distance [MM▼]  ≤  50"),
    block("stop driving"),
],

"intermediate/corner-align": [
    hat("when started"),
    block("set drive velocity to  [ 20 ]  [ % ▼ ]"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait until  [Distance Sensor] distance [MM▼]  ≤  50"),
    block("stop driving"),
    block("turn for  [ RIGHT ▼ ]  [ 90 ]  [ degrees ▼ ]"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait until  [ Bumper Sensor ]  is pressing"),
    block("stop driving"),
],

"intermediate/align-full-routine": [
    hat("when started"),
    sensor_block("calibrate  [ Inertial Sensor ]"),
    wait_block("wait  [ 2 ]  [ seconds ▼ ]"),
    block("set drive velocity to  [ 20 ]  [ % ▼ ]"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait until  [Distance Sensor] distance [MM▼]  ≤  50"),
    block("stop driving"),
    block("turn for  [ RIGHT ▼ ]  [ 90 ]  [ degrees ▼ ]"),
    block("drive  [ FORWARD ▼ ]"),
    wait_block("wait until  [ Bumper Sensor ]  is pressing"),
    block("stop driving"),
    block("drive for  [ FORWARD ▼ ]  [ 24 ]  [ inches ▼ ]"),
],

# ══════════════════════════════════════════════════════════
# MIX-N-MATCH
# ══════════════════════════════════════════════════════════

"mix-n-match/organized-auto-functions": [
    func_hat("define  [ driveForward ( dist ) ]"),
    block("drive for  [ FORWARD ▼ ]  [ dist ]  [ inches ▼ ]", COLOR_DRIVE, INDENT),
    nest_close(color=COLOR_FUNC),
    func_hat("define  [ turnRight ( deg ) ]"),
    block("turn for  [ RIGHT ▼ ]  [ deg ]  [ degrees ▼ ]", COLOR_DRIVE, INDENT),
    nest_close(color=COLOR_FUNC),
    func_hat("define  [ alignToWall ( ) ]"),
    block("set drive velocity to  [ 20 ]  [ % ▼ ]", COLOR_DRIVE, INDENT),
    block("drive  [ FORWARD ▼ ]", COLOR_DRIVE, INDENT),
    wait_block("wait until  [ Bumper Sensor ]  is pressing", INDENT),
    block("stop driving", COLOR_DRIVE, INDENT),
    nest_close(color=COLOR_FUNC),
    hat("when started"),
    block("call  driveForward ( 24 )", COLOR_FUNC),
    block("call  turnRight ( 90 )", COLOR_FUNC),
    block("call  alignToWall ( )", COLOR_FUNC),
],

}

# ─── Generate all images ─────────────────────────────────────────────────────
ok = []
fail = []

for key, specs in images.items():
    outpath = f"{BASE}/{key}.png"
    try:
        render(specs, outpath)
        ok.append(key)
        print(f"  OK  {key}.png")
    except Exception as e:
        fail.append((key, str(e)))
        print(f"FAIL  {key}.png  ->  {e}")

print(f"\nDone: {len(ok)} generated, {len(fail)} failed")
if fail:
    for k,e in fail:
        print(f"  FAILED: {k}: {e}")
