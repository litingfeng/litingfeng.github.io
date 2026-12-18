"""Builds index.html for litingfeng.github.io from the data below."""
import html, sys

ME = "Tingfeng Li"
SCHOLAR = "https://scholar.google.com/citations?user=kDoYCPMAAAAJ&hl=en"

def authors(s):
    return html.escape(s).replace(ME, f"<strong>{ME}</strong>")

# ---------------------------------------------------------------- news
NEWS = [
    ("Nov 2026", '<a href="https://arxiv.org/abs/2611.17126">STeP-C</a>, real-time neural compression for distributed fiber-optic sensing, is accepted to <b>WACV 2027</b> (Applications Track). Preprint on arXiv.'),
    ("Oct 2026", 'Fiber route reconstruction with co-registered DAS/DTSS is out in <i>Journal of Physics: Conference Series</i>.'),
    ("May 2026", '<b>Mix-CLAP</b>, noise-aware audio-language models, presented at <b>ICASSP 2026</b>.'),
    ("Feb 2026", 'Manhole localization and diagnostics with DAS/DTS published in <b>Journal of Lightwave Technology</b>.'),
    ("Sep 2025", 'Energy-based generative models for DAS event classification at <b>ECOC 2025</b>.'),
    ("Mar 2025", 'First-author paper on AI-driven road deformation detection over deployed fiber at <b>OFC 2025</b>.'),
]

# ---------------------------------------------------------------- research themes
THEMES = [
    ("compress", "Neural compression for fiber sensing",
     "Distributed acoustic sensing makes hundreds of megabytes of data each second. I build learned codecs that compress this stream in real time on one GPU, so carriers can keep and send the data at network scale.",
     "STeP-C · WACV 2027"),
    ("wave", "AI for distributed fiber-optic sensing",
     "I turn deployed telecom fiber into a city-wide sensor. My work covers event classification, anomaly detection, road and manhole diagnostics, and fiber route mapping, all tested on live carrier networks.",
     "OFC · ECOC · OECC · JLT"),
    ("robot", "Embodied AI for sensing",
     "I use a quadruped robot with LiDAR and cameras to map outdoor sites and to help build and read sensing infrastructure in the field.",
     "Ongoing"),
    ("spark", "Learning with limited data",
     "My Ph.D. work studied how models learn from few labels: few-shot and zero-shot learning, transferable rewards for localization, and adaptive data augmentation.",
     "ICLR · ICCV · ACCV"),
]

ICONS = {
 "compress": '<path d="M4 9h16M4 15h16M9 4l3 3 3-3M9 20l3-3 3 3"/>',
 "wave": '<path d="M2 12c2-5 4-5 6 0s4 5 6 0 4-5 6 0 2 3 2 3"/>',
 "robot": '<rect x="4" y="8" width="16" height="10" rx="3"/><path d="M12 4v4M8 13h.01M16 13h.01M7 18v2M17 18v2"/>',
 "spark": '<path d="M12 3l2.2 5.8L20 11l-5.8 2.2L12 19l-2.2-5.8L4 11l5.8-2.2z"/>',
}

