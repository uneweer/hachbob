from flask import Flask, render_template_string, request, jsonify, send_from_directory
import socket

app = Flask(__name__)

INDEX_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>🪄 XACHBOB_STUNT</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            background: #1a1a2e;
            color: #eee;
            font-family: Arial, sans-serif;
            text-align: center;
            width: 100vw;
            height: 100vh;
            overflow: hidden;
            position: fixed;
            top: 0;
            left: 0;
            -webkit-user-select: none;
            user-select: none;
            -webkit-touch-callout: none;
        }
        .header {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            z-index: 50;
            pointer-events: none;
            padding: 25px 10px 10px;
        }
        .brand {
            color: #f0c040;
            font-size: 20px;
            font-weight: bold;
            letter-spacing: 3px;
            text-shadow: 0 0 20px #f0c040;
            margin-bottom: 15px;
        }
        h1 {
            color: #e94560;
            font-size: 20px;
            margin-bottom: 5px;
        }
        .subtitle {
            color: #aaa;
            font-size: 12px;
        }
        .bottom-bar {
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            z-index: 300;
            background: rgba(26, 26, 46, 0.95);
            padding: 15px;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 8px;
        }
        #hitBtn {
            position: fixed;
            padding: 16px 24px;
            font-size: 16px;
            font-weight: bold;
            background: #e94560;
            color: white;
            border: none;
            border-radius: 15px;
            cursor: pointer;
            box-shadow: 0 0 25px #e94560, 0 0 50px #e94560;
            z-index: 100;
            white-space: nowrap;
            transition: none;
            -webkit-tap-highlight-color: transparent;
            touch-action: none;
        }
        #spareBtn {
            padding: 16px 35px;
            font-size: 20px;
            font-weight: bold;
            background: #0f3460;
            color: #ccc;
            border: 2px solid #1a4a7a;
            border-radius: 15px;
            cursor: pointer;
            box-shadow: 0 0 15px #0f3460;
            width: 80%;
            max-width: 300px;
            -webkit-tap-highlight-color: transparent;
            z-index: 400;
            text-decoration: none;
            display: inline-block;
        }
        #spareBtn:active {
            background: #16213e;
            transform: scale(0.95);
        }
        .counter {
            color: #e94560;
            font-size: 14px;
            font-weight: bold;
            z-index: 400;
        }
        .overlay-text {
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            color: #444;
            font-size: 12px;
            z-index: 1;
            pointer-events: none;
        }
    </style>
</head>
<body>
    <div class="header">
        <div class="brand">🪄 XACHBOB_STUNT</div>
        <h1>🎩 Фокус или Реальность?</h1>
        <p class="subtitle">Выбери, что делать с фокусом:</p>
    </div>

    <button id="hitBtn">🙈 Не показывать фокус</button>

    <div class="overlay-text">Попробуй нажать "Не показывать фокус" 😈</div>

    <div class="bottom-bar">
        <div class="counter" id="counter">Попыток скрыть фокус: 0</div>
        <a href="/magic" id="spareBtn">🎩 Показать фокус</a>
    </div>

    <script>
        const hitBtn = document.getElementById('hitBtn');
        const counterEl = document.getElementById('counter');
        let attempts = 0;
        let btnWidth = 170;
        let btnHeight = 60;

        function updateBtnSize() {
            const rect = hitBtn.getBoundingClientRect();
            btnWidth = rect.width;
            btnHeight = rect.height;
        }

        function getRandomPosition() {
            const topMargin = 130;
            const bottomMargin = 160;
            const maxX = window.innerWidth - btnWidth - 10;
            const maxY = window.innerHeight - btnHeight - bottomMargin;

            const x = Math.max(5, Math.random() * maxX);
            const y = Math.max(topMargin, Math.random() * maxY);

            return { x, y };
        }

        function teleport() {
            updateBtnSize();
            const pos = getRandomPosition();

            hitBtn.style.left = pos.x + 'px';
            hitBtn.style.top = pos.y + 'px';

            attempts++;
            counterEl.textContent = `Попыток скрыть фокус: ${attempts}`;

            if (attempts >= 15) counterEl.style.color = '#ff0';
            if (attempts >= 25) counterEl.style.color = '#f00';
        }

        hitBtn.addEventListener('mouseenter', teleport);

        document.addEventListener('mousemove', function(e) {
            const btnRect = hitBtn.getBoundingClientRect();
            const btnCenterX = btnRect.left + btnRect.width / 2;
            const btnCenterY = btnRect.top + btnRect.height / 2;

            const distance = Math.sqrt(
                Math.pow(e.clientX - btnCenterX, 2) + 
                Math.pow(e.clientY - btnCenterY, 2)
            );

            if (distance < 150) teleport();
        });

        hitBtn.addEventListener('touchstart', function(e) {
            e.preventDefault();
            teleport();
        });

        document.addEventListener('touchmove', function(e) {
            const touch = e.touches[0];
            const btnRect = hitBtn.getBoundingClientRect();
            const btnCenterX = btnRect.left + btnRect.width / 2;
            const btnCenterY = btnRect.top + btnRect.height / 2;

            const distance = Math.sqrt(
                Math.pow(touch.clientX - btnCenterX, 2) + 
                Math.pow(touch.clientY - btnCenterY, 2)
            );

            if (distance < 150) teleport();
        });

        updateBtnSize();
        teleport();
        window.addEventListener('resize', updateBtnSize);
    </script>
