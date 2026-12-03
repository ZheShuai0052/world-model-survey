"""Rebuild the GitHub reading lists from the two JSON files (Python 3)."""

import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FUNCTIONS = {
    "Encode": ("表征当前世界", "What information about the present does the agent keep?", {
        "Latent Code": "潜在编码 · Compress observations and history into an updatable state.",
        "Feature Map": "特征图 · Keep spatial correspondence between the representation and the scene.",
        "Token Embedding": "词元嵌入 · Represent patches, objects or visual codes as separately addressable units.",
    }),
    "Envision": ("推演可能未来", "What future can the model predict or simulate?", {
        "Forecasting": "预测 · Estimate what follows under the given conditions.",
        "Simulation": "模拟 · Roll the world forward under proposed actions or policies.",
        "Counterfactual": "反事实 · Change an intervention in a specific observed situation and examine the alternative outcome.",
    }),
    "Evoke": ("形成和修订任务知识", "What can the agent infer, revise or retrieve about the task?", {
        "Reasoning": "推理 · Derive plans, rules or explanations from information about the world.",
        "Reflecting": "反思 · Revise an existing account when new feedback exposes a mismatch.",
        "Enriching": "知识补充 · Retrieve experience or external knowledge relevant to the current task.",
    }),
    "Evaluate": ("评估行动与改进行为", "How does model feedback change a decision?", {
        "Inner-Loop Assessment and Optimization": "内环评估与优化 · Compare candidate actions for the decision at hand.",
        "Outer-Loop Self-Improvement": "外环自我改进 · Use feedback to update a policy or model that will be used again.",
    }),
}
DOMAINS = {
    "Robotics and Embodied AI": ("robotics", "机器人与具身智能", "From visual goal planning to manipulation and recovery after failed actions."),
    "Autonomous Driving and Transportation": ("driving", "自动驾驶与交通", "From predicting occupancy and motion to comparing maneuvers in a closed driving loop."),
    "GUI, Web, and Software Agents": ("software-agents", "GUI、网页与软件智能体", "From predicting the interface after a click to using interaction history in a long task."),
    "Games and Virtual Environments": ("games", "游戏与虚拟环境", "From learning an Atari policy in imagination to simulating a world that responds to a player."),
    "Scientific Discovery and Engineering": ("science", "科学发现与工程", "From forecasting physical systems to comparing interventions and design candidates."),
    "Digital Twins, Smart Cities, and Built Environments": ("digital-twins", "数字孪生、智慧城市与建成环境", "From modeling urban space to choosing controls for buildings and infrastructure."),
    "Social, Economic, and Multi-Agent Worlds": ("multi-agent", "社会、经济与多智能体世界", "From inferring another agent’s state to simulating the response of a population."),
}
TASKS = {
    "8.1.1": "Visual planning and goal-conditioned control",
    "8.1.2": "Multi-task manipulation and action generation",
    "8.1.3": "Policy improvement through imagination",
    "8.1.4": "State maintenance and recovery in long tasks",
    "8.2.1": "Traffic state and multi-agent motion",
    "8.2.2": "Controllable generation and safety testing",
    "8.2.3": "Planning and driving policies",
    "8.3.1": "Interface prediction and functional state",
    "8.3.2": "Action selection and risk control",
    "8.3.3": "Long tasks and interaction experience",
    "8.4.1": "Model-assisted game learning and search",
    "8.4.2": "Action control and continuous game simulation",
    "8.4.3": "Game rules and long-term state",
    "8.5.1": "Natural-system forecasting and conditional response",
    "8.5.2": "Engineering interventions and molecular design",
    "8.5.3": "Living systems and clinical trajectories",
    "8.5.4": "Knowledge state in the research process",
    "8.6.1": "Understanding and predicting urban space",
    "8.6.2": "Facility operation and equipment control",
    "8.6.3": "Communication and road-infrastructure resources",
    "8.7.1": "Cooperative control and partially observed games",
    "8.7.2": "Others’ states and social interaction",
    "8.7.3": "Population response and social mechanisms",
}


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def write(name, parts):
    dest = ROOT / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n\n".join(parts) + "\n", encoding="utf-8", newline="\n")


def cell(text):
    return str(text).replace("|", r"\|").replace("[", r"\[").replace("]", r"\]").replace("\n", " ")


def region(paper):
    if "manuscript" in paper["sources"]:
        return "正文 · Text"
    if "roadmap" in paper["sources"]:
        return "路线图 · Roadmap"
    return "延伸 · Further reading"


def sorted_papers(papers):
    return sorted(papers, key=lambda p: (p["year"] is None, p["year"] or 0, p["title"].casefold()))


def join_labels(items):
    return " · ".join(map(cell, items)) or "—"


