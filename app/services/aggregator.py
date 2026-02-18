def aggregator_node(state):
    return {
        "final_output": {
            "claim_id": state.claim_id,
            "identity": state.identity_data,
            "discharge_summary": state.discharge_data,
            "itemized_bill": state.itemized_data
        }
    }