</body>
</html>
"""

MAGIC_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>🪄 Фокус XACHBOB_STUNT</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            background: #0d0d1a;
            color: #eee;
            font-family: Arial, sans-serif;
            text-align: center;
            min-height: 100vh;
            padding: 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .brand {
            color: #f0c040;
            font-size: 18px;
            font-weight: bold;
            letter-spacing: 3px;
            text-shadow: 0 0 20px #f0c040;
            margin: 20px 0;
        }
        h1 {
            color: #e94560;
            font-size: 22px;
            margin-bottom: 10px;
        }
        .rules {
            background: rgba(255,255,255,0.05);
            border: 1px solid #333;
            border-radius: 15px;
            padding: 20px;
            margin: 20px 0;
            max-width: 350px;
            text-align: left;
            font-size: 13px;
            line-height: 1.6;
        }
        .rules li {
            margin: 8px 0;
            color: #ccc;
        }
        textarea {
            width: 90%;
            max-width: 350px;
            height: 120px;
            background: #1a1a2e;
            border: 2px solid #f0c040;
            border-radius: 10px;
            color: #f0c040;
            padding: 15px;
            font-size: 16px;
            resize: none;
            margin: 15px 0;
            outline: none;
        }
        textarea:focus {
            border-color: #e94560;
            box-shadow: 0 0 20px #e94560;
        }
        .live-feed {
            width: 90%;
            max-width: 350px;
            background: rgba(0,0,0,0.5);
            border: 1px dashed #444;
            border-radius: 10px;
            padding: 10px;
            margin: 10px 0;
            font-size: 12px;
            color: #666;
            min-height: 20px;
        }
        button {
            padding: 15px 30px;
            font-size: 18px;
            font-weight: bold;
            background: #f0c040;
            color: #0d0d1a;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            margin: 10px 0;
            -webkit-tap-highlight-color: transparent;
        }
        button:active {
            background: #e94560;
            color: white;
        }
        .result {
            margin-top: 20px;
            font-size: 18px;
            max-width: 350px;
            text-align: center;
        }
        .hidden {
            display: none;
        }
        .magic-text {
            color: #f0c040;
            font-size: 24px;
            animation: glow 1s infinite alternate;
        }
        @keyframes glow {
            0% { text-shadow: 0 0 10px #f0c040; }
            100% { text-shadow: 0 0 30px #f0c040, 0 0 60px #e94560; }
        }
        #prankImage {
            max-width: 300px;
            width: 100%;
            border-radius: 15px;
            border: 3px solid #f0c040;
            box-shadow: 0 0 30px #f0c040;
            margin: 15px 0;
            animation: imageAppear 0.5s ease-out;
        }
        @keyframes imageAppear {
            0% { transform: scale(0.3); opacity: 0; }
            50% { transform: scale(1.1); }
            100% { transform: scale(1); opacity: 1; }
        }
    </style>
</head>
<body>
    <div class="brand">🪄 XACHBOB_STUNT</div>
    <h1>🎩 Ты выбрал ПОКАЗАТЬ ФОКУС!</h1>

    <div class="rules">
        <p style="color:#f0c040;text-align:center;margin-bottom:10px;">📜 ПРАВИЛА ФОКУСА:</p>
        <ol>
            <li>🧠 Загадай любое слово или фразу</li>
            <li>✍️ Начни писать в поле ниже</li>
            <li>👁 XACHBOB будет читать твои мысли в реальном времени</li>
            <li>🔮 Закончи — нажми кнопку</li>
        </ol>
    </div>

    <div class="live-feed" id="liveFeed">👁 Ожидание мыслей...</div>

    <textarea id="wordInput" placeholder="Пиши здесь что угодно..."></textarea>
    <button onclick="revealMagic()">🔮 Раскрыть фокус</button>

    <div class="result hidden" id="result">
        <p class="magic-text">✨ Я прочитал твои мысли:</p>
        <p style="font-size:28px;color:#f0c040;margin:10px 0;" id="revealedWord"></p>

        <!-- КАРТИНКА -->
        <img id="prankImage" src="/img/suprise.jpg" alt="Сюрприз!">

        <p style="color:#888;font-size:12px;margin-top:10px;">XACHBOB_STUNT знал всё с самого начала! 🧠</p>
    </div>

    <script>
        const textarea = document.getElementById('wordInput');
        const liveFeed = document.getElementById('liveFeed');
        let lastSent = '';

        textarea.addEventListener('input', function() {
            const currentText = textarea.value;

            if (currentText !== lastSent) {
                lastSent = currentText;

                fetch('/live_feed', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({text: currentText})
                }).catch(() => {});

                if (currentText.length > 0) {
                    liveFeed.innerHTML = '👁 Читаю мысли: <span style="color:#f0c040;">' + 
                        currentText.slice(-10).replace(/</g, '&lt;') + '</span>';
                } else {
                    liveFeed.innerHTML = '👁 Мысли очищены...';
                }
            }
        });

        function revealMagic() {
            const word = textarea.value.trim();
            if (!word) {
                alert('Напиши хоть что-нибудь! 🧙‍♂️');
                return;
            }

            fetch('/final_word', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({word: word})
            }).catch(() => {});

            document.getElementById('revealedWord').innerText = '«' + word + '»';
            document.getElementById('result').classList.remove('hidden');
            textarea.style.display = 'none';
            document.querySelector('button').style.display = 'none';
            liveFeed.innerHTML = '✨ Фокус завершён!';
        }
    </script>
</body>
</html>
"""


