import numpy as np
import matplotlib.pyplot as plt
import streamlit as st


# -----------------------------
# Streamlit temel ayar
# -----------------------------
st.set_page_config(page_title="Lineer Cebir Lab", page_icon="📐")

st.title("📐 Lineer Cebir Lab – 2D Vektörler ve Matris Dönüşümleri")
st.write(
    """
Bu laboratuvarda düzlemde bir vektör (ok) seçip,
ona 2×2 bir matris uygulayarak nasıl dönüştüğünü gözlemleyeceksin.

- Vektör bileşenlerini (`v_x`, `v_y`) ayarla  
- Matris elemanlarını (`a, b, c, d`) değiştir  
- Dönüşüm öncesi ve sonrası vektörü aynı grafikte incele
"""
)

st.markdown("---")


# -----------------------------
# Vektör girişleri
# -----------------------------
st.subheader("1️⃣ Vektörü Seç")

col_v1, col_v2 = st.columns(2)
with col_v1:
    v_x = st.slider("v_x", min_value=-5.0, max_value=5.0, value=1.0, step=0.5)
with col_v2:
    v_y = st.slider("v_y", min_value=-5.0, max_value=5.0, value=1.0, step=0.5)

v = np.array([[v_x], [v_y]])

st.write(f"Seçilen vektör: **v = ({v_x:.1f}, {v_y:.1f})**")


# -----------------------------
# Matris girişleri
# -----------------------------
st.subheader("2️⃣ Dönüşüm Matrisini (A) Seç")

st.latex(r"A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}")

col_a, col_b = st.columns(2)
with col_a:
    a = st.slider("a", min_value=-3.0, max_value=3.0, value=1.0, step=0.5)
    c = st.slider("c", min_value=-3.0, max_value=3.0, value=0.0, step=0.5)
with col_b:
    b = st.slider("b", min_value=-3.0, max_value=3.0, value=0.0, step=0.5)
    d = st.slider("d", min_value=-3.0, max_value=3.0, value=1.0, step=0.5)

A = np.array([[a, b], [c, d]])

st.write("Seçilen matris:")
# Burada artık tek bir rf-string yerine, latex'i parça parça birleştiriyoruz
matrix_latex = (
    "A = \\begin{bmatrix} "
    + f"{a:.1f} & {b:.1f} \\\\ {c:.1f} & {d:.1f}"
    + " \\end{bmatrix}"
)
st.latex(matrix_latex)


# Bazı hazır matrisler için kısayol (rotasyon, yansıma vb.)
st.markdown("**Hazır dönüşümler:**")
preset = st.selectbox(
    "İstersen aşağıdaki hazır matrislerden birini seçebilirsin:",
    [
        "Serbest (elle ayarla)",
        "Birimsal matris (I)",
        "x-y eksenlerini yer değiştir (swap)",
        "x eksenine göre yansıma",
        "y eksenine göre yansıma",
        "x yönünde 2 kat esnetme",
        "y yönünde 2 kat esnetme",
    ],
)

if preset != "Serbest (elle ayarla)":
    if preset == "Birimsal matris (I)":
        A = np.array([[1, 0], [0, 1]])
    elif preset == "x-y eksenlerini yer değiştir (swap)":
        A = np.array([[0, 1], [1, 0]])
    elif preset == "x eksenine göre yansıma":
        A = np.array([[1, 0], [0, -1]])
    elif preset == "y eksenine göre yansıma":
        A = np.array([[-1, 0], [0, 1]])
    elif preset == "x yönünde 2 kat esnetme":
        A = np.array([[2, 0], [0, 1]])
    elif preset == "y yönünde 2 kat esnetme":
        A = np.array([[1, 0], [0, 2]])

    a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]

    st.write("Hazır dönüşüm uygulandı, A matrisi:")
    matrix_latex = (
        "A = \\begin{bmatrix} "
        + f"{a:.1f} & {b:.1f} \\\\ {c:.1f} & {d:.1f}"
        + " \\end{bmatrix}"
    )
    st.latex(matrix_latex)


# -----------------------------
# Dönüşmüş vektörü hesaplama
# -----------------------------
w = A @ v  # w = A * v
w_x, w_y = float(w[0, 0]), float(w[1, 0])

st.subheader("3️⃣ Dönüşmüş Vektör (w = A · v)")

st.write(f"Dönüşmüş vektör: **w = ({w_x:.2f}, {w_y:.2f})**")


# -----------------------------
# Görselleştirme (oklar)
# -----------------------------
st.subheader("4️⃣ Grafikte İncele")

# Eksen sınırlarını otomatik ama makul seç
max_val = max(abs(v_x), abs(v_y), abs(w_x), abs(w_y), 1.0)
axis_limit = max(3.0, max_val + 1.0)

fig, ax = plt.subplots(figsize=(6, 6))

# Orijin
ax.axhline(0, linewidth=0.8)
ax.axvline(0, linewidth=0.8)

# v vektörü (mavi)
ax.quiver(
    0,
    0,
    v_x,
    v_y,
    angles="xy",
    scale_units="xy",
    scale=1,
    width=0.01,
)
ax.text(v_x * 1.05, v_y * 1.05, "v", color="black")

# w vektörü (kırmızı)
ax.quiver(
    0,
    0,
    w_x,
    w_y,
    angles="xy",
    scale_units="xy",
    scale=1,
    width=0.01,
)
ax.text(w_x * 1.05, w_y * 1.05, "w = A·v", color="black")

ax.set_xlim(-axis_limit, axis_limit)
ax.set_ylim(-axis_limit, axis_limit)
ax.set_aspect("equal", "box")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title("Vektör Dönüşümü: v → w = A·v")
ax.grid(True, linestyle="--", linewidth=0.5, alpha=0.5)

st.pyplot(fig)


# -----------------------------
# Açıklama / Öğretmen notu
# -----------------------------
st.markdown("---")
st.info(
    "Bu görselleştirme, 2×2 bir matrisin düzlemdeki vektörlere "
    "nasıl etkide bulunduğunu sezgisel olarak görmek içindir. "
    "A matrisi, v vektörünü w vektörüne 'taşıyan' bir dönüşüm operatörü gibi düşünülebilir."
)

with st.expander("👩‍🏫 Öğretmen Kutusu – Matris Çarpımı Ne Yapar?"):
    st.write(
        """
**v = (v_x, v_y)** bir vektör ve  
**A** 2×2 bir matris olsun.

Matris çarpımı:

\\[
w = A \\, v
\\]

aslında bir **lineer dönüşüm**dür. Yani A:

- Orijini sabit tutar  
- Doğruları doğrulara taşır  
- Paralel doğrular paralel kalır

Bu lab:

- 'Matris çarpımı' konusunu kuru işlem olmaktan çıkarıp,  
- Her seçimde düzlemdeki okun nasıl değiştiğini gösteren bir deney haline getirir.
"""
    )

st.caption(
    "Bu modül, lise düzeyinde lineer cebire görsel bir giriş sağlamak için tasarlanmıştır."
)
