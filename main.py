from manim import *
import numpy as np


class Cylinder(Scene):

    def construct(self):
        R = 1.1
        U = 1
        alpha = PI/36
        a = 1
        beta = PI/30
        gamma = -4 * PI * U * R * np.sin(alpha + beta)
        ideal_gamma = 0

        plane = ComplexPlane(
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        plane.add_coordinates()
        self.add(plane)

        z_0 = a - R * np.e**(-1j*beta)
        # x_0 = a - R * np.cos(beta)
        # y_0 = R * np.sin(beta)
        x_0, y_0 = z_0.real, z_0.imag

        # circle1 = Circle(radius=R, arc_center=[x_0, y_0, 0], color=YELLOW)
        # self.play(Create(circle1))
        # self.wait(1)

        def circle_param(theta):
            z = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta))
            return plane.n2p(z)

        circle1 = ParametricFunction(
            circle_param,
            t_range=[-beta, 2 * PI - beta],
            color = YELLOW,
        )
        circle1.set_fill(YELLOW, opacity=0.2)
        self.play(Create(circle1))
        self.wait(1)

        def func(p):
            x, y = p[0] - x_0, p[1] - y_0
            r_sq = (x)**2 + (y)**2

            if r_sq < R**2:
                return np.array([0.0, 0.0, 0.0])

            # vx = 1 - (R**2 * (x**2 - y**2)) / (r_sq**2)
            # vy = -2 * (R**2 * x * y) / (r_sq**2)
            # vx = U - U * R**2 * ((x**2 - y**2) / (x**2 + y**2)**2) + (gamma / (2 * PI)) * (y / (x**2 + y**2))
            # vy = -U * R**2 * ((2 * x * y) / (x**2 + y**2)**2) + (gamma / (2 * PI)) * (x / (x**2 + y**2))
            vx = U * np.cos(alpha) - U * R**2 * ((x**2 - y**2) * np.cos(alpha) + 2 * (x * y) * np.sin(alpha)) / (x**2 + y**2)**2 - (gamma * y) / (2 * PI * (x**2 + y**2))
            vy = U * np.sin(alpha) - U * R**2 * (2 * (x * y) * np.cos(alpha) - (x**2 - y**2) * np.sin(alpha)) / (x**2 + y**2)**2 + (gamma * x) / (2 * PI * (x**2 + y**2))
            return np.array([vx, vy, 0.0])

        field = ArrowVectorField(func)
        field.set_color(WHITE)
        self.play(*[GrowArrow(vec) for vec in field])
        self.wait()

        stream_lines = StreamLines(
            func,
            x_range=[-7, 7, 0.5],
            y_range=[-4, 4, 0.25],
            stroke_width=2,
            max_anchors_per_line=30,
            # virtual_time=3,
            color=BLUE
        )
        self.add(stream_lines)
        stream_lines.start_animation(warm_up=False, flow_speed=U)
        self.wait(6)

class ComplexCylinder(Scene):

    def construct(self):
        R = 1.1
        U = 1
        alpha = PI/36
        a = 1
        beta = PI/30
        gamma = -4 * PI * U * R * np.sin(alpha + beta)
        scale_y = 3
        scale_x = scale_y * 1.5
        ideal_gamma = 0

        plane = ComplexPlane(
            x_range=[-6, 6, 1],
            y_range=[-4, 4, 1],
            x_length=scale_x,
            y_length=scale_y,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        plane.add_coordinates()
        plane.to_edge(LEFT, buff=0.75)
        self.add(plane)

        x_min, y_min, _ = plane.c2p(-6, -4)
        x_max, y_max, _ = plane.c2p(6, 4)
        unit_scale = plane.get_x_unit_size()

        center = plane.get_center()
        x_center = center[0]
        y_center = center[1]

        z_0 = a - R * np.e**(-1j*beta)

        def circle_param(theta):
            z = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta))
            return plane.n2p(z)

        circle1 = ParametricFunction(
            circle_param,
            t_range=[-beta, 2 * PI - beta],
            color = PINK,
        )
        circle1.set_fill(PINK, opacity=0.2)
        self.play(Create(circle1))
        self.wait(1)

        def func(p):
            z = plane.p2n(p) - z_0
            x, y = z.real, z.imag
            r_sq = (x)**2 + (y)**2

            if r_sq < R**2:
                return np.array([0.0, 0.0, 0.0])

            vx = U * np.cos(alpha) - U * R**2 * ((x**2 - y**2) * np.cos(alpha) + 2 * (x * y) * np.sin(alpha)) / (x**2 + y**2)**2 - (gamma * y) / (2 * PI * (x**2 + y**2))
            vy = U * np.sin(alpha) - U * R**2 * (2 * (x * y) * np.cos(alpha) - (x**2 - y**2) * np.sin(alpha)) / (x**2 + y**2)**2 + (gamma * x) / (2 * PI * (x**2 + y**2))
            return np.array([vx, vy, 0.0]) * unit_scale

        field = ArrowVectorField(
            func,
            x_range=[x_min, x_max, 0.5],
            y_range=[y_min, y_max - unit_scale, 0.5],
        )
        field.set_color(WHITE)
        self.play(*[GrowArrow(vec) for vec in field])
        self.wait()

        stream_lines = StreamLines(
            func,
            x_range=[x_min, x_max - 3 * unit_scale, 0.25],
            y_range=[y_min, y_max, 0.1],
            stroke_width=3.5,
            max_anchors_per_line=30,
            # virtual_time=3,
            colors=[BLUE_D, TEAL, GREEN, YELLOW, RED],
            min_color_scheme_value=0.0,
            max_color_scheme_value=1.2,
            opacity=0.75,
        )
        self.add(stream_lines)
        stream_lines.start_animation(warm_up=True, flow_speed=U)
        self.wait(6)

