import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="W1 · Span, 3D, rank, null space")

with app.setup:
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    from raw import attempt, det2, matmul  # noqa: F401 (det2 is there for your det3)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # W1 · Part 2: span, 3D, rank, and null space

    `raw.py` covers the 2 × 2 ideas from chapters 3, 4, 6, and the inverse half of chapter 7. This
    notebook covers what it skipped: **span and basis (ch. 2), 3D (ch. 5), and rank, column space,
    and null space (the second half of ch. 7).** Those are the ideas W4 leans on hardest.

    **How this works**

    1. Watch the chapter first. Replace each `raise NotImplementedError` with your code.
    2. Plain Python loops and indexing, as in `raw.py`. No `@`, `np.dot`, or `np.linalg` inside your
       functions. `det2` and `matmul` from `raw.py` are yours, so reuse them.
    3. **There's no checks table this time. You write it** (see "Your checks"). Deciding how you'd
       know the code is right is the skill this program is training.

    Run with `uv run marimo edit weeks/w01-setup/raw_part2.py`.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## 1 · Three dimensions (ch. 5)
    """)
    return


@app.function
def rotation_z(theta):
    """3x3 matrix that rotates counterclockwise by theta around the z-axis (looking down from +z).

    Hint: same question as 2D. Where do i-hat, j-hat, and k-hat land? One of them doesn't move.
    """
    raise NotImplementedError


@app.function
def rotation_x(theta):
    """3x3 matrix that rotates by theta around the x-axis: y turns toward z.

    Hint: this time, a different basis vector stays put. Write the three landing spots as columns.
    """
    raise NotImplementedError


@app.function
def det3(A):
    """Determinant of a 3x3 matrix: the factor by which A scales volume.

    Hint: expand along the first row. Each entry multiplies the det2 of the 2x2 block left after
    crossing out that entry's row and column. The signs alternate, which is the easy bit to miss.
    """
    raise NotImplementedError


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## 2 · Rank, column space, null space (ch. 7)
    """)
    return


@app.function
def rref(A, tol=1e-10):
    """Reduced row echelon form of any m x n matrix. Returns (R, pivot_columns).

    R is a new float array; pivot_columns is the list of column indexes that hold a pivot.

    Hint: walk the columns left to right, tracking the row you're filling. In each column:
    1. Find the row at or below yours with the largest absolute value in this column.
    2. If that value is within tol of zero, there's no pivot here. Move to the next column.
    3. Otherwise swap that row up, divide it so the pivot is 1, subtract multiples of it from
       every other row so the rest of the column is 0, and move down a row.
    Don't modify the matrix you were given. Think about why step 1 takes the largest value
    instead of the first nonzero one, and why step 2 doesn't test for exactly 0.
    """
    raise NotImplementedError


@app.function
def rank(A, tol=1e-10):
    """Number of dimensions in the column space. One line, once rref works."""
    raise NotImplementedError


@app.function
def null_space(A, tol=1e-10):
    """Basis of the null space: a list of vectors x with A @ x = 0. Empty list if only x = 0.

    Stretch goal. Hint: columns without a pivot are "free". Build one basis vector per free
    column: set that free variable to 1 and the other free variables to 0, then read each pivot
    variable off R (remember R's rows say pivot variable + (stuff times free variables) = 0).
    """
    raise NotImplementedError


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Your checks

    Write `my_checks()` so it returns a dict of `{name: True/False}`. It should catch a wrong
    answer, not just confirm a right one. Some things worth covering:

    - **Known answers you worked out on paper,** not only a comparison against `np.linalg`.
    - **Shapes:** tall, wide, and square matrices. A zero matrix. A single column.
    - **Things that must always be true,** whatever the matrix. What should `det3` of a rotation
      be? What should `A @ x` be for every vector `null_space` returns? How should `rank` and
      the number of null-space vectors relate to the number of columns?
    - **Floating point:** a matrix that's singular on paper but not exactly in floats.
    - **Side effects:** does `rref` leave its input unchanged?

    Then ask of each check: which bug would this one catch? If you can't name one, cut it.
    """)
    return


@app.function
def my_checks():
    """Return {check name: bool}. Yours to write."""
    raise NotImplementedError


@app.cell
def _():
    _results = attempt(my_checks)
    if _results is None:
        _output = mo.md("⏳ `my_checks` not written yet.")
    else:
        _rows = "\n".join(f"| {name} | {'✅' if ok else '❌'} |" for name, ok in _results.items())
        _output = mo.md(f"| Check | Status |\n|---|---|\n{_rows}")
    _output
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Play: span (ch. 2)

    Each dot is `a·v + b·w` for one choice of a and b. Before you touch a slider, predict: what
    shape do the dots make when `w` points the same way as `v`? When `v` and `w` are both zero?
    """)
    return


@app.cell
def _():
    vx = mo.ui.slider(-2, 2, value=1, step=0.5, label="v.x")
    vy = mo.ui.slider(-2, 2, value=2, step=0.5, label="v.y")
    wx = mo.ui.slider(-2, 2, value=2, step=0.5, label="w.x")
    wy = mo.ui.slider(-2, 2, value=-1, step=0.5, label="w.y")
    mo.hstack([vx, vy, wx, wy], justify="start", gap=1)
    return vx, vy, wx, wy


