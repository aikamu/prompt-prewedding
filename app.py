<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Prewedding Prompt Generator</title>
    <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
    <style>
        body { background-color: #0f172a; color: #f8fafc; }
    </style>
</head>
<body class="p-6 max-w-4xl mx-auto">

    <header class="text-center my-8">
        <h1 class="text-3xl font-extrabold text-indigo-400 mb-2">📸 AI Prewedding Prompt Generator</h1>
        <p class="text-slate-400">Hasilkan prompt Midjourney / Stable Diffusion yang akurat, detail, dan konsisten.</p>
    </header>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6 bg-slate-900 p-6 rounded-2xl border border-slate-800 shadow-xl">
        
        <!-- INPUT FORM -->
        <div class="space-y-4">
            <h2 class="text-xl font-bold text-slate-200 border-b border-slate-800 pb-2">Konfigurasi Prompt</h2>
            
            <!-- Gaya / Tema -->
            <div>
                <label class="block text-sm font-medium text-slate-400 mb-1">Gaya / Tema Pernikahan</label>
                <select id="theme" class="w-full bg-slate-800 border border-slate-700 rounded-lg p-2.5 text-white focus:ring-2 focus:ring-indigo-500">
                    <option value="Traditional Indonesian Wedding Attire">Tradisional / Adat Indonesia</option>
                    <option value="Modern Elegant Cinematic">Modern Elegan & Sinematik</option>
                    <option value="Casual Aesthetic Outdoor">Kasual / Estetik Outdoor</option>
                    <option value="Minimalist Studio Portrait">Minimalis Studio Portrait</option>
                </select>
            </div>

            <!-- Detail Pakaian Adat / Kostum -->
            <div>
                <label class="block text-sm font-medium text-slate-400 mb-1">Detail Pakaian & Atribut (Spesifik)</label>
                <input type="text" id="attire" placeholder="Contoh: Sundanese Siger, kebaya putih brokat, kain batik samping" 
                    class="w-full bg-slate-800 border border-slate-700 rounded-lg p-2.5 text-white placeholder-slate-500 focus:ring-2 focus:ring-indigo-500">
            </div>

            <!-- Pose & Ekspresi -->
            <div>
                <label class="block text-sm font-medium text-slate-400 mb-1">Pose & Hubungan Subjek</label>
                <select id="pose" class="w-full bg-slate-800 border border-slate-700 rounded-lg p-2.5 text-white focus:ring-2 focus:ring-indigo-500">
                    <option value="standing close together, holding hands, looking at the camera with a gentle and warm smile">Berdiri Berdekatan, Gandengan Tangan, Senyum Lembut</option>
                    <option value="candid moment, groom looking at the bride lovingly, bride smiling shyly, intimate gaze">Kandid, Saling Tatap Penuh Kasih Sayang</option>
                    <option value="traditional respectful pose, standing elegantly, side-by-side, professional posture">Pose Formal/Tradisional Tegak & Anggun</option>
                    <option value="walking together side by side, laughing naturally, dynamic motion">Berjalan Bersama, Tertawa Alami (Dinamis)</option>
                </select>
            </div>

            <!-- Latar Belakang / Lokasi -->
            <div>
                <label class="block text-sm font-medium text-slate-400 mb-1">Latar Belakang / Lokasi</label>
                <input type="text" id="background" placeholder="Contoh: Luxury indoor studio, misty pine forest, atau ancient temple" 
                    class="w-full bg-slate-800 border border-slate-700 rounded-lg p-2.5 text-white placeholder-slate-500 focus:ring-2 focus:ring-indigo-500">
            </div>

            <!-- Aspek Rasio -->
            <div>
                <label class="block text-sm font-medium text-slate-400 mb-1">Aspect Ratio (Midjourney)</label>
                <select id="ratio" class="w-full bg-slate-800 border border-slate-700 rounded-lg p-2.5 text-white focus:ring-2 focus:ring-indigo-500">
                    <option value="--ar 3:4">3:4 (Portrait - Bagus untuk HP/Sosmed)</option>
                    <option value="--ar 4:3">4:3 (Landscape Standar)</option>
                    <option value="--ar 16:9">16:9 (Cinematic Widescreen)</option>
                    <option value="--ar 1:1">1:1 (Square / Kotak)</option>
                </select>
            </div>

            <button onclick="generatePrompt()" class="w-full bg-indigo-600 hover:bg-indigo-500 text-white font-bold py-3 px-4 rounded-lg transition duration-200 shadow-lg shadow-indigo-600/30">
                ✨ Hasilkan Prompt Akurat
            </button>
        </div>

        <!-- OUTPUT GENERATOR -->
        <div class="flex flex-col justify-between space-y-4">
            <div>
                <h2 class="text-xl font-bold text-slate-200 border-b border-slate-800 pb-2">Hasil Prompt (English)</h2>
                <p class="text-xs text-amber-400 mt-2">💡 AI bekerja maksimal dengan instruksi bahasa Inggris untuk detail budaya yang akurat.</p>
                
                <textarea id="outputPrompt" readonly rows="10" 
                    class="w-full mt-4 bg-slate-950 border border-slate-800 rounded-xl p-4 text-indigo-300 font-mono text-sm focus:outline-none resize-none"
                    placeholder="Prompt Anda akan muncul di sini..."></textarea>
            </div>

            <button onclick="copyPrompt()" class="w-full bg-slate-800 hover:bg-slate-700 text-slate-200 font-medium py-2.5 px-4 rounded-lg border border-slate-700 transition duration-150">
                📋 Salin Prompt
            </button>
        </div>

    </div>

    <footer class="text-center text-xs text-slate-600 mt-12">
        <p>Dibuat untuk Kreator & Fotografer AI • Silakan Fork di GitHub</p>
    </footer>

    <!-- JAVASCRIPT LOGIC -->
    <script>
        function generatePrompt() {
            const theme = document.getElementById('theme').value;
            const attire = document.getElementById('attire').value || "elegant tailored wedding clothes";
            const pose = document.getElementById('pose').value;
            const background = document.getElementById('background').value || "minimalist warm studio background";
            const ratio = document.getElementById('ratio').value;

            // Engine core untuk keakuratan identitas foto prewedding
            const coreQuality = "Photorealistic prewedding photography of an Indonesian couple (one groom, one bride), authentic facial features, true identity preservation, 8k resolution, captured with Hasselblad professional camera, 85mm portrait lens, shallow depth of field, soft cinematic lighting, impeccable details on fabric textures, hyper-detailed, corporate portrait style clean execution";
            
            // Penggabungan string prompt otomatis
            const finalPrompt = `${coreQuality}, ${theme}, wearing ${attire}, ${pose}, setting in ${background}, hyperrealistic skin texture, symmetrical faces, professional color grading ${ratio} --v 6.0 --style raw`;

            document.getElementById('outputPrompt').value = finalPrompt;
        }

        function copyPrompt() {
            const copyText = document.getElementById("outputPrompt");
            if (!copyText.value) return alert("Hasilkan prompt terlebih dahulu!");
            
            copyText.select();
            copyText.setSelectionRange(0, 99999);
            navigator.clipboard.writeText(copyText.value);
            
            alert("Prompt berhasil disalin ke clipboard!");
        }
    </script>
</body>
</html>
