<<<<<<< HEAD
import streamlit as st
import ast

st.set_page_config(
    page_title="PolyCode - Multi-Language Code Analyzer",
    page_icon="🤖",
    layout="wide"
)
import re

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="PolyCode",
    page_icon="🤖",
    layout="wide"
)

# =========================================================
# HEADER
# =========================================================

st.title("PolyCode")
st.caption(
    "PolyCode is a multi-language source code analyzer "
    "for code quality, complexity, structure and issue detection."
)
st.caption("Multi-Language Code Analyzer")
st.write("🤖 AI Code Explanation")
st.markdown("""
### 🚀 PolyCode Features

- 🐍 Python Code Analysis
- 📊 Code Quality & Complexity Analysis
- 🔍 Code Structure Detection
- ⚠️ Issue & Improvement Detection
- 🤖 Smart Code Explanation
- 🌐 Multi-Language Support
""")

st.divider()

# =========================================================
# FILE UPLOAD
# =========================================================

uploaded_file = st.file_uploader(
    "Upload your code file",
    type=["py", "java", "js", "html", "css", "sql", "php"]
)

# =========================================================
# MAIN
# =========================================================

if uploaded_file is not None:

    st.success("✅ File uploaded successfully!")

    file_name = uploaded_file.name

    st.write("**File name:**", file_name)

    # =====================================================
    # LANGUAGE DETECTION
    # =====================================================

    extension = file_name.lower().split(".")[-1]

    language_map = {
        "py": "Python",
        "java": "Java",
        "js": "JavaScript",
        "html": "HTML",
        "css": "CSS",
        "sql": "SQL",
        "php": "PHP"
    }

    language = language_map.get(extension, "Unknown")

    st.write("**Detected Language:**", language)

    # =====================================================
    # READ FILE
    # =====================================================

    try:
        code = uploaded_file.read().decode("utf-8")
    except UnicodeDecodeError:
        st.error(
            "❌ This file could not be read as UTF-8 text."
        )
        st.stop()

    # =====================================================
    # BASIC FILE INFORMATION
    # =====================================================

    total_lines = len(code.splitlines())
    characters = len(code)
    words = len(code.split())

    st.subheader("📁 File Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Lines", total_lines)

    with col2:
        st.metric("Characters", characters)

    with col3:
        st.metric("Words", words)

    # =====================================================
    # CODE PREVIEW
    # =====================================================

    st.subheader("📄 Code Preview")

    preview_language = {
        "Python": "python",
        "Java": "java",
        "JavaScript": "javascript",
        "HTML": "html",
        "CSS": "css",
        "SQL": "sql",
        "PHP": "php"
    }.get(language, "text")

    st.code(
        code,
        language=preview_language
    )

    # =====================================================
    # PYTHON ANALYZER
    # =====================================================

    if language == "Python":

        lines = code.splitlines()

        # -------------------------------------------------
        # BASIC METRICS
        # -------------------------------------------------

        code_lines = [
            line for line in lines
            if line.strip()
        ]

        comment_lines = [
            line for line in lines
            if line.strip().startswith("#")
        ]

        line_count = len(code_lines)
        comment_count = len(comment_lines)

        # -------------------------------------------------
        # AST PARSE
        # -------------------------------------------------

        try:
            tree = ast.parse(code)

        except SyntaxError as e:

            st.error(
                f"❌ Python Syntax Error: {e}"
            )

            st.stop()

        # -------------------------------------------------
        # AST METRICS
        # -------------------------------------------------

        functions = [
            node for node in ast.walk(tree)
            if isinstance(
                node,
                (ast.FunctionDef, ast.AsyncFunctionDef)
            )
        ]

        classes = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.ClassDef)
        ]

        imports = [
            node for node in ast.walk(tree)
            if isinstance(
                node,
                (ast.Import, ast.ImportFrom)
            )
        ]

        calls = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Call)
        ]

        loops = [
            node for node in ast.walk(tree)
            if isinstance(
                node,
                (ast.For, ast.While)
            )
        ]

        conditions = [
            node for node in ast.walk(tree)
            if isinstance(
                node,
                (ast.If, ast.IfExp)
            )
        ]

        try_blocks = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Try)
        ]

        # -------------------------------------------------
        # VARIABLES
        # -------------------------------------------------

        assigned_names = set()

        for node in ast.walk(tree):

            if isinstance(node, ast.Name):

                if isinstance(
                    node.ctx,
                    (ast.Store, ast.Del)
                ):
                    assigned_names.add(node.id)

        variable_count = len(assigned_names)

        # =================================================
        # CODE ANALYSIS
        # =================================================

        st.subheader("📊 Code Analysis")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Lines of Code",
                line_count
            )

        with col2:
            st.metric(
                "Functions",
                len(functions)
            )

        with col3:
            st.metric(
                "Variables",
                variable_count
            )

        col4, col5, col6 = st.columns(3)

        with col4:
            st.metric(
                "Loops",
                len(loops)
            )

        with col5:
            st.metric(
                "Conditions",
                len(conditions)
            )

        with col6:
            st.metric(
                "Comments",
                comment_count
            )

        # =================================================
        # PYTHON STRUCTURE
        # =================================================

        st.subheader("🔬 Python Structure")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Functions",
                len(functions)
            )

        with col2:
            st.metric(
                "Classes",
                len(classes)
            )

        with col3:
            st.metric(
                "Imports",
                len(imports)
            )

        with col4:
            st.metric(
                "Function Calls",
                len(calls)
            )

        # =================================================
        # COMPLEXITY
        # =================================================

        complexity = (
            1
            + len(loops)
            + len(conditions)
            + len(functions)
            + len(classes)
        )

        if complexity <= 3:
            complexity_level = "Simple"

        elif complexity <= 7:
            complexity_level = "Medium"

        else:
            complexity_level = "Complex"

        st.subheader("🧠 Complexity Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Complexity Score",
                complexity
            )

        with col2:

            if complexity_level == "Simple":
                st.success("🟢 Simple Code")

            elif complexity_level == "Medium":
                st.warning("🟡 Medium Complexity")

            else:
                st.error("🔴 High Complexity")

        # =================================================
        # IMPORT ANALYSIS
        # =================================================

        imported_names = set()

        for node in imports:

            if isinstance(node, ast.Import):

                for alias in node.names:

                    name = (
                        alias.asname
                        or alias.name.split(".")[0]
                    )

                    imported_names.add(name)

            elif isinstance(node, ast.ImportFrom):

                for alias in node.names:

                    name = (
                        alias.asname
                        or alias.name
                    )

                    imported_names.add(name)

        used_names = set()

        for node in ast.walk(tree):

            if isinstance(node, ast.Name):

                if isinstance(
                    node.ctx,
                    ast.Load
                ):
                    used_names.add(node.id)

        unused_imports = (
            imported_names - used_names
        )

        # =================================================
        # UNUSED VARIABLES
        # =================================================

        used_variables = set()

        for node in ast.walk(tree):

            if isinstance(node, ast.Name):

                if isinstance(
                    node.ctx,
                    ast.Load
                ):
                    used_variables.add(node.id)

        unused_variables = (
            assigned_names - used_variables
        )

        unused_variables = {
            name
            for name in unused_variables
            if name not in imported_names
        }

        # =================================================
        # ISSUE DETECTION
        # =================================================

        issues = []

        # Unused imports

        for name in sorted(unused_imports):

            issues.append(
                (
                    "🔴",
                    f"Unused import detected: `{name}`"
                )
            )

        # Unused variables

        for name in sorted(unused_variables):

            issues.append(
                (
                    "🟡",
                    f"Unused variable detected: `{name}`"
                )
            )

        # Long code

        if line_count > 100:

            issues.append(
                (
                    "🟡",
                    "The code is quite long. "
                    "Consider splitting it into smaller modules."
                )
            )

        elif line_count > 50:

            issues.append(
                (
                    "🟡",
                    "The code is getting long. "
                    "Consider using smaller functions."
                )
            )

        # Too many loops

        if len(loops) > 5:

            issues.append(
                (
                    "🟡",
                    "Multiple loops detected. "
                    "Review whether the logic can be simplified."
                )
            )

        # Many conditions

        if len(conditions) > 5:

            issues.append(
                (
                    "🟡",
                    "Many conditions detected. "
                    "Consider simplifying the decision logic."
                )
            )

        # High complexity

        if complexity > 10:

            issues.append(
                (
                    "🔴",
                    "High code complexity detected. "
                    "Break the program into smaller components."
                )
            )

        # print detection

        if re.search(r"\bprint\s*\(", code):

            issues.append(
                (
                    "💡",
                    "`print()` statements detected. "
                    "For larger applications, logging can be useful."
                )
            )

        # TODO / FIXME

        if "TODO" in code or "FIXME" in code:

            issues.append(
                (
                    "🟡",
                    "TODO/FIXME comments detected."
                )
            )

        # Bare except

        for node in ast.walk(tree):

            if isinstance(
                node,
                ast.ExceptHandler
            ):

                if node.type is None:

                    issues.append(
                        (
                            "🔴",
                            "Bare `except:` detected. "
                            "Use a specific exception type."
                        )
                    )

        # Long functions

        for node in functions:

            if hasattr(node, "end_lineno"):

                function_length = (
                    node.end_lineno
                    - node.lineno
                    + 1
                )

                if function_length > 30:

                    issues.append(
                        (
                            "🟡",
                            f"Function `{node.name}` is "
                            f"{function_length} lines long."
                        )
                    )

        # =================================================
        # QUALITY SCORE
        # =================================================

        score = 100

        score -= len(unused_imports) * 10
        score -= len(unused_variables) * 5

        if line_count > 50:
            score -= 5

        if line_count > 100:
            score -= 5

        if len(loops) > 5:
            score -= 5

        if len(conditions) > 5:
            score -= 5

        if complexity > 10:
            score -= 10

        if line_count > 20 and comment_count == 0:
            score -= 5

        score = max(
            0,
            min(score, 100)
        )

        # =================================================
        # QUALITY DISPLAY
        # =================================================

        st.subheader("⭐ Code Quality")

        st.metric(
            "Quality Score",
            f"{score}/100"
        )

        if score >= 80:

            st.success(
                "🟢 Good Code Quality"
            )

        elif score >= 50:

            st.warning(
                "🟡 Code Quality Can Be Improved"
            )

        else:

            st.error(
                "🔴 Poor Code Quality"
            )

        # =================================================
        # ISSUES
        # =================================================

        st.subheader("⚠️ Issues & Suggestions")

        if not issues:

            st.success(
                "✅ No major issues detected!"
            )

        else:

            for icon, message in issues:

                if icon == "🔴":
                    st.error(message)

                elif icon == "🟡":
                    st.warning(message)

                else:
                    st.info(message)

        # =================================================
        # SMART EXPLANATION
        # =================================================

        st.subheader(
            "🧠 Smart Code Explanation"
        )

        explanations = []

        if len(functions) > 0:

            explanations.append(
                "• This code uses functions to organize "
                "different parts of the program."
            )

        if len(classes) > 0:

            explanations.append(
                "• This code uses classes and "
                "object-oriented programming concepts."
            )

        if len(loops) > 0:

            explanations.append(
                "• This code uses loops to repeat operations."
            )

        if len(conditions) > 0:

            explanations.append(
                "• This code uses conditional logic "
                "for decision making."
            )

        if len(imports) > 0:

            explanations.append(
                "• This code imports external Python "
                "modules or libraries."
            )

        if len(calls) > 0:

            explanations.append(
                "• The program contains function calls."
            )

        if not explanations:

            explanations.append(
                "• This is a simple Python program."
            )

        for explanation in explanations:

            st.write(explanation)

        # =================================================
        # SUGGESTIONS
        # =================================================

        st.subheader(
            "💡 Improvement Suggestions"
        )

        suggestions = []

        if unused_imports:

            suggestions.append(
                "Remove imports that are not being used."
            )

        if unused_variables:

            suggestions.append(
                "Remove or use variables that are never referenced."
            )

        if complexity > 7:

            suggestions.append(
                "Break complex logic into smaller functions."
            )

        if line_count > 50:

            suggestions.append(
                "Split large code sections into reusable modules."
            )

        if comment_count == 0 and line_count > 20:

            suggestions.append(
                "Add meaningful comments or documentation where useful."
            )

        if not suggestions:

            suggestions.append(
                "The code structure looks good. "
                "Continue following clean coding practices."
            )

        for suggestion in suggestions:

            st.write(
                "➡️ " + suggestion
            )

    # =====================================================
    # OTHER LANGUAGES
    # =====================================================

    else:

        st.subheader(
            f"🔧 {language} Analyzer"
        )

        st.info(
            f"Detailed {language} analysis is planned "
            "for the next development phase."
        )

        st.write(
            "Currently, PolyCode provides full "
            "AST-based analysis for Python."
        )

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "PolyCode • Multi-Language AI-Powered Source Code Analyzer"
=======
import streamlit as st
import ast
import re

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="PolyCode",
    page_icon="🤖",
    layout="wide"
)

