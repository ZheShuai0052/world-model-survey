"""Rebuild the GitHub reading lists and benchmark supplement from data/ (Python 3)."""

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
    "digital-twins.object-scene": "Interactive object and scene twins",
    "robotics.scene-prediction": "Scene prediction and robot simulation",
    "science.physical-reasoning": "Visual reasoning about physical systems",
    "science.earth-observation": "Spatial inference from Earth observations",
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
    return sorted(papers, key=lambda p: (p["first_public_date"][:7], p["title"].casefold()))


def public_month(paper):
    return paper["first_public_date"][:7]


def monthly_counts(papers):
    counts = Counter(public_month(p) for p in papers)
    months = [f"{month:02d}" for month in range(1, 13)]
    years = sorted({date[:4] for date in counts})
    labels = months + (["Unknown month"] if any(len(date) == 4 for date in counts) else [])
    lines = ["| Year | " + " | ".join(labels) + " | Total |", "|---|" + "---:|" * (len(labels) + 1)]
    for year in years:
        values = [counts[f"{year}-{month}"] for month in months]
        if len(labels) > 12:
            values.append(counts[year])
        lines.append(f"| {year} | " + " | ".join(str(n) for n in [*values, sum(values)]) + " |")
    return "<details>\n<summary>按首次公开年月统计 · Monthly counts (one entry per paper)</summary>\n\n" + "\n".join(lines) + "\n\n</details>"


def domain_tasks(section, domain):
    prefixes = (f"8.{section}.", DOMAINS[domain][0] + ".")
    return {key: title for key, title in TASKS.items() if key.startswith(prefixes)}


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
    venue += f" {paper.get('venue_year') or paper['year']}"
    if status == "author_reported":
        venue += " (author-reported)"
    source = paper.get("publication_url") or paper.get("venue_evidence_url")
    return f"[{cell(venue)}]({source})" if source else cell(venue)


def function_links(c, prefix="", function=None):
    return [f"[{f} · {leaf}]({prefix}taxonomy/{slug(f)}.md#{slug(leaf)})"
            for f in ([function] if function else c["functions"])
            for leaf in c["subcategories"] if leaf in FUNCTIONS[f][2]]


FUNCTION_BASES = {
    "benchmark": "Measured capability",
    "environment": "Benchmark task interface",
    "analysis": "Function discussed",
    "software": "Supporting software",
}


def reading_roles(classification):
    roles = list(classification["context"])
    basis = classification.get("function_basis")
    if basis:
        roles.append(FUNCTION_BASES[basis])
    return roles


def application_links(c, prefix=""):
    links = []
    for section, domain in enumerate(DOMAINS, 1):
        for key, task in domain_tasks(section, domain).items():
            if key in c["application_topics"]:
                links.append(f"[{task}]({prefix}domains/{DOMAINS[domain][0]}.md#{slug(task)})")
    return links


def rows(papers, classes, view, function=None):
    column = {"function": "Application task", "domain": "4E subcategory", "task": "4E subcategory", "all": "4E subcategory / application task"}[view]
    lines = [f"| First public | Paper | {column} |", "|---|---|---|"]
    for p in sorted_papers(papers):
        c = classes[p["id"]]
        if view == "function":
            tags = application_links(c, "../")
        else:
            prefix = "" if view == "all" else "../"
            tags = function_links(c, prefix, function)
            if view == "all":
                tags += application_links(c)
        link = paper_link(p)
        roles = reading_roles(c)
        if roles:
            link += " · " + join_labels(roles)
        if view == "all" and p.get("alternate_titles"):
            link += "<br>Earlier title: " + join_labels(p["alternate_titles"])
        if view == "all" and p.get("publication_title"):
            link += "<br>Venue lists “" + cell(p["publication_title"]) + "”"
        lines.append(f"| {public_month(p)} | {link} | {' · '.join(tags)} |")
    return "\n".join(lines)


