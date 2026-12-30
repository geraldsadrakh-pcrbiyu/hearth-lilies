"""A heart of lilies, drawn with math. Needs only numpy and pygame."""
import math
import numpy as np

STORY = (("paper", 0.0), ("leaves", 2.1), ("lily", 3.2),
         ("ribbon", 6.6), ("petals", 8.3), ("light", 10.5))
GUST, DURATION = 13.7, 15.0
COLS, ROWS, CELL = 180, 145, (6, 8)
TAU, GOLDEN = math.tau, math.tau * 0.381966
NECK, ZOOM, EYE, MIDDLE = -1.36, 390, 7.0, -0.462
PETALS, DRIFT = 6, 48
HEARTS = 14

NIGHT = np.array((0.0040, 0.0020, 0.0035), np.float32)
LILY_THROAT = np.array((0.240, 0.300, 0.085), np.float32)
LILY_WHITE = np.array((0.760, 0.720, 0.745), np.float32)
LILY_PINK = np.array((0.680, 0.195, 0.365), np.float32)
LILY_SPOT = np.array((0.180, 0.025, 0.065), np.float32)
FILAMENT = np.array((0.620, 0.600, 0.480), np.float32)
ANTHER = np.array((0.360, 0.095, 0.025), np.float32)
PAPER = np.array((0.720, 0.700, 0.690), np.float32)
MOSS = np.array((0.008, 0.028, 0.010), np.float32)
FERN = np.array((0.060, 0.125, 0.035), np.float32)
SATIN = np.array((0.640, 0.110, 0.310), np.float32)
LOVE_PINK = np.array((0.880, 0.140, 0.460), np.float32)
WING_BLUE = np.array((0.160, 0.560, 0.960), np.float32)
WING_CYAN = np.array((0.560, 0.880, 1.000), np.float32)
PEARL = np.array((0.520, 0.450, 0.360), np.float32)
GOLD = np.array((0.120, 0.055, 0.045), np.float32)
PINK_GLOW = np.array((0.520, 0.060, 0.240), np.float32)


