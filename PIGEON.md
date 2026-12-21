[Matt Gibson](README.md) · [Crimson OS architecture](CRIMSON.md) · [Project guide](PROJECTS.md)

# Can acoustic pulses determine rotational speed?

A description of the crested pigeon’s flight whistle in Derek Goodwin’s *Pigeons and Doves of the World* (1983, pp. 162–163) prompted an engineering question. Could a passive feature on a rotor transmit its speed to a stationary microphone?

## Controlled listening test

Two simulated rotors produce a click each time a tab passes a microphone. Which rotor is spinning faster?

[Listen to A](audio/rotor-a.wav?raw=true) · [Listen to B](audio/rotor-b.wav?raw=true)

Both recordings are synthetic. Each contains three seconds of mono audio sampled at 48 kHz.

<details>
<summary><strong>Reveal the rotor configurations</strong></summary>

![One tab at 1,200 RPM and two tabs at 600 RPM both produce twenty evenly spaced clicks each second.](artwork/rotors.svg)

**A turns twice as fast.** One tab at 1,200 RPM produces 20 clicks per second. Two equally spaced tabs at 600 RPM also produce 20. The recordings match sample for sample.

With steady rotation and complete detection, RPM equals 60 times the measured click rate divided by the number of tabs. Without the tab count, the click rate alone cannot distinguish these configurations.

[Inspect the Python generator and its control case](audio/make_tracks.py)

</details>

## Engineering implications

The internal PIGEON-01 model generates acoustic events. OWL-01 uses the difference in arrival time at two microphones to estimate direction. Connecting the two models requires a propagation model that converts one source signal into two synchronized channels.

A second simulation examined missed detections. If the microphone misses every other pulse, a fast rotor can produce the same recorded signal as a slower rotor with complete detection. Recovering speed then requires evidence about detection reliability as well as rotor geometry.

The two files above illustrate the first calculation. The directional and missing-pulse experiments are separate simulations. Physical hardware remains untested.
