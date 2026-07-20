const urlForm = document.getElementById("url-form");

if (urlForm) {
    urlForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const url = document.getElementById("url").value.trim();

        if (!url) {
            showToast("Please enter a YouTube URL", "error");
            return;
        }

        try {
            showToast("Processing video...", "success");

            const response = await fetch("/video/process", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    url: url
                })
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.detail || "Video processing failed");
            }

            showToast("Video ready!", "success");

            setTimeout(() => {
                window.location.href = `/processing/${result.video_id}`;
            }, 800);
        } catch (error) {
            console.error(error);
            showToast(error.message, "error");
        }
    });
}

const sendBtn = document.getElementById("send-btn");

if (sendBtn) {
    const chatBox = document.getElementById("chat-box");
    const questionInput = document.getElementById("question");
    const videoIdInput = document.getElementById("video_id");
    const deleteHistoryBtn = document.getElementById("delete-history-btn");
    const videoPlayer = document.getElementById("video-player");

    const videoId = videoIdInput ? videoIdInput.value.trim() : "";

    const timestampToSeconds = (timestamp) => {
        if (!timestamp) {
            return 0;
        }

        const parts = timestamp.split(":").map(Number);
        if (parts.length === 3) {
            return (parts[0] * 3600) + (parts[1] * 60) + parts[2];
        }

        if (parts.length === 2) {
            return (parts[0] * 60) + parts[1];
        }

        return Number(parts[0]) || 0;
    };

    const updatePlayer = (timestamp) => {
        if (!videoPlayer || !videoId) {
            return;
        }

        const seconds = timestampToSeconds(timestamp);
        const embedUrl = `https://www.youtube.com/embed/${videoId}?start=${seconds}&autoplay=1&rel=0`;
        videoPlayer.src = embedUrl;
    };

    const scrollToBottom = () => {
        chatBox.scrollTop = chatBox.scrollHeight;
    };

    const addMessage = (text, role, meta = "", startTime = "") => {
        const wrapper = document.createElement("div");
        const isUser = role === "user";

        wrapper.className = `flex ${isUser ? "justify-end" : "justify-start"}`;
        wrapper.innerHTML = `
            <div class="max-w-2xl rounded-2xl px-5 py-4 ${isUser ? "bg-blue-600 text-white" : "bg-gray-100 text-gray-900"}">
                <p class="whitespace-pre-wrap leading-7">${text}</p>
                ${meta ? `<p class="mt-3 text-xs ${isUser ? "text-blue-100" : "text-gray-500"}">${meta}</p>` : ""}
                ${!isUser && startTime ? `<button type="button" class="mt-3 inline-flex items-center rounded-full border border-sky-200 px-3 py-1 text-xs font-semibold text-sky-700 bg-sky-50 hover:bg-sky-100 transition js-play-from">Play from ${startTime}</button>` : ""}
            </div>
        `;

        if (!isUser && startTime) {
            const playButton = wrapper.querySelector(".js-play-from");
            if (playButton) {
                playButton.addEventListener("click", function () {
                    updatePlayer(startTime);
                });
            }
        }

        chatBox.appendChild(wrapper);
        scrollToBottom();
    };

    const sendQuestion = async () => {
        const question = questionInput.value.trim();

        if (!question) {
            showToast("Please enter a question", "error");
            return;
        }

        if (!videoId) {
            showToast("Missing video id", "error");
            return;
        }

        addMessage(question, "user");
        questionInput.value = "";
        sendBtn.disabled = true;
        sendBtn.classList.add("opacity-70", "cursor-not-allowed");

        const loadingNode = document.createElement("div");
        loadingNode.id = "chat-loading";
        loadingNode.className = "flex justify-start";
        loadingNode.innerHTML = `
            <div class="max-w-2xl rounded-2xl px-5 py-4 bg-gray-100 text-gray-500">
                Thinking...
            </div>
        `;
        chatBox.appendChild(loadingNode);
        scrollToBottom();

        try {
            const response = await fetch(`/chat/${videoId}`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    question: question
                })
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.detail || "Failed to get answer");
            }

            const meta = result.start_time ? `Start time: ${result.start_time}` : "";
            addMessage(result.answer || "No answer returned.", "assistant", meta, result.start_time || "");
            if (result.start_time) {
                updatePlayer(result.start_time);
            }
        } catch (error) {
            console.error(error);
            showToast(error.message, "error");
        } finally {
            const loading = document.getElementById("chat-loading");
            if (loading) {
                loading.remove();
            }

            sendBtn.disabled = false;
            sendBtn.classList.remove("opacity-70", "cursor-not-allowed");
            questionInput.focus();
        }
    };

    sendBtn.addEventListener("click", sendQuestion);

    questionInput.addEventListener("keydown", function (event) {
        if (event.key === "Enter") {
            event.preventDefault();
            sendQuestion();
        }
    });

    if (deleteHistoryBtn) {
        deleteHistoryBtn.addEventListener("click", async function () {
            const confirmed = window.confirm("Delete all saved history, documents, and chat data?");
            if (!confirmed) {
                return;
            }

            try {
                const response = await fetch("/history", {
                    method: "DELETE"
                });

                const result = await response.json();

                if (!response.ok) {
                    throw new Error(result.detail || "Failed to delete history");
                }

                window.location.href = "/";
            } catch (error) {
                console.error(error);
                showToast(error.message, "error");
            }
        });
    }
}