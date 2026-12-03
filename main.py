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
        self.wait(3.5)
        self.play(
            Create(arrow),
            Create(question_mark)
        )
        self.wait(4)
        self.play(Create(text))
        self.wait(9)

#----------------------------------------------------------------------------------------
#----------------------SCENE!!!--------------------------------------------------------------------------

class Introduction(Scene):
    def construct(self):
        header = Text('Who Was Joukowski?').to_edge(UP, buff=0.35)
        self.play(Create(header))
        self.wait()

        text_l0 = Text('Nikolai Joukowski').next_to(header, DOWN, buff=0.2).scale(0.5)
        self.play(Create(text_l0))
        breakline = Text('-------').next_to(text_l0, DOWN, buff=0.2).scale(0.5)
        self.add(breakline)
        self.wait()

        text_l1 = Text('Russian mathematician and engineer').next_to(breakline, DOWN, buff=0.2).scale(0.5)
        self.play(Create(text_l1))
        self.wait()

        text_l2 = Text('"The father of Russian aviation"').next_to(text_l1, DOWN, buff=0.2).scale(0.5)
        self.play(Create(text_l2))
        self.wait(4.5)

        text_l3 = Text('ND Brashman prize, Head of Department of Mechanics at Moscow University').next_to(text_l2, DOWN, buff=0.2).scale(0.5)
        self.play(Create(text_l3))
        self.wait(20.5)

        text_l4 = Text('1906 Publication:').next_to(text_l3, DOWN, buff=0.2).scale(0.5)
        self.play(Create(text_l4))
        self.wait(1)

        text_l5 = Text('The Kutta-Joukowski Theorem').next_to(text_l4, DOWN, buff=0.2).scale(0.5).set_color(BLUE)
        self.play(Create(text_l5))
        self.wait(2)

        self.play(
            Uncreate(breakline),
            Uncreate(text_l0),
            Uncreate(text_l1),
            Uncreate(text_l2),
            Uncreate(text_l3),
            Uncreate(text_l4)
        )

        self.play(text_l5.animate.next_to(header, DOWN, buff=0.2))
        text_l6 = MathTex(r" L' = \rho V \Gamma\text{, where:}").next_to(text_l0, DOWN, buff=0.2).scale(0.6)
        text_l7 = MathTex(r"L' = \text{lift per unit span}").next_to(text_l6, DOWN, buff=0.2).scale(0.6)
        text_l8 = MathTex(r"\rho = \text{fluid density}").next_to(text_l7, DOWN, buff=0.2).scale(0.6)
        text_l9 = MathTex(r"V = \text{free stream velocity}").next_to(text_l8, DOWN, buff=0.2).scale(0.6)
        self.play(
            Create(text_l6),
            Create(text_l7),
            Create(text_l8),
            Create(text_l9)
        )
        self.wait(12)
        text_l10 = MathTex(r"\text{What is }\Gamma {?}").next_to(text_l9, DOWN, buff=0.2).scale(0.6).set_color(GREEN)
        self.play(Create(text_l10))
        self.wait(20)

#----------------------------------------------------------------------------------------
#----------------------SCENE!!!--------------------------------------------------------------------------

