"""Rebuild the GitHub reading lists from the two JSON files (Python 3)."""

import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit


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


SOURCE_GROUPS = {
    "manuscript": "正文引用 · Cited in the survey text",
    "roadmap": "路线图补充 · Additional works in the survey roadmap",
    "supplement": "调研补充 · Additional works from the bibliography and research notes",
}


def source_group(paper):
    if "manuscript" in paper["sources"]:
        return "manuscript"
    if "roadmap" in paper["sources"]:
        return "roadmap"
    return "supplement"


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


def venue_link(paper):
    venue = paper.get("venue") or urlsplit(paper["url"]).hostname or "—"
    status = paper.get("venue_status")
    if status == "preprint_record":
        return f"{cell(venue)} preprint"
    if status == "author_reported":
        edition = paper.get("venue_year")
        if edition and edition != paper["year"]:
            venue += f" {edition}"
        venue += " (author-reported)"
    source = paper.get("publication_url") or paper.get("venue_evidence_url")
    return f"[{cell(venue)}]({source})" if source else cell(venue)


def rows(papers, classes, view, function=None):
    column = {"function": "Application domain", "domain": "Subcategory", "all": "4E function / domain"}[view]
    lines = [f"| Year | Paper | {column} |", "|---|---|---|"]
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
        link = paper_link(p)
        if c["context"]:
            link += " · " + join_labels(c["context"])
        if view == "all" and p.get("alternate_titles"):
            link += "<br>Earlier title: " + join_labels(p["alternate_titles"])
        if view == "all" and p.get("publication_title"):
            link += "<br>Venue lists “" + cell(p["publication_title"]) + "”"
        lines.append(f"| {p['year'] or '—'} | {link} | {' · '.join(tags) or '—'} |")
    return "\n".join(lines)


