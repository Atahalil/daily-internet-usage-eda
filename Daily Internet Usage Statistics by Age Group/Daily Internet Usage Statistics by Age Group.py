import pandas as pd
import matplotlib.pyplot as plt   
import seaborn as sns   
import numpy as np  

#Veri setinin yüklenmesi
df = pd.read_csv("C:\\Veri\\daily_internet_usage_by_age_group.csv")

#Veri yapısının incelenmesi
print(df.info())
print(df.columns)
print(df.shape)
print(df.index)
print(df.describe(include="object"))
print(df.describe)
print(df.nunique())
print(df.sample(5))

# Eksik veri kontrolü
print(df.head(10))
print(df.isnull().values.any())
print(df.isnull().sum())
print(df.isnull().mean() * 100)

# Veri görselleştirme ile eksik verilerin incelenmesi
sns.heatmap(df.isnull() , cbar=False )
plt.title("Eksik Veri Isı Haritası")
plt.show()

# Veri setinde eksik değerler sütun bazında incelenmiştir.
# Eksik değer oranlarının düşük seviyede olduğu görülmüştür.
# Bu nedenle eksik gözlemler analizden çıkarılmadan,
# istatistiksel doldurma (mean/median) yöntemleri tercih edilebilir.



# Aykırı değerler analizi
Q1 = df["total_screen_time"].quantile(0.25)
Q3 = df["total_screen_time"].quantile(0.75)
IQR = Q3 - Q1
alt_sinir = Q1 - 1.5 * IQR
ust_sinir = Q3 + 1.5 * IQR
print(f"Alt Sınır: {alt_sinir}, Üst Sınır: {ust_sinir}")
aykiri_veriler = df[(df["total_screen_time"] < alt_sinir) | (df["total_screen_time"] > ust_sinir)]
print(f"Aykırı Veri Sayısı: {aykiri_veriler.shape[0]}")
sns.boxplot(x=df["total_screen_time"])
oran = aykiri_veriler.shape[0] / df.shape[0] * 100
print(f"Aykırı Veri Oranı: %{oran:.2f}")

# total_screen_time değişkeni IQR yöntemi ile incelenmiştir.
# Alt ve üst sınırların dışında kalan gözlemler aykırı değer olarak tespit edilmiştir.
# Aykırı değerlerin oranı veri setinin küçük bir kısmını oluşturmaktadır.
# Bu durum, bazı yaş gruplarında aşırı ekran kullanımının mevcut olabileceğini göstermektedir.
# Modelleme aşamasında bu değerler baskılanabilir (winsorization) 
# veya log dönüşümü uygulanarak dağılım dengelenebilir.


# Yaş gruplarına göre günlük sosyal medya kullanım sürelerini araştırma
yas_gruplari = df['age_group'].unique()
for yas_grubu in yas_gruplari:
    grup_verisi = df[df['age_group'] == yas_grubu]
    ortalama_kullanim = grup_verisi['social_media_hours'].mean()
    print(f"{yas_grubu} yaş grubunun ortalama günlük sosyal medya kullanım süresi: {ortalama_kullanim:.2f} saat")   
sns.barplot(x='age_group', y='social_media_hours', data=df , ci=None , palette="viridis", estimator=np.mean)
plt.title("Yaş Gruplarına Göre Günlük Sosyal Medya Kullanım Süreleri")
plt.xlabel("Yaş Grubu")   
plt.ylabel("Günlük Sosyal Medya Kullanım Süresi (saat)")
plt.show()


# Yaş gruplarına göre günlük internet kullanım sürelerini araştırma
yas_gruplari = df['age_group'].unique()
for yas_grubu in yas_gruplari:
    grup_verisi = df[df['age_group'] == yas_grubu]
    ortalama_kullanim = grup_verisi['work_or_study_hours'].mean()
    print(f"{yas_grubu} yaş grubunun ortalama günlük iş/öğrenim kullanım süresi: {ortalama_kullanim:.2f} saat")   
sns.barplot(x='age_group', y='work_or_study_hours', data=df , ci=None , palette="viridis", estimator=np.mean)
plt.title("Yaş Gruplarına Göre Günlük İş/Öğrenim Kullanım Süreleri")
plt.xlabel("Yaş Grubu")   
plt.ylabel("Günlük İş/Öğrenim Kullanım Süresi (saat)")
plt.ylim(1, 4.25)
plt.show()

# Yaş gruplarına göre günlük eğlence amaçlı internet kullanım sürelerini araştırma
yas_gruplari = df['age_group'].unique()
for yas_grubu in yas_gruplari:
    grup_verisi = df[df['age_group'] == yas_grubu]
    ortalama_kullanim = grup_verisi['entertainment_hours'].mean()
    print(f"{yas_grubu} yaş grubunun ortalama günlük eğlence amaçlı internet kullanım süresi: {ortalama_kullanim:.2f} saat")   
sns.barplot(x='age_group', y='entertainment_hours', data=df , ci=None , palette="viridis", estimator=np.mean)
plt.title("Yaş Gruplarına Göre Günlük Eğlence Amaçlı İnternet Kullanım Süreleri")
plt.xlabel("Yaş Grubu")   
plt.ylabel("Günlük Eğlence Amaçlı İnternet Kullanım Süresi (saat)")
plt.ylim(1, 2.25)
plt.show()