def paper_link(paper):
    title = cell(paper["title"])
    names = [r["label"] for r in paper["roadmap"]]
    labels = [name for name in names if name.casefold() not in paper["title"].casefold()]
    prefix = f"**{cell(labels[0])}** · " if labels else ""
    return f"{prefix}[{title}]({paper['url']})" if paper["url"] else prefix + title


def rows(papers, classes, view, function=None):
    column = {"function": "Application domain", "domain": "Subcategory", "all": "4E function / domain"}[view]
    lines = [f"| Year | Paper | {column} | In the survey collection |", "|---|---|---|---|"]
    for p in sorted_papers(papers):
        c = classes[p["id"]]
        if view == "function":
            tags = [f"[{name}](../domains/{DOMAINS[name][0]}.md)" for name in c["domains"]]
        elif view == "domain":
            leaves = FUNCTIONS[function][2] if function else {}
            tags = [f"[{name}](../taxonomy/{slug(function)}.md#{slug(name)})" for name in c["subcategories"] if name in leaves]
        else:
            tags = [f"[{f}](taxonomy/{slug(f)}.md)" for f in c["functions"]]
            tags += [f"[{name}](domains/{DOMAINS[name][0]}.md)" for name in c["domains"]]
        details = list(c["context"])
        coverage = region(p)
        if details:
            coverage += " · " + join_labels(details)
        link = paper_link(p)
        if view == "all" and p.get("alternate_titles"):
            link += "<br>Earlier title: " + join_labels(p["alternate_titles"])
        lines.append(f"| {p['year'] or '—'} | {link} | {' · '.join(tags) or '—'} | {coverage} |")
    return "\n".join(lines)


