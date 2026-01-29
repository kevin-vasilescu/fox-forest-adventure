"""
Fox's Forest Adventure
----------------------
A cozy, text-based adventure game where you play as Ren, a young fox
exploring a magical forest and meeting other animal characters.

The game is intentionally compact and beginner-friendly:
- Single file
- No external dependencies
- Clear structure with small helper functions
"""

from dataclasses import dataclass
from typing import Callable, Dict, List, Optional


# ----------------------------- Data Models -----------------------------


@dataclass
class Player:
    name: str = "Ren"
    bravery: int = 1
    charm: int = 1
    wisdom: int = 1


@dataclass
class Choice:
    text: str
    next_scene: str
    effect: Optional[Callable[["Player"], None]] = None
    requirement: Optional[Callable[["Player"], bool]] = None


@dataclass
class Scene:
    key: str
    title: str
    description: str
    choices: List[Choice]


# ----------------------------- Game Engine -----------------------------


class Game:
    def __init__(self) -> None:
        self.player = Player()
        self.scenes: Dict[str, Scene] = {}
        self.current_key: str = "intro"
        self._build_scenes()

    # ---- Core Loop ----

    def run(self) -> None:
        self._greet()
        while True:
            scene = self.scenes[self.current_key]
            self._render_scene(scene)
            if not scene.choices:
                # Ending scene
                print("\nThanks for playing Fox's Forest Adventure.")
                break
            self.current_key = self._ask_choice(scene)

    # ---- Helpers ----

    def _greet(self) -> None:
        print("Welcome to Fox's Forest Adventure!")
        name = input("What should we call your fox? (press Enter for Ren) ").strip()
        if name:
            self.player.name = name
        print(f"\nHello, {self.player.name}. The Heartwood Forest is waiting for you...\n")

    def _render_scene(self, scene: Scene) -> None:
        print("=" * 60)
        print(scene.title.upper())
        print("-" * 60)
        print(scene.description.replace("{name}", self.player.name))
        print("\nYour traits: ", end="")
        print(f"Bravery {self.player.bravery} | Charm {self.player.charm} | Wisdom {self.player.wisdom}")

    def _ask_choice(self, scene: Scene) -> str:
        available_choices = [c for c in scene.choices if not c.requirement or c.requirement(self.player)]

        if not available_choices:
            print("\nYou feel stuck. Time passes quietly in the forest...")
            return "ending_neutral"

        print("\nWhat do you do?")
        for i, choice in enumerate(available_choices, 1):
            print(f"  {i}. {choice.text}")

        while True:
            raw = input("> ").strip()
            if raw.isdigit():
                idx = int(raw) - 1
                if 0 <= idx < len(available_choices):
                    chosen = available_choices[idx]
                    if chosen.effect:
                        chosen.effect(self.player)
                    return chosen.next_scene
            print("Please type the number of one of the choices above.")

    # ------------------------- Scene Definitions ------------------------

    def _build_scenes(self) -> None:
        self._add_intro()
        self._add_clearing()
        self._add_squirrel()
        self._add_wolf()
        self._add_crow()
        self._add_night_spirit()
        self._add_endings()

    def _register(self, scene: Scene) -> None:
        self.scenes[scene.key] = scene

    # ---- Scene builders ----

    def _add_intro(self) -> None:
        desc = (
            "Dawn spills gold over the treetops as you arrive at the edge of the Heartwood Forest. "
            "Your paws sink into soft moss; the air smells of pine and distant rain. "
            "Somewhere inside, new friends and untold stories are waiting."
        )

        choices = [
            Choice(
                text="Step into the forest, tail high.",
                next_scene="clearing",
                effect=lambda p: setattr(p, "bravery", p.bravery + 1),
            ),
            Choice(
                text="Creep in quietly, ears perked.",
                next_scene="clearing",
                effect=lambda p: setattr(p, "wisdom", p.wisdom + 1),
            ),
        ]

        self._register(
            Scene(
                key="intro",
                title="At the Forest's Edge",
                description=desc,
                choices=choices,
            )
        )

    def _add_clearing(self) -> None:
        desc = (
            "Sunlight pools in a small clearing. In the distance, you hear chatter: "
            "a squirrel arguing with someone about acorns, a deep wolfish laugh, "
            "and the soft rustle of wings above."
        )

        choices = [
            Choice(
                text="Follow the chatter to the squirrel.",
                next_scene="squirrel",
            ),
            Choice(
                text="Head toward the sound of the wolf's laugh.",
                next_scene="wolf",
            ),
            Choice(
                text="Look up to find the source of the wing beats.",
                next_scene="crow",
            ),
            Choice(
                text="Sit quietly and just listen to the forest.",
                next_scene="night_spirit_intro",
                effect=lambda p: setattr(p, "wisdom", p.wisdom + 1),
            ),
        ]

        self._register(
            Scene(
                key="clearing",
                title="Heartwood Clearing",
                description=desc,
                choices=choices,
            )
        )

    def _add_squirrel(self) -> None:
        desc = (
            "You spot a red squirrel frantically circling an old stump. "
            "\"They're gone, all gone!\" she squeaks. \"My winter acorns!\" "
            "She freezes when she sees you. \"You! Fox! Did you take them?\""
        )

        choices = [
            Choice(
                text="Reassure her you would never steal from a neighbor.",
                next_scene="squirrel_help",
                effect=lambda p: setattr(p, "charm", p.charm + 1),
            ),
            Choice(
                text="Offer to help track the missing acorns.",
                next_scene="squirrel_help",
                effect=lambda p: setattr(p, "bravery", p.bravery + 1),
            ),
            Choice(
                text="Roll your eyes and walk away.",
                next_scene="clearing",
                effect=lambda p: setattr(p, "wisdom", max(1, p.wisdom - 1)),
            ),
        ]

        self._register(
            Scene(
                key="squirrel",
                title="The Missing Acorns",
                description=desc,
                choices=choices,
            )
        )

        desc_help = (
            "Together you sniff around the stump. Tiny prints lead toward a hollow log. "
            "Inside, you find a stash of acorns and a very guilty-looking hare. "
            "After some awkward apologies, the three of you end up sharing breakfast."
        )

        choices_help = [
            Choice(
                text="Laugh it off and invite them both to be your friends.",
                next_scene="clearing",
                effect=lambda p: setattr(p, "charm", p.charm + 1),
            ),
            Choice(
                text="Gently scold the hare about sharing.",
                next_scene="clearing",
                effect=lambda p: setattr(p, "wisdom", p.wisdom + 1),
            ),
        ]

        self._register(
            Scene(
                key="squirrel_help",
                title="Acorn Diplomacy",
                description=desc_help,
                choices=choices_help,
            )
        )

    def _add_wolf(self) -> None:
        desc = (
            "In a shaded grove, a large grey wolf lounges by a fallen log, "
            "telling exaggerated stories to a couple of young rabbits. "
            "He spots you and grins. \"Well now, a new face in Heartwood. Got any courage, little fox?\""
        )

        choices = [
            Choice(
                text="Puff out your chest and boast about your bravery.",
                next_scene="wolf_trial",
                effect=lambda p: setattr(p, "bravery", p.bravery + 1),
            ),
            Choice(
                text="Admit you're new and still figuring things out.",
                next_scene="wolf_trial",
                effect=lambda p: setattr(p, "charm", p.charm + 1),
            ),
            Choice(
                text="Avoid his gaze and slip back to the clearing.",
                next_scene="clearing",
            ),
        ]

        self._register(
            Scene(
                key="wolf",
                title="Stories with the Wolf",
                description=desc,
                choices=choices,
            )
        )

        desc_trial = (
            "The wolf proposes a game: you must cross a narrow log over a small ravine. "
            "The drop isn't deadly, but it is enough to make your paws sweat. "
            "The rabbits watch with wide eyes as you step onto the log."
        )

        def trial_effect(p: Player) -> None:
            # If the player is already quite brave, reward them more.
            if p.bravery >= 3:
                p.bravery += 1
            else:
                p.bravery += 1
                p.wisdom += 1

        choices_trial = [
            Choice(
                text="Cross the log with a confident stride.",
                next_scene="clearing",
                effect=trial_effect,
            ),
            Choice(
                text="Back out and joke that swimming is more your style.",
                next_scene="clearing",
                effect=lambda p: setattr(p, "charm", p.charm + 1),
            ),
        ]

        self._register(
            Scene(
                key="wolf_trial",
                title="The Log Challenge",
                description=desc_trial,
                choices=choices_trial,
            )
        )

    def _add_crow(self) -> None:
        desc = (
            "High above, a glossy black crow hops from branch to branch, "
            "dropping little trinkets onto the forest floor: a ribbon, a coin, a shiny button. "
            "\"Collecting stories and shiny things,\" they croak. \"Which are you bringing today, fox?\""
        )

        choices = [
            Choice(
                text="Tell the crow about your journey to Heartwood.",
                next_scene="crow_story",
                effect=lambda p: setattr(p, "charm", p.charm + 1),
            ),
            Choice(
                text="Ask the crow what they know about the forest spirit.",
                next_scene="crow_spirit",
                effect=lambda p: setattr(p, "wisdom", p.wisdom + 1),
            ),
            Choice(
                text="Pocket one of the trinkets and sneak away.",
                next_scene="clearing",
                effect=lambda p: setattr(p, "wisdom", max(1, p.wisdom - 1)),
            ),
        ]

        self._register(
            Scene(
                key="crow",
                title="Crow's Trinkets",
                description=desc,
                choices=choices,
            )
        )

        desc_story = (
            "You share how you left your old den behind, following a feeling in your chest "
            "that there was more to life than chasing the same rabbits over the same hills. "
            "The crow listens carefully, then drops a small silver leaf at your paws. \"For new beginnings.\""
        )

        choices_story = [
            Choice(
                text="Thank them and return to the clearing.",
                next_scene="clearing",
                effect=lambda p: setattr(p, "charm", p.charm + 1),
            )
        ]

        self._register(
            Scene(
                key="crow_story",
                title="A Fox's Tale",
                description=desc_story,
                choices=choices_story,
            )
        )

        desc_spirit = (
            "The crow tilts their head. \"The spirit likes balance,\" they say. "
            "\"Brave paws, kind hearts, sharp minds. When the forest feels right, the spirit wakes.\" "
            "Their eyes glitter. \"Maybe you'll meet them if you listen carefully tonight.\""
        )

        choices_spirit = [
            Choice(
                text="Promise to keep the forest in balance.",
                next_scene="clearing",
                effect=lambda p: setattr(p, "wisdom", p.wisdom + 1),
            )
        ]

        self._register(
            Scene(
                key="crow_spirit",
                title="Whispers of the Spirit",
                description=desc_spirit,
                choices=choices_spirit,
            )
        )

    def _add_night_spirit(self) -> None:
        desc_intro = (
            "As the day fades, you find yourself back in the clearing. "
            "Fireflies drift like slow sparks. The forest grows quiet in a way that feels expectant, not empty. "
            "Somewhere between one breath and the next, you realize you are not alone."
        )

        choices_intro = [
            Choice(
                text="Stand tall and greet the presence.",
                next_scene="spirit_meeting",
            ),
            Choice(
                text="Close your eyes and simply listen.",
                next_scene="spirit_meeting",
                effect=lambda p: setattr(p, "wisdom", p.wisdom + 1),
            ),
        ]

        self._register(
            Scene(
                key="night_spirit_intro",
                title="Night in Heartwood",
                description=desc_intro,
                choices=choices_intro,
            )
        )

        desc_meeting = (
            "A soft glow gathers between the roots of the largest tree. "
            "It shapes itself into the outline of a great stag made of moonlight and mist. "
            "When it speaks, it is with many voices at once: leaf, river, wind, and heartbeat."
        )

        choices_meeting = [
            Choice(
                text="Ask if you have earned a place in Heartwood.",
                next_scene="ending_check",
            )
        ]

        self._register(
            Scene(
                key="spirit_meeting",
                title="The Forest Spirit",
                description=desc_meeting,
                choices=choices_meeting,
            )
        )

    def _add_endings(self) -> None:
        # Endings are selected via a special "ending_check" scene
        desc_check = (
            "The spirit's eyes glow softly as it regards you. "
            "You feel it weighing not just what you did today, but how you were while doing it."
        )

        choices_check = [
            Choice(
                text="Let the forest decide.",
                next_scene="_ending_resolver",
            )
        ]

        self._register(
            Scene(
                key="ending_check",
                title="Judgment of the Heartwood",
                description=desc_check,
                choices=choices_check,
            )
        )

        # Neutral routing scene handled in _ask_choice override via key
        self._register(
            Scene(
                key="ending_neutral",
                title="A Quiet Evening",
                description=(
                    "You spend a quiet evening beneath the trees, watching the stars appear one by one. "
                    "The forest does not judge you; it simply exists around you, patient and alive."
                ),
                choices=[],
            )
        )

        self._register(
            Scene(
                key="ending_guardian",
                title="Guardian of Heartwood",
                description=(
                    "The spirit bows its head. \"Your courage has stirred old roots, {name}. "
                    "When danger comes, this forest will look to you first.\" "
                    "You feel a warmth in your chest like embers ready to blaze."
                ),
                choices=[],
            )
        )

        self._register(
            Scene(
                key="ending_friend",
                title="Friend to All Paws",
                description=(
                    "The spirit chuckles like a brook over stones. \"Every creature you met today "
                    "speaks your name with a smile, {name}. This forest is softer because you are in it.\""
                ),
                choices=[],
            )
        )

        self._register(
            Scene(
                key="ending_wise",
                title="Voice of the Roots",
                description=(
                    "The spirit's gaze feels deep as the soil. \"You listened, {name}. "
                    "To storms before they broke, to hearts before they cracked. "
                    "When choices are hard, the forest will remember your calm.\""
                ),
                choices=[],
            )
        )

    # ------------------------ Special Routing Logic ---------------------

    def _resolve_ending(self) -> str:
        # Simple logic: highest trait defines ending; ties go to a softer outcome.
        b, c, w = self.player.bravery, self.player.charm, self.player.wisdom
        if b >= c and b >= w:
            return "ending_guardian"
        if c >= b and c >= w:
            return "ending_friend"
        return "ending_wise"

    # We override _ask_choice only for the special resolver scene
    def _ask_choice(self, scene: Scene) -> str:  # type: ignore[override]
        if scene.key == "_ending_resolver":
            return self._resolve_ending()
        if scene.key == "ending_check":
            # Skip printing choices to keep the moment quiet.
            _ = input("You breathe in, slow and steady. (press Enter) ")
            return "_ending_resolver"
        return super(Game, self)._ask_choice(scene)  # type: ignore[misc]


# ----------------------------- Entry Point -----------------------------


def main() -> None:
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