class EstablishingBasics(Scene):
    def construct(self):
        header = Text('Establishing Fundamentals').to_edge(UP, buff=0.35)
        self.play(Create(header))
        self.wait(7)

        polar_coords_label = Text('What are Polar Coordinates?', font_size=25).next_to(header, DOWN, buff=0.5)
        complex_plane = ComplexPlane(
            x_range=[-2, 2, 1],
            y_range=[-2, 2, 1],
            x_length=4,
            y_length=4,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        complex_plane.add_coordinates()
        self.play(Create(polar_coords_label))
        self.play(Create(complex_plane))

        point = Dot(point=complex_plane.c2p(1, 1), color=PINK, radius=0.05)
        self.wait(3)
        self.play(Create(point))
        self.wait(0.5)
        arrow = Arrow(ORIGIN, [1, 1, 0], stroke_width=2, max_tip_length_to_length_ratio=0.1, buff = 0, color=PINK)
        self.play(Create(arrow))

        p1 = complex_plane.c2p(1, 1)
        p2 = complex_plane.c2p(1, 0)
        origin = complex_plane.c2p(0, 0)

        angle = Angle.from_three_points(p2, origin, p1, radius=0.4, color=BLUE)

        arc_center = angle.point_from_proportion(0.5)
        direction = normalize(arc_center - origin)
        label = MathTex(r"\theta", color=BLUE).move_to(arc_center + direction * 0.2).scale(0.6)

        self.play(Create(angle))
        self.play(Write(label)) 

        polar_formula = MathTex(r"P = Re^{i\theta}").to_edge(LEFT, buff=1.5).shift(UP * 0.5)
        self.play(Write(polar_formula))
        conversion = MathTex(r"=R\cos{(\theta)} + iR\sin{(\theta)}").next_to(polar_formula, DOWN, buff=0.2).scale(0.6)
        self.wait(7)
        self.play(Write(conversion))
        conjugate = MathTex(r"\overline{P}=Re^{-i\theta}").next_to(conversion, DOWN, buff=0.2).scale(1)
        self.wait(9)
        self.play(Write(conjugate))
        self.wait(8)

        self.play(
            Uncreate(polar_coords_label),
            Uncreate(complex_plane),
            Uncreate(point),
            Uncreate(arrow),
            Uncreate(angle),
            Uncreate(label),
            Uncreate(polar_formula),
            Uncreate(conversion),
            Uncreate(conjugate)
        )

        variables = Text('Defining Our Variables:', font_size=25).next_to(header, DOWN, buff=0.5)
        self.play(Create(variables))
        circulation = MathTex(r"\text{Circulation}=\Gamma").next_to(variables, DOWN, buff=0.2).scale(0.6)
        self.play(Create(circulation))
        self.wait(11.5)
        flow_speed = MathTex(r"\text{Flow Speed}=U").next_to(circulation, DOWN, buff=0.2).scale(0.6)
        self.play(Create(flow_speed))
        self.wait(7)
        aoa = MathTex(r"\text{Angle of Attack}=\alpha").next_to(flow_speed, DOWN, buff=0.2).scale(0.6)
        self.play(Create(aoa))

        zeta_scale_y = 7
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
        zeta_plane.shift(DOWN * 1)

        R = 1.1
        beta = PI/30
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
        self.wait(3)

        chord = Line(zeta_plane.c2p(-2,0), zeta_plane.c2p(2,0), color=BLUE)
        self.play(Create(chord))
        self.wait(3)

        flow_direction = Line(zeta_plane.c2p(-2, -1), zeta_plane.c2p(2,0), color=WHITE)
        self.play(Create(flow_direction))
        self.wait(4)

        aoa_angle = Angle(chord, flow_direction, radius=0.8, color=YELLOW, quadrant=(-1, -1))
        aoa_label = MathTex(r"\alpha", color=YELLOW).move_to(
            Angle(chord, flow_direction, radius=1.2, quadrant=(-1, -1), color=YELLOW).point_from_proportion(0.5)
        ).scale(0.7)
        self.play(Create(aoa_angle), Create(aoa_label))
        self.wait(4)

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

        offset_text_l1 = MathTex(r"\text{Circle offset by } z_0 \text{;}").scale(0.7)
        offset_text_l2 = MathTex(r"z_0 = 1 - Re^{-i \beta}").scale(0.75).next_to(offset_text_l1, DOWN, buff=0.2).set_color(YELLOW)

        circle_formula = MathTex(r"z = 1+R[e^{i\theta}-e^{-i\beta}]").scale(0.6).next_to(z_plane, DOWN, buff=0.3).set_color(PINK)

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

        airfoil_formula = MathTex(r"\zeta = 1+R[e^{i\theta}-e^{-i\beta}] + (1+R[e^{i\theta}-e^{-i\beta}])^{-1}").scale(0.6).next_to(zeta_plane, DOWN, buff=0.3).set_color(PINK).shift(LEFT * 0.25)

        
#------------Sequencing----------------------------------------

        self.play(Create(header))
        self.wait(2)

        # 0:03 z-plane
        self.play(
            Create(z_plane),
            Create(z_title)
        )
        self.wait(6)  # -> 0:10

        # 0:10 circle
        self.play(Create(circle))
        self.wait(1)  # -> 0:12

        # 0:12 z_0 / offset text (same lifetime as before: 1s create + 2s hold, then removed)
        self.play(
            Create(circle_center),
            Create(radius_line),
            Create(z_0_line),
            Create(beta_display),
            Create(radius_display),
            Create(offset_text_l1),
            Create(offset_text_l2),
        )
        self.wait(2)
        self.play(
            Uncreate(offset_text_l1),
            Uncreate(offset_text_l2)
        )  # ends 0:16
        self.wait(11)  # -> 0:27

        # 0:27 parameterization equation
        self.play(Create(circle_formula))
        self.wait(8)  # -> 0:36

        # 0:36 zeta plane
        self.play(
            Create(zeta_plane),
            Create(zeta_title)
        )
        self.wait(2)  # -> 0:39

        self.play(
            Create(arrow),
            Create(question_mark)
        )
        self.wait(2)  # -> 0:42

        # 0:42 zeta equation
        self.play(
            Uncreate(question_mark),
            Create(joukowski_transform)
        )
        self.wait(12)  # -> 0:55

        # 0:55 airfoil + tracing dot
        self.play(
            Create(airfoil),
            MoveAlongPath(tracing_dot, get_circle()),
            run_time=6,
            rate_functions=linear
        )  # ends 1:01
        self.play(FadeOut(tracing_dot))  # ends 1:02
        self.wait(6)  # -> 1:08

        # 1:08 airfoil parameterization equation
        self.play(Create(airfoil_formula))
        self.wait(4)  # -> 1:13

        # 1:13 effects of beta and R begin
        self.play(
            beta_tracker.animate.set_value(PI/18),
            run_time=3
        )
        self.wait(1)
        self.play(
            R_tracker.animate.set_value(1.3),
            run_time=3
        )
        self.wait(2)
        # self.play(
        #     beta_tracker.animate.set_value(PI/30),
        #     run_time=3
        # )
        # self.wait(1)
        # self.play(
        #     R_tracker.animate.set_value(1.1),
        #     run_time=3
        # )
        # self.wait(2)

        # --- everything below is unchanged ---
        self.play(
            Uncreate(z_plane),
            Uncreate(circle),
            Uncreate(z_title),
            Uncreate(circle_center),
            Uncreate(radius_line),
            Uncreate(z_0_line),
            Uncreate(beta_display),
            Uncreate(radius_display),
            Uncreate(zeta_plane),
            Uncreate(zeta_title),
            Uncreate(arrow),
            Uncreate(joukowski_transform),
            Uncreate(airfoil_formula),
            Uncreate(airfoil),
            Uncreate(tracing_dot),
        )
        self.play(
            circle_formula.animate.next_to(header, DOWN, buff=0.5)
        )
        note_l1 = MathTex(r"\text{Of note: trailing edge occurs at }\theta = 0\text{, therefore the trailing edge occurs at:}").scale(0.6).next_to(circle_formula, DOWN, buff=0.2)
        note_l2 = MathTex(r"z=1-Re^{-i\beta}").scale(0.6).next_to(note_l1, DOWN, buff=0.2)
        self.play(
            Create(note_l1),
            Create(note_l2)
        )
        self.wait(15)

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
        # 0:00 header
        self.play(Create(header))
        self.wait(5)  # -> 0:06

        # 0:06 z plane (plane, title, circle, divider: 4s total)
        self.play(Create(z_plane))
        self.play(Create(z_title))
        self.play(Create(circle))
        self.play(Create(divider))  # -> 0:10

        # 0:10 z-plane equations
        self.play(Create(complex_velocity_formula))
        self.play(Create(f_prime_velocity))
        self.play(Create(derivative_f_prime_velocity))
        self.play(Create(complex_velocity))  # -> 0:14
        self.wait(34)  # -> 0:48

        # 0:48 z vector field
        self.play(*[GrowArrow(vec) for vec in z_field])  # -> 0:49
        self.wait(1)  # -> 0:50

        # 0:50 z stream lines
        self.add(z_stream_lines)
        z_stream_lines.start_animation(warm_up=True, flow_speed=U)
        self.wait(7)  # -> 0:57
        z_math_equations = VGroup(complex_velocity_formula, f_prime_velocity, derivative_f_prime_velocity, complex_velocity)
        self.play(
            Uncreate(z_math_equations),
            FadeOut(divider)
        )  # -> 0:58
        self.wait(2)  # -> 1:00

        # 1:00 zeta plane
        zeta_group = VGroup(zeta_plane, zeta_title, airfoil)
        zeta_group.to_edge(RIGHT, buff=0.75)
        self.play(Create(zeta_group))  # -> 1:01
        self.wait(2)  # -> 1:03
        self.play(
            Uncreate(z_stream_lines),
            Uncreate(z_field),
            Uncreate(z_plane),
            Uncreate(z_title),
            Uncreate(circle),
        )  # -> 1:04
        self.play(
            zeta_group.animate.to_edge(LEFT, buff=0.75),
            FadeIn(divider)
        )  # -> 1:05

        # 1:05 first set of zeta equations
        self.play(Create(zeta_velocity))
        self.play(Create(chain_rule))
        self.play(Create(dfdz))
        self.play(Create(dzetadzl1))
        self.play(Create(dzetadzl2))  # -> 1:10
        self.wait(8)  # -> 1:18

        # 1:18 second set of zeta equations
        self.play(Create(dfdz_final))
        self.play(Create(dfdz_conjugate))  # -> 1:20
        self.wait(50)  # -> 2:10

        # 2:10 zeta vector field
        self.play(*[GrowArrow(vec) for vec in zeta_field])  # -> 2:11
        self.wait(1)  # -> 2:12

        # 2:12 zeta stream lines
        self.add(zeta_stream_lines)
        zeta_stream_lines.start_animation(warm_up=True, flow_speed=U)
        self.wait(6)

#----------------------------------------------------------------------------------------
#----------------------SCENE!!!--------------------------------------------------------------------------

class FindingCirculation(Scene):

    def construct(self):
        R = 1.1
        U = 1
        alpha = PI/36
        a = 1
        beta = PI/30
        z_0 = a - R * np.e**(-1j*beta)
        x_0, y_0 = z_0.real, z_0.imag
        ex1_gamma = 1
        ex2_gamma = -4 * PI * U * R * np.sin(alpha + beta)

        header = Text('How Do We Find Circulation?').to_edge(UP, buff=0.35)

#-----------------------EX1----------------------------------

        ex1_scale_y = 1.75
        ex1_scale_x = ex1_scale_y * 3

        ex1_plane = ComplexPlane(
            x_range=[-3, 3, 1],
            y_range=[-1, 1, 1],
            x_length=ex1_scale_x,
            y_length=ex1_scale_y,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        ex1_plane.add_coordinates()
        ex1_plane.to_edge(LEFT, buff=0.75)

        ex1_x_min, ex1_y_min, _ = ex1_plane.c2p(-3, -1)
        ex1_x_max, ex1_y_max, _ = ex1_plane.c2p(3, 1)
        ex1_unit_scale = ex1_plane.get_x_unit_size()

        def ex1_airfoil_param(theta):
            zeta = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)) + (1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)))**(-1)
            return ex1_plane.n2p(zeta)

        ex1_airfoil = ParametricFunction(
            ex1_airfoil_param,
            t_range=[-beta, 2* PI - beta],
            color = PINK,
        )
        ex1_airfoil.set_fill(PINK, opacity=0.2)

        # trailing_edge = Dot(ex1_plane.c2p(2,0), color=BLUE, radius=0.1)

        kutta_condition_l1 = Text("Kutta Condition: Airflow leaves the top and bottom of the trailing edge smoothly;", font_size=23, color=PURPLE_A).next_to(header, DOWN, buff=0.5)
        kutta_condition_l2 = Text("it does not wrap around, and there must be a point of stagnation at the trailing edge", font_size=23, color=PURPLE_A).next_to(kutta_condition_l1, DOWN, buff=0.2)

        def ex1_func(p):

            zeta = ex1_plane.p2n(p)

            root = np.sqrt(complex(zeta**2 - 4))
            z1 = (zeta + root) / 2
            z2 = (zeta - root) / 2
            z = z1 if abs(z1 - z_0) >= abs(z2 - z_0) else z2

            zx, zy = z.real, z.imag

            dx, dy = zx - x_0, zy - y_0
            r_sq = dx**2 + dy**2

            if r_sq <= R**2:
                return np.array([0.0, 0.0, 0.0])

            vx = U * np.cos(alpha) - U * R**2 * ((dx**2 - dy**2) * np.cos(alpha) + 2 * (dx * dy) * np.sin(alpha)) / (dx**2 + dy**2)**2 - (ex1_gamma * dy) / (2 * PI * (dx**2 + dy**2))
            vy = U * np.sin(alpha) - U * R**2 * (2 * (dx * dy) * np.cos(alpha) - (dx**2 - dy**2) * np.sin(alpha)) / (dx**2 + dy**2)**2 + (ex1_gamma * dx) / (2 * PI * (dx**2 + dy**2))
            
            jx = 1 - (zx**2 - zy**2) / (zx**2 + zy**2)**2
            jy = (2 * zx * zy) / (zx**2 + zy**2)**2

            denom = jx**2 + jy**2
            if denom < 1e-8:
                return np.array([0.0, 0.0, 0.0])

            Vx = (vx * jx - vy * jy) / (jx**2 + jy**2)
            Vy = (vx * jy + vy * jx) / (jx**2 + jy**2)

            return np.array([Vx, Vy, 0.0]) * ex1_unit_scale

        ex1_stream_lines = StreamLines(
            ex1_func,
            x_range=[ex1_x_min, ex1_x_max - 3 * ex1_unit_scale, 0.25],
            y_range=[ex1_y_min + 0.5 * ex1_unit_scale, ex1_y_max - 0.5 * ex1_unit_scale, 0.1],
            stroke_width=3.5,
            max_anchors_per_line=30,
            color = [BLUE_D],
            opacity=0.75,
        )

        ex1_description = Text("Condition Not Met", font_size=25, color=PURPLE_A).next_to(ex1_airfoil, DOWN, buff=1)

