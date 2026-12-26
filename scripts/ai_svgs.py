"""
Clean Cambria Vector SVG Diagrams for Artificial Intelligence (BPSC TRE 4.0).
NOTE: Zero backticks anywhere inside SVG XML strings!
"""


def svg_agent_and_peas() -> str:
    return """<svg viewBox="0 0 740 136" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="aiArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0369A1"/>
    </marker>
    <marker id="aiArrG" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#059669"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="128" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="190" y="19" text-anchor="middle" fill="#0F294A" font-size="10.4" font-weight="700">Intelligent Agent - Environment Interaction Loop</text>

  <rect x="20" y="34" width="122" height="84" rx="6" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.3"/>
  <text x="81" y="53" text-anchor="middle" fill="#1E3A8A" font-size="9.5" font-weight="700">Environment</text>
  <text x="81" y="69" text-anchor="middle" fill="#334155" font-size="8.0">State Changes</text>
  <text x="81" y="83" text-anchor="middle" fill="#334155" font-size="8.0">(Obs, Det, Episodic,</text>
  <text x="81" y="96" text-anchor="middle" fill="#334155" font-size="8.0">Static, Discrete)</text>

  <line x1="144" y1="54" x2="210" y2="54" stroke="#0369A1" stroke-width="1.7" marker-end="url(#aiArr)"/>
  <text x="177" y="47" text-anchor="middle" fill="#0369A1" font-size="7.9" font-weight="700">Sensors</text>
  <text x="177" y="67" text-anchor="middle" fill="#475569" font-size="7.4">(Percepts)</text>

  <line x1="210" y1="98" x2="144" y2="98" stroke="#059669" stroke-width="1.7" marker-end="url(#aiArrG)"/>
  <text x="177" y="91" text-anchor="middle" fill="#059669" font-size="7.9" font-weight="700">Actuators</text>
  <text x="177" y="111" text-anchor="middle" fill="#475569" font-size="7.4">(Actions)</text>

  <rect x="214" y="34" width="144" height="84" rx="6" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.3"/>
  <text x="286" y="51" text-anchor="middle" fill="#065F46" font-size="9.5" font-weight="700">Agent Program</text>
  <text x="286" y="66" text-anchor="middle" fill="#0F294A" font-size="8.2" font-weight="700">f: P* -&gt; Action</text>
  <text x="286" y="81" text-anchor="middle" fill="#334155" font-size="7.8">Agent = Arch + Program</text>
  <text x="286" y="96" text-anchor="middle" fill="#C41414" font-size="7.8" font-weight="700">Maximizes Expected</text>
  <text x="286" y="109" text-anchor="middle" fill="#C41414" font-size="7.8" font-weight="700">Performance (Rational)</text>

  <rect x="372" y="16" width="350" height="104" rx="6" fill="#FFFFFF" stroke="#6D28D9" stroke-width="1.2"/>
  <rect x="372" y="16" width="350" height="21" rx="4" fill="#6D28D9"/>
  <text x="547" y="30" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">5 Agent Types (Simple to Adaptive) &amp; PEAS Model</text>
  <text x="547" y="49" text-anchor="middle" fill="#0F294A" font-size="8.1" font-weight="700">1. Simple Reflex (Condition-Action) | 2. Model-Based (Internal State)</text>
  <text x="547" y="63" text-anchor="middle" fill="#0369A1" font-size="8.1" font-weight="700">3. Goal-Based (Search/Plan) | 4. Utility-Based (Happiness / Tradeoff)</text>
  <text x="547" y="77" text-anchor="middle" fill="#059669" font-size="8.1" font-weight="700">5. Learning Agent (Critic + Learning Elem + Perf Elem + Prob Gen)</text>
  <text x="547" y="95" text-anchor="middle" fill="#B45309" font-size="8.2" font-weight="700">PEAS: Performance Measure | Environment | Actuators | Sensors</text>
  <text x="547" y="110" text-anchor="middle" fill="#475569" font-size="7.7">Example Self-Driving Taxi: Safe/Fast | Roads/Traffic | Steer/Brake | LiDAR/GPS</text>
</svg>"""


