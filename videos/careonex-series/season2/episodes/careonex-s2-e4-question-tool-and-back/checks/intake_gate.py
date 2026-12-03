"""E4 check: the callback gate, run through the REAL VoiceSession._run_tool with a do-nothing transport.

Synthetic call only: the phone number is a fictional 555-01xx number, the names are invented. Intake files go to
a temporary folder that is printed and then deleted. No network, no AWS.

Run (from a scratch copy, with the voice package installed, e.g. the tests/integration venv):
  uv run --frozen python <this file>
"""
import asyncio
import json
import os
import shutil
import tempfile

TMP = tempfile.mkdtemp(prefix="e4-intakes-")
os.environ["CAREONEX_INTAKE_DIR"] = TMP  # read once at import by careonex_voice.config

from careonex_voice.counties import normalize_county, possible_county  # noqa: E402
from careonex_voice.intake.questions import intake_next_question_sync  # noqa: E402
from careonex_voice.voice_session import VoiceSession  # noqa: E402


class Quiet(VoiceSession):
    provider, model_id, input_sample_rate, output_sample_rate = "check", "none", 16000, 16000

    async def start(self): ...
    async def start_audio(self): ...
    async def send_audio(self, pcm_bytes): ...
    async def _send_tool_result(self, tool_use_id, result_json): return True
    async def _close_transport(self): ...


async def tool(s, name, args, n=[0]):
    n[0] += 1
    await s._start_tool({"toolName": name, "toolUseId": f"t{n[0]}", "content": json.dumps(args)})
    return json.loads(s.tool_calls[-1]["output"])


def say(s, role, text):
    s.transcripts.append((role, text))


async def main():
    print("normalize_county('New Jersey') ->", normalize_county("New Jersey"))
    print("normalize_county('Monmouth County, NJ') ->", normalize_county("Monmouth County, NJ"))
    print("possible_county('mom mouth') ->", possible_county("mom mouth"))
    print("possible_county(\"my mom's\") ->", possible_county("my mom's"))
    print("intake_next_question_sync({}) ->", intake_next_question_sync({}))
    print("…with kind_of_help + county 'mom mouth' ->",
          intake_next_question_sync({"kind_of_help": "help with bathing", "county": "mom mouth"}))

    s = Quiet()
    say(s, "USER", "My mom needs help with bathing at home.")
    say(s, "ASSISTANT", "Which New Jersey county is care needed in?")
    say(s, "USER", "Monmouth.")
    # The model guesses a relationship the caller never stated, and invents a start time and a name.
    r = await tool(s, "intake_next_question", {"kind_of_help": "help with bathing", "county": "Monmouth",
                                               "relationship": "daughter", "timeline": "now", "caller_name": "Ann"})
    print("\nintake_next_question with model guesses ->", r)
    print("validated details kept by the session:", s._intake_details)

    r = await tool(s, "save_intake", {"kind_of_help": "help with bathing", "county": "Monmouth", "relationship": "daughter",
                                      "callback_phone": "201-555-0147"})
    print("\nearly save_intake ->", r)

    say(s, "ASSISTANT", "What is your relationship to the person who needs care?")
    say(s, "USER", "I'm her daughter.")
    say(s, "ASSISTANT", "When would you like care to start?")
    say(s, "USER", "Next week.")
    say(s, "ASSISTANT", "What name should the coordinator ask for?")
    say(s, "USER", "My name is Ann.")
    full = {"kind_of_help": "help with bathing", "county": "Monmouth", "relationship": "daughter",
            "timeline": "next week", "caller_name": "Ann", "callback_phone": "201-555-0147"}
    r = await tool(s, "save_intake", full)
    print("\nsave_intake, all answers, no readback yet ->", r)

    say(s, "ASSISTANT", "I have a number ending in 0 1 4 7. Is that correct?")
    say(s, "USER", "Yes.")
    r = await tool(s, "save_intake", full)
    print("\nafter a last-four readback + yes ->", {k: r[k] for k in ("saved", "confirmation_required") if k in r})

    say(s, "ASSISTANT", "Let me read that back: two zero one, five five five, zero one four seven. Is that callback number correct?")
    say(s, "USER", "Yes, that's correct.")
    r = await tool(s, "save_intake", full)
    print("\nafter the full readback + 'Yes, that's correct.' ->", r)
    files = sorted(os.listdir(TMP))
    print("files in the intake folder:", ["<created_at>-<intake_id>.json" for _ in files])
    with open(os.path.join(TMP, files[0])) as fh:
        rec = json.load(fh)
    print("saved record keys:", list(rec))
    r = await tool(s, "save_intake", full)
    print("\nsame save again ->", {k: r.get(k) for k in ("saved", "already_saved", "guidance")}, "| files now:", len(os.listdir(TMP)))

    try:
        with open(os.path.join(TMP, files[0]), "x") as fh:
            fh.write("overwrite?")
    except FileExistsError as exc:
        print("open(existing, 'x') ->", type(exc).__name__)

    s2 = Quiet()
    say(s2, "USER", "My mother lives alone.")
    from careonex_voice.intake.evidence import relationship_stated_by_caller
    print("\nrelationship_stated_by_caller('daughter', ['My mother lives alone.']) ->",
          relationship_stated_by_caller("daughter", s2.transcripts))
    print("…after \"I'm not her daughter, I'm her neighbour.\" ->",
          relationship_stated_by_caller("daughter", s2.transcripts + [("USER", "I'm not her daughter, I'm her neighbour.")]))
    shutil.rmtree(TMP)


asyncio.run(main())