class Airfoil(Scene):

    def construct(self):
        R = 1.1
        U = 1
        alpha = PI/36
        a = 1
        beta = PI/30
        gamma = -4 * PI * U * R * np.sin(alpha + beta)
        # gamma = -PI/2

        plane = ComplexPlane(
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        plane.add_coordinates()
        self.add(plane)

        z_0 = a - R * np.e**(-1j*beta)
        x_0, y_0 = z_0.real, z_0.imag

        def airfoil_param(theta):
            zeta = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)) + (1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)))**(-1)
            return plane.n2p(zeta)

        airfoil1 = ParametricFunction(
            airfoil_param,
            t_range=[-beta, 2 * PI - beta],
            color = BLUE_D,
        )
        airfoil1.set_fill(BLUE_D, opacity=0.2)
        self.play(Create(airfoil1))
        self.wait(1)

        def func(p):
            zeta = p[0] + 1j * p[1]

            z1 = (zeta + np.sqrt(zeta**2 - 4)) / 2
            z2 = (zeta - np.sqrt(zeta**2 - 4)) / 2
            z = z1 if abs(z1 - z_0) >= abs(z2 - z_0) else z2

            zx, zy = z.real, z.imag

            dx, dy = zx - x_0, zy - y_0
            r_sq = dx**2 + dy**2

            if r_sq <= (1.02 * R) ** 2:
                return np.array([0.0, 0.0, 0.0])

            vx = U * np.cos(alpha) - U * R**2 * ((dx**2 - dy**2) * np.cos(alpha) + 2 * (dx * dy) * np.sin(alpha)) / (dx**2 + dy**2)**2 - (gamma * dy) / (2 * PI * (dx**2 + dy**2))
            vy = U * np.sin(alpha) - U * R**2 * (2 * (dx * dy) * np.cos(alpha) - (dx**2 - dy**2) * np.sin(alpha)) / (dx**2 + dy**2)**2 + (gamma * dx) / (2 * PI * (dx**2 + dy**2))
            
            jx = 1 - (zx**2 - zy**2) / (zx**2 + zy**2)**2
            jy = (2 * zx * zy) / (zx**2 + zy**2)**2

            denom = jx**2 + jy**2
            if denom < 1e-8:
                return np.array([0.0, 0.0, 0.0])

            Vx = (vx * jx - vy * jy) / (jx**2 + jy**2)
            Vy = (vx * jy + vy * jx) / (jx**2 + jy**2)

            return np.array([Vx, Vy, 0.0])

        field = ArrowVectorField(func)
        field.set_color(WHITE)
        self.play(*[GrowArrow(vec) for vec in field])
        self.wait()

        stream_lines = StreamLines(
            func,
            x_range=[-7, 7, 0.5],
            y_range=[-4, 4, 0.25],
            stroke_width=2,
            max_anchors_per_line=30,
            # virtual_time=3,
            colors=[BLUE, GREEN, YELLOW, RED],
            min_color_scheme_value=0.2,
            max_color_scheme_value=1.8,
        )
        self.add(stream_lines)
        stream_lines.start_animation(warm_up=True, flow_speed=U)
        self.wait(6)

class Question(Scene):

    def construct(self):
        R = 1.1
        U = 1
        alpha = PI/36
        a = 1
        beta = PI/30