def homepage_table(papers):
    lines = ["| Year | Paper | First author | Venue / source |", "|---|---|---|---|"]
    for paper in sorted_papers(papers):
        author = next(iter(paper["authors"]), "—")
        if author.count(", ") == 1:
            family, given = author.split(", ")
            author = f"{given} {family}"
        lines.append(f"| {paper['year'] or '—'} | {paper_link(paper)} | {cell(author)} | {venue_link(paper)} |")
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
    matrix = ["| Application / 应用领域 | " + " | ".join(FUNCTIONS) + " | All |", "|---|---:|---:|---:|---:|---:|"]
    applications = ["## Applications"]
    for section, (domain, (path, zh, desc)) in enumerate(DOMAINS.items(), start=1):
        selected = select("domains", domain)
        target = f"domains/{path}.md"
        applications += [f"### {domain}", f"**{zh}** · {len(selected)} works. {desc} [Browse this domain by 4E]({target})."]
        topic_papers = set()
        parts = [f"# {domain} · {zh}", home, desc, f"{len(selected)} distinct works. Each heading gathers papers associated with that function. A paper can appear under several headings."]
        tasks = ["| Survey section | Task | Papers discussed |", "|---|---|---|"]
        for number, task in TASKS.items():
            if not number.startswith(f"8.{section}."):
                continue
            works = select("application_topics", number, selected)
            if works:
                applications += [f"#### {task}", f"Survey §{number}", homepage_table(works)]
                topic_papers.update(p["id"] for p in works)
                links = []
                for p in sorted_papers(works):
                    label = p["roadmap"][0]["label"] if p["roadmap"] else p["title"]
                    links.append(f"[{cell(label)}]({p['url']})")
                tasks.append(f"| §{number} | {task} | {' · '.join(links)} |")
        if len(tasks) > 2:
            parts += ["## 本领域的研究任务 · Tasks in the survey", "\n".join(tasks)]
        further = [p for p in selected if p["id"] not in topic_papers]
        if further:
            applications += ["#### More papers in this domain", homepage_table(further)]
        applications.append("[↑ 返回目录 · Contents](#contents)")
        row = [f"[{domain} · {zh}](#{slug(domain)})"]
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

    cross_domain = [p for p in papers if not classes[p["id"]]["domains"]]
    if cross_domain:
        applications += ["### Cross-domain reading", "这些论文讨论通用原理、表征或评测，综述未指定单一应用领域。", homepage_table(cross_domain)]
    navigation = ["| 4E function | Guiding question | Subcategories / 子类 |", "|---|---|---|"]
    taxonomy = ["## 4E Taxonomy"]
    for func, (zh, question, leaves) in FUNCTIONS.items():
        selected = select("functions", func)
        path = f"taxonomy/{slug(func)}.md"
        taxonomy += [f"### {func}", f"**{zh}** · {question} · {len(selected)} works"]
        parts = [f"# {func} · {zh}", home, question, f"{len(selected)} distinct works. Jump to a subcategory to compare papers that share a mechanism."]
        links = [f"[{name}](#{slug(name)})" for name in leaves]
        parts += [" · ".join(links)]
        for leaf, blurb in leaves.items():
            subset = select("subcategories", leaf, selected)
            parts += [f"## {leaf}", blurb, rows(subset, classes, "function")]
            taxonomy += [f"#### {leaf}", blurb, homepage_table(subset)]
        other = [p for p in selected if not set(classes[p["id"]]["subcategories"]).intersection(leaves)]
        if other:
            parts += ["## Function-level reading", "The classification evidence places these works at the function level.", rows(other, classes, "function")]
            taxonomy += [f"#### Other {func} papers", "综述将以下工作归入本功能，未进一步指定子类。", homepage_table(other)]
        taxonomy.append("[↑ 返回目录 · Contents](#contents)")
        write(path, parts)
        links = [f"[{name}](#{slug(name)})" for name in leaves]
        navigation.append(f"| [{func} · {zh}](#{slug(func)}) | {question} | {' · '.join(links)} |")

    contextual = [p for p in papers if not classes[p["id"]]["functions"]]
    if contextual:
        taxonomy += ["### Background and evaluation", "这里收录提供理论基础、领域综述或诊断评测的工作。", homepage_table(contextual)]

    coverage = Counter(source_group(p) for p in papers)
    venue_counts = Counter(p.get("venue_status") for p in papers)
    latest_year = max(p["year"] for p in papers if p["year"])
    latest_counts = Counter(p["venue_status"] for p in papers if p["year"] == latest_year)
    catalog = ["# 全部文献 · Complete catalog", "[首页 · Home](README.md) · [入门导读 · Reading guide](START-HERE.md)",
               f"{len(papers)} unique records. Use your browser’s Find command for a title or acronym. Years follow the conference edition or journal record when known, otherwise the first public posting. Forthcoming editions are identified separately. The survey roadmap follows first-public or release dates."]
    for group, label in SOURCE_GROUPS.items():
        catalog += [f"## {label}", rows([p for p in papers if source_group(p) == group], classes, "all")]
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
    roadmap = ["# 研究路线图 · Survey roadmap", "[首页 · Home](README.md) · [全部文献 · Complete catalog](CATALOG.md)",
               "The roadmap groups methods by their principal role and first-public date. The six companion diagnostic studies examine where the evidence for a model’s decision value holds. I-JEPA and V-JEPA are representation-learning precursors."]
    for track, group in tracks.items():
        lines = ["| First public / release | Figure label | Paper |", "|---|---|---|"]
        for item, p in sorted(group, key=lambda pair: pair[0]["date"]):
            lines.append(f"| {cell(item['date'])} | {cell(item['label'])} | [{cell(p['title'])}]({item['url']}) |")
        roadmap += [f"## {track}", "\n".join(lines)]
    write("ROADMAP.md", roadmap)

    intro = [
        "# World Models for Decision-Making: A Cross-Domain Survey",
        f"**{len(papers)} papers · 4 functions · 11 subcategories · 7 application domains**",
        "一个机器人如何从图像判断当前状态，推演不同动作的后果，再决定下一步？用 **4E** 追踪世界模型在决策中承担的功能，或选择一个应用领域，直接比较解决相似问题的论文。",
        "[双语入门导读 · Start here](START-HERE.md) · [4E 论文清单](#4e-taxonomy) · [应用领域论文清单](#applications) · [研究路线图](ROADMAP.md) · [去重总目录](CATALOG.md)",
        "## Contents",
        "点击功能、子类或领域名称可跳到本页对应的论文列表。每组按年份从早到晚排列，同年按题名字母顺序排列。Follow a function or application to browse papers from earliest to latest. Select a title to read the paper.",
        "\n".join(navigation),
        "按领域阅读时，点击左列可查看该领域的研究任务和论文；点击数字可打开该领域与对应 4E 功能的交叉清单。",
        "\n".join(matrix),
        "[背景与评测论文](#background-and-evaluation) · [跨领域阅读](#cross-domain-reading)",
        f"**文献来源（2026-12-03）**　正文引用 {coverage['manuscript']} 篇，综述路线图另收 {coverage['roadmap']} 篇，参考文献库和调研底稿补充 {coverage['supplement']} 篇。跨类论文在各相关位置展示，总数按论文去重。",
        f"**发表记录（2026-12-03）**　{venue_counts['documented']} 篇有可追溯的会刊、会议日程或书目记录，{venue_counts['author_reported']} 篇采用作者披露的会场信息，{venue_counts['preprint_record']} 篇目前仅核实到预印本。点击会刊名可查看依据。",
        "**年份**　会议采用举办年份，期刊采用所引正式版本的年份。只有作者接收公告时采用已知的会议或接收年份。只有预印本记录时采用首次公开年份。已接收但会议尚在未来年份的条目采用首次公开年份，并在会名旁注明届次。Workshop 和 Findings 单独标明。",
        f"{latest_year} 年的 {sum(latest_counts.values())} 篇中，{latest_counts['documented']} 篇有会刊、会议日程或书目记录，{latest_counts['author_reported']} 篇有作者披露的会场信息，{latest_counts['preprint_record']} 篇目前仅核实到预印本。",
        "Select a paper title for the version used in the survey, or a venue name for the publication record, conference program or acceptance evidence. *Author-reported* marks a venue documented by the authors. A preprint label means this index has yet to verify a formal venue. The first author corresponds to the linked manuscript.",
    ]
    notes = [
        "## Data and maintenance",
        "正文的比较表、专题讨论和研究路线图提供分类依据，调研底稿补充扩展阅读的标签。诊断研究和相关背景资料保留各自的阅读角色。逐条分类依据及章节号见 [分类数据](data/classifications.json)，题名、年份、来源及原文入口见 [论文数据](data/papers.json)。",
        "To update the reading lists, edit the two JSON files and run `python tools/build_index.py`.",
    ]
    write("README.md", intro + taxonomy + applications + notes)


if __name__ == "__main__":
    build()