def svg_astar_and_search_tree() -> str:
    return """<svg viewBox="0 0 740 138" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="130" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="200" y="20" text-anchor="middle" fill="#0F294A" font-size="10.4" font-weight="700">Worked A* Graph: f(n) = g(n) + h(n)</text>

  <circle cx="52" cy="76" r="17" fill="#0F294A"/>
  <text x="52" y="74" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="700">S</text>
  <text x="52" y="85" text-anchor="middle" fill="#FCD34D" font-size="7.3">h=7</text>

  <line x1="68" y1="68" x2="148" y2="44" stroke="#059669" stroke-width="2.0"/>
  <text x="105" y="49" text-anchor="middle" fill="#059669" font-size="8.0" font-weight="700">g=1</text>
  <line x1="68" y1="84" x2="148" y2="108" stroke="#64748B" stroke-width="1.4"/>
  <text x="105" y="108" text-anchor="middle" fill="#475569" font-size="8.0">g=4</text>

  <circle cx="165" cy="40" r="17" fill="#059669"/>
  <text x="165" y="38" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">A</text>
  <text x="165" y="49" text-anchor="middle" fill="#ECFDF5" font-size="7.2">h=6</text>

  <circle cx="165" cy="110" r="17" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.4"/>
  <text x="165" y="108" text-anchor="middle" fill="#1E3A8A" font-size="9.2" font-weight="700">B</text>
  <text x="165" y="119" text-anchor="middle" fill="#334155" font-size="7.2">h=2</text>

  <line x1="182" y1="40" x2="262" y2="40" stroke="#059669" stroke-width="2.0"/>
  <text x="222" y="33" text-anchor="middle" fill="#059669" font-size="8.0" font-weight="700">2</text>
  <line x1="178" y1="51" x2="328" y2="70" stroke="#94A3B8" stroke-dasharray="3 2" stroke-width="1.3"/>
  <rect x="242" y="55" width="16" height="12" rx="2" fill="#F8FAFC"/>
  <text x="250" y="64" text-anchor="middle" fill="#64748B" font-size="7.7" font-weight="700">12</text>
  <line x1="182" y1="106" x2="264" y2="52" stroke="#64748B" stroke-width="1.3"/>
  <text x="228" y="88" text-anchor="middle" fill="#475569" font-size="7.8">2</text>

  <circle cx="279" cy="40" r="17" fill="#059669"/>
  <text x="279" y="38" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">C</text>
  <text x="279" y="49" text-anchor="middle" fill="#ECFDF5" font-size="7.2">h=2</text>

  <line x1="293" y1="49" x2="332" y2="69" stroke="#059669" stroke-width="2.0"/>
  <text x="320" y="53" text-anchor="middle" fill="#059669" font-size="8.0" font-weight="700">3</text>

  <circle cx="348" cy="76" r="18" fill="#C41414"/>
  <text x="348" y="74" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="700">G</text>
  <text x="348" y="85" text-anchor="middle" fill="#FEF2F2" font-size="7.2">h=0</text>

  <rect x="382" y="16" width="342" height="108" rx="6" fill="#FFFFFF" stroke="#0369A1" stroke-width="1.2"/>
  <rect x="382" y="16" width="342" height="21" rx="4" fill="#0369A1"/>
  <text x="553" y="30" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">Step-by-Step A* Priority Queue Trace</text>
  <text x="553" y="49" text-anchor="middle" fill="#0F294A" font-size="8.1" font-weight="700">1. Start S: f(S) = 0 + 7 = 7 -&gt; Expand A(1+6=7), B(4+2=6)</text>
  <text x="553" y="63" text-anchor="middle" fill="#0369A1" font-size="8.1">2. Pop min B(f=6) -&gt; C via B: f = (4+2)+2 = 8</text>
  <text x="553" y="77" text-anchor="middle" fill="#059669" font-size="8.1" font-weight="700">3. Pop A(f=7) -&gt; C via A: f = (1+2)+2 = 5! (and G: 1+12=13)</text>
  <text x="553" y="92" text-anchor="middle" fill="#059669" font-size="8.1" font-weight="700">4. Pop C(f=5) -&gt; G via S-A-C-G: f = (1+2+3)+0 = 6 (OPTIMAL!)</text>
  <text x="553" y="110" text-anchor="middle" fill="#C41414" font-size="8.0" font-weight="700">Rule: Optimal if Admissible h(n) &lt;= h*(n) (never overestimates!)</text>
</svg>"""


