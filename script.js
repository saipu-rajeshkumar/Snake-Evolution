
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

let snake, apple, bubble, dx, dy;
let score = 0;
let apples = 0;
let best = Number(localStorage.getItem("snakeBest") || 0);
let speed = 150;
let timer;
let running = false;
let paused = false;
let gameOver = false;
let bubbleEnd = 0;

document.getElementById("best").innerText = best;

function randomFood() {
    return {
        x: Math.floor(Math.random() * 30) * 20,
        y: Math.floor(Math.random() * 20) * 20
    };
}

function startGame(level) {
    clearInterval(timer);

    speed = level === "easy" ? 160 :
            level === "medium" ? 100 : 60;

    snake = [
        {x: 100, y: 100},
        {x: 80, y: 100},
        {x: 60, y: 100}
    ];

    dx = 20;
    dy = 0;
    score = 0;
    apples = 0;
    bubble = null;
    running = true;
    paused = false;
    gameOver = false;

    apple = randomFood();

    document.getElementById("score").innerText = score;
    document.getElementById("message").innerText = "Game Started!";

    timer = setInterval(updateGame, speed);
}

function updateGame() {
    if (!running || paused) return;

    let head = {
        x: snake[0].x + dx,
        y: snake[0].y + dy
    };

    let eatApple = head.x === apple.x && head.y === apple.y;
    let eatBubble = bubble && head.x === bubble.x && head.y === bubble.y;

    if (
        head.x < 0 || head.x >= 600 ||
        head.y < 0 || head.y >= 400
    ) {
        endGame();
        return;
    }

    let body = (eatApple || eatBubble) ?
        snake : snake.slice(0, -1);

    if (body.some(p => p.x === head.x && p.y === head.y)) {
        endGame();
        return;
    }

    snake.unshift(head);

    if (eatApple) {
        score++;
        apples++;
        apple = randomFood();

        if (apples === 5 && !bubble) {
            apples = 0;
            bubble = randomFood();
            bubbleEnd = Date.now() + 5000;
        }

    } else if (eatBubble) {
        score += 10;
        bubble = null;

    } else {
        snake.pop();
    }

    if (bubble && Date.now() > bubbleEnd) {
        bubble = null;
    }

    document.getElementById("score").innerText = score;
    document.getElementById("best").innerText = Math.max(score, best);

    if (score > best) {
        best = score;
        localStorage.setItem("snakeBest", best);
    }

    document.getElementById("message").innerText =
        bubble ? "Bonus bubble: " +
        Math.ceil((bubbleEnd - Date.now()) / 1000) + " seconds!" :
        "Apples: " + apples + " / 5";

    drawGame();
}

function drawGame() {
    ctx.fillStyle = "#101a13";
    ctx.fillRect(0, 0, 600, 400);

    // Draw apple
    ctx.fillStyle = "red";
    ctx.beginPath();
    ctx.arc(apple.x + 10, apple.y + 10, 9, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#70ff9b";
    ctx.fillRect(apple.x + 10, apple.y, 3, 7);

    // Draw bubble
    if (bubble) {
        ctx.fillStyle = "#35dfff";
        ctx.beginPath();
        ctx.arc(bubble.x + 10, bubble.y + 10, 9, 0, Math.PI * 2);
        ctx.fill();
    }

    // Draw snake
    snake.forEach((part, index) => {
        ctx.fillStyle = index === 0 ? "#a0ffb5" : "#30d968";
        ctx.beginPath();
        ctx.roundRect(part.x + 2, part.y + 2, 16, 16, 6);
        ctx.fill();
    });
}

function endGame() {
    running = false;
    gameOver = true;
    clearInterval(timer);

    document.getElementById("message").innerText =
        "GAME OVER! Final Score: " + score;

    drawGame();
}

function pauseGame() {
    if (!running || gameOver) return;

    paused = !paused;

    document.getElementById("message").innerText =
        paused ? "Game Paused" : "Game Resumed";
}

function restartGame() {
    startGame("medium");
}

document.addEventListener("keydown", function(event) {
    if (event.key === "ArrowUp" && dy === 0) {
        dx = 0; dy = -20;
    }
    if (event.key === "ArrowDown" && dy === 0) {
        dx = 0; dy = 20;
    }
    if (event.key === "ArrowLeft" && dx === 0) {
        dx = -20; dy = 0;
    }
    if (event.key === "ArrowRight" && dx === 0) {
        dx = 20; dy = 0;
    }
});

drawGame();