# Yaş gruplarına göre toplam ekran sürelerini araştırma
yas_gruplari = df['age_group'].unique()
for yas_grubu in yas_gruplari:
    grup_verisi = df[df['age_group'] == yas_grubu]
    ortalama_kullanim = grup_verisi['total_screen_time'].mean()
    print(f"{yas_grubu} yaş grubunun ortalama günlük toplam ekran süresi: {ortalama_kullanim:.2f} saat")   
sns.barplot(x='age_group', y='total_screen_time', data=df , ci=None , palette="viridis", estimator=np.mean)
plt.title("Yaş Gruplarına Göre Günlük Toplam Ekran Süresi")
plt.xlabel("Yaş Grubu")   
plt.ylabel("Günlük Toplam Ekran Süresi (saat)")
plt.show()

# Yaş gruplarına göre toplam ekran süresi sürelerinin dağılımını inceleme
plt.figure(figsize=(12, 6))
sns.boxplot(x='age_group', y='total_screen_time', data=df, palette="viridis")
plt.title("Yaş Gruplarına Göre Günlük Toplam Ekran Süresi Dağılımı")
plt.xlabel("Yaş Grubu")
plt.ylabel("Günlük Toplam Ekran Süresi (saat)")
plt.show()

# total_screen_time değişkeninin dağılımı incelendiğinde
# sağa çarpık (right-skewed) bir yapı gözlemlenmektedir.
# Bu durum, çoğu kullanıcının orta düzey ekran süresine sahip olduğunu,
# ancak az sayıda kullanıcının oldukça yüksek ekran süresine ulaştığını göstermektedir.

#Kullanılan birincil cihaz türlerine göre filtreleme
print(df[df["primary_device"] == "Tablet"].value_counts().sum())
print(df[df["primary_device"] == "Laptop"].value_counts().sum())
print(df[df["primary_device"] == "Mobile"].value_counts().sum()) 

#Birincil cihaz türlerini yaş gruplarına göre inceleme
sns.countplot(x='age_group', hue='primary_device', data=df, palette="viridis")
plt.title("Yaş Gruplarına Göre Birincil Cihaz Türleri")
plt.xlabel("Yaş Grubu")
plt.ylabel("Kullanıcı Sayısı")
plt.show()

#Birincil cihaz türlerine göre kullanılan internet türünün incelenmesi
sns.countplot(x='primary_device', hue='internet_type', data=df, palette="viridis")
plt.title("Birincil Cihaz Türlerine Göre İnternet Türü Dağılımı")
plt.xlabel("Birincil Cihaz Türü")
plt.ylabel("Kullanıcı Sayısı")
plt.show()

#kullanılan internet türlerinin yaş gruplarına göre incelenmesi
sns.countplot(x='age_group', hue='internet_type', data=df, palette="viridis")
plt.title("Yaş Gruplarına Göre İnternet Türü Dağılımı")
plt.xlabel("Yaş Grubu")
plt.ylabel("Kullanıcı Sayısı")
plt.show()


# Yaş gruplarına göre toplam ekran süresi incelendiğinde,
# genç yaş gruplarının ekran süresinin daha yüksek olduğu görülmektedir.
# Bu durum, sosyal medya ve dijital içerik kullanımının yaşla azaldığını düşündürmektedir.


# Kolerasyon matrisi
korelasyon_matrisi = df[["total_screen_time", "social_media_hours", "work_or_study_hours", "entertainment_hours"]].corr()
print("Korelasyon Matrisi:")
print(korelasyon_matrisi)
sns.heatmap(korelasyon_matrisi, annot=True, cmap="viridis")
plt.title("Korelasyon Matrisi Isı Haritası")
plt.show()

# total_screen_time ile social_media_hours arasında pozitif yönlü bir korelasyon bulunmaktadır.
# Bu, toplam ekran süresinin artmasında sosyal medya kullanımının önemli bir rol oynadığını göstermektedir.
# Ancak korelasyon nedensellik anlamına gelmemektedir.


#Veri kalitesinin kontrolü
print(df.duplicated().sum())
kontrol=(df[df["total_screen_time"] < 0],
         df[df["social_media_hours"] < 0],
         df[df["work_or_study_hours"] < 0],
         df[df["entertainment_hours"] < 0])
print(kontrol)





"""
📊 Daily Internet Usage Statistics by Age Group – EDA

Bu Python betiği, farklı yaş gruplarının günlük internet kullanım alışkanmalarını incelemek amacıyla
Keşifsel Veri Analizi (Exploratory Data Analysis – EDA) sürecini baştan sona uygular.

AMAÇ:
- Veri setini tanımak ve veri kalitesini değerlendirmek
- Eksik veri ve aykırı değerleri tespit etmek
- Dağılım yapılarını ve değişkenler arası ilişkileri incelemek
- Modelleme öncesi doğru ön işleme kararlarını desteklemek

VERİ SETİ DEĞİŞKENLERİ:
- age_group: Yaş grubu
- total_screen_time: Günlük toplam ekran süresi (saat)
- social_media_hours: Günlük sosyal medya kullanım süresi (saat)
- work_or_study_hours: Günlük iş/öğrenim amaçlı kullanım süresi (saat)
- entertainment_hours: Günlük eğlence amaçlı kullanım süresi (saat)
- primary_device: Birincil kullanılan cihaz türü
- internet_type: İnternet bağlantı türü
"""

