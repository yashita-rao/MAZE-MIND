
import streamlit as st
import random
import time

from maze import generate_maze
from algorithms import solve_maze, ALGORITHMS, TERRAIN_COSTS


# ------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------

st.set_page_config(
    page_title="MAZE MIND | AI Arena",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 MAZE MIND")
st.subheader("Intelligent AI Maze Solver & Algorithm Arena")

st.write(
    "An intelligent pathfinding environment where "
    "multiple AI search algorithms compete to solve mazes."
)
# ------------------------------------------
# TOP ALGORITHM SELECTION
# ------------------------------------------

st.markdown("### 🤖 Select AI Algorithm")

selected_algorithm = st.selectbox(
    "Choose the pathfinding algorithm",
    list(ALGORITHMS.keys()),
    key="selected_algorithm"
)

# ------------------------------------------
# HTML MAZE VISUALIZATION
# ------------------------------------------


def draw_maze(
    grid, start, goal,
    explored=None, path=None, current=None
):
    explored = set(explored or [])
    path = set(path or [])

    rows = len(grid)
    cols = len(grid[0])

    cells = []

    terrain_names = {
        0: "Normal ground",
        1: "Wall",
        2: "Sand",
        3: "Mud"
    }

    for r in range(rows):
        for c in range(cols):

            position = (r, c)
            value = grid[r][c]

            if position == current:
                css_class = "current"
                label = "AI Robot"

            elif position == start:
                css_class = "start"
                label = "START"

            elif position == goal:
                css_class = "goal"
                label = "GOAL"

            elif position in path:
                css_class = "path"
                label = "Final path"

            elif position in explored:
                css_class = "explored"
                label = "Explored"

            else:
                css_class = {
                    0: "normal",
                    1: "wall",
                    2: "sand",
                    3: "mud"
                }[value]

                label = terrain_names[value]

            robot = "🤖" if position == current else ""

            cells.append(
                f'<div class="cell {css_class}" '
                f'title="Row {r}, Column {c}: {label}">'
                f'{robot}</div>'
            )

    html = f"""
    <style>

    .maze-wrapper {{
        width: 100%;
        overflow-x: auto;
        padding: 12px 4px;
        background: #0F172A;
        border-radius: 12px;
    }}

    .maze-grid {{
        display: grid;
        grid-template-columns: repeat({cols}, 22px);
        gap: 2px;
        width: max-content;
        margin: auto;
    }}

    .cell {{
        width: 22px;
        height: 22px;
        border-radius: 3px;
        box-sizing: border-box;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 17px;
        line-height: 1;
    }}

    .normal {{ background: #F1F5F9; }}
    .wall {{ background: #334155; }}
    .sand {{ background: #FBBF24; }}
    .mud {{ background: #A16207; }}
    .explored {{ background: #38BDF8; }}
    .path {{ background: #22C55E; }}
    .start {{ background: #16A34A; border: 2px solid white; }}
    .goal {{ background: #EF4444; border: 2px solid white; }}
    .current {{ background: #F97316; border: 2px solid white; }}

    .maze-legend {{
        display: flex;
        flex-wrap: wrap;
        gap: 16px;
        padding: 12px 2px;
        color: white;
        font-size: 13px;
    }}

    .legend-item {{
        display: flex;
        align-items: center;
        gap: 6px;
    }}

    .legend-color {{
        width: 13px;
        height: 13px;
        border-radius: 3px;
    }}

    </style>

    <div class="maze-wrapper">

        <div class="maze-grid">
            {''.join(cells)}
        </div>

        <div class="maze-legend">

            <div class="legend-item">
                <span class="legend-color" style="background:#16A34A"></span>
                Start
            </div>

            <div class="legend-item">
                <span class="legend-color" style="background:#EF4444"></span>
                Goal
            </div>

            <div class="legend-item">
                <span class="legend-color" style="background:#F97316"></span>
                AI Robot
            </div>

            <div class="legend-item">
                <span class="legend-color" style="background:#38BDF8"></span>
                Explored
            </div>

            <div class="legend-item">
                <span class="legend-color" style="background:#22C55E"></span>
                Final Path
            </div>

            <div class="legend-item">
                <span class="legend-color" style="background:#FBBF24"></span>
                Sand
            </div>

            <div class="legend-item">
                <span class="legend-color" style="background:#A16207"></span>
                Mud
            </div>

        </div>

    </div>
    """

    st.html(html)

# ------------------------------------------
# OPTIMALITY CHECK
# ------------------------------------------

def check_optimality(algorithm, grid):

    if algorithm in ("Dijkstra", "A*"):
        return True

    if algorithm == "BFS":

        costs = {
            TERRAIN_COSTS[cell]
            for row in grid
            for cell in row
            if cell != 1
        }

        return len(costs) <= 1

    return False


# ------------------------------------------
# SESSION STATE
# ------------------------------------------

if "grid" not in st.session_state:

    grid, start, goal = generate_maze(
        rows=21,
        cols=31
    )

    st.session_state.grid = grid
    st.session_state.start = start
    st.session_state.goal = goal
    st.session_state.results = {}
    st.session_state.battle = False


# ------------------------------------------
# COMPACT SIDEBAR
# ------------------------------------------

st.sidebar.title("⚙️ Maze Controls")

if st.sidebar.button(
    "🔄 Generate New Maze",
    use_container_width=True
):
    grid, start, goal = generate_maze(
        rows=st.session_state.get("rows", 21),
        cols=st.session_state.get("cols", 31),
        loop_probability=st.session_state.get(
            "loop_probability", 0.08
        ),
        terrain_probability=st.session_state.get(
            "terrain_probability", 0.12
        ),
        seed=random.randint(0, 999999)
    )

    st.session_state.grid = grid
    st.session_state.start = start
    st.session_state.goal = goal
    st.session_state.results = {}
    st.session_state.battle = False

    st.rerun()

with st.sidebar.expander("Maze Generation Settings"):
    rows = st.slider("Maze Rows", 11, 41, 21, 2)
    cols = st.slider("Maze Columns", 11, 61, 31, 2)

    loop_probability = st.slider(
        "Alternative Route Probability",
        0.0, 0.30, 0.08
    )

    terrain_probability = st.slider(
        "Weighted Terrain Probability",
        0.0, 0.30, 0.12
    )

    st.session_state.rows = rows
    st.session_state.cols = cols
    st.session_state.loop_probability = loop_probability
    st.session_state.terrain_probability = terrain_probability


# ------------------------------------------
# MAIN MAZE
# ------------------------------------------

grid = st.session_state.grid
start = st.session_state.start
goal = st.session_state.goal

st.markdown("### 🗺️ Maze Environment")

maze_display = st.empty()
animation_status = st.empty()

with maze_display.container():
    draw_maze(grid, start, goal)

st.caption(
    f"Grid: {len(grid)} × {len(grid[0])} | "
    f"Start: {start} | Goal: {goal}"
)



# ------------------------------------------
# AI EXECUTION
# ------------------------------------------

def animate_algorithm(
    grid, start, goal, algorithm,
    search_delay=0.025,
    path_delay=0.06
):
    live_explored = set()

    def update_visualization(event):

        message = event["message"]

        # Animate only when the algorithm selects a cell
        # for exploration, not when it adds neighbours.
        if not any(
            word in message.lower()
            for word in ("removing", "popping", "selecting")
        ):
            return

        current = event["current"]
        live_explored.update(event["explored"])

        with maze_display.container():
            draw_maze(
                grid,
                start,
                goal,
                explored=live_explored,
                current=current
            )

        details = event.get("details", {})

        detail_text = " | ".join(
            f"{key}: {value}"
            for key, value in details.items()
        )

        animation_status.info(
            f"🤖 **{algorithm} is searching**\n\n"
            f"{message}\n\n"
            f"Cells explored: {len(live_explored)}"
            + (f" | {detail_text}" if detail_text else "")
        )

        time.sleep(search_delay)

    result = solve_maze(
        grid,
        start,
        goal,
        algorithm,
        on_step=update_visualization
    )

    # Animate the final discovered path.
    if result["found"]:

        animation_status.success(
            f"🎯 {algorithm} found the destination! "
            f"Now following the final path."
        )

        final_path = result["path"]

        for index, cell in enumerate(final_path):

            with maze_display.container():
                draw_maze(
                    grid,
                    start,
                    goal,
                    explored=result["explored"],
                    path=final_path[:index + 1],
                    current=cell
                )

            time.sleep(path_delay)

        animation_status.success(
            f"🏆 Destination reached! "
            f"Path length: {result['path_length']} | "
            f"Path cost: {result['path_cost']}"
        )

    else:

        with maze_display.container():
            draw_maze(
                grid,
                start,
                goal,
                explored=result["explored"]
            )

        animation_status.error(
            "The algorithm could not find a path to the destination."
        )

    return result


col1, col2 = st.columns(2)

with col1:

    if st.button(
        "▶️ Run Selected Algorithm",
        use_container_width=True
    ):

        result = animate_algorithm(
            grid,
            start,
            goal,
            selected_algorithm
        )

        st.session_state.results = {
            selected_algorithm: result
        }

        st.session_state.battle = False



with col2:

    if st.button(
        "⚔️ Run Algorithm Battle",
        use_container_width=True
    ):

        all_results = {}

        st.markdown("### 🏁 AI Algorithm Battle")

        for name in ALGORITHMS:

            st.markdown(f"#### 🤖 Current Agent: {name}")

            result = animate_algorithm(
                grid,
                start,
                goal,
                name,
                search_delay=0.008,
                path_delay=0.025
            )

            all_results[name] = result

        st.session_state.results = all_results
        st.session_state.battle = True

        st.success("🏆 All five algorithms completed the battle!")


# ------------------------------------------
# RESULTS
# ------------------------------------------

results = st.session_state.results

if results:

    st.divider()

    st.header("📊 AI Performance Analysis")

    if st.session_state.battle:

        st.success(
            "Algorithm Battle completed! "
            "All five agents have been tested."
        )

    view_algorithm = st.selectbox(
        "View algorithm visualization",
        list(results.keys())
    )

    result = results[view_algorithm]

    if result["found"]:

        st.success(
            f"{view_algorithm} successfully reached the destination!"
        )

    else:

        st.error("No valid path was found.")

    # Metrics

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "Nodes Explored",
        result["nodes_explored"]
    )

    m2.metric(
        "Path Length",
        result["path_length"]
    )

    m3.metric(
        "Path Cost",
        result["path_cost"]
    )

    m4.metric(
        "Execution Time",
        f"{result['execution_time_ms']:.4f} ms"
    )
    # ------------------------------------------
    # A* DECISION EXPLANATION
    # ------------------------------------------

    if view_algorithm == "A*" and result["decision_trace"]:

        st.divider()
        st.subheader("🧠 How A* Makes Decisions")

        st.write(
            "A* evaluates each explored cell using three values:"
        )

        g_col, h_col, f_col = st.columns(3)

        g_col.metric("g(n) — Actual Cost", "Travel cost")
        h_col.metric("h(n) — Heuristic", "Estimated distance")
        f_col.metric("f(n) — Total Score", "g(n) + h(n)")

        st.latex(r"f(n) = g(n) + h(n)")

        st.info(
            "A* prioritizes the cell with the lowest f(n) score. "
            "The heuristic uses Manhattan distance to estimate "
            "the remaining distance to the goal."
        )

        st.markdown("#### 🔍 A* Exploration Decisions")

        trace_data = result["decision_trace"]

        st.write(
            f"A* evaluated {len(trace_data)} cells. "
            "The table below shows the order in which cells were explored."
        )

        st.dataframe(
            trace_data,
            use_container_width=True,
            hide_index=True
        )

    optimal = check_optimality(view_algorithm, grid)

    if optimal:

        st.info(
            "This algorithm guarantees an optimal solution "
            "under our movement and cost assumptions."
        )

    else:

        st.warning(
            "This algorithm does not guarantee an optimal solution."
        )

    st.markdown(f"### 🔍 {view_algorithm} Exploration")


    # --------------------------------------
    # ALGORITHM COMPARISON
    # --------------------------------------

    if st.session_state.battle:

        st.markdown("### 🏆 Algorithm Comparison")

        comparison = []

        for name, res in results.items():

            comparison.append({

                "Algorithm": name,

                "Reached Goal": res["found"],

                "Nodes Explored": res["nodes_explored"],

                "Path Length": res["path_length"],

                "Path Cost": res["path_cost"],

                "Execution Time (ms)": round(
                    res["execution_time_ms"], 4
                ),

                "Optimality Guaranteed": check_optimality(
                    name, grid
                )
            })

        st.markdown("#### 📊 Performance Comparison")

        header = st.columns(5)

        headers = [
            "Algorithm",
            "Nodes",
            "Length",
            "Cost",
            "Time (ms)"
        ]

        for col, heading in zip(header, headers):
            col.markdown(f"**{heading}**")

        for item in comparison:

            cols = st.columns(5)

            cols[0].write(item["Algorithm"])
            cols[1].write(item["Nodes Explored"])
            cols[2].write(item["Path Length"])
            cols[3].write(item["Path Cost"])
            cols[4].write(item["Execution Time (ms)"])

        if all(res["found"] for res in results.values()):

            best_cost = min(
                res["path_cost"]
                for res in results.values()
            )

            st.success(
                f"Minimum path cost discovered: {best_cost}"
            )


# ------------------------------------------
# FOOTER
# ------------------------------------------

st.divider()

st.markdown("### 🧱 Terrain Information")

t1, t2, t3, t4 = st.columns(4)

t1.write("⬜ Normal – Cost 1")
t2.write("🟨 Sand – Cost 3")
t3.write("🟫 Mud – Cost 5")
t4.write("⬛ Wall – Blocked")

st.caption(
    "MAZE MIND | Intelligent AI Pathfinding Agent | BTAM531"
)
