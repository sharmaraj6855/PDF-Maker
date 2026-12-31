"""
Clean Cambria Vector SVG Diagrams for Programming (C, C++, Java, Python) & OOP (BPSC TRE 4.0).
NOTE: Zero backticks anywhere inside SVG XML strings!
"""


def svg_compilation_flowchart() -> str:
    return """<svg viewBox="0 0 740 122" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="prArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0369A1"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="114" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="188" y="19" text-anchor="middle" fill="#0F294A" font-size="9.8" font-weight="700">C/C++ Build Pipeline (Compile -&gt; Link -&gt; Load)</text>

  <rect x="16" y="29" width="74" height="36" rx="4" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="53" y="44" text-anchor="middle" fill="#1E3A8A" font-size="7.8" font-weight="700">Source (.c)</text>
  <text x="53" y="56" text-anchor="middle" fill="#334155" font-size="6.8">Preproc #inc</text>
  <line x1="91" y1="47" x2="104" y2="47" stroke="#0369A1" stroke-width="1.4" marker-end="url(#prArr)"/>

  <rect x="106" y="29" width="78" height="36" rx="4" fill="#F0FDFA" stroke="#0D7377"/>
  <text x="145" y="44" text-anchor="middle" fill="#065F46" font-size="7.8" font-weight="700">Compiler</text>
  <text x="145" y="56" text-anchor="middle" fill="#334155" font-size="6.8">Obj Code (.obj)</text>
  <line x1="185" y1="47" x2="198" y2="47" stroke="#0369A1" stroke-width="1.4" marker-end="url(#prArr)"/>

  <rect x="200" y="29" width="76" height="36" rx="4" fill="#FFFBEB" stroke="#D97706"/>
  <text x="238" y="44" text-anchor="middle" fill="#92400E" font-size="7.8" font-weight="700">Linker</text>
  <text x="238" y="56" text-anchor="middle" fill="#334155" font-size="6.8">+Libs -&gt; .exe</text>
  <line x1="277" y1="47" x2="290" y2="47" stroke="#0369A1" stroke-width="1.4" marker-end="url(#prArr)"/>

  <rect x="292" y="29" width="74" height="36" rx="4" fill="#F0FDF4" stroke="#15803D"/>
  <text x="329" y="44" text-anchor="middle" fill="#14532D" font-size="7.8" font-weight="700">Loader</text>
  <text x="329" y="56" text-anchor="middle" fill="#15803D" font-size="6.8">RAM Execution</text>

  <text x="190" y="84" text-anchor="middle" fill="#0F294A" font-size="7.5" font-weight="700">Compiler: Whole program -> fast .exe | Interpreter: Line-by-line (Python)</text>
  <text x="190" y="97" text-anchor="middle" fill="#C41414" font-size="7.3" font-weight="700">Assembler: Mnemonics (MOV/ADD) -&gt; Machine Binary | Syntax/Runtime/Logic Errors</text>

  <rect x="378" y="15" width="346" height="94" rx="6" fill="#FFFFFF" stroke="#0F294A" stroke-width="1.2"/>
  <rect x="378" y="15" width="346" height="19" rx="4" fill="#0F294A"/>
  <text x="551" y="28" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">Standard ANSI Flowchart Symbols</text>

  <ellipse cx="428" cy="54" rx="34" ry="12" fill="#DCFCE7" stroke="#059669" stroke-width="1.3"/>
  <text x="428" y="57" text-anchor="middle" fill="#065F46" font-size="7.4" font-weight="700">Oval: Start/End</text>

  <polygon points="484,42 560,42 550,66 474,66" fill="#E0F2FE" stroke="#0284C7" stroke-width="1.3"/>
  <text x="517" y="57" text-anchor="middle" fill="#0369A1" font-size="7.3" font-weight="700">Parallelogram: I/O</text>

  <rect x="572" y="42" width="64" height="24" rx="2" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.3"/>
  <text x="604" y="57" text-anchor="middle" fill="#4C1D95" font-size="7.3" font-weight="700">Rect: Process</text>

  <polygon points="680,38 714,54 680,70 646,54" fill="#FEF3C7" stroke="#D97706" stroke-width="1.3"/>
  <text x="680" y="57" text-anchor="middle" fill="#92400E" font-size="6.9" font-weight="700">If?</text>

  <text x="551" y="88" text-anchor="middle" fill="#334155" font-size="7.3" font-weight="700">Diamond = Decision Branch | Circle = Connector | Arrows = Flow Lines</text>
  <text x="551" y="100" text-anchor="middle" fill="#0369A1" font-size="7.1">Top-Down Design (break task into functions) vs Bottom-Up OOP (build objects)</text>
</svg>"""