def homepage_table(papers, classes):
    lines = ["| First public | Paper | First author | Venue / source |", "|---|---|---|---|"]
    for paper in sorted_papers(papers):
        author = next(iter(paper["authors"]), "—")
        if author.count(", ") == 1:
            family, given = author.split(", ")
            author = f"{given} {family}"
        title = paper_link(paper)
        roles = reading_roles(classes[paper["id"]])
        if roles:
            title += " · " + join_labels(roles)
        date = f"[{public_month(paper)}]({paper['first_public_source']})"
        lines.append(f"| {date} | {title} | {cell(author)} | {venue_link(paper)} |")
    return "\n".join(lines)


def paper_review_notes(papers, classes, function):
    lines = ["| Paper | Subcategory | 归类依据 · Rationale |", "|---|---|---|"]
    for paper in sorted_papers(papers):
        for evidence in classes[paper["id"]]["evidence"]:
            if evidence.get("function") != function or not evidence.get("rationale"):
                continue
            leaf = evidence["subcategory"]
            source = f"[{cell(evidence['location'])}]({evidence['url']})"
            lines.append(
                f"| {paper_link(paper)} | [{leaf}](#{slug(leaf)}) | "
                f"{cell(evidence['rationale'])} {source} |"
            )
    return "\n".join(lines) if len(lines) > 2 else None