# =========================================================
# HEADER
# =========================================================

st.title("PolyCode")
st.caption("Multi-Language Code Analyzer")
st.write("🤖 AI Code Explanation")

st.divider()

# =========================================================
# FILE UPLOAD
# =========================================================

uploaded_file = st.file_uploader(
    "Upload your code file",
    type=["py", "java", "js", "html", "css", "sql", "php"]
)

# =========================================================
# MAIN
# =========================================================

if uploaded_file is not None:

    st.success("✅ File uploaded successfully!")

    file_name = uploaded_file.name

    st.write("**File name:**", file_name)

    # =====================================================
    # LANGUAGE DETECTION
    # =====================================================

    extension = file_name.lower().split(".")[-1]

    language_map = {
        "py": "Python",
        "java": "Java",
        "js": "JavaScript",
        "html": "HTML",
        "css": "CSS",
        "sql": "SQL",
        "php": "PHP"
    }

    language = language_map.get(extension, "Unknown")

    st.write("**Detected Language:**", language)

    # =====================================================
    # READ FILE
    # =====================================================

    try:
        code = uploaded_file.read().decode("utf-8")
    except UnicodeDecodeError:
        st.error(
            "❌ This file could not be read as UTF-8 text."
        )
        st.stop()

    # =====================================================
    # BASIC FILE INFORMATION
    # =====================================================

    total_lines = len(code.splitlines())
    characters = len(code)
    words = len(code.split())

    st.subheader("📁 File Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Lines", total_lines)

    with col2:
        st.metric("Characters", characters)

    with col3:
        st.metric("Words", words)

    # =====================================================
    # CODE PREVIEW
    # =====================================================

    st.subheader("📄 Code Preview")

    preview_language = {
        "Python": "python",
        "Java": "java",
        "JavaScript": "javascript",
        "HTML": "html",
        "CSS": "css",
        "SQL": "sql",
        "PHP": "php"
    }.get(language, "text")

    st.code(
        code,
        language=preview_language
    )

    # =====================================================
    # PYTHON ANALYZER
    # =====================================================

    if language == "Python":

        lines = code.splitlines()

        # -------------------------------------------------
        # BASIC METRICS
        # -------------------------------------------------

        code_lines = [
            line for line in lines
            if line.strip()
        ]

        comment_lines = [
            line for line in lines
            if line.strip().startswith("#")
        ]

        line_count = len(code_lines)
        comment_count = len(comment_lines)

        # -------------------------------------------------
        # AST PARSE
        # -------------------------------------------------

        try:
            tree = ast.parse(code)

        except SyntaxError as e:

            st.error(
                f"❌ Python Syntax Error: {e}"
            )

            st.stop()

        # -------------------------------------------------
        # AST METRICS
        # -------------------------------------------------

        functions = [
            node for node in ast.walk(tree)
            if isinstance(
                node,
                (ast.FunctionDef, ast.AsyncFunctionDef)
            )
        ]

        classes = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.ClassDef)
        ]

        imports = [
            node for node in ast.walk(tree)
            if isinstance(
                node,
                (ast.Import, ast.ImportFrom)
            )
        ]

        calls = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Call)
        ]

        loops = [
            node for node in ast.walk(tree)
            if isinstance(
                node,
                (ast.For, ast.While)
            )
        ]

        conditions = [
            node for node in ast.walk(tree)
            if isinstance(
                node,
                (ast.If, ast.IfExp)
            )
        ]

        try_blocks = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Try)
        ]

        # -------------------------------------------------
        # VARIABLES
        # -------------------------------------------------

        assigned_names = set()

        for node in ast.walk(tree):

            if isinstance(node, ast.Name):

                if isinstance(
                    node.ctx,
                    (ast.Store, ast.Del)
                ):
                    assigned_names.add(node.id)

        variable_count = len(assigned_names)

        # =================================================
        # CODE ANALYSIS
        # =================================================

        st.subheader("📊 Code Analysis")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Lines of Code",
                line_count
            )

        with col2:
            st.metric(
                "Functions",
                len(functions)
            )

        with col3:
            st.metric(
                "Variables",
                variable_count
            )

        col4, col5, col6 = st.columns(3)

        with col4:
            st.metric(
                "Loops",
                len(loops)
            )

        with col5:
            st.metric(
                "Conditions",
                len(conditions)
            )

        with col6:
            st.metric(
                "Comments",
                comment_count
            )

        # =================================================
        # PYTHON STRUCTURE
        # =================================================

        st.subheader("🔬 Python Structure")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Functions",
                len(functions)
            )

        with col2:
            st.metric(
                "Classes",
                len(classes)
            )

        with col3:
            st.metric(
                "Imports",
                len(imports)
            )

        with col4:
            st.metric(
                "Function Calls",
                len(calls)
            )

        # =================================================
        # COMPLEXITY
        # =================================================

        complexity = (
            1
            + len(loops)
            + len(conditions)
            + len(functions)
            + len(classes)
        )

        if complexity <= 3:
            complexity_level = "Simple"

        elif complexity <= 7:
            complexity_level = "Medium"

        else:
            complexity_level = "Complex"

        st.subheader("🧠 Complexity Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Complexity Score",
                complexity
            )

        with col2:

            if complexity_level == "Simple":
                st.success("🟢 Simple Code")

            elif complexity_level == "Medium":
                st.warning("🟡 Medium Complexity")

            else:
                st.error("🔴 High Complexity")

        # =================================================
        # IMPORT ANALYSIS
        # =================================================

        imported_names = set()

        for node in imports:

            if isinstance(node, ast.Import):

                for alias in node.names:

                    name = (
                        alias.asname
                        or alias.name.split(".")[0]
                    )

                    imported_names.add(name)

            elif isinstance(node, ast.ImportFrom):

                for alias in node.names:

                    name = (
                        alias.asname
                        or alias.name
                    )

                    imported_names.add(name)

        used_names = set()

        for node in ast.walk(tree):

            if isinstance(node, ast.Name):

                if isinstance(
                    node.ctx,
                    ast.Load
                ):
                    used_names.add(node.id)

        unused_imports = (
            imported_names - used_names
        )

        # =================================================
        # UNUSED VARIABLES
        # =================================================

        used_variables = set()

        for node in ast.walk(tree):

            if isinstance(node, ast.Name):

                if isinstance(
                    node.ctx,
                    ast.Load
                ):
                    used_variables.add(node.id)

        unused_variables = (
            assigned_names - used_variables
        )

        unused_variables = {
            name
            for name in unused_variables
            if name not in imported_names
        }

        # =================================================
        # ISSUE DETECTION
        # =================================================

        issues = []

        # Unused imports

        for name in sorted(unused_imports):

            issues.append(
                (
                    "🔴",
                    f"Unused import detected: `{name}`"
                )
            )

        # Unused variables

        for name in sorted(unused_variables):

            issues.append(
                (
                    "🟡",
                    f"Unused variable detected: `{name}`"
                )
            )

        # Long code

        if line_count > 100:

            issues.append(
                (
                    "🟡",
                    "The code is quite long. "
                    "Consider splitting it into smaller modules."
                )
            )

        elif line_count > 50:

            issues.append(
                (
                    "🟡",
                    "The code is getting long. "
                    "Consider using smaller functions."
                )
            )

        # Too many loops

        if len(loops) > 5:

            issues.append(
                (
                    "🟡",
                    "Multiple loops detected. "
                    "Review whether the logic can be simplified."
                )
            )

        # Many conditions

        if len(conditions) > 5:

            issues.append(
                (
                    "🟡",
                    "Many conditions detected. "
                    "Consider simplifying the decision logic."
                )
            )

        # High complexity

        if complexity > 10:

            issues.append(
                (
                    "🔴",
                    "High code complexity detected. "
                    "Break the program into smaller components."
                )
            )

        # print detection

        if re.search(r"\bprint\s*\(", code):

            issues.append(
                (
                    "💡",
                    "`print()` statements detected. "
                    "For larger applications, logging can be useful."
                )
            )

        # TODO / FIXME

        if "TODO" in code or "FIXME" in code:

            issues.append(
                (
                    "🟡",
                    "TODO/FIXME comments detected."
                )
            )

        # Bare except

        for node in ast.walk(tree):

            if isinstance(
                node,
                ast.ExceptHandler
            ):

                if node.type is None:

                    issues.append(
                        (
                            "🔴",
                            "Bare `except:` detected. "
                            "Use a specific exception type."
                        )
                    )

        # Long functions

        for node in functions:

            if hasattr(node, "end_lineno"):

                function_length = (
                    node.end_lineno
                    - node.lineno
                    + 1
                )

                if function_length > 30:

                    issues.append(
                        (
                            "🟡",
                            f"Function `{node.name}` is "
                            f"{function_length} lines long."
                        )
                    )

        # =================================================
        # QUALITY SCORE
        # =================================================

        score = 100

        score -= len(unused_imports) * 10
        score -= len(unused_variables) * 5

        if line_count > 50:
            score -= 5

        if line_count > 100:
            score -= 5

        if len(loops) > 5:
            score -= 5

        if len(conditions) > 5:
            score -= 5

        if complexity > 10:
            score -= 10

        if line_count > 20 and comment_count == 0:
            score -= 5

        score = max(
            0,
            min(score, 100)
        )

        # =================================================
        # QUALITY DISPLAY
        # =================================================

        st.subheader("⭐ Code Quality")

        st.metric(
            "Quality Score",
            f"{score}/100"
        )

        if score >= 80:

            st.success(
                "🟢 Good Code Quality"
            )

        elif score >= 50:

            st.warning(
                "🟡 Code Quality Can Be Improved"
            )

        else:

            st.error(
                "🔴 Poor Code Quality"
            )

        # =================================================
        # ISSUES
        # =================================================

        st.subheader("⚠️ Issues & Suggestions")

        if not issues:

            st.success(
                "✅ No major issues detected!"
            )

        else:

            for icon, message in issues:

                if icon == "🔴":
                    st.error(message)

                elif icon == "🟡":
                    st.warning(message)

                else:
                    st.info(message)

        # =================================================
        # SMART EXPLANATION
        # =================================================

        st.subheader(
            "🧠 Smart Code Explanation"
        )

        explanations = []

        if len(functions) > 0:

            explanations.append(
                "• This code uses functions to organize "
                "different parts of the program."
            )

        if len(classes) > 0:

            explanations.append(
                "• This code uses classes and "
                "object-oriented programming concepts."
            )

        if len(loops) > 0:

            explanations.append(
                "• This code uses loops to repeat operations."
            )

        if len(conditions) > 0:

            explanations.append(
                "• This code uses conditional logic "
                "for decision making."
            )

        if len(imports) > 0:

            explanations.append(
                "• This code imports external Python "
                "modules or libraries."
            )

        if len(calls) > 0:

            explanations.append(
                "• The program contains function calls."
            )

        if not explanations:

            explanations.append(
                "• This is a simple Python program."
            )

        for explanation in explanations:

            st.write(explanation)

        # =================================================
        # SUGGESTIONS
        # =================================================

        st.subheader(
            "💡 Improvement Suggestions"
        )

        suggestions = []

        if unused_imports:

            suggestions.append(
                "Remove imports that are not being used."
            )

        if unused_variables:

            suggestions.append(
                "Remove or use variables that are never referenced."
            )

        if complexity > 7:

            suggestions.append(
                "Break complex logic into smaller functions."
            )

        if line_count > 50:

            suggestions.append(
                "Split large code sections into reusable modules."
            )

        if comment_count == 0 and line_count > 20:

            suggestions.append(
                "Add meaningful comments or documentation where useful."
            )

        if not suggestions:

            suggestions.append(
                "The code structure looks good. "
                "Continue following clean coding practices."
            )

        for suggestion in suggestions:

            st.write(
                "➡️ " + suggestion
            )

    # =====================================================
    # OTHER LANGUAGES
    # =====================================================

    else:

        st.subheader(
            f"🔧 {language} Analyzer"
        )

        st.info(
            f"Detailed {language} analysis is planned "
            "for the next development phase."
        )

        st.write(
            "Currently, PolyCode provides full "
            "AST-based analysis for Python."
        )

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "PolyCode • Multi-Language AI-Powered Source Code Analyzer"
>>>>>>> 0247ef3fcb270276c9cc64a270abc14ca91c7fb8
)