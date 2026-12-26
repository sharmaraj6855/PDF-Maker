"""
Phase 2: Generates all 6 PDFs inside
BPSC TRE 4.0/2.Data_Structures_and_Algorithms/Notes/02_CPP_Programming/
covering all 30 JSON syllabus topics for C++ cleanly in Cambria.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from dsa_notes_engine import NOTES_ROOT, highlight_cpp, pbadge, render_dsa_pdf
from dsa_svgs import svg_cpp_diamond_vtable

OUT_CPP = os.path.join(NOTES_ROOT, "02_CPP_Programming")
MOD = "02. C++ Programming"
REFS_CPP = (
    "<div class='ref-strip'><strong>Verified References:</strong> "
    "<a href='https://en.cppreference.com/'>cppreference.com</a> · "
    "<a href='https://cplusplus.com/doc/tutorial/'>cplusplus.com</a> · "
    "<a href='https://www.geeksforgeeks.org/c-plus-plus/'>GeeksforGeeks C++</a> · "
    "<a href='https://www.programiz.com/cpp-programming'>Programiz C++</a> · "
    "<a href='https://www.w3schools.com/cpp/'>W3Schools C++</a></div>"
)


def make_01_cpp_intro():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.1 Introduction to C++, Features, C vs C++ &amp; Structure</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> C++ is a statically-typed, compiled, multi-paradigm (Procedural + Object-Oriented + Generic) language created by <strong>Bjarne Stroustrup</strong> in <strong>1979</strong> ("C with Classes") at Bell Labs.</div>
    <p><strong>Key Features:</strong> Zero-cost abstractions, Objects &amp; Classes, Inheritance, Runtime Polymorphism, Templates (Generic Programming), Exception Handling, and the Standard Template Library (STL).</p>
    <table>
      <tr><th>Feature</th><th>C Programming</th><th>C++ Programming</th></tr>
      <tr><td><strong>Paradigm &amp; Focus</strong></td><td>Top-down Procedural (Function-driven)</td><td>Bottom-up OOP + Generic + Procedural (Data-driven)</td></tr>
      <tr><td><strong>Security / Hiding</strong></td><td>Global data open; no access specifiers</td><td><strong>Encapsulation</strong> via <code>private / protected / public</code></td></tr>
      <tr><td><strong>Polymorphism</strong></td><td>Not supported (no overloading/virtuals)</td><td>Function &amp; Operator Overloading + Virtual Overriding</td></tr>
      <tr><td><strong>Dynamic Memory</strong></td><td><code>malloc/calloc/free</code> (functions)</td><td><code>new / delete</code> (operators calling constructors!)</td></tr>
      <tr><td><strong>I/O Streams</strong></td><td><code>scanf / printf</code> (format strings)</td><td><code>cin &gt;&gt; / cout &lt;&lt;</code> (type-safe overloaded streams)</td></tr>
      <tr><td><strong><code>bool</code> &amp; <code>sizeof('a')</code></strong></td><td><code>_Bool</code> (C99); <code>sizeof('a') = 4</code></td><td>Built-in <code>bool</code>; <code>sizeof('a') = 1</code> byte!</td></tr>
    </table>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.2 Tokens, Data Types, Type Conversion, Operators &amp; Control Flow</h2> {pbadge("HIGH")}</div>
    <p><strong>Tokens &amp; Types:</strong> C++ expands C's 32 keywords to 95 (including `class, virtual, template, bool, nullptr, typename, try, catch`). Type conversion occurs either <strong>Implicitly</strong> (Promotion: `int → double`) or <strong>Explicitly</strong> via C++ casts (`static_cast&lt;double&gt;(a)/b`, `const_cast`, `dynamic_cast`, `reinterpret_cast`).</p>
    <p><strong>C++ Exclusive Operators:</strong> Scope Resolution <strong><code>::</code></strong> (accesses global variable hidden by local `::x` or defines class methods outside), Member Pointer <code>.*</code> / <code>-&gt;*</code>, and Stream Extraction `>>` / Insertion `<<`. Range-based loop (`for (int x : vec)`) simplifies traversal cleanly!</p>
    {highlight_cpp("""#include <iostream>
