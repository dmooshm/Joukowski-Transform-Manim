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


class SideBySideParameterizations(Scene):
    def construct(self):
        R = 1.1
        U = 1
        alpha = 0
        a = 1
        beta = PI/30
        gamma = -4 * PI * U * R * np.sin(alpha + beta)
        zrangex = 6
        zrangey = 4
        zetarangex = 6
        zetarangey = 4
        z_0 = a - R * np.e**(-1j*beta)
        x_0, y_0 = z_0.real, z_0.imag

        z_plane = ComplexPlane(
            x_range=[-zrangex, zrangex, 1],
            y_range=[-zrangey, zrangey, 1],
            x_length=5,
            y_length=((2*zrangey*5)/(2*zrangex)),
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        ).add_coordinates(
            *[x for x in range(-6, 7) if x%3 == 0],
            *[complex(0, y) for y in range(-4, 5, 4) if y != 0],
        )

        zeta_plane = ComplexPlane(
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            x_length=5,
            y_length=8 * (5/14),
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3,
            },
        )

        z_title = MathTex("z \\text{ Plane}").next_to(z_plane, UP)
        zeta_title = MathTex("\\zeta\\text{ Plane}; \\zeta=z+\\frac{1}{z}").next_to(zeta_plane, UP)


        z_val = 1 + 1j
        zeta_val = 1 + 1j

######### z plane

        def circle_param(theta):
            z = 1 + R * (np.exp(1j * theta) - np.exp(-1j * beta))
            return z_plane.n2p(z)

        zcircle = ParametricFunction(
            circle_param,
            t_range=[-beta, 2 * PI - beta],
            color = YELLOW,
        )
        zcircle.set_fill(YELLOW, opacity=0.2)

        x_min, x_max = z_plane.get_left()[0], z_plane.get_right()[0]
        y_min, y_max = z_plane.get_bottom()[1], z_plane.get_top()[1]


        def func(p):
            z = z_plane.p2n(p)
            x, y = z.real - x_0, z.imag - y_0
            r_sq = (x)**2 + (y)**2

            if r_sq < R**2:
                return np.array([0.0, 0.0, 0.0])

            vx = U * np.cos(alpha) - U * R**2 * ((x**2 - y**2) * np.cos(alpha) + 2 * (x * y) * np.sin(alpha)) / (x**2 + y**2)**2 - (gamma * y) / (2 * PI * (x**2 + y**2))
            vy = U * np.sin(alpha) - U * R**2 * (2 * (x * y) * np.cos(alpha) - (x**2 - y**2) * np.sin(alpha)) / (x**2 + y**2)**2 + (gamma * x) / (2 * PI * (x**2 + y**2))
            return z_plane.n2p(complex(vx, vy)) - z_plane.n2p(0)

        z_field = ArrowVectorField(
            func,
            x_range=[x_min, x_max-(5/12), 0.35],
            y_range=[y_min+(5/12), y_max-(5/24), 0.2],
        )

        z_field.set_color(WHITE)

        z_stream_lines = StreamLines(
            func,
            x_range=[x_min, x_max-(5/4), 0.1],
            y_range=[y_min+(5/12), y_max-(5/24), 0.1],
            stroke_width=2,
            max_anchors_per_line=30,
            # virtual_time=3,
            colors=[BLUE, GREEN, YELLOW, RED],
            min_color_scheme_value=0.1 * U * 5/12,
            max_color_scheme_value=2.0 * U * 5/12,
        )

######### zeta plane


######### sequencing
        z_group = VGroup(z_plane, z_title, zcircle)
        zeta_group = VGroup(zeta_plane, zeta_title)

        self.play(
            Create(z_plane),
            Write(z_title),
        )
        self.wait(1)
        self.play(Create(zcircle))
        self.wait(3)
        self.play(z_group.animate.scale(1.5).shift(LEFT * 2), run_time=2)
        self.wait(1)
        z_field.scale(1.5).shift(LEFT * 2)
        self.play(*[GrowArrow(vec) for vec in z_field])
        self.wait(2)
        z_stream_lines.scale(1.5).shift(LEFT * 2)
        self.add(z_stream_lines)
        z_stream_lines.start_animation(warm_up=True, flow_speed=U)
        self.wait(6)


        # self.play(z_group.animate.shift(LEFT * 4), run_time=2)
        # self.wait(3)
        # self.play(
        #     Create(zeta_plane),
        #     Write(zeta_title),
        # )
        self.wait()

class IMTHEGOAT(Scene):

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
