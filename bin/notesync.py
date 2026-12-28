import json

MC = "/servicesNS/nobody/missioncontrol/public/v2"


def _v(row, *keys):
    for k in keys:
        v = row.get(k)
        if isinstance(v, list):
            v = v[0] if v else None
        if v not in (None, ""):
            return str(v)
    return ""


def to_investigation(service, row):
    inv, note = _v(row, "investigation_id"), _v(row, "markdown")
    if not inv or not note:
        return []
    body = {"content": "**From finding " + _v(row, "finding_id") + "** (" + _v(row, "author") + ", " + _v(row, "created_at") + ")\n\n" + note}
    return [("POSTJSON", MC + "/investigations/" + inv + "/notes", body, "add note to investigation " + inv)]


def to_findings(service, row):
    fid, note = _v(row, "finding_id"), _v(row, "markdown")
    if not fid or not note:
        return []
    return [("POST", "/services/notable_update", {"ruleUIDs": fid, "comment": note[:4000]}, "comment on finding " + fid)]


OPS = {"to_investigation": to_investigation, "to_findings": to_findings}


if __name__ == "__main__":
    from restops import make_command, dispatch
    import sys
    dispatch(make_command(OPS), sys.argv, sys.stdin, sys.stdout, __name__)
