from pathlib import Path
from graphviz import Digraph

def generate_prereq_chart(version):

    graph = Digraph(
        comment="Prerequisite Chart",
        format="png"
    )

    for semester in version.semesters.all():

        for course in semester.courses.all():

            graph.node(course.code)

            for prereq in course.prerequisites.all():
                graph.edge(prereq.code, course.code)

    output_dir = Path("media/prereq_charts")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / f"curriculum_{version.pk}"

    graph.render(
        str(output_file),
        cleanup=True
    )

    return str(output_file) + ".png"