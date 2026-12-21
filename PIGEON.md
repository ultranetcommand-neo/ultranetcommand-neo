[← Matt Gibson](README.md) · [A morning with Q](CRIMSON.md) · [Project guide](PROJECTS.md)

# Can you hear how fast it turns?

I was looking at a photograph of two pages from Derek Goodwin’s *Pigeons and Doves of the World* (1983, pp. 162–163). The passage about a crested pigeon describes an unusual feather and a whistle in flight. It got me thinking about machinery.

Could a moving part tell me how fast it was turning just by making a sound?

## Listen before you look

I’ve got two simulated rotors. Each makes a click whenever a tab passes a microphone. Which one is spinning faster?

[Listen to A](audio/rotor-a.wav?raw=true) · [Listen to B](audio/rotor-b.wav?raw=true)

These are two short, idealized click tracks made for this demonstration. The files contain synthetic audio. If your browser downloads them, play them locally.

<details>
<summary><strong>Reveal the two rotors</strong></summary>

![One tab at 1,200 RPM and two tabs at 600 RPM both produce twenty evenly spaced clicks each second.](artwork/rotors.svg)

**A turns twice as fast.** One tab at 1,200 revolutions per minute produces 20 clicks a second. Two equally spaced tabs at 600 RPM also produce 20. The samples match exactly. You need one more observation, the number of tabs, to recover the speed under these assumptions.

[Inspect the short Python program that generates both tracks](audio/make_tracks.py)

</details>

## Where the question went next

In **Crimson University**, the pigeon led me to a second animal. Could I borrow an idea from a barn owl’s directional hearing and use the difference in arrival time at two microphones to find the source?

In **Skunkworks**, I had an emitter called PIGEON-01 and a listener called OWL-01. The first produced one signal. The second expected two. Connecting them meant modeling the trip from the spinning part to each microphone.

Then I tried losing every other click. In a simulation, a fast rotor with missing clicks could sound exactly like a slower one with every click intact. Counting the tabs alone would no longer settle the question. I’d also have to check what the microphone missed.

In **the studio**, the internal rehearsal turned those experiments into five audio clips, a forty-second backing track, recording cues and a draft announcement. I still get to decide whether the lesson is worth recording.

That’s the part of Crimson OS I want people to see. One question traveled from a book to a workshop to a recording session without my having to start over at each stop.

The underlying work is a simulation and an internal rehearsal. The listening exercise here illustrates one calculation. Hardware testing remains open.

[Try another listening test with Bach](https://github.com/ultranetcommand-neo/logos-invariant/blob/main/research/choice-and-ambiguity/README.md) · [Explore the research](PROJECTS.md)
