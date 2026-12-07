#!/usr/bin/env python3
"""Convert room dimensions and air changes per hour into airflow."""
import argparse,json

def calculate(length,width,height,ach):
    if min(length,width,height,ach)<=0: raise ValueError("All inputs must be positive.")
    volume=length*width*height; flow=volume*ach
    return {"room_volume_m3":volume,"airflow_m3_h":flow,"airflow_l_s":flow/3.6}

def main():
    p=argparse.ArgumentParser(description="Ventilation airflow estimator")
    for k,v in [("length",5),("width",4),("height",2.7),("ach",5)]: p.add_argument("--"+k,type=float,default=v)
    p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    try:
        if a.self_test: assert calculate(5,4,2.7,5)["airflow_m3_h"]==270; print("Self-test passed."); return
        print(json.dumps(calculate(a.length,a.width,a.height,a.ach),indent=2))
    except ValueError as e: p.error(str(e))
if __name__=="__main__": main()
