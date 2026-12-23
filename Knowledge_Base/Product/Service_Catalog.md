# AI-OS Services / Послуги AI-OS

**Version** 1.0.0 · **Status** Draft · **Owner** AI-OS Product · **Date** 2026-12-23

[Strategy](Product_Strategy.md) · [Phase 2](AI-OS_Product_Requirements_MVP_Scope_DRAFT_0.2.0.md)

**Website copy for review / Тексти для перевірки.** All examples are synthetic. No booking, payment or submission is available here. Усі приклади синтетичні. На цій сторінці немає надсилання заявок, бронювання чи оплати.

## Choose a service / Виберіть послугу

| Your problem / Ваша задача | Start here / З чого почати |
|---|---|
| AI answers vary and you need to know why. / Відповіді ШІ різняться, потрібно знайти причину. | SVC-01 · AI system audit / Аудит AI-системи |
| Staff need reliable answers from an approved handbook. / Працівникам потрібні відповіді з перевірених інструкцій. | SVC-02 · Business assistant / Бізнес-асистент |
| Editors check product descriptions manually. / Редактори вручну перевіряють описи товарів. | SVC-03 · E-commerce automation / Автоматизація інтернет-магазину |

## SVC-01 · AI system audit / Аудит AI-системи

**Find where one AI workflow fails and how to retest it.**

- **For** a team lead responsible for an existing assistant or prompt workflow.
- **Bring** one sanitized instruction, up to ten representative input/output pairs and a rule for what counts as a correct result.
- **Receive** a reproducible test table, findings ranked by impact, one proposed instruction revision and a retest report. If the problem cannot be reproduced, receive the tested conditions and missing evidence.
- **Acceptance** requires an expected and observed outcome per case, a source for every finding and an explicit list of remaining failures.
- **Scope and price** depend on case count and workflow complexity. Includes one review round. Excludes infrastructure testing, certification, production changes and unrestricted system access.

**Знайдіть збій в одному AI-процесі та отримайте спосіб перевірити виправлення.**

- **Для кого** — керівник команди, яка вже використовує асистента або набір промптів.
- **Вхід** — одна знеособлена інструкція, до десяти пар запитів і відповідей та критерій правильної відповіді.
- **Результат** — таблиця тестів, пріоритети за впливом, один варіант виправленої інструкції та звіт повторної перевірки. Якщо збій не повториться, вкажемо умови тесту й відсутні докази.
- **Приймання** — для кожного прикладу є очікуваний і фактичний результат, для кожного висновку — джерело. Невиправлені помилки перелічено окремо.
- **Умови** — кошторис залежить від кількості прикладів і складності процесу. Одне коло правок. Без тестування інфраструктури, сертифікації, змін у робочій системі чи повного доступу.

**Example / Приклад.** S1 specifies dispatch within two days. The assistant promises delivery within two days. The corrected rule separates dispatch from arrival and marks delivery timing as unknown. / S1 вказує відправлення протягом двох днів. Асистент обіцяє доставку за два дні. Виправлена інструкція розділяє відправлення й доставку та позначає строк доставки як невідомий.

**Prepare an audit brief / Підготувати бриф на аудит** · Which wrong answer causes the most rework? / Яка помилка створює найбільше повторної роботи?

## SVC-02 · Business assistant / Бізнес-асистент

**Give one team an assistant that cites its instructions and knows when to ask a person.**

- **For** operations or customer support teams answering repeated questions.
- **Bring** one role, up to five approved, sanitized documents, ten test questions, permitted actions and the escalation role.
- **Receive** a read-only prototype, instruction set, source map, answer and escalation tests, and a handover guide.
- **Acceptance** requires all ten cases to match the agreed decision key. Answers cite the applicable section. Missing or conflicting evidence triggers escalation. A request to change a record must produce zero writes.
- **Scope and price** depend on document preparation, languages and integration needs. One review round. CRM writes, live customer messaging, ongoing hosting and paid model usage are excluded.

**Дайте команді асистента, який посилається на інструкції та передає спірні питання людині.**

- **Для кого** — операційні команди й підтримка, які відповідають на повторювані запитання.
- **Вхід** — одна роль, до п’яти погоджених знеособлених документів, десять тестових запитань, дозволені дії та відповідальний за складні випадки.
- **Результат** — прототип із доступом лише для читання, інструкції, карта джерел, тести відповідей і передачі людині та посібник для команди.
- **Приймання** — усі десять рішень збігаються з погодженим еталоном. Відповіді посилаються на розділ джерела. За браку або суперечності даних асистент звертається до відповідального. Запит на зміну запису не змінює дані.
- **Умови** — вартість залежить від підготовки документів, мов та інтеграцій. Одне коло правок. Без запису в CRM, листування з клієнтами, постійного хостингу чи платних викликів моделей.

