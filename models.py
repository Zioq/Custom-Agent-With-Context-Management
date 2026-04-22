from pydantic import BaseModel
""" Set up user's context """
class UserAccountContext(BaseModel):
    
    customer_id: int
    name: str
    tier: str = "basic"

class InputGuardRailOutput(BaseModel):

    is_off_topic: bool
    reason: str

""" Log purpose """
class HandoffData(BaseModel):
    to_agent_name :str
    issue_type: str
    issue_description: str
    reason: str

class TechincalOutputGuardRailOutput(BaseModel):

    contains_off_topic: bool
    contains_billing_data: bool
    contains_account_data: bool
    reason: str