#--------------EX2-------------------------------------

        ex2_scale_y = 1.75
        ex2_scale_x = ex2_scale_y * 3

        ex2_plane = ComplexPlane(
            x_range=[-3, 3, 1],
            y_range=[-1, 1, 1],
            x_length=ex2_scale_x,
            y_length=ex2_scale_y,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )
        ex2_plane.add_coordinates()
        ex2_plane.to_edge(RIGHT, buff=0.75)

        ex2_x_min, ex2_y_min, _ = ex2_plane.c2p(-3, -1)
        ex2_x_max, ex2_y_max, _ = ex2_plane.c2p(3, 1)
        ex2_unit_scale = ex2_plane.get_x_unit_size()

        def ex2_airfoil_param(theta):
            zeta = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)) + (1 + R * (np.exp(1j * theta) - np.exp(-1j * beta)))**(-1)
            return ex2_plane.n2p(zeta)

        ex2_airfoil = ParametricFunction(
            ex2_airfoil_param,
            t_range=[-beta, 2* PI - beta],
            color = PINK,
        )
        ex2_airfoil.set_fill(PINK, opacity=0.2)

        def ex2_func(p):

            zeta = ex2_plane.p2n(p)

            root = np.sqrt(complex(zeta**2 - 4))
            z1 = (zeta + root) / 2
            z2 = (zeta - root) / 2
            z = z1 if abs(z1 - z_0) >= abs(z2 - z_0) else z2

            zx, zy = z.real, z.imag

            dx, dy = zx - x_0, zy - y_0
            r_sq = dx**2 + dy**2

            if r_sq <= R**2:
                return np.array([0.0, 0.0, 0.0])

            vx = U * np.cos(alpha) - U * R**2 * ((dx**2 - dy**2) * np.cos(alpha) + 2 * (dx * dy) * np.sin(alpha)) / (dx**2 + dy**2)**2 - (ex2_gamma * dy) / (2 * PI * (dx**2 + dy**2))
            vy = U * np.sin(alpha) - U * R**2 * (2 * (dx * dy) * np.cos(alpha) - (dx**2 - dy**2) * np.sin(alpha)) / (dx**2 + dy**2)**2 + (ex2_gamma * dx) / (2 * PI * (dx**2 + dy**2))
            
            jx = 1 - (zx**2 - zy**2) / (zx**2 + zy**2)**2
            jy = (2 * zx * zy) / (zx**2 + zy**2)**2

            denom = jx**2 + jy**2
            if denom < 1e-8:
                return np.array([0.0, 0.0, 0.0])

            Vx = (vx * jx - vy * jy) / (jx**2 + jy**2)
            Vy = (vx * jy + vy * jx) / (jx**2 + jy**2)

            return np.array([Vx, Vy, 0.0]) * ex2_unit_scale

        ex2_stream_lines = StreamLines(
            ex2_func,
            x_range=[ex2_x_min, ex2_x_max - 3 * ex2_unit_scale, 0.25],
            y_range=[ex2_y_min + 0.5 * ex2_unit_scale, ex2_y_max - 0.5 * ex2_unit_scale, 0.1],
            stroke_width=3.5,
            max_anchors_per_line=30,
            color = [BLUE_D],
            opacity=0.75,
        )

        ex2_description = Text("Condition Met", font_size=25, color=PURPLE_A).next_to(ex2_airfoil, DOWN, buff=1)

