"""Internal caseworker sandbox (decided 13 Dec 2026). NOT part of the public site.

- Profiles are invented. Creating one requires an explicit `synthetic=True` confirmation, and the
  profile is labelled SYNTHETIC in every output.
- Only the caseworker role may use it (SCOPE §2). Other roles are refused.
- It runs the stage 1 shortlist against the synthetic population and records simulated confirmations
  through the confidence register. Nothing is sent to anyone, and nothing is stored outside memory.
- Synthetic data only this semester (SCOPE §4).
"""

from namebridge.confidence import Register
from namebridge.shortlist import shortlist

ROLE = "caseworker"


class SandboxError(ValueError):
    pass


class Sandbox:
    def __init__(self, population, actor):
        """population: iterable of (record_id, name) for SYNTHETIC records only."""
        if actor.get("role") != ROLE:
            raise SandboxError("only the caseworker role may use the sandbox")
        self.population = list(population)
        self.actor = actor["id"]
        self.register = Register()
        self.profiles = {}

    def create_profile(self, profile_id, name, age, region, synthetic):
        if synthetic is not True:
            raise SandboxError("refused: set synthetic=True. This sandbox takes invented profiles only.")
        if profile_id in self.profiles:
            raise SandboxError("profile already exists")
        self.profiles[profile_id] = {"name": name, "age": age, "region": region, "label": "SYNTHETIC"}
        self.register.add(profile_id, "name", name, "self_stated", self.actor)
        self.register.add(profile_id, "region", region, "self_stated", self.actor)
        self.register.add(profile_id, "age", age, "model_estimate", self.actor)
        return self.profiles[profile_id]

    def confirm(self, profile_id, field, evidence_ref):
        """Simulated external confirmation. The reference is a label for the exercise, not a document."""
        if profile_id not in self.profiles:
            raise SandboxError("no such profile")
        return self.register.raise_level(profile_id, field, f"SIMULATED:{evidence_ref}", self.actor)

    def shortlist_for(self, profile_id, k=20):
        profile = self._profile(profile_id)
        out = shortlist(profile["name"], self.population, k=k)
        out["label"] = "SYNTHETIC"
        out["profile"] = profile_id
        out["confidence"] = self.register.public_view(profile_id)
        return out

    def _profile(self, profile_id):
        try:
            return self.profiles[profile_id]
        except KeyError:
            raise SandboxError("no such profile") from None