# ================================
# 1️⃣ KÜTÜPHANELER
# ================================
#import pandas as pd
#import numpy as np
#import matplotlib.pyplot as plt
#import seaborn as sns


# ================================
# 2️⃣ VERİ SETİNİN YÜKLENMESİ
# ================================
#df = pd.read_csv("daily_internet_usage_by_age_group.csv")


# ================================
# 3️⃣ VERİ YAPISININ İNCELENMESİ
# ================================
# Veri setinin genel yapısı, boyutu ve değişken türleri incelenir
#print(df.info())
#print(df.shape)
#print(df.columns)
#print(df.nunique())
#print(df.sample(5))


# ================================
# 4️⃣ EKSİK VERİ ANALİZİ
# ================================
# Eksik değerler sütun bazında ve oran olarak kontrol edilir
#print(df.isnull().sum())
#print(df.isnull().mean() * 100)

# Eksik verilerin görselleştirilmesi
#sns.heatmap(df.isnull(), cbar=False)
#plt.title("Eksik Veri Isı Haritası")
#plt.show()

# YORUM:
# Eksik veri oranları düşük seviyededir.
# Gerekli olması durumunda mean/median ile doldurma tercih edilebilir.


# ================================
# 5️⃣ AYKIRI DEĞER ANALİZİ (IQR)
# ================================
#Q1 = df["total_screen_time"].quantile(0.25)
#Q3 = df["total_screen_time"].quantile(0.75)
#IQR = Q3 - Q1

#alt_sinir = Q1 - 1.5 * IQR
#ust_sinir = Q3 + 1.5 * IQR

#aykiri_veriler = df[(df["total_screen_time"] < alt_sinir) | (df["total_screen_time"] > ust_sinir)]
#oran = aykiri_veriler.shape[0] / df.shape[0] * 100

#print(f"Alt Sınır: {alt_sinir:.2f}, Üst Sınır: {ust_sinir:.2f}")
#print(f"Aykırı Veri Sayısı: {aykiri_veriler.shape[0]}")
#print(f"Aykırı Veri Oranı: %{oran:.2f}")

#sns.boxplot(x=df["total_screen_time"])
#plt.title("Total Screen Time - Boxplot")
#plt.show()

# YORUM:
# Aykırı değer oranı düşüktür.
# Modelleme öncesinde winsorization veya log dönüşümü uygulanabilir.


# ================================
# 6️⃣ TEK DEĞİŞKENLİ ANALİZ
# ================================
# Toplam ekran süresinin dağılımı
#sns.histplot(df["total_screen_time"], kde=True)
#plt.title("Toplam Ekran Süresi Dağılımı")
#plt.show()

# YORUM:
# Dağılım sağa çarpıktır; az sayıda kullanıcı çok yüksek ekran süresine sahiptir.


# ================================
# 7️⃣ İKİ DEĞİŞKENLİ ANALİZ
# ================================
# Yaş gruplarına göre toplam ekran süresi
#sns.boxplot(x="age_group", y="total_screen_time", data=df)
#plt.title("Yaş Gruplarına Göre Toplam Ekran Süresi")
#plt.show()

# YORUM:
# Genç yaş gruplarında toplam ekran süresi daha yüksektir.


# ================================
# 8️⃣ KORELASYON ANALİZİ
# ================================
#corr = df[[
#    "total_screen_time",
#    "social_media_hours",
#    "work_or_study_hours",
#    "entertainment_hours"
#]].corr()

#sns.heatmap(corr, annot=True, cmap="viridis")
#plt.title("Korelasyon Matrisi")
#plt.show()

# YORUM:
# total_screen_time ile social_media_hours arasında pozitif yönlü ilişki vardır.
# Korelasyon nedensellik anlamına gelmez.


# ================================
# 9️⃣ VERİ KALİTESİ KONTROLLERİ
# ================================
#print("Tekrarlı gözlem sayısı:", df.duplicated().sum())

# Negatif değer kontrolleri
#print(df[df["total_screen_time"] < 0])
#print(df[df["social_media_hours"] < 0])
#print(df[df["work_or_study_hours"] < 0])
#print(df[df["entertainment_hours"] < 0])


# YORUM:
# Veri setinde tekrarlı gözlem bulunmamaktadır.
# Negatif değer bulunmamaktadır, bu da veri kalitesinin iyi olduğunu göstermektedir.

# ================================
# 🔟 EDA GENEL SONUÇ
# ================================
# - Yaş gruplarına göre internet kullanım alışkanmaları farklılaşmaktadır.
# - Sosyal medya kullanımı toplam ekran süresini güçlü şekilde etkilemektedir.
# - Veri seti modelleme ve ileri analizler için uygundur.