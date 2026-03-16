#!/usr/bin/env python3
"""ASCII art generator — text banners and shape drawing."""
import sys, math

def banner(text, char="#", pad=1):
    w=len(text)+pad*2+2; lines=[]
    lines.append(char*w)
    lines.append(char+" "*pad+text+" "*pad+char)
    lines.append(char*w)
    return "\n".join(lines)

def box(text, style="single"):
    chars={"single":("┌","─","┐","│","└","┘"),"double":("╔","═","╗","║","╚","╝"),
           "round":("╭","─","╮","│","╰","╯")}
    tl,h,tr,v,bl,br=chars.get(style,chars["single"])
    w=len(text)+2; return f"{tl}{h*w}{tr}\n{v} {text} {v}\n{bl}{h*w}{br}"

def circle(radius=10, fill="*", empty=" "):
    lines=[]
    for y in range(-radius,radius+1):
        row=""
        for x in range(-radius*2,radius*2+1):
            if abs(math.sqrt((x/2)**2+y**2)-radius)<0.5: row+=fill
            else: row+=empty
        lines.append(row)
    return "\n".join(lines)

def bar_chart(data, width=40):
    mx=max(data.values()); lines=[]
    for label,val in data.items():
        bar="█"*int(val/mx*width)
        lines.append(f"{label:10s} |{bar} {val}")
    return "\n".join(lines)

if __name__ == "__main__":
    text=" ".join(sys.argv[1:]) or "ROGUE"
    print(banner(text)); print()
    print(box(text,"round")); print()
    print(bar_chart({"Python":95,"Rust":70,"Go":65,"JS":80}))
