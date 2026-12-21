# QA Automation Jenkins Demo

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white)
![Allure
Report](https://img.shields.io/badge/Allure-Report-FF6A00?style=for-the-badge&logo=allure&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

**Демонстрационный проект для отработки CI-процесса: запуск Pytest в
Jenkins и публикация Allure Report.**

## О проекте

Репозиторий предназначен прежде всего для практики настройки и
использования **Jenkins совместно с Allure Report**.

Набор тестов демонстрационный: он не тестирует реальное приложение или
бизнес-логику. Тестовые сценарии нужны, чтобы проверить запуск тестов в
CI, передачу результатов и отображение отчёта.

Основной сценарий: 1. Jenkins получает исходный код из GitHub. 2. На
Jenkins-агенте подготавливается Python-окружение и устанавливаются
зависимости. 3. Jenkins запускает тесты с помощью Pytest. 4. Pytest
сохраняет результаты для Allure в каталоге `allure-results`. 5. Allure
Jenkins Plugin использует эти результаты для формирования отчёта в
интерфейсе Jenkins.

## Технологии

  Технология      Назначение
  --------------- -------------------------------------------------------
  Python          Язык тестовых сценариев
  Pytest          Запуск тестов и фикстур
  pytest.ini      Конфигурация Pytest и каталог результатов Allure
  Allure Report   Визуализация результатов выполнения тестов
  Jenkins         CI: получение кода, запуск тестов и публикация отчёта
  Git / GitHub    Хранение исходного кода и получение проекта в Jenkins

## Структура репозитория

``` text
qa_automation_jenkins_demo/
├── test/             # Демонстрационные тесты
├── .gitignore
├── pytest.ini        # Настройки Pytest и Allure results
├── requirements.txt  # Python-зависимости
└── README.md
```

В `pytest.ini` настроено сохранение результатов:

``` ini
[pytest]
addopts =
    --alluredir=allure-results
```

При запуске Pytest результаты Allure записываются в `allure-results`.
Это исходные файлы результатов, а не готовый HTML-отчёт. HTML-отчёт
формируется на стороне Jenkins.

## Локальный запуск

### Windows

``` bat
python -m venv venv
call venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m pytest test
```

### Linux / macOS

``` bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest test
```

Если `python3` недоступен, проверьте наличие команды `python`.

После запуска проверьте, что в корне проекта появился каталог
`allure-results`.

## Настройка Jenkins

### 1. Создание задания

1.  Откройте Jenkins.
2.  Выберите **Создать Item**.
3.  Укажите имя, например `qa_automation_jenkins_demo`.
4.  Выберите **Свободный стиль (Freestyle project)** и нажмите **ОК**.

### 2. Подключение GitHub

В разделе **Управление исходным кодом → Git** укажите:

-   Repository URL:
    `https://github.com/redrepublics/qa_automation_jenkins_demo.git`
-   Branch Specifier: `*/main`

Для публичного репозитория учётные данные обычно не требуются. Если
Jenkins не может получить репозиторий, проверьте доступ агента к GitHub
и настройки Git.

### 3. Выбор Jenkins-агента

На выбранном агенте должны быть доступны Git, Python, создание
виртуального окружения и установка пакетов.

Чтобы ограничить задание конкретным агентом:

1.  Откройте задание → **Настроить**.
2.  В разделе **Общее** включите **Ограничить выполнение проекта**.
3.  Укажите метку агента в поле **Выражение метки**.
4.  Сохраните настройки.

Доступные узлы и их метки находятся в **Управление Jenkins → Узлы**.

Проверка Python на Linux-агенте:

``` bash
command -v python || true
command -v python3 || true
python --version 2>/dev/null || true
python3 --version 2>/dev/null || true
```

Если обе команды отсутствуют, установите Python на агент или выберите
другой узел. Ошибка `python3: not found` означает, что Jenkins не нашёл
исполняемый файл с таким именем.

### 4. Команда сборки для Linux

В разделе **Сборка → Добавить шаг сборки → Выполнить команду shell**:

``` bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest test
```

Если Python на агенте вызывается командой `python`, используйте её
вместо `python3` в первой строке.

### 5. Команда сборки для Windows

В разделе **Сборка → Добавить шаг сборки → Выполнить команду Windows**:

``` bat
python -m venv venv
call venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m pytest test
```

## Настройка Allure в Jenkins

Allure Report формируется плагином Jenkins на основании файлов,
созданных Pytest.

### 1. Установка плагина

1.  Откройте **Управление Jenkins → Плагины**.
2.  Найдите и установите **Allure Jenkins Plugin**.
3.  Перезапустите Jenkins, если это потребуется.

### 2. Настройка Allure Commandline

1.  Перейдите в **Управление Jenkins → Инструменты**.
2.  Найдите **Allure Commandline**.
3.  Добавьте установку Allure: автоматическую рекомендуемую версию либо
    уже установленный Allure Commandline.
4.  Сохраните настройки.

### 3. Публикация отчёта

1.  Откройте задание → **Настроить**.
2.  В разделе **Действия после сборки** добавьте **Allure Report**.
3.  В поле пути к результатам укажите:

``` text
allure-results
```

4.  Сохраните задание и запустите сборку.

После успешной обработки результатов на странице сборки появится ссылка
**Allure Report**.

> `allure-results` --- каталог исходных результатов Pytest. Jenkins
> Allure Plugin читает его и формирует отчёт. Если каталог пустой или не
> создан, отчёт не сможет показать результаты.

## Проверка результата

После запуска сборки проверьте:

1.  В Console Output нет ошибок подготовки окружения и установки
    зависимостей.
2.  Pytest запустился и вывел итог выполнения тестов.
3.  В рабочем каталоге сборки создан `allure-results`.
4.  На странице сборки Jenkins доступна ссылка **Allure Report**.
5.  В отчёте отображаются тесты и их статусы.

## Обработка падений тестов

Если тесты намеренно завершаются ошибкой, можно проверить, как Jenkins
обрабатывает ненулевой код завершения Pytest и как результаты
отображаются в Allure.

``` bash
python -m pytest test
```

Если тесты падают, Pytest возвращает ненулевой код завершения, и Jenkins
обычно помечает сборку как **FAILURE**. Для демонстрации обработки
ошибок это ожидаемо.

Не рекомендуется использовать:

``` bash
python -m pytest test || true
```

Эта конструкция маскирует код ошибки Pytest и может привести к статусу
**SUCCESS**, даже если тесты упали. Она подходит только для отдельного
эксперимента, но не для обычной CI-проверки.

## Типовые проблемы

### `python3: not found`

Python не установлен на агенте либо доступен под другим именем.
Проверьте `command -v python` и `command -v python3`, затем установите
Python или выберите другой агент.

### `No module named pytest`

Зависимости не установлены в используемое окружение:

``` bash
.venv/bin/python -m pip install -r requirements.txt
```

### Allure Report не появился

Проверьте, что: - установлен Allure Jenkins Plugin; - настроен Allure
Commandline в **Управление Jenkins → Инструменты**; - в задании
добавлено действие **Allure Report**; - путь к результатам указан как
`allure-results`; - Pytest создал файлы результатов; - в
`requirements.txt` присутствует интеграция Pytest с Allure
(`allure-pytest`).

### Отчёт пустой

Убедитесь, что Pytest запускается из корня проекта, читает `pytest.ini`,
обнаруживает тесты и создаёт файлы в `allure-results`.

## Ссылки

-   [GitHub
    repository](https://github.com/redrepublics/qa_automation_jenkins_demo)
-   [Jenkins
    job](https://jenkins.qa.guru/job/qa_automation_jenkins_demo/)
-   [Allure Jenkins
    Plugin](https://plugins.jenkins.io/allure-jenkins-plugin/)
-   [Allure Report documentation](https://allurereport.org/docs/)

------------------------------------------------------------------------

**Назначение проекта:** демонстрация CI-сценария на связке Python +
Pytest + Jenkins + Allure. Тестовый набор служит примером для проверки
работы Jenkins и формирования отчётов, а не является полноценным набором
проверок реального приложения.