#---------general----------------------------

        divider = Line(UP*0.8, DOWN*0.8, stroke_width=2)
        kutta_condition_l3 = Text("Velocity must equal zero at the trailing edge", font_size=23, color=GREEN).next_to(kutta_condition_l2, DOWN, buff=4)

        calculations_l1 = MathTex(r"\text{Recall: velocity at point z}=[Ue^{i\alpha}-\frac{UR^2e^{-i\alpha}}{\overline{z'}^2}+\frac{i\Gamma}{2\pi \overline{z'}}]\cdot[1-\frac{1}{\overline{z}^2}]^{-1} \text{, where } z' = z-z_0").next_to(kutta_condition_l1, DOWN, buff=0.2).scale(0.5)
        calculations_l2 = MathTex(r"\text{Also recall: trailing point occurs at } z=1-Re^{-i\beta}\text{, therefore:}").next_to(calculations_l1, DOWN, buff=0.2).scale(0.5)
        calculations_l3 = MathTex(r"z' = 1 - (1 - Re^{-i\beta}) = Re^{-i\beta}\text{; } \overline{z'} = Re^{i\beta}").next_to(calculations_l2, DOWN, buff=0.2).scale(0.5)
        calculations_l4 = MathTex(r"Ue^{i\alpha}-\frac{UR^2e^{-i\alpha}}{\overline{(Re^{i\beta})}^2}+\frac{i\Gamma}{2\pi Re^{i\beta}}=0").next_to(calculations_l3, DOWN, buff=0.2).scale(0.5)
        calculations_l5 = MathTex(r"U[e^{i\alpha}-\frac{e^{-i\alpha}}{e^{2i\beta}}]=\frac{-i\Gamma}{2\pi Re^{i\beta}}").next_to(kutta_condition_l1, DOWN, buff=0.2).scale(0.75)
        calculations_l6 = MathTex(r"\frac{2\pi RU}{-i}[e^{i(\alpha+\beta)}-e^{-i(\alpha+\beta)}]=\Gamma").next_to(calculations_l5, DOWN, buff=0.2).scale(0.5)
        calculations_l7 = MathTex(r"\frac{2\pi RU}{-i}[i\sin{(\alpha+\beta)}-(-i\sin{(\alpha+\beta)})]=\Gamma").next_to(calculations_l6, DOWN, buff=0.2).scale(0.5)
        calculations_l8 = MathTex(r"-4\pi RU\sin{(\alpha+\beta)}=\Gamma").next_to(calculations_l7, DOWN, buff=0.2).scale(0.5).set_color(BLUE)