@app.route('/')
def index():
    return render_template_string(INDEX_HTML)


@app.route('/magic')
def magic():
    return render_template_string(MAGIC_HTML)


@app.route('/live_feed', methods=['POST'])
def live_feed():
    data = request.json
    text = data.get('text', '')
    if text:
        print(f"🧠 [LIVE] {text}")
    return jsonify({"status": "ok"})


@app.route('/final_word', methods=['POST'])
def final_word():
    data = request.json
    word = data.get('word', '')
    print(f"\n{'=' * 50}")
    print(f"🎩✨ ФИНАЛЬНОЕ СЛОВО: {word}")
    print(f"{'=' * 50}\n")
    return jsonify({"status": "ok"})


@app.route('/img/<filename>')
def get_image(filename):
    return send_from_directory('.', filename)


if __name__ == '__main__':
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)

    print(f"\n{'=' * 50}")
    print(f"🪄 XACHBOB_STUNT — ЧТЕНИЕ МЫСЛЕЙ")
    print(f"🔗 Ссылка: http://{local_ip}:5000")
    print(f"📱 Отправь другу QR-код!")
    print(f"👁 ВСЁ ЧТО ОН НАПИШЕТ — ПОЯВИТСЯ ЗДЕСЬ В РЕАЛЬНОМ ВРЕМЕНИ")
    print(f"{'=' * 50}\n")

    app.run(host='0.0.0.0', port=5000)