def svg_minimax_alphabeta() -> str:
    return """<svg viewBox="0 0 740 138" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="130" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="195" y="19" text-anchor="middle" fill="#0F294A" font-size="10.4" font-weight="700">Minimax &amp; Alpha-Beta Pruning Tree</text>

  <rect x="160" y="25" width="70" height="22" rx="5" fill="#0F294A"/>
  <text x="195" y="39" text-anchor="middle" fill="#FCD34D" font-size="8.6" font-weight="700">MAX = 3</text>

  <line x1="178" y1="47" x2="105" y2="66" stroke="#059669" stroke-width="1.6"/>
  <line x1="212" y1="47" x2="285" y2="66" stroke="#C41414" stroke-width="1.6"/>

  <rect x="65" y="66" width="80" height="21" rx="5" fill="#0369A1"/>
  <text x="105" y="80" text-anchor="middle" fill="#FFFFFF" font-size="8.3" font-weight="700">MIN B = 3</text>

  <rect x="245" y="66" width="80" height="21" rx="5" fill="#0369A1"/>
  <text x="285" y="80" text-anchor="middle" fill="#FFFFFF" font-size="8.3" font-weight="700">MIN C &lt;= 2</text>

  <line x1="88" y1="87" x2="55" y2="106" stroke="#475569"/>
  <line x1="122" y1="87" x2="152" y2="106" stroke="#475569"/>
  <line x1="268" y1="87" x2="240" y2="106" stroke="#475569"/>
  <line x1="302" y1="87" x2="332" y2="106" stroke="#DC2626" stroke-dasharray="3 2" stroke-width="1.6"/>

  <rect x="36" y="106" width="38" height="20" rx="4" fill="#DCFCE7" stroke="#15803D"/><text x="55" y="119" text-anchor="middle" fill="#14532D" font-size="8.6" font-weight="700">3</text>
  <rect x="133" y="106" width="38" height="20" rx="4" fill="#DCFCE7" stroke="#15803D"/><text x="152" y="119" text-anchor="middle" fill="#14532D" font-size="8.6" font-weight="700">5</text>
  <rect x="221" y="106" width="38" height="20" rx="4" fill="#FFFBEB" stroke="#D97706"/><text x="240" y="119" text-anchor="middle" fill="#92400E" font-size="8.6" font-weight="700">2</text>
  <rect x="313" y="106" width="42" height="20" rx="4" fill="#FFE4E6" stroke="#DC2626"/><text x="334" y="119" text-anchor="middle" fill="#991B1B" font-size="8.0" font-weight="700">9 (CUT)</text>

  <rect x="382" y="16" width="342" height="110" rx="6" fill="#FFFFFF" stroke="#6D28D9" stroke-width="1.2"/>
  <rect x="382" y="16" width="342" height="21" rx="4" fill="#6D28D9"/>
  <text x="553" y="30" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">Why Node 9 is Pruned (Zero-Sum Two-Player Rules)</text>
  <text x="553" y="49" text-anchor="middle" fill="#0F294A" font-size="8.1" font-weight="700">1. MIN B sees min(3, 5) = 3 -&gt; Root MAX knows alpha &gt;= 3</text>
  <text x="553" y="64" text-anchor="middle" fill="#C41414" font-size="8.1" font-weight="700">2. MIN C sees first child = 2 -&gt; beta of C &lt;= 2!</text>
  <text x="553" y="79" text-anchor="middle" fill="#059669" font-size="8.1" font-weight="700">3. Since alpha (3) &gt;= beta (2), MAX will NEVER pick C!</text>
  <text x="553" y="94" text-anchor="middle" fill="#334155" font-size="8.0">4. Prune right sibling [9] immediately (Cutoff when alpha &gt;= beta)</text>
  <text x="553" y="112" text-anchor="middle" fill="#0369A1" font-size="8.0" font-weight="700">Complexity cuts O(b^m) down to O(b^(m/2)) best case!</text>
</svg>"""


