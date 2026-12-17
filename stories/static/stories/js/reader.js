const readerText = document.querySelector('.reader-text');
const decreaseButton = document.getElementById('font-decrease');
const increaseButton = document.getElementById('font-increase');

let fontSize = Number(localStorage.getItem('gogol-font-size'))
    || parseFloat(getComputedStyle(readerText).fontSize);

function updateFontSize() {
    readerText.style.fontSize = fontSize + 'px';
    localStorage.setItem('gogol-font-size', fontSize);
}

increaseButton.addEventListener('click', function () {
    if (fontSize < 32) {
        fontSize += 2;
        updateFontSize();
    }
});

decreaseButton.addEventListener('click', function () {
    if (fontSize > 14) {
        fontSize -= 2;
        updateFontSize();
    }
});

updateFontSize();

// Литературная закладка по предложениям

const bookmarkButton = document.getElementById('bookmark-go');
const bookmarkKey = 'gogol-sentence-' + readerText.dataset.slug;

const segmenter = new Intl.Segmenter('ru', {
    granularity: 'sentence'
});

const walker = document.createTreeWalker(
    readerText,
    NodeFilter.SHOW_TEXT
);

const textNodes = [];

while (walker.nextNode()) {
    textNodes.push(walker.currentNode);
}

// Разделяем текст на предложения

textNodes.forEach(function (node) {
    if (!node.textContent.trim()) {
        return;
    }

    const fragment = document.createDocumentFragment();

    for (const part of segmenter.segment(node.textContent)) {
        const sentence = document.createElement('span');

        sentence.className = 'reader-sentence';
        sentence.textContent = part.segment;

        fragment.appendChild(sentence);
    }

    node.replaceWith(fragment);
});

const sentences = readerText.querySelectorAll('.reader-sentence');

// Отображаем сохранённую закладку

function showBookmark() {
    const savedIndex = localStorage.getItem(bookmarkKey);

    sentences.forEach(function (sentence, index) {
        sentence.classList.toggle(
            'bookmarked',
            savedIndex === String(index)
        );
    });

    bookmarkButton.disabled =
        savedIndex === null || !sentences[Number(savedIndex)];
}

// Устанавливаем или удаляем закладку

sentences.forEach(function (sentence, index) {
    sentence.addEventListener('click', function () {
        const savedIndex = localStorage.getItem(bookmarkKey);

        if (savedIndex === String(index)) {
            localStorage.removeItem(bookmarkKey);
        } else {
            localStorage.setItem(bookmarkKey, index);
        }

        showBookmark();
    });
});

// Возвращаемся к отмеченному предложению

bookmarkButton.addEventListener('click', function () {
    const savedIndex = localStorage.getItem(bookmarkKey);

    if (savedIndex !== null && sentences[Number(savedIndex)]) {
        sentences[Number(savedIndex)].scrollIntoView({
            behavior: 'smooth',
            block: 'center'
        });
    }
});

showBookmark();