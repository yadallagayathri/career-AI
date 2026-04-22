<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CareerGap AI - Resume Analyzer</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gradient-to-br from-indigo-100 to-purple-100 min-h-screen font-sans text-gray-800 p-6">

    <div class="max-w-4xl mx-auto mt-10">
        <!-- Header -->
        <div class="text-center mb-10">
            <h1 class="text-5xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-purple-600 drop-shadow-sm mb-4">
                🚀 CareerGap AI
            </h1>
            <p class="text-lg text-gray-600">Upload your resume to find missing skills and address your career gaps.</p>
        </div>

        <!-- Input Box -->
        <div class="bg-white rounded-2xl shadow-xl p-8 border border-gray-100">
            <form id="ai-form" class="space-y-6">
                <div>
                    <label class="block text-sm font-bold text-gray-700 mb-2">📄 Step 1: Upload Resume (PDF)</label>
                    <input type="file" id="resume" accept="application/pdf" required class="w-full p-3 border border-gray-300 rounded-lg">
                </div>
                <div>
                    <label class="block text-sm font-bold text-gray-700 mb-2">💼 Step 2: Paste Job Description</label>
                    <textarea id="job_desc" rows="4" required class="w-full p-4 border border-gray-300 rounded-lg"></textarea>
                </div>
                <button type="submit" class="w-full bg-gradient-to-r from-blue-600 to-purple-600 text-white font-bold py-4 rounded-lg shadow-lg hover:shadow-xl transition-all text-lg">
                    ✨ Analyze Resume with AI
                </button>
            </form>
        </div>

        <!-- Loading -->
        <div id="loading" class="hidden mt-10 text-center">
            <p class="text-xl font-bold text-purple-600 animate-pulse">⏳ AI is analyzing your resume & career history...</p>
        </div>

        <!-- Results -->
        <div id="results" class="hidden mt-10 bg-white rounded-2xl shadow-xl p-8 border border-gray-100">
            <h2 class="text-3xl font-bold text-center text-green-500 mb-8 border-b pb-4">✅ Analysis Complete</h2>
            
            <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
                
                <!-- CAREER GAP ANALYSIS -->
                <div class="bg-orange-50 p-6 rounded-xl border border-orange-200 md:col-span-2 shadow-sm">
                    <h3 class="font-bold text-2xl text-orange-600 mb-3 flex items-center">⏳ Career Gap Analysis</h3>
                    <p id="gap-found" class="font-bold text-gray-800 mb-3 text-lg"></p>
                    <h4 class="font-bold text-gray-700 mb-2">How to explain and overcome it:</h4>
                    <ul id="gap-advice" class="list-disc pl-5 text-gray-700 space-y-2"></ul>
                </div>

                <!-- Missing Skills -->
                <div class="bg-red-50 p-6 rounded-xl border border-red-100">
                    <h3 class="font-bold text-xl text-red-600 mb-3">❌ Missing Skills</h3>
                    <ul id="missing-skills" class="list-disc pl-5 text-gray-700 space-y-2"></ul>
                </div>

                <!-- Suggested Projects -->
                <div class="bg-blue-50 p-6 rounded-xl border border-blue-100">
                    <h3 class="font-bold text-xl text-blue-600 mb-3">💻 Suggested Projects</h3>
                    <ul id="suggested-projects" class="list-disc pl-5 text-gray-700 space-y-2"></ul>
                </div>

                <!-- STEP-BY-STEP ROADMAP (UPDATED!) -->
                <div class="bg-purple-50 p-8 rounded-xl border border-purple-200 md:col-span-2">
                    <h3 class="font-bold text-2xl text-purple-700 mb-6 text-center">🗺️ Your Step-by-Step Learning Roadmap</h3>
                    <!-- Changed from an unstyled list to a flexible container -->
                    <div id="roadmap" class="flex flex-col items-center max-w-2xl mx-auto w-full"></div>
                </div>
            </div>
        </div>
    </div>

    <script>
        document.getElementById('ai-form').addEventListener('submit', async function(e) {
            e.preventDefault();
            document.getElementById('loading').classList.remove('hidden');
            document.getElementById('results').classList.add('hidden');

            let formData = new FormData();
            formData.append('resume', document.getElementById('resume').files[0]);
            formData.append('job_description', document.getElementById('job_desc').value);

            try {
                let response = await fetch('http://127.0.0.1:8000/analyze', { method: 'POST', body: formData });
                let data = await response.json();
                
                if(data.status === "success") {
                    let ai = data.analysis;
                    
                    // Fill Career Gap Info
                    document.getElementById('gap-found').innerText = ai.career_gap_analysis.gap_found;
                    document.getElementById('gap-advice').innerHTML = ai.career_gap_analysis.how_to_explain_it.map(item => `<li>${item}</li>`).join('');

                    // Fill other info
                    document.getElementById('missing-skills').innerHTML = ai.missing_skills.map(item => `<li>${item}</li>`).join('');
                    document.getElementById('suggested-projects').innerHTML = ai.suggested_projects.map(item => `<li>${item}</li>`).join('');
                    
                    // ==========================================
                    // NEW ROADMAP DESIGN WITH ARROWS
                    // ==========================================
                    const roadmapContainer = document.getElementById('roadmap');
                    roadmapContainer.innerHTML = ''; // Clear old data

                    ai.learning_roadmap.forEach((step, index) => {
                        // Create the step box
                        let stepHtml = `
                            <div class="bg-white w-full p-5 rounded-xl border-2 border-purple-300 shadow-md text-gray-800 font-medium transform hover:scale-105 transition duration-300">
                                <span class="bg-purple-600 text-white px-3 py-1 rounded-full text-sm font-bold mr-3 shadow">Step ${index + 1}</span>
                                ${step}
                            </div>
                        `;

                        // If it is NOT the last step, add a downward arrow below it
                        if (index < ai.learning_roadmap.length - 1) {
                            stepHtml += `
                                <div class="flex justify-center my-3 text-purple-500">
                                    <svg xmlns="http://www.w3.org/2000/svg" class="h-10 w-10 animate-bounce" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M19 14l-7 7m0 0l-7-7m7 7V3" />
                                    </svg>
                                </div>
                            `;
                        }
                        
                        // Add it to the page
                        roadmapContainer.innerHTML += stepHtml;
                    });
                    
                    document.getElementById('loading').classList.add('hidden');
                    document.getElementById('results').classList.remove('hidden');
                } else {
                    alert("AI Error: " + data.message);
                    document.getElementById('loading').classList.add('hidden');
                }
            } catch (error) {
                alert("Connection Error! Server not running.");
                document.getElementById('loading').classList.add('hidden');
            }
        });
    </script>
</body>
</html>