def svg_kr_and_expert_system() -> str:
    return """<svg viewBox="0 0 740 134" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="exArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0369A1"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="126" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="19" text-anchor="middle" fill="#0F294A" font-size="10.8" font-weight="700">Expert System Architecture (MYCIN / DENDRAL) &amp; Reasoning Chains</text>

  <rect x="18" y="34" width="120" height="82" rx="6" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="78" y="54" text-anchor="middle" fill="#1E3A8A" font-size="9.2" font-weight="700">Domain Expert &amp;</text>
  <text x="78" y="67" text-anchor="middle" fill="#1E3A8A" font-size="9.2" font-weight="700">Knowledge Engg.</text>
  <text x="78" y="85" text-anchor="middle" fill="#334155" font-size="7.8">Knowledge Acquisition</text>
  <text x="78" y="99" text-anchor="middle" fill="#0369A1" font-size="7.8">IF-THEN Rules / Facts</text>

  <line x1="140" y1="75" x2="174" y2="75" stroke="#0369A1" stroke-width="1.6" marker-end="url(#exArr)"/>

  <rect x="178" y="28" width="170" height="94" rx="6" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.3"/>
  <text x="263" y="45" text-anchor="middle" fill="#065F46" font-size="9.3" font-weight="700">Knowledge Base + WM</text>
  <text x="263" y="61" text-anchor="middle" fill="#1E293B" font-size="8.0">Domain Rules (IF A THEN B)</text>
  <text x="263" y="75" text-anchor="middle" fill="#1E293B" font-size="8.0">+ Working Memory (Live Facts)</text>
  <text x="263" y="92" text-anchor="middle" fill="#6D28D9" font-size="7.9" font-weight="700">KR Types: FOL, Frames, Scripts,</text>
  <text x="263" y="105" text-anchor="middle" fill="#6D28D9" font-size="7.9" font-weight="700">Semantic Nets, Prod Rules</text>

  <line x1="350" y1="75" x2="386" y2="75" stroke="#0369A1" stroke-width="1.6" marker-end="url(#exArr)"/>

  <rect x="390" y="28" width="176" height="94" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <text x="478" y="45" text-anchor="middle" fill="#92400E" font-size="9.3" font-weight="700">Inference Engine</text>
  <text x="478" y="62" text-anchor="middle" fill="#059669" font-size="8.1" font-weight="700">Forward Chain: Data -&gt; Goal</text>
  <text x="478" y="77" text-anchor="middle" fill="#0369A1" font-size="8.1" font-weight="700">Backward Chain: Goal -&gt; Facts</text>
  <text x="478" y="94" text-anchor="middle" fill="#C41414" font-size="8.0" font-weight="700">+ Explanation Facility</text>
  <text x="478" y="107" text-anchor="middle" fill="#475569" font-size="7.7">(Answers HOW &amp; WHY!)</text>

  <line x1="568" y1="75" x2="602" y2="75" stroke="#0369A1" stroke-width="1.6" marker-end="url(#exArr)"/>

  <rect x="606" y="34" width="116" height="82" rx="6" fill="#F5F3FF" stroke="#6D28D9"/>
  <text x="664" y="55" text-anchor="middle" fill="#4C1D95" font-size="9.2" font-weight="700">User Interface</text>
  <text x="664" y="72" text-anchor="middle" fill="#334155" font-size="7.9">Non-Expert Query</text>
  <text x="664" y="88" text-anchor="middle" fill="#0F294A" font-size="7.8" font-weight="700">MYCIN (Blood Med)</text>
  <text x="664" y="102" text-anchor="middle" fill="#0F294A" font-size="7.8" font-weight="700">DENDRAL (Chem)</text>
</svg>"""