class Bouquet:
    def paper(self):
        for layer in range(3):
            v, u = self.grid(1.4, 4.4)
            turn = math.pi * u + 0.35 * (layer - 1)
            back = 0.5 - 0.5 * np.cos(turn)
            reach = 0.24 + 1.22 * back ** 0.7 - 0.06 * layer
            climb = v * (reach + 0.03 * np.sin(5 * turn + 2 * layer))
            pleat = np.sin(19 * turn + 3 * np.sin(2 * turn) + layer)
            flare = 0.12 + 0.03 * layer * v + 0.80 * climb ** 0.85
            flare = flare * (1 + 0.04 * pleat * (1 - 0.5 * v))
            lip = 0.09 * smooth(0.85, 1.0, v)
            x = np.sin(turn) * (flare + lip * back)
            z = np.cos(turn) * (0.10 + 0.34 * climb + lip) - 0.25 * climb
            shade = 0.78 + 0.18 * pleat + 0.30 * smooth(0.965, 0.98, v)
            self.add("paper", x, NECK + climb, z, tint(PAPER, shade))
        v, u = self.grid(0.5, 1.2)
        turn = math.pi * u
        pleat = np.sin(11 * turn + np.sin(3 * turn))
        flare = 0.12 + 0.22 * v ** 0.7 + 0.04 * pleat * v
        self.add("paper", np.sin(turn) * flare,
                 NECK - v * (0.32 + 0.02 * pleat),
                 np.cos(turn) * flare * 0.8,
                 tint(PAPER, 0.78 + 0.18 * pleat))

    def leaves(self):
        rng = np.random.default_rng(4)
        for k in range(30):
            t = TAU * (k + rng.uniform(0.2, 0.8)) / 30
            x, y = heart(t)
            way = math.atan2(y + 0.1, x) + rng.uniform(-0.5, 0.5)
            size = rng.uniform(0.30, 0.40)
            s, u = self.grid(size, 0.5 * size)
            wide = 0.30 * size * np.sin(math.pi * s ** 0.8) ** 0.8
            wide = wide * (1 + 0.10 * np.abs((s * 9) % 1 - 0.5))
            along, across = s * size, u * wide
            lift = 0.10 * s - 0.22 * s ** 3 + 0.35 * np.abs(across)
            vein = np.exp(-(u / 0.10) ** 2)
            rib = 0.5 + 0.5 * np.cos(TAU * (7 * s - 1.5 * np.abs(u)))
            color = mix(MOSS, FERN, 0.2 + 0.35 * rib * s + 0.45 * vein)
            c, d = math.cos(way), math.sin(way)
            self.add("leaves", 0.74 * x + c * along - d * across,
                     0.74 * y + d * along + c * across, lift, color, 0.12)
        for x, y, size in bed():
            s, u = self.grid(1.6, 0.05)
            self.add("leaves", x * s ** 1.6 + 0.018 * u,
                     NECK + (y - NECK) * s, 0.3 * s * (1 - s),
                     mix(MOSS, FERN, 0.4 + 0.3 * u))
        for k in range(140):
            t = TAU * (k // 10 + 0.5) / 14 + 0.10 * math.sin(k * 5)
            x, y = heart(t)
            far = 1.02 + 0.17 * (k * GOLDEN % 1)
            x, y, z = far * x, far * y + 0.05, 0.10 * math.sin(k)
            s, u = self.grid(0.05, 0.14)
            r = 0.024 * s * (0.75 + 0.25 * np.cos(5 * math.pi * u))
            self.add("leaves", x + r * np.cos(math.pi * u),
                     y + r * np.sin(math.pi * u), z + 0.4 * r,
                     mix(FERN, PEARL, smooth(0.0, 0.4, s)))
            s, u = self.grid(0.4, 0.02)
            a, b = heart(TAU * (k // 10 + 0.5) / 14)
            self.add("leaves", 0.8 * a + (x - 0.8 * a) * s + 0.004 * u,
                     0.8 * b + (y - 0.8 * b) * s ** 1.4,
                     z * s - 0.03, FERN * 0.8)

    def lily(self, seed, bloom=1.0):
        rng = np.random.default_rng(seed)
        for i in range(PETALS):
            is_inner = (i % 2 == 0)
            width = 0.34 if is_inner else 0.25
            s, u = self.grid(0.42, 0.46 if is_inner else 0.34)
            phi = TAU * i / PETALS + rng.uniform(-0.08, 0.08)

            shape = np.sin(math.pi * (0.06 + 0.94 * s) ** 0.88) ** 0.78
            across = u * width * shape
            length = 0.95 * (0.38 + 0.62 * bloom)

            flare = 0.22 + 0.95 * bloom * (s ** 1.35)
            r = 0.06 + flare * length * 0.88
            h = (0.72 * s - 0.44 * bloom * (s ** 2.6)) * length - 0.18
            cup = 0.09 * (u * u) * shape - 0.025 * np.exp(-(u / 0.18) ** 2) * shape
            ripple = 0.018 * np.sin(14 * s) * (np.abs(u) ** 2) * shape
            h = h + cup + ripple

            cos_p, sin_p = math.cos(phi), math.sin(phi)
            px = r * cos_p - across * sin_p
            py = r * sin_p + across * cos_p

            blush = smooth(0.95, 0.20, np.abs(u)) * smooth(0.95, 0.30, s)
            color = mix(LILY_WHITE, LILY_PINK, 0.78 * blush)
            throat = smooth(0.28, 0.06, s) * np.exp(-(u / 0.35) ** 2)
            color = mix(color, LILY_THROAT, throat)
            spots = np.sin(42 * s + 3.1 * i) * np.sin(24 * u + 1.7 * i)
            freckle = smooth(0.76, 0.92, spots) * smooth(0.18, 0.32, s) * smooth(0.72, 0.50, s)
            color = mix(color, LILY_SPOT, 0.75 * freckle)

            yield px, py, h, color

        s, u = self.grid(0.24, 1.4)
        angle = math.pi * u
        spoke = np.exp(-((np.sin(3 * angle)) / 0.055) ** 2)
        pistil = np.exp(-((s - 0.12) / 0.06) ** 2)
        r = (0.012 + 0.26 * s * bloom) * (0.22 + 0.78 * spoke)
        h = -0.14 + 0.44 * (s ** 0.85) * bloom
        tip_dot = smooth(0.89, 0.99, s) * spoke
        color = mix(FILAMENT, LILY_PINK * 0.85, pistil * 0.5)
        color = mix(color, ANTHER, tip_dot * 0.85)
        yield r * np.cos(angle), r * np.sin(angle), h, color

    def ribbon(self):
        for sign in (-1, 1):
            s, u = self.grid(1.0, 0.24)
            loop = np.sin(math.pi * s)
            x = sign * (0.03 + 0.34 * loop ** 0.8)
            z = 0.20 + 0.13 * np.sin(TAU * s)
            tall = 0.032 + 0.068 * loop ** 0.7
            y = NECK + 0.10 * loop - 0.065 * np.sin(TAU * s) + u * tall
            crease = 0.85 + 0.25 * np.sin(5 * u + 7 * s)
            self.add("ribbon", x, y, z, tint(SATIN, crease), 0.55)
            s, u = self.grid(0.55, 0.14)
            fall = s * (0.44 - 0.04 * np.abs(u) + 0.04 * sign)
            x = sign * (0.02 + 0.20 * s + 0.035 * np.sin(6 * s))
            z = 0.24 + 0.10 * s + 0.05 * np.sin(8 * s + sign)
            tall = 0.03 + 0.035 * s ** 0.5
            crease = 0.9 + 0.2 * np.sin(9 * s)
            self.add("ribbon", x + u * tall, NECK - fall + 0.4 * x * u * tall,
                     z, tint(SATIN, crease), 0.55)
        s, u = self.grid(0.2, 0.2)
        turn = math.pi * (s - 0.5)
        puff = np.cos(math.pi * u / 2)
        self.add("ribbon", 0.058 * np.sin(math.pi * u / 2) * (1 + 0.2 * s),
                 NECK + 0.068 * np.sin(turn), 0.24 + 0.09 * np.cos(turn) * puff,
                 tint(SATIN, 0.9 + 0.2 * np.cos(9 * u)), 0.55)

    def petals(self, seconds):
        rng = np.random.default_rng(12)
        pick = lambda low, high: rng.uniform(low, high, (DRIFT, 1, 1))
        s, u = np.linspace(0, 1, 20)[:, None], np.linspace(-1, 1, 20)
        laps = rng.integers(1, 3, (DRIFT, 1, 1))
        time = laps * seconds / DURATION + pick(0, 1)
        fall = time % 1.0
        size = pick(0.045, 0.080) * smooth(0.0, 0.05, fall)
        size = size * smooth(1.0, 0.94, fall)
        extra = np.arange(DRIFT)[:, None, None] >= 14
        size = size * np.where(extra, self.shown("petals", seconds), 1)
        wide = np.sin(math.pi * (0.12 + 0.80 * s)) ** 0.6 * u
        a, b, cup = wide * size, (s - 0.5) * 1.7 * size, 0.5 * size * u * u
        roll, flip = TAU * (3 * time + pick(0, 1)), TAU * (2 * time)
        b, cup = (b * np.cos(flip) - cup * np.sin(flip),
                  b * np.sin(flip) + cup * np.cos(flip))
        x = np.where(size > 0.004, 0, 99) + pick(-1.45, 1.45)
        x = x + 0.12 * np.sin(TAU * (2 * time + pick(0, 1)))
        return (x + a * np.cos(roll) - b * np.sin(roll),
                1.10 - 3.00 * fall + a * np.sin(roll) + b * np.cos(roll),
                pick(-0.9, 0.5) + cup, mix(LILY_PINK, LILY_WHITE, 0.6 * s))

    def hearts(self, seconds):
        rng = np.random.default_rng(77)
        pick = lambda low, high: rng.uniform(low, high, (HEARTS, 1, 1))
        t_ang = np.linspace(0, TAU, 20)[None, :]
        hx = np.sin(t_ang) ** 3
        hy = (13 * np.cos(t_ang) - 5 * np.cos(2 * t_ang)
              - 2 * np.cos(3 * t_ang) - np.cos(4 * t_ang)) / 16
        r_fill = np.linspace(0.2, 1.0, 4)[None, :, None]
        x_loc = hx[:, None, :] * r_fill
        y_loc = hy[:, None, :] * r_fill

        phase = pick(0, 1)
        prog = (seconds * 0.11 + phase) % 1.0
        scale = pick(0.055, 0.105) * smooth(0.0, 0.12, prog) * smooth(1.0, 0.85, prog)
        cx = pick(-1.75, 1.75) + 0.18 * np.sin(TAU * seconds * 0.35 + phase * TAU)
        cy = -1.65 + prog * 3.15
        cz = pick(-0.35, 0.85)
        tilt = 0.22 * np.sin(TAU * seconds * 0.5 + phase * TAU)
        c, s = np.cos(tilt), np.sin(tilt)
        px = cx + (x_loc * c - y_loc * s) * scale
        py = cy + (x_loc * s + y_loc * c) * scale
        pz = np.broadcast_to(cz, px.shape)
        color = mix(LOVE_PINK, LILY_WHITE, 0.25 * (1 - r_fill))
        return px, py, pz, color

    def butterfly(self, seconds):
        u = np.linspace(-1, 1, 16)[:, None]
        v = np.linspace(0, 1, 14)[None, :]
        span = 0.38 * v * (0.45 + 0.55 * np.abs(np.cos(math.pi * 0.5 * u)))
        chord = 0.22 * np.sin(math.pi * v) * (1.0 - 0.35 * (u ** 2))
        flap = 0.78 * math.sin(seconds * 11.5) * v
        wing_x = np.sign(u) * span * np.cos(flap)
        wing_z = span * np.sin(flap)
        wing_y = chord * u

        orbit_x = -0.85 + 0.52 * math.sin(seconds * 0.55)
        orbit_y = 0.45 + 0.28 * math.sin(seconds * 1.15)
        orbit_z = 0.95 + 0.35 * math.cos(seconds * 0.48)
        yaw = 0.45 * math.cos(seconds * 0.55)
        cy, sy = math.cos(yaw), math.sin(yaw)
        px = orbit_x + wing_x * cy - wing_z * sy
        pz = orbit_z + wing_x * sy + wing_z * cy
        py = orbit_y + wing_y
        color = mix(WING_BLUE, WING_CYAN, smooth(0.1, 0.85, v) * (1 - 0.4 * np.abs(u)))
        return px, py, pz, color

    def light(self, seconds):
        glow = 0.25 + 0.75 * self.shown("light", seconds)
        swing = TAU * seconds / DURATION
        x = np.linspace(-1.36, 1.36, COLS)[None, :]
        y = np.linspace(1.0, -1.9, ROWS)[:, None]
        angle = np.arctan2(x + 1.7, 2.3 - y)
        rays = np.cos(23 * angle + swing) / 3
        rays = rays + np.cos(37 * angle - 2 * swing) / 3
        rays = rays + np.cos(61 * angle + 3 * swing) / 3
        lean = 0.72 + 0.1 * np.sin(swing)
        beam = np.exp(-((angle - lean) / 0.34) ** 2)
        beam = beam * (0.45 + 0.75 * rays) ** 2 * glow
        beam = beam * np.exp(-0.35 * np.hypot(x + 1.7, 2.3 - y))

        r2 = (x * 0.82) ** 2 + ((y + 0.25) * 0.92) ** 2
        aura = np.exp(-1.55 * r2) * (0.75 + 0.25 * math.sin(swing * 2))
        halo = np.exp(-1.3 * (x * x + (y + 0.1) ** 2))
        floor = smooth(-1.9, -1.2, y)
        haze = (mix(0 * GOLD, GOLD * 2.2, beam)
                + mix(0 * PINK_GLOW, PINK_GLOW * 1.45, aura * (0.45 + 0.55 * glow))
                + mix(0 * LILY_PINK, LILY_PINK * 0.35, halo * glow))
        way = unit(np.array((-0.62 + 0.22 * math.sin(swing), 0.75, 0.58)))
        return way, glow, NIGHT + haze * (0.35 + 0.65 * floor[..., None])

    def __init__(self, detail=1):
        self.sub = {1: (2, 2), 2: (3, 4), 3: (4, 5)}[detail]
        self.wide, self.high = COLS * self.sub[0], ROWS * self.sub[1]
        self.density = 1.3 * ZOOM * self.wide / (COLS * CELL[0])
        self.ground = film(NIGHT)
        self.items, self.sheets = [], []
        self.paper()
        self.leaves()
        self.lilies = []
        for k, spot in enumerate(bed()):
            self.lilies.append((len(self.items), k, spot))
            self.plant(k, spot)
        self.ribbon()
        self.drift = len(self.items)
        self.add("petals", *self.petals(0.0))
        self.hearts_idx = len(self.items)
        self.add("hearts", *self.hearts(0.0))
        self.bfly_idx = len(self.items)
        self.add("butterfly", *self.butterfly(0.0))
        join = lambda i: np.concatenate(
            [np.asarray(sheet[i], np.float32) for sheet in self.sheets])
        self.home, self.facing, self.color, self.gloss = map(join, range(4))
        self.spot, self.normal = self.home.copy(), self.facing.copy()
        del self.sheets

    def grid(self, length, width):
        rows = max(5, int(length * self.density))
        cols = max(5, int(width * self.density))
        return (np.linspace(0, 1, rows)[:, None],
                np.linspace(-1, 1, cols)[None, :])

    def add(self, part, x, y, z, color, gloss=0.0):
        spot, normal = surface(x, y, z)
        start = self.items[-1]["stop"] if self.items else 0
        count = spot.size // 3
        self.sheets.append((spot.reshape(-1, 3), normal.reshape(-1, 3),
                            np.broadcast_to(color, spot.shape).reshape(-1, 3),
                            np.full(count, gloss)))
        rows, cols = spot.shape[-3:-1]
        i, j = np.indices((rows, cols)) // round(0.055 * self.density)
        piece = (i * (j.max() + 1) + j).ravel()
        if part not in ("paper", "ribbon"):
            piece = np.zeros(count, int)
        tally = np.bincount(piece)[:, None]
        flat = spot.reshape(-1, 3)
        hub = np.stack([np.bincount(piece, flat[:, k]) for k in range(3)], -1)
        rng = np.random.default_rng(start % 9973)
        self.items.append(dict(
            part=part, start=start, stop=start + count,
            piece=piece.astype(np.int32),
            hub=hub / tally, axis=unit(rng.normal(size=hub.shape)),
            luck=rng.random((len(tally), 3)), still=False))

    def plant(self, k, place, grow=1.0):
        x, y, size = place
        z = 0.40 - 0.32 * (x * x + y * y)
        frame = aim((0.6 * x, 0.6 * y + 0.1, 1.0), k * 1.7)
        size = size * smooth(0.0, 0.7, grow) * (1 + 0.10 * math.sin(math.pi * grow))
        rise = 1 - 0.45 * (1 - grow) ** 2
        root = np.array((x * rise ** 1.6, NECK + (y - NECK) * rise, z * rise))
        sheets = []
        for px, py, pz, color in self.lily(k, smooth(0.15, 1.0, grow)):
            spot = np.stack(np.broadcast_arrays(px, py, pz), -1)
            spot = spot * size @ frame.T + root
            sheets.append((*np.moveaxis(spot, -1, 0), color))
        if hasattr(self, "sheets"):
            for sheet in sheets:
                self.add("lily", *sheet)
        return sheets

    def shown(self, part, seconds, length=1.6):
        start = dict(STORY)[part]
        return (smooth(start, start + length, seconds)
                - (1 - smooth(GUST, DURATION - 0.1, seconds)))

    def move(self, seconds):
        begin = dict(STORY)
        for item in self.items[:self.drift]:
            part, luck = item["part"], item["luck"]
            if part == "paper":
                order = 1.55 * smooth(-1.7, 0.2, item["hub"][:, 1]) - 0.75
                birth = order + 0.35 * luck[:, 0]
            elif part == "ribbon":
                birth = np.abs(item["hub"][:, 0]) + 0.2 * luck[:, 0]
                birth = birth + begin[part]
            else:
                birth = begin[part] + 0 * luck[:, 0]
            come = smooth(0, 0.9, seconds - birth)
            first = smooth(0, 0.9, 0 - birth)
            gone = smooth(0, 0.75, seconds - GUST - 0.33 * luck[:, 1])
            hold = np.maximum(first, 1 - gone)
            self.place(item, come, hold)
        for index, k, spot in self.lilies:
            grow = (seconds - begin["lily"] - 0.14 * k) / 1.25
            busy = 0 < grow < 1
            if busy or self.items[index].get("busy") or grow <= 0:
                self.replant(index, k, spot, float(np.clip(grow, 0, 1)), busy)

    def place(self, item, come, hold):
        cut = slice(item["start"], item["stop"])
        level = np.minimum(come, hold)
        if level.min() >= 1:
            if not item["still"]:
                self.spot[cut] = self.home[cut]
                self.normal[cut] = self.facing[cut]
                item["still"] = True
            return
        item["still"] = False
        if item["part"] == "leaves" and hold.min() >= 1:
            root = np.array((0, NECK, 0), np.float32)
            self.spot[cut] = root + (self.home[cut] - root) * level[0]
            self.normal[cut] = self.facing[cut]
            return
        if item["part"] == "lily" and hold.min() >= 1:
            return
        far = 1 - level
        size, spin = smooth(0.0, 0.3, level), 5 * far
        hub, luck, piece = item["hub"], item["luck"], item["piece"]
        swirl = 2.4 * far
        wide = 1 + 1.1 * far * (0.4 + luck[:, 2])
        x, z = hub[:, 0] * wide, hub[:, 2] * wide + 0.35 * far
        path = np.stack((x * np.cos(swirl) + z * np.sin(swirl),
                         hub[:, 1] + far * (1.9 * luck[:, 0] - 0.35),
                         z * np.cos(swirl) - x * np.sin(swirl)), -1)
        path[size < 0.03] = 99
        rock = rotation(item["axis"], spin).astype(np.float32)
        local = (self.home[cut] - hub[piece]).astype(np.float32)
        turn = rock[piece]
        self.spot[cut] = (np.einsum("nij,nj->ni", turn, local)
                          * size[piece, None] + path[piece])
        self.normal[cut] = np.einsum("nij,nj->ni", turn, self.facing[cut])

    def replant(self, index, k, spot, grow, busy):
        self.items[index]["busy"] = busy
        if grow <= 0:
            last = self.items[index + PETALS]["stop"]
            self.spot[self.items[index]["start"]:last] = 99
            return
        for item, sheet in zip(self.items[index:], self.plant(k, spot, grow)):
            cut = slice(item["start"], item["stop"])
            where, normal = surface(*sheet[:3])
            self.spot[cut] = where.reshape(-1, 3)
            self.normal[cut] = normal.reshape(-1, 3)

    def frame(self, seconds):
        self.move(seconds)
        sway = 0.21 * math.sin(TAU * seconds / 7.5)
        spin = rotation(np.array(((0, 1.0, 0),)), np.array((sway,)))[0]
        spin = spin.astype(np.float32)
        spot = self.spot @ spin.T

        item_p = self.items[self.drift]
        drift, face_p = surface(*self.petals(seconds)[:3])
        cut_p = slice(item_p["start"], item_p["stop"])
        spot[cut_p], self.normal[cut_p] = drift.reshape(-1, 3), face_p.reshape(-1, 3)

        item_h = self.items[self.hearts_idx]
        h_pos, face_h = surface(*self.hearts(seconds)[:3])
        cut_h = slice(item_h["start"], item_h["stop"])
        spot[cut_h], self.normal[cut_h] = h_pos.reshape(-1, 3), face_h.reshape(-1, 3)

        item_b = self.items[self.bfly_idx]
        b_pos, face_b = surface(*self.butterfly(seconds)[:3])
        cut_b = slice(item_b["start"], item_b["stop"])
        spot[cut_b], self.normal[cut_b] = b_pos.reshape(-1, 3), face_b.reshape(-1, 3)

        way, glow, haze = self.light(seconds)
        scale = ZOOM * EYE / (EYE - spot[:, 2])
        px = (spot[:, 0] * scale / CELL[0] + COLS / 2) * self.sub[0]
        py = ROWS / 2 - (spot[:, 1] - MIDDLE) * scale / CELL[1]
        px = np.floor(px).astype(np.int32)
        py = np.floor(py * self.sub[1]).astype(np.int32)
        seen = np.flatnonzero((px >= 0) & (px < self.wide)
                              & (py >= 0) & (py < self.high))
        order = ((4 - spot[seen, 2]) * (1 << 24)).astype(np.int64) << 32 | seen
        front = np.full(self.wide * self.high, 1 << 62)
        np.minimum.at(front, py[seen] * self.wide + px[seen], order)
        hit = np.flatnonzero(front < 1 << 62)
        near = front[hit] & 0xFFFFFFFF
        depth = np.full(front.shape, -9.0, np.float32)
        depth[hit] = spot[near, 2]
        open_air = self.crevice(depth.reshape(self.high, self.wide)).ravel()[hit]
        normal = self.normal[near]
        fixed = near < item_p["start"]
        normal[fixed] = normal[fixed] @ spin.T
        paint = self.shade(spot, spot[near], normal, self.color[near],
                           self.gloss[near], open_air, way, glow)
        image = np.zeros((front.size, 3), np.float32)
        cover = np.zeros(front.size, np.float32)
        image[hit], cover[hit] = paint, 1
        shape = (ROWS, self.sub[1], COLS, self.sub[0])
        cover = cover.reshape(shape).mean((1, 3))
        image = image.reshape(*shape, 3).mean((1, 3))
        bloom = blur(blur(image, 4), 7) * 0.06 + blur(blur(image, 14), 18) * 0.10
        image = image / np.maximum(cover, 1e-3)[..., None]
        bloom = np.maximum(bloom, 0.0) * (0.55 + 0.45 * glow)
        return film(image + 0.45 * bloom), cover, film(haze + bloom)

    def shade(self, spot, point, normal, color, gloss, open_air, way, glow):
        eye = unit(np.array((0, 0, EYE)) - point)
        facing = (normal * eye).sum(-1)
        normal = normal * np.where(facing < 0, -1, 1)[:, None]
        facing = np.abs(facing)
        lit = np.clip((normal @ way + 0.15) / 1.15, 0, 1)
        lit = lit * self.shadow(spot, point + normal * 0.012, way)
        lit = lit * (0.45 + 0.55 * open_air)
        pool = np.exp(-0.55 * ((point[:, 0] + 0.35) ** 2
                               + (point[:, 1] - 0.25) ** 2))
        lit = lit * (0.30 + 0.90 * pool) * (0.80 + 0.35 * glow)
        fill = 0.13 + 0.17 * np.clip(normal[:, 2], 0, 1)
        fill = (fill + 0.08 * np.clip(normal[:, 0], 0, 1)) * open_air
        paint = color * (np.outer(2.4 * lit, (1.0, 0.88, 0.86))
                         + np.outer(fill, (1.02, 0.86, 0.98)))
        velvet = (1 - facing) ** 3 * open_air * (0.05 + 0.20 * lit)
        shine = np.clip((normal * unit(way + eye)).sum(-1), 0, 1) ** 24
        shine = shine * gloss * lit
        return paint + np.sqrt(np.maximum(color, 0.0)) * velvet[:, None] + shine[:, None] * 0.8

    def shadow(self, spot, point, way):
        side = unit(np.cross((0, 1, 0), way))
        axes = np.stack((side, np.cross(way, side), way), -1)
        axes, size = axes.astype(np.float32), 440
        cast = spot[:self.items[self.drift]["start"]] @ axes
        cell = np.clip((cast[:, :2] + 2) * size / 4, 0, size - 1).astype(int)
        near = np.full(size * size, -9.0, np.float32)
        np.maximum.at(near, cell[:, 1] * size + cell[:, 0], cast[:, 2])
        seen = point.astype(np.float32) @ axes
        spread, lit = (seen[:, :2] + 2) * size / 4, 0
        for dx in (-1.2, 0, 1.2):
            for dy in (-1.2, 0, 1.2):
                i = np.clip(spread + (dx, dy), 0, size - 1).astype(int)
                gap = near[i[:, 1] * size + i[:, 0]] - seen[:, 2]
                lit = lit + 1 - np.clip((gap - 0.012) / 0.02, 0, 1)
        return lit / 9

    def crevice(self, depth):
        dark = 0
        for radius, reach in ((1.0, 0.06), (2.7, 0.16), (6.0, 0.34)):
            radius = radius * self.sub[0]
            for k in range(8):
                dx = round(radius * math.cos(k * TAU / 8 + radius))
                dy = round(radius * math.sin(k * TAU / 8 + radius))
                gap = np.roll(depth, (dy, dx), (0, 1)) - depth
                dark = dark + smooth(0.01, reach, gap) * (gap < 0.9)
        return np.clip(1.18 - dark / 15, 0.05, 1)


def smooth(low, high, x):
    t = np.clip((x - low) / (high - low), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def mix(a, b, t):
    return a + (b - a) * np.asarray(t)[..., None]


def tint(color, amount):
    return color * np.asarray(amount)[..., None]


def unit(v):
    v = np.nan_to_num(v, nan=0.0, posinf=0.0, neginf=0.0)
    return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9)


def film(light):
    safe = np.nan_to_num(np.maximum(light, 0.0), nan=0.0, posinf=10.0, neginf=0.0)
    tone = np.maximum(1.0 - np.exp(-1.35 * safe), 0.0) ** (1 / 2.2)
    return tone * (0.45 + 0.55 * tone * (3 - 2 * tone))


def heart(t):
    x = np.sin(t) ** 3
    y = (13 * np.cos(t) - 5 * np.cos(2 * t)
         - 2 * np.cos(3 * t) - np.cos(4 * t)) / 16
    return x, y


def bed():
    half = ((.36, .50, .31), (.76, .27, .29), (.40, .04, .31),
            (.74, -.17, .28), (.42, -.45, .30))
    middle = ((0, .21, .29), (0, -.24, .31), (0, -.67, .29), (0, -.94, .18))
    both = [(sign * x, y, r) for x, y, r in half for sign in (-1, 1)]
    return sorted(both + list(middle), key=lambda spot: spot[1])


def surface(x, y, z):
    spot = np.stack(np.broadcast_arrays(x, y, z), -1).astype(np.float32)
    normal = np.cross(np.gradient(spot, axis=-2), np.gradient(spot, axis=-3))
    return spot, unit(normal)


def aim(axis, roll):
    axis = unit(np.array(axis))
    side = unit(np.cross((0.0, 1.0, 0.0), axis))
    top = np.cross(axis, side)
    c, s = math.cos(roll), math.sin(roll)
    return np.stack((side * c + top * s, top * c - side * s, axis), -1)


def rotation(axis, angle):
    x, y, z = axis.T
    c, s, d = np.cos(angle), np.sin(angle), 1 - np.cos(angle)
    return np.stack((
        np.stack((c + x * x * d, x * y * d - z * s, x * z * d + y * s), -1),
        np.stack((y * x * d + z * s, c + y * y * d, y * z * d - x * s), -1),
        np.stack((z * x * d - y * s, z * y * d + x * s, c + z * z * d), -1),
    ), -2)


def blur(image, radius):
    image = np.nan_to_num(image, nan=0.0, posinf=0.0, neginf=0.0)
    for axis in (0, 1):
        pad = [(0, 0)] * image.ndim
        pad[axis] = (radius + 1, radius)
        total = np.cumsum(np.pad(image, pad), axis=axis)
        size = image.shape[axis]
        ahead = np.take(total, np.arange(size) + 2 * radius + 1, axis)
        image = (ahead - np.take(total, np.arange(size), axis)) / (2 * radius + 1)
    return image


def create(detail=1):
    return Bouquet(detail)


def draw_heart_icon(surface_obj, cx, cy, size, color):
    import pygame
    pts = []
    for k in range(36):
        a = TAU * k / 36
        hx = (math.sin(a) ** 3) * size
        hy = -(13 * math.cos(a) - 5 * math.cos(2 * a)
               - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16 * size
        pts.append((cx + hx, cy + hy))
    pygame.draw.polygon(surface_obj, color, pts)


def play():
    import pygame
    pygame.init()
    wide, high = COLS * CELL[0], ROWS * CELL[1]
    screen = pygame.display.set_mode((wide, high), pygame.SCALED | pygame.RESIZABLE)
    pygame.display.set_caption("For Bluu — a heart of lilies")
    font = pygame.font.SysFont("menlo, consolas, dejavusansmono, monospace", 10)
    text = "".join(open(__file__, encoding="utf-8").read().split()) or "lily"
    stencil = pygame.Surface((wide, high))
    for k in range(COLS * ROWS):
        letter = font.render(text[k % len(text)], True, (255, 255, 255))
        spot = (k % COLS * CELL[0], k // COLS * CELL[1] - 2)
        stencil.blit(letter, spot)
    ink = pygame.surfarray.array3d(stencil)[..., :1] / 255 * 1.1 + 0.6
    ink = ink.astype(np.float32)

    title_font = pygame.font.SysFont("georgia, timesnewroman, serif", 38, italic=True)
    glow_surf = title_font.render("For Bluu", True, (255, 95, 168))
    title_surf = title_font.render("For Bluu", True, (255, 224, 238))
    glow_small = pygame.transform.smoothscale(
        glow_surf, (int(glow_surf.get_width() * 1.08), int(glow_surf.get_height() * 1.08))
    )

    art, clock = Bouquet(detail=1), pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        seconds = pygame.time.get_ticks() / 1000 % DURATION
        image, cover, haze = art.frame(seconds)
        cover = np.clip(np.nan_to_num(cover * 1.6, nan=0.0), 0, 1)[..., None]
        grow = lambda a: np.nan_to_num(a, nan=0.0).astype(np.float32).swapaxes(0, 1).repeat(
            CELL[0], 0).repeat(CELL[1], 1)
        pixels = grow(image * cover) * ink + grow(haze * (1 - cover))
        pixels = (np.clip(pixels, 0, 1) * 255).astype(np.uint8)
        pygame.surfarray.blit_array(screen, pixels)

        tx = wide - title_surf.get_width() - 56
        ty = 46 + int(4 * math.sin(seconds * 1.4))
        screen.blit(glow_small, (tx - 6, ty - 4))
        screen.blit(title_surf, (tx, ty))
        pulse = 1.0 + 0.12 * math.sin(seconds * 4.0)
        draw_heart_icon(screen, tx + title_surf.get_width() + 22, ty + 20, 13 * pulse, (255, 78, 156))

        pygame.display.flip()
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    play()