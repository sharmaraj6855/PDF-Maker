#!/usr/bin/env python3
"""
Builds:
  1. 303105356_Viva_Pract_Interactive.html (Interactive, colorful web exam/study hub)
  2. 303105356_Viva_Pract_Colorful.pdf    (Colorful PDF with clickable links, TOC bookmarks,
                                            interactive checkboxes, and 60pt colorful diagonal watermark)
"""

import html
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    import pymupdf as fitz
except ImportError:
    import fitz

from src.utils.watermark import add_diagonal_watermark


PRACTICALS = [
    {
        "num": 1,
        "title": "Study Google Colab",
        "tag": "Cloud & Notebooks",
        "color": "#0284c7",
        "topics": [
            "Introduction to Google Colab",
            "Creating and running notebooks",
            "Using Python/C++ in Colab",
            "CPU and GPU runtime",
            "Executing parallel programs",
        ],
    },
    {
        "num": 2,
        "title": "Basic Linux Commands",
        "tag": "Linux Shell",
        "color": "#059669",
        "topics": [
            "<code>pwd</code>, <code>ls</code>, <code>cd</code>",
            "<code>mkdir</code>, <code>rmdir</code>",
            "<code>cp</code>, <code>mv</code>, <code>rm</code>",
            "<code>cat</code>, <code>head</code>, <code>tail</code>",
            "<code>grep</code>, <code>chmod</code>",
            "Basic file and directory operations",
        ],
    },
    {
        "num": 3,
        "title": "Concurrent Quick Sort using Divide and Conquer",
        "tag": "Pthreads",
        "color": "#7c3aed",
        "topics": [
            "Introduction to Divide and Conquer",
            "Quick Sort algorithm",
            "Concurrent execution",
            "Multithreading using <strong>Pthreads</strong>",
            "Performance comparison",
        ],
    },
    {
        "num": 4,
        "title": "MPI Functions",
        "tag": "Distributed Memory",
        "color": "#db2777",
        "topics": [
            "Introduction to <strong>MPI</strong> (Message Passing Interface)",
            "<code>MPI_Init()</code> &amp; <code>MPI_Finalize()</code>",
            "<code>MPI_Comm_size()</code> &amp; <code>MPI_Comm_rank()</code>",
            "<code>MPI_Send()</code> and <code>MPI_Recv()</code>",
            "Simple MPI program",
        ],
    },
    {
        "num": 5,
        "title": "Task Distribution using Gprof",
        "tag": "Profiling",
        "color": "#d97706",
        "topics": [
            "Introduction to profiling",
            "Function execution analysis",
            "Identifying time-consuming functions",
            "Using <strong>Gprof</strong>",
            "Performance analysis of C/C++ programs",
        ],
    },
    {
        "num": 6,
        "title": "CUDA Hello World",
        "tag": "GPU / CUDA",
        "color": "#16a34a",
        "topics": [
            "Introduction to <strong>GPU computing</strong>",
            "CUDA architecture",
            "Host and device",
            "Kernel function",
            "Threads and blocks",
            'Simple CUDA program to print <code>"Hello World!"</code>',
        ],
    },
    {
        "num": 7,
        "title": "CUDA Program for Addition of Two Numbers",
        "tag": "GPU / CUDA",
        "color": "#0d9488",
        "topics": [
            "CUDA programming basics",
            "Kernel execution",
            "Host-to-device communication",
            "Device-to-host communication",
            "Addition using CUDA",
        ],
    },
    {
        "num": 8,
        "title": "CUDA Program for Addition of Two Arrays",
        "tag": "GPU / CUDA",
        "color": "#2563eb",
        "topics": [
            "CUDA threads",
            "Array processing",
            "Parallel execution",
            "Memory transfer",
            "Vector/array addition using CUDA",
        ],
    },
    {
        "num": 9,
        "title": "NVIDIA Profiler",
        "tag": "GPU Profiling",
        "color": "#9333ea",
        "topics": [
            "Introduction to CUDA profiling",
            "Performance analysis",
            "Kernel execution time",
            "Memory transfer analysis",
            "Identifying performance bottlenecks",
        ],
    },
    {
        "num": 10,
        "title": "OpenMP and Pthreads",
        "tag": "Shared Memory",
        "color": "#e11d48",
        "topics": [
            "Introduction to <strong>OpenMP</strong>",
            "Parallel regions &amp; threads",
            "<code>#pragma omp parallel</code>",
            "Loop parallelization",
            "Introduction to <strong>Pthreads</strong>",
            "Thread creation and synchronization",
        ],
    },
]

PRACTICAL_QUESTIONS = {
    "basic": [
        ("Google Colab", 'Create a notebook in Google Colab and write a program to display <code>"Hello World"</code>.'),
        ("Linux", "Demonstrate basic Linux commands such as <code>pwd</code>, <code>ls</code>, <code>cd</code>, <code>mkdir</code>, <code>cp</code>, <code>mv</code>, and <code>rm</code>."),
        ("Linux", "Create a directory, create a file inside it, display its contents, and remove the file and directory."),
        ("C/C++", "Write a program to perform Quick Sort using the Divide and Conquer approach."),
        ("MPI", "Write a simple MPI program to display the process rank and total number of processes."),
        ("Gprof", "Write a C/C++ program containing two functions and analyze its execution using Gprof."),
        ("CUDA", 'Write a simple CUDA program to print <code>"Hello World"</code> from a GPU kernel.'),
        ("CUDA", "Write a CUDA program to add two numbers using a GPU kernel."),
        ("CUDA", "Write a CUDA program to add two arrays using parallel threads."),
        ("OpenMP / Pthreads", "Write a simple program using OpenMP to execute a loop in parallel."),
    ],
    "moderate": [
        ("Concurrent Quick Sort", "Implement Quick Sort using Pthreads, where the left and right partitions are processed concurrently."),
        ("MPI", "Write an MPI program where the root process sends data to other processes using <code>MPI_Send()</code> and <code>MPI_Recv()</code>."),
        ("MPI", "Write an MPI program to calculate the sum of elements of an array using multiple processes."),
        ("Gprof", "Write a program with multiple functions and use Gprof to identify which function consumes the maximum execution time."),
        ("CUDA", "Write a CUDA program to add two arrays using one GPU thread for each array element."),
        ("CUDA", "Modify an array-addition program to handle an array of <code>N</code> elements using appropriate grid and block dimensions."),
        ("CUDA", "Write a CUDA program to find the maximum element of an array using parallel processing."),
        ("OpenMP", "Write an OpenMP program to calculate the sum of an array using parallel execution."),
        ("Pthreads", "Create multiple threads using Pthreads and assign different portions of an array to each thread."),
        ("Performance Analysis", "Execute a sequential and parallel program and calculate execution time and speedup."),
    ],
    "tough": [
        ("Concurrent Quick Sort", "Implement concurrent Quick Sort using Pthreads and compare its execution time with sequential Quick Sort for a large array."),
        ("MPI", "Implement parallel matrix multiplication using MPI, distributing different rows among processes."),
        ("MPI", "Implement an MPI program to calculate the global sum of an array using <code>MPI_Reduce()</code>."),
        ("MPI", "Implement a program where processes exchange data using non-blocking communication such as <code>MPI_Isend()</code> and <code>MPI_Irecv()</code>."),
        ("CUDA", "Implement parallel matrix addition using CUDA with appropriate 2D grid and block configuration."),
        ("CUDA", "Implement matrix multiplication using CUDA and compare its execution time with the CPU version."),
        ("CUDA Optimization", "Analyze a CUDA program using the NVIDIA profiler and identify the kernel execution and memory-transfer bottlenecks."),
        ("OpenMP", "Implement parallel matrix multiplication using OpenMP and compare its performance with the sequential version."),
        ("Hybrid Programming", "Design a program that combines MPI and OpenMP to perform parallel computation using multiple processes and threads."),
        ("Performance Analysis", "Compare sequential, OpenMP, Pthreads, MPI, and CUDA implementations of a suitable problem and calculate speedup, efficiency, and scalability."),
    ],
}

