# 🔐 Secret Notes

**Secret Notes**, Python ve Tkinter kullanılarak geliştirilmiş basit bir not şifreleme uygulamasıdır. Notlarınızı Fernet simetrik şifreleme yöntemiyle şifreleyebilir ve daha sonra aynı anahtarı kullanarak tekrar çözebilirsiniz.

## ✨ Özellikler

- Notları Fernet ile şifreleme.
- Şifrelenmiş notları `secret_notes.txt` dosyasına kaydetme.
- Şifrelenmiş notları tekrar çözme.
- Hatalı anahtar ve bozuk şifreli metin kontrolü.
- Basit ve kullanıcı dostu Tkinter arayüzü.

## 🛠️ Gereksinimler

- Python 3
- Tkinter
- Cryptography

Cryptography kütüphanesini yüklemek için:

```bash
pip install cryptography
```

## 🚀 Kullanım

Programı başlatmak için:

```bash
python secret_notes.py
```

### Not şifreleme

1. Notunuz için bir başlık girin.
2. Şifrelemek istediğiniz metni yazın.
3. Geçerli bir Fernet anahtarı girin.
4. **Save & Encrypt** butonuna basın.

Şifrelenmiş notunuz `secret_notes.txt` dosyasına kaydedilir.

### Not şifresini çözme

1. Şifrelenmiş metni metin alanına yapıştırın.
2. Şifreleme sırasında kullandığınız aynı Fernet anahtarını girin.
3. **Decrypt** butonuna basın.

Orijinal metniniz tekrar görüntülenir.

## 🔑 Fernet Anahtarı Oluşturma

Yeni bir Fernet anahtarı oluşturmak için:

```python
from cryptography.fernet import Fernet

key = Fernet.generate_key()
print(key.decode())
```

**Önemli:** Fernet anahtarınızı güvenli bir yerde saklayın. Anahtarınızı kaybederseniz şifrelenmiş notlarınızı geri çözemezsiniz.

## 📚 Kullanılan Teknolojiler

- Python
- Tkinter
- Cryptography
- Fernet Symmetric Encryption

## 👨‍💻 Project

**Project Name:** Secret Notes  
**Language:** Python  
**Purpose:** Learning Python GUI development and symmetric encryption.

---

*Developed as a Python learning project.*