def svg_ann_activations_and_cm() -> str:
    return """<svg viewBox="0 0 740 136" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="128" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="200" y="19" text-anchor="middle" fill="#0F294A" font-size="10.2" font-weight="700">Artificial Neuron &amp; Key Activation Functions</text>

  <circle cx="42" cy="45" r="12" fill="#EFF6FF" stroke="#1D4ED8"/><text x="42" y="49" text-anchor="middle" fill="#1E3A8A" font-size="8.2" font-weight="700">x1</text>
  <circle cx="42" cy="76" r="12" fill="#EFF6FF" stroke="#1D4ED8"/><text x="42" y="80" text-anchor="middle" fill="#1E3A8A" font-size="8.2" font-weight="700">x2</text>
  <circle cx="42" cy="107" r="12" fill="#FFFBEB" stroke="#D97706"/><text x="42" y="111" text-anchor="middle" fill="#92400E" font-size="8.0" font-weight="700">1(b)</text>

  <line x1="54" y1="45" x2="122" y2="70" stroke="#0369A1" stroke-width="1.3"/><text x="86" y="51" text-anchor="middle" fill="#0369A1" font-size="7.6" font-weight="700">w1</text>
  <line x1="54" y1="76" x2="122" y2="76" stroke="#0369A1" stroke-width="1.3"/><text x="88" y="72" text-anchor="middle" fill="#0369A1" font-size="7.6" font-weight="700">w2</text>
  <line x1="54" y1="107" x2="122" y2="82" stroke="#D97706" stroke-width="1.3"/><text x="88" y="102" text-anchor="middle" fill="#B45309" font-size="7.6" font-weight="700">b</text>

  <circle cx="144" cy="76" r="22" fill="#0F294A"/>
  <text x="144" y="73" text-anchor="middle" fill="#FFFFFF" font-size="8.0" font-weight="700">z = Sum</text>
  <text x="144" y="84" text-anchor="middle" fill="#FCD34D" font-size="7.5">wi*xi + b</text>

  <line x1="166" y1="76" x2="198" y2="76" stroke="#059669" stroke-width="1.6"/>
  <rect x="200" y="56" width="60" height="40" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.3"/>
  <text x="230" y="73" text-anchor="middle" fill="#065F46" font-size="8.4" font-weight="700">y = f(z)</text>
  <text x="230" y="86" text-anchor="middle" fill="#334155" font-size="7.4">Activation</text>

  <text x="330" y="42" text-anchor="middle" fill="#0369A1" font-size="8.0" font-weight="700">Step: {0, 1}</text>
  <text x="330" y="57" text-anchor="middle" fill="#059669" font-size="8.0" font-weight="700">Sigmoid: (0, 1)</text>
  <text x="330" y="72" text-anchor="middle" fill="#6D28D9" font-size="8.0" font-weight="700">Tanh: (-1, +1)</text>
  <text x="330" y="87" text-anchor="middle" fill="#C41414" font-size="8.0" font-weight="700">ReLU: max(0, z)</text>
  <text x="330" y="102" text-anchor="middle" fill="#0F294A" font-size="8.0" font-weight="700">Softmax: Probs</text>
  <text x="330" y="117" text-anchor="middle" fill="#475569" font-size="7.3">(Backprop updates w)</text>

  <rect x="404" y="16" width="318" height="108" rx="6" fill="#FFFFFF" stroke="#0F294A" stroke-width="1.2"/>
  <rect x="404" y="16" width="318" height="20" rx="4" fill="#0F294A"/>
  <text x="563" y="29" text-anchor="middle" fill="#FFFFFF" font-size="9.0" font-weight="700">2x2 Confusion Matrix &amp; Evaluation Formulas</text>

  <rect x="416" y="42" width="142" height="36" rx="4" fill="#DCFCE7" stroke="#15803D"/>
  <text x="487" y="56" text-anchor="middle" fill="#14532D" font-size="8.1" font-weight="700">TP (Actual + / Pred +)</text>
  <text x="487" y="69" text-anchor="middle" fill="#334155" font-size="7.5">True Positive Hit</text>

  <rect x="566" y="42" width="144" height="36" rx="4" fill="#FFE4E6" stroke="#DC2626"/>
  <text x="638" y="56" text-anchor="middle" fill="#991B1B" font-size="8.1" font-weight="700">FN (Actual + / Pred -)</text>
  <text x="638" y="69" text-anchor="middle" fill="#991B1B" font-size="7.5">Type-II Error (Miss!)</text>

  <rect x="416" y="83" width="142" height="34" rx="4" fill="#FEF3C7" stroke="#D97706"/>
  <text x="487" y="96" text-anchor="middle" fill="#92400E" font-size="8.1" font-weight="700">FP (Type-I Alarm)</text>
  <text x="487" y="109" text-anchor="middle" fill="#475569" font-size="7.4">Acc = (TP+TN)/All</text>

  <rect x="566" y="83" width="144" height="34" rx="4" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="638" y="96" text-anchor="middle" fill="#1E3A8A" font-size="8.1" font-weight="700">TN (True Neg)</text>
  <text x="638" y="109" text-anchor="middle" fill="#1E3A8A" font-size="7.4">P=TP/(TP+FP) | R=TP/(TP+FN)</text>
</svg>"""