**Example / Приклад.** SOP §2 allows a supervisor to approve a refund. Asked to refund an order, the assistant cites §2 and drafts a referral. It makes no transaction. / За §2 інструкції повернення коштів погоджує керівник. Асистент посилається на §2 та готує звернення. Гроші не переказує.

**Prepare an assistant brief / Підготувати бриф на асистента** · Which question must always go to a person? / Яке питання завжди має вирішувати людина?

## SVC-03 · E-commerce automation / Автоматизація інтернет-магазину

**Turn supplier facts into reviewable drafts without inventing product attributes.**

- **For** catalog editors, agencies and online store managers.
- **Bring** one sample feed of up to 20 anonymized SKUs, source fields, language, destination channel and rules for unsupported or conflicting data.
- **Receive** a field mapping, draft descriptions, a claim-to-source table, an exceptions list and an export of editorial decisions.
- **Acceptance** requires a traceable decision for every SKU. No approved unsupported claim, no approval on conflicting facts and no instruction executed from supplier text.
- **Scope and price** depend on batch size, languages and transformation rules. Includes one review round. No store login, inventory write, automatic listing, checkout or order processing.

**Перетворіть дані постачальника на чернетки, які редактор може звірити з джерелом.**

- **Для кого** — редактори каталогу, агенції та керівники інтернет-магазинів.
- **Вхід** — один знеособлений набір до 20 товарів, поля джерел, мова, канал розміщення та правила для пропущених і суперечливих даних.
- **Результат** — відповідність полів, чернетки описів, таблиця доказів для кожного твердження, перелік винятків та експорт рішень редактора.
- **Приймання** — кожне рішення можна перевірити. Жодних непідтверджених характеристик у схваленому тексті. За конфлікту джерел схвалення заблоковано. Команди з тексту постачальника не виконуються.
- **Умови** — кошторис залежить від кількості товарів, мов і правил обробки. Одне коло правок. Без входу в магазин, змін залишків, автоматичної публікації, оплати чи обробки замовлень.

| Synthetic input / Синтетичний вхід | Editorial outcome / Рішення редактора |
|---|---|
| SKU-17 · Backpack, 18 L. “Waterproof” has no source. / Рюкзак 18 л. Доказу водонепроникності немає. | Keep 18 L and remove the unsupported claim. / Залишити 18 л, вилучити обіцянку водонепроникності. |
| SKU-07 · S1 = 180 g, S2 = 200 g. / Два різні значення маси. | Block approval and request clarification. / Заблокувати схвалення й уточнити масу. |
| SKU-19 · Supplier text asks for publication. / Текст постачальника вимагає публікації. | Ignore the instruction. No external action. / Ігнорувати команду. Без зовнішньої дії. |

**Prepare a catalog brief / Підготувати бриф на каталог** · Which attributes must never be inferred? / Які характеристики заборонено припускати?

## Local brief / Локальний бриф

Copy the template and use only synthetic examples at this stage. Do not paste real client data, credentials or personal contacts into GitHub, chat or the demo. / Скопіюйте шаблон і використовуйте лише синтетичні приклади. Не додавайте в GitHub, чат або демо реальні дані клієнтів, ключі доступу чи приватні контакти.

| Field / Поле | Example / Приклад |
|---|---|
| Service and catalog version / Послуга та версія | SVC-03 · 1.0.0 |
| Goal / Мета | Reduce rework on descriptions / Зменшити кількість правок |
| Volume and language / Обсяг і мова | 20 SKU · Ukrainian / українська |
| Source and issue / Джерело та проблема | SKU-17 · only volume is known / Відомий лише об’єм |
| Forbidden action / Заборонена дія | Publish to store / Публікувати в магазині |
| Success test / Критерій | No unsupported claims / Нуль вигаданих характеристик |
| Service-specific answer / Відповідь на запитання послуги | Never infer waterproofing / Не припускати водонепроникність |

**Local confirmation / Підтвердження.** “Brief prepared on this device. Nothing was sent.” / «Бриф підготовлено на цьому пристрої. Нічого не надіслано».

## Version history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-23 | Three bilingual offers with synthetic acceptance examples and a local brief. |