# ---------------------------------------------------------------- selected papers
# image=None -> typographic tile
SELECTED = [
 dict(title="STeP-C: Real-Time Neural Compression for Distributed Fiber-Optic Sensing at Scale",
      authors="Tingfeng Li, Ming-Fang Huang, Shaobo Han, Yue Tian",
      venue="WACV 2027", venue_long="IEEE/CVF Winter Conference on Applications of Computer Vision (WACV), Applications Track, 2027",
      tile=("STeP-C", "Spatio-temporal predictive compression"), tone="blue",
      links=[("arXiv", "https://arxiv.org/abs/2611.17126"), ("PDF", "https://arxiv.org/pdf/2611.17126")],
      bib="""@article{li2026stepc,
  title   = {STeP-C: Real-Time Neural Compression for Distributed Fiber-Optic Sensing at Scale},
  author  = {Li, Tingfeng and Huang, Ming-Fang and Han, Shaobo and Tian, Yue},
  journal = {arXiv preprint arXiv:2611.17126},
  year    = {2026}
}"""),
 dict(title="Field Tests of AI-Driven Road Deformation Detection Leveraging Ambient Noise over Deployed Fiber Networks",
      authors="Tingfeng Li, Ming-Fang Huang, Shaobo Han, Yaowen Li, Glenn A. Wellbrock, Tiejun J. Xia, Scott Kotrla, James M. Moore, Ting Wang",
      venue="OFC 2025", venue_long="Optical Fiber Communication Conference (OFC), M1C.6, 2025",
      tile=("Road", "Deformation sensing over telecom fiber"), tone="teal",
      links=[("Paper", "https://opg.optica.org/abstract.cfm?uri=ofc-2025-M1C.6")],
      bib="""@inproceedings{li2025road,
  title     = {Field Tests of AI-Driven Road Deformation Detection Leveraging Ambient Noise over Deployed Fiber Networks},
  author    = {Li, Tingfeng and Huang, Ming-Fang and Han, Shaobo and Li, Yaowen and Wellbrock, Glenn A. and Xia, Tiejun J. and Kotrla, Scott and Moore, James M. and Wang, Ting},
  booktitle = {Optical Fiber Communication Conference (OFC)},
  pages     = {M1C.6},
  year      = {2025}
}"""),
 dict(title="Deep Learning-Based Intrusion Detection and Impulsive Event Classification for Distributed Acoustic Sensing Across Telecom Networks",
      authors="Shaobo Han, Ming-Fang Huang, Tingfeng Li, Jian Fang, Zhuocheng Jiang, Ting Wang",
      venue="JLT 2024", venue_long="Journal of Lightwave Technology, vol. 42, no. 12, pp. 4167–4176, 2024",
      image="images/jlt_fig1_thumb.jpg",
      links=[("Paper", "https://ieeexplore.ieee.org/abstract/document/10530902"), ("PDF", "https://shaobohan.net/IEEE_JLT_Intrusion_Gunshot_Preprint.pdf")],
      bib="""@article{han2024intrusion,
  author  = {Han, Shaobo and Huang, Ming-Fang and Li, Tingfeng and Fang, Jian and Jiang, Zhuocheng and Wang, Ting},
  title   = {Deep Learning-Based Intrusion Detection and Impulsive Event Classification for Distributed Acoustic Sensing Across Telecom Networks},
  journal = {Journal of Lightwave Technology},
  volume  = {42},
  number  = {12},
  pages   = {4167--4176},
  year    = {2024},
  doi     = {10.1109/JLT.2024.3401244}
}"""),
 dict(title="Learning Transferable Reward for Query Object Localization with Policy Adaptation",
      authors="Tingfeng Li, Shaobo Han, Martin Renqiang Min, Dimitris N. Metaxas",
      venue="ICLR 2022", venue_long="International Conference on Learning Representations (ICLR), 2022",
      image="images/polad_thumb.jpg",
      links=[("Paper", "https://openreview.net/pdf?id=92tYQiil17"), ("arXiv", "https://arxiv.org/abs/2202.12403"),
             ("Slides", "materials/ICLR2022_policyadapt_Final_.pdf"),
             ("Talk", "https://recorder-v3.slideslive.com/?share=63906&s=33b2a476-3202-4db6-bdc3-ce996afbc642"),
             ("Code", "https://github.com/litingfeng/Localization-by-OrdEmbed")],
      bib="""@inproceedings{li2022learning,
  title     = {Learning Transferable Reward for Query Object Localization with Policy Adaptation},
  author    = {Tingfeng Li and Shaobo Han and Martin Renqiang Min and Dimitris N. Metaxas},
  booktitle = {International Conference on Learning Representations},
  year      = {2022},
  url       = {https://openreview.net/forum?id=92tYQiil17}
}"""),
 dict(title="Vehicle Run-Off-Road Event Automatic Detection by Fiber Sensing Technology",
      authors="Tingfeng Li, Yuheng Chen, Ming-Fang Huang, Shaobo Han, Ting Wang",
      venue="OFC 2021", venue_long="Optical Fiber Communications Conference and Exhibition (OFC), 2021",
      image="images/ofc_thumb.jpg",
      links=[("Paper", "https://ieeexplore.ieee.org/document/9489744")],
      bib="""@inproceedings{li2021vehicle,
  author    = {Li, Tingfeng and Chen, Yuheng and Huang, Ming-Fang and Han, Shaobo and Wang, Ting},
  booktitle = {2021 Optical Fiber Communications Conference and Exhibition (OFC)},
  title     = {Vehicle Run-off-Road Event Automatic Detection by Fiber Sensing Technology},
  pages     = {1--3},
  year      = {2021}
}"""),
 dict(title="AdaTransform: Adaptive Data Transformation",
      authors="Zhiqiang Tang, Xi Peng, Tingfeng Li, Yizhe Zhu, Dimitris N. Metaxas",
      venue="ICCV 2019 · Oral", venue_long="IEEE/CVF International Conference on Computer Vision (ICCV), 2019 (Oral)",
      image="images/adatrans_thumb.jpg",
      links=[("Paper", "https://openaccess.thecvf.com/content_ICCV_2019/papers/Tang_AdaTransform_Adaptive_Data_Transformation_ICCV_2019_paper.pdf")],
      bib="""@inproceedings{tang2019adatransform,
  author    = {Tang, Zhiqiang and Peng, Xi and Li, Tingfeng and Zhu, Yizhe and Metaxas, Dimitris N.},
  title     = {AdaTransform: Adaptive Data Transformation},
  booktitle = {Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)},
  pages     = {2998--3006},
  year      = {2019}
}"""),
]