def svg_c_pointers_memory() -> str:
    return """<svg viewBox="0 0 740 120" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="ptArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#DC2626"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="112" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="195" y="19" text-anchor="middle" fill="#0F294A" font-size="9.8" font-weight="700">C Pointers, Pointer-to-Pointer &amp; Array Arithmetic</text>

  <rect x="18" y="34" width="88" height="40" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="62" y="49" text-anchor="middle" fill="#1E3A8A" font-size="8.2" font-weight="700">int **pp</text>
  <text x="62" y="61" text-anchor="middle" fill="#334155" font-size="7.3">Addr: 2000</text>
  <text x="62" y="70" text-anchor="middle" fill="#B45309" font-size="7.0" font-weight="700">Val: 1004</text>

  <line x1="108" y1="54" x2="138" y2="54" stroke="#DC2626" stroke-width="1.5" marker-end="url(#ptArr)"/>

  <rect x="140" y="34" width="88" height="40" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.2"/>
  <text x="184" y="49" text-anchor="middle" fill="#065F46" font-size="8.2" font-weight="700">int *p = &amp;x</text>
  <text x="184" y="61" text-anchor="middle" fill="#334155" font-size="7.3">Addr: 1004</text>
  <text x="184" y="70" text-anchor="middle" fill="#059669" font-size="7.0" font-weight="700">Val: 1000</text>

  <line x1="230" y1="54" x2="260" y2="54" stroke="#DC2626" stroke-width="1.5" marker-end="url(#ptArr)"/>

  <rect x="262" y="34" width="94" height="40" rx="5" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <text x="309" y="49" text-anchor="middle" fill="#92400E" font-size="8.4" font-weight="700">int x = 42</text>
  <text x="309" y="61" text-anchor="middle" fill="#334155" font-size="7.3">Addr: 1000</text>
  <text x="309" y="70" text-anchor="middle" fill="#C41414" font-size="7.1" font-weight="700">*p=42, **pp=42</text>

  <text x="190" y="92" text-anchor="middle" fill="#0F294A" font-size="7.4" font-weight="700">p + 1 adds sizeof(*p) bytes (+4 for int)!  |  *(arr + i) == arr[i]</text>
  <text x="190" y="104" text-anchor="middle" fill="#C41414" font-size="7.2" font-weight="700">NULL (0), void* (generic), Wild (uninit), Dangling (points to freed heap!)</text>

  <rect x="374" y="15" width="350" height="94" rx="6" fill="#FFFFFF" stroke="#0369A1" stroke-width="1.2"/>
  <rect x="374" y="15" width="350" height="19" rx="4" fill="#0369A1"/>
  <text x="549" y="28" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">Dynamic Heap Allocation (stdlib.h) &amp; Memory Safety</text>

  <text x="549" y="48" text-anchor="middle" fill="#0F294A" font-size="7.7" font-weight="700">malloc(n * sizeof(int)) -&gt; 1 uninitialized block (Garbage)</text>
  <text x="549" y="61" text-anchor="middle" fill="#059669" font-size="7.7" font-weight="700">calloc(n, sizeof(int)) -&gt; n zero-initialized blocks (0!)</text>
  <text x="549" y="74" text-anchor="middle" fill="#0369A1" font-size="7.7" font-weight="700">realloc(ptr, new_bytes) -&gt; Resizes block preserving prefix</text>
  <text x="549" y="87" text-anchor="middle" fill="#C41414" font-size="7.7" font-weight="700">free(ptr); ptr = NULL; -&gt; Prevents Dangling Pointer &amp; Leaks</text>
  <text x="549" y="101" text-anchor="middle" fill="#6D28D9" font-size="7.3" font-weight="700">C++ new Type / delete[] calls Constructors &amp; Destructors cleanly!</text>
</svg>"""


