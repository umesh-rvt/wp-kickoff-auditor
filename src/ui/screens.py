import streamlit as st
import time
from src.ingest.documents import process_uploaded_file
from src.ingest.images import prepare_image_payload
from src.ingest.links import process_links
from src.ui.components import (
    input_inventory_table, 
    render_decision_card, 
    render_risk_card, 
    render_phase_accordion,
    render_checklist
)
from src.report.renderer import render_report_markdown, json_to_download

def render_wizard():
    # Session State Init
    if "inputs" not in st.session_state:
        st.session_state["inputs"] = []
    if "current_step" not in st.session_state:
        st.session_state["current_step"] = 1
    if "audit_report" not in st.session_state:
        st.session_state["audit_report"] = None

    # Step Progress
    st.progress(st.session_state["current_step"] / 4)
    
    # --- STEP 1: INPUTS ---
    if st.session_state["current_step"] == 1:
        st.subheader("Step 1: Gather Project Inputs")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            uploaded_docs = st.file_uploader("Upload Documents (PDF, DOCX, TXT)", accept_multiple_files=True)
            uploaded_images = st.file_uploader("Upload Design Images", type=["png", "jpg", "jpeg", "webp"], accept_multiple_files=True)
            figma_links = st.text_area("Figma / Design Links")
            manual_text = st.text_area("Manual Context / Notes")
            
            if st.button("Process & Next"):
                inputs = []
                
                # Process Docs
                if uploaded_docs:
                    for doc in uploaded_docs:
                        content = process_uploaded_file(doc)
                        if content:
                            inputs.append({"name": doc.name, "type": "text_file", "content": content})
                
                # Process Images
                if uploaded_images:
                    for img in uploaded_images:
                        payload = prepare_image_payload(img)
                        inputs.append({"name": img.name, "type": "image_url", "content": payload})

                # Process Links
                if figma_links:
                    links = process_links(figma_links)
                    inputs.append({"name": "Design Links", "type": "text_file", "content": "\n".join(links)})
                
                # Process Manual Text
                if manual_text:
                    inputs.append({"name": "Manual Notes", "type": "text_file", "content": manual_text})
                
                if not inputs:
                    st.error("Please provide at least one input.")
                else:
                    st.session_state["inputs"] = inputs
                    st.session_state["current_step"] = 2
                    st.rerun()

        with col2:
            st.info("Upload project artifacts here. We accept most document formats and images.")
            input_inventory_table(st.session_state["inputs"])

    # --- STEP 2: CONFIGURE ---
    elif st.session_state["current_step"] == 2:
        st.subheader("Step 2: Configure Audit Parameters")
        
        col1, col2 = st.columns(2)
        with col1:
            site_type = st.selectbox("Site Type", ["Marketing", "Ecommerce", "LMS", "Directory", "SaaS/WebApp", "Custom"])
            build_style = st.selectbox("Preferred Build Style", ["Custom Theme (Classic)", "Block Theme (FSE)", "Headless", "Hybrid (Elementor/Beaver)", "Legacy/Refactor"])
            
        with col2:
            strict_mode = st.toggle("Strict Best Practices Mode", value=True)
            generate_email = st.toggle("Generate Client Email Drafts", value=True)
        
        st.divider()
        
        c1, c2 = st.columns(2)
        if c1.button("← Back"):
            st.session_state["current_step"] = 1
            st.rerun()
            
        if c2.button("Run Audit →", type="primary"):
            st.session_state["config"] = {
                "site_type": site_type,
                "build_style": build_style,
                "strict_mode": strict_mode,
                "generate_email": generate_email,
                "manual_text": "" 
            }
            st.session_state["current_step"] = 3
            st.rerun()

    # --- STEP 3: RUNNING ---
    elif st.session_state["current_step"] == 3:
        st.subheader("Step 3: Analyzing Project...")
        
        from src.llm.pipeline import AuditPipeline
        
        api_key = st.session_state.get("api_key")
        if not api_key:
            st.error("API Key missing. Please add it in the sidebar.")
            if st.button("Back"):
                st.session_state["current_step"] = 1
                st.rerun()
            return

        with st.status("Running Technical Audit Workflow", expanded=True) as status:
            pipeline = AuditPipeline(api_key)
            
            st.write("🔍 Digesting inputs...")
            # Separate inputs
            text_inputs = [i for i in st.session_state["inputs"] if i["type"] == "text_file"]
            image_inputs = [i["content"] for i in st.session_state["inputs"] if i["type"] == "image_url"]
            
            time.sleep(1) # UX pause
            
            st.write("🧠 Synthesizing architecture & risks (This may take 30-60s)...")
            try:
                result = pipeline.run_audit(
                    text_inputs=text_inputs,
                    image_inputs=image_inputs,
                    user_preferences=st.session_state["config"]
                )
                st.session_state["audit_report"] = result
                st.write("✅ Audit Complete!")
                status.update(label="Audit Successful", state="complete")
                time.sleep(1)
                st.session_state["current_step"] = 4
                st.rerun()
                
            except Exception as e:
                st.error(f"Analysis Failed: {str(e)}")
                status.update(label="Audit Failed", state="error")
                if st.button("Retry Analysis"):
                    st.rerun()

    # --- STEP 4: REPORT ---
    elif st.session_state["current_step"] == 4:
        data = st.session_state["audit_report"]
        
        # Navigation
        with st.sidebar:
            st.markdown("### 📑 Report Outline")
            report_section = st.radio(
                "Navigate to:",
                ["Executive Summary", "Architecture Strategy", "Content Model", "Implementation Plan", "Risk Register", "QA & Security", "Exports"]
            )
            
            st.divider()
            if st.button("Start New Audit"):
                st.session_state["current_step"] = 1
                st.session_state["inputs"] = []
                st.session_state["audit_report"] = None
                st.rerun()

        # Render Sections
        if report_section == "Executive Summary":
            st.title("📊 Executive Summary")
            
            # Overview
            ov = data.get('project_overview', {})
            st.info(f"**{ov.get('project_type')} Project** | {ov.get('summary')}")
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("#### 🎯 Key Goals")
                for goal in ov.get('key_goals', []):
                    st.markdown(f"- {goal}")
            with col2:
                st.markdown("#### 👥 Target Audience")
                st.write(ov.get('target_audience'))
                
            st.divider()
            
            # Scope
            st.markdown("### 🔭 Scope Breakdown")
            scope = data.get('scope_breakdown', {})
            c1, c2, c3 = st.columns(3)
            with c1:
                st.markdown("**Pages/Templates**")
                for p in scope.get('pages', []): st.markdown(f"- {p}")
            with c2:
                st.markdown("**Features**")
                for f in scope.get('features', []): st.markdown(f"- {f}")
            with c3:
                st.markdown("**Integrations**")
                for i in scope.get('integrations', []): st.markdown(f"- {i}")
                
            st.divider()
            st.markdown("### ❓ Assumptions & Open Questions")
            for q in data.get('assumptions_and_open_questions', []):
                st.warning(q)

        elif report_section == "Architecture Strategy":
            st.title("🏗️ Architecture Strategy")
            
            arch = data.get('architecture_decisions', {})
            
            # Decisions
            st.markdown("### Key Technical Decisions")
            for decision in arch.get('decisions', []):
                render_decision_card(decision)
                
            st.divider()
            
            # Stack & Hosting
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("### ☁️ Hosting Recommendation")
                st.info(arch.get('hosting_recommendation'))
            
            with c2:
                st.markdown("### 🥞 Recommended Stack")
                stack = data.get('recommended_stack', {})
                st.markdown("**Core:** " + ", ".join(stack.get('core', [])))
                st.markdown("**Plugins:** " + ", ".join(stack.get('plugins', [])))
                st.markdown("**Dev Tools:** " + ", ".join(stack.get('dev_tools', [])))

        elif report_section == "Content Model":
            st.title("📦 Content Model")
            cm = data.get('content_model', {})
            
            st.markdown("### Custom Post Types")
            if cm.get('custom_post_types'):
                for cpt in cm.get('custom_post_types'):
                    # Handle both dict and string if model varies, but schema says Dict
                    if isinstance(cpt, dict):
                         st.markdown(f"**{list(cpt.keys())[0]}**: {list(cpt.values())[0]}")
                    else:
                         st.write(cpt)
            else:
                st.write("No Custom Post Types required.")
            
            st.markdown("### Taxonomies")
            if cm.get('taxonomies'):
                 for tax in cm.get('taxonomies'):
                    if isinstance(tax, dict):
                         st.markdown(f"**{list(tax.keys())[0]}**: {list(tax.values())[0]}")
                    else:
                         st.write(tax)
            else:
                 st.write("No Custom Taxonomies required.")
            
            st.markdown("### ACF Field Groups")
            if cm.get('acf_field_groups'):
                 for acf in cm.get('acf_field_groups'):
                    if isinstance(acf, dict):
                         st.markdown(f"**{list(acf.keys())[0]}**: {list(acf.values())[0]}")
                    else:
                         st.write(acf)
            else:
                 st.write("No custom field groups specified.")

        elif report_section == "Implementation Plan":
            st.title("📅 Implementation Plan")
            
            phases = data.get('implementation_plan', [])
            render_phase_accordion(phases)
            
            st.divider()
            st.markdown("### ⏱️ Estimates")
            estimates = data.get('estimates', {})
            st.json(estimates)

        elif report_section == "Risk Register":
            st.title("🛡️ Risk Register")
            risks = data.get('risk_register', [])
            if not risks:
                st.success("No high-level risks identified.")
            for risk in risks:
                render_risk_card(risk)

        elif report_section == "QA & Security":
            st.title("✅ QA, Security & Ops")
            
            tab_qa, tab_sec, tab_ops = st.tabs(["QA Strategy", "Security & Performance", "Deployment"])
            
            with tab_qa:
                qa = data.get('qa_test_plan', {})
                st.markdown("#### Test Types")
                for t in qa.get('test_types', []): st.markdown(f"- {t}")
                st.markdown("#### Browser Support")
                for b in qa.get('browser_support', []): st.markdown(f"- {b}")
                
            with tab_sec:
                c1, c2 = st.columns(2)
                with c1:
                    render_checklist("Security Plan", data.get('security_plan', []))
                with c2:
                    render_checklist("Performance Plan", data.get('performance_plan', []))
                    
                st.markdown("#### SEO & Accessibility")
                for item in data.get('seo_and_accessibility_plan', []):
                    st.markdown(f"- {item}")
                    
            with tab_ops:
                render_checklist("Deployment & Ops", data.get('deployment_and_ops', []))

        elif report_section == "Exports":
            st.title("📤 Exports & Client Deliverables")
            
            st.markdown("### Client Emails")
            comm = data.get('client_ready_outputs', {})
            
            with st.expander("📧 Scope Clarification Email Draft"):
                st.text_area("Copy this:", value=comm.get('scope_clarification_email_draft'), height=300)
            
            c1, c2 = st.columns(2)
            with c1:
                render_checklist("Required Assets Checklist", comm.get('required_assets_checklist', []))
            with c2:
                render_checklist("Handover Checklist", comm.get('handover_checklist', []))
            
            st.divider()
            st.markdown("### Raw Data")
            json_str = json_to_download(data)
            st.download_button("Download Full Audit JSON", json_str, "wp_audit_report.json", "application/json")
