def calculate_risk(property_data):
    risk_score = 0
    if not property_data['rera_number']:
        risk_score += 40
    if not property_data['documents']['title_deed']:
        risk_score += 30
    if property_data['status'] == 'Ready to Move' and not property_data['documents']['occupancy_certificate']:
        risk_score += 20
        
    if risk_score > 60:
        return "High", risk_score
    elif risk_score > 30:
        return "Medium", risk_score
    else:
        return "Low", risk_score