# ---------------------------------------------------------------- full list (from Google Scholar, Dec 2026)
# (year, kind, title, authors, venue, url)
ALL = [
 (2026, "Preprint", "STeP-C: Real-Time Neural Compression for Distributed Fiber-Optic Sensing at Scale",
  "Tingfeng Li, Ming-Fang Huang, Shaobo Han, Yue Tian", "WACV 2027 (Applications Track) · arXiv:2611.17126", "https://arxiv.org/abs/2611.17126"),
 (2026, "Conference", "Field Demonstration of Fiber Route Reconstruction Using Co-Registered Rayleigh DAS/DTSS and Multi-Anchor Correspondence",
  "Jian Fang, Ming-Fang Huang, Tingfeng Li, Scott Kotrla, Jeffrey A. Mundt, Junqiang Hu, Ting Wang, Yoshiaki Aono",
  "Journal of Physics: Conference Series 3341(1), 012164", "https://iopscience.iop.org/article/10.1088/1742-6596/3341/1/012164"),
 (2026, "Conference", "Mix-CLAP: Adaptive Fusion of Knowledge-Distilled Audio Embeddings for Noise-Aware Audio-Language Models",
  "Wataru Kohno, Shaobo Han, Noriyuki Tonami, Tingfeng Li, Jingchen Sun, Ting Wang", "ICASSP 2026", "https://ieeexplore.ieee.org/abstract/document/11462496"),
 (2026, "Conference", "Fiber Optics Sensing: Technology & Applications",
  "Ezra Ip, Yue-Kai Huang, Fatih Yaman, Junqiang Hu, Ming-Fang Huang, Shaobo Han, Jian Fang, Tingfeng Li, Sarper Ozharar, Yoshiaki Aono, Koji Asahi, Ting Wang",
  "OFC 2026, M3J.5", "https://opg.optica.org/abstract.cfm?uri=OFC-2026-M3J.5"),
 (2026, "Journal", "Manhole Localization and Condition Diagnostics in Telecom Networks Using Distributed Acoustic and Temperature Sensing",
  "Shaobo Han, Ming-Fang Huang, Yaowen Li, Glenn A. Wellbrock, Tiejun J. Xia, Scott Kotrla, Jeffrey A. Mundt, James M. Moore, Philip Ji, Tingfeng Li, Yuheng Chen, Ting Wang, Yoshiaki Aono",
  "Journal of Lightwave Technology 44(3), 1086–1093", "https://opg.optica.org/abstract.cfm?uri=jlt-44-3-1086"),
 (2025, "Conference", "THAT: Token-wise High-frequency Augmentation Transformer for Hyperspectral Pansharpening",
  "Hongkun Jin, Hongcheng Jiang, Zejun Zhang, Yuan Zhang, Jia Fu, Tingfeng Li, Kai Luo", "IEEE SMC 2025", "https://ieeexplore.ieee.org/abstract/document/11343459"),
 (2025, "Conference", "Energy-Based Generative Models for Distributed Acoustic Sensing Event Classification in Telecom Networks",
  "Shaobo Han, Ming-Fang Huang, Tingfeng Li, Scott Kotrla, Jeffrey A. Mundt, Ting Wang, Yoshiaki Aono", "ECOC 2025", "https://ieeexplore.ieee.org/abstract/document/11263015"),
 (2025, "Conference", "First City-Scale Deployment of DASs with Satellite Imagery and AI for Live Telecom Infrastructure Management",
  "Ming-Fang Huang, Tingfeng Li, Shaobo Han, Biplob Debnath, Eric Cosatto, Tina Zheng, Scott Kotrla, Glenn A. Wellbrock, Tiejun J. Xia, Jeffrey A. Mundt, Ting Wang, Yoshiaki Aono, Koji Asahi",
  "OECC/PSC 2025", "https://ieeexplore.ieee.org/abstract/document/11111070"),
 (2025, "Conference", "Field Trials of Manhole Localization and Condition Diagnostics by Using Ambient Noise and Temperature Data with AI in a Real-Time Integrated Fiber Sensing System",
  "Ming-Fang Huang, Shaobo Han, Yaowen Li, Glenn A. Wellbrock, Tiejun J. Xia, Scott Kotrla, James M. Moore, Philip Ji, Tingfeng Li, Yuheng Chen, Ting Wang, Yoshiaki Aono",
  "OFC 2025, M1C.1", "https://opg.optica.org/abstract.cfm?uri=OFC-2025-M1C.1"),
 (2025, "Conference", "Field Tests of AI-Driven Road Deformation Detection Leveraging Ambient Noise over Deployed Fiber Networks",
  "Tingfeng Li, Ming-Fang Huang, Shaobo Han, Yaowen Li, Glenn A. Wellbrock, Tiejun J. Xia, Scott Kotrla, James M. Moore, Ting Wang",
  "OFC 2025, M1C.6", "https://opg.optica.org/abstract.cfm?uri=ofc-2025-M1C.6"),
 (2024, "Journal", "Deep Learning-Based Intrusion Detection and Impulsive Event Classification for Distributed Acoustic Sensing Across Telecom Networks",
  "Shaobo Han, Ming-Fang Huang, Tingfeng Li, Jian Fang, Zhuocheng Jiang, Ting Wang",
  "Journal of Lightwave Technology 42(12), 4167–4176", "https://ieeexplore.ieee.org/abstract/document/10530902"),
 (2022, "Conference", "Learning Transferable Reward for Query Object Localization with Policy Adaptation",
  "Tingfeng Li, Shaobo Han, Martin Renqiang Min, Dimitris N. Metaxas", "ICLR 2022", "https://openreview.net/forum?id=92tYQiil17"),
 (2021, "Conference", "Vehicle Run-Off-Road Event Automatic Detection by Fiber Sensing Technology",
  "Tingfeng Li, Yuheng Chen, Ming-Fang Huang, Shaobo Han, Ting Wang", "OFC 2021", "https://ieeexplore.ieee.org/document/9489744"),
 (2019, "Conference", "AdaTransform: Adaptive Data Transformation",
  "Zhiqiang Tang, Xi Peng, Tingfeng Li, Yizhe Zhu, Dimitris N. Metaxas", "ICCV 2019 (Oral)",
  "https://openaccess.thecvf.com/content_ICCV_2019/html/Tang_AdaTransform_Adaptive_Data_Transformation_ICCV_2019_paper.html"),
 (2018, "Conference", "Simultaneous Face Detection and Head Pose Estimation: A Fast and Unified Framework",
  "Tingfeng Li, Xu Zhao", "ACCV 2018", "https://link.springer.com/chapter/10.1007/978-3-030-20887-5_12"),
 (2017, "Conference", "Cost Efficient Subcategory-Aware CNN for Object Detection",
  "Tingfeng Li, Xu Zhao", "ICIP 2017", "https://ieeexplore.ieee.org/document/8297074"),
]

