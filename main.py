from dataclasses import dataclass
from collections import defaultdict

@dataclass
class ReturnCase:
    case_id: str
    hub: str
    reason: str
    received_day: int
    closed_day: int | None
    stage_days: dict

    @property
    def cycle_days(self):
        return None if self.closed_day is None else self.closed_day - self.received_day

def hub_kpis(cases, sla_days=7):
    grouped=defaultdict(list)
    for c in cases:
        if c.cycle_days is not None:
            grouped[c.hub].append(c)
    result={}
    for hub, items in grouped.items():
        cycles=[c.cycle_days for c in items]
        result[hub]={"cases":len(items),"avg_cycle_days":round(sum(cycles)/len(cycles),2),
                     "sla_breach_rate":round(sum(d>sla_days for d in cycles)/len(cycles),3)}
    return result

def bottleneck_ranking(cases):
    totals=defaultdict(float); counts=defaultdict(int)
    for c in cases:
        for stage,days in c.stage_days.items():
            totals[stage]+=days; counts[stage]+=1
    ranked=[(s, round(totals[s]/counts[s],2)) for s in totals]
    return sorted(ranked, key=lambda x: x[1], reverse=True)

def sample_cases():
    hubs=["Paris","London","New York","Hong Kong","Singapore","Milan"]
    cases=[]
    for i,hub in enumerate(hubs*4):
        cycle=3+(i%8)
        cases.append(ReturnCase(f"RET-{i+1:03d}",hub,["size","condition","changed_mind"][i%3],0,cycle,
            {"intake":1.0,"quality_control":1.0+(i%4),"refund":0.5+(i%3)*0.5,"restock":0.5}))
    return cases

def main():
    cases=sample_cases()
    print("Returns KPI by hub:")
    for hub,kpi in sorted(hub_kpis(cases).items()):
        print(hub,kpi)
    print("Bottlenecks:",bottleneck_ranking(cases))

if __name__=="__main__":
    main()