VIVA_QUESTIONS = {
    "basic": [
        ("What is HPC?", "High Performance Computing uses parallel processing to solve computationally intensive problems faster."),
        ("What is parallel computing?", "It is the execution of multiple tasks simultaneously using multiple processing resources."),
        ("What is Google Colab?", "A cloud-based platform for writing and executing programs using Jupyter notebooks."),
        ("What is MPI?", "MPI stands for Message Passing Interface and is used for communication between processes."),
        ("What is CUDA?", "CUDA is NVIDIA's platform for parallel computing using GPUs."),
        ("What is a thread?", "A thread is a lightweight unit of execution within a process."),
        ("What is OpenMP?", "OpenMP is an API for shared-memory parallel programming."),
        ("What is Pthread?", "Pthreads are POSIX threads used to create and manage threads in C/C++."),
        ("What is a GPU?", "A Graphics Processing Unit is a processor designed for highly parallel computations."),
        ("What is speedup?", "Speedup = Sequential Execution Time / Parallel Execution Time."),
    ],
    "moderate": [
        ("What is the difference between a process and a thread?", "<strong>Process:</strong> Independent program execution with separate memory.<br><strong>Thread:</strong> Lightweight execution unit sharing process resources."),
        ("What is the difference between MPI and OpenMP?", "<strong>MPI</strong> is mainly used for communication between processes (distributed memory), while <strong>OpenMP</strong> is mainly used for parallelism within shared memory."),
        ("What is a CUDA kernel?", "A <strong>kernel</strong> is a function executed by multiple GPU threads in parallel."),
        ("What is the difference between CPU and GPU?", "<strong>CPU</strong> has fewer powerful cores designed for general-purpose tasks, while <strong>GPU</strong> has many cores designed for highly parallel computations."),
        ("What are <code>MPI_Comm_rank()</code> and <code>MPI_Comm_size()</code>?", "<code>MPI_Comm_rank()</code> gives the rank/ID of the current process.<br><code>MPI_Comm_size()</code> gives the total number of processes."),
        ("What are <code>MPI_Send()</code> and <code>MPI_Recv()</code>?", "They are MPI functions used for sending and receiving messages between processes."),
        ("What is Divide and Conquer?", "A problem is divided into smaller subproblems, each subproblem is solved, and the results are combined."),
        ("Why is Quick Sort suitable for parallelization?", "Because after partitioning, the left and right subarrays can be processed <strong>independently and concurrently</strong>."),
        ("What is Gprof?", "<strong>Gprof</strong> is a profiling tool used to analyze program execution and identify functions consuming significant execution time."),
        ("What is a CUDA thread block?", "A <strong>block</strong> is a group of CUDA threads that can cooperate and share resources such as shared memory."),
    ],
    "tough": [
        ("What is the difference between shared-memory and distributed-memory programming?", "<strong>Shared memory:</strong> Multiple threads/processors access a common memory space.<br><strong>Distributed memory:</strong> Each process has its own memory and communicates through messages."),
        ("Why doesn't increasing the number of threads always improve performance?", "Because of: <ul><li>Thread creation overhead</li><li>Synchronization overhead</li><li>Memory contention</li><li>Load imbalance</li><li>Limited hardware resources</li></ul>"),
        ("What is Amdahl's Law?", "Amdahl's Law explains the <strong>maximum possible speedup</strong> of a program when only part of the program can be parallelized."),
        ("What is load balancing?", "Load balancing means <strong>distributing computational work evenly among processors or threads</strong> so that resources remain efficiently utilized."),
        ("What is race condition?", "A race condition occurs when multiple threads access shared data simultaneously and the final result depends on the <strong>order of execution</strong>."),
        ("How can a race condition be prevented?", "Using synchronization mechanisms such as: <ul><li>Mutex &amp; Locks</li><li>Critical sections</li><li>Atomic operations</li><li>Barriers</li></ul>"),
        ("What is the difference between <code>MPI_Send()</code> and <code>MPI_Isend()</code>?", "<code>MPI_Send()</code> is a <strong>blocking</strong> communication operation, while <code>MPI_Isend()</code> starts a <strong>non-blocking</strong> communication, allowing the process to continue execution."),
        ("Why is CUDA faster for some applications?", "CUDA can execute thousands of threads simultaneously on GPU cores, making it highly effective for <strong>data-parallel and computationally intensive operations</strong>."),
        ("What is the difference between CUDA threads, blocks, and grids?", "<strong>Thread</strong> &rarr; smallest execution unit<br><strong>Block</strong> &rarr; group of threads<br><strong>Grid</strong> &rarr; collection of blocks<br>A CUDA kernel is launched over a grid of blocks."),
        ("Why can GPU memory transfer reduce CUDA performance?", "Data usually needs to be transferred between CPU host memory and GPU device memory. For small computations, this transfer overhead can become significant compared with the actual GPU computation."),
    ],
}

TOP_15_VIVA = [
    "MPI vs OpenMP",
    "MPI_Send() / MPI_Recv()",
    "MPI_Comm_rank() / MPI_Comm_size()",
    "CUDA kernel",
    "Thread, Block and Grid",
    "CPU vs GPU",
    "Pthreads",
    "Race condition",
    "Gprof",
    "Speedup and efficiency",
    "Amdahl's Law",
    "Concurrent Quick Sort",
    "OpenMP parallel directive",
    "CUDA memory transfer",
    "NVIDIA profiler",
]