PATENTS = [
 ("Locally Adaptive Anomaly Detection", "US 2026/0359645 A1", 2026, "https://patents.google.com/patent/US20260359645A1/en"),
 ("Energy-Based Generative Models for Fiber-Optic Event Classification", "US 2026/0254529 A1", 2026, "https://patents.google.com/patent/US20260254529A1/en"),
 ("Outdoor Application of Distributed Fiber Optic Sensing / Acoustic Sensing", "US 12,516,976 B2 · Granted", 2026, "https://patents.google.com/patent/US12516976B2/en"),
 ("Enhancing Field Operation Efficiency and Network Performance Using Fiber Sensing and Generative AI/LLM", "US 2025/0233654 A1", 2025, "https://patents.google.com/patent/US20250233654A1/en"),
 ("Synthetic Data for Fiber Sensing Tasks with Controllable Generation and Differentiable Inference", "US 2025/0148281 A1", 2025, "https://patents.google.com/patent/US20250148281A1/en"),
 ("Differentiable Rendering and Evolution Strategies for Landmark Detection and Matching under Uncertainty", "US 2025/0124716 A1", 2025, "https://patents.google.com/patent/US20250124716A1/en"),
 ("Vehicle Sensing and Classification Based on Vehicle-Infrastructure Interaction over Existing Telecom Cables", "US 2024/0249614 A1", 2024, "https://patents.google.com/patent/US20240249614A1/en"),
 ("Spatiotemporal and Spectral Classification of Acoustic Signals for Vehicle Event Detection over Deployed Fiber Networks", "US 2024/0241275 A1", 2024, "https://patents.google.com/patent/US20240241275A1/en"),
 ("Learning Ordinal Representations for Deep Reinforcement Learning Based Object Localization", "US 2022/0327814 A1", 2022, "https://patents.google.com/patent/US20220327814A1/en"),
 ("Distributed Intelligent SNAP Informatics", "US App. 17/556,928", 2022, None),
]