@app.cell
def _(vx, vy, wx, wy):
    _v, _w = np.array([vx.value, vy.value]), np.array([wx.value, wy.value])
    _scales = np.linspace(-3, 3, 25)
    _points = np.array([a * _v + b * _w for a in _scales for b in _scales])
    _rank = attempt(rank, np.column_stack([_v, _w]))
    _fig, _ax = plt.subplots(figsize=(4.4, 4.4))
    _ax.scatter(_points[:, 0], _points[:, 1], s=5, color="steelblue", alpha=0.5)
    _ax.quiver(0, 0, *_v, angles="xy", scale_units="xy", scale=1, color="green", label="v")
    _ax.quiver(0, 0, *_w, angles="xy", scale_units="xy", scale=1, color="crimson", label="w")
    _ax.set(xlim=(-5, 5), ylim=(-5, 5), aspect="equal")
    _ax.set_title("rank: not implemented yet" if _rank is None else f"rank = {_rank}", fontsize=10)
    _ax.legend(loc="upper right")
    _fig.tight_layout()
    _fig
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Play: rotation order in 3D (ch. 5)

    Does order still matter? Predict first. In 2D, every rotation commutes with every other
    rotation. See whether that survives the move to 3D.
    """)
    return


@app.function
def draw_cube(ax, M, title):
    """Plot the unit cube after applying the 3x3 matrix M."""
    ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-2, 2), xlabel="x", ylabel="y", zlabel="z")
    ax.set_box_aspect((1, 1, 1))
    ax.set_title(title, fontsize=10)
    if M is None:
        ax.text2D(0.5, 0.5, "not implemented yet", ha="center", transform=ax.transAxes)
        return
    M = np.asarray(M, dtype=float)
    corners = [np.array([x, y, z]) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    for i, start in enumerate(corners):
        for end in corners[i + 1 :]:
            if np.abs(start - end).sum() == 1:
                line = M @ np.column_stack([start, end])
                ax.plot(line[0], line[1], line[2], color="steelblue")
    for col, color in ((0, "green"), (1, "crimson"), (2, "goldenrod")):
        ax.plot([0, M[0, col]], [0, M[1, col]], [0, M[2, col]], color=color, lw=3)
    volume = attempt(det3, M)
    if volume is not None:
        ax.set_title(f"{title}\ndet = {volume:.2f}", fontsize=10)


@app.cell
def _():
    angle_x = mo.ui.slider(-180, 180, value=90, step=15, label="around x (degrees)")
    angle_z = mo.ui.slider(-180, 180, value=90, step=15, label="around z (degrees)")
    mo.hstack([angle_x, angle_z], justify="start", gap=2)
    return angle_x, angle_z


@app.cell
def _(angle_x, angle_z):
    _Rx = attempt(rotation_x, np.radians(angle_x.value))
    _Rz = attempt(rotation_z, np.radians(angle_z.value))
    _fig = plt.figure(figsize=(10, 3.8))
    for _i, (_title, _M) in enumerate(
        [
            ("Rx · Rz: z first, then x", attempt(matmul, _Rx, _Rz)),
            ("Rz · Rx: x first, then z", attempt(matmul, _Rz, _Rx)),
        ],
        start=1,
    ):
        draw_cube(_fig.add_subplot(1, 2, _i, projection="3d"), _M, _title)
    _fig.tight_layout()
    _fig
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Play: your matrix's spaces (ch. 7)

    Edit `my_matrix`. It doesn't have to be square. Before each edit, predict the rank and how
    many null-space vectors you'll get.
    """)
    return


@app.cell
def _():
    my_matrix = np.array(
        [
            [1.0, 2.0, 3.0],
            [2.0, 4.0, 6.0],
            [1.0, 0.0, 1.0],
        ]
    )
    return (my_matrix,)


@app.cell
def _(my_matrix):
    _reduced = attempt(rref, my_matrix)
    _null = attempt(null_space, my_matrix)
    _parts = [mo.md(f"**my_matrix**\n\n```\n{my_matrix}\n```")]
    if _reduced is None:
        _parts.append(mo.md("⏳ `rref` not implemented yet."))
    else:
        _R, _pivots = _reduced
        _parts.append(mo.md(f"**rref** (pivot columns: {_pivots})\n\n```\n{np.round(_R, 4)}\n```"))
    if _null is None:
        _parts.append(mo.md("⏳ `null_space` not implemented yet."))
    else:
        _vectors = "\n".join(str(np.round(_x, 4)) for _x in _null) or "only the zero vector"
        _parts.append(mo.md(f"**null space basis**\n\n```\n{_vectors}\n```"))
    mo.hstack(_parts, justify="start", gap=2)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Questions (answer in the week's README, not here)

    Predict first, then test.

    1. Do 3D rotations commute? Find a pair of angles where the two panels differ, and describe
       what you'd do with a real object (a book works) to see the same thing.
    2. A 3 × 3 matrix has det = 0. Name every shape the output space could be. How does `rank`
       tell those cases apart when `det3` can't?
    3. Add up `rank` and the number of null-space vectors for a few matrices of different shapes.
       What's the rule, and why does it have to be true? Say it in terms of dimensions being
       kept or squished.
    4. Run `inverse2` from `raw.py` on `[[0.1, 0.7], [0.3, 2.1]]`. On paper, what's its determinant?
       What does the code return, and what does your `rank` say? What should `inverse2` have done?
    5. Picture a table with 1,000 rows and 5 feature columns, where column 5 is the sum of columns 1
       to 4. What's its rank? What's in its null space? W4 solves regression by inverting
       XᵀX. Predict what goes wrong, and what it would mean to "fix" it.
    """)
    return


if __name__ == "__main__":
    app.run()