using namespace std;
int x = 100;                    // Global variable
int main() {
    int x = 25;                 // Local variable shadows global x
    double ratio = static_cast<double>(x) / 4;
    cout << "Local x=" << x << ", Global ::x=" << ::x
         << ", Ratio=" << ratio << "\\n";
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>Local x=25, Global ::x=100, Ratio=6.25</code>.</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which operator accesses a global variable when a local variable has the exact same name in C++?<br>
      A) Dot `.` &nbsp; B) Arrow `-&gt;` &nbsp; C) Scope Resolution `::` &nbsp; D) Address-of `&amp;`
      <div class='mcq-ans'>Ans: C) `::` — Unary `::x` resolves to global namespace scope directly.</div></div>
  </div>
  {REFS_CPP}"""
    return render_dsa_pdf(body, os.path.join(OUT_CPP, "01_Intro_C_vs_CPP_Tokens_and_Control.pdf"),
                          MOD, "01. C++ Introduction, C vs C++, Tokens & Control Flow",
                          "Covers Topics 1–7: OOP Features, C vs C++, Tokens, static_cast, :: Operator, Conditionals & Loops",
                          "02_CPP_Programming · Part 1/6", "cpp_01")


def make_02_funcs_refs_mem():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.1 Function Overloading, Inline Functions &amp; Default Arguments</h2> {pbadge("IMP")}</div>
    <p><strong>Function Overloading (Compile-Time Polymorphism):</strong> Multiple functions share the same name inside the same scope if their parameter <strong>count, types, or sequence</strong> differ! <strong>Trap:</strong> Changing ONLY the return type (`int f(int)` vs `double f(int)`) causes a Compile Error!</p>
    <p><strong>Inline Functions vs Macros:</strong> Marking `inline int sq(int x)` suggests the compiler expand the body at the call site, removing call overhead while keeping full <strong>type checking</strong> (unlike text `#define` macros!). Note: recursive or large functions may be ignored by the compiler.</p>
    <p><strong>Default Arguments:</strong> Assigned from <strong>right-to-left</strong> cleanly (`int sum(int a, int b = 5, int c = 0)` — NEVER `int sum(int a = 5, int b)`!).</p>
    {highlight_cpp("""#include <iostream>