#---------sequencing-----------------------

        # 0:00 opening
        self.play(
            Create(header),
            # Create(ex1_plane),
            Create(ex1_airfoil),
            Create(ex2_airfoil),
            # Create(trailing_edge),
            Create(kutta_condition_l1),
            Create(kutta_condition_l2),
            Create(divider)
        )  # -> 0:01
        self.wait(2)  # -> 0:03
        self.add(ex1_stream_lines)
        ex1_stream_lines.start_animation(warm_up=True, flow_speed=U)
        self.add(ex2_stream_lines)
        ex2_stream_lines.start_animation(warm_up=True, flow_speed=U)
        self.play(
            Create(ex1_description),
            Create(ex2_description)
        )  # -> 0:04
        self.wait(2)  # -> 0:06
        self.play(Create(kutta_condition_l3))  # -> 0:07
        self.wait(2)  # -> 0:09
        self.remove(
            ex1_stream_lines,
            ex2_stream_lines
        )
        self.play(
            Uncreate(ex1_airfoil),
            Uncreate(ex2_airfoil),
            Uncreate(kutta_condition_l1),
            Uncreate(kutta_condition_l2),
            Uncreate(divider),
            Uncreate(ex1_description),
            Uncreate(ex2_description)
        )  # -> 0:10
        self.wait(34)  # -> 0:44 (was wait() = 1s)

        # 0:44 shift upward + equations together
        self.play(
            kutta_condition_l3.animate.next_to(header, DOWN, buff=0.5),
            Create(calculations_l1),
            Create(calculations_l2),
            Create(calculations_l3),
            Create(calculations_l4)
        )  # -> 0:45
        self.wait(3)  # -> 0:48
        self.play(
            Uncreate(kutta_condition_l3),
            Uncreate(calculations_l1),
            Uncreate(calculations_l2),
            Uncreate(calculations_l3)
        )  # -> 0:49
        self.play(calculations_l4.animate.next_to(header, DOWN, buff=0.2))  # -> 0:50
        self.play(
            Create(calculations_l5),
            Create(calculations_l6),
            Create(calculations_l7),
            Create(calculations_l8)
        )  # -> 0:51
        self.wait(60)  # -> 1:51 (was wait(3))

#----------------------------------------------------------------------------------------
#----------------------SCENE!!!--------------------------------------------------------------------------

class InSum(Scene):
    def construct(self):
        return