def svg_cpp_inheritance_vtable() -> str:
    return """<svg viewBox="0 0 740 124" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="vtArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#C41414"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="116" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="182" y="19" text-anchor="middle" fill="#0F294A" font-size="9.8" font-weight="700">Diamond Inheritance &amp; C++ Virtual Base</text>

  <rect x="132" y="25" width="98" height="21" rx="4" fill="#DCFCE7" stroke="#059669" stroke-width="1.3"/>
  <text x="181" y="39" text-anchor="middle" fill="#065F46" font-size="8.0" font-weight="700">A / Base (1st Ctor)</text>

  <line x1="181" y1="46" x2="108" y2="62" stroke="#059669" stroke-width="1.5"/>
  <line x1="181" y1="46" x2="254" y2="62" stroke="#059669" stroke-width="1.5"/>

  <rect x="50" y="62" width="110" height="21" rx="4" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="105" y="76" text-anchor="middle" fill="#1E3A8A" font-size="7.7" font-weight="700">B : virtual public A</text>

  <rect x="202" y="62" width="110" height="21" rx="4" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="257" y="76" text-anchor="middle" fill="#1E3A8A" font-size="7.7" font-weight="700">C : virtual public A</text>

  <line x1="105" y1="83" x2="181" y2="96" stroke="#1D4ED8" stroke-width="1.5"/>
  <line x1="257" y1="83" x2="181" y2="96" stroke="#1D4ED8" stroke-width="1.5"/>

  <rect x="86" y="96" width="190" height="20" rx="4" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <text x="181" y="109" text-anchor="middle" fill="#92400E" font-size="7.6" font-weight="700">D : B, C (Single A copy! MRO: D-&gt;B-&gt;C-&gt;A)</text>

  <rect x="372" y="15" width="352" height="96" rx="6" fill="#FFFFFF" stroke="#C41414" stroke-width="1.2"/>
  <rect x="372" y="15" width="352" height="19" rx="4" fill="#0F294A"/>
  <text x="548" y="28" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">C++ Late Binding Runtime Polymorphism (vptr -&gt; vtable)</text>

  <rect x="386" y="42" width="128" height="44" rx="5" fill="#FFF1F2" stroke="#DC2626" stroke-width="1.2"/>
  <text x="450" y="56" text-anchor="middle" fill="#9F1239" font-size="8.0" font-weight="700">Base *ptr = new Der()</text>
  <rect x="398" y="63" width="104" height="16" rx="3" fill="#FFFFFF" stroke="#E11D48"/>
  <text x="450" y="74" text-anchor="middle" fill="#0F294A" font-size="7.3" font-weight="700">hidden vptr</text>

  <line x1="514" y1="68" x2="546" y2="68" stroke="#C41414" stroke-width="1.6" marker-end="url(#vtArr)"/>

  <rect x="550" y="40" width="160" height="48" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="630" y="54" text-anchor="middle" fill="#1E3A8A" font-size="8.0" font-weight="700">Derived vtable</text>
  <text x="630" y="68" text-anchor="middle" fill="#059669" font-size="7.5" font-weight="700">show() -&gt; Derived::show()</text>
  <text x="630" y="81" text-anchor="middle" fill="#6D28D9" font-size="7.4" font-weight="700">virtual ~dtor() -&gt; Safe!</text>

  <text x="548" y="102" text-anchor="middle" fill="#334155" font-size="7.3" font-weight="700">Pure Virtual (= 0) creates Abstract Class (Cannot instantiate; must override!)</text>
</svg>"""


