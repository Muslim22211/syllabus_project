const storageKey = 'electronic-syllabus-data';

const initialData = {
  general: {
    subject: 'Асосҳои системаҳои автоматонидашудаи коркарди иттилоот',
    code: '',
    faculty: '',
    department: 'САИ',
    teacher: 'Умарализода Р.Ш.',
    phone: '904-57-5306',
    credits: '',
    semester: '',
    goal: 'Донишҷӯён бо принсипҳои сохтан ва тарзи фаъолияти системаҳои автоматонидашудаи коркарди иттилоот шинос мешаванд.'
  },
  topics: [
    { id: crypto.randomUUID(), number: 1, title: 'Муқаддимаи асосҳои САКИ', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 2, title: 'Мафҳумҳои асосӣ. Ҳадаф ва вазифаҳои фан', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 3, title: 'Система. Мафҳумҳо ва таърифҳои асосӣ', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 4, title: 'Системаи идоракунӣ', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 5, title: 'Истеҳсолоти муосир ва вазифаҳои идоракунии он', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 6, title: 'Вазифаҳои идоракунии корхонаи истеҳсолӣ', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 7, title: 'Системаҳои автоматонидашудаи коркарди маълумот ва идоракунӣ', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 8, title: 'Зерсистемаҳои таъминкунандаи системаи идоракунӣ', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 9, title: 'Таъминоти иттилоотӣ', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 10, title: 'Таъминоти барномавӣ', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 11, title: 'Таъминоти техникӣ', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 12, title: 'Методологияи сохтани системаҳои автоматонидашуда', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 13, title: 'Классификатсияи системаҳои автоматонидашуда', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 14, title: 'Принсипҳои асосии сохтани системаҳои автоматонидашуда', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 15, title: 'Моделҳо ва равандҳои қабули қарор дар САКИ', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 16, title: 'Навъҳои идоракунии автоматонидашуда', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 17, title: 'Системаҳои автоматонидашудаи идоракунии корхона', hours: 1, description: '', questions: [] },
    { id: crypto.randomUUID(), number: 18, title: 'Марҳилаҳои таҳияи системаҳои автоматонидашуда', hours: 1, description: '', questions: [] }
  ]
};

let data = loadData();

const generalForm = document.querySelector('#generalForm');
const topicForm = document.querySelector('#topicForm');
const topicsList = document.querySelector('#topicsList');
const searchInput = document.querySelector('#searchInput');
const topicFormTitle = document.querySelector('#topicFormTitle');

function loadData() {
  const saved = localStorage.getItem(storageKey);
  return saved ? JSON.parse(saved) : initialData;
}

function saveData() {
  localStorage.setItem(storageKey, JSON.stringify(data));
}

function fillGeneralForm() {
  Object.entries(data.general).forEach(([key, value]) => {
    if (generalForm.elements[key]) {
      generalForm.elements[key].value = value;
    }
  });
}

function formToObject(form) {
  return Object.fromEntries(new FormData(form).entries());
}

function renderTopics() {
  const query = searchInput.value.trim().toLowerCase();
  const topics = [...data.topics]
    .sort((a, b) => Number(a.number) - Number(b.number))
    .filter(topic => `${topic.number} ${topic.title} ${topic.description}`.toLowerCase().includes(query));

  if (!topics.length) {
    topicsList.innerHTML = '<div class="empty">Мавзӯъ ёфт нашуд. Мавзӯи нав илова кунед.</div>';
    return;
  }

  topicsList.innerHTML = topics.map(topic => `
    <article class="topic-item">
      <div class="topic-head">
        <div>
          <div class="topic-title">${escapeHtml(topic.number)}. ${escapeHtml(topic.title)}</div>
          <div class="topic-meta">Соат: ${escapeHtml(topic.hours || 0)} | Саволҳо: ${topic.questions.length}</div>
        </div>
        <div class="topic-actions">
          <button type="button" data-edit="${topic.id}">Таҳрир</button>
          <button type="button" class="delete-btn" data-delete="${topic.id}">Нест кардан</button>
        </div>
      </div>
      ${topic.description ? `<p>${escapeHtml(topic.description)}</p>` : ''}
      ${topic.questions.length ? `<ol>${topic.questions.map(question => `<li>${escapeHtml(question)}</li>`).join('')}</ol>` : ''}
    </article>
  `).join('');
}

function escapeHtml(value) {
  return String(value).replace(/[&<>'"]/g, char => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    "'": '&#039;',
    '"': '&quot;'
  }[char]));
}

function resetTopicForm() {
  topicForm.reset();
  topicForm.elements.id.value = '';
  topicFormTitle.textContent = 'Иловаи мавзӯъ';
}

document.querySelector('#saveGeneralBtn').addEventListener('click', () => {
  data.general = formToObject(generalForm);
  saveData();
  alert('Маълумоти умумӣ нигоҳ дошта шуд.');
});

topicForm.addEventListener('submit', event => {
  event.preventDefault();
  const values = formToObject(topicForm);
  const topic = {
    id: values.id || crypto.randomUUID(),
    number: Number(values.number),
    title: values.title.trim(),
    hours: Number(values.hours || 0),
    description: values.description.trim(),
    questions: values.questions.split('\n').map(item => item.trim()).filter(Boolean)
  };

  const index = data.topics.findIndex(item => item.id === topic.id);
  if (index >= 0) {
    data.topics[index] = topic;
  } else {
    data.topics.push(topic);
  }

  saveData();
  resetTopicForm();
  renderTopics();
});

topicsList.addEventListener('click', event => {
  const editId = event.target.dataset.edit;
  const deleteId = event.target.dataset.delete;

  if (editId) {
    const topic = data.topics.find(item => item.id === editId);
    if (!topic) return;
    topicForm.elements.id.value = topic.id;
    topicForm.elements.number.value = topic.number;
    topicForm.elements.title.value = topic.title;
    topicForm.elements.hours.value = topic.hours;
    topicForm.elements.description.value = topic.description;
    topicForm.elements.questions.value = topic.questions.join('\n');
    topicFormTitle.textContent = 'Таҳрири мавзӯъ';
    topicForm.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  if (deleteId && confirm('Ин мавзӯъ нест карда шавад?')) {
    data.topics = data.topics.filter(item => item.id !== deleteId);
    saveData();
    renderTopics();
  }
});

document.querySelector('#resetTopicBtn').addEventListener('click', resetTopicForm);
searchInput.addEventListener('input', renderTopics);

document.querySelector('#exportBtn').addEventListener('click', () => {
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = 'syllabus-data.json';
  link.click();
  URL.revokeObjectURL(url);
});

document.querySelector('#importInput').addEventListener('change', event => {
  const file = event.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    data = JSON.parse(reader.result);
    saveData();
    fillGeneralForm();
    renderTopics();
    event.target.value = '';
  };
  reader.readAsText(file);
});

fillGeneralForm();
renderTopics();
