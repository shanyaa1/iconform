// Public page (excluded in middleware) — Google OAuth "Branding" requires a privacy policy URL.
export const metadata = { title: 'Kebijakan Privasi — PDL FORM' };

export default function PrivacyPage() {
  return (
    <main className="min-h-screen bg-slate-50 py-12 px-4">
      <article className="mx-auto max-w-2xl bg-white rounded-2xl shadow p-8 space-y-4 text-slate-700 leading-relaxed">
        <h1 className="text-2xl font-bold text-slate-900">Kebijakan Privasi PDL FORM</h1>
        <p>
          PDL FORM adalah aplikasi internal untuk membuat dan mengarsipkan dokumen administrasi
          (Surat Tugas dan Berita Acara) di lingkungan PT PLN Icon Plus Regional Jawa Barat.
          Aplikasi hanya dapat digunakan oleh akun yang dibuatkan oleh administrator.
        </p>
        <h2 className="text-lg font-semibold text-slate-900">Data yang diproses</h2>
        <ul className="list-disc pl-6 space-y-1">
          <li>Akun pengguna: username, nama, dan kata sandi yang disimpan dalam bentuk hash.</li>
          <li>Isi formulir dokumen, tanda tangan, stempel, dan logo yang diunggah pengguna.</li>
          <li>Log aktivitas (pembuatan, perubahan, dan penghapusan dokumen atau akun).</li>
        </ul>
        <h2 className="text-lg font-semibold text-slate-900">Penggunaan Google Drive</h2>
        <p>
          Aplikasi memakai akses Google Drive dan Google Sheets milik akun pengelola untuk
          menyimpan berkas PDF/DOCX hasil dokumen dan membaca daftar nomor surat. Aplikasi tidak
          membaca, mengubah, atau membagikan berkas lain di luar folder arsip yang ditentukan,
          dan tidak mengakses data Google milik pengguna lain.
        </p>
        <h2 className="text-lg font-semibold text-slate-900">Penyimpanan dan pembagian data</h2>
        <p>
          Data disimpan di server aplikasi dan di Google Drive akun pengelola. Data tidak dijual
          dan tidak dibagikan kepada pihak ketiga. Penghapusan dokumen di aplikasi juga menghapus
          berkasnya dari Google Drive.
        </p>
        <h2 className="text-lg font-semibold text-slate-900">Kontak</h2>
        <p>Pertanyaan mengenai privasi dapat disampaikan kepada administrator aplikasi.</p>
      </article>
    </main>
  );
}