EXPERIENCE = [
 ("icons/NECsmall.png", "Researcher", "NEC Laboratories America · Optical Sensing & Solutions", "Princeton, NJ", "Feb 2023 – Present",
  "Machine learning for distributed fiber-optic sensing: neural compression, anomaly detection, generative models and LLM/VLM. Embodied AI for field sensing."),
 ("icons/NECsmall.png", "Research Intern", "NEC Laboratories America", "Princeton, NJ", "2020 · 2021–22 · 2022–23",
  'Three internships with <a href="https://shaobohan.net/">Dr. Shaobo Han</a>: vehicle run-off-road detection with fiber sensing, zero-shot domain adaptation, and anomaly detection.'),
 ("icons/amazon-logo.png", "Applied Scientist Intern", "Amazon Fashion Science", "Seattle, WA", "Summer 2021 · Summer 2022",
  "Video classification and compilation (2021). Popularity prediction for new arrivals in recommendation (2022)."),
 ("icons/rutgers-logo.jpeg", "Research &amp; Teaching Assistant", "Rutgers University, Computer Science", "Piscataway, NJ", "2018 – 2021",
  "American Sign Language recognition, model robustness and automatic data augmentation. TA for Compilers (CS415) and Principles of Programming Languages (CS314)."),
]

EDUCATION = [
 ("icons/rutgers-logo.jpeg", "Ph.D. in Computer Science", "Rutgers University", "2018 – 2023",
  'Advisor: Distinguished Prof. <a href="https://people.cs.rutgers.edu/~dnm/">Dimitris N. Metaxas</a>. Thesis: <i>Deep Learning with Limited Data</i>.'),
 ("icons/sjtu.png", "M.E. in Control Engineering", "Shanghai Jiao Tong University", "2015 – 2018",
  'Advisor: Prof. <a href="https://imr.sjtu.edu.cn/en/po_adj/571.html">Xu Zhao</a>. Thesis: <i>Subcategory-aware CNN for object detection and head pose estimation</i>.'),
 ("icons/uestc.png", "B.E. in Automation Engineering", "University of Electronic Science and Technology of China", "2011 – 2015", ""),
]

