#!/usr/bin/env python3
"""
مشروع أمني للمعلومات: تشفير وفك تشفير الملفات باستخدام AES و RSA
Information Security Project: File Encryption/Decryption using AES and RSA

المؤلف: MiniMax Agent
التاريخ: 2025-12-22
"""

import os
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import secrets
import time
from datetime import datetime

class AESFileEncryption:
    """
    فئة للتشفير المتماثل باستخدام AES
    Symmetric encryption using AES
    """
    
    def __init__(self):
        self.key = None
        self.cipher = None
        
    def generate_key(self):
        """
        إنشاء مفتاح AES عشوائي
        Generate random AES key
        """
        self.key = Fernet.generate_key()
        print(f"✓ تم إنشاء مفتاح AES: {self.key[:16].hex()}...")
        return self.key
    
    def load_key(self, key_file):
        """
        تحميل مفتاح من ملف
        Load key from file
        """
        try:
            with open(key_file, 'rb') as f:
                self.key = f.read()
            print(f"✓ تم تحميل المفتاح من {key_file}")
            return True
        except FileNotFoundError:
            print(f"❌ لم يتم العثور على الملف: {key_file}")
            return False
    
    def save_key(self, key_file):
        """
        حفظ المفتاح في ملف
        Save key to file
        """
        if not self.key:
            self.generate_key()
            
        with open(key_file, 'wb') as f:
            f.write(self.key)
        print(f"✓ تم حفظ المفتاح في {key_file}")
    
    def encrypt_file(self, input_file, output_file):
        """
        تشفير الملف باستخدام AES
        Encrypt file using AES
        """
        try:
            if not self.key:
                self.generate_key()
            
            # قراءة محتوى الملف
            with open(input_file, 'rb') as f:
                file_data = f.read()
            
            # إنشاء كائن Fernet
            fernet = Fernet(self.key)
            
            # تشفير البيانات
            start_time = time.time()
            encrypted_data = fernet.encrypt(file_data)
            encryption_time = time.time() - start_time
            
            # حفظ البيانات المشفرة
            with open(output_file, 'wb') as f:
                f.write(encrypted_data)
            
            print(f"✓ تم تشفير الملف: {input_file} -> {output_file}")
            print(f"✓ حجم الملف الأصلي: {len(file_data)} بايت")
            print(f"✓ حجم الملف المشفر: {len(encrypted_data)} بايت")
            print(f"✓ وقت التشفير: {encryption_time:.4f} ثانية")
            
            return True
            
        except Exception as e:
            print(f"❌ خطأ في التشفير: {e}")
            return False
    
    def decrypt_file(self, input_file, output_file):
        """
        فك تشفير الملف باستخدام AES
        Decrypt file using AES
        """
        try:
            if not self.key:
                print("❌ لم يتم تحميل المفتاح")
                return False
            
            # قراءة البيانات المشفرة
            with open(input_file, 'rb') as f:
                encrypted_data = f.read()
            
            # إنشاء كائن Fernet
            fernet = Fernet(self.key)
            
            # فك التشفير
            start_time = time.time()
            decrypted_data = fernet.decrypt(encrypted_data)
            decryption_time = time.time() - start_time
            
            # حفظ البيانات المفكوك تشفيرها
            with open(output_file, 'wb') as f:
                f.write(decrypted_data)
            
            print(f"✓ تم فك تشفير الملف: {input_file} -> {output_file}")
            print(f"✓ وقت فك التشفير: {decryption_time:.4f} ثانية")
            
            return True
            
        except Exception as e:
            print(f"❌ خطأ في فك التشفير: {e}")
            return False

