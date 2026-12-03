# Presenter 1 — מדריך הכנה בעברית

<div dir="rtl">

**שקפים:** 1–3 · **זמן:** כ-2.5 דקות · **נושאים:** פתיחה, שרשרת המסמכים, מסמך הדרישות (FRD) · **מעבר אל:** Presenter 2

> חשוב לזכור: זו **תוכנית מוצעת (proposed baseline)** לצורך הקורס. מספרים, שעות ותאריכים הם **הערכות** – לא תוצאות שנמדדו.

## מה רואים בשקפים שלי

- **שקף 1 – פתיחה:** שם המוצר, חמשת הנושאים, תווית "Proposed academic baseline v2" ופס של 8 שבועות עם אבני דרך בסוף שבוע 5 ובסוף שבוע 8.
- **שקף 2 – שרשרת המסמכים:** חמישה כרטיסים מחוברים בחצים. כל כרטיס עונה על שאלה אחת ומציג מספר מרכזי (12 דרישות, 15 בדיקות, 66 משימות, 8 אילוצים, 8 שבועות). למטה – "חוט העקיבות": FR-04 → AT-06·AT-07 → B-06 → T07 → M4.
- **שקף 3 – FRD:** 12 אריחים צבעוניים (ירוק = Must, סגול = Should, אפור = Could) וארבע דרישות לדוגמה בניסוח המקורי של ה-FRD.

## המושגים – בעברית פשוטה

- **FRD – Functional Requirements Document** — מסמך שמתאר מה המערכת צריכה לעשות (ולא איך). כל דרישה כתובה כהתנהגות שאפשר לראות ולבדוק.
- **MoSCoW** — שיטת תעדוף: Must = חובה, Should = רצוי, Could = נחמד שיהיה, Won't = לא עכשיו. אצלנו: 8 Must, 3 Should, 1 Could.
- **MVP** — הגרסה המינימלית שעדיין נותנת ערך אמיתי. אצלנו ה-MVP = כל דרישות ה-Must (FR-01 עד FR-08), ומועד המסירה הוא סוף שבוע 5.
- **Traceability – עקיבות** — קישור בין המסמכים בעזרת מזהים: FR (דרישה) → AT (בדיקה) → B (משימה) → T (חבילת עבודה בגאנט) → M (אבן דרך). כך אפשר לוודא שלכל דרישה יש בדיקה, עבודה ותאריך.
- **Proposed baseline – בסיס מוצע** — זו תוכנית לימודית. כל המספרים הם הערכות ולא תוצאות אמיתיות.

## החלטות של הפרויקט שכדאי להבין

- בחרנו ב-**FR-04 (ייבוא אקדמי)** כדוגמה שעוברת לאורך כל המצגת: זו חבילת העבודה הגדולה ביותר (21 SP), היא על הנתיב הקריטי, ויש לה גם בדיקה חיובית (AT-06) וגם שלילית (AT-07).
- **FR-12 (המלצות אישיות)** היא Could ולכן נדחתה – היא לא נכנסת ל-8 השבועות.
- ב-FR-03 תאריך היעד יכול להיות ריק – ולכן ב-FR-07 יש קבוצה של משימות "בלי תאריך" שמופיעות אחרונות.

## שאלות אפשריות מהקהל

</div>

- **Q:** Why is FR-10 not in the MVP?  
  **A:** It is a Should requirement. The MVP includes only the eight Must requirements, so reminders come after the MVP.  
  <span dir="rtl">(תזכורות הן Should, ולכן הן אחרי ה-MVP.)</span>
- **Q:** Why only one import source?  
  **A:** To keep the scope small and realistic for eight weeks. This is also constraint C-04.  
  <span dir="rtl">(כדי לשמור על היקף קטן ומציאותי. זה גם אילוץ C-04.)</span>
- **Q:** Is this product already built?  
  **A:** No. This is a proposed planning baseline for the course, not a development commitment.  
  <span dir="rtl">(לא. זו תוכנית לימודית בלבד.)</span>

<div dir="rtl">

## טיפ להצגה

דבר/י לאט בשקף 2 – הוא "מפת הדרכים" של כל המצגת. הצביע/י על חוט העקיבות בתחתית השקף כשאת/ה אומר/ת FR-04.

</div>

---

## English speaking text (same as the script and the speaker notes)

#### Slide 1 — Title (0:20)

> Good morning. We are presenting **Study Planner**, a web app that helps students manage their courses, assignments and deadlines in one place. Today we will not repeat the product idea. Instead, we will show **how we planned the work**: from requirements, to tests, to tasks, to a schedule. Everything you see is a **proposed academic baseline**. It is a planning exercise, not a promise of real development.

#### Slide 2 — Five planning documents, one connected chain (0:55)

> Our plan has **five documents**, and they work as one chain. The **FRD** answers: what must the product do? The **Acceptance Matrix** answers: how do we prove that it works? The **Detailed Backlog** answers: what work do we need to do? **Constraints and Resources** answer: what limits us, and who does what? And finally, the **schedule** answers: when, and in what order? We show the schedule in three views: a Roadmap, a Gantt Chart and a Dependency Map.
>
> Every document uses **IDs**. A requirement, FR, links to tests, AT. Tests link to backlog tasks, B. Backlog tasks link to scheduled work packages, T, and to milestones, M. This is called **traceability**. We will follow one example, **FR-04**, through the whole talk.

#### Slide 3 — FRD (1:15)

> Let's start with the **FRD**, the Functional Requirements Document. We have **twelve functional requirements**, and we gave each one a MoSCoW priority. **Eight are Must**, and together they are our MVP. **Three are Should**, and they come after the MVP. **One is Could**, personal recommendations, and it is deferred.
>
> Here are four examples. **FR-01**: users register and sign in, and only the owner can see the account. **FR-04**: academic import from one supported source, with no duplicates, and without losing the user's own edits. **FR-07**: urgency sorting. Overdue tasks come first, then upcoming deadlines, then tasks with no date. And **FR-10**, deadline reminders, is a Should requirement for after the MVP.
>
> Notice that every requirement describes behaviour that we can **check**. This is important, because every requirement needs a test. Presenter 2 will now show you how we test them.

**Transition to Presenter 2:** "...Presenter 2 will now show you how we test them."