#----------------Z Plane-------------------------------------------

        z_scale = 5
        z_plane = ComplexPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=z_scale,
            y_length=z_scale,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        z_plane.add_coordinates()
        z_plane.to_edge(LEFT, buff=1.5)

        def circle_param(theta):
            z = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta))
            return z_plane.n2p(z)

        circle = ParametricFunction(
            circle_param,
            t_range=[-beta, 2 * PI - beta],
            color = PINK,
        )

#------------Zeta Plane------------------------------------------

        zeta_scale = 5
        zeta_plane = ComplexPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=zeta_scale,
            y_length=zeta_scale,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        zeta_plane.add_coordinates()
        zeta_plane.to_edge(RIGHT, buff=0.75)

        def airfoil_param(theta):
            zeta = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)) + (1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)))**(-1)
            return zeta_plane.n2p(zeta)

        airfoil = ParametricFunction(
            airfoil_param,
            t_range=[-beta, 2* PI - beta],
            color = PINK,
        )

        arrow = Arrow(
            start = LEFT,
            end = RIGHT,
            buff = 3,
            tip_shape = StealthTip,
            stroke_width = 3
        )

        question_mark = Text('?').scale(1.5).next_to(arrow, UP)

        text = Text('The Joukowski Transform!').scale(1).next_to(arrow, DOWN, buff = 1.25)

#------------Sequencing----------------------------------------

        self.play(
            Create(circle), 
            Create(airfoil),
            run_time=4, 
            rate_functions=linear,
            )
        # self.play(Create(airfoil), run_time=6, rate_functions=linear)
        self.wait(2)
        self.play(
            Create(arrow),
            Create(question_mark)
        )
        self.wait(3)
        self.play(Create(text))
        self.wait(2)

#----------------------------------------------------------------------------------------
#----------------------SCENE!!!--------------------------------------------------------------------------

class Params(Scene):

    def construct(self):
        U = 1
        alpha = PI/36
        a = 1

        R_tracker = ValueTracker(1.1)
        beta_tracker = ValueTracker(PI/30)

        header = Text('What is the Joukowski Transform?').to_edge(UP, buff=0.35)

#----------------Z Plane-------------------------------------------

        z_scale = 4
        z_plane = ComplexPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=z_scale,
            y_length=z_scale,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        z_plane.add_coordinates()
        z_plane.to_edge(LEFT, buff=0.75)
        z_plane.shift(DOWN * 0.25)

        def get_circle():
            R = R_tracker.get_value()
            beta = beta_tracker.get_value()

            def circle_param(theta):
                z = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta))
                return z_plane.n2p(z)

            return ParametricFunction(
                circle_param,
                t_range=[-beta, 2 * PI - beta],
                color = PINK,
            )

        def get_circle_center():
            R = R_tracker.get_value()
            beta = beta_tracker.get_value()   

            center = 1 - R * np.exp(-1j * beta)

            return Dot(point=z_plane.n2p(center), color=PINK, radius=0.03)

        def get_z_0_line():
            R = R_tracker.get_value()
            beta = beta_tracker.get_value()   

            center = 1 - R * np.exp(-1j * beta)
            origin = 0 + 0j

            start_pt = z_plane.n2p(origin)
            end_pt = z_plane.n2p(center)

            return Line(start_pt, end_pt, color = YELLOW)

        def get_radius():
            R = R_tracker.get_value()
            beta = beta_tracker.get_value()   

            center = 1 - R * np.exp(-1j * beta)
            point = 1 + 0j

            start_pt = z_plane.n2p(center)
            end_pt = z_plane.n2p(point)

            return Line(start_pt, end_pt, color = BLUE)

        circle = always_redraw(get_circle)
        circle_center = always_redraw(get_circle_center)
        z_0_line = always_redraw(get_z_0_line)
        radius_line = always_redraw(get_radius)

        z_title = Tex(r"z Plane").scale(0.75).next_to(z_plane, UP, buff=0.2)

        def get_beta_text():
            beta_denom = round((beta_tracker.get_value() * 1/PI)**(-1))
            text = MathTex(rf"\beta = \frac{{\pi}}{{{beta_denom}}}").scale(0.75).set_color(YELLOW).next_to(header, DOWN, buff=0.5)
            return text
        beta_display = always_redraw(get_beta_text)

        def get_radius_text():
            radius = round(R_tracker.get_value(), 2)
            text = MathTex(rf"R = {radius}").scale(0.75).set_color(BLUE).next_to(beta_display, DOWN, buff=0.25)
            return text
        radius_display = always_redraw(get_radius_text)

        offset_text_l1 = Text('Circle offset by z;').scale(0.5)
        offset_text_l2 = MathTex(r"z = 1 - Re^{-i \beta}").scale(0.75).next_to(offset_text_l1, DOWN, buff=0.2).set_color(YELLOW)

        circle_formula = MathTex(r"z = R[e^{i\theta}-e^{-i\beta}]").scale(0.6).next_to(z_plane, DOWN, buff=0.3).set_color(PINK)

        tracing_dot = Dot(point=get_circle().get_start(), color = PURPLE_C, radius = 0.1)

        arrow = Arrow(
            start = LEFT,
            end = RIGHT,
            buff = 3,
            tip_shape = StealthTip,
            stroke_width = 3
        )
        question_mark = Text('?').scale(0.6).next_to(arrow, UP, buff=0.1)

        joukowski_transform = MathTex(r"\zeta = z + \frac{1}{z}").next_to(arrow, DOWN, buff=0.5)

