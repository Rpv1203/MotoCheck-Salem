import streamlit as st
import sqlite3, json, io
from datetime import datetime, timezone
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from xml.sax.saxutils import escape
from engine import WEIGHTS, assess
st.set_page_config(page_title='MotoCheck Salem',page_icon='🏍️')
st.title('MotoCheck Salem')
st.caption('Prototype | Operator-entered findings, not a safety certificate or government verification.')
with st.form('inspection'):
    model=st.text_input('Vehicle make and model')
    year=st.number_input('Manufacturing year',1980,2026,2020)
    km=st.number_input('Odometer (km)',min_value=0,step=100)
    price=st.number_input('Asking price (INR)',min_value=0,step=500)
    st.subheader('Mechanical inspection')
    conditions={k:st.selectbox(f'{k} ({w}%)',['Not inspected','Good','Fair','Poor','Critical']) for k,w in WEIGHTS.items()}
    st.subheader('Document checks')
    docs={k:st.selectbox(k,['Not checked','Checked by operator','Discrepancy']) for k in ['RC','Ownership','Insurance','Accident/theft history']}
    notes=st.text_area('Findings and limitations')
    repair=st.number_input('Operator estimated repair cost (INR)',min_value=0,step=100)
    submitted=st.form_submit_button('Generate and save report')
if submitted:
    if not model.strip(): st.error('Enter vehicle make and model.')
    else:
        score,advice,critical=assess(conditions,docs)
        record=dict(model=model,year=year,km=km,price=price,conditions=conditions,documents=docs,notes=notes,repair=repair,score=score,advice=advice,created=datetime.now(timezone.utc).isoformat())
        with sqlite3.connect('inspections.db') as db:
            db.execute('CREATE TABLE IF NOT EXISTS inspections (id INTEGER PRIMARY KEY, record TEXT NOT NULL)')
            cur=db.execute('INSERT INTO inspections(record) VALUES (?)',(json.dumps(record),)); record['id']=cur.lastrowid
        st.session_state['report']=record
if 'report' in st.session_state:
    r=st.session_state['report']; st.metric('Condition score','Incomplete' if r['score'] is None else f"{r['score']:.1f}/100")
    st.info(r['advice']); st.write(r['conditions']); st.write(r['documents'])
    buf=io.BytesIO(); styles=getSampleStyleSheet(); story=[Paragraph('MotoCheck Salem | Prototype report',styles['Title'])]
    for k,v in r.items():
        story.append(Paragraph(escape(f'{k}: {v}'),styles['BodyText'])); story.append(Spacer(1,8))
    story.append(Paragraph('Operator-entered findings only. Not a safety certificate or official document verification. Repair estimate is not a quotation.',styles['BodyText']))
    SimpleDocTemplate(buf).build(story)
    st.download_button('Download PDF report',buf.getvalue(),file_name=f"inspection_{r['id']}.pdf",mime='application/pdf')
