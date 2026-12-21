# QA Automation Jenkins Demo

```{=html}
<p align="center">
```
`<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">`{=html}
`<img src="https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="Pytest">`{=html}
`<img src="https://img.shields.io/badge/Jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white" alt="Jenkins">`{=html}
`<img src="https://img.shields.io/badge/Allure-Report-FF6A00?style=for-the-badge&logo=allure&logoColor=white" alt="Allure Report">`{=html}
`<img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub">`{=html}
```{=html}
</p>
```
```{=html}
<p align="center">
```
`<b>`{=html}Демонстрационный проект для отработки CI-процесса: запуск
Pytest в Jenkins и публикация Allure Report.`</b>`{=html}
```{=html}
</p>
```
## О проекте

Репозиторий предназначен прежде всего для практики настройки и
использования **Jenkins совместно с Allure Report**.

Набор тестов в проекте демонстрационный: он не тестирует реальный
продукт или бизнес-приложение. Тестовые сценарии нужны, чтобы проверить
сам процесс выполнения тестов в CI, передачу результатов и отображение
отчёта.

Основной сценарий:

1.  Jenkins получает исходный код из GitHub.
2.  На Jenkins-агенте подготавливается Python-окружение и
    устанавливаются зависимости.
3.  Jenkins запускает тесты с помощью Pytest.
4.  Pytest сохраняет результаты для Allure в каталоге `allure-results`.
5.  Настроенный в Jenkins Allure plugin использует эти результаты для
    формирования и публикации отчёта в интерфейсе Jenkins.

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

Актуальная структура верхнего уровня:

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

Таким образом, при запуске Pytest результаты Allure записываются в
`allure-results`. Этот каталог содержит исходные файлы результатов, а не
готовый HTML-отчёт. HTML-отчёт формируется инструментом Allure на
стороне Jenkins.

## Локальный запуск

### Windows

Откройте терминал в корне проекта:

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

Если в вашей среде команда `python3` недоступна, проверьте наличие
`python` и используйте соответствующее имя исполняемого файла.

После запуска проверьте, что в корне проекта появился каталог
`allure-results`.

## Настройка Jenkins

### 1. Создание задания

1.  Откройте Jenkins.
2.  Выберите **Создать Item**.
3.  Укажите имя задания, например `qa_automation_jenkins_demo`.
4.  Выберите тип **Свободный стиль (Freestyle project)**.
5.  Нажмите **ОК**.

### 2. Подключение GitHub

В разделе **Управление исходным кодом → Git** укажите:

-   Repository URL:
    `https://github.com/redrepublics/qa_automation_jenkins_demo.git`
-   Branch Specifier: `*/main`

Для публичного репозитория учётные данные обычно не требуются. Если
Jenkins не может получить репозиторий, проверьте доступ агента к GitHub
и настройки Git.

### 3. Выбор Jenkins-агента

Команды сборки выполняются на агенте, поэтому на выбранном узле должны
быть доступны:

-   Git;
-   Python подходящей версии;
-   возможность создать виртуальное окружение;
-   доступ к PyPI или внутреннему зеркалу пакетов для установки
    зависимостей.

Чтобы ограничить задание конкретным агентом:

1.  Откройте задание → **Настроить**.
2.  В разделе **Общее** включите **Ограничить выполнение проекта**
    (название может немного отличаться).
3.  Укажите метку агента в поле **Выражение метки**.
4.  Сохраните настройки.

Доступные узлы и их метки можно посмотреть в **Управление Jenkins →
Узлы**.

Проверить наличие Python на Linux-агенте можно командами:

``` bash
command -v python || true
command -v python3 || true
python --version 2>/dev/null || true
python3 --version 2>/dev/null || true
```

Если ни `python`, ни `python3` не найдены, установите Python на агент
или выберите другой узел. Например, ошибка `python3: not found`
означает, что Jenkins не смог найти исполняемый файл Python с таким
именем.

### 4. Команда сборки для Linux

В разделе **Сборка → Добавить шаг сборки → Выполнить команду shell**:

``` bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest test
```

Если на агенте Python доступен под именем `python`, замените первую
команду на:

``` bash
python -m venv .venv
```

Использование `.venv/bin/python` позволяет явно запускать Python из
созданного окружения, не полагаясь на активацию виртуального окружения в
shell.

### 5. Команда сборки для Windows

В разделе **Сборка → Добавить шаг сборки → Выполнить команду Windows**:

``` bat
python -m venv venv
call venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m pytest test
```

## Настройка Allure в Jenkins

