"""
Evaluation module: compares predicted slot occupancy against PKLot XML labels.

Rules:
  - Labels are ONLY used here for evaluation, never for making predictions.
  - XML files with 0 <space> entries have no ground truth and are excluded.
  - Individual <space> entries missing an "occupied" attribute are skipped and counted.
"""

from slots import parse_xml_spaces


def evaluate_image(xml_path, slot_results):
    """Compare slot_results against ground-truth labels in xml_path.

    Returns a dict with counts for this image:
      - "excluded": True if XML has 0 spaces
      - "evaluated": number of slots with valid ground truth
      - "skipped_no_label": number of spaces missing "occupied"
      - "tp", "tn", "fp", "fn"
    """
    spaces = parse_xml_spaces(xml_path)
    if len(spaces) == 0:
        return {
            "image": xml_path.stem,
            "excluded": True,
            "evaluated": 0,
            "skipped_no_label": 0,
            "tp": 0,
            "tn": 0,
            "fp": 0,
            "fn": 0,
        }

    pred_by_id = {str(s["id"]): bool(s["occupied"]) for s in slot_results}

    tp = tn = fp = fn = skipped = 0
    for space in spaces:
        if space["occupied"] is None:
            skipped += 1
            continue

        sid = str(space["id"])
        if sid not in pred_by_id:
            continue

        gt = bool(space["occupied"])
        pred = pred_by_id[sid]

        if pred and gt:
            tp += 1
        elif not pred and not gt:
            tn += 1
        elif pred and not gt:
            fp += 1
        else:
            fn += 1

    return {
        "image": xml_path.stem,
        "excluded": False,
        "evaluated": tp + tn + fp + fn,
        "skipped_no_label": skipped,
        "tp": tp,
        "tn": tn,
        "fp": fp,
        "fn": fn,
    }


def summarize_metrics(image_stats):
    """Aggregate TP, TN, FP, FN, accuracy, and skipped counts across images."""
    excluded_images = [s["image"] for s in image_stats if s["excluded"]]
    included = [s for s in image_stats if not s["excluded"]]

    tp = sum(s["tp"] for s in included)
    tn = sum(s["tn"] for s in included)
    fp = sum(s["fp"] for s in included)
    fn = sum(s["fn"] for s in included)
    evaluated = sum(s["evaluated"] for s in included)
    skipped = sum(s["skipped_no_label"] for s in included)

    accuracy = (tp + tn) / evaluated if evaluated > 0 else 0.0

    return {
        "images_evaluated": len(included),
        "images_excluded": excluded_images,
        "slots_evaluated": evaluated,
        "slots_skipped_no_label": skipped,
        "tp": tp,
        "tn": tn,
        "fp": fp,
        "fn": fn,
        "accuracy": accuracy,
    }