#------------Zeta Plane------------------------------------------

        zeta_scale = 4
        zeta_plane = ComplexPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=zeta_scale,
            y_length=zeta_scale,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        zeta_plane.add_coordinates()
        zeta_plane.to_edge(RIGHT, buff=0.75)
        zeta_plane.shift(DOWN * 0.25)

        def get_airfoil():
            R = R_tracker.get_value()
            beta = beta_tracker.get_value()

            def airfoil_param(theta):
                zeta = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)) + (1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)))**(-1)
                return zeta_plane.n2p(zeta)

            return ParametricFunction(
                airfoil_param,
                t_range=[-beta, 2* PI - beta],
                color = PINK,
            )

        airfoil = always_redraw(get_airfoil)

        zeta_title = Tex(r"$\zeta$ Plane").scale(0.75).next_to(zeta_plane, UP, buff=0.2)

        airfoil_formula = MathTex(r"\zeta = R[e^{i\theta}-e^{-i\beta}] + (R[e^{i\theta}-e^{-i\beta}])^{-1}").scale(0.6).next_to(zeta_plane, DOWN, buff=0.3).set_color(PINK)

#------------Sequencing----------------------------------------

        self.play(Create(header))
        self.wait(2)

        self.play(
            Create(z_plane),
            Create(circle),
            Create(z_title)
        )
        self.wait()
        self.play(
            Create(circle_center),
            Create(radius_line),
            Create(z_0_line),
            Create(beta_display),
            Create(radius_display),
            Create(offset_text_l1),
            Create(offset_text_l2),
            Create(circle_formula)
        )
        self.wait(2)
        self.play(
            Uncreate(offset_text_l1),
            Uncreate(offset_text_l2)
        )
        self.wait(3)
        self.play(
            Create(zeta_plane),
            Create(zeta_title)
        )
        self.wait(2)
        self.play(
            Create(arrow),
            Create(question_mark)
        )
        self.wait(2)
        self.play(
            Uncreate(question_mark),
            Create(joukowski_transform)
        )
        self.wait(2)
        self.play(
            Create(airfoil_formula)
        )
        self.wait(2)
        self.play( #PERFECT!
            Create(airfoil),
            MoveAlongPath(tracing_dot, get_circle()),
            run_time = 6,
            rate_functions=linear
        )
        self.play(FadeOut(tracing_dot))
        self.wait(2)
        self.play(
            beta_tracker.animate.set_value(PI/18),
            run_time = 3
        )
        self.wait(1)
        self.play(
            R_tracker.animate.set_value(1.3),
            run_time=3
        )
        self.wait(2)
        self.play(
            beta_tracker.animate.set_value(PI/30),
            run_time = 3
        )
        self.wait(1)
        self.play(
            R_tracker.animate.set_value(1.1),
            run_time=3
        )
        self.wait(2)

#----------------------------------------------------------------------------------------
#----------------------SCENE!!!--------------------------------------------------------------------------

class Airflow(Scene):

    def construct(self):
        R = 1.1
        U = 1
        alpha = PI/36
        a = 1
        beta = PI/30
        gamma = -4 * PI * U * R * np.sin(alpha + beta)
        z_0 = a - R * np.e**(-1j*beta)
        x_0, y_0 = z_0.real, z_0.imag

#--------------------------Z-----------------------------

        z_scale_y = 3
        z_scale_x = z_scale_y * 1.5

        z_plane = ComplexPlane(
            x_range=[-6, 6, 2],
            y_range=[-4, 4, 2],
            x_length=z_scale_x,
            y_length=z_scale_y,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        z_plane.add_coordinates()
        z_plane.to_edge(LEFT, buff=0.75)
        self.add(z_plane)

        z_x_min, z_y_min, _ = z_plane.c2p(-6, -4)
        z_x_max, z_y_max, _ = z_plane.c2p(6, 4)
        z_unit_scale = z_plane.get_x_unit_size()

        def circle_param(theta):
            z = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta))
            return z_plane.n2p(z)

        circle1 = ParametricFunction(
            circle_param,
            t_range=[-beta, 2 * PI - beta],
            color = PINK,
        )
        circle1.set_fill(PINK, opacity=0.2)
        self.play(Create(circle1))
        self.wait(1)

        def z_func(p):
            z = z_plane.p2n(p) - z_0
            x, y = z.real, z.imag
            r_sq = (x)**2 + (y)**2

            if r_sq < R**2:
                return np.array([0.0, 0.0, 0.0])

            #x and y are ALREADY transformed
            vx = U * np.cos(alpha) - U * R**2 * ((x**2 - y**2) * np.cos(alpha) + 2 * (x * y) * np.sin(alpha)) / (x**2 + y**2)**2 - (gamma * y) / (2 * PI * (x**2 + y**2))
            vy = U * np.sin(alpha) - U * R**2 * (2 * (x * y) * np.cos(alpha) - (x**2 - y**2) * np.sin(alpha)) / (x**2 + y**2)**2 + (gamma * x) / (2 * PI * (x**2 + y**2))
            return np.array([vx, vy, 0.0]) * z_unit_scale

        z_field = ArrowVectorField(
            z_func,
            x_range=[z_x_min, z_x_max, 0.5],
            y_range=[z_y_min, z_y_max - z_unit_scale, 0.5],
        )
        z_field.set_color(WHITE)
        self.play(*[GrowArrow(vec) for vec in z_field])
        self.wait()

        z_stream_lines = StreamLines(
            z_func,
            x_range=[z_x_min, z_x_max - 3 * z_unit_scale, 0.25],
            y_range=[z_y_min, z_y_max, 0.1],
            stroke_width=3.5,
            max_anchors_per_line=30,
            # virtual_time=3,
            colors=[BLUE_D, TEAL, GREEN, YELLOW, RED],
            min_color_scheme_value = 0.0,
            max_color_scheme_value = 2.382 * z_unit_scale,
            opacity=0.75,
        )
        self.add(z_stream_lines)
        z_stream_lines.start_animation(warm_up=True, flow_speed=U)
        self.wait(6)

#---------------------------ZETA---------------------------------------------

        zeta_scale_y = 3
        zeta_scale_x = zeta_scale_y * 1.5

        zeta_plane = ComplexPlane(
            x_range=[-6, 6, 2],
            y_range=[-4, 4, 2],
            x_length=zeta_scale_x,
            y_length=zeta_scale_y,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        zeta_plane.add_coordinates()
        zeta_plane.to_edge(RIGHT, buff=0.75)
        self.add(zeta_plane)

        zeta_x_min, zeta_y_min, _ = zeta_plane.c2p(-6, -4)
        zeta_x_max, zeta_y_max, _ = zeta_plane.c2p(6, 4)
        zeta_unit_scale = zeta_plane.get_x_unit_size()

        def airfoil_param(theta):
            zeta = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)) + (1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)))**(-1)
            return zeta_plane.n2p(zeta)

        airfoil = ParametricFunction(
            airfoil_param,
            t_range=[-beta, 2* PI - beta],
            color = PINK,
        )
        airfoil.set_fill(PINK, opacity=0.2)
        self.play(Create(airfoil))
        self.wait(1)

        def zeta_func(p):

            zeta = zeta_plane.p2n(p)

            root = np.sqrt(complex(zeta**2 - 4))
            z1 = (zeta + root) / 2
            z2 = (zeta - root) / 2
            z = z1 if abs(z1 - z_0) >= abs(z2 - z_0) else z2

            zx, zy = z.real, z.imag

            dx, dy = zx - x_0, zy - y_0
            r_sq = dx**2 + dy**2

            if r_sq <= R**2:
                return np.array([0.0, 0.0, 0.0])

            vx = U * np.cos(alpha) - U * R**2 * ((dx**2 - dy**2) * np.cos(alpha) + 2 * (dx * dy) * np.sin(alpha)) / (dx**2 + dy**2)**2 - (gamma * dy) / (2 * PI * (dx**2 + dy**2))
            vy = U * np.sin(alpha) - U * R**2 * (2 * (dx * dy) * np.cos(alpha) - (dx**2 - dy**2) * np.sin(alpha)) / (dx**2 + dy**2)**2 + (gamma * dx) / (2 * PI * (dx**2 + dy**2))
            
            jx = 1 - (zx**2 - zy**2) / (zx**2 + zy**2)**2
            jy = (2 * zx * zy) / (zx**2 + zy**2)**2

            denom = jx**2 + jy**2
            if denom < 1e-8:
                return np.array([0.0, 0.0, 0.0])

            Vx = (vx * jx - vy * jy) / (jx**2 + jy**2)
            Vy = (vx * jy + vy * jx) / (jx**2 + jy**2)

            return np.array([Vx, Vy, 0.0]) * zeta_unit_scale

        zeta_field = ArrowVectorField(
            zeta_func,
            x_range=[zeta_x_min, zeta_x_max, 0.5],
            y_range=[zeta_y_min, zeta_y_max - zeta_unit_scale, 0.5],
        )
        zeta_field.set_color(WHITE)
        self.play(*[GrowArrow(vec) for vec in zeta_field])
        self.wait()

        zeta_stream_lines = StreamLines(
            zeta_func,
            x_range=[zeta_x_min, zeta_x_max - 3 * zeta_unit_scale, 0.25],
            y_range=[zeta_y_min, zeta_y_max, 0.1],
            stroke_width=3.5,
            max_anchors_per_line=30,
            colors=[BLUE_D, TEAL, GREEN, YELLOW, RED],
            min_color_scheme_value=0.0,
            max_color_scheme_value=1.714 * zeta_unit_scale,
            opacity=0.75,
        )
        self.add(zeta_stream_lines)
        zeta_stream_lines.start_animation(warm_up=True, flow_speed=U)
        self.wait(6)