class RSAFileEncryption:
    """
    فئة للتشفير غير المتماثل باستخدام RSA
    Asymmetric encryption using RSA
    """
    
    def __init__(self):
        self.private_key = None
        self.public_key = None
        
    def generate_keypair(self, key_size=2048):
        """
        إنشاء زوج مفاتيح RSA
        Generate RSA key pair
        """
        print(f"✓ جاري إنشاء زوج مفاتيح RSA بحجم {key_size} بت...")
        
        # إنشاء المفتاح الخاص
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=key_size,
            backend=default_backend()
        )
        
        # استخراج المفتاح العام
        self.public_key = self.private_key.public_key()
        
        print(f"✓ تم إنشاء زوج المفاتيح بنجاح")
        return True
    
    def save_private_key(self, filename):
        """
        حفظ المفتاح الخاص
        Save private key
        """
        try:
            pem = self.private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption()
            )
            
            with open(filename, 'wb') as f:
                f.write(pem)
            
            print(f"✓ تم حفظ المفتاح الخاص في {filename}")
            return True
            
        except Exception as e:
            print(f"❌ خطأ في حفظ المفتاح الخاص: {e}")
            return False
    
    def save_public_key(self, filename):
        """
        حفظ المفتاح العام
        Save public key
        """
        try:
            pem = self.public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )
            
            with open(filename, 'wb') as f:
                f.write(pem)
            
            print(f"✓ تم حفظ المفتاح العام في {filename}")
            return True
            
        except Exception as e:
            print(f"❌ خطأ في حفظ المفتاح العام: {e}")
            return False
    
    def load_private_key(self, filename):
        """
        تحميل المفتاح الخاص
        Load private key
        """
        try:
            with open(filename, 'rb') as f:
                private_key_data = f.read()
            
            self.private_key = serialization.load_pem_private_key(
                private_key_data,
                password=None,
                backend=default_backend()
            )
            
            print(f"✓ تم تحميل المفتاح الخاص من {filename}")
            return True
            
        except Exception as e:
            print(f"❌ خطأ في تحميل المفتاح الخاص: {e}")
            return False
    
    def load_public_key(self, filename):
        """
        تحميل المفتاح العام
        Load public key
        """
        try:
            with open(filename, 'rb') as f:
                public_key_data = f.read()
            
            self.public_key = serialization.load_pem_public_key(
                public_key_data,
                backend=default_backend()
            )
            
            print(f"✓ تم تحميل المفتاح العام من {filename}")
            return True
            
        except Exception as e:
            print(f"❌ خطأ في تحميل المفتاح العام: {e}")
            return False
    
    def encrypt_file(self, input_file, output_file):
        """
        تشفير الملف باستخدام RSA
        Encrypt file using RSA
        """
        try:
            if not self.public_key:
                print("❌ لم يتم تحميل المفتاح العام")
                return False
            
            # قراءة محتوى الملف
            with open(input_file, 'rb') as f:
                file_data = f.read()
            
            print(f"✓ حجم الملف الأصلي: {len(file_data)} بايت")
            
            # تشفير البيانات
            start_time = time.time()
            
            # RSA له قيود على حجم البيانات، لذلك نستخدم padding
            encrypted_data = self.public_key.encrypt(
                file_data,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            
            encryption_time = time.time() - start_time
            
            # حفظ البيانات المشفرة
            with open(output_file, 'wb') as f:
                f.write(encrypted_data)
            
            print(f"✓ تم تشفير الملف: {input_file} -> {output_file}")
            print(f"✓ حجم الملف المشفر: {len(encrypted_data)} بايت")
            print(f"✓ وقت التشفير: {encryption_time:.4f} ثانية")
            
            return True
            
        except Exception as e:
            print(f"❌ خطأ في التشفير: {e}")
            return False
    
    def decrypt_file(self, input_file, output_file):
        """
        فك تشفير الملف باستخدام RSA
        Decrypt file using RSA
        """
        try:
            if not self.private_key:
                print("❌ لم يتم تحميل المفتاح الخاص")
                return False
            
            # قراءة البيانات المشفرة
            with open(input_file, 'rb') as f:
                encrypted_data = f.read()
            
            # فك التشفير
            start_time = time.time()
            decrypted_data = self.private_key.decrypt(
                encrypted_data,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            
            decryption_time = time.time() - start_time
            
            # حفظ البيانات المفكوك تشفيرها
            with open(output_file, 'wb') as f:
                f.write(decrypted_data)
            
            print(f"✓ تم فك تشفير الملف: {input_file} -> {output_file}")
            print(f"✓ وقت فك التشفير: {decryption_time:.4f} ثانية")
            
            return True
            
        except Exception as e:
            print(f"❌ خطأ في فك التشفير: {e}")
            return False

class HybridEncryption:
    """
    فئة للتشفير الهجين (AES + RSA)
    Hybrid encryption (AES + RSA)
    """
    
    def __init__(self):
        self.aes_encryption = AESFileEncryption()
        self.rsa_encryption = RSAFileEncryption()
        
    def encrypt_file(self, input_file, output_file):
        """
        تشفير الملف باستخدام التشفير الهجين
        Encrypt file using hybrid encryption
        """
        try:
            # إنشاء مفتاح AES عشوائي
            aes_key = self.aes_encryption.generate_key()
            
            # تشفير الملف بمفتاح AES
            encrypted_data = None
            with open(input_file, 'rb') as f:
                file_data = f.read()
            
            fernet = Fernet(aes_key)
            encrypted_data = fernet.encrypt(file_data)
            
            # تشفير مفتاح AES باستخدام RSA
            if not self.rsa_encryption.public_key:
                print("❌ لم يتم تحميل المفتاح العام RSA")
                return False
            
            encrypted_aes_key = self.rsa_encryption.public_key.encrypt(
                aes_key,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            
            # حفظ البيانات المشفرة ومفتاح AES المشفر
            with open(output_file, 'wb') as f:
                # حفظ طول مفتاح AES المشفر
                key_length = len(encrypted_aes_key)
                f.write(key_length.to_bytes(4, 'big'))
                # حفظ مفتاح AES المشفر
                f.write(encrypted_aes_key)
                # حفظ البيانات المشفرة
                f.write(encrypted_data)
            
            print(f"✓ تم تشفير الملف باستخدام التشفير الهجين: {input_file} -> {output_file}")
            print(f"✓ حجم الملف الأصلي: {len(file_data)} بايت")
            print(f"✓ حجم الملف المشفر: {len(encrypted_data) + len(encrypted_aes_key) + 4} بايت")
            
            return True
            
        except Exception as e:
            print(f"❌ خطأ في التشفير الهجين: {e}")
            return False
    
    def decrypt_file(self, input_file, output_file):
        """
        فك تشفير الملف باستخدام التشفير الهجين
        Decrypt file using hybrid encryption
        """
        try:
            if not self.rsa_encryption.private_key:
                print("❌ لم يتم تحميل المفتاح الخاص RSA")
                return False
            
            # قراءة البيانات المشفرة
            with open(input_file, 'rb') as f:
                # قراءة طول مفتاح AES المشفر
                key_length_bytes = f.read(4)
                key_length = int.from_bytes(key_length_bytes, 'big')
                
                # قراءة مفتاح AES المشفر
                encrypted_aes_key = f.read(key_length)
                
                # قراءة البيانات المشفرة
                encrypted_data = f.read()
            
            # فك تشفير مفتاح AES
            aes_key = self.rsa_encryption.private_key.decrypt(
                encrypted_aes_key,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            
            # فك تشفير البيانات
            fernet = Fernet(aes_key)
            decrypted_data = fernet.decrypt(encrypted_data)
            
            # حفظ البيانات المفكوك تشفيرها
            with open(output_file, 'wb') as f:
                f.write(decrypted_data)
            
            print(f"✓ تم فك تشفير الملف باستخدام التشفير الهجين: {input_file} -> {output_file}")
            
            return True
            
        except Exception as e:
            print(f"❌ خطأ في فك التشفير الهجين: {e}")
            return False

def create_test_file(filename="test_file.txt"):
    """
    إنشاء ملف اختبار
    Create test file
    """
    content = f"""
    هذا ملف اختبار لمشروع أمني للمعلومات
    Test file for information security project
    
    التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    المؤلف: MiniMax Agent
    
    هذا الملف يحتوي على معلومات حساسة:
    - اسم المستخدم: user123
    - كلمة المرور: secret_password
    - رقم البطاقة: 1234-5678-9012-3456
    
    هذا المحتوى مشفر لأغراض تعليمية فقط.
    This content is encrypted for educational purposes only.
    """
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✓ تم إنشاء ملف الاختبار: {filename}")
    return filename

def main():
    """
    الدالة الرئيسية لاختبار المشروع
    Main function for testing the project
    """
    print("=" * 60)
    print("مشروع أمني للمعلومات: تشفير وفك تشفير الملفات")
    print("Information Security Project: File Encryption/Decryption")
    print("=" * 60)
    
    # إنشاء ملف اختبار
    test_file = create_test_file()
    
    # إنشاء مجلد للمخرجات
    os.makedirs("encryption_output", exist_ok=True)
    
    print("\n" + "=" * 60)
    print("اختبار التشفير باستخدام AES")
    print("Testing AES Encryption")
    print("=" * 60)
    
    # اختبار AES
    aes_enc = AESFileEncryption()
    
    # إنشاء وحفظ مفتاح AES
    aes_key_file = "encryption_output/aes_key.key"
    aes_enc.save_key(aes_key_file)
    
    # تشفير الملف
    encrypted_aes_file = "encryption_output/encrypted_aes.bin"
    if aes_enc.encrypt_file(test_file, encrypted_aes_file):
        print("✓ نجح التشفير باستخدام AES")
        
        # فك التشفير
        decrypted_aes_file = "encryption_output/decrypted_aes.txt"
        if aes_enc.decrypt_file(encrypted_aes_file, decrypted_aes_file):
            print("✓ نجح فك التشفير باستخدام AES")
    
    print("\n" + "=" * 60)
    print("اختبار التشفير باستخدام RSA")
    print("Testing RSA Encryption")
    print("=" * 60)
    
    # اختبار RSA
    rsa_enc = RSAFileEncryption()
    
    # إنشاء زوج مفاتيح RSA
    rsa_enc.generate_keypair()
    
    # حفظ مفاتيح RSA
    private_key_file = "encryption_output/private_key.pem"
    public_key_file = "encryption_output/public_key.pem"
    rsa_enc.save_private_key(private_key_file)
    rsa_enc.save_public_key(public_key_file)
    
    # تشفير ملف صغير (RSA له قيود على الحجم)
    small_file = "encryption_output/small_test.txt"
    with open(small_file, 'w', encoding='utf-8') as f:
        f.write("Hello, this is a small test file for RSA encryption!")
    
    encrypted_rsa_file = "encryption_output/encrypted_rsa.bin"
    if rsa_enc.encrypt_file(small_file, encrypted_rsa_file):
        print("✓ نجح التشفير باستخدام RSA")
        
        # فك التشفير
        decrypted_rsa_file = "encryption_output/decrypted_rsa.txt"
        if rsa_enc.decrypt_file(encrypted_rsa_file, decrypted_rsa_file):
            print("✓ نجح فك التشفير باستخدام RSA")
    
    print("\n" + "=" * 60)
    print("اختبار التشفير الهجين (AES + RSA)")
    print("Testing Hybrid Encryption (AES + RSA)")
    print("=" * 60)
    
    # اختبار التشفير الهجين
    hybrid_enc = HybridEncryption()
    hybrid_enc.aes_encryption.key = aes_enc.key  # استخدام نفس مفتاح AES
    
    # تحميل مفاتيح RSA
    hybrid_enc.rsa_encryption.load_private_key(private_key_file)
    hybrid_enc.rsa_encryption.load_public_key(public_key_file)
    
    encrypted_hybrid_file = "encryption_output/encrypted_hybrid.bin"
    if hybrid_enc.encrypt_file(test_file, encrypted_hybrid_file):
        print("✓ نجح التشفير الهجين")
        
        # فك التشفير
        decrypted_hybrid_file = "encryption_output/decrypted_hybrid.txt"
        if hybrid_enc.decrypt_file(encrypted_hybrid_file, decrypted_hybrid_file):
            print("✓ نجح فك التشفير الهجين")
    
    print("\n" + "=" * 60)
    print("ملخص النتائج")
    print("Results Summary")
    print("=" * 60)
    
    # عرض ملخص الملفات
    output_dir = "encryption_output"
    files = os.listdir(output_dir)
    for file in sorted(files):
        file_path = os.path.join(output_dir, file)
        size = os.path.getsize(file_path)
        print(f"📄 {file}: {size} بايت")
    
    print(f"\n✅ تم إنجاز المشروع بنجاح!")
    print(f"✅ جميع الملفات محفوظة في مجلد: {output_dir}")

if __name__ == "__main__":
    main()