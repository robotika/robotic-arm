# Robotic arm

We build small mobile robots that can navigate a garden. What would it take for one of them to pick up a fallen apple and put it in a basket?

In 2012 our robot [Eduro picked up a potted rose](docs/history.md) with a pair of lifting forks. That experience raises a useful design question for our next robot. How much of the job can we do by driving the rover, and how many joints do we need on the arm?

We're exploring affordable mobile manipulation for outdoor gardening with [OSGAR](https://github.com/robotika/osgar). We'll document calculations, experiments and failures so others can follow along or try a different design.

**Project status** — We're defining the first experiments. The example dimensions and loads are estimates. Our first platform is [Matty](hardware/matty/README.md). We have yet to choose an arm.

## Where to start

Try the [Matty camera geometry simulation and apple trial sheet](simulations/camera-geometry.md).

1. Learn the [terms and units](docs/terminology.md) and [compare existing designs](docs/existing-arms.md).
2. Sketch the [motion](docs/kinematics.md) and estimate [joint torque and rover stability](docs/physics.md).
3. [Model the arm](simulations/README.md) and [compare actuators](docs/actuators.md).
4. Document the [hardware](hardware/README.md) and [OSGAR interface](software/README.md).
5. Try the [pickup experiment](experiments/README.md) indoors and then in the garden.

## Contributing

Use a development branch and open a pull request against `master`. We squash each pull request into one commit. Include enough detail for someone else to repeat an experiment.

[MIT license](LICENSE)
