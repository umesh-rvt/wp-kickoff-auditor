import streamlit as st

def input_inventory_table(inputs):
    if not inputs:
        st.info("No inputs added yet.")
        return
        
    st.markdown("### 📂 Input Inventory")
    
    data = []
    for i in inputs:
        data.append({
            "Name": i["name"],
            "Type": i["type"],
            "Size/Length": f"{len(i.get('content', ''))} chars" if i["type"] == "text_file" else "Image"
        })
    
    st.table(data)

def render_decision_card(decision):
    """Renders an architecture decision card."""
    risk_color = {
        "High": "#ff4444",
        "Medium": "#ff8800",
        "Low": "#00aa00"
    }.get(decision.get('risk_level', 'Low'), "#999")

    st.markdown(f"""
    <div style="border: 1px solid #ddd; border-radius: 8px; padding: 20px; margin-bottom: 20px; background: white;">
        <div style="display: flex; justify-content: space-between; align-items: start;">
            <h3 style="margin-top: 0; color: #333;">{decision.get('decision_title')}</h3>
            <span style="background: {risk_color}20; color: {risk_color}; padding: 4px 8px; border-radius: 4px; font-size: 0.8em; font-weight: bold;">
                {decision.get('risk_level')} Risk
            </span>
        </div>
        <p><strong>💡 Recommendation:</strong> {decision.get('recommendation')}</p>
        <p><strong>🤔 Rationale:</strong> {decision.get('rationale')}</p>
        
        <div style="background: #f8f9fa; padding: 15px; border-radius: 6px; margin-top: 15px;">
            <strong style="display: block; margin-bottom: 8px;">🛠️ Implementation Steps:</strong>
            <ul style="margin: 0; padding-left: 20px;">
                {''.join([f'<li>{step}</li>' for step in decision.get('implementation_steps', [])])}
            </ul>
        </div>
        
        <div style="display: flex; gap: 20px; margin-top: 15px; font-size: 0.9em;">
            <div style="flex: 1;">
                <strong style="color: #d32f2f;">⚠️ Pitfalls:</strong>
                <p style="margin: 5px 0 0 0;">{decision.get('pitfalls')}</p>
            </div>
            <div style="flex: 1;">
                <strong style="color: #2e7d32;">✅ Acceptance Criteria:</strong>
                <ul style="margin: 5px 0 0 0; padding-left: 20px;">
                     {''.join([f'<li>{ac}</li>' for ac in decision.get('acceptance_criteria', [])])}
                </ul>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_risk_card(risk):
    """Renders a risk register item."""
    impact_color = {
        "Critical": "#d32f2f",
        "High": "#f57c00",
        "Medium": "#fbc02d",
        "Low": "#388e3c"
    }.get(risk.get('impact', 'Low'), "#999")

    st.markdown(f"""
    <div style="border-left: 4px solid {impact_color}; background: #fff; padding: 15px; border-radius: 0 4px 4px 0; margin-bottom: 10px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
        <div style="display: flex; justify-content: space-between;">
            <strong style="color: #333;">{risk.get('category')}</strong>
            <span style="color: {impact_color}; font-weight: bold;">{risk.get('impact')}</span>
        </div>
        <p style="margin: 5px 0;">{risk.get('description')}</p>
        <div style="margin-top: 8px; font-size: 0.9em;">
            <strong>🛡️ Mitigation:</strong> {risk.get('mitigation')}
            <span style="margin-left: 10px; color: #666;">(Owner: {risk.get('owner')})</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_phase_accordion(phases):
    """Renders implementation phases."""
    for phase in phases:
        with st.expander(f"Phase {phase.get('phase_number')}: {phase.get('name')} ({phase.get('duration_estimate')})"):
            st.markdown("#### 📦 Key Deliverables")
            for d in phase.get('key_deliverables', []):
                st.markdown(f"- {d}")
            
            st.markdown("#### 📋 Tasks Breakdown")
            for task in phase.get('tasks', []):
                st.markdown(f"""
                - **{task.get('name')}** ({task.get('estimated_hours')}) - *{task.get('role')}*
                  <br><small style="color: #666;">Criteria: {', '.join(task.get('acceptance_criteria', []))}</small>
                """, unsafe_allow_html=True)

def render_checklist(title, items):
    """Renders a checklist."""
    st.markdown(f"#### {title}")
    for item in items:
        st.markdown(f"⬜ {item}")