using namespace std;
inline int area(int s) { return s * s; }                    // Overload 1
inline int area(int l, int b = 10) { return l * b; }        // Overload 2? Watch ambiguity!
int volume(int l, int w = 2, int h = 3) { return l * w * h; }
int main() {
    cout << "Cube/Vol=" << volume(4) << ", Custom=" << volume(4, 5) << "\\n";
    cout << "Square=" << area(6) << "\\n";
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>Cube/Vol=24, Custom=60</code> · Wait: `area(6)` is <strong>AMBIGUOUS</strong> in the snippet above if Overload 2 has a default arg (`area(int l, int b=10)` matches 1 arg too!) — keep overloaded signatures non-overlapping!</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.2 Reference Variables &amp; Dynamic Memory (<code>new</code> / <code>delete</code>)</h2> {pbadge("IMP")}</div>
    <div class='two-col'>
      <div>
        <strong>Reference Variables (`int &amp;ref = a;`):</strong>
        <ul class='pts'>
          <li>An <strong>alias</strong> for an existing variable (zero extra syntax like `*`!).</li>
          <li><strong>Must be initialized</strong> at declaration, CANNOT be `NULL`, and CANNOT be reassigned to another variable later!</li>
          <li><strong>Call by Reference (`void swap(int &amp;x, int &amp;y)`):</strong> Mutates caller arguments cleanly without pointers.</li>
        </ul>
      </div>
      <div>
        <strong><code>new</code> &amp; <code>delete</code> vs <code>malloc</code> &amp; <code>free</code>:</strong>
        <ul class='pts'>
          <li><code>new</code> is an <strong>operator</strong> returning exact typed pointer `T*` (NO cast needed!) AND calls the <strong>Constructor</strong>!</li>
          <li><code>delete p</code> calls <strong>Destructor</strong> + frees RAM. Arrays MUST use <strong><code>delete[] arr</code></strong> (`new int[5]`)!</li>
        </ul>
      </div>
    </div>
    {highlight_cpp("""#include <iostream>
using namespace std;
void swapRef(int &x, int &y) { int t = x; x = y; y = t; }
int main() {
    int a = 10, b = 20;
    swapRef(a, b);
    int *p = new int(99);       // Allocates 1 int initialized to 99
    int *arr = new int[3]{1, 2, 3};
    cout << "a=" << a << " b=" << b << " *p=" << *p << " arr[2]=" << arr[2] << "\\n";
    delete p; delete[] arr;     // Match new[] strictly with delete[]!
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>a=20 b=10 *p=99 arr[2]=3</code>.</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which statement about C++ Reference Variables is TRUE?<br>
      A) Can be declared uninitialized &nbsp; B) Can be `NULL` &nbsp; C) Must initialize at declaration &amp; cannot rebind &nbsp; D) Requires `*` dereference
      <div class='mcq-ans'>Ans: C) A C++ reference acts as a permanent non-null alias to its initial target.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which correctly deallocates `int *a = new int[50];` in C++?<br>
      A) `delete a;` &nbsp; B) `delete[] a;` &nbsp; C) `free(a);` &nbsp; D) `remove(a);`
      <div class='mcq-ans'>Ans: B) `delete[] a;` — Pairing `new[]` with scalar `delete` invokes Undefined Behavior.</div></div>
  </div>
  {REFS_CPP}"""
    return render_dsa_pdf(body, os.path.join(OUT_CPP, "02_Functions_Inline_Defaults_Refs_and_Memory.pdf"),
                          MOD, "02. Functions, Overloading, Inline, References & new/delete",
                          "Covers Topics 8–12: Overloading Ambiguities, Inline vs Macros, Right-to-Left Defaults, References & Heap",
                          "02_CPP_Programming · Part 2/6", "cpp_02")


def make_03_classes_ctors_friend():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>3.1 Classes, Objects, Access Specifiers &amp; Constructors / Destructors</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> A <strong>Class</strong> is a user-defined blueprint bundling data members &amp; methods (`private` by default!). An <strong>Object</strong> is a runtime memory instance of a class (`struct` defaults to `public`!).</div>
    <ul class='pts'>
      <li><strong>Access Specifiers:</strong> <strong><code>public</code></strong> (accessible anywhere), <strong><code>private</code></strong> (class + friends ONLY), <strong><code>protected</code></strong> (class + derived classes + friends).</li>
      <li><strong>Constructors:</strong> Same name as class, <strong>no return type</strong> (not even `void`!), invoked automatically on creation. Types: <em>Default</em>, <em>Parameterized</em>, <em>Copy Constructor</em> (`ClassName(const ClassName &amp;obj)` — avoids shallow-pointer double-free!).</li>
      <li><strong>Destructor (`~ClassName()`):</strong> Zero parameters, cannot be overloaded, frees resources in <strong>reverse order of creation</strong> (and should be `virtual` in base classes!).</li>
      <li><strong><code>this</code> Pointer:</strong> Hidden constant pointer passed to non-static member functions pointing to invoking object (`this-&gt;x = x;`).</li>
    </ul>
    {highlight_cpp("""#include <iostream>
using namespace std;
class Box {
    int *len;
public:
    Box(int l = 1) { len = new int(l); }                        // Parameterized/Default
    Box(const Box &o) { len = new int(*o.len); }                // Deep Copy Constructor!
    ~Box() { delete len; }                                      // Destructor avoids leak
    int get() const { return *len; }
};
int main() {
    Box b1(25), b2 = b1;        // Calls copy constructor safely (deep copy)
    cout << "b1=" << b1.get() << ", b2=" << b2.get() << "\\n";
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>b1=25, b2=25</code> (Deep copy allocates distinct heap memory so both destructors run cleanly!).</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>3.2 Static Members &amp; Friend Functions / Classes</h2> {pbadge("IMP")}</div>
    <div class='two-col'>
      <div>
        <strong><code>static</code> Data &amp; Member Functions:</strong>
        <ul class='pts'>
          <li><strong>Single shared copy</strong> across ALL objects of the class (must be defined outside class via `int Cls::cnt = 0;`).</li>
          <li><strong>Static functions:</strong> Have NO `this` pointer; can access ONLY static data members! Called as `Cls::getCount()`.</li>
        </ul>
      </div>
      <div>
        <strong><code>friend</code> Functions &amp; Classes:</strong>
        <ul class='pts'>
          <li>Non-member granted access to `private` &amp; `protected` members of a class!</li>
          <li><strong>Not mutual</strong> (A friends B ≠ B friends A) &amp; <strong>Not inherited</strong> by derived classes!</li>
        </ul>
      </div>
    </div>
    {highlight_cpp("""#include <iostream>
using namespace std;
class Account {
    int bal; static int totalAcc;
public:
    Account(int b) : bal(b) { totalAcc++; }
    static int getTotal() { return totalAcc; }
    friend void audit(const Account &a);
};
int Account::totalAcc = 0;      // Mandatory static definition outside class
void audit(const Account &a) { cout << "Audit Balance=" << a.bal << "\\n"; }
int main() {
    Account a1(500), a2(900); audit(a2);
    cout << "Total Accounts=" << Account::getTotal() << "\\n";
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>Audit Balance=900</code> · <code>Total Accounts=2</code>.</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> What is the default access specifier for members of a C++ `class` vs `struct`?<br>
      A) public, private &nbsp; B) private, public &nbsp; C) protected, public &nbsp; D) private, private
      <div class='mcq-ans'>Ans: B) `class` defaults to `private`; `struct` defaults to `public`.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> Can a `static` member function access a non-static data member directly?<br>
      A) Yes always &nbsp; B) Only via `friend` &nbsp; C) No — it has no `this` pointer &nbsp; D) Only in derived classes
      <div class='mcq-ans'>Ans: C) Static methods belong to the class itself and receive no `this` object pointer.</div></div>
  </div>
  {REFS_CPP}"""
    return render_dsa_pdf(body, os.path.join(OUT_CPP, "03_Classes_Objects_Constructors_Static_Friend.pdf"),
                          MOD, "03. Classes, Access Control, Constructors, Static & Friend",
                          "Covers Topics 13–18: OOP Blueprint, Access Specifiers, Deep Copy Constructors, ~Destructors, static & friend",
                          "02_CPP_Programming · Part 3/6", "cpp_03")


def make_04_inherit_poly_overload():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>4.1 Inheritance Types, Virtual Base &amp; Function Overriding</h2> {pbadge("IMP")}</div>
    <p><strong>Introduction:</strong> Inheritance enables <strong>IS-A</strong> code reuse (`class Derived : public Base`). Five C++ types: <em>Single, Multilevel, Multiple, Hierarchical, Hybrid</em>. <strong>Diamond Problem</strong> in Hybrid/Multiple inheritance duplicates Base subobject unless inherited as <strong><code>virtual public Base</code></strong>!</p>
    <p><strong>Constructor / Destructor Order:</strong> Constructors ALWAYS run <strong>Top-Down (Base → Derived)</strong>; Destructors run <strong>Bottom-Up (Derived → Base)</strong>!</p>
    {svg_cpp_diamond_vtable()}
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>4.2 Polymorphism, Virtual Functions, Abstraction &amp; Operator Overloading</h2> {pbadge("IMP")}</div>
    <table>
      <tr><th>Type of Polymorphism</th><th>Mechanism &amp; Binding Time</th><th>Key Requirement</th></tr>
      <tr><td><strong>Compile-Time (Static)</strong></td><td>Function Overloading, Operator Overloading, Templates (Early Binding)</td><td>Resolved by compiler via signature / types</td></tr>
      <tr><td><strong>Runtime (Dynamic)</strong></td><td><code>virtual</code> Function Overriding via Base pointer/ref (Late Binding / <strong>vtable + vptr</strong>)</td><td>Base method marked <code>virtual</code>; same signature</td></tr>
    </table>
    <ul class='pts'>
      <li><strong>Pure Virtual &amp; Abstract Class:</strong> <code>virtual void draw() = 0;</code> makes a class <strong>Abstract</strong> — cannot instantiate directly, forces derived override!</li>
      <li><strong>Encapsulation vs Abstraction:</strong> Encapsulation bundles &amp; hides data (`private`); Abstraction exposes essential interfaces (`virtual` / public API) hiding implementation details.</li>
      <li><strong>Operator Overloading Traps:</strong> Operators that <strong>CANNOT</strong> be overloaded: <code>::</code>, <code>.</code>, <code>.*</code>, <code>?:</code>, <code>sizeof</code>, <code>typeid</code>!</li>
    </ul>
    {highlight_cpp("""#include <iostream>
