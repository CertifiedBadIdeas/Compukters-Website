"""Names, use cases and short Guest Kotlin programs for the official integrations."""

GUIDES = {
    "create": (
        "Create",
        "Bind a train station as platform to check whether a train is present.",
        "Назовите станцию platform, чтобы проверить, стоит ли на ней поезд.",
        "create.trains.TrainStation",
        'println(TrainStation.named("platform").state().present)'),
    "connected": (
        "Create: Connected",
        "Name a kinetic battery starter and read its charge in stress unit ticks.",
        "Назовите кинетический аккумулятор starter и прочитайте заряд в единицах нагрузки за тик (su·tick).",
        "connected.battery.KineticBattery",
        'println(KineticBattery.named("starter").state().charge)'),
    "createaddition": (
        "Create Crafts & Additions",
        "Fit a straw to a Blaze Burner, name it boiler and check how many ticks of heat remain.",
        "Установите трубочку на горелку, назовите её boiler и узнайте, сколько тиков осталось до конца горения.",
        "createaddition.boiler.LiquidBurner",
        'println(LiquidBurner.named("boiler").status().burnTicks)'),
    "aeronautics": (
        "Create: Aeronautics",
        "Clear the space around the swivel bearing named arm. This example turns it 90 degrees.",
        "Освободите место вокруг поворотного подшипника arm. Программа повернёт его на 90 градусов.",
        "aeronautics.servo.Servo",
        'val arm = Servo.named("arm")\n    arm.rotateBy(90.0, 45.0)\n    if (!arm.awaitStopped(1200)) arm.stop()'),
    "propulsion": (
        "Create: Propulsion",
        "Name a liquid thruster engine to read its throttle without changing thrust.",
        "Назовите жидкостный двигатель engine, чтобы прочитать положение регулятора тяги.",
        "propulsion.thrusters.LiquidThruster",
        'println(LiquidThruster.named("engine").state().throttle)'),
    "sable": (
        "Sable",
        "Run this on a moving construction to identify it from a physics snapshot.",
        "Запустите программу на подвижной конструкции, чтобы узнать её идентификатор из снимка физического состояния.",
        "sable.physics.Physics",
        "println(Physics.snapshot().constructionId)"),
    "cosmonautics": (
        "Create: Cosmonautics",
        "Read orbital eccentricity aboard a Sable vessel in an initialized Deep Space instance.",
        "Узнайте эксцентриситет орбиты на корабле Sable в активном экземпляре Deep Space.",
        "cosmonautics.space.Space",
        "println(Space.orbit().eccentricity)"),
    "orbitalis": (
        "Orbitalis",
        "Measure the vertical component of gravitational acceleration from an onboard computer.",
        "Измерьте вертикальную составляющую ускорения свободного падения с бортового компьютера.",
        "orbitalis.gravity.Gravity",
        "println(Gravity.sample().acceleration.y)"),
}
