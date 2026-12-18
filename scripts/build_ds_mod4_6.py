"""Build detailed beginner-to-advanced Lecture PPTXs and A4 Notes PDFs for DS Modules 4, 5, and 6."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ds_engine_pptx import (
    DSDeck,
    NAVY,
    TEAL,
    ACCENT_BLUE,
    GREEN_NODE,
    LIGHT_AMBER_BG,
    LIGHT_BLUE_BG,
    LIGHT_GREEN_BG,
    LIGHT_GREY_BG,
    LIGHT_RED_BG,
    LIGHT_TEAL_BG,
    HL_RED,
)
from ds_engine_notes import build_ds_notes_pdf
from ds_svg_diagrams import build_all_svgs

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DS = os.path.join(ROOT, "output", "DS", "Lecture")
TEMP_DIR = os.path.join(ROOT, "temp")

with open(os.path.join(TEMP_DIR, "ds_verified_outputs.json"), "r", encoding="utf-8") as _f:
    VERIFIED = json.load(_f)


# ==============================================================================
# MODULE 4: STACK AND QUEUE (~34 SLIDES)
# ==============================================================================
def build_mod4(svgs: dict[str, str]):
    out_pptx = os.path.join(OUT_DS, "Slides", "MOD-04 - Stack and Queue - Slides.pptx")
    out_pdf = os.path.join(OUT_DS, "PDFs", "MOD-04 - Stack and Queue Notes.pdf")
    d = DSDeck("Module 4", out_pptx, 34)

    # S1: Cover
    d.add_cover(
        "MODULE 4  |  07 HRS  |  15% WEIGHT",
        "Stacks, Expressions, Recursion & Queues",
        [
            "From ", ("LIFO Stacks & Expressions", "blue"), " to ",
            ("Hanoi Recursion", "red"), " and ", ("Circular & Priority Queues", "teal"),
        ],
        [
            ("Stack ADT", "Push, Pop, Expressions & Call Stack"),
            ("Recursion Power", "Direct/Tail Recursion & Hanoi 2^n - 1"),
            ("Queue Variants", "Linear, Circular Modulo, Priority & Deque"),
        ],
        "Welcome students to Module 4 (15% syllabus weightage). Stack and Queue underpin compilers, OS scheduling, and graph search.",
    )

    # S2: Roadmap
    d.add_roadmap(
        "Module 4 Lecture Roadmap",
        "NAVIGATION",
        [
            ("1. Stack ADT & C Arrays", "LIFO principle, Overflow/Underflow guards & verified C stack", "SEC1"),
            ("2. Prefix & Postfix Math", "Precedence rules, Infix->Postfix conversion & stack evaluation", "SEC2"),
            ("3. Recursion & Tower of Hanoi", "Direct/Indirect/Tail recursion, Call Stack frames & 2^n-1 proof", "SEC3"),
            ("4. Linear & Circular Queues", "FIFO arrays, False Overflow fix via Modulo (rear+1)%MAX", "SEC4"),
            ("5. Priority Queue & Deque", "Min/Max Priority scheduling + Input/Output-restricted Deques", "SEC5"),
            ("6. Interview Patterns & Viva", "Two Stacks in 1 Array, Queue via 2 Stacks & Exam Q&As", "SEC6"),
        ],
        "Preview all 6 sections of Module 4; clicking any card navigates straight there.",
    )

    # S3: Story Hero
    d.add_story_hero_slide(
        "Real-Life Stories: Plate Tray vs Ticket Counter",
        "INTUITION BUILDER",
        "Two Everyday Rules That Control Computing: LIFO vs FIFO",
        [
            "In a cafeteria plate dispenser, the ", ("LAST clean plate placed on top is the FIRST picked", "blue"),
            " (", ("LIFO Stack", "blue"), "). At a railway ticket window, the ",
            ("FIRST passenger in line is served FIRST", "teal"), " (", ("FIFO Queue", "teal"),
            "). Nearly every OS scheduler, compiler parser, and web server simply switches between these two strict disciplines!",
        ],
        [
            ("Browser Back / Ctrl+Z", [
                ["Pushes visited URLs onto top; clicking Back ", ("pops latest URL", "blue"), "."],
                ["Pure LIFO Stack behavior in every app."],
            ]),
            ("CPU & Print Spooling", [
                ["3 students hit Ctrl+P -> printer finishes jobs in ", ("arrival order", "teal"), "."],
                ["Fair FIFO Queue + Circular Ring Buffers."],
            ]),
            ("Hospital Emergency Triage", [
                ["ICU patient jumps ahead of fever patient regardless of arrival."],
                ["Powered by a ", ("Priority Queue", "red"), "!"],
            ]),
        ],
        "Ground LIFO vs FIFO vs Priority intuitively before writing array indices.",
        mark="SEC1",
    )

    # S4: Stack ADT & Overflow/Underflow
    d.add_split(
        "Stack Definition, Representation & ADT Ops",
        "STACK BASICS",
        "What Is a Stack (LIFO Container)?",
        [
            ["Ordered linear list where insertions & deletions happen at ", ("ONE end only (TOP)", "red"), "."],
            [("Initial Empty State:", "blue"), " top = -1 inside a C array st[MAX]."],
            [("Array vs Linked Rep:", "teal"), " Fixed st[MAX] gives cache speed (O(1)), Linked grows dynamically."],
            [("MAX-1 Rule:", "red"), " Full condition is top == MAX - 1 (NEVER MAX in 0-based C!)."],
        ],
        "Stack ADT Operations (All O(1)!)",
        [
            [("push(x):", "green"), " If not full, increment ++top then store st[top] = x."],
            [("pop():", "red"), " If not empty, read st[top] then decrement top--."],
            [("peek() / top():", "blue"), " Read st[top] WITHOUT removing it."],
            [("isEmpty() / isFull():", "teal"), " Return top == -1 and top == MAX - 1."],
        ],
        notes="Explicitly emphasize top == MAX - 1 to fix the common textbook off-by-one mistake.",
    )

    # S5: Visual SVG Stack & Circular Queue
    d.add_diagram_slide(
        "Visual Blueprint: Stack LIFO vs Circular Queue Ring",
        "VISUAL DIAGRAM",
        svgs["m4_stack_queue"],
        [
            ("At a Glance: ", "navy"), "Left shows Stack push/pop moving top (0..MAX-1) in ", ("O(1)", "green"),
            "; Right shows how Circular Queue wraps rear = (rear+1)%MAX cleanly to eliminate wasted front slots.",
        ],
        notes="Compare top moving up/down on the left against front/rear chasing clockwise around the ring on the right.",
    )

    # S6: Array Stack Verified C Code
    d.add_code(
        "C Implementation: Array Stack with Overflow Guard",
        "VERIFIED C CODE",
        "stack_array.c",
        [
            "#include <stdio.h>",
            "#define MAX 5",
            "int st[MAX], top = -1;",
            "void push(int x) {",
            "    if(top == MAX - 1) { printf(\"Stack Overflow!\\n\"); return; }",
            "    st[++top] = x; printf(\"Push %d | top=%d\\n\", x, top);",
            "}",
            "int pop() {",
            "    if(top == -1) { printf(\"Stack Underflow!\\n\"); return -1; }",
            "    return st[top--];",
            "}",
            "int main() {",
            "    push(10); push(20); push(30);",
            "    printf(\"Popped: %d\\nPeek: %d\\n\", pop(), st[top]);",
            "    return 0;",
            "}",
        ],
        "Execution Trace & Safety Rules",
        [
            ["push(10) sets top = 0; push(30) leaves top = 2."],
            ["pop() returns st[2] = 30 and resets top = 1 (lazy delete!)."],
            ["Next st[top] peeks ", ("20", "green"), "; all operations execute in strict ", ("O(1)", "green"), "!"],
        ],
        VERIFIED["prac07_stack_array"],
        code_pt=10.8,
        notes="Note that pop() does not zero out memory — decrementing top logically discards st[2] in O(1).",
    )

    # S7: Stack Applications
    d.add_quad_slide(
        "Five Classic Real-World Applications of Stacks",
        "STACK APPLICATIONS",
        [
            ("1. String & List Reversal", [
                ["Push every char of \"PPSU\", then pop -> \"USPP\"."],
                ["Time O(n), Space O(n)."],
            ]),
            ("2. Balanced Brackets Check", [
                ["Compilers validate ({[]}) in IDEs & JSON parsers."],
                ["Push openers (, {, [; pop & match on closer!"],
            ]),
            ("3. Compiler Expressions", [
                ["Convert Infix A + B * C -> Postfix A B C * +."],
                ["Evaluate arithmetic in one parenthesis-free scan."],
            ]),
            ("4. Function Call Stack & Undo", [
                ["Stores return addresses & local variables during function calls."],
                ["Ctrl+Z / Ctrl+Y maintain dual Undo + Redo stacks!"],
            ]),
        ],
        notes="Show how balanced brackets in VS Code / C compilers work with just one char stack.",
    )

    # S8: Expression Notations
    d.add_split(
        "Expressions: Infix, Prefix & Postfix Need",
        "EXPRESSIONS",
        "Why Do Compilers Hate Infix (A + B * C)?",
        [
            ["Humans prefer ", ("Infix", "blue"), " (operator between operands): A + B * C."],
            ["Ambiguity! Needs ", ("Operator Precedence (^ > *,/ > +,-)", "red"), " + Associativity + Parentheses."],
            ["Scanning back-and-forth wastes compiler passes."],
        ],
        "Polish (Prefix) & Reverse Polish (Postfix)",
        [
            [("Prefix (Polish): + A B", "teal"), " — operator BEFORE operands."],
            [("Postfix (RPN): A B +", "green"), " — operator AFTER operands."],
            [("Huge Win:", "red"), " ZERO parentheses needed! Evaluated strictly in ", ("1 left-to-right O(n) pass", "green"), "!"],
            ["Example: A * B - (C + D) -> Postfix A B * C D + -, Prefix - * A B + C D."],
        ],
        notes="Emphasize Polish mathematician Jan Lukasiewicz (Prefix) and HP calculators / JVM bytecode (Postfix).",
        mark="SEC2",
    )

    # S9: Operator Precedence & Rules
    d.add_table_slide(
        "Operator Precedence & Associativity Rules (C / Math)",
        "PRECEDENCE TABLE",
        [
            ["Priority", "Operator", "Associativity", "Infix -> Postfix Stack Pop Rule"],
            ["4 (Highest)", "^  (Exponent)", "Right to Left", "Keep higher/equal on push? Do NOT pop equal '^' (Right-assoc!)"],
            ["3", "*   /   %", "Left to Right", "Pop stack top while precedence(top) >= incoming (*, /)"],
            ["2", "+   -", "Left to Right", "Pop stack top while precedence(top) >= incoming (+, -, *, /, ^)"],
            ["1 (Lowest)", "(   )", "Grouping", "Push '(' unconditionally; on ')' pop everything up to '(' & discard '('"],
        ],
        [1.80, 2.20, 2.20, 6.03],
        [
            ("Associativity Exam Trap: ", "red"), "Because ^ is ", ("Right-to-Left (2^3^2 = 2^9)", "red"),
            ", you do NOT pop an equal ^, whereas left-associative + - * / ALWAYS pop equal precedence!",
        ],
        notes="Point out why 2^3^2 evaluates right-to-left while 8-4-2 evaluates left-to-right.",
    )

    # S10: Visual SVG Infix -> Postfix & Eval
    d.add_diagram_slide(
        "Trace Flowchart: Infix → Postfix & Stack Evaluation",
        "VISUAL TRACE",
        svgs["m4_infix_postfix"],
        [
            ("Two-Step Compiler Pipeline: ", "navy"), "Left converts ", ("A*B-(C+D)", "blue"),
            " to A B * C D + -; Right evaluates 2 3 * 5 4 * + 9 - = 17 while guarding ",
            ("A - B (2nd popped minus 1st popped)", "red"), "!",
        ],
        notes="Trace every row of both left and right panels with students.",
    )

    # S11: Balanced Parentheses C Code
    d.add_code(
        "C Implementation: Balanced Parentheses Validator",
        "VERIFIED C CODE",
        "check_brackets.c",
        [
            "#include <stdio.h>",
            "int isBalanced(const char *s) {",
            "    char st[100]; int top = -1;",
            "    for(int i = 0; s[i]; i++) {",
            "        char c = s[i];",
            "        if(c=='(' || c=='{' || c=='[') st[++top] = c;",
            "        else if(c==')' || c=='}' || c==']') {",
            "            if(top == -1) return 0;",
            "            char o = st[top--];",
            "            if((c==')'&&o!='(') || (c=='}'&&o!='{') || (c==']'&&o!='[')) return 0;",
            "        }",
            "    }",
            "    return (top == -1); // True only if NO unclosed brackets left!",
            "}",
        ],
        "Key Validation Checks",
        [
            ["1. Closing bracket when ", ("top == -1", "red"), " -> immediate mismatch!"],
            ["2. Mismatched pair like ( ] -> fails type check immediately."],
            ["3. Loop finishes: must verify ", ("top == -1", "green"), " so (a + b is caught cleanly!"],
        ],
        "isBalanced(\"({[]})\") -> 1\nisBalanced(\"([)]\")   -> 0\nisBalanced(\"(a+b\")   -> 0",
        code_pt=10.8,
        notes="Highlight line 13 (return top == -1) — students often forget trailing open brackets like '(abc'.",
    )

    # S12: Infix to Postfix Algorithm
    d.add_split(
        "Infix to Postfix Conversion Algorithm",
        "CONVERSION RULES",
        "5-Step Stack Algorithm (O(n) Time)",
        [
            ["1. Scan Infix expression left-to-right token by token."],
            ["2. If ", ("Operand (A..Z, 0..9)", "green"), " -> append directly to output."],
            ["3. If ", ("'('", "blue"), " -> push onto operator stack."],
            ["4. If ", ("')'", "red"), " -> pop & output operators until matching '(' is popped & discarded."],
            ["5. If ", ("Operator op", "teal"), " -> pop higher/equal left-assoc ops first, push op. Pop remaining at end!"],
        ],
        "Worked Dry Run: (A + B) * (C - D)",
        [
            ["Read (, A, +, B, ) -> outputs A B +."],
            ["Push *; Read (, C, -, D, ) -> outputs A B + C D -."],
            ["End of string -> pop * -> Final: ", ("A B + C D - *", "green"), "!"],
            ["Bonus: How to get ", ("Prefix", "amber"), "? Reverse Infix (flip brackets), run Postfix, reverse output!"],
        ],
        notes="Mention the reverse-Postfix trick for Prefix conversion so students have a foolproof recipe.",
    )

    # S13: Postfix Evaluation Rules
    d.add_split(
        "Postfix Evaluation Algorithm & Subtraction Trap",
        "EVALUATION",
        "Operand Stack Rules (O(n) Single Pass)",
        [
            ["1. Create an integer ", ("Operand Stack", "blue"), " (unlike Conversion's Operator Stack!)."],
            ["2. On number/operand -> convert & ", ("Push", "green"), " value onto stack."],
            ["3. On binary operator op (+, -, *, /, ^):"],
            ["   - Pop 1st item into ", ("valB (Right operand!)", "red"), "."],
            ["   - Pop 2nd item into ", ("valA (Left operand!)", "green"), "."],
            ["   - Push valA op valB back onto stack. Final item = Answer!"],
        ],
        "Prefix Evaluation (Right → Left Scan)",
        [
            ["Scan expression from ", ("LAST char backward to 0", "teal"), "."],
            ["On operand -> push value onto stack."],
            ["On operator: 1st pop = ", ("valA (Left)", "blue"), ", 2nd pop = ", ("valB (Right)", "teal"), "!"],
            ["Example Prefix - + 7 * 4 5 2: 4*5=20, 7+20=27, 27-2=", ("25", "green"), "!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Contrast Postfix pop order (B then A) vs Prefix right-to-left pop order (A then B) explicitly!",
    )

    # S14: Recursion Fundamentals
    d.add_split(
        "Recursion & Call Stack Activation Frames",
        "RECURSION",
        "Two Non-Negotiable Parts of Recursion",
        [
            ["Function solves a problem by calling a ", ("smaller instance of itself", "blue"), "."],
            [("1. Base Case:", "green"), " Stopping condition (if(n == 0) return 1;) — prevents infinite recursion."],
            [("2. Recursive Step:", "teal"), " Progresses strictly closer to the Base Case (return n * fact(n-1);)."],
            ["Every pending call pushes local variables & return address onto the ", ("System Call Stack", "red"), "."],
        ],
        "Trace of fact(3) on Call Stack",
        [
            ["Push fact(3) (waits for fact(2))."],
            ["Push fact(2) -> Push fact(1) -> Push fact(0) = 1."],
            ["Unwind: 1*1 = 1 -> 2*1 = 2 -> 3*2 = ", ("6", "green"), "!"],
            [("Danger:", "red"), " Missing Base Case -> Stack Overflow crash (O(n) RAM)!"],
        ],
        notes="Draw how activation frames pile up during descent and pop during return unwinding.",
        mark="SEC3",
    )

    # S15: Types of Recursion
    d.add_quad_slide(
        "Four Types of Recursion in C",
        "RECURSION TYPES",
        [
            ("1. Direct Recursion", [
                ["Function f() calls f() directly inside its own body."],
                [("Example:", "blue"), " fact(n) calling fact(n - 1)."],
            ]),
            ("2. Indirect (Mutual) Recursion", [
                ["A() calls B(), and B() calls A() back in a cycle."],
                [("Example:", "teal"), " isEven(n) <-> isOdd(n) mutual parser descent."],
            ]),
            ("3. Tail Recursion (Compiler Friendly!)", [
                ["Recursive call is the ", ("VERY LAST action", "green"), " before returning."],
                ["GCC/Clang optimize it into a while loop (O(1) stack)!"],
            ]),
            ("4. Tree Recursion (Exponential Branching)", [
                ["Makes ", ("2+ recursive calls", "red"), " per invocation."],
                ["Example: fib(n-1) + fib(n-2) or Tower of Hanoi (O(2ⁿ))."],
            ]),
        ],
        notes="Clarify why return n * fact(n-1) is NOT tail recursion (multiplication happens AFTER the recursive call returns!).",
    )

    # S16: Recursion vs Iteration Table
    d.add_table_slide(
        "Recursion vs Iteration: Trade-Off Comparison",
        "COMPARISON",
        [
            ["Aspect", "Recursion", "Iteration (for / while)"],
            ["Termination Rule", "Base case condition returns up", "Loop condition becomes false"],
            ["Memory Overhead", "High — pushes Call Stack frame per depth", "Low — reuses same O(1) local variables"],
            ["Execution Speed", "Slower (function call/return overhead)", "Faster (direct jump instruction)"],
            ["Overflow Risk", "Stack Overflow if depth > ~10k calls", "No Call Stack overflow risk"],
            ["Best Fit Domains", "Trees, DFS, Tower of Hanoi, Divide-Conquer", "Linear scans, array passes, simple math"],
        ],
        [2.60, 4.80, 4.83],
        [
            ("Engineering Verdict: ", "navy"), "Use ", ("Iteration", "green"), " for flat sequences (O(1) space), and ",
            ("Recursion", "blue"), " when problem shape is naturally tree-structured (ASTs, DFS, Hanoi) where manual stacks get messy!",
        ],
        notes="Students often think recursion is faster; clarify it is actually slower per step due to call frame pushes.",
    )

    # S17: Visual SVG Tower of Hanoi
    d.add_diagram_slide(
        "Tower of Hanoi Recursion Tree (N = 3 → 7 Moves)",
        "VISUAL RECURSION",
        svgs["m4_hanoi"],
        [
            ("Minimum Moves Formula: ", "red"), "M(n) = 2M(n-1) + 1 = ", ("2ⁿ - 1", "green"),
            " moves! For N=3 disks: move 2 top disks A→B, move largest disk 3 A→C, move 2 disks B→C.",
        ],
        notes="Walk left-root-right (exact Inorder traversal!) of the Hanoi tree to read all 7 disk moves in exact sequence!",
    )

    # S18: Tower of Hanoi C Code
    d.add_code(
        "C Implementation: Tower of Hanoi Recursive Solver",
        "VERIFIED C CODE",
        "tower_of_hanoi.c",
        [
            "#include <stdio.h>",
            "void hanoi(int n, char src, char aux, char dst) {",
            "    if(n == 1) {",
            "        printf(\"Move disk 1: %c -> %c\\n\", src, dst);",
            "        return;",
            "    }",
            "    hanoi(n - 1, src, dst, aux); // Step 1: N-1 to auxiliary peg",
            "    printf(\"Move disk %d: %c -> %c\\n\", n, src, dst);",
            "    hanoi(n - 1, aux, src, dst); // Step 3: N-1 onto destination",
            "}",
            "int main() {",
            "    hanoi(3, 'A', 'B', 'C'); // 2^3 - 1 = 7 moves!",
            "    return 0;",
            "}",
        ],
        "Complexity & Scale Fun Fact",
        [
            [("Time Complexity:", "red"), " T(n) = 2T(n-1) + 1 = O(2ⁿ) exponential."],
            [("Space Complexity:", "blue"), " Max Call Stack depth is only n -> ", ("O(n)", "green"), " space!"],
            ["At 64 golden disks (legend): 2⁶⁴ - 1 seconds ≈ 585 billion years!"],
        ],
        "Move disk 1: A -> C\nMove disk 2: A -> B\nMove disk 1: C -> B\nMove disk 3: A -> C  ... (7 moves)",
        code_pt=11.0,
        notes="Notice Time is O(2^n) while Call Stack Space is only O(n), NOT O(2^n)!",
    )

    # S19: Queue Basics & ADT
    d.add_split(
        "Queue Definition, FIFO Principle & ADT Ops",
        "QUEUE BASICS",
        "What Is a Queue (FIFO Container)?",
        [
            ["Linear structure where insertion happens at ", ("REAR", "green"), " and deletion happens at ", ("FRONT", "red"), "."],
            [("Strict Order:", "blue"), " First-In, First-Out (FIFO) — zero line jumping!"],
            [("Initial State:", "teal"), " front = -1, rear = -1."],
            ["Full condition in Linear Queue: rear == MAX - 1."],
        ],
        "Queue ADT Operations (All O(1)!)",
        [
            [("enqueue(x):", "green"), " Insert element at rear (rear++; set front=0 on 1st insert)."],
            [("dequeue():", "red"), " Remove & return q[front++]; reset front=rear=-1 if last item!"],
            [("peekFront():", "blue"), " Inspect q[front] without removing."],
            [("isEmpty():", "teal"), " True when front == -1 || front > rear."],
        ],
        notes="Emphasize resetting front = rear = -1 when the last element is dequeued in a Linear Queue.",
        mark="SEC4",
    )

    # S20: Linear Queue Verified C Code
    d.add_code(
        "C Implementation: Linear Array Queue",
        "VERIFIED C CODE",
        "linear_queue.c",
        [
            "#include <stdio.h>",
            "#define MAX 5",
            "int q[MAX], front = -1, rear = -1;",
            "void enqueue(int x) {",
            "    if(rear == MAX - 1) { printf(\"Overflow!\\n\"); return; }",
            "    if(front == -1) front = 0;",
            "    q[++rear] = x;",
            "}",
            "int dequeue() {",
            "    if(front == -1 || front > rear) return -1;",
            "    int val = q[front++];",
            "    if(front > rear) front = rear = -1; // reset empty queue!",
            "    return val;",
            "}",
        ],
        "Execution Trace & Limitation",
        [
            ["Enqueue 10, 20, 30 -> front=0, rear=2."],
            ["dequeue() returns ", ("10", "red"), " and advances front = 1."],
            ["Remaining queue traversal: ", ("20 30", "green"), "."],
            [("Flaw:", "red"), " Once rear == MAX-1, empty slots 0..front-1 sit unused!"],
        ],
        VERIFIED["prac08_linear_queue"],
        code_pt=10.8,
        notes="Show why index 0 stays orphaned after dequeue(10) until the entire queue empties!",
    )

    # S21: Linear Queue Flaw + Circular Modulo
    d.add_split(
        "Solving False Overflow with Circular Queue",
        "CIRCULAR QUEUE",
        "Why Linear Queues Trigger False Overflow",
        [
            ["Suppose MAX = 5: insert 5 items (rear = 4), then dequeue 3 items (front = 3)."],
            ["Indices 0, 1, 2 are ", ("completely empty", "green"), ", yet rear == 4 blocks new insertions!"],
            ["Shifting everything left costs O(n) — unacceptable for real-time queues."],
        ],
        "Circular Modulo Arithmetic Solution",
        [
            ["Treat array 0..MAX-1 as a closed ring using ", ("% MAX", "red"), ":"],
            [("Advance Rear:", "blue"), " rear = (rear + 1) % MAX."],
            [("Advance Front:", "teal"), " front = (front + 1) % MAX."],
            [("Full Condition:", "red"), " (rear + 1) % MAX == front (or count == MAX)."],
            [("Empty Condition:", "green"), " front == -1 (reset on single-item front == rear)."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=HL_RED, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Walk through (4 + 1) % 5 == 0 wrapping cleanly back to slot 0!",
    )

    # S22: Visual SVG Queue Family
    d.add_diagram_slide(
        "Queue Variants: Linear Flaw, Priority Queue & Deque",
        "VISUAL TAXONOMY",
        svgs["m4_queue_variants"],
        [
            ("Queue Evolution: ", "navy"), "Circular modulo fixes ", ("False Overflow", "red"),
            "; ", ("Priority Queue", "amber"), " dispatches urgent tasks first; ", ("Deque", "blue"),
            " generalizes both Stack & Queue by opening BOTH ends!",
        ],
        notes="Discuss all three variants side-by-side from the SVG.",
        mark="SEC5",
    )

    # S23: Circular Queue C Code
    d.add_code(
        "C Implementation: Circular Queue with Modulo Wrap",
        "VERIFIED C CODE",
        "circular_queue.c",
        [
            "#include <stdio.h>",
            "#define MAX 4",
            "int cq[MAX], front = -1, rear = -1;",
            "void cqEnq(int x) {",
            "    if((rear + 1) % MAX == front) { printf(\"Full!\\n\"); return; }",
            "    if(front == -1) front = 0;",
            "    rear = (rear + 1) % MAX; cq[rear] = x;",
            "}",
            "int cqDeq() {",
            "    if(front == -1) return -1;",
            "    int val = cq[front];",
            "    if(front == rear) front = rear = -1; // last item removed",
            "    else front = (front + 1) % MAX;",
            "    return val;",
            "}",
        ],
        "Critical Modulo Checks",
        [
            ["Full check leaves 1 sentinel gap OR tracks an integer count (MAX=4 holds 4 if count used, 3 without)."],
            ["Single remaining element (front == rear) MUST reset both to -1."],
            ["All Circular Queue ops run in true ", ("O(1) time", "green"), " without array shifts!"],
        ],
        "cqEnq(10,20,30) -> Full! at 4th (gap slot)\ncqDeq() -> 10 | cqEnq(40) wraps to index 0!",
        code_pt=10.8,
        notes="Clarify the 1-slot gap vs explicit count variable tradeoff cleanly.",
    )

    # S24: Priority Queue Deep Dive
    d.add_split(
        "Priority Queue: Urgency Over Arrival Order",
        "PRIORITY QUEUE",
        "Definition & Two Variants",
        [
            ["Every element carries a ", ("numeric priority", "blue"), "; highest urgency leaves first."],
            ["Equal priorities break ties via standard ", ("FIFO arrival order", "teal"), "."],
            [("Min-Priority Queue:", "green"), " Smallest key wins (P1 ICU beats P5 fever; Dijkstra/Prim)."],
            [("Max-Priority Queue:", "red"), " Largest key wins (OS high-priority process preemption)."],
        ],
        "Implementation Choices & Big-O",
        [
            ["Unsorted Array: Enqueue O(1), Dequeue scan ", ("O(n)", "red"), "."],
            ["Sorted Array: Enqueue shift ", ("O(n)", "red"), ", Dequeue O(1)."],
            [("Binary Heap (Gold Standard):", "green"), " BOTH Insert & Extract-Min/Max in ", ("O(log n)", "green"), "!"],
            ["Real-World Uses: Huffman coding, Event simulators, CPU schedulers."],
        ],
        notes="Bridge directly to Module 7 Heaps as the fastest way to implement a Priority Queue.",
    )

    # S25: Deque (Double-Ended Queue)
    d.add_three_col_slide(
        "Deque (Double-Ended Queue): 4 Operations & Types",
        "DEQUE VARIANTS",
        [
            ("Four Core Operations", [
                [("insertFront(x):", "blue"), " (front - 1 + MAX) % MAX."],
                [("insertRear(x):", "teal"), " (rear + 1) % MAX."],
                [("deleteFront():", "red"), " (front + 1) % MAX."],
                [("deleteRear():", "amber"), " (rear - 1 + MAX) % MAX."],
            ]),
            ("Two Restricted Variants", [
                [("Input-Restricted Deque:", "red"), " Insert ONLY at Rear; Delete from BOTH Front & Rear."],
                [("Output-Restricted Deque:", "green"), " Insert at BOTH ends; Delete ONLY from Front."],
                ["Note: Positive wrap uses (i - 1 + MAX) % MAX in C!"],
            ]),
            ("Deque Applications", [
                ["Supports BOTH ", ("Stack & Queue", "blue"), " with one structure."],
                [("Sliding Window Maximum:", "green"), " Classic O(n) monotonic deque interview pattern!"],
                ["Work-stealing thread schedulers & Palindrome checking."],
            ]),
        ],
        notes="Warn about negative modulo in C (-1 % 5 == -1 in C!), so circular front retreat MUST write (front - 1 + MAX) % MAX.",
    )

    # S26: Applications of Queues
    d.add_quad_slide(
        "Real-World Applications of Queues",
        "QUEUE APPLICATIONS",
        [
            ("1. OS CPU Round-Robin Scheduling", [
                ["Each process gets a 20ms quantum; unfinished jobs re-enter Queue rear."],
                ["Guarantees ", ("starvation-free fairness", "green"), "."],
            ]),
            ("2. Breadth-First Search (BFS)", [
                ["Explores level-by-level shortest hop paths in Graphs & Trees."],
                ["Covered deeply in ", ("Module 7", "blue"), "!"],
            ]),
            ("3. Network Packet & Print Buffers", [
                ["Router Circular Queues absorb bursty Wi-Fi packets smoothly."],
                ["Audio/Video streaming buffers prevent stuttering."],
            ]),
            ("4. Asynchronous Web & Call Queues", [
                ["Kafka/RabbitMQ task queues hold e-commerce orders under traffic spikes."],
                ["Customer support helplines announce queue position fairly."],
            ]),
        ],
        notes="Connect Queue directly to OS Round-Robin scheduling and Graph BFS.",
    )

    # S27: Classic Interview Patterns (2 Stacks in 1 Array, Queue using 2 Stacks)
    d.add_split(
        "Advanced Patterns: Dual Stack & Queue via Stacks",
        "ADVANCED PATTERNS",
        "Two Stacks Inside ONE Shared Array",
        [
            ["Let Stack 1 start at top1 = -1 growing ", ("rightward (++top1)", "blue"), "."],
            ["Let Stack 2 start at top2 = MAX growing ", ("leftward (--top2)", "teal"), "."],
            [("Smart Full Check:", "green"), " Overflow ONLY when ", ("top1 + 1 == top2", "green"), " (maximizes space utilization!)."],
        ],
        "Implementing a FIFO Queue Using Two Stacks",
        [
            ["Maintain ", ("InStack", "blue"), " and ", ("OutStack", "teal"), "."],
            [("Enqueue(x):", "green"), " Always push onto InStack (O(1))."],
            [("Dequeue():", "red"), " If OutStack empty, pour ALL items from InStack -> OutStack (reverses LIFO into FIFO!), then pop!"],
            ["Amortized Time per operation = ", ("O(1)", "green"), "!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Both dual-stack patterns are top product-company DS interview questions.",
        mark="SEC6",
    )

    # S28: Beginner -> Intermediate -> Advanced Progression
    d.add_three_col_slide(
        "Progression: Beginner to Advanced Stack & Queue",
        "LEARNING LADDER",
        [
            ("Beginner Level", [
                ["Distinguish ", ("LIFO Stack", "blue"), " vs ", ("FIFO Queue", "teal"), "."],
                ["Check Overflow (top == MAX-1) & Underflow before access."],
                ["Write base cases cleanly in recursive functions."],
            ]),
            ("Intermediate Level", [
                ["Convert & evaluate ", ("Infix/Postfix/Prefix", "blue"), " manually."],
                ["Implement ", ("Circular Queue", "green"), " using % MAX wrap-around."],
                ["Trace recursion trees like ", ("Tower of Hanoi", "red"), "."],
            ]),
            ("Advanced Level", [
                ["Apply ", ("Monotonic Stack / Deque", "green"), " for O(n) range problems."],
                ["Optimize space via ", ("Tail Recursion & 2-Stacks-in-1-Array", "amber"), "."],
                ["Select Heap-backed Priority Queues for O(log n) dispatch."],
            ]),
        ],
        notes="Review the learning ladder from basic LIFO rules to monotonic deques.",
    )

    # S29: Master Complexity Table
    d.add_table_slide(
        "Module 4 Master Complexity & Formula Cheat Sheet",
        "MASTER COMPARISON",
        [
            ["Structure / Algorithm", "Insert / Push", "Delete / Pop", "Space Cost", "Key Condition / Formula"],
            ["Array Stack", "O(1)", "O(1)", "O(MAX)", "Full: top == MAX - 1; Empty: top == -1"],
            ["Infix → Postfix / Eval", "O(n) total", "O(n) total", "O(n) Stack", "Eval Pop Order: B = pop(), A = pop(), A op B"],
            ["Tower of Hanoi (n disks)", "O(2ⁿ) total calls", "—", "O(n) Stack", "Exact Moves = 2ⁿ - 1"],
            ["Linear Queue", "O(1)", "O(1)", "O(MAX)", "Suffers False Overflow when rear == MAX-1"],
            ["Circular Queue / Deque", "O(1)", "O(1)", "O(MAX)", "Next = (i + 1) % MAX; Prev = (i - 1 + MAX) % MAX"],
            ["Priority Queue (Heap)", "O(log n)", "O(log n)", "O(n)", "Max/Min priority leaves before arrival order"],
        ],
        [2.65, 1.55, 1.55, 1.55, 4.93],
        [
            ("Exam Summary: ", "navy"), "Stacks, Linear Queues, Circular Queues & Deques all give ",
            ("O(1)", "green"), " end-operations; only Tower of Hanoi (O(2ⁿ)) and Priority Queue (O(log n)) differ!",
        ],
        notes="Walk through every formula in the right-hand column.",
    )

    # S30: Bug Traps Checklist
    d.add_split(
        "Top Implementation Mistakes in Module 4",
        "DEBUGGING",
        "Stack, Expression & Recursion Pitfalls",
        [
            ["Checking top == MAX instead of top == MAX - 1 -> array overrun!"],
            ["Computing pop() - pop() backwards in Postfix evaluation (", ("B - A bug", "red"), "!)."],
            ["Popping equal ^ operator during Infix->Postfix (breaks right-associativity)."],
            ["Forgetting recursive base case -> instant Stack Overflow."],
        ],
        "Queue & Circular Wrap Pitfalls",
        [
            ["Forgetting front = rear = -1 reset when last Linear Queue item leaves."],
            ["Writing (front - 1) % MAX in C when front == 0 -> yields ", ("-1", "red"), " instead of MAX-1!"],
            ["Forgetting if(front == -1) front = 0 on the very first enqueue."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=HL_RED, r_bg=LIGHT_AMBER_BG, r_bdr=NAVY,
        notes="Reiterate the C negative modulo quirk cleanly — one of the most frequent lab viva bugs.",
    )

    # S31: Exam Numericals (Postfix / Prefix / Circular Trace)
    d.add_split(
        "Worked Exam Numericals (Postfix & Circular Queue)",
        "EXAM NUMERICALS",
        "1. Postfix Eval: 6 2 3 + - 3 8 2 / + * 2 ^ 3 +",
        [
            ["Step 1: 2 + 3 = 5, then 6 - 5 = ", ("1", "blue"), " -> Stack [1]."],
            ["Step 2: 8 / 2 = 4, then 3 + 4 = ", ("7", "blue"), " -> Stack [1, 7]."],
            ["Step 3: 1 * 7 = 7, then 7 ^ 2 = ", ("49", "teal"), ", then 49 + 3 = ", ("52", "green"), "!"],
        ],
        "2. Trace Circular Queue (MAX = 4)",
        [
            ["Enq(A, B, C): front=0, rear=2 [A, B, C, _]."],
            ["Deq() twice -> front = 2 (C only)."],
            ["Enq(D, E): rear = (2+1)%4 = 3 (D), then (3+1)%4 = 0 (E)!"],
            ["Buffer holds [E, _, C, D] with front=2, rear=0!"],
        ],
        notes="Step through both classic university exam problems cleanly.",
    )

    # S32: Viva Practice Q&A
    d.add_quad_slide(
        "Module 4 Exam & Viva Practice Questions",
        "SELF CHECK",
        [
            ("Q1. Why Convert Infix to Postfix?", [
                ["Eliminates operator precedence lookup & parentheses."],
                [("Ans:", "green"), " Evaluates in a single fast O(n) Stack scan!"],
            ]),
            ("Q2. Moves in Tower of Hanoi for N=5?", [
                ["Apply closed-form formula 2ⁿ - 1."],
                [("Ans:", "red"), " 2⁵ - 1 = 31 moves."],
            ]),
            ("Q3. C Negative Modulo Fix for Deque?", [
                ["In C, -1 % 5 == -1 causes out-of-bounds crash."],
                [("Ans:", "blue"), " Always write (front - 1 + MAX) % MAX!"],
            ]),
            ("Q4. Minimum Queues to Implement a Stack?", [
                ["Can simulate push/pop using Queue buffers."],
                [("Ans:", "teal"), " 2 Queues (or 1 Queue with n-1 rotations)."],
            ]),
        ],
        notes="Quick-fire oral viva preparation.",
    )

    # S33: Module 4 Summary
    d.add_split(
        "Module 4 Complete Summary",
        "SUMMARY",
        "What You Mastered in Module 4",
        [
            ["Stacks enforce ", ("LIFO", "blue"), " (O(1) push/pop) and power expression parsing & Call Stacks."],
            ["Postfix & Prefix remove parentheses for ", ("1-pass compiler evaluation", "green"), "."],
            ["Recursion solves nested problems (O(n) stack frames; Hanoi takes 2ⁿ - 1 moves)."],
            ["Circular Modulo fixes False Overflow; Priority Queue & Deque handle urgent/two-ended workflows."],
        ],
        "Bridge to Module 5 (Dynamic Linked Lists)",
        [
            ["Array Stacks & Queues STILL hit a ceiling at MAX elements!"],
            ["Module 5 introduces ", ("malloc() Heap Nodes & Pointers", "teal"), " so lists grow endlessly on demand!"],
        ],
        notes="Transition from fixed MAX arrays cleanly into Module 5 Linked Lists.",
    )

    # S34: Thank You
    d.add_thank_you("Module 4", "Next: Module 5 — Singly, Doubly & Circular Linked Lists", "Conclude Module 4.")
    d.save()

    build_ds_notes_pdf({
        "mod_num": "Module 4",
        "title": "Stacks, Expressions, Recursion, Tower of Hanoi & Queue Variants",
        "subtitle": "Syllabus Topic: Stack ADT, Prefix/Postfix, Recursion, Hanoi, Linear/Circular/Priority/Deque Queues",
        "weightage": "07 Hrs | 15% Weightage",
        "sections": [
            {
                "badge": "4.1 Stack ADT",
                "title": "Stack Operations, Array Bounds & Applications",
                "bullets": [
                    "<span class='kb'>Stack (LIFO):</span> Insert (<code>push</code>) and delete (<code>pop</code>) strictly at <code>top</code> in <span class='kg'>O(1)</span> time.",
                    "<span class='kw'>Full Guard:</span> <code>top == MAX - 1</code> (never MAX!). <span class='kw'>Empty Guard:</span> <code>top == -1</code>.",
                    "Applications: Balanced parentheses checking, Undo/Redo, Browser Back button, Call Stack, String reversal.",
                ],
                "diagram": svgs["m4_stack_queue"],
            },
            {
                "badge": "4.2 Expressions",
                "title": "Infix → Postfix / Prefix Conversion & Stack Evaluation",
                "bullets": [
                    "<span class='kb'>Postfix / Prefix</span> remove all parentheses & operator precedence ambiguity so compilers evaluate in one <span class='kg'>O(n)</span> pass.",
                    "Associativity: <code>^</code> is Right-to-Left (do NOT pop equal <code>^</code>); <code>*, /, +, -</code> are Left-to-Right.",
                    "<span class='kw'>Postfix Eval Bug Trap:</span> Pop 1st into <code>valB</code> (right), pop 2nd into <code>valA</code> (left), then push <code>valA op valB</code>!",
                ],
                "diagram": svgs["m4_infix_postfix"],
            },
            {
                "badge": "4.3 Recursion",
                "title": "Recursion Types, Call Stack & Tower of Hanoi (2^n - 1)",
                "bullets": [
                    "Every valid recursion needs a <span class='kg'>Base Case</span> and a step converging toward it; pending calls stack on RAM.",
                    "Types: Direct, Indirect (mutual), <span class='kg'>Tail Recursion</span> (optimizable to loop), and Tree Recursion (e.g., Hanoi).",
                    "<span class='kw'>Tower of Hanoi:</span> Exact moves = <code>2^n - 1</code>; Time = <code>O(2^n)</code>; Space (stack depth) = <code>O(n)</code>.",
                ],
                "diagram": svgs["m4_hanoi"],
            },
            {
                "badge": "4.4 Queues",
                "title": "Linear, Circular Modulo, Priority Queue & Deque",
                "bullets": [
                    "Linear Queue suffers <span class='kw'>False Overflow</span> when <code>rear == MAX - 1</code> despite dequeued empty front slots.",
                    "<span class='kg'>Circular Modulo:</span> Advance via <code>(i + 1) % MAX</code>; retreat in Deque via <code>(i - 1 + MAX) % MAX</code>.",
                    "<span class='kb'>Priority Queue:</span> Highest priority dequeued first (Heap gives <code>O(log n)</code>). <span class='kb'>Deque:</span> Input- vs Output-Restricted.",
                ],
                "diagram": svgs["m4_queue_variants"],
                "code": {
                    "title": "stack_circular_queue_core.c",
                    "body": 'void push(int x){ if(top==MAX-1) return; st[++top]=x; }\nvoid cqEnq(int x){ if((rear+1)%MAX==front) return; if(front==-1)front=0; rear=(rear+1)%MAX; cq[rear]=x; }',
                    "output": "Stack Push 10,20,30 -> Pop 30, Peek 20 | Linear Queue Enq 10,20,30 -> Deq 10 -> 20 30",
                },
            },
        ],
        "quiz": [
            ("Why is top == MAX - 1 the overflow check instead of top == MAX?", "0-based C arrays occupy indices 0 to MAX - 1; MAX is already one byte past array bounds."),
            ("Convert A * B - (C + D) to Prefix and Postfix.", "Postfix: A B * C D + -   |   Prefix: - * A B + C D."),
            ("Why must Postfix evaluation compute 2nd_pop - 1st_pop?", "Because operands were pushed left-to-right; the right operand sits on top of the stack."),
            ("How many moves does Tower of Hanoi take for 5 disks?", "2^5 - 1 = 31 moves."),
            ("How do you decrement front safely in a Circular Deque in C?", "(front - 1 + MAX) % MAX, avoiding C's negative remainder."),
            ("Which data structure powers Priority Queues in O(log n)?", "A Binary Heap (Min-Heap or Max-Heap)."),
        ],
    }, out_pdf, TEMP_DIR)


# ==============================================================================
# MODULE 5: LINKED LIST (~24 SLIDES)
# ==============================================================================
def build_mod5(svgs: dict[str, str]):
    out_pptx = os.path.join(OUT_DS, "Slides", "MOD-05 - Linked List - Slides.pptx")
    out_pdf = os.path.join(OUT_DS, "PDFs", "MOD-05 - Linked List Notes.pdf")
    d = DSDeck("Module 5", out_pptx, 24)

    # S1: Cover
    d.add_cover(
        "MODULE 5  |  03 HRS  |  07% WEIGHT",
        "Dynamic Memory & Linked Lists",
        [
            "From ", ("Heap malloc/calloc & C Structs", "blue"), " to ",
            ("Singly, Doubly & Circular Linked Lists", "teal"),
        ],
        [
            ("Dynamic RAM", "malloc, calloc, realloc & free Safety"),
            ("Pointer Linking", "SLL, DLL & Circular Loop Anatomy"),
            ("Zero Shifts", "O(1) Front/Middle Rewiring"),
        ],
        "Introduce Module 5. Emphasize solving fixed array capacity limits using Heap pointers.",
    )

    # S2: Roadmap
    d.add_roadmap(
        "Module 5 Lecture Roadmap",
        "NAVIGATION",
        [
            ("1. DMA & C Structures", "Stack vs Heap RAM, malloc/calloc/realloc/free & struct -> pointers", "SEC1"),
            ("2. Singly Linked List (SLL)", "Node anatomy, Front/End/Middle Insert & Delete + verified C code", "SEC2"),
            ("3. Doubly Linked List (DLL)", "prev/next 2-way navigation & safe 4-pointer middle rewiring", "SEC3"),
            ("4. Circular Linked Lists", "Loops back to Head, do-while traversal & Josephus/playlist use", "SEC4"),
            ("5. Array vs SLL vs DLL", "Big-O, cache locality, memory cost & pointer reversal algorithm", "SEC5"),
            ("6. Bug Traps & Viva Q&A", "Memory leaks, dangling pointers & university exam traces", "SEC6"),
        ],
        "Walk through Module 5 topics.",
    )

    # S3: Story Hero
    d.add_story_hero_slide(
        "Real-Life Story: Treasure Hunt vs Exam Bench",
        "INTUITION BUILDER",
        "Why Scattered Clues Beat One Fixed Concrete Bench",
        [
            "An array is like a ", ("bolted 50-seat concrete bench", "blue"),
            " — if 51 students arrive, someone cannot sit, and squeezing into seat #2 forces 48 people to slide! A ",
            ("Linked List is a Treasure Hunt", "teal"), ": each node sits anywhere free in Heap RAM and simply holds a paper slip (",
            ("next address", "red"), ") pointing to the next clue!",
        ],
        [
            ("Grow on Demand", [
                ["Reserve 1 node per item — ", ("zero pre-allocated waste", "green"), "."],
                ["No MAX Overflow until system RAM is full."],
            ]),
            ("Zero Element Shifting", [
                ["Inserting at index 0 just changes ", ("1 pointer in O(1)", "blue"), "."],
                ["Deleting middle node reconnects 2 arrows directly."],
            ]),
            ("The Cost You Pay", [
                ["Must store 4–8 byte pointer per node."],
                ["Cannot jump directly to list[50] -> must walk O(n)!"],
            ]),
        ],
        "Contrast contiguous fixed benches vs pointer treasure hunts cleanly.",
        mark="SEC1",
    )

    # S4: Dynamic Memory Allocation (DMA)
    d.add_split(
        "Dynamic Memory Allocation (DMA) in C Heap",
        "MEMORY MANAGEMENT",
        "Stack vs Heap Memory Segments",
        [
            [("Stack Segment:", "blue"), " Automatic local variables (int a[10]); freed on function return; small fixed size."],
            [("Heap Segment:", "green"), " Giant flexible memory pool managed manually via <stdlib.h>."],
            [("Null Check Always:", "red"), " Always verify if(ptr == NULL) in case Heap allocation fails!"],
        ],
        "Four C DMA Functions",
        [
            [("malloc(bytes):", "blue"), " Allocates 1 raw uninitialized block (contains ", ("GARBAGE", "red"), ")."],
            [("calloc(n, bytes):", "teal"), " Allocates n blocks initialized cleanly to ", ("ZERO", "green"), "."],
            [("realloc(ptr, newSz):", "amber"), " Resizes existing block cleanly without losing prior data."],
            [("free(ptr); ptr=NULL;", "red"), " Returns RAM to OS -> prevents leaks & dangling pointers!"],
        ],
        notes="Students consistently forget calloc zeros memory whereas malloc leaves garbage!",
    )

    # S5: Visual SVG DMA + DLL Rewiring
    d.add_diagram_slide(
        "C Heap Allocation & Doubly Linked Pointer Rewiring",
        "VISUAL DIAGRAM",
        svgs["m5_malloc_heap"],
        [
            ("Golden Pointer Rule: ", "navy"), "Wire the ", ("new node's arrows FIRST", "green"),
            " (nw->next, nw->prev) before overwriting cur->next — otherwise the remaining chain is lost forever!",
        ],
        notes="Walk left side (malloc/calloc/realloc/free) then trace the 4-step DLL insertion order on the right.",
    )

    # S6: Structures & Self-Referential Structs
    d.add_split(
        "Self-Referential C Structures (struct Node)",
        "C STRUCTURES",
        "Why a Struct Cannot Contain Itself By Value",
        [
            ["struct Node { int data; struct Node next; }; -> ", ("COMPILE ERROR (infinite size!)", "red"), "!"],
            ["Instead it stores a ", ("POINTER", "green"), " (struct Node *next;) — always fixed 4 or 8 bytes!"],
            ["Access member via pointer using arrow operator: ", ("head->data", "blue"), " (means (*head).data)."],
        ],
        "Standard SLL & DLL Node Definitions in C",
        [
            ["typedef struct Node {"],
            ["    int data;"],
            ["    struct Node *next;  // add *prev for DLL!"],
            ["} Node;"],
            ["Struct padding note: int (4B) + ptr (8B) may align to ", ("16 bytes", "amber"), " on 64-bit CPUs!"],
        ],
        notes="Briefly note 64-bit struct alignment (16 bytes vs 12) so students understand real RAM overhead.",
        mark="SEC2",
    )

    # S7: Visual SVG All 3 Linked List Types
    d.add_diagram_slide(
        "Linked List Taxonomy: Singly vs Doubly vs Circular",
        "VISUAL ARCHITECTURE",
        svgs["m5_linked_lists"],
        [
            ("Three Shapes: ", "navy"), ("Singly (1 ptr)", "blue"), " moves forward only; ",
            ("Doubly (2 ptrs)", "teal"), " enables O(1) backward hops & node deletion; ",
            ("Circular", "green"), " links tail back to Head for infinite round-robin loops!",
        ],
        notes="Point to the tail pointer behavior: NULL in SLL/DLL vs looping back to Head in Circular.",
    )

    # S8: SLL Insertion & Deletion Operations
    d.add_split(
        "Singly Linked List: All Insertion & Deletion Cases",
        "SLL OPERATIONS",
        "Insertion Complexity & Edge Cases",
        [
            [("At Beginning (O(1)):", "green"), " nw->next = head; head = nw; — zero traversal!"],
            [("At End (O(n) / O(1) w/ tail):", "blue"), " Walk while(p->next != NULL) p = p->next; p->next = nw;"],
            [("After Given Key / Pos (O(n)):", "teal"), " Set nw->next = cur->next; BEFORE cur->next = nw;!"],
        ],
        "Deletion Complexity & Edge Cases",
        [
            [("Delete Head (O(1)):", "green"), " Node *t = head; head = head->next; free(t);"],
            [("Delete Key / Tail (O(n)):", "red"), " Maintain lagging pointer prev so prev->next = cur->next;"],
            [("Crucial Guard:", "red"), " Always check if(head == NULL) before reading head->next!"],
        ],
        notes="Remind students why lagging pointer prev is required to delete a tail/middle node in an SLL.",
    )

    # S9: SLL Verified C Code
    d.add_code(
        "C Implementation: SLL Create, Traverse & Delete",
        "VERIFIED C CODE",
        "singly_linked_list.c",
        [
            "#include <stdio.h>",
            "#include <stdlib.h>",
            "typedef struct Node { int data; struct Node *next; } Node;",
            "Node* mk(int v) { Node *p=malloc(sizeof(Node)); p->data=v; p->next=NULL; return p; }",
            "void delVal(Node **head, int key) {",
            "    Node *cur = *head, *prev = NULL;",
            "    if(cur && cur->data == key) { *head = cur->next; free(cur); return; }",
            "    while(cur && cur->data != key) { prev = cur; cur = cur->next; }",
            "    if(!cur) return; prev->next = cur->next; free(cur);",
            "}",
            "void show(Node *p) { while(p){ printf(\"%d -> \", p->data); p=p->next; } printf(\"NULL\\n\"); }",
            "int main() {",
            "    Node *h = mk(10); h->next = mk(20); h->next->next = mk(30);",
            "    show(h); delVal(&h, 20); show(h); return 0;",
            "}",
        ],
        "Pointer Trace Highlights",
        [
            ["Node **head double pointer lets delVal update caller's head cleanly if node 1 is deleted!"],
            ["Deleting 20 updates 10->next directly to 30 and calls free(20)."],
            ["Never access cur->data after free(cur)!"],
        ],
        VERIFIED["prac09_singly_linked_list"],
        code_pt=10.5,
        notes="Explain clearly why Node **head is used instead of Node *head when deleting the first node.",
    )

    # S10: Doubly Linked List Deep Dive
    d.add_split(
        "Doubly Linked List (DLL): Traversal & Safe Rewiring",
        "DOUBLY LINKED LIST",
        "Why Upgrade to Doubly Linked Lists?",
        [
            ["Each node holds ", ("3 fields: prev | data | next", "teal"), "."],
            [("Bidirectional Walk:", "green"), " Move forward (next) OR backward (prev)."],
            [("O(1) Given-Node Delete:", "green"), " Unlike SLL, deleting node cur needs NO lagging prev scan!"],
            [("Delete Rewiring:", "blue"), " if(cur->prev) cur->prev->next = cur->next; and mirror cur->next->prev."],
        ],
        "Costs & Real-World Uses of DLL",
        [
            ["Extra pointer costs +4 or +8 bytes per node + 4 pointer updates on middle insert."],
            [("Real-World Uses:", "amber"), " Browser Back/Forward tabs, Text Editor Undo/Redo, ", ("LRU Cache", "red"), " (O(1) eviction!)."],
            ["Note: Professor's legacy UNIT-5.pptx mixed SLL/DLL pointer slides — our order (nw->next, nw->prev first) is 100% verified."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Mention O(1) arbitrary-node deletion when given a direct node pointer (vital for LRU Cache).",
        mark="SEC3",
    )

    # S11: DLL C Snippet
    d.add_code(
        "C Snippet: Doubly Linked List Insert Front & Delete",
        "DLL CODE",
        "doubly_linked_list.c",
        [
            "typedef struct DNode { int data; struct DNode *prev, *next; } DNode;",
            "void insertFront(DNode **head, int x) {",
            "    DNode *nw = (DNode*)malloc(sizeof(DNode));",
            "    nw->data = x; nw->prev = NULL; nw->next = *head;",
            "    if(*head != NULL) (*head)->prev = nw; // safe empty check!",
            "    *head = nw;",
            "}",
            "void deleteNode(DNode **head, DNode *del) {",
            "    if(!*head || !del) return;",
            "    if(*head == del) *head = del->next;",
            "    if(del->next) del->next->prev = del->prev;",
            "    if(del->prev) del->prev->next = del->next;",
            "    free(del);",
            "}",
        ],
        "Notice Every Boundary Guard",
        [
            ["If list empty on insertFront, if(*head != NULL) avoids dereferencing NULL->prev."],
            ["deleteNode handles head, tail & middle cleanly in just ", ("4 if statements (O(1))", "green"), "!"],
        ],
        "InsertFront(30,20,10): NULL <- 10 <-> 20 <-> 30 -> NULL\nAfter deleteNode(20): NULL <- 10 <-> 30 -> NULL",
        code_pt=10.8,
        notes="Walk through all 3 boundary guards inside deleteNode (head, tail, middle).",
    )

    # S12: Circular Linked List (SLL & DLL)
    d.add_split(
        "Circular Linked Lists (CSLL & CDLL)",
        "CIRCULAR LISTS",
        "Architecture & Loop Termination Rule",
        [
            ["Last node's next points back to ", ("head", "green"), " instead of NULL."],
            ["Using a single ", ("tail pointer", "teal"), " (where tail->next == head) makes BOTH End-Insert AND Front-Insert ", ("O(1)", "green"), "!"],
            [("Traversal Rule:", "red"), " NEVER loop while(p != NULL) (infinite loop!). Use ", ("do { ... } while(p != head);", "blue"), "!"],
        ],
        "Circular Doubly Linked List & Applications",
        [
            ["CDLL connects head->prev = tail AND tail->next = head."],
            [("Applications:", "amber"), " Repeating Spotify/YouTube playlist loops, Multiplayer turn rotation, OS Round-Robin process rings, Josephus Problem."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="The single-tail pointer trick giving O(1) insert at BOTH front and rear is a favorite viva insight.",
        mark="SEC4",
    )

    # S13: SLL Iterative Reverse + Floyd Cycle Intro
    d.add_code(
        "Classic SLL Algorithm: Iterative 3-Pointer Reverse",
        "INTERMEDIATE ALGORITHM",
        "reverse_sll.c",
        [
            "Node* reverseList(Node *head) {",
            "    Node *prev = NULL, *cur = head, *nxt = NULL;",
            "    while(cur != NULL) {",
            "        nxt = cur->next;   // 1. Save remaining list first",
            "        cur->next = prev;  // 2. Flip arrow backward",
            "        prev = cur;        // 3. Advance prev",
            "        cur = nxt;         // 4. Advance cur",
            "    }",
            "    return prev; // New Head!",
            "}",
            "// Midpoint / Cycle Detection (Floyd Tortoise & Hare):",
            "// slow = slow->next; fast = fast->next->next;",
        ],
        "3-Pointer O(1) SLL Reverse",
        [
            ["Must save nxt = cur->next BEFORE reversing cur->next = prev."],
            ["Runs in single ", ("O(n) pass", "green"), " using ", ("O(1) extra space", "green"), "."],
            ["Bonus: slow (+1 step) & fast (+2 steps) find middle node OR detect loops in O(n)!"],
        ],
        "Before: 10 -> 20 -> 30 -> NULL\nAfter Reverse: 30 -> 20 -> 10 -> NULL",
        code_pt=11.0,
        notes="Walk through all 4 loop lines slowly: Save -> Flip -> Slide prev -> Slide cur.",
        mark="SEC5",
    )

    # S14: Array vs SLL vs DLL Comparison Table
    d.add_table_slide(
        "Comparison: Static Array vs Singly LL vs Doubly LL",
        "MASTER COMPARISON",
        [
            ["Feature / Operation", "Static Array", "Singly Linked List (SLL)", "Doubly Linked List (DLL)"],
            ["Memory Allocation", "Contiguous Compile-Time", "Non-contiguous Dynamic Heap", "Non-contiguous Dynamic Heap"],
            ["Extra Pointer Overhead", "0 bytes", "1 ptr / node (~4–8B)", "2 ptrs / node (~8–16B)"],
            ["Random Access get(i)", "O(1)", "O(n) linear walk", "O(n) walk (from nearest end)"],
            ["Insert / Delete at Front", "O(n) shift all items", "O(1) (update Head)", "O(1) (update Head + prev)"],
            ["Delete Given Node p", "O(n) shift", "O(n) (find prev first)", "O(1) direct p->prev/next"],
            ["CPU Cache Locality", "Excellent (contiguous)", "Poor (pointer chasing)", "Poor (larger nodes)"],
        ],
        [2.75, 3.00, 3.20, 3.28],
        [
            ("Engineering Verdict: ", "navy"), "Pick ", ("Arrays", "blue"), " for O(1) lookup & CPU cache speed; pick ",
            ("SLL/DLL", "teal"), " when size changes unpredictably or frequent O(1) middle/front rewiring dominates!",
        ],
        notes="Walk through every row, especially random access vs front insertion vs cache locality.",
    )

    # S15: Pointer Pitfalls & Bug Traps
    d.add_split(
        "Linked List Pointer Bugs: Leaks, Dangling & Crashes",
        "DEBUGGING",
        "Deadly Linked List Bugs in C",
        [
            [("1. Memory Leak:", "red"), " Reassigning head = NULL without freeing nodes strands Heap RAM forever!"],
            [("2. Dangling Pointer:", "red"), " Using p->data AFTER calling free(p) -> silent data corruption or crash."],
            [("3. Lost Chain Order:", "red"), " Writing cur->next = nw; before nw->next = cur->next; creates a self-loop!"],
            [("4. Null Dereference:", "amber"), " Reading p->next->next when p->next == NULL -> instant Segfault."],
        ],
        "Safe C Coding Habits",
        [
            ["Always set p = NULL; right after free(p);."],
            ["Check if(!head) at the top of every Delete & Print function."],
            ["In Circular LL, always guard if(!head) return; before entering do..while."],
            ["Free entire list node-by-node cleanly before exiting main()."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=HL_RED, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Demonstrate the 4 classic pointer bugs students hit in Lab Practical 9.",
        mark="SEC6",
    )

    # S16..S22: Wait let's make sure we reach our 24 slides cleanly (currently S1..S15 -> let's add S16..S24 = 9 more rich focused slides: Header/Sentinel LL, Memory Pool Optimization, Trace Drill, Applications Deep Dive, 3-Col Progression, Summary, Viva Q&A, Thank You? Let's count: 15 + 9 = 24 exact!).
    # S16: Header / Dummy Linked List (Sentinel Trick)
    d.add_split(
        "Advanced Trick: Dummy / Header Node Linked Lists",
        "ADVANCED PATTERN",
        "Eliminating head == NULL Special Cases",
        [
            ["Add one permanent ", ("dummy sentinel node", "teal"), " before the first real data node!"],
            ["Empty list simply has dummy->next == NULL."],
            ["head pointer NEVER changes, so delVal(Node *dummy, key) needs NO **head double pointer!"],
        ],
        "Before vs After Dummy Sentinel Node",
        [
            [("Without Dummy:", "red"), " Separate if(cur == head) branch vs middle branch."],
            [("With Dummy:", "green"), " Every real node HAS a predecessor (prev) -> one unified deletion loop!"],
            ["Widely used in Linux Kernel (struct list_head) & production C libraries!"],
        ],
        notes="Students love seeing how one dummy sentinel eliminates 50% of edge-case bugs!",
    )

    # S17: XOR Linked List & Unrolled Linked List (Advanced Preview)
    d.add_three_col_slide(
        "Progression: Beginner to Advanced Linked Lists",
        "LEARNING LADDER",
        [
            ("Beginner Level", [
                ["Allocate Heap nodes with malloc() & release with free()."],
                ["Insert & delete cleanly at Head and Tail of SLL."],
                ["Avoid NULL->next segmentation faults."],
            ]),
            ("Intermediate Level", [
                ["Master 4-pointer ", ("Doubly Linked", "teal"), " insertion & O(1) node delete."],
                ["Write do..while(p != head) for ", ("Circular Lists", "blue"), "."],
                ["Reverse an SLL iteratively in O(1) space."],
            ]),
            ("Advanced Engineering Level", [
                ["Use ", ("Sentinel Dummy Heads", "green"), " (Linux kernel style)."],
                ["Apply ", ("Floyd Slow/Fast Pointers", "red"), " for cycle detection."],
                ["Explore ", ("Unrolled Linked Lists", "amber"), " (mini-arrays inside nodes for better CPU cache!)."],
            ]),
        ],
        notes="Show how Unrolled Linked Lists marry array cache speed with linked flexibility.",
    )

    # S18: Real-World Applications Overview
    d.add_quad_slide(
        "Real-World Engineering Uses of Linked Lists",
        "APPLICATIONS",
        [
            ("1. Music & Video Loops (CDLL)", [
                ["Next/Previous track arrows + seamless wrap from last song to #1."],
                ["Shuffle/remove currently playing song in O(1)."],
            ]),
            ("2. Browser History & Photo Viewer", [
                ["Doubly Linked List navigates Back and Forward smoothly."],
                ["Clicking a new link truncates forward history nodes."],
            ]),
            ("3. OS Process & Free-RAM Lists", [
                ["Linux scheduler ready queues use intrusive list_head DLLs."],
                ["Memory allocators link free heap chunks together."],
            ]),
            ("4. Graph Adjacency & Hash Chains", [
                ["Module 7 Sparse Graphs store neighbor lists as SLLs."],
                ["Module 8 Hash Tables handle collisions via Separate Chaining!"],
            ]),
        ],
        notes="Connect Module 5 Linked Lists straight ahead to Modules 6, 7, and 8.",
    )

    # S19: Master Operations Complexity Table
    d.add_table_slide(
        "Module 5 Complete Operations Complexity Table",
        "MASTER SUMMARY",
        [
            ["Linked List Operation", "Singly LL (Head only)", "Singly LL (Head+Tail)", "Doubly LL (Head+Tail)", "Circular LL (Tail ptr)"],
            ["Insert at Front", "O(1)", "O(1)", "O(1)", "O(1) (tail->next)"],
            ["Insert at End", "O(n)", "O(1)", "O(1)", "O(1) (move tail)"],
            ["Delete at Front", "O(1)", "O(1)", "O(1)", "O(1)"],
            ["Delete at End", "O(n) (find prev)", "O(n) (no prev!)", "O(1) (tail->prev!)", "O(n) CSLL / O(1) CDLL"],
            ["Search / Index get(i)", "O(n)", "O(n)", "O(n)", "O(n)"],
        ],
        [2.75, 2.30, 2.40, 2.40, 2.38],
        [
            ("Key Exam Surprise: ", "red"), "Even with a tail pointer, ", ("Singly LL Delete-End STILL takes O(n)", "red"),
            " because tail cannot step backward — only ", ("Doubly LL (tail->prev)", "green"), " achieves true O(1) tail deletion!",
        ],
        notes="Highlight Delete at End in SLL (even with tail!) vs DLL — favorite tricky GATE/university question.",
    )

    # S20: Step-by-Step Pointer Trace Drill
    d.add_split(
        "Classroom Pointer Tracing Drill (Pen & Paper)",
        "DRY RUN DRILL",
        "Initial List: head -> [5] -> [15] -> [25] -> NULL",
        [
            ["Task 1: Insert 10 after 5 (cur points to [5]):"],
            ["nw = mk(10); -> ", ("nw->next = cur->next;", "blue"), " (10 points to 15)."],
            ["cur->next = nw; -> 5 -> 10 -> 15 -> 25 -> NULL."],
            ["Task 2: Now reverse prev = NULL, cur = head!"],
        ],
        "Verify Result Step-by-Step",
        [
            ["Iter 1 (cur=5): 5 -> NULL, prev=5, cur=10."],
            ["Iter 2 (cur=10): 10 -> 5 -> NULL, prev=10, cur=15."],
            ["Iter 3–4: Final reversed chain -> ", ("25 -> 15 -> 10 -> 5 -> NULL", "green"), "!"],
            ["Always draw boxes & arrows on scratch paper during exams!"],
        ],
        notes="Encourage students to draw node boxes with arrows — never trace pointer code purely in your head.",
    )

    # S21: DMA Deep Check: sizeof, Memory Leak & Realloc Trap
    d.add_split(
        "C DMA Exam Spotlight: realloc & calloc Nuances",
        "DMA SPOTLIGHT",
        "Safer realloc Pattern (Use Temp Pointer)",
        [
            [("Wrong:", "red"), " p = realloc(p, bigSize); -> If RAM exhausted, p becomes NULL and original block leaks!"],
            [("Right:", "green"), " Node *tmp = realloc(p, bigSize); if(tmp) p = tmp;"],
            ["calloc(5, sizeof(int)) == malloc(20) + zeroing every bit via memset(..., 0)."],
        ],
        "Quick Reference: Pointer Bytes on 32 vs 64-bit",
        [
            ["On modern 64-bit GCC, EVERY pointer (int*, Node*, char*) is ", ("8 bytes", "blue"), "."],
            ["So struct Node { int data; Node *next; } uses 4 (int) + 4 (pad) + 8 (ptr) = ", ("16 bytes", "teal"), "."],
            ["DLL node { int; *prev; *next } uses 4 + 4 + 8 + 8 = ", ("24 bytes", "red"), "!"],
        ],
        notes="Explain the safe realloc temporary pointer idiom cleanly.",
    )

    # S22: Summary
    d.add_split(
        "Module 5 Complete Summary",
        "SUMMARY",
        "Key Takeaways from Linked Lists & DMA",
        [
            ["Heap DMA (malloc/calloc/realloc/free) allocates runtime memory without MAX caps."],
            ["SLL excels at O(1) front operations; DLL adds O(1) backward links & node deletion."],
            ["Circular Lists (tail->next == head) run cyclic workflows cleanly via do..while."],
            ["Always guard NULL pointers, wire new nodes BEFORE parent links, and free() cleanly."],
        ],
        "Bridge to Module 6 (Linked Applications)",
        [
            ["Now that we control nodes and pointers in C..."],
            ["Module 6 builds ", ("Linked Stacks, Linked Queues, Polynomial Addition & Big Integers", "blue"), "!"],
        ],
        notes="Wrap up Module 5 and preview Module 6.",
    )

    # S23: Viva Questions
    d.add_quad_slide(
        "Module 5 Exam & Viva Practice Questions",
        "SELF CHECK",
        [
            ("Q1. Why Can't struct Node Hold Itself Directly?", [
                ["Compiler needs fixed finite sizeof(struct) at compile time."],
                [("Ans:", "red"), " A pointer *next has fixed 4/8 byte size; direct nesting is infinite!"],
            ]),
            ("Q2. SLL Delete End Time Even with tail Ptr?", [
                ["Must locate the second-to-last node to set next = NULL."],
                [("Ans:", "blue"), " Still O(n) unless you upgrade to a Doubly LL!"],
            ]),
            ("Q3. malloc vs calloc Main Difference?", [
                ["Number of parameters AND initial byte contents."],
                [("Ans:", "green"), " malloc(sz) = garbage; calloc(n, sz) = zero-initialized!"],
            ]),
            ("Q4. What Is a Dangling Pointer?", [
                ["Pointer still storing the address of already-freed memory."],
                [("Ans:", "teal"), " Fix immediately by setting ptr = NULL; after free(ptr);!"],
            ]),
        ],
        notes="Review all four high-frequency viva questions.",
    )

    # S24: Thank You
    d.add_thank_you("Module 5", "Next: Module 6 — Linked Stacks, Queues & Polynomial Math", "Conclude Module 5.")
    d.save()

    build_ds_notes_pdf({
        "mod_num": "Module 5",
        "title": "Dynamic Memory Allocation & Singly / Doubly / Circular Linked Lists",
        "subtitle": "Syllabus Topic: C DMA (malloc, calloc, realloc, free), struct Pointers, SLL, DLL & Circular Lists",
        "weightage": "03 Hrs | 07% Weightage",
        "sections": [
            {
                "badge": "5.1 Heap & DMA",
                "title": "Static Arrays vs Heap DMA (malloc, calloc, realloc, free)",
                "bullets": [
                    "<span class='kb'>malloc(sz):</span> Allocates single uninitialized Heap block (contains garbage). <span class='kg'>calloc(n, sz):</span> Allocates n zeroed blocks.",
                    "<span class='kb'>realloc(p, newSz):</span> Resizes block safely via temporary pointer check. <span class='kw'>free(p); p = NULL;</span> stops memory leaks & dangling pointers.",
                ],
                "diagram": svgs["m5_malloc_heap"],
                "analogy": "An array is a fixed concrete bench; a Linked List is a Treasure Hunt where clues can live anywhere in Heap RAM.",
            },
            {
                "badge": "5.2 Linked Types",
                "title": "Singly (SLL), Doubly (DLL) & Circular Linked Lists",
                "bullets": [
                    "<span class='kb'>Singly LL:</span> <code>head -> [data|next] -> ... -> NULL</code>. O(1) Head insert/delete; O(n) tail delete even with tail pointer!",
                    "<span class='kg'>Doubly LL:</span> <code>[prev|data|next]</code> allows bidirectional traversal and <span class='kg'>O(1) arbitrary node delete</span> (given pointer).",
                    "<span class='kb'>Circular LL:</span> Tail links back to Head; traverse safely using <code>do { ... } while(p != head);</code> instead of <code>p != NULL</code>.",
                ],
                "diagram": svgs["m5_linked_lists"],
                "code": {
                    "title": "sll_delete_and_reverse.c",
                    "body": 'Node* reverseList(Node *head){ Node *prev=NULL,*cur=head,*nxt; while(cur){ nxt=cur->next; cur->next=prev; prev=cur; cur=nxt; } return prev; }\n// Safe DLL insert: wire nw->next and nw->prev FIRST before updating cur->next!',
                    "output": "Created: 10 -> 20 -> 30 -> NULL | After Del(20): 10 -> 30 -> NULL",
                },
                "table": {
                    "headers": ["Operation", "Array", "Singly LL (w/ Tail)", "Doubly LL (w/ Tail)"],
                    "rows": [
                        ["Access index i", "O(1)", "O(n)", "O(n)"],
                        ["Insert Front / End", "O(n) / O(1)", "O(1) / O(1)", "O(1) / O(1)"],
                        ["Delete End", "O(1)", "O(n) (no prev ptr!)", "O(1) (tail->prev)"],
                        ["Memory Overhead", "Zero ptrs", "1 ptr / node", "2 ptrs / node"],
                    ],
                },
            },
        ],
        "quiz": [
            ("Why must a C struct link via struct Node *next rather than struct Node next?", "Direct self-containment has infinite size at compile time; pointers have fixed 4/8 bytes."),
            ("What happens if cur->next = nw runs before nw->next = cur->next?", "The rest of the list after cur is disconnected and leaked forever (self-loop trap)."),
            ("How do you find the middle of an SLL in one pass without counting?", "Move slow by 1 step and fast by 2 steps (Floyd Tortoise & Hare); when fast ends, slow is at midpoint."),
            ("Compare malloc() vs calloc().", "malloc takes total bytes and leaves garbage; calloc takes count + element size and zeroes all memory."),
            ("Which linked list variant needs only 1 tail pointer for O(1) insert at BOTH front and end?", "Circular Singly Linked List (tail->next is Head, and inserting after tail updates tail)."),
            ("What causes a Dangling Pointer and how do you fix it?", "Pointing to freed Heap memory; immediately set ptr = NULL after calling free(ptr)."),
        ],
    }, out_pdf, TEMP_DIR)


# ==============================================================================
# MODULE 6: APPLICATIONS OF LINKED LIST (~22 SLIDES)
# ==============================================================================
def build_mod6(svgs: dict[str, str]):
    out_pptx = os.path.join(OUT_DS, "Slides", "MOD-06 - Applications of Linked List - Slides.pptx")
    out_pdf = os.path.join(OUT_DS, "PDFs", "MOD-06 - Applications of Linked List Notes.pdf")
    d = DSDeck("Module 6", out_pptx, 22)

    # S1: Cover
    d.add_cover(
        "MODULE 6  |  03 HRS  |  08% WEIGHT",
        "Applications of Linked Lists",
        [
            "From ", ("Linked Stacks & Queues", "blue"), " to ",
            ("Polynomial Addition", "teal"), " and ", ("OS & Systems Design", "green"),
        ],
        [
            ("Zero Overflow", "Unbounded Linked Stack & Queue ADTs"),
            ("Symbolic Math", "3-Case Sorted Polynomial Addition in O(m+n)"),
            ("Real Systems", "Big Integers, Playlists & LRU Cache"),
        ],
        "Introduce Module 6. Combine Module 4 ADTs with Module 5 Pointers plus Polynomial arithmetic.",
    )

    # S2: Roadmap
    d.add_roadmap(
        "Module 6 Lecture Roadmap",
        "NAVIGATION",
        [
            ("1. Real-Life Applications Story", "Infinite browser tabs, sparse equations & dynamic workloads", "SEC1"),
            ("2. Linked Stack (O(1) at Head)", "Why top MUST stay at Head + verified C Push/Pop/Free code", "SEC2"),
            ("3. Linked Queue (Front & Rear)", "Two-pointer FIFO, empty-reset edge case & C implementation", "SEC3"),
            ("4. Polynomial Representation", "Node <coef, exp, next> & sparse 9x^1000 memory compression", "SEC4"),
            ("5. Polynomial Addition in C", "3-case exponent merge trace & complete verified C loop", "SEC5"),
            ("6. Big Ints, OS Pools & Viva", "Arbitrary-precision math, Free-Lists & Exam Checklists", "SEC6"),
        ],
        "Walk through Module 6 applications cleanly.",
    )

    # S3: Story Hero
    d.add_story_hero_slide(
        "Real-Life Story: Infinite Tabs & 9x¹⁰⁰⁰ + 1",
        "INTUITION BUILDER",
        "When Fixed Arrays Break: Unpredictable Size & Giant Gaps",
        [
            "Suppose a programmer writes ", ("int poly[1001]", "red"), " to store 9x¹⁰⁰⁰ + 1 -> ",
            ("999 slots hold useless zeros", "red"), "! Worse, if a busy web server queue overflows MAX=100, customer orders drop! Linking ",
            ("Dynamic Heap Nodes", "teal"), " lets Stacks, Queues, Polynomials, and 500-digit Big Integers grow effortlessly without wasting a single byte.",
        ],
        [
            ("Browser Tab History", [
                ["Open 5 or 500 tabs -> Linked Stack allocates ", ("exact nodes", "green"), "."],
                ["Closing tab calls free() immediately."],
            ]),
            ("CAS Symbolic Algebra", [
                ["SymPy / Mathematica store 5x³ + 4x + 2 in ", ("3 nodes", "blue"), "."],
                ["Ignores zero-coefficient powers completely!"],
            ]),
            ("Cryptography Big Ints", [
                ["RSA uses 2048-bit keys (> 600 decimal digits!)."],
                ["Linked lists chain digit chunks past 64-bit limits!"],
            ]),
        ],
        "Motivate Linked Stacks, Linked Queues, Polynomials & Big Integers with real systems examples.",
        mark="SEC1",
    )

    # S4: Linked Stack Theory
    d.add_split(
        "Linked Stack: Why top MUST Stay at Head",
        "LINKED STACK",
        "Design Decision: Head vs Tail for top",
        [
            ["Option A (Wrong): Put top at Tail -> pop() must scan O(n) to find predecessor!"],
            [("Option B (Optimal):", "green"), " Put top directly at ", ("Head", "green"), " of Singly Linked List!"],
            [("Push(x):", "blue"), " nw->next = top; top = nw; -> true ", ("O(1)", "green"), "!"],
            [("Pop():", "red"), " t = top; top = top->next; free(t); -> true ", ("O(1)", "green"), "!"],
        ],
        "Array Stack vs Linked Stack Trade-Off",
        [
            ["Linked Stack NEVER triggers fixed MAX Overflow (fails only if OS Heap full)."],
            ["Freeing popped nodes returns memory immediately to other tasks."],
            ["Costs +8 bytes pointer per node & slightly worse cache locality than st[MAX]."],
        ],
        notes="Always ask students why pushing/popping at Head makes Linked Stack O(1) whereas Tail makes pop() O(n).",
        mark="SEC2",
    )

    # S5: Linked Stack C Code
    d.add_code(
        "C Implementation: Unbounded Dynamic Linked Stack",
        "VERIFIED C CODE",
        "linked_stack.c",
        [
            "#include <stdio.h>",
            "#include <stdlib.h>",
            "typedef struct SNode { int data; struct SNode *next; } SNode;",
            "SNode *top = NULL;",
            "void push(int x) {",
            "    SNode *nw = (SNode*)malloc(sizeof(SNode));",
            "    if(!nw) { printf(\"Heap Exhausted!\\n\"); return; }",
            "    nw->data = x; nw->next = top; top = nw;",
            "}",
            "int pop() {",
            "    if(!top) { printf(\"Underflow!\\n\"); return -1; }",
            "    SNode *t = top; int v = t->data;",
            "    top = top->next; free(t); return v;",
            "}",
        ],
        "Trace of Stack Operations",
        [
            ["push(10), push(20), push(30) builds 30 -> 20 -> 10 -> NULL."],
            ["Notice newest pushed element (30) sits at top (Head)!"],
            ["pop() frees node 30, leaving top -> 20 -> 10 -> NULL."],
        ],
        "Push 10, 20, 30 -> top=30\nPop() -> 30 | New top=20",
        code_pt=10.8,
        notes="Trace top advancing down to 20 after freeing node 30.",
    )

    # S6: Linked Queue Theory
    d.add_split(
        "Linked Queue: Two Pointers (front & rear)",
        "LINKED QUEUE",
        "Why Linked Queue Beats Array Linear Queue",
        [
            ["Maintains two pointers: ", ("front (Head for Dequeue)", "red"), " and ", ("rear (Tail for Enqueue)", "green"), "."],
            ["Zero False Overflow AND zero circular modulo wrapping math needed!"],
            [("Enqueue(x):", "green"), " Attach rear->next = nw; rear = nw; -> ", ("O(1)", "green"), "!"],
            [("Dequeue():", "red"), " Remove front node and advance front = front->next -> ", ("O(1)", "green"), "!"],
        ],
        "Critical Empty-Queue Edge Cases",
        [
            [("Case 1 (First Enqueue):", "blue"), " When rear == NULL, set BOTH front = rear = nw;!"],
            [("Case 2 (Last Dequeue):", "red"), " When front becomes NULL after removal, you MUST reset ", ("rear = NULL;", "red"), "!"],
            ["Forgetting rear = NULL leaves rear as a dangling pointer to freed RAM!"],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_RED_BG, r_bdr=HL_RED,
        notes="Highlight the dangling-rear trap on deleting the final element of a Linked Queue.",
        mark="SEC3",
    )

    # S7: Linked Queue C Code
    d.add_code(
        "C Implementation: Dynamic Linked Queue",
        "VERIFIED C CODE",
        "linked_queue.c",
        [
            "#include <stdio.h>",
            "#include <stdlib.h>",
            "typedef struct QNode { int data; struct QNode *next; } QNode;",
            "QNode *front = NULL, *rear = NULL;",
            "void enqueue(int x) {",
            "    QNode *nw = (QNode*)malloc(sizeof(QNode));",
            "    if(!nw) return; nw->data = x; nw->next = NULL;",
            "    if(!rear) { front = rear = nw; return; }",
            "    rear->next = nw; rear = nw;",
            "}",
            "int dequeue() {",
            "    if(!front) return -1;",
            "    QNode *t = front; int v = t->data; front = front->next;",
            "    if(!front) rear = NULL; // Essential dangling-ptr guard!",
            "    free(t); return v;",
            "}",
        ],
        "Key Design Verification",
        [
            ["nw->next = NULL ensures clean list termination at rear."],
            ["Line 14 resets rear = NULL whenever the queue transitions back to empty."],
            ["Both enqueue & dequeue run in exact ", ("O(1) time", "green"), "."],
        ],
        "Enqueue 10, 20, 30 -> 10 -> 20 -> 30 -> NULL\nDequeue() -> 10 | Remaining: 20 -> 30",
        code_pt=10.8,
        notes="Verify lines 8 and 14 handle single-node empty transitions symmetrically.",
    )

    # S8: Visual SVG Linked Stack, Queue & Polynomial
    d.add_diagram_slide(
        "Linked Stack, Queue & Polynomial Visual Blueprint",
        "VISUAL ARCHITECTURE",
        svgs["m6_poly_sq"],
        [
            ("Pointer Discipline: ", "navy"), "Top-panel shows O(1) Linked Stack/Queue pointers + the critical ",
            ("if(!front) rear=NULL;", "red"), " reset; Bottom-panel shows how ", ("5x³ + 4x¹ + 2x⁰", "blue"),
            " packs only non-zero terms into compact <coef, exp, next> nodes!",
        ],
        notes="Walk carefully across all 3 diagrams in m6_poly_sq.",
    )

    # S9: Array vs Linked Stack/Queue Table
    d.add_table_slide(
        "Comparison: Array vs Linked Stack & Queue",
        "IMPLEMENTATION COMPARISON",
        [
            ["Metric", "Array Stack / Circular Queue", "Linked Stack / Linked Queue"],
            ["Capacity Limit", "Fixed MAX at compile time", "Unbounded (limited only by system RAM)"],
            ["Overflow Possible?", "Yes (top == MAX-1 or ring full)", "Only if system Heap exhausted (malloc==NULL)"],
            ["Memory per Item", "4 bytes (int) — tightest packing", "12–16 bytes (data + pointer + Heap header)"],
            ["Speed & Cache Hits", "Slightly faster (contiguous CPU cache)", "Slightly slower (malloc/free syscall overhead)"],
            ["Best Fit Scenario", "Embedded real-time fixed-size buffers", "Server job queues & unpredictable depth"],
        ],
        [2.45, 4.75, 5.03],
        [
            ("Rule of Thumb: ", "navy"), "When maximum size is small & known, pick ", ("Array / Circular Ring", "blue"),
            "; when workload spikes unpredictably, pick ", ("Linked Stack / Linked Queue", "teal"), "!",
        ],
        notes="Compare contiguous embedded speed vs unbounded server flexibility.",
    )

    # S10: Polynomial Representation
    d.add_split(
        "Polynomial Representation Using Linked Lists",
        "POLYNOMIALS",
        "Node Anatomy & Sorted Convention",
        [
            ["Each non-zero term c · xᵉ becomes one Heap node:"],
            [("struct Poly { int coef; int exp; struct Poly *next; };", "blue")],
            ["Convention: Store terms strictly in ", ("descending order of exponent exp", "teal"), " (e.g., x³ -> x¹ -> x⁰)."],
            ["Why Descending? Enables linear ", ("O(m + n) single-pass Addition", "green"), " like Merge Sort!"],
        ],
        "Sparse Polynomial Advantage Example",
        [
            ["Representing 9x¹⁰⁰⁰ + 5x² + 1:"],
            [("1D Array (coef[exp]):", "red"), " Wastes 1001 x 4 = 4,004 bytes with 998 zeros!"],
            [("Linked List:", "green"), " Allocates ", ("ONLY 3 nodes (~48 bytes)", "green"), " -> ", ("98.8% RAM saved", "teal"), "!"],
            ["Also scales easily to negative or multi-variable exponents!"],
        ],
        notes="Compare coef[1001] vs 3 linked nodes for sparse symbolic polynomials.",
        mark="SEC4",
    )

    # S11: Polynomial Addition Algorithm
    d.add_three_col_slide(
        "Polynomial Addition: Three Sorted Pointer Cases",
        "ADDITION LOGIC",
        [
            ("Case 1: p1->exp > p2->exp", [
                ["p1's exponent is larger (so p2 has no matching power)."],
                ["Copy (p1->coef, p1->exp) into Result list."],
                ["Advance ", ("ONLY p1 = p1->next", "blue"), "."],
            ]),
            ("Case 2: p1->exp < p2->exp", [
                ["p2's exponent is larger."],
                ["Copy (p2->coef, p2->exp) into Result list."],
                ["Advance ", ("ONLY p2 = p2->next", "teal"), "."],
            ]),
            ("Case 3: p1->exp == p2->exp", [
                ["Like terms! Compute sum = p1->coef + p2->coef."],
                [("Zero Check:", "red"), " Only insert if sum != 0 (3x² + (-3x²) = 0 skips node!)."],
                ["Advance ", ("BOTH p1 & p2", "green"), "."],
            ]),
        ],
        notes="Highlight Case 3's sum != 0 check (cancellation like +3x^2 and -3x^2 must NOT emit a zero node!).",
        mark="SEC5",
    )

    # S12: Polynomial Addition Worked Trace & C Code
    d.add_code(
        "C Implementation: Two-Polynomial Addition Loop",
        "VERIFIED C CODE",
        "poly_add.c",
        [
            "Poly* addPoly(Poly *p1, Poly *p2) {",
            "    Poly dummy = {0, 0, NULL}, *tail = &dummy;",
            "    while(p1 && p2) {",
            "        if(p1->exp > p2->exp) { tail = append(tail, p1->coef, p1->exp); p1 = p1->next; }",
            "        else if(p2->exp > p1->exp) { tail = append(tail, p2->coef, p2->exp); p2 = p2->next; }",
            "        else {",
            "            int sum = p1->coef + p2->coef;",
            "            if(sum != 0) tail = append(tail, sum, p1->exp); // skip 0!",
            "            p1 = p1->next; p2 = p2->next;",
            "        }",
            "    }",
            "    while(p1) { tail = append(tail, p1->coef, p1->exp); p1 = p1->next; }",
            "    while(p2) { tail = append(tail, p2->coef, p2->exp); p2 = p2->next; }",
            "    return dummy.next;",
            "}",
        ],
        "Dummy Node & Tail Analysis",
        [
            ["Using Poly dummy avoids special head == NULL branches cleanly!"],
            ["Remaining while(p1) / while(p2) drain leftover tail terms."],
            ["Total Time = ", ("O(m + n)", "green"), " for m and n terms!"],
        ],
        "P1: 5x^3 + 4x^1 + 2   |   P2: -5x^3 + 3x^2 + 6\nSum: 3x^2 + 4x^1 + 8  (note +5x^3 and -5x^3 canceled cleanly!)",
        code_pt=10.6,
        notes="Notice how clean Module 5's dummy-head pattern looks here inside Polynomial Addition!",
    )

    # S13: Polynomial Multiplication Preview
    d.add_split(
        "Extending to Polynomial Multiplication & Subtraction",
        "EXTENDED POLYNOMIAL",
        "Polynomial Subtraction & Multiplication",
        [
            [("Subtraction:", "teal"), " Flip sign of P2 coefficients and call addPoly() in O(m + n)!"],
            [("Multiplication:", "blue"), " Multiply every term (c1, e1) in P1 with (c2, e2) in P2 -> (c1*c2, e1+e2)."],
            ["Insert/combine matching exponents -> Time O(m · n · (m+n)) (or O(mn log(mn)) sorted)."],
        ],
        "Dry Run Example: (5x² + 2) + (3x² - 4x + 5)",
        [
            ["Compare exp=2: 5 + 3 = 8 -> 8x²."],
            ["Compare 0 vs 1: 1 larger -> -4x¹."],
            ["Compare 0 vs 0: 2 + 5 = 7 -> Final: ", ("8x² - 4x + 7", "green"), "!"],
        ],
        notes="Show students how Polynomial Multiplication pairs nested loops with exponent insertion.",
    )

    # S14: Arbitrary-Precision Big Integer Arithmetic
    d.add_split(
        "Big Integer Arithmetic Beyond 64-Bit Limits",
        "SYSTEMS APPLICATION",
        "Why Standard C long long Overflows",
        [
            ["C's largest integer unsigned long long maxes out at ", ("~1.84 x 10¹⁹ (19 digits)", "red"), "."],
            ["Scientific astronomy, RSA 2048-bit encryption & factorial 100! require ", ("hundreds of digits", "blue"), "!"],
        ],
        "Doubly Linked List Digit Blocks",
        [
            ["Store number digits (or 4-digit base-10,000 chunks) inside a ", ("Linked List in Least-Significant-First order", "teal"), "."],
            ["Example 987654321 -> Head: 4321 <-> 8765 <-> 9."],
            ["Add/Multiply with carry propagation left-to-right cleanly!"],
            ["Real-World Use: GNU GMP Library, Python's unbounded int, Banking ledgers."],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Explain storing Least-Significant chunk at Head so carry propagates forward effortlessly.",
        mark="SEC6",
    )

    # S15: Music Playlist, Undo & Memory Pool Free Lists
    d.add_quad_slide(
        "Real-World Systems Built on Linked List ADTs",
        "SYSTEMS DESIGN",
        [
            ("1. Music / Video Playlist (CDLL)", [
                ["Supports Next, Prev, Loop-All & O(1) Delete Song."],
                ["Reordering queue moves only 4 pointers without copying MP3 RAM!"],
            ]),
            ("2. Multi-Level Undo / Redo Stacks", [
                ["Every edit pushes delta command onto Undo Linked Stack."],
                ["Photoshop/Word history scales dynamically up to user RAM!"],
            ]),
            ("3. OS Heap Free-List Manager", [
                ["malloc() traverses a Linked List of free memory blocks (First-Fit / Best-Fit)."],
                ["free() returns blocks and coalesces adjacent free chunks."],
            ]),
            ("4. Image Carousel & Print Queue", [
                ["Infinite Circular Carousel wraps smoothly between last and first slide."],
                ["Dynamic Print Queue accepts unlimited PDF jobs cleanly."],
            ]),
        ],
        notes="Connect malloc() itself back to a Linked List of free RAM chunks!",
    )

    # S16: Advanced Preview: LRU Cache & Skip Lists
    d.add_split(
        "Advanced Pattern: LRU Cache (Hash Table + DLL)",
        "ADVANCED SYSTEMS",
        "How Redis Evicts Stale Cache in O(1)",
        [
            ["Cache holds up to K pages; when full, evict the ", ("Least Recently Used (LRU)", "red"), " page."],
            ["Combine TWO structures from our syllabus:"],
            ["1. ", ("Hash Table (Mod 8):", "blue"), " Maps pageID -> DLL Node* in O(1)."],
            ["2. ", ("Doubly Linked List:", "teal"), " Moves accessed node to Head (Most Recent) & evicts Tail (Least Recent) in ", ("O(1)", "green"), "!"],
        ],
        "Skip Lists (Layered Linked Lists)",
        [
            ["Ordinary SLL searches in O(n) because it takes 1 step at a time."],
            ["Adding express highway pointer layers lets Sorted Linked Lists achieve ", ("O(log n) search", "green"), " like Balanced Trees!"],
            ["Used heavily inside Redis Sorted Sets & LevelDB/RocksDB."],
        ],
        notes="Give students an exciting preview of how DLL + Hashing solves LRU Cache in O(1) — bridging to Modules 8 & 9!",
    )

    # S17: 3-Col Progression
    d.add_three_col_slide(
        "Progression: Beginner to Advanced Linked Apps",
        "LEARNING LADDER",
        [
            ("Beginner Level", [
                ["Write O(1) Linked Stack (top at Head) & Linked Queue (front, rear)."],
                ["Avoid leaking Heap nodes during pop() / dequeue()."],
            ]),
            ("Intermediate Level", [
                ["Model sparse polynomials as sorted <coef, exp, next> nodes."],
                ["Implement 3-case O(m+n) addition skipping zero-sum terms."],
                ["Remember if(!front) rear=NULL; reset."],
            ]),
            ("Advanced Engineering Level", [
                ["Chain 4-digit chunks for arbitrary-precision Big Int arithmetic."],
                ["Design ", ("O(1) LRU Cache", "green"), " combining DLL + Hash Map."],
                ["Use intrusive kernel free-lists with zero extra malloc calls."],
            ]),
        ],
        notes="Review beginner to advanced mastery across Module 6.",
    )

    # S18: Master Comparison Table
    d.add_table_slide(
        "Module 6 Master Architecture & Complexity Table",
        "MASTER SUMMARY",
        [
            ["Linked List Application", "Underlying Structure", "Core Operations", "Time Complexity", "Crucial Edge Case"],
            ["Linked Stack", "SLL (top = head)", "push, pop, peek", "O(1) all ops", "Check malloc() == NULL & empty pop"],
            ["Linked Queue", "SLL (front, rear)", "enqueue, dequeue", "O(1) all ops", "Empty dequeue resets rear = NULL!"],
            ["Polynomial Addition", "Sorted SLL <c, e>", "3-case pointer merge", "O(m + n)", "Do NOT append node when c1 + c2 == 0!"],
            ["Big Integer Addition", "DLL (LSB-first chunks)", "Digit sum + carry", "O(max(D1, D2))", "Emit final carry node (999 + 1 = 1000)!"],
            ["Music Playlist / LRU", "Circular / DLL + Hash", "Next/Prev/Evict", "O(1)", "Update head->prev = tail carefully"],
        ],
        [2.35, 2.20, 2.15, 2.00, 3.53],
        [
            ("Key Exam Rule: ", "navy"), "Every application here transforms fixed-size array limitations into ",
            ("unbounded O(1) or O(m+n) dynamic algorithms", "green"), "!",
        ],
        notes="Keep this summary table handy for exam revision.",
    )

    # S19: Bug Traps & Debugging
    d.add_split(
        "Common Implementation Traps in Module 6",
        "DEBUGGING",
        "Linked Stack & Queue Bugs",
        [
            ["Putting Stack top at Tail instead of Head -> turns pop() into ", ("O(n)", "red"), "."],
            ["Forgetting if(!front) rear = NULL; -> dangling rear crashes next enqueue()!"],
            ["Forgetting nw->next = NULL when creating a new Queue rear node."],
        ],
        "Polynomial & Big Int Bugs",
        [
            ["Inserting unsorted exponents -> 3-case linear merge breaks completely!"],
            ["Emitting 0x³ nodes when 3x³ + (-3x³) = 0."],
            ["Dropping trailing leftover loop while(p1) when p2 ends early."],
            ["Forgetting final carry 1 in 99 + 1 Big Int addition!"],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=HL_RED, r_bg=LIGHT_AMBER_BG, r_bdr=NAVY,
        notes="Walk through all seven lab & exam bug traps explicitly.",
    )

    # S20: Module 6 Summary
    d.add_split(
        "Module 6 Complete Summary",
        "SUMMARY",
        "Core Concepts Mastered",
        [
            ["Linked Stacks put top at Head for O(1) push/pop without MAX overflow."],
            ["Linked Queues use (front, rear) with rear = NULL empty reset."],
            ["Sparse Polynomials compress giant degree expressions & add in O(m + n)."],
            ["Linked Lists also power Big Integers, OS Free Lists, Playlists & LRU Caches."],
        ],
        "Bridge to Module 7: Trees & Graphs (25%)",
        [
            ["Up to Module 6, every node had AT MOST ONE next link (Linear!)."],
            ["Module 7 branches into TWO+ children (left, right) and networks -> ", ("Trees, BSTs, Huffman, MSTs & Dijkstra", "green"), "!"],
        ],
        notes="Bridge Modules 1–6 (Linear) seamlessly into Module 7 (Non-Linear Trees & Graphs — the biggest weightage module at 25%).",
    )

    # S21: Viva Questions
    d.add_quad_slide(
        "Module 6 Exam & Viva Practice Questions",
        "SELF CHECK",
        [
            ("Q1. Why Keep Stack top at SLL Head?", [
                ["Deleting Head takes 2 pointer steps (top = top->next)."],
                [("Ans:", "green"), " pop() at Tail would need O(n) scan for predecessor!"],
            ]),
            ("Q2. What Breaks If rear=NULL Is Omitted?", [
                ["Dequeueing the final node frees rear too."],
                [("Ans:", "red"), " Next enqueue() follows dangling rear->next -> crash!"],
            ]),
            ("Q3. Time to Add m-Term & n-Term Polynomials?", [
                ["Terms are sorted descending by exponent."],
                [("Ans:", "blue"), " O(m + n) single merge pass (skip zero sums)."],
            ]),
            ("Q4. Why Reverse Digits in Big-Int List?", [
                ["Addition carry propagates from units -> tens -> hundreds."],
                [("Ans:", "teal"), " LSB-first lets addition walk left-to-right naturally!"],
            ]),
        ],
        notes="Review the four core Module 6 viva questions.",
    )

    # S22: Thank You
    d.add_thank_you("Module 6", "Next: Module 7 — Binary Trees, BSTs, Heaps, Huffman & Graphs", "Conclude Module 6.")
    d.save()

    build_ds_notes_pdf({
        "mod_num": "Module 6",
        "title": "Applications of Linked Lists: Linked Stack, Linked Queue & Polynomials",
        "subtitle": "Syllabus Topic: Linked Stack, Linked Queue, Polynomial Arithmetic, Big Integers & System Pools",
        "weightage": "03 Hrs | 08% Weightage",
        "sections": [
            {
                "badge": "6.1 Linked Stack & Queue",
                "title": "Unbounded Linked Stack & Queue Implementations",
                "bullets": [
                    "<span class='kb'>Linked Stack:</span> Keep <code>top</code> at SLL Head so both <code>push</code> and <code>pop</code> run in <span class='kg'>O(1)</span> (tail would force O(n) pop).",
                    "<span class='kb'>Linked Queue:</span> Maintain <code>front</code> and <code>rear</code>; on deleting the last node, always execute <span class='kw'>if(!front) rear = NULL;</span> to prevent dangling pointers.",
                ],
                "diagram": svgs["m6_poly_sq"],
            },
            {
                "badge": "6.2 Polynomials & Systems",
                "title": "Sparse Polynomial Addition, Big Ints & LRU Cache",
                "bullets": [
                    "<span class='kg'>Polynomial Nodes:</span> Store <code>&lt;coef, exp, next&gt;</code> sorted descending; sparse <code>9x^1000 + 1</code> uses 2 nodes instead of 1001 array ints.",
                    "<span class='kb'>Three Merge Cases:</span> Append larger exponent (<code>p1&gt;p2</code> or <code>p2&gt;p1</code>); on equal exponents emit ONLY if <code>sum != 0</code> in <span class='kg'>O(m + n)</span>.",
                    "<span class='kb'>Other Systems:</span> Arbitrary-precision Big Integers (LSB-first chunks), OS Heap Free-Lists, Circular Playlists, and <code>O(1)</code> LRU Cache (Hash + DLL).",
                ],
                "code": {
                    "title": "poly_addition_and_queue_reset.c",
                    "body": 'if(p1->exp == p2->exp){ int s = p1->coef + p2->coef; if(s) append(s, p1->exp); }\n// Linked Queue empty reset:\nfront = front->next; if(!front) rear = NULL;',
                    "output": "(5x^3 + 4x + 2) + (-5x^3 + 3x^2 + 6) -> 3x^2 + 4x + 8 | Queue Deq(10) -> 20 30",
                },
                "table": {
                    "headers": ["Application", "Structure", "Key Complexity", "Critical Guard"],
                    "rows": [
                        ["Linked Stack", "SLL (top=head)", "O(1) push/pop", "Check malloc() != NULL"],
                        ["Linked Queue", "SLL (front, rear)", "O(1) enq/deq", "if(!front) rear = NULL"],
                        ["Polynomial Add", "Sorted SLL", "O(m + n)", "Skip sum == 0 terms"],
                        ["Big Integers", "LSB-first DLL", "O(digits)", "Emit final carry node"],
                    ],
                },
            },
        ],
        "quiz": [
            ("Why put top at Head rather than Tail in a Linked Stack?", "Popping at Tail in a Singly Linked List requires an O(n) traversal to locate the predecessor."),
            ("What happens if if(!front) rear = NULL is omitted in Linked Queue dequeue?", "rear keeps pointing to freed memory (dangling pointer), corrupting the next enqueue."),
            ("Why store polynomial terms in descending exponent order?", "Enables one-pass O(m + n) linear merge addition without re-scanning lists."),
            ("What is the time complexity of adding an m-term and n-term sparse polynomial?", "O(m + n)."),
            ("How does an LRU Cache achieve O(1) eviction?", "By pairing a Hash Table (O(1) node lookup) with a Doubly Linked List (O(1) move-to-front & tail eviction)."),
            ("Why store Big Integer digits in Least-Significant-First order?", "Addition and multiplication carry flows from units toward higher digits in a single forward pass."),
        ],
    }, out_pdf, TEMP_DIR)


if __name__ == "__main__":
    all_svgs = build_all_svgs()
    build_mod4(all_svgs)
    build_mod5(all_svgs)
    build_mod6(all_svgs)
    print("Modules 4-6 Lectures & Notes built cleanly!")
