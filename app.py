import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# 1. KONFIGURASI HALAMAN 
st.set_page_config(page_title="CVision AI | Dashboard", layout="wide", page_icon="🚀")

# 2. LOAD DATASET 
@st.cache_data
def load_data():
    df_res = pd.read_csv("data/Cleaned_Resume_Final.csv")
    df_job = pd.read_csv("data/Cleaned_JobDesc_Final.csv")
    return df_res, df_job

df_resume, df_jobs = load_data()

# 3. SIDEBAR 
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/1157/1157109.png", width=120) # Logo robot lucu
    st.title("CVision AI 🚀")
    st.caption("Applicant Tracking System (ATS) Analyzer")
    st.divider()
    st.write("👨‍💻 **Tim Data Science:**")
    st.write("- Fatimah Azzahra")
    st.write("- Hasya Nisrina Afifah H")
    st.write("🎓 **ID Tim:** CC26-PSU231")
    st.divider()
    st.success("Status Server: Online & Siap Digunakan")

# 4. HEADER & KPI METRICS 
st.title("📊 CVision AI - Talent Intelligence Dashboard")
st.markdown("*Platform Analisis Kesenjangan Kompetensi Pelamar dan Kebutuhan Industri.*")
st.write("")

# Membuat 3 Kotak Metrik di Atas
kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric(label="Total CV Pelamar Diproses", value=f"{len(df_resume):,} Data")
kpi2.metric(label="Total Lowongan Diekstrak", value=f"{len(df_jobs):,} Data")
kpi3.metric(label="Algoritma AI", value="Ready to Train", delta="100% Bersih")
st.divider()


# 5. TAB NAVIGASI UTAMA
tab1, tab2, tab3 = st.tabs(["🏠 Executive Summary", "📄 CV Analytics", "🏢 Job Desc Analytics"])

# --- TAB 1: BERANDA & A/B TESTING ---
with tab1:
    st.subheader("Selamat Datang di Pusat Data CVision AI")
    st.write("Dashboard ini menjembatani hasil kerja tim Data Science untuk digunakan oleh tim AI Engineer dalam membangun sistem pencocokan (matching) pekerjaan otomatis.")
    
    st.markdown("### 🧪 Hasil Uji Statistik (A/B Testing)")
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("📊 **Pengujian 1: Panjang CV (IT vs Business Dev)**")
        st.write("- **P-Value:** `0.0001` (Sangat Signifikan)")
        st.write("- **Kesimpulan:** Model AI tidak boleh menilai pelamar dari panjang tulisan CV, melainkan dari kepadatan kata kunci (skill) agar penilaian adil.")
        
    with col2:
        st.warning("📈 **Pengujian 2: Minat Pelamar (Remote vs On-site)**")
        st.write("- **P-Value:** `< 0.05` (Signifikan)")
        st.write("- **Kesimpulan:** Kebijakan *Remote Work* terbukti meningkatkan jumlah *views*. Fleksibilitas ini akan dijadikan parameter utama pada algoritma rekomendasi ATS.")

# --- TAB 2: ANALISIS RESUME ---
with tab2:
    st.header("Analisis Data Curriculum Vitae")
    
    col_res1, col_res2 = st.columns(2)
    
    with col_res1:
        st.subheader("Distribusi Sektor Pekerjaan Pelamar")
        cat_counts = df_resume['Category'].value_counts().reset_index()
        cat_counts.columns = ['Kategori', 'Jumlah']
        
        fig1, ax1 = plt.subplots(figsize=(8, 6))
        sns.barplot(x='Jumlah', y='Kategori', data=cat_counts, palette='mako', hue='Kategori', legend=False, ax=ax1)
        ax1.set_xlabel("")
        ax1.set_ylabel("")
        st.pyplot(fig1)
        
    with col_res2:
        st.subheader("Top 10 Keahlian Pelamar Paling Dominan")
        all_res_text = ' '.join(df_resume['clean_resume'].dropna())
        res_word_counts = Counter(all_res_text.split()).most_common(10)
        df_res_words = pd.DataFrame(res_word_counts, columns=['Skill', 'Frekuensi'])
        
        fig2, ax2 = plt.subplots(figsize=(8, 6))
        sns.barplot(x='Frekuensi', y='Skill', data=df_res_words, palette='flare', hue='Skill', legend=False, ax=ax2)
        ax2.set_xlabel("")
        ax2.set_ylabel("")
        st.pyplot(fig2)

    # Gunakan expander agar tabel rapi dan bisa disembunyikan
    with st.expander("Klik untuk melihat Tabel Data Pelamar Bersih (Siap Ekspor)"):
        st.dataframe(df_resume[['ID', 'Category', 'clean_resume']].head(50), use_container_width=True)

# --- TAB 3: ANALISIS JOB DESC  ---
with tab3:
    st.header("Analisis Kebutuhan Industri Saat Ini")
    
    col_job1, col_job2 = st.columns(2)

    with col_job1:
        st.subheader("Kategori Lowongan Terbanyak")
        df_valid_skills = df_jobs[df_jobs['skill_abr'] != 'UNKNOWN']
        df_skill_counts = df_valid_skills['skill_abr'].value_counts().head(10).reset_index()
        df_skill_counts.columns = ['Skill', 'Jumlah']
        
        skill_map = {
            'MGMT': 'Management', 'IT': 'Information Tech', 'SALE': 'Sales',
            'MRKT': 'Marketing', 'FIN': 'Finance', 'ANLS': 'Analysis',
            'CUST': 'Customer Service', 'ENG': 'Engineering', 'HR': 'Human Resources'
        }
        df_skill_counts['Skill'] = df_skill_counts['Skill'].map(skill_map).fillna(df_skill_counts['Skill'])
        
        fig3, ax3 = plt.subplots(figsize=(8, 6))
        sns.barplot(x='Jumlah', y='Skill', data=df_skill_counts, palette='viridis', hue='Skill', legend=False, ax=ax3)
        ax3.set_xlabel("")
        ax3.set_ylabel("")
        st.pyplot(fig3)

    with col_job2:
        st.subheader("Top 10 Skill Paling Dicari Perusahaan")
        if 'required_skills' in df_jobs.columns:
            all_req_skills = df_jobs['required_skills'].str.cat(sep=', ').split(', ')
            all_req_skills = [s for s in all_req_skills if s.lower() != 'none' and s != '']
            req_counts = Counter(all_req_skills).most_common(10)
            df_req = pd.DataFrame(req_counts, columns=['Requirement', 'Frekuensi'])
            
            fig4, ax4 = plt.subplots(figsize=(8, 6))
            sns.barplot(x='Frekuensi', y='Requirement', data=df_req, palette='crest', hue='Requirement', legend=False, ax=ax4)
            ax4.set_xlabel("")
            ax4.set_ylabel("")
            st.pyplot(fig4)

    with st.expander("Klik untuk melihat Tabel Hasil Feature Engineering (Untuk AI Engineer)"):
        st.dataframe(df_jobs[['title', 'formatted_work_type', 'required_skills']].head(50), use_container_width=True)