def svg_exception_and_java_jvm() -> str:
    return """<svg viewBox="0 0 740 120" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="jvArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0369A1"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="112" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="182" y="19" text-anchor="middle" fill="#0F294A" font-size="9.8" font-weight="700">Java Platform Independence (JDK = JRE + Tools)</text>

  <rect x="16" y="29" width="72" height="36" rx="4" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="52" y="44" text-anchor="middle" fill="#1E3A8A" font-size="7.8" font-weight="700">.java Src</text>
  <text x="52" y="56" text-anchor="middle" fill="#334155" font-size="6.9">Source Code</text>
  <line x1="89" y1="47" x2="103" y2="47" stroke="#0369A1" stroke-width="1.4" marker-end="url(#jvArr)"/>

  <rect x="105" y="29" width="70" height="36" rx="4" fill="#F0FDFA" stroke="#0D7377"/>
  <text x="140" y="44" text-anchor="middle" fill="#065F46" font-size="7.8" font-weight="700">javac</text>
  <text x="140" y="56" text-anchor="middle" fill="#334155" font-size="6.9">JDK Tool</text>
  <line x1="176" y1="47" x2="190" y2="47" stroke="#0369A1" stroke-width="1.4" marker-end="url(#jvArr)"/>

  <rect x="192" y="29" width="80" height="36" rx="4" fill="#FFFBEB" stroke="#D97706"/>
  <text x="232" y="44" text-anchor="middle" fill="#92400E" font-size="7.8" font-weight="700">.class Bytecode</text>
  <text x="232" y="56" text-anchor="middle" fill="#C41414" font-size="6.8" font-weight="700">WORA Portable!</text>
  <line x1="273" y1="47" x2="287" y2="47" stroke="#0369A1" stroke-width="1.4" marker-end="url(#jvArr)"/>

  <rect x="289" y="29" width="74" height="36" rx="4" fill="#F5F3FF" stroke="#6D28D9"/>
  <text x="326" y="44" text-anchor="middle" fill="#4C1D95" font-size="7.8" font-weight="700">JVM + JIT</text>
  <text x="326" y="56" text-anchor="middle" fill="#334155" font-size="6.8">Win/Linux/Mac</text>

  <text x="190" y="84" text-anchor="middle" fill="#0F294A" font-size="7.5" font-weight="700">Hierarchy: JDK (Comp/Debug + JRE) &gt; JRE (Libs + JVM) &gt; JVM (Executes Bytecode)</text>
  <text x="190" y="97" text-anchor="middle" fill="#059669" font-size="7.3" font-weight="700">Java: Single class inheritance (extends), Multiple implements Interface</text>

  <rect x="378" y="15" width="346" height="94" rx="6" fill="#FFFFFF" stroke="#6D28D9" stroke-width="1.2"/>
  <rect x="378" y="15" width="346" height="19" rx="4" fill="#6D28D9"/>
  <text x="551" y="28" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">Exception Flow: try -&gt; catch/except -&gt; else -&gt; finally</text>

  <rect x="388" y="44" width="60" height="28" rx="4" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="418" y="61" text-anchor="middle" fill="#1E3A8A" font-size="7.6" font-weight="700">try:</text>
  <line x1="449" y1="53" x2="469" y2="47" stroke="#DC2626" stroke-width="1.3" marker-end="url(#jvArr)"/>
  <line x1="449" y1="62" x2="469" y2="73" stroke="#059669" stroke-width="1.3" marker-end="url(#jvArr)"/>

  <rect x="472" y="38" width="110" height="20" rx="3" fill="#FFF1F2" stroke="#DC2626"/>
  <text x="527" y="51" text-anchor="middle" fill="#991B1B" font-size="7.2" font-weight="700">Err -&gt; catch / except</text>

  <rect x="472" y="65" width="110" height="20" rx="3" fill="#DCFCE7" stroke="#059669"/>
  <text x="527" y="78" text-anchor="middle" fill="#065F46" font-size="7.2" font-weight="700">Clean -&gt; else (Py)</text>

  <line x1="584" y1="48" x2="606" y2="57" stroke="#334155" stroke-width="1.3" marker-end="url(#jvArr)"/>
  <line x1="584" y1="75" x2="606" y2="62" stroke="#334155" stroke-width="1.3" marker-end="url(#jvArr)"/>

  <rect x="608" y="41" width="106" height="38" rx="4" fill="#EDE9FE" stroke="#6D28D9" stroke-width="1.4"/>
  <text x="661" y="57" text-anchor="middle" fill="#4C1D95" font-size="7.8" font-weight="700">finally:</text>
  <text x="661" y="70" text-anchor="middle" fill="#C41414" font-size="7.0" font-weight="700">ALWAYS executes!</text>

  <text x="551" y="100" text-anchor="middle" fill="#334155" font-size="7.2" font-weight="700">C++ catch(...) is catch-all placed LAST; Specific catch blocks must come first!</text>
</svg>"""