def build():
    papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))
    classes = json.loads((ROOT / "data/classifications.json").read_text(encoding="utf-8"))
    assert len(papers) == len(classes) and {p["id"] for p in papers} == set(classes)
    for item in classes.values():
        assert set(item["functions"]) <= FUNCTIONS.keys()
        assert set(item["domains"]) <= DOMAINS.keys()
        assert set(item["subcategories"]) <= {s for f in item["functions"] for s in FUNCTIONS[f][2]}
    def select(group, tag, candidates=papers):
        return [p for p in candidates if tag in classes[p["id"]][group]]

    home = "[首页 · Home](../README.md) · [新手导读 · Reading guide](../START-HERE.md) · [全部文献 · All works](../CATALOG.md)"
    matrix = ["| Domain / 领域 | " + " | ".join(FUNCTIONS) + " | All |", "|---|---:|---:|---:|---:|---:|"]
    for section, (domain, (path, zh, desc)) in enumerate(DOMAINS.items(), start=1):
        selected = select("domains", domain)
        target = f"domains/{path}.md"
        parts = [f"# {domain} · {zh}", home, desc, f"{len(selected)} distinct works. Each heading gathers papers associated with that function. A paper can appear under several headings."]
        tasks = ["| Survey section | Task | Papers discussed |", "|---|---|---|"]
        for number, task in TASKS.items():
            if not number.startswith(f"8.{section}."):
                continue
            works = select("application_topics", number, selected)
            if works:
                links = []
                for p in sorted_papers(works):
                    label = p["roadmap"][0]["label"] if p["roadmap"] else p["title"]
                    links.append(f"[{cell(label)}]({p['url']})")
                tasks.append(f"| §{number} | {task} | {' · '.join(links)} |")
        if len(tasks) > 2:
            parts += ["## 本领域的研究任务 · Tasks in the survey", "\n".join(tasks)]
        row = [f"[{domain} · {zh}]({target})"]
        for func in FUNCTIONS:
            subset = select("functions", func, selected)
            row.append(f"[{len(subset)}]({target}#{slug(func)})" if subset else "0")
            if subset:
                parts += ["## " + func, rows(subset, classes, "domain", function=func)]
        other = [p for p in selected if not classes[p["id"]]["functions"]]
        if other:
            parts += ["## Additional domain reading", "These works have a domain assignment only.", rows(other, classes, "domain")]
        row.append(str(len(selected)))
        matrix.append("| " + " | ".join(row) + " |")
        write(target, parts)

    navigation = ["| 4E function | Guiding question | Subcategories / 子类 |", "|---|---|---|"]
    for func, (zh, question, leaves) in FUNCTIONS.items():
        selected = select("functions", func)
        path = f"taxonomy/{slug(func)}.md"
        parts = [f"# {func} · {zh}", home, question, f"{len(selected)} distinct works. Jump to a subcategory to compare papers that share a mechanism."]
        links = [f"[{name}](#{slug(name)})" for name in leaves]
        parts += [" · ".join(links)]
        for leaf, blurb in leaves.items():
            subset = select("subcategories", leaf, selected)
            parts += [f"## {leaf}", blurb, rows(subset, classes, "function")]
        other = [p for p in selected if not set(classes[p["id"]]["subcategories"]).intersection(leaves)]
        if other:
            parts += ["## Function-level reading", "The classification evidence places these works at the function level.", rows(other, classes, "function")]
        write(path, parts)
        links = [f"[{name}]({path}#{slug(name)})" for name in leaves]
        navigation.append(f"| [{func} · {zh}]({path}) | {question} | {' · '.join(links)} |")

    coverage = Counter(region(p) for p in papers)
    source_labels = ["正文 · Text", "路线图 · Roadmap", "延伸 · Further reading"]
    catalog = ["# 全部文献 · Complete catalog", "[首页 · Home](README.md) · [入门导读 · Reading guide](START-HERE.md)",
               f"{len(papers)} unique records. Use your browser’s Find command for a title or acronym. Each work appears once in this list. The year is the recorded publication year where available, the first posting for arXiv-only records, or the year in the survey collection. Figure 2 uses its own first-public or release dates."]
    for label in source_labels:
        catalog += [f"## {label}", rows([p for p in papers if region(p) == label], classes, "all")]
    write("CATALOG.md", catalog)

    topics = sorted({topic for c in classes.values() for topic in c["context"]})
    background = ["# 阅读背景与评测 · Background and evaluation", "[首页 · Home](README.md) · [全部文献 · Complete catalog](CATALOG.md)",
                  "Which assumptions support a method, and how are its claims tested? These reading lists collect works identified in the survey materials as foundations, surveys, representation precursors or evaluations. Read a diagnostic alongside the method whose behavior it examines."]
    for topic in topics:
        background += [f"## {topic}", rows(select("context", topic), classes, "all")]
    write("CONTEXT.md", background)

    tracks = {**{f: [] for f in FUNCTIONS}, "Diagnostics": []}
    for p in papers:
        for item in p["roadmap"]:
            role = item["role"] if item["role"] in FUNCTIONS else "Diagnostics"
            tracks[role].append((item, p))
    roadmap = ["# Figure 2 · 研究路线图", "[首页 · Home](README.md) · [全部文献 · Complete catalog](CATALOG.md)",
               "Figure 2 groups methods by their principal role and first-public date. The six companion diagnostic studies examine where the evidence for a model’s decision value holds. I-JEPA and V-JEPA are representation-learning precursors."]
    for track, group in tracks.items():
        lines = ["| First public / release | Figure label | Paper |", "|---|---|---|"]
        for item, p in sorted(group, key=lambda pair: pair[0]["date"]):
            lines.append(f"| {cell(item['date'])} | {cell(item['label'])} | [{cell(p['title'])}]({item['url']}) |")
        roadmap += [f"## {track}", "\n".join(lines)]
    write("ROADMAP.md", roadmap)

    intro = [
        "# World Models for Decision-Making: A Cross-Domain Survey",
        f"**世界模型论文导航** · {len(papers)} works across seven application domains. Browse by what a world model does for a decision, or start with the environment where the agent acts.",
        "[第一次读世界模型？从这里开始 · Start here](START-HERE.md)　|　[完整论文目录 · All works](CATALOG.md)　|　[Figure 2 路线图 · Roadmap](ROADMAP.md)　|　[背景与评测 · Background](CONTEXT.md)",
        "## 从研究问题出发 · Browse by function",
        "读一篇论文时，可以先问模型交给智能体的是什么：当前状态、可能的未来、任务知识，还是选择或改进行为的依据？同一篇论文可以回答多个问题。",
        "\n".join(navigation),
        "## 从应用领域出发 · Browse by domain",
        "点击领域名称可看该领域的全部论文，点击数字可看同时带有该领域和功能标签的工作。例如，想看自动驾驶中如何模拟候选动作，就点驾驶一行的 Envision。Counts are distinct works per cell. A work can appear in more than one cell.",
        "\n".join(matrix),
        "## 收录范围 · Coverage",
        f"The index follows the survey materials dated 3 December 2026. It includes **{coverage[source_labels[0]]}** works cited in the manuscript, **{coverage[source_labels[1]]}** additional works in the Figure 2 companion index, and **{coverage[source_labels[2]]}** further readings from the bibliography and research collection. The complete catalog counts each work once.",
        "正文的比较表、专题讨论和 Figure 2 提供分类依据，调研底稿补充扩展阅读的标签。诊断研究和相关背景资料保留各自的阅读角色。逐条分类依据及章节号见 [分类数据](data/classifications.json)，题名、年份、来源及原文入口见 [论文数据](data/papers.json)。",
        "To update the reading lists, edit the two JSON files and run `python tools/build_index.py`.",
    ]
    write("README.md", intro)


if __name__ == "__main__":
    build()
