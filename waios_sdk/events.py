import json
from datetime import datetime, timezone
from uuid import uuid4

def observation(source, payload):
    if not isinstance(source, str) or not source.strip() or not isinstance(payload, dict):
        raise ValueError('source and object payload required')
    snapshot = json.loads(json.dumps(payload, allow_nan=False))
    return {'schema':'waios.observation.v1','id':str(uuid4()),'source':source,'timestamp':datetime.now(timezone.utc).isoformat(),'payload':snapshot}