#----------------------------------------------------------------------------------------
#----------------------SCENE!!!--------------------------------------------------------------------------

class ModelingAirflow(Scene):

    def construct(self):
        R = 1.1
        U = 1
        alpha = PI/36
        a = 1
        beta = PI/30
        gamma = -4 * PI * U * R * np.sin(alpha + beta)
        z_0 = a - R * np.e**(-1j*beta)
        x_0, y_0 = z_0.real, z_0.imag

        header = Text('Modeling Airflow with Joukowski').to_edge(UP, buff=0.35)

#----------------Z Plane-------------------------------------------

        z_scale_y = 3
        z_scale_x = z_scale_y * 1.5

        z_plane = ComplexPlane(
            x_range=[-6, 6, 2],
            y_range=[-4, 4, 2],
            x_length=z_scale_x,
            y_length=z_scale_y,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        z_plane.add_coordinates()
        z_plane.to_edge(LEFT, buff=0.75)

        z_x_min, z_y_min, _ = z_plane.c2p(-6, -4)
        z_x_max, z_y_max, _ = z_plane.c2p(6, 4)
        z_unit_scale = z_plane.get_x_unit_size()

        def circle_param(theta):
            z = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta))
            return z_plane.n2p(z)

        circle = ParametricFunction(
            circle_param,
            t_range=[-beta, 2 * PI - beta],
            color = PINK,
        )
        circle.set_fill(PINK, opacity=0.2)

        z_title = Tex(r"z Plane").scale(0.75).next_to(z_plane, UP, buff=0.2)

        def z_func(p):
            z = z_plane.p2n(p) - z_0
            x, y = z.real, z.imag
            r_sq = (x)**2 + (y)**2

            if r_sq < R**2:
                return np.array([0.0, 0.0, 0.0])

            #x and y are ALREADY transformed
            vx = U * np.cos(alpha) - U * R**2 * ((x**2 - y**2) * np.cos(alpha) + 2 * (x * y) * np.sin(alpha)) / (x**2 + y**2)**2 - (gamma * y) / (2 * PI * (x**2 + y**2))
            vy = U * np.sin(alpha) - U * R**2 * (2 * (x * y) * np.cos(alpha) - (x**2 - y**2) * np.sin(alpha)) / (x**2 + y**2)**2 + (gamma * x) / (2 * PI * (x**2 + y**2))
            return np.array([vx, vy, 0.0]) * z_unit_scale

        z_field = ArrowVectorField(
            z_func,
            x_range=[z_x_min, z_x_max, 0.5],
            y_range=[z_y_min, z_y_max - z_unit_scale, 0.5],
        )
        z_field.set_color(RED_C)

        z_stream_lines = StreamLines(
            z_func,
            x_range=[z_x_min, z_x_max - 3 * z_unit_scale, 0.25],
            y_range=[z_y_min, z_y_max - 0.5 * z_unit_scale, 0.1],
            stroke_width=3.5,
            max_anchors_per_line=30,
            # virtual_time=3,
            # colors=[BLUE_D, TEAL, GREEN, YELLOW, RED],
            # min_color_scheme_value = 0.0,
            # max_color_scheme_value = 2.382 * z_unit_scale,
            color = BLUE_D,
            opacity=0.75,
        )

        divider = Line(UP*2, DOWN*2, stroke_width=2).shift(LEFT*1)

        complex_velocity_formula = MathTex(r"\overline{(\frac{df}{dz})}=\text{complex velocity; let } z'= z-z_0").scale(0.5).next_to(divider, RIGHT, buff=1.25).shift(UP*2).set_color(YELLOW)
        f_prime_velocity = MathTex(r"f(z)=Uz'e^{-i\alpha}+\frac{UR^2e^{i\alpha}}{z'}+\frac{-i\Gamma}{2\pi}\ln{(\frac{z'e^{-i\alpha}}{R})}").scale(0.5).next_to(complex_velocity_formula, DOWN, buff=0.25)
        derivative_f_prime_velocity = MathTex(r"\frac{df}{dz} = Ue^{-i\alpha}-\frac{UR^2e^{i\alpha}}{z'^2}-\frac{i\Gamma}{2\pi z'}").scale(0.5).next_to(f_prime_velocity, DOWN, buff=0.25)
        complex_velocity = MathTex(r"\text{complex velocity} = \overline{(\frac{df}{dz})} = Ue^{i\alpha} - \frac{UR^2e^{-i\alpha}}{\overline{z'}^2}+\frac{i\Gamma}{2\pi \overline{z'}}").scale(0.5).next_to(derivative_f_prime_velocity, DOWN, buff=0.25)