def build_interactive_html(output_path: str):
    """Generates the standalone interactive, colorful HTML study & examiner hub."""
    practical_cards_html = []
    for p in PRACTICALS:
        bullets = "".join(f"<li>{t}</li>" for t in p["topics"])
        practical_cards_html.append(f"""
        <article class="card syllabus-card" data-category="syllabus" data-search="{html.escape(p['title'] + ' ' + p['tag'])}">
          <div class="card-top">
            <span class="badge" style="background:{p['color']}20; color:{p['color']}; border:1px solid {p['color']}45;">Practical {p['num']:02d}</span>
            <span class="chip">{html.escape(p['tag'])}</span>
          </div>
          <h3>{html.escape(p['title'])}</h3>
          <ul class="topic-list">{bullets}</ul>
        </article>""")

    pq_sections_html = []
    level_meta = {
        "basic": ("Basic Practical Questions", "emerald", "#10b981", "Foundational commands, setup &amp; introductory parallel programs"),
        "moderate": ("Moderate Practical Questions", "amber", "#f59e0b", "Multi-process MPI, CUDA grids, OpenMP &amp; Pthread workloads"),
        "tough": ("Tough Practical Questions", "rose", "#f43f5e", "Matrix operations, non-blocking MPI, hybrid programming &amp; profiling"),
    }
    for lvl, (title, cls, hex_c, desc) in level_meta.items():
        items = []
        for idx, (topic, q_html) in enumerate(PRACTICAL_QUESTIONS[lvl], 1):
            qid = f"pq-{lvl}-{idx}"
            items.append(f"""
            <div class="q-item checkable" data-id="{qid}" data-category="{lvl}" data-kind="practical" data-search="{html.escape(topic)}">
              <label class="chk-wrap" title="Mark as asked / completed">
                <input type="checkbox" class="track-cb" data-id="{qid}">
                <span class="chk-box"></span>
              </label>
              <div class="q-body">
                <div class="q-head">
                  <span class="q-num badge-{cls}">P-{lvl[:1].upper()}{idx:02d}</span>
                  <span class="q-topic">{html.escape(topic)}</span>
                </div>
                <div class="q-text">{q_html}</div>
              </div>
            </div>""")
        pq_sections_html.append(f"""
        <section class="group-section" data-category="{lvl}">
          <div class="section-banner banner-{cls}">
            <div>
              <h2>{title}</h2>
              <p>{desc}</p>
            </div>
            <span class="count-pill">10 Questions</span>
          </div>
          <div class="q-grid">{''.join(items)}</div>
        </section>""")

    vq_sections_html = []
    v_meta = {
        "basic": ("Basic Viva Questions &amp; Answers", "emerald", "Core definitions, terminology &amp; fundamental formulas"),
        "moderate": ("Moderate Viva Questions &amp; Answers", "amber", "Comparisons, API internals &amp; algorithmic reasoning"),
        "tough": ("Tough Viva Questions &amp; Answers", "rose", "Concurrency hazards, Amdahl's Law, non-blocking I/O &amp; bottlenecks"),
    }
    for lvl, (title, cls, desc) in v_meta.items():
        items = []
        for idx, (q_html, a_html) in enumerate(VIVA_QUESTIONS[lvl], 1):
            qid = f"vq-{lvl}-{idx}"
            items.append(f"""
            <div class="viva-card checkable" id="{qid}" data-id="{qid}" data-category="{lvl}" data-kind="viva">
              <div class="viva-header">
                <label class="chk-wrap" title="Mark as asked / revised">
                  <input type="checkbox" class="track-cb" data-id="{qid}">
                  <span class="chk-box"></span>
                </label>
                <span class="q-num badge-{cls}">V-{lvl[:1].upper()}{idx:02d}</span>
                <div class="viva-q">{q_html}</div>
                <button class="reveal-btn" type="button" onclick="toggleAnswer(this)">Hide Answer</button>
              </div>
              <div class="viva-a">
                <span class="ans-label">Expected Answer:</span>
                <div class="ans-body">{a_html}</div>
              </div>
            </div>""")
        vq_sections_html.append(f"""
        <section class="group-section" data-category="{lvl}">
          <div class="section-banner banner-{cls}">
            <div>
              <h2>{title}</h2>
              <p>{desc}</p>
            </div>
            <span class="count-pill">10 Q&amp;As</span>
          </div>
          <div class="viva-list">{''.join(items)}</div>
        </section>""")

    top15_html = []
    top_colors = ["#6366f1", "#ec4899", "#06b6d4", "#10b981", "#f59e0b"]
    for idx, topic in enumerate(TOP_15_VIVA, 1):
        c = top_colors[(idx - 1) % len(top_colors)]
        qid = f"top15-{idx}"
        top15_html.append(f"""
        <label class="top15-pill checkable" data-id="{qid}" data-category="top15" style="--pill-c:{c};">
          <input type="checkbox" class="track-cb" data-id="{qid}">
          <span class="top15-num">{idx:02d}</span>
          <span class="top15-txt">{html.escape(topic)}</span>
        </label>""")

    page_html = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>303105356 – HPC Lab Interactive Exam &amp; Viva Kit | P.P. Savani University</title>
  <style>
    :root {{
      --bg: #0b1020;
      --bg-soft: #131a31;
      --card: rgba(20, 28, 52, 0.88);
      --border: rgba(148, 163, 184, 0.18);
      --text: #f1f5f9;
      --muted: #94a3b8;
      --code-bg: rgba(56, 189, 248, 0.14);
      --code-fg: #7dd3fc;
      --shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
      --wm-color: rgba(99, 102, 241, 0.06);
    }}
    html[data-theme="light"] {{
      --bg: #f4f7fb;
      --bg-soft: #ffffff;
      --card: rgba(255, 255, 255, 0.92);
      --border: rgba(15, 23, 42, 0.10);
      --text: #0f172a;
      --muted: #475569;
      --code-bg: #e0f2fe;
      --code-fg: #0369a1;
      --shadow: 0 10px 28px rgba(15, 23, 42, 0.08);
      --wm-color: rgba(79, 70, 229, 0.07);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: 'Segoe UI', system-ui, -apple-system, Roboto, sans-serif;
      background:
        radial-gradient(circle at 10% 10%, rgba(99, 102, 241, 0.18), transparent 35%),
        radial-gradient(circle at 90% 15%, rgba(236, 72, 153, 0.15), transparent 38%),
        radial-gradient(circle at 50% 85%, rgba(6, 182, 212, 0.14), transparent 45%),
        var(--bg);
      color: var(--text);
      line-height: 1.55;
      min-height: 100vh;
    }}
    .watermark-layer {{
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
    }}
    .watermark-text {{
      transform: rotate(-45deg);
      font-size: 60pt;
      font-weight: 800;
      text-align: center;
      line-height: 1.25;
      color: var(--wm-color);
      user-select: none;
      white-space: nowrap;
    }}
    .container {{
      position: relative;
      z-index: 1;
      max-width: 1220px;
      margin: 0 auto;
      padding: 24px 20px 64px;
    }}
    .hero {{
      background: linear-gradient(135deg, #312e81 0%, #6d28d9 42%, #db2777 82%, #0891b2 100%);
      border-radius: 22px;
      padding: 32px 34px;
      color: #ffffff;
      box-shadow: 0 20px 48px rgba(79, 70, 229, 0.35);
      position: relative;
      overflow: hidden;
    }}
    .hero-top {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
      margin-bottom: 14px;
    }}
    .uni-pill {{
      background: rgba(255, 255, 255, 0.18);
      backdrop-filter: blur(8px);
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 0.4px;
    }}
    .theme-btn, .action-btn {{
      border: 1px solid rgba(255, 255, 255, 0.28);
      background: rgba(15, 23, 42, 0.32);
      color: #fff;
      padding: 8px 14px;
      border-radius: 10px;
      font-weight: 600;
      font-size: 13px;
      cursor: pointer;
      transition: transform 0.15s, background 0.15s;
    }}
    .theme-btn:hover, .action-btn:hover {{
      transform: translateY(-1px);
      background: rgba(15, 23, 42, 0.55);
    }}
    .hero h1 {{
      margin: 0 0 8px;
      font-size: clamp(24px, 3.2vw, 36px);
      font-weight: 800;
      letter-spacing: -0.5px;
    }}
    .hero-sub {{
      margin: 0 0 22px;
      color: rgba(255, 255, 255, 0.88);
      font-size: 15px;
    }}
    .stats-row {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
      gap: 12px;
    }}
    .stat-box {{
      background: rgba(255, 255, 255, 0.14);
      backdrop-filter: blur(10px);
      border: 1px solid rgba(255, 255, 255, 0.22);
      border-radius: 14px;
      padding: 12px 16px;
    }}
    .stat-num {{ font-size: 24px; font-weight: 800; line-height: 1.1; }}
    .stat-lbl {{ font-size: 12px; opacity: 0.9; margin-top: 2px; }}

    /* Sticky Control Toolbar */
    .toolbar {{
      position: sticky;
      top: 12px;
      z-index: 20;
      margin: 22px 0;
      background: var(--card);
      backdrop-filter: blur(14px);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 14px 18px;
      box-shadow: var(--shadow);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }}
    .toolbar-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
      justify-content: space-between;
    }}
    .search-box {{
      flex: 1 1 260px;
      display: flex;
      align-items: center;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 8px 12px;
      gap: 8px;
    }}
    .search-box input {{
      width: 100%;
      border: none;
      outline: none;
      background: transparent;
      color: var(--text);
      font-size: 14px;
    }}
    .filter-pills {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }}
    .pill-btn {{
      border: 1px solid var(--border);
      background: var(--bg-soft);
      color: var(--text);
      padding: 7px 14px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s;
    }}
    .pill-btn.active {{
      background: linear-gradient(135deg, #6366f1, #ec4899);
      color: #fff;
      border-color: transparent;
      box-shadow: 0 4px 14px rgba(99, 102, 241, 0.4);
    }}
    .ctrl-btns {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }}
    .ctrl-btn {{
      border: 1px solid var(--border);
      background: var(--bg-soft);
      color: var(--text);
      padding: 7px 12px;
      border-radius: 10px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
    }}
    .ctrl-btn.primary {{
      background: linear-gradient(135deg, #06b6d4, #3b82f6);
      color: #fff;
      border: none;
    }}
    .progress-wrap {{
      display: flex;
      align-items: center;
      gap: 12px;
      font-size: 13px;
      color: var(--muted);
    }}
    .progress-track {{
      flex: 1;
      height: 10px;
      background: var(--bg);
      border-radius: 999px;
      overflow: hidden;
      border: 1px solid var(--border);
    }}
    .progress-fill {{
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, #10b981, #06b6d4, #6366f1, #ec4899);
      transition: width 0.25s ease;
    }}

    .part-title {{
      margin: 34px 0 16px;
      font-size: 22px;
      font-weight: 800;
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .part-title span.dot {{
      width: 12px;
      height: 12px;
      border-radius: 4px;
      background: linear-gradient(135deg, #6366f1, #ec4899);
      display: inline-block;
    }}

    /* Syllabus Grid */
    .syllabus-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
      gap: 16px;
    }}
    .card {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 18px;
      box-shadow: var(--shadow);
      transition: transform 0.16s, border-color 0.16s;
    }}
    .card:hover {{
      transform: translateY(-2px);
      border-color: rgba(99, 102, 241, 0.55);
    }}
    .card-top {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 10px;
    }}
    .badge {{
      font-size: 12px;
      font-weight: 700;
      padding: 4px 10px;
      border-radius: 999px;
    }}
    .chip {{
      font-size: 11px;
      font-weight: 600;
      color: var(--muted);
      background: var(--bg);
      padding: 3px 9px;
      border-radius: 999px;
      border: 1px solid var(--border);
    }}
    .card h3 {{ margin: 0 0 10px; font-size: 16px; font-weight: 700; }}
    .topic-list {{
      margin: 0;
      padding-left: 18px;
      color: var(--muted);
      font-size: 13.5px;
    }}
    .topic-list li {{ margin-bottom: 4px; }}

    code {{
      background: var(--code-bg);
      color: var(--code-fg);
      padding: 1px 6px;
      border-radius: 5px;
      font-family: Consolas, 'Cascadia Code', monospace;
      font-size: 0.9em;
    }}

    /* Banners */
    .section-banner {{
      border-radius: 16px;
      padding: 16px 22px;
      margin: 24px 0 14px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
      color: #fff;
    }}
    .section-banner h2 {{ margin: 0; font-size: 19px; font-weight: 800; }}
    .section-banner p {{ margin: 2px 0 0; font-size: 13px; opacity: 0.9; }}
    .banner-emerald {{ background: linear-gradient(135deg, #059669, #0d9488); }}
    .banner-amber {{ background: linear-gradient(135deg, #d97706, #ea580c); }}
    .banner-rose {{ background: linear-gradient(135deg, #e11d48, #9333ea); }}
    .count-pill {{
      background: rgba(255, 255, 255, 0.22);
      padding: 5px 12px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 700;
    }}

    /* Questions */
    .q-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(460px, 1fr));
      gap: 12px;
    }}
    @media (max-width: 600px) {{ .q-grid {{ grid-template-columns: 1fr; }} }}
    .q-item {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 14px 16px;
      display: flex;
      gap: 12px;
      align-items: flex-start;
      box-shadow: var(--shadow);
    }}
    .q-item.done, .viva-card.done, .top15-pill.done {{
      opacity: 0.68;
      border-color: #10b981;
    }}
    .q-head {{ display: flex; align-items: center; gap: 8px; margin-bottom: 4px; }}
    .q-num {{
      font-size: 11px;
      font-weight: 800;
      padding: 3px 8px;
      border-radius: 6px;
      color: #fff;
    }}
    .badge-emerald {{ background: #10b981; }}
    .badge-amber {{ background: #f59e0b; }}
    .badge-rose {{ background: #f43f5e; }}
    .q-topic {{ font-size: 13px; font-weight: 700; color: var(--muted); }}
    .q-text {{ font-size: 14px; }}

    /* Checkboxes */
    .chk-wrap {{
      position: relative;
      display: inline-flex;
      align-items: center;
      cursor: pointer;
      margin-top: 2px;
    }}
    .chk-wrap input {{
      position: absolute;
      opacity: 0;
      width: 20px;
      height: 20px;
      cursor: pointer;
    }}
    .chk-box {{
      width: 20px;
      height: 20px;
      border-radius: 6px;
      border: 2px solid var(--muted);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      transition: all 0.15s;
    }}
    .chk-wrap input:checked + .chk-box {{
      background: #10b981;
      border-color: #10b981;
    }}
    .chk-wrap input:checked + .chk-box::after {{
      content: "✓";
      color: #fff;
      font-size: 13px;
      font-weight: 900;
    }}

    /* Viva Cards */
    .viva-list {{ display: flex; flex-direction: column; gap: 12px; }}
    .viva-card {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 15px 18px;
      box-shadow: var(--shadow);
      transition: border-color 0.2s, box-shadow 0.2s;
    }}
    .viva-card.flash {{
      border-color: #38bdf8;
      box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.35);
    }}
    .viva-header {{
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }}
    .viva-q {{ flex: 1; font-size: 15px; font-weight: 700; }}
    .reveal-btn {{
      background: rgba(99, 102, 241, 0.16);
      color: #818cf8;
      border: 1px solid rgba(99, 102, 241, 0.35);
      border-radius: 8px;
      padding: 5px 11px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }}
    html[data-theme="light"] .reveal-btn {{ color: #4f46e5; }}
    .viva-a {{
      margin-top: 10px;
      padding: 10px 14px;
      background: var(--bg);
      border-left: 4px solid #6366f1;
      border-radius: 8px;
      font-size: 14px;
    }}
    .viva-a.hidden {{ display: none; }}
    .ans-label {{
      font-size: 11px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      color: #38bdf8;
      display: block;
      margin-bottom: 3px;
    }}
    .ans-body ul {{ margin: 6px 0 0; padding-left: 20px; }}

    /* Top 15 */
    .top15-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
      gap: 10px;
    }}
    .top15-pill {{
      background: var(--card);
      border: 1px solid var(--border);
      border-left: 5px solid var(--pill-c);
      border-radius: 12px;
      padding: 11px 14px;
      display: flex;
      align-items: center;
      gap: 10px;
      cursor: pointer;
      font-weight: 600;
      font-size: 13.5px;
      box-shadow: var(--shadow);
    }}
    .top15-pill input {{ accent-color: var(--pill-c); width: 16px; height: 16px; }}
    .top15-num {{
      background: var(--pill-c);
      color: #fff;
      font-size: 11px;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 6px;
    }}
    .hidden-item {{ display: none !important; }}

    @media print {{
      .toolbar, .theme-btn, .reveal-btn {{ display: none !important; }}
      .viva-a.hidden {{ display: block !important; }}
    }}
  </style>
</head>
<body>
  <div class="watermark-layer" aria-hidden="true">
    <div class="watermark-text">School of Engineering,<br>P.P. Savani University</div>
  </div>

  <div class="container">
    <header class="hero">
      <div class="hero-top">
        <span class="uni-pill">School of Engineering &bull; P.P. Savani University</span>
        <div style="display:flex; gap:8px;">
          <button class="theme-btn" type="button" onclick="toggleTheme()">&#127763; Toggle Light/Dark</button>
          <button class="action-btn" type="button" onclick="window.print()">&#128424; Print</button>
        </div>
      </div>
      <h1>303105356 &ndash; High Performance Computing Laboratory</h1>
      <p class="hero-sub">Interactive External Practical &amp; Viva Examination Kit &bull; 1-Credit, 2-Hour Lab &bull; Syllabus, 30 Practicals, 30 Viva Q&amp;As &amp; Top 15 Topics</p>
      <div class="stats-row">
        <div class="stat-box"><div class="stat-num">10</div><div class="stat-lbl">Lab Manual Practicals</div></div>
        <div class="stat-box"><div class="stat-num">30</div><div class="stat-lbl">Practical Coding Tasks</div></div>
        <div class="stat-box"><div class="stat-num">30</div><div class="stat-lbl">Viva Q&amp;As with Answers</div></div>
        <div class="stat-box"><div class="stat-num">15</div><div class="stat-lbl">Priority Viva Topics</div></div>
      </div>
    </header>

    <div class="toolbar">
      <div class="toolbar-row">
        <div class="search-box">
          <span>&#128269;</span>
          <input id="searchInput" type="text" placeholder="Search MPI, CUDA, OpenMP, Gprof, Amdahl, race condition..." oninput="applyFilters()">
        </div>
        <div class="ctrl-btns">
          <button class="ctrl-btn primary" type="button" onclick="pickRandomViva()">&#127922; Random Viva</button>
          <button class="ctrl-btn" type="button" id="toggleAllAnsBtn" onclick="toggleAllAnswers()">&#128065; Quiz Mode (Hide Answers)</button>
          <button class="ctrl-btn" type="button" onclick="resetProgress()">&#8635; Reset Progress</button>
        </div>
      </div>
      <div class="toolbar-row">
        <div class="filter-pills">
          <button class="pill-btn active" type="button" onclick="setFilter('all', this)">All Sections</button>
          <button class="pill-btn" type="button" onclick="setFilter('syllabus', this)">Syllabus (1&ndash;10)</button>
          <button class="pill-btn" type="button" onclick="setFilter('basic', this)">Basic</button>
          <button class="pill-btn" type="button" onclick="setFilter('moderate', this)">Moderate</button>
          <button class="pill-btn" type="button" onclick="setFilter('tough', this)">Tough</button>
          <button class="pill-btn" type="button" onclick="setFilter('top15', this)">Top 15 Priority</button>
        </div>
        <div class="progress-wrap" style="min-width:220px;">
          <span id="progressText">0 / 75 Checked</span>
          <div class="progress-track"><div class="progress-fill" id="progressFill"></div></div>
        </div>
      </div>
    </div>

    <div id="syllabusBlock" class="part-block" data-section="syllabus">
      <div class="part-title"><span class="dot"></span> Lab Manual Syllabus (Practicals 1&ndash;10)</div>
      <div class="syllabus-grid">{''.join(practical_cards_html)}</div>
      <div class="card" style="margin-top:14px; border-left:5px solid #06b6d4;">
        <strong>Broader HPC Theory Alignment:</strong> MPI, synchronization, Pthreads, OpenMP, GPGPU/CUDA, and performance measures including speedup, efficiency, scalability, and Amdahl&rsquo;s Law.
      </div>
    </div>

    <div id="practicalBlock" class="part-block" data-section="practical">
      <div class="part-title"><span class="dot"></span> A. Practical Examination Questions (30 Questions)</div>
      {''.join(pq_sections_html)}
    </div>

    <div id="vivaBlock" class="part-block" data-section="viva">
      <div class="part-title"><span class="dot"></span> B. Viva Questions &amp; Expected Answers (30 Q&amp;As)</div>
      {''.join(vq_sections_html)}
    </div>

    <div id="top15Block" class="part-block" data-section="top15">
      <div class="part-title"><span class="dot"></span> &#11088; Top 15 Most Important Topics for External Viva</div>
      <div class="top15-grid">{''.join(top15_html)}</div>
    </div>
  </div>

  <script>
    const STORAGE_KEY = 'hpc_303105356_progress_v1';
    let activeFilter = 'all';
    let quizHidden = false;

    function toggleTheme() {{
      const root = document.documentElement;
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      localStorage.setItem('hpc_theme', next);
    }}

    function setFilter(cat, btn) {{
      activeFilter = cat;
      document.querySelectorAll('.pill-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      applyFilters();
    }}

    function applyFilters() {{
      const q = document.getElementById('searchInput').value.trim().toLowerCase();

      // Syllabus
      const sylBlock = document.getElementById('syllabusBlock');
      let sylVis = 0;
      sylBlock.querySelectorAll('.syllabus-card').forEach(el => {{
        const matchCat = activeFilter === 'all' || activeFilter === 'syllabus';
        const matchText = !q || el.innerText.toLowerCase().includes(q);
        el.classList.toggle('hidden-item', !(matchCat && matchText));
        if (matchCat && matchText) sylVis++;
      }});
      sylBlock.classList.toggle('hidden-item', sylVis === 0);

      // Practical & Viva sections
      document.querySelectorAll('.group-section').forEach(sec => {{
        const cat = sec.getAttribute('data-category');
        const catOk = activeFilter === 'all' || activeFilter === cat;
        let visCount = 0;
        sec.querySelectorAll('.q-item, .viva-card').forEach(item => {{
          const txtOk = !q || item.innerText.toLowerCase().includes(q);
          const show = catOk && txtOk;
          item.classList.toggle('hidden-item', !show);
          if (show) visCount++;
        }});
        sec.classList.toggle('hidden-item', visCount === 0);
      }});

      document.getElementById('practicalBlock').classList.toggle(
        'hidden-item',
        document.querySelectorAll('#practicalBlock .group-section:not(.hidden-item)').length === 0
      );
      document.getElementById('vivaBlock').classList.toggle(
        'hidden-item',
        document.querySelectorAll('#vivaBlock .group-section:not(.hidden-item)').length === 0
      );

      // Top 15
      const topBlock = document.getElementById('top15Block');
      let topVis = 0;
      topBlock.querySelectorAll('.top15-pill').forEach(el => {{
        const catOk = activeFilter === 'all' || activeFilter === 'top15';
        const txtOk = !q || el.innerText.toLowerCase().includes(q);
        el.classList.toggle('hidden-item', !(catOk && txtOk));
        if (catOk && txtOk) topVis++;
      }});
      topBlock.classList.toggle('hidden-item', topVis === 0);
    }}

    function toggleAnswer(btn) {{
      const card = btn.closest('.viva-card');
      const ans = card.querySelector('.viva-a');
      const isHidden = ans.classList.toggle('hidden');
      btn.textContent = isHidden ? 'Show Answer' : 'Hide Answer';
    }}

    function toggleAllAnswers() {{
      quizHidden = !quizHidden;
      const btn = document.getElementById('toggleAllAnsBtn');
      btn.innerHTML = quizHidden ? '&#128065; Show All Answers' : '&#128065; Quiz Mode (Hide Answers)';
      document.querySelectorAll('.viva-card').forEach(card => {{
        const ans = card.querySelector('.viva-a');
        const rbtn = card.querySelector('.reveal-btn');
        ans.classList.toggle('hidden', quizHidden);
        rbtn.textContent = quizHidden ? 'Show Answer' : 'Hide Answer';
      }});
    }}

    function pickRandomViva() {{
      const visibleCards = Array.from(document.querySelectorAll('.viva-card:not(.hidden-item)'));
      if (!visibleCards.length) return;
      const pick = visibleCards[Math.floor(Math.random() * visibleCards.length)];
      document.querySelectorAll('.viva-card.flash').forEach(c => c.classList.remove('flash'));
      pick.classList.add('flash');
      pick.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
    }}

    function updateProgress() {{
      const cbs = document.querySelectorAll('.track-cb');
      const state = {{}};
      let done = 0;
      cbs.forEach(cb => {{
        const id = cb.getAttribute('data-id');
        state[id] = cb.checked;
        if (cb.checked) done++;
        cb.closest('.checkable').classList.toggle('done', cb.checked);
      }});
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
      const pct = Math.round((done / cbs.length) * 100);
      document.getElementById('progressText').textContent = `${{done}} / ${{cbs.length}} Checked (${{pct}}%)`;
      document.getElementById('progressFill').style.width = `${{pct}}%`;
    }}

    function resetProgress() {{
      localStorage.removeItem(STORAGE_KEY);
      document.querySelectorAll('.track-cb').forEach(cb => cb.checked = false);
      updateProgress();
    }}

    (function init() {{
      const savedTheme = localStorage.getItem('hpc_theme');
      if (savedTheme) document.documentElement.setAttribute('data-theme', savedTheme);
      try {{
        const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{{}}');
        document.querySelectorAll('.track-cb').forEach(cb => {{
          const id = cb.getAttribute('data-id');
          if (saved[id]) cb.checked = true;
          cb.addEventListener('change', updateProgress);
        }});
      }} catch (e) {{}}
      updateProgress();
    }})();
  </script>
</body>
</html>
"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(page_html)
    return output_path


def build_print_html(output_path: str):
    """Generates vibrant, colorful HTML with internal anchor links for PDF rendering."""
    syl_cards = []
    for p in PRACTICALS:
        bullets = "".join(f"<li>{t}</li>" for t in p["topics"])
        syl_cards.append(f"""
        <div class="syl-card" style="border-top: 4px solid {p['color']};">
          <div class="syl-head">
            <span class="syl-badge" style="background:{p['color']};">Practical {p['num']:02d}</span>
            <span class="syl-tag" style="color:{p['color']};">{html.escape(p['tag'])}</span>
          </div>
          <h4>{html.escape(p['title'])}</h4>
          <ul>{bullets}</ul>
        </div>""")

    pq_blocks = []
    pq_styles = {
        "basic": ("10 Basic Practical Questions", "basic-grad", "#059669", "P-B"),
        "moderate": ("10 Moderate Practical Questions", "mod-grad", "#d97706", "P-M"),
        "tough": ("10 Tough Practical Questions", "tough-grad", "#e11d48", "P-T"),
    }
    for lvl, (heading, grad_cls, accent, prefix) in pq_styles.items():
        rows = []
        for idx, (topic, q_html) in enumerate(PRACTICAL_QUESTIONS[lvl], 1):
            rows.append(f"""
            <div class="q-card" style="border-left: 4px solid {accent};">
              <div class="cb-slot"></div>
              <div class="q-content">
                <div class="q-meta">
                  <span class="q-badge" style="background:{accent};">{prefix}{idx:02d}</span>
                  <span class="q-topic" style="color:{accent};">{html.escape(topic)}</span>
                </div>
                <div class="q-text">{q_html}</div>
              </div>
            </div>""")
        pq_blocks.append(f"""
        <div class="section-block" id="practical-{lvl}">
          <div class="sec-bar {grad_cls}">
            <span>{heading}</span>
            <a class="back-toc" href="#toc">&#8593; Contents</a>
          </div>
          <div class="q-two-col">{''.join(rows)}</div>
        </div>""")

    vq_blocks = []
    vq_styles = {
        "basic": ("10 Basic Viva Questions &amp; Expected Answers", "basic-grad", "#059669", "V-B"),
        "moderate": ("10 Moderate Viva Questions &amp; Expected Answers", "mod-grad", "#d97706", "V-M"),
        "tough": ("10 Tough Viva Questions &amp; Expected Answers", "tough-grad", "#e11d48", "V-T"),
    }
    for lvl, (heading, grad_cls, accent, prefix) in vq_styles.items():
        rows = []
        for idx, (q_html, a_html) in enumerate(VIVA_QUESTIONS[lvl], 1):
            rows.append(f"""
            <div class="viva-card" style="border-left: 4px solid {accent};">
              <div class="viva-top">
                <div class="cb-slot"></div>
                <span class="q-badge" style="background:{accent};">{prefix}{idx:02d}</span>
                <div class="viva-q">{q_html}</div>
              </div>
              <div class="viva-a">
                <strong style="color:{accent};">Answer:</strong> {a_html}
              </div>
            </div>""")
        vq_blocks.append(f"""
        <div class="section-block" id="viva-{lvl}">
          <div class="sec-bar {grad_cls}">
            <span>{heading}</span>
            <a class="back-toc" href="#toc">&#8593; Contents</a>
          </div>
          {''.join(rows)}
        </div>""")

    top15_items = []
    palette = ["#4f46e5", "#db2777", "#0891b2", "#059669", "#d97706"]
    for idx, topic in enumerate(TOP_15_VIVA, 1):
        c = palette[(idx - 1) % len(palette)]
        top15_items.append(f"""
        <div class="top-item" style="border-left: 4px solid {c};">
          <div class="cb-slot"></div>
          <span class="top-idx" style="background:{c};">T{idx:02d}</span>
          <span class="top-txt">{html.escape(topic)}</span>
        </div>""")

    doc_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>303105356 – HPC Lab Colorful &amp; Interactive Guide</title>
  <style>
    @page {{
      size: A4 portrait;
      margin: 14mm 13mm 16mm 13mm;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
      color: #0f172a;
      font-size: 9.4pt;
      line-height: 1.42;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    .hero-banner {{
      background: linear-gradient(135deg, #1e1b4b 0%, #4338ca 40%, #9333ea 72%, #ec4899 100%);
      color: #ffffff;
      border-radius: 14px;
      padding: 18px 22px;
      margin-bottom: 14px;
    }}
    .hero-tag {{
      display: inline-block;
      background: rgba(255,255,255,0.20);
      padding: 3px 10px;
      border-radius: 999px;
      font-size: 8.5pt;
      font-weight: 700;
      letter-spacing: 0.4px;
      margin-bottom: 6px;
    }}
    .hero-banner h1 {{
      margin: 0 0 4px;
      font-size: 18pt;
      font-weight: 800;
    }}
    .hero-banner p {{
      margin: 0 0 12px;
      font-size: 9.2pt;
      color: #e0e7ff;
    }}
    .stats-strip {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 8px;
    }}
    .stat-pill {{
      background: rgba(255,255,255,0.16);
      border: 1px solid rgba(255,255,255,0.25);
      border-radius: 8px;
      padding: 6px 10px;
      text-align: center;
    }}
    .stat-pill b {{ display: block; font-size: 13pt; }}
    .stat-pill span {{ font-size: 7.5pt; color: #e0e7ff; }}

    /* Interactive TOC Hub */
    .toc-box {{
      background: linear-gradient(135deg, #f8fafc, #eef2ff);
      border: 1.5px solid #c7d2fe;
      border-radius: 12px;
      padding: 12px 14px;
      margin-bottom: 14px;
    }}
    .toc-title {{
      font-size: 10.5pt;
      font-weight: 800;
      color: #312e81;
      margin: 0 0 8px;
    }}
    .toc-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 7px;
    }}
    .toc-link {{
      display: block;
      text-decoration: none;
      color: #ffffff;
      font-size: 8.2pt;
      font-weight: 700;
      padding: 7px 9px;
      border-radius: 8px;
      text-align: center;
    }}
    .c-indigo {{ background: linear-gradient(135deg, #4f46e5, #06b6d4); }}
    .c-emerald {{ background: linear-gradient(135deg, #059669, #10b981); }}
    .c-amber {{ background: linear-gradient(135deg, #d97706, #f59e0b); }}
    .c-rose {{ background: linear-gradient(135deg, #e11d48, #9333ea); }}
    .c-gold {{ background: linear-gradient(135deg, #7c3aed, #ec4899); }}

    .part-banner {{
      background: linear-gradient(90deg, #0f172a, #1e3a8a, #0284c7);
      color: #fff;
      padding: 8px 14px;
      border-radius: 10px;
      font-size: 11.5pt;
      font-weight: 800;
      margin: 14px 0 10px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      break-after: avoid;
      page-break-after: avoid;
    }}
    .back-toc {{
      color: #ffffff;
      text-decoration: none;
      font-size: 8pt;
      background: rgba(255,255,255,0.22);
      padding: 3px 9px;
      border-radius: 999px;
    }}

    /* Syllabus Cards */
    .syl-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }}
    .syl-card {{
      background: rgba(255, 255, 255, 0.72);
      border: 1px solid #e2e8f0;
      border-radius: 9px;
      padding: 9px 11px;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .syl-head {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 4px;
    }}
    .syl-badge {{
      color: #fff;
      font-size: 7.5pt;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 999px;
    }}
    .syl-tag {{ font-size: 7.5pt; font-weight: 700; }}
    .syl-card h4 {{ margin: 0 0 4px; font-size: 9.5pt; color: #0f172a; }}
    .syl-card ul {{ margin: 0; padding-left: 15px; font-size: 8.3pt; color: #334155; }}
    .syl-card li {{ margin-bottom: 1.5px; }}

    .note-box {{
      margin-top: 8px;
      background: #ecfeff;
      border: 1px solid #a5f3fc;
      border-left: 4px solid #0891b2;
      border-radius: 8px;
      padding: 7px 11px;
      font-size: 8.6pt;
      break-inside: avoid;
    }}

    .page-break {{
      page-break-before: always;
      break-before: page;
    }}

    .sec-bar {{
      color: #fff;
      padding: 7px 13px;
      border-radius: 9px;
      font-size: 10.5pt;
      font-weight: 800;
      margin: 12px 0 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      break-after: avoid;
      page-break-after: avoid;
    }}
    .basic-grad {{ background: linear-gradient(90deg, #059669, #0d9488); }}
    .mod-grad {{ background: linear-gradient(90deg, #d97706, #ea580c); }}
    .tough-grad {{ background: linear-gradient(90deg, #e11d48, #9333ea); }}

    .q-two-col {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 7px;
    }}
    .q-card {{
      background: rgba(255,255,255,0.72);
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 7px 9px;
      display: flex;
      gap: 7px;
      align-items: flex-start;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .cb-slot {{
      width: 14px;
      min-width: 14px;
      height: 14px;
      margin-top: 2px;
      font-size: 4pt;
      color: rgba(255, 255, 255, 0.01);
      overflow: hidden;
    }}
    .q-meta {{ display: flex; align-items: center; gap: 6px; margin-bottom: 2px; }}
    .q-badge {{
      color: #fff;
      font-size: 7.2pt;
      font-weight: 800;
      padding: 1.5px 6px;
      border-radius: 5px;
    }}
    .q-topic {{ font-size: 8.2pt; font-weight: 700; }}
    .q-text {{ font-size: 8.4pt; color: #1e293b; }}

    code {{
      background: #e0f2fe;
      color: #0369a1;
      padding: 0.5px 4px;
      border-radius: 4px;
      font-family: Consolas, monospace;
      font-size: 8.2pt;
    }}

    .viva-card {{
      background: rgba(255,255,255,0.72);
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 7px 10px;
      margin-bottom: 6px;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .viva-top {{
      display: flex;
      align-items: flex-start;
      gap: 7px;
      margin-bottom: 3px;
    }}
    .viva-q {{ font-weight: 700; font-size: 9pt; color: #0f172a; flex: 1; }}
    .viva-a {{
      margin-left: 21px;
      font-size: 8.5pt;
      color: #334155;
      background: rgba(248, 250, 252, 0.78);
      padding: 4px 8px;
      border-radius: 6px;
    }}
    .viva-a ul {{ margin: 3px 0 0; padding-left: 16px; }}

    .top-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 7px;
    }}
    .top-item {{
      background: rgba(255,255,255,0.72);
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 6px 8px;
      display: flex;
      align-items: center;
      gap: 6px;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .top-idx {{
      color: #fff;
      font-size: 7.5pt;
      font-weight: 800;
      padding: 2px 6px;
      border-radius: 5px;
    }}
    .top-txt {{ font-size: 8.3pt; font-weight: 600; color: #0f172a; }}
  </style>
</head>
<body>

  <div class="hero-banner" id="toc">
    <div class="hero-tag">School of Engineering &bull; P.P. Savani University</div>
    <h1>303105356 &ndash; High Performance Computing Laboratory</h1>
    <p>Colorful &amp; Interactive External Practical &amp; Viva Examination Kit (1-Credit, 2-Hour Lab)</p>
    <div class="stats-strip">
      <div class="stat-pill"><b>10</b><span>Lab Practicals</span></div>
      <div class="stat-pill"><b>30</b><span>Practical Questions</span></div>
      <div class="stat-pill"><b>30</b><span>Viva Q&amp;As</span></div>
      <div class="stat-pill"><b>15</b><span>Priority Viva Topics</span></div>
    </div>
  </div>

  <div class="toc-box">
    <div class="toc-title">&#128279; Interactive Quick-Jump Navigation (Click any section below &amp; tick checkboxes across pages)</div>
    <div class="toc-grid">
      <a class="toc-link c-indigo" href="#syllabus">1. Syllabus (1&ndash;10)</a>
      <a class="toc-link c-emerald" href="#practical-basic">2. Basic Practicals</a>
      <a class="toc-link c-amber" href="#practical-moderate">3. Moderate Practicals</a>
      <a class="toc-link c-rose" href="#practical-tough">4. Tough Practicals</a>
      <a class="toc-link c-emerald" href="#viva-basic">5. Basic Viva Q&amp;A</a>
      <a class="toc-link c-amber" href="#viva-moderate">6. Moderate Viva Q&amp;A</a>
      <a class="toc-link c-rose" href="#viva-tough">7. Tough Viva Q&amp;A</a>
      <a class="toc-link c-gold" href="#top-15">8. Top 15 Viva Topics</a>
    </div>
  </div>

  <div class="part-banner" id="syllabus">
    <span>Lab Manual Syllabus (Practicals 1&ndash;10)</span>
    <a class="back-toc" href="#toc">&#8593; Contents</a>
  </div>
  <div class="syl-grid">{''.join(syl_cards)}</div>
  <div class="note-box">
    <strong>Broader HPC Theory Alignment:</strong> MPI, synchronization, Pthreads, OpenMP, GPGPU/CUDA, and performance measures such as speedup, efficiency, scalability, and Amdahl&rsquo;s Law.
  </div>

  <div class="page-break"></div>
  <div class="part-banner">
    <span>A. Practical Examination Questions (Basic, Moderate &amp; Tough)</span>
    <a class="back-toc" href="#toc">&#8593; Contents</a>
  </div>
  {''.join(pq_blocks)}

  <div class="page-break"></div>
  <div class="part-banner">
    <span>B. Viva Questions &amp; Expected Answers</span>
    <a class="back-toc" href="#toc">&#8593; Contents</a>
  </div>
  {''.join(vq_blocks)}

  <div class="section-block" id="top-15">
    <div class="part-banner" style="background:linear-gradient(90deg, #6d28d9, #db2777, #f59e0b);">
      <span>&#11088; Top 15 Most Important Questions for External Viva</span>
      <a class="back-toc" href="#toc">&#8593; Contents</a>
    </div>
    <div class="top-grid">{''.join(top15_items)}</div>
  </div>

</body>
</html>
"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(doc_html)
    return output_path


def find_chrome_headless() -> str:
    candidates = [
        r"C:\Users\HP\.cache\puppeteer\chrome-headless-shell\win64-156.0.8078.47\chrome-headless-shell-win64\chrome-headless-shell.exe",
        r"C:\Users\HP\.cache\puppeteer\chrome\win64-156.0.8078.47\chrome-win64\chrome.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    raise FileNotFoundError("No Chrome/Edge headless binary found.")


def enhance_pdf(raw_pdf: str, final_pdf: str):
    """Adds interactive PDF checkboxes, colorful diagonal 60pt watermark, TOC bookmarks, and footers."""
    temp_wm_pdf = raw_pdf.replace(".pdf", "_wm.pdf")
    add_diagonal_watermark(
        raw_pdf,
        temp_wm_pdf,
        text="School of Engineering, P.P. Savani University",
        fontsize=60.0,
        angle=45.0,
        opacity=0.16,
        colorful=True,
    )

    doc = fitz.open(temp_wm_pdf)
    total_pages = len(doc)

    # 1. Place real interactive PDF Checkbox Widgets to the left of each unique badge!
    top15_page = None
    top15_y = 0.0
    for pno, page in enumerate(doc):
        top_hits = page.search_for("Top 15 Most Important")
        if top_hits:
            top15_page = pno
            top15_y = top_hits[0].y1
            break

    badge_ids = []
    for prefix in ("P-B", "P-M", "P-T", "V-B", "V-M", "V-T"):
        for i in range(1, 11):
            badge_ids.append(f"{prefix}{i:02d}")
    for i in range(1, 16):
        badge_ids.append(f"T{i:02d}")

    checkbox_count = 0
    for pno, page in enumerate(doc):
        for bid in badge_ids:
            if bid.startswith("T") and (pno != top15_page):
                continue
            hits = page.search_for(bid)
            if bid.startswith("T"):
                hits = [h for h in hits if h.y0 > top15_y]
            if not hits:
                continue
            r = hits[0]
            # Place a crisp 11x11 interactive checkbox widget inside the .cb-slot to the left of the badge
            x0 = max(25.0, r.x0 - 20.0)
            y0 = (r.y0 + r.y1) / 2.0 - 5.5
            box = fitz.Rect(x0, y0, x0 + 11.0, y0 + 11.0)
            widget = fitz.Widget()
            widget.field_type = fitz.PDF_WIDGET_TYPE_CHECKBOX
            widget.field_name = f"CHK_{bid}"
            widget.rect = box
            widget.border_color = (0.31, 0.27, 0.90)
            widget.fill_color = (0.96, 0.97, 1.0)
            widget.text_color = (0.06, 0.59, 0.41)
            widget.border_width = 1.2
            widget.field_value = False
            page.add_widget(widget)
            checkbox_count += 1

    # 2. Add colorful footer + page numbering on every page
    for idx, page in enumerate(doc):
        rect = page.rect
        y = rect.height - 18
        page.insert_text(
            fitz.Point(37, y),
            "School of Engineering, P.P. Savani University  |  303105356 - High Performance Computing Lab",
            fontname="helv",
            fontsize=8.2,
            color=(0.31, 0.27, 0.90),
        )
        page_label = f"Page {idx + 1} of {total_pages}"
        lbl_w = fitz.get_text_length(page_label, fontname="hebo", fontsize=8.5)
        page.insert_text(
            fitz.Point(rect.width - 37 - lbl_w, y),
            page_label,
            fontname="hebo",
            fontsize=8.5,
            color=(0.86, 0.15, 0.47),
        )

    # 3. Build interactive PDF Sidebar Bookmarks (TOC) by locating headings
    toc_targets = [
        (1, "303105356 - HPC Lab Interactive Kit", "303105356"),
        (1, "Lab Manual Syllabus (Practicals 1-10)", "Lab Manual Syllabus"),
        (1, "A. Practical Examination Questions", "A. Practical Examination Questions"),
        (2, "10 Basic Practical Questions", "10 Basic Practical Questions"),
        (2, "10 Moderate Practical Questions", "10 Moderate Practical Questions"),
        (2, "10 Tough Practical Questions", "10 Tough Practical Questions"),
        (1, "B. Viva Questions & Expected Answers", "B. Viva Questions"),
        (2, "10 Basic Viva Questions", "10 Basic Viva Questions"),
        (2, "10 Moderate Viva Questions", "10 Moderate Viva Questions"),
        (2, "10 Tough Viva Questions", "10 Tough Viva Questions"),
        (1, "Top 15 Priority Viva Topics", "Top 15 Most Important"),
    ]
    toc_entries = []
    for lvl, title, needle in toc_targets:
        found_page = 1
        for pno, page in enumerate(doc, 1):
            if page.search_for(needle):
                found_page = pno
                break
        toc_entries.append([lvl, title, found_page])

    doc.set_toc(toc_entries)
    doc.save(final_pdf, garbage=4, deflate=True)
    doc.close()

    if os.path.exists(temp_wm_pdf):
        os.remove(temp_wm_pdf)

    print(f"Interactive PDF saved: {final_pdf}")
    print(f"Total pages: {total_pages} | Interactive checkboxes added: {checkbox_count} | TOC bookmarks: {len(toc_entries)}")


def main():
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    temp_dir = os.path.join(project_root, 'temp')
    os.makedirs(temp_dir, exist_ok=True)

    interactive_html = os.path.join(project_root, "303105356_Viva_Pract_Interactive.html")
    print_html = os.path.join(temp_dir, "viva_print.html")
    raw_pdf = os.path.join(temp_dir, "viva_raw.pdf")
    final_pdf = os.path.join(project_root, "303105356_Viva_Pract_Colorful.pdf")

    build_interactive_html(interactive_html)
    print(f"Interactive HTML saved: {interactive_html}")

    build_print_html(print_html)
    chrome_bin = find_chrome_headless()
    file_url = "file:///" + print_html.replace("\\", "/").lstrip("/")

    subprocess.run(
        [
            chrome_bin,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={raw_pdf}",
            file_url,
        ],
        check=True,
    )

    enhance_pdf(raw_pdf, final_pdf)


if __name__ == "__main__":
    main()