def build():
    papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))
    classes = json.loads((ROOT / "data/classifications.json").read_text(encoding="utf-8"))
    assert len(papers) == len(classes) and {p["id"] for p in papers} == set(classes)
    papers_by_id = {p["id"]: p for p in papers}
    for key, item in classes.items():
        functions, domains = item["functions"], item["domains"]
        leaves, topics = set(item["subcategories"]), set(item["application_topics"])
        basis = item.get("function_basis")
        assert basis is None or basis in FUNCTION_BASES, (key, basis)
        assert set(functions) <= FUNCTIONS.keys(), (key, functions)
        if not functions:
            assert basis == "software" and papers_by_id[key].get("evaluation_resource"), key
        else:
            assert basis != "software", key
        assert all(leaves.intersection(FUNCTIONS[f][2]) for f in functions), (key, functions, leaves)
        assert leaves <= {s for f in functions for s in FUNCTIONS[f][2]}, (key, leaves)
        assert set(domains) <= DOMAINS.keys(), (key, domains)
        assert "cross_domain_topic" not in item, key
        evidenced = {(e.get("function"), e.get("subcategory")) for e in item["evidence"]}
        assert all((function, leaf) in evidenced for function in functions for leaf in leaves if leaf in FUNCTIONS[function][2]), key
        allowed = [domain_tasks(n, d) for n, d in enumerate(DOMAINS, 1) if d in domains]
        assert all(topics.intersection(group) for group in allowed), (key, topics, domains)
        assert topics <= {k for group in allowed for k in group}, (key, topics)
    def select(group, tag, candidates=papers):
        return [p for p in candidates if tag in classes[p["id"]][group]]

    home = "[首页 · Home](../README.md) · [新手导读 · Reading guide](../START-HERE.md) · [全部文献 · All works](../CATALOG.md)"
    matrix = ["| Application / 应用领域 | " + " | ".join(FUNCTIONS) + " | All |", "|---|---:|---:|---:|---:|---:|"]
    applications = ["## Applications"]
    for section, (domain, (path, zh, desc)) in enumerate(DOMAINS.items(), start=1):
        selected = select("domains", domain)
        target = f"domains/{path}.md"
        applications += [f"### {domain}", f"**{zh}** · {len(selected)} works. {desc} [Browse this domain by 4E]({target})."]
        parts = [f"# {domain} · {zh}", home, desc, f"{len(selected)} distinct works. Browse by application task or 4E function."]
        task_sections = []
        for number, task in domain_tasks(section, domain).items():
            works = select("application_topics", number, selected)
            if works:
                scope = f"Task from survey §{number}" if number.startswith("8.") else "Additional reading topic"
                applications += [f"#### {task}", scope, homepage_table(works, classes)]
                task_sections += [f"## {task}", scope, rows(works, classes, "task")]
        parts += task_sections
        applications.append("[↑ 返回目录 · Contents](#contents)")
        row = [f"[{domain} · {zh}](#{slug(domain)})"]
        for func in FUNCTIONS:
            subset = select("functions", func, selected)
            row.append(f"[{len(subset)}]({target}#{slug(func)})" if subset else "0")
            if subset:
                parts += ["## " + func, rows(subset, classes, "domain", function=func)]
        row.append(str(len(selected)))
        matrix.append("| " + " | ".join(row) + " |")
        write(target, parts)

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
            taxonomy += [f"#### {leaf}", blurb, homepage_table(subset, classes)]
        review = paper_review_notes(selected, classes, func)
        if review:
            parts += ["## Classification notes", review]
            taxonomy.append(f"[逐篇归类依据 · Classification notes]({path}#classification-notes)")
        taxonomy.append("[↑ 返回目录 · Contents](#contents)")
        write(path, parts)
        links = [f"[{name}](#{slug(name)})" for name in leaves]
        navigation.append(f"| [{func} · {zh}](#{slug(func)}) | {question} | {' · '.join(links)} |")

    coverage = Counter(source_group(p) for p in papers)
    venue_counts = Counter(p.get("venue_status") for p in papers)
    latest_year = max(public_month(p)[:4] for p in papers)
    latest_counts = Counter(p["venue_status"] for p in papers if public_month(p)[:4] == latest_year)
    catalog = ["# 全部文献 · Complete catalog", "[首页 · Home](README.md) · [入门导读 · Reading guide](START-HERE.md)",
               f"{len(papers)} unique records. Each group is ordered by the earliest documented public version of the work (YYYY-MM), then by title. The README links each date to its source and gives the venue year separately."]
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
               "The roadmap groups studies by role and orders each group by the first public month of the paper. The figure index records the dates used in the original roadmap. I-JEPA and V-JEPA are representation-learning precursors."]
    for track, group in tracks.items():
        lines = ["| First public | Figure label | Paper | 4E subcategory |", "|---|---|---|---|"]
        for item, p in sorted(group, key=lambda pair: (public_month(pair[1]), pair[1]["title"].casefold())):
            tags = function_links(classes[p["id"]], function=track if track in FUNCTIONS else None)
            lines.append(f"| {public_month(p)} | {cell(item['label'])} | [{cell(p['title'])}]({item['url']}) | {' · '.join(tags)} |")
        roadmap += [f"## {track}", "\n".join(lines)]
    write("ROADMAP.md", roadmap)

    intro = [
        "# World Models for Decision-Making: A Cross-Domain Survey",
        f"**{len(papers)} papers · 4 functions · 11 subcategories · 7 application domains**",
        "一个机器人如何从图像判断当前状态，推演不同动作的后果，再决定下一步？用 **4E** 追踪世界模型在决策中承担的功能，或选择一个应用领域，直接比较解决相似问题的论文。",
        "[双语入门导读 · Start here](START-HERE.md) · [4E 论文清单](#4e-taxonomy) · [应用领域论文清单](#applications) · [研究路线图](ROADMAP.md) · [去重总目录](CATALOG.md) · [学术插图 · Figures](figures/README.md)",
        "## Contents",
        "点击功能、子类或领域名称可跳到对应清单。各组按论文首次公开年月从早到晚排列，同月按题名字母顺序排列。点击日期可核对来源，点击题名可阅读原文。",
        "\n".join(navigation),
        "按领域阅读时，点击左列可查看该领域的研究任务和论文；点击数字可打开该领域与对应 4E 功能的交叉清单。",
        "\n".join(matrix),
        "[背景与评测论文](CONTEXT.md) · [评测基准与工具](#evaluation-benchmarks)",
        "方法论文的 4E 标签对应其机制。基准标签对应测量能力或提供的交互接口，综述标签对应其讨论的功能，工具标明支持用途。应用任务沿用第 8 章的小节，补充主题单独注明。各组也收录来自调研底稿的相关论文。",
        f"**文献来源（2026-12-03）**　正文引用 {coverage['manuscript']} 篇，综述路线图另收 {coverage['roadmap']} 篇，参考文献库和调研底稿补充 {coverage['supplement']} 篇。跨类论文在各相关位置展示，总数按论文去重。",
        f"**发表记录（2026-12-03）**　{venue_counts['documented']} 篇有可追溯的会刊、会议日程或书目记录，{venue_counts['author_reported']} 篇采用作者披露的会场信息，{venue_counts['preprint_record']} 篇目前仅核实到预印本。点击会刊名可查看依据。",
        "**首次公开年月**　同一工作的预印本、公开审稿稿件、作者公开的技术报告和正式论文合并计数，取可核实的最早公开时间。arXiv 采用 v1 提交年月。会刊栏单列正式发表或接收年份。Workshop 和 Findings 单独标明。",
        f"{latest_year} 年首次公开的论文有 {sum(latest_counts.values())} 篇。其中 {latest_counts['documented']} 篇有会刊、会议日程或书目记录，{latest_counts['author_reported']} 篇有作者披露的会场信息，{latest_counts['preprint_record']} 篇目前仅核实到预印本。",
        monthly_counts(papers),
        "Select a paper title for the version used in the survey, or a venue name for the publication record, conference program or acceptance evidence. *Author-reported* marks a venue documented by the authors. A preprint label means this index has yet to verify a formal venue. The first author corresponds to the linked manuscript.",
    ]
    notes = [
        "## Data and maintenance",
        "正文的比较表、专题讨论和研究路线图提供分类依据，调研底稿补充扩展阅读的标签。诊断研究和相关背景资料保留各自的阅读角色。逐条分类依据及章节号见 [分类数据](data/classifications.json)，题名、年份、来源及原文入口见 [论文数据](data/papers.json)。",
        "Edit the paper and classification records in `data/` to update the reading lists. Additional application benchmarks and evaluation software are in [the benchmark supplement](data/benchmark_supplement.json). Rebuild with `python tools/build_index.py`.",
    ]
    supplement = json.loads((ROOT / "data/benchmark_supplement.json").read_text(encoding="utf-8"))
    indexed_resources = {p.get("evaluation_resource"): p for p in papers if p.get("evaluation_resource")}
    indexed_titles = {p["title"].casefold() for p in papers}
    supplement_by_label = {b["label"]: b for b in supplement["benchmarks"]}
    benchmark_rows = []
    for p in papers:
        if not p.get("benchmark"):
            continue
        b = p["benchmark"]
        if b["label"] in supplement_by_label:
            named = supplement_by_label[b["label"]]
            assert named["paper_url"] in (p["url"], p.get("publication_url")), b["label"]
            continue
        name = f"[{cell(b['label'])}]({b['project_url']}) · {paper_link(p)}"
        benchmark_rows.append((public_month(p), b["label"], p["first_public_source"],
                               name, b["task"], b["metric"], b["caveat"]))
    for b in supplement["benchmarks"]:
        assert b["title"].casefold() in indexed_titles, b["label"]
        label = cell(b["label"])
        if b.get("project_url"):
            label = f"[{label}]({b['project_url']})"
        name = f"**{label}** · [{cell(b['title'])}]({b['paper_url']})"
        if b["publication_url"] != b["paper_url"]:
            name += f" · [{cell(b['venue'])}]({b['publication_url']})"
        else:
            name += f" · {cell(b['venue'])}"
        benchmark_rows.append((b["first_public_month"], b["label"], b["first_public_source"],
                               name, b["task"], b["metric"], b["scope"]))
    assert len({row[1] for row in benchmark_rows}) == len(benchmark_rows)
    table = ["| Year/Month | Benchmark / paper | Task | Metric | Scope |", "|---|---|---|---|---|"]
    for month, label, source, name, task, metric, scope in sorted(benchmark_rows):
        table.append(f"| [{month}]({source}) | {name} | {cell(task)} | {cell(metric)} | {cell(scope)} |")
    benchmarks = [
        "## Evaluation benchmarks",
        f"此处收录 {len(benchmark_rows)} 项评测。日期链接指向相应版本最早可核实的论文、公告、模型或数据发布。正式发表记录见论文链接。",
        "\n".join(table), "### Evaluation software",
    ]
    for tool in supplement["tools"]:
        assert tool["label"] in indexed_resources, tool["label"]
        benchmarks.append(f"**{cell(tool['label'])}** · {tool['description']} "
                          f"[{cell(tool['paper'])} ({cell(tool['venue'])})]({tool['publication_url']}) · "
                          f"[Evaluation guide]({tool['docs']})")
    write("README.md", intro + taxonomy + applications + notes + benchmarks)


if __name__ == "__main__":
    build()