#----------------Zeta Plane-------------------------------------------

        zeta_scale_y = 3
        zeta_scale_x = zeta_scale_y * 1.5

        zeta_plane = ComplexPlane(
            x_range=[-6, 6, 2],
            y_range=[-4, 4, 2],
            x_length=zeta_scale_x,
            y_length=zeta_scale_y,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        zeta_plane.add_coordinates()
        zeta_plane.to_edge(LEFT, buff=0.75)

        zeta_x_min, zeta_y_min, _ = zeta_plane.c2p(-6, -4)
        zeta_x_max, zeta_y_max, _ = zeta_plane.c2p(6, 4)
        zeta_unit_scale = zeta_plane.get_x_unit_size()

        def airfoil_param(theta):
            zeta = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)) + (1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)))**(-1)
            return zeta_plane.n2p(zeta)

        airfoil = ParametricFunction(
            airfoil_param,
            t_range=[-beta, 2* PI - beta],
            color = PINK,
        )
        airfoil.set_fill(PINK, opacity=0.2)

        zeta_title = Tex(r"$\zeta$ Plane").scale(0.75).next_to(zeta_plane, UP, buff=0.2)

        def zeta_func(p):

            zeta = zeta_plane.p2n(p)

            root = np.sqrt(complex(zeta**2 - 4))
            z1 = (zeta + root) / 2
            z2 = (zeta - root) / 2
            z = z1 if abs(z1 - z_0) >= abs(z2 - z_0) else z2

            zx, zy = z.real, z.imag

            dx, dy = zx - x_0, zy - y_0
            r_sq = dx**2 + dy**2

            if r_sq <= R**2:
                return np.array([0.0, 0.0, 0.0])

            vx = U * np.cos(alpha) - U * R**2 * ((dx**2 - dy**2) * np.cos(alpha) + 2 * (dx * dy) * np.sin(alpha)) / (dx**2 + dy**2)**2 - (gamma * dy) / (2 * PI * (dx**2 + dy**2))
            vy = U * np.sin(alpha) - U * R**2 * (2 * (dx * dy) * np.cos(alpha) - (dx**2 - dy**2) * np.sin(alpha)) / (dx**2 + dy**2)**2 + (gamma * dx) / (2 * PI * (dx**2 + dy**2))
            
            jx = 1 - (zx**2 - zy**2) / (zx**2 + zy**2)**2
            jy = (2 * zx * zy) / (zx**2 + zy**2)**2

            denom = jx**2 + jy**2
            if denom < 1e-8:
                return np.array([0.0, 0.0, 0.0])

            Vx = (vx * jx - vy * jy) / (jx**2 + jy**2)
            Vy = (vx * jy + vy * jx) / (jx**2 + jy**2)

            return np.array([Vx, Vy, 0.0]) * zeta_unit_scale

        zeta_field = ArrowVectorField(
            zeta_func,
            x_range=[zeta_x_min, zeta_x_max, 0.5],
            y_range=[zeta_y_min, zeta_y_max - zeta_unit_scale, 0.5],
        )
        zeta_field.set_color(RED_C)

        zeta_stream_lines = StreamLines(
            zeta_func,
            x_range=[zeta_x_min, zeta_x_max - 3 * zeta_unit_scale, 0.25],
            y_range=[zeta_y_min, zeta_y_max - 0.5 * zeta_unit_scale, 0.1],
            stroke_width=3.5,
            max_anchors_per_line=30,
            # colors=[BLUE_D, TEAL, GREEN, YELLOW, RED],
            # min_color_scheme_value=0.0,
            # max_color_scheme_value=1.714 * zeta_unit_scale,
            color = [BLUE_D],
            opacity=0.75,
        )

        zeta_velocity = MathTex(r"\overline{(\frac{df}{d\zeta})}=\text{complex velocity}").scale(0.5).shift(RIGHT*3).shift(UP*2).set_color(YELLOW)
        chain_rule = MathTex(
            r"=\overline{(", r"\frac{df}{dz}\cdot\frac{dz}{d\zeta})}=\overline{(",
            r"\frac{df}{dz}", r"/", r"\frac{d\zeta}{dz}", r")}"
        ).scale(0.5).next_to(zeta_velocity, DOWN, buff=0.25)
        chain_rule.set_color_by_tex(r"\frac{df}{dz}", BLUE)
        chain_rule.set_color_by_tex(r"\frac{d\zeta}{dz}", GREEN)
        dfdz = MathTex(r"\frac{df}{dz} = Ue^{-i\alpha}-\frac{UR^2e^{i\alpha}}{z'^2}+\frac{i\Gamma}{2\pi z'}").scale(0.5).next_to(chain_rule, DOWN, buff=0.25).set_color(BLUE)
        dzetadzl1 = MathTex(r"\frac{d}{dz}(\zeta) = \frac{d}{dz}(z+\frac{1}{z})").scale(0.5).next_to(dfdz, DOWN, buff=0.25).set_color(GREEN)
        dzetadzl2 = MathTex(r"\frac{d\zeta}{dz} = 1-\frac{1}{z^2}").scale(0.5).next_to(dzetadzl1, DOWN, buff=0.25).set_color(GREEN)
        dfdz_final = MathTex(r"\frac{df}{dz}/\frac{d\zeta}{dz}=[Ue^{-i\alpha}-\frac{UR^2e^{i\alpha}}{z'^2}-\frac{i\Gamma}{2\pi z'}]\cdot[1-\frac{1}{z^2}]^{-1}").scale(0.5).next_to(dzetadzl2, DOWN, buff=0.25)
        dfdz_conjugate = MathTex(r"\overline{(\frac{df}{d\zeta})}=\text{complex velocity}=[Ue^{i\alpha}-\frac{UR^2e^{-i\alpha}}{\overline{z'}^2}+\frac{i\Gamma}{2\pi \overline{z'}}]\cdot[1-\frac{1}{\overline{z}^2}]^{-1}").scale(0.5).next_to(dfdz_final, DOWN, buff=0.25)