# ================================================================= render
def pills(links):
    return "".join(f'<a class="chip" href="{html.escape(u)}"{" target=_blank rel=noopener" if u.startswith("http") else ""}>{t}</a>' for t, u in links)

def selected_html():
    out = []
    for i, p in enumerate(SELECTED):
        if p.get("image"):
            media = f'<img src="{p["image"]}" alt="">'
        else:
            big, small = p["tile"]
            media = f'<div class="tile tile-{p["tone"]}"><span class="tile-big">{big}</span><span class="tile-small">{small}</span></div>'
        bib = f'<details class="bib"><summary class="chip">BibTeX</summary><pre>{html.escape(p["bib"])}</pre></details>' if p.get("bib") else ""
        out.append(f'''
      <article class="paper reveal">
        <div class="paper-media">{media}</div>
        <div class="paper-body">
          <span class="venue">{p["venue"]}</span>
          <h3><a href="{p["links"][0][1]}" target="_blank" rel="noopener">{html.escape(p["title"])}</a></h3>
          <p class="authors">{authors(p["authors"])}</p>
          <p class="venue-long">{p["venue_long"]}</p>
          <div class="chips">{pills(p["links"])}{bib}</div>
        </div>
      </article>''')
    return "".join(out)

def all_html():
    out, year = [], None
    for y, kind, t, a, v, u in ALL:
        if y != year:
            if year is not None: out.append("</ol></div>")
            out.append(f'<div class="year-group"><h4 class="year">{y}</h4><ol class="pub-list">')
            year = y
        out.append(f'<li data-kind="{kind}"><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>'
                   f'<span class="authors">{authors(a)}</span><span class="where">{html.escape(v)}<em class="kind">{kind}</em></span></li>')
    out.append("</ol></div>")
    return "".join(out)

def patents_html():
    rows = []
    for t, num, y, u in PATENTS:
        title = f'<a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>' if u else html.escape(t)
        rows.append(f'<li><span class="p-title">{title}</span><span class="p-num">{num}</span></li>')
    return "".join(rows)

def news_html():
    return "".join(f'<li><time>{d}</time><p>{t}</p></li>' for d, t in NEWS)

def themes_html():
    return "".join(f'''
      <div class="card reveal">
        <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>
        <h3>{h}</h3><p>{d}</p><span class="card-foot">{f}</span>
      </div>''' for k, h, d, f in THEMES)

def timeline(items, edu=False):
    out = []
    for it in items:
        if edu:
            logo, role, org, when, desc = it; place = ""
        else:
            logo, role, org, place, when, desc = it
        out.append(f'''
        <li class="reveal">
          <img class="logo" src="{logo}" alt="">
          <div>
            <div class="tl-head"><h3>{role}</h3><time>{when}</time></div>
            <p class="org">{org}{" · " + place if place else ""}</p>
            {f'<p class="desc">{desc}</p>' if desc else ""}
          </div>
        </li>''')
    return "".join(out)

tpl = open(sys.argv[1]).read()
page = (tpl.replace("{{NEWS}}", news_html()).replace("{{THEMES}}", themes_html())
        .replace("{{SELECTED}}", selected_html()).replace("{{ALL}}", all_html())
        .replace("{{PATENTS}}", patents_html()).replace("{{EXPERIENCE}}", timeline(EXPERIENCE))
        .replace("{{EDUCATION}}", timeline(EDUCATION, edu=True))
        .replace("{{NPUBS}}", str(len(ALL))).replace("{{NPAT}}", str(len(PATENTS)))
        .replace("{{SCHOLAR}}", SCHOLAR))
open(sys.argv[2], "w").write(page)
print("ok", len(page))
