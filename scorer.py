class HairScorer:
    def calculate_score(self, analysis: dict) -> dict:
        oiliness = analysis["oiliness"]
        dryness = analysis["dryness"]
        density = analysis["density"]
        dandruff = analysis["dandruff"]
        damage = analysis["damage"]

        oil_penalty = self._penalty(oiliness, 60, 15)
        dry_penalty = self._penalty(dryness, 50, 20)
        density_penalty = self._inverse_penalty(density, 40, 25)
        dandruff_penalty = self._penalty(dandruff, 30, 20)
        damage_penalty = self._penalty(damage, 40, 20)

        total_penalty = oil_penalty + dry_penalty + density_penalty + dandruff_penalty + damage_penalty

        score = int(max(0, min(100, 100 - total_penalty)))

        return {
            "overall_score": score,
            "grade": self._grade(score),
            "breakdown": {
                "oiliness_penalty": round(oil_penalty, 2),
                "dryness_penalty": round(dry_penalty, 2),
                "density_penalty": round(density_penalty, 2),
                "dandruff_penalty": round(dandruff_penalty, 2),
                "damage_penalty": round(damage_penalty, 2)
            }
        }

    def _penalty(self, value, threshold, max_penalty):
        if value <= threshold:
            return 0
        return ((value - threshold) / (100 - threshold)) * max_penalty

    def _inverse_penalty(self, value, threshold, max_penalty):
        if value >= threshold:
            return 0
        return ((threshold - value) / threshold) * max_penalty

    def _grade(self, score):
        if score >= 80:
            return "Excellent"
        elif score >= 60:
            return "Good"
        elif score >= 40:
            return "Fair"
        elif score >= 20:
            return "Poor"
        return "Critical"