#------------Sequencing----------------------------------------
        self.play(Create(header))
        self.play(Create(z_plane))
        self.play(Create(z_title))
        self.play(Create(circle))
        self.play(Create(divider))

        self.play(Create(complex_velocity_formula))
        self.play(Create(f_prime_velocity))
        self.play(Create(derivative_f_prime_velocity))
        self.play(Create(complex_velocity))

        self.wait(2)
        self.play(*[GrowArrow(vec) for vec in z_field])
        self.wait(3)
        self.add(z_stream_lines)
        z_stream_lines.start_animation(warm_up=True, flow_speed=U)
        self.wait(6)
        z_math_equations = VGroup(complex_velocity_formula, f_prime_velocity, derivative_f_prime_velocity, complex_velocity)
        self.play(
            Uncreate(z_math_equations),
            FadeOut(divider)
        )
        self.wait(2)

        zeta_group = VGroup(zeta_plane, zeta_title, airfoil)
        zeta_group.to_edge(RIGHT, buff=0.75)
        self.play(
            Create(zeta_group)
        )
        self.wait(2)
        self.play(
            Uncreate(z_stream_lines),
            Uncreate(z_field),
            Uncreate(z_plane),
            Uncreate(z_title),
            Uncreate(circle),
        )
        self.wait(1.5)
        self.play(zeta_group.animate.to_edge(LEFT, buff=0.75))
        self.play(FadeIn(divider))
        self.wait(2)
        self.play(Create(zeta_velocity))
        self.play(Create(chain_rule))
        self.play(Create(dfdz))
        self.play(Create(dzetadzl1))
        self.play(Create(dzetadzl2))
        self.play(Create(dfdz_final))
        self.play(Create(dfdz_conjugate))
        self.wait(2)
        self.play(*[GrowArrow(vec) for vec in zeta_field])
        self.wait(3)
        self.add(zeta_stream_lines)
        zeta_stream_lines.start_animation(warm_up=True, flow_speed=U)
        self.wait(6)