def svg_python_memory_and_legb() -> str:
    return """<svg viewBox="0 0 740 116" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="108" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="178" y="19" text-anchor="middle" fill="#0F294A" font-size="9.6" font-weight="700">Python Mutability, Aliasing (is vs ==) &amp; Slicing</text>

  <rect x="16" y="26" width="160" height="44" rx="4" fill="#FFF1F2" stroke="#DC2626"/>
  <text x="96" y="39" text-anchor="middle" fill="#991B1B" font-size="7.8" font-weight="700">Immutable (Hashable Keys!)</text>
  <text x="96" y="52" text-anchor="middle" fill="#334155" font-size="7.2">int, float, bool, str, tuple, frozenset</text>
  <text x="96" y="63" text-anchor="middle" fill="#C41414" font-size="6.9">s = 'cat'; s[0]='b' -&gt; TypeError!</text>

  <rect x="184" y="26" width="166" height="44" rx="4" fill="#F0FDF4" stroke="#059669"/>
  <text x="267" y="39" text-anchor="middle" fill="#065F46" font-size="7.8" font-weight="700">Mutable (In-Place Edit)</text>
  <text x="267" y="52" text-anchor="middle" fill="#334155" font-size="7.2">list [1,2], dict {k:v}, set {1,2}</text>
  <text x="267" y="63" text-anchor="middle" fill="#C41414" font-size="6.9">b = a aliases id(a)==id(b); c = a[:] copies</text>

  <text x="182" y="86" text-anchor="middle" fill="#0F294A" font-size="7.5" font-weight="700">Index Ruler "PYTHON": +0..+5 | -6..-1  -&gt;  s[1:4]='YTH', s[::-1]='NOHTYP'</text>
  <text x="182" y="99" text-anchor="middle" fill="#0369A1" font-size="7.2">Out-of-range slice s[1:99] OK (no crash!), whereas s[99] raises IndexError!</text>

  <rect x="366" y="15" width="358" height="88" rx="6" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1.2"/>
  <rect x="366" y="15" width="358" height="19" rx="4" fill="#1D4ED8"/>
  <text x="545" y="28" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">Python LEGB Scope Resolution Order (Inner -&gt; Outer)</text>

  <rect x="380" y="42" width="76" height="36" rx="4" fill="#DBEAFE" stroke="#1D4ED8"/>
  <text x="418" y="57" text-anchor="middle" fill="#1E3A8A" font-size="8.2" font-weight="700">1. L Local</text>
  <text x="418" y="70" text-anchor="middle" fill="#334155" font-size="6.9">Inside def</text>

  <rect x="464" y="42" width="84" height="36" rx="4" fill="#CCFBF1" stroke="#0D7377"/>
  <text x="506" y="57" text-anchor="middle" fill="#065F46" font-size="8.2" font-weight="700">2. E Enclosing</text>
  <text x="506" y="70" text-anchor="middle" fill="#334155" font-size="6.9">nonlocal x</text>

  <rect x="556" y="42" width="76" height="36" rx="4" fill="#FEF3C7" stroke="#D97706"/>
  <text x="594" y="57" text-anchor="middle" fill="#92400E" font-size="8.2" font-weight="700">3. G Global</text>
  <text x="594" y="70" text-anchor="middle" fill="#334155" font-size="6.9">global x</text>

  <rect x="640" y="42" width="72" height="36" rx="4" fill="#F1F5F9" stroke="#475569"/>
  <text x="676" y="57" text-anchor="middle" fill="#0F172A" font-size="8.2" font-weight="700">4. B Builtin</text>
  <text x="676" y="70" text-anchor="middle" fill="#334155" font-size="6.9">len, max, id</text>

  <text x="545" y="94" text-anchor="middle" fill="#C41414" font-size="7.3" font-weight="700">PYQ Trap: Mutable default arg def f(x, L=[]): persists across calls unless None!</text>
</svg>"""