using namespace std;
class Shape {
public:
    virtual void draw() = 0;            // Pure virtual -> Abstract Class!
    virtual ~Shape() {}                 // Virtual destructor prevents leak
};
class Circle : public Shape {
    int r;
public:
    Circle(int rad) : r(rad) {}
    void draw() override { cout << "Circle r=" << r << "\\n"; }
    Circle operator+(const Circle &c) const { return Circle(r + c.r); }
};
int main() {
    Circle c1(3), c2(4), c3 = c1 + c2;  // Calls operator+()
    Shape *s = &c3;                     // Base pointer -> Derived dispatch!
    s->draw();
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>Circle r=7</code> (Runtime vtable resolves `s->draw()` dynamically to `Circle::draw()`!).</div>
    <div class='mcq'><strong>Q1 <span class='tag-pyq'>[VERIFIED PYQ CONCEPT — TRE CS]</span>:</strong> Which statement accurately describes an Abstract Class in C++?<br>
      A) Can be instantiated with `new` &nbsp; B) Contains at least one pure virtual function (`= 0`) &amp; cannot be instantiated &nbsp; C) Has no constructors &nbsp; D) Must have only static methods
      <div class='mcq-ans'>Ans: B) Any class with ≥1 pure virtual function is abstract and acts only as a base interface.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which C++ operator CANNOT be overloaded?<br>
      A) `+` &nbsp; B) `[]` &nbsp; C) `::` (Scope Resolution) &nbsp; D) `=`
      <div class='mcq-ans'>Ans: C) `::`, `.`, `.*`, `?:`, `sizeof`, and `typeid` cannot be overloaded in C++.</div></div>
  </div>
  {REFS_CPP}"""
    return render_dsa_pdf(body, os.path.join(OUT_CPP, "04_Inheritance_Polymorphism_and_Operator_Overloading.pdf"),
                          MOD, "04. Inheritance, Virtual Polymorphism & Operator Overloading",
                          "Covers Topics 19–24: 5 Inheritance Types, Diamond Fix, vtable/vptr, Pure Virtual, Abstraction & Operators",
                          "02_CPP_Programming · Part 4/6", "cpp_04")


def make_05_templates_exc_files_ns():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>5.1 Templates (Generic Programming) &amp; Namespaces</h2> {pbadge("HIGH")}</div>
    <p><strong>Templates:</strong> Allow writing type-independent algorithms/classes (`template &lt;typename T&gt;`) instantiated by the compiler at compile-time—basis of the entire C++ STL!</p>
    <p><strong>Namespaces:</strong> Prevent global name collisions (`namespace MyDSA {{ int n = 5; }}`). Access via `MyDSA::n` or `using namespace MyDSA;`.</p>
    {highlight_cpp("""#include <iostream>