Allure Report в этом проекте используется как часть CI-процесса.
Генерация HTML-отчёта выполняется плагином Jenkins на основании файлов,
созданных Pytest.

### 1. Установка плагина

1.  Откройте **Управление Jenkins → Плагины**.
2.  Найдите плагин **Allure** (Allure Jenkins Plugin).
3.  Установите его и перезапустите Jenkins, если это потребуется.

### 2. Настройка Allure Commandline

1.  Перейдите в **Управление Jenkins → Инструменты**.
2.  Найдите раздел **Allure Commandline**.
3.  Добавьте установку Allure.
4.  Выберите автоматическую установку рекомендуемой версии либо укажите
    уже установленный Allure Commandline.
5.  Сохраните настройки.

В зависимости от версии Allure Jenkins Plugin и конфигурации Jenkins
доступные варианты установки могут отличаться.

### 3. Публикация отчёта в задании Freestyle

1.  Откройте задание → **Настроить**.
2.  Найдите раздел **Действия после сборки**.
3.  Добавьте действие **Allure Report**.
4.  В поле пути к результатам укажите:

``` text
allure-results
```

5.  Сохраните задание и запустите сборку.

После выполнения сборки откройте её страницу. При корректной настройке
появится ссылка на Allure Report.

> Важно: `allure-results` --- это каталог с результатами, который
> создаёт Pytest. Jenkins Allure Plugin читает его и формирует отчёт.
> Если каталог пустой или не создан, отчёт не сможет показать результаты
> тестирования.

## Как проверить результат

После запуска сборки проверьте:

1.  В Console Output нет ошибок подготовки окружения и установки
    зависимостей.
2.  Pytest действительно запустился и вывел итог выполнения тестов.
3.  В рабочем каталоге сборки создан `allure-results`.
4.  На странице сборки Jenkins доступна ссылка **Allure Report**.
5.  В отчёте отображаются тесты и их статусы.

## Позитивные и негативные сценарии

Если в наборе есть тесты, которые намеренно завершаются ошибкой, это
позволяет проверить, как Jenkins обрабатывает ненулевой код завершения
Pytest и как ошибки отображаются в Allure.

Команда запуска всего набора:

``` bash
python -m pytest test
```

Pytest возвращает ненулевой код завершения, если тесты завершились с
ошибками. В таком случае Jenkins обычно помечает сборку как **FAILURE**.
Это ожидаемое поведение для демонстрации обработки падений.

Не рекомендуется добавлять `|| true`:

``` bash
python -m pytest test || true
```

Такая конструкция маскирует код ошибки Pytest и может привести к статусу
**SUCCESS**, даже если тесты упали. Использовать её стоит только для
отдельного эксперимента с обработкой статуса, но не в обычной
CI-проверке.

## Типовые проблемы

### `python3: not found`

Python не установлен на агенте либо доступен под другим именем.

Проверьте:

``` bash
command -v python
command -v python3
```

Установите Python или выберите агент, на котором он доступен.

### `No module named pytest`

Зависимости не установлены в используемое окружение. Проверьте
`requirements.txt` и выполните:

``` bash
.venv/bin/python -m pip install -r requirements.txt
```

### Allure Report не появился

Проверьте:

-   установлен ли Allure Jenkins Plugin;
-   настроен ли Allure Commandline в **Управление Jenkins →
    Инструменты**;
-   добавлено ли действие **Allure Report** в задании;
-   совпадает ли путь в настройках публикации с `allure-results`;
-   сформировал ли Pytest файлы результатов;
-   присутствует ли в зависимостях проекта интеграция Pytest с Allure
    (`allure-pytest`).

### Отчёт появился, но в нём нет тестов

Проверьте, что Pytest запускается из корня проекта и использует
конфигурацию `pytest.ini`. В ней должен применяться параметр:

``` text
--alluredir=allure-results
```

Также убедитесь, что тесты действительно были обнаружены и выполнены.

## Ссылки

-   GitHub repository:
    https://github.com/redrepublics/qa_automation_jenkins_demo
-   Jenkins job: https://jenkins.qa.guru/job/qa_automation_jenkins_demo/
-   Allure Jenkins Plugin:
    https://plugins.jenkins.io/allure-jenkins-plugin/
-   Allure Report documentation: https://allurereport.org/docs/

------------------------------------------------------------------------

**Назначение проекта:** демонстрация CI-сценария на связке Python +
Pytest + Jenkins + Allure. Тестовый набор служит примером для проверки
работы Jenkins и формирования отчётов, а не является полноценным набором
проверок реального приложения.