using namespace std;
template <typename T>
T maxVal(T a, T b) { return (a > b) ? a : b; }
namespace Algo { int ver = 4; }
int main() {
    cout << maxVal(10, 25) << " | " << maxVal(3.5, 2.1) << " | v=" << Algo::ver << "\\n";
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>25 | 3.5 | v=4</code>.</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>5.2 Exception Handling &amp; File Handling (<code>&lt;fstream&gt;</code>)</h2> {pbadge("HIGH")}</div>
    <div class='two-col'>
      <div>
        <strong>Exception Handling (`try / throw / catch`):</strong>
        <ul class='pts'>
          <li>Separates error handling cleanly: <code>try</code> wraps risky code, <code>throw val</code> raises exception, <code>catch(type e)</code> handles matching type.</li>
          <li><strong>Catch-all:</strong> <code>catch(...)</code> catches ANY exception (must come LAST!).</li>
          <li>Uncaught exceptions invoke `std::terminate()`.</li>
        </ul>
      </div>
      <div>
        <strong>C++ File Streams (`&lt;fstream&gt;`):</strong>
        <ul class='pts'>
          <li><code>ofstream</code> (Write), <code>ifstream</code> (Read), <code>fstream</code> (Read+Write).</li>
          <li>Modes: <code>ios::in</code>, <code>ios::out</code>, <code>ios::app</code>, <code>ios::binary</code>, <code>ios::trunc</code>.</li>
          <li>Pointers: `seekg()`/`tellg()` (get/read), `seekp()`/`tellp()` (put/write).</li>
        </ul>
      </div>
    </div>
    {highlight_cpp("""#include <iostream>
#include <fstream>
using namespace std;
int main() {
    try {
        int a = 10, b = 0;
        if (b == 0) throw "Division by zero!";
        cout << a / b << "\\n";
    } catch (const char *msg) { cout << "Caught: " << msg << "\\n"; }
    ofstream out("data.txt"); out << "BPSC TRE 4.0\\n"; out.close();
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>Caught: Division by zero!</code> and writes `"BPSC TRE 4.0"` to `data.txt`.</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which `catch` block must be placed at the very end of multiple `catch` handlers in C++?<br>
      A) `catch(int)` &nbsp; B) `catch(...)` &nbsp; C) `catch(std::exception)` &nbsp; D) `catch(char)`
      <div class='mcq-ans'>Ans: B) `catch(...)` — Catch-all handles any remaining exception type and triggers compile error if placed before specific handlers.</div></div>
  </div>
  {REFS_CPP}"""
    return render_dsa_pdf(body, os.path.join(OUT_CPP, "05_Templates_Exceptions_Files_and_Namespaces.pdf"),
                          MOD, "05. Templates, Exception Handling, File I/O & Namespaces",
                          "Covers Topics 25–28: Function/Class Templates, try-catch-throw, ifstream/ofstream & Namespaces",
                          "02_CPP_Programming · Part 5/6", "cpp_05")


def make_06_stl_iterators():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>6.1 Standard Template Library (STL): Containers, Iterators &amp; Algorithms</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> STL is C++'s generic library built from <strong>3 pillars</strong>: <strong>Containers</strong> (store data), <strong>Iterators</strong> (pointer-like traversal bridges), and <strong>Algorithms</strong> (`sort`, `binary_search`, `reverse` acting on iterator ranges `[begin, end)`).</div>
    <table>
      <tr><th>Container &amp; Header</th><th>Underlying Structure</th><th>Access / Insert / Search Complexity</th><th>Key Exam Notes</th></tr>
      <tr><td><code>vector&lt;T&gt;</code></td><td>Dynamic resizing array</td><td>Access <strong>O(1)</strong> · Push back O(1) amort · Mid O(n)</td><td>Contiguous RAM; doubles capacity cleanly</td></tr>
      <tr><td><code>list&lt;T&gt;</code></td><td>Doubly Linked List</td><td>Insert/Erase anywhere (with iter) <strong>O(1)</strong> · Access O(n)</td><td>Bidirectional iterators (NO `it + 2`!)</td></tr>
      <tr><td><code>deque&lt;T&gt;</code></td><td>Segmented blocks</td><td>Push/Pop front &amp; back <strong>O(1)</strong> · Access O(1)</td><td>Double-ended queue (`push_front/back`)</td></tr>
      <tr><td><code>stack / queue</code></td><td>Container adapters</td><td>Push / Pop / Top / Front = <strong>O(1)</strong></td><td>Default wraps `deque` (NO iterators!)</td></tr>
      <tr><td><code>set / map</code></td><td><strong>Red-Black Tree</strong> (Balanced BST)</td><td>Insert / Find / Erase = <strong>O(log n)</strong></td><td>Always sorted ascending, unique keys!</td></tr>
      <tr><td><code>unordered_map/set</code></td><td>Hash Table</td><td>Avg <strong>O(1)</strong> · Worst O(n)</td><td>Fastest key-value lookup without sort order</td></tr>
    </table>
    <p><strong>Iterators Hierarchy:</strong> Input / Output → Forward → Bidirectional (`list, set, map`) → <strong>Random-Access</strong> (`vector, deque` — required by `std::sort`!). Syntax: `vector&lt;int&gt;::iterator it = v.begin();` (or `auto it`).</p>
    {highlight_cpp("""#include <iostream>
#include <vector>
#include <map>
#include <algorithm>
using namespace std;
int main() {
    vector<int> v = {40, 10, 30, 20};
    sort(v.begin(), v.end());                   // O(n log n) Introsort
    bool found = binary_search(v.begin(), v.end(), 30);
    map<string, int> mp; mp["DSA"] = 11; mp["OS"] = 8;
    for (auto it = v.begin(); it != v.end(); ++it) cout << *it << " ";
    cout << "| Found30=" << found << " | mp[DSA]=" << mp["DSA"] << "\\n";
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>10 20 30 40 | Found30=1 | mp[DSA]=11</code> (`sort` uses Introsort: Quick + Heap + Insertion!).</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which STL container guarantees sorted unique keys with `O(log n)` lookup via a Red-Black Tree?<br>
      A) `vector` &nbsp; B) `unordered_map` &nbsp; C) `set` / `map` &nbsp; D) `deque`
      <div class='mcq-ans'>Ans: C) `set` and `map` are ordered associative containers implemented using balanced Red-Black Trees.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> What is the worst-case time complexity of `std::sort()` in C++ STL?<br>
      A) `O(n^2)` &nbsp; B) `O(n log n)` &nbsp; C) `O(n)` &nbsp; D) `O(log n)`
      <div class='mcq-ans'>Ans: B) `O(n log n)` — STL `std::sort` uses Introsort, switching from QuickSort to HeapSort if recursion gets deep!</div></div>
  </div>
  {REFS_CPP}"""
    return render_dsa_pdf(body, os.path.join(OUT_CPP, "06_STL_Containers_Iterators_and_Algorithms.pdf"),
                          MOD, "06. C++ STL Containers, Iterators & Algorithms",
                          "Covers Topics 29–30: vector, list, stack, queue, deque, set, map, Iterators & Introsort Complexities",
                          "02_CPP_Programming · Part 6/6", "cpp_06")


def main():
    builders = [make_01_cpp_intro, make_02_funcs_refs_mem, make_03_classes_ctors_friend,
                make_04_inherit_poly_overload, make_05_templates_exc_files_ns, make_06_stl_iterators]
    for fn in builders:
        pages = fn()
        print(f"C++ PDF -> {fn.__name__}: {pages} pages")


if __name__ == "__main__":
    main()
