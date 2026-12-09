# MVP Demo — Presenter 1: Start in seconds

<div dir="rtl">

**הזמן שלך:** 0:00–1:20 (כ-80 שניות)  
**מה על המסך:** שקף 1 (כותרת והבעיה) ← דמו חי: הרשמה ודשבורד ריק  
**מבחני קבלה שמוצגים:** AT-01, AT-18, AT-15

> **המטרה:** להראות שאין חסם כניסה: תוך פחות מדקה הסטודנט בפנים, והפרטיות שלו מוגנת מהרגע הראשון.

> להבין את הרעיונות, לא לשנן. מילים מודגשות בתסריט הן רגע להצביע על המסך.

## המושגים בעברית פשוטה

- **MVP** — הגרסה הקטנה ביותר של המוצר שכבר נותנת ערך אמיתי. אצלנו: כל דרישות ה-Must של ה-FRD שסומנו MVP.
- **כניסה מדומה (Simulated authentication)** — החלטת PM (DEC-23): אין סיסמאות ואין מיילים אמיתיים. בוחרים חשבון דמו או יוצרים חשבון עם שם בדוי. ה-Sessions, ההגנה מ-CSRF והפרדת הנתונים בין משתמשים אמיתיים לגמרי.
- **מדיניות פרטיות (NFR-04)** — לפני שהחשבון נוצר, הסטודנט חייב לסמן "I accept the Privacy Policy". הקישור פותח חלון קופץ שמסביר מה נשמר ולמה. עד שמסמנים את התיבה ומזינים שם תקין, הכפתור Create simulated account מושבת (אפור). האירועים לא מכילים שמות קורסים או מטלות.
- **מבחן קבלה (AT)** — שורה במטריצת הקבלה: פעולה ותוצאה צפויה. AT-01 = הרשמה תקינה, AT-18 = הודעת פרטיות, AT-15 = תוכן הדשבורד ומצב ריק.
- **Empty state** — מסך ריק שמסביר מה לעשות עכשיו, במקום עמוד לבן. חלק מ-FR-04.1.

## מה עושים על המסך (לפי הסדר)

1. שקף 1 על המסך. מדברים כ-25 שניות על הבעיה.
2. עוברים לדפדפן: דף הכניסה (`/signin`). מצביעים על הכותרת "All your courses and deadlines in one place".
3. לוחצים **Create a simulated account** ומקלידים `Demo Student 7`. מצביעים על הכפתור האפור: הוא מושבת עד שמאשרים את המדיניות.
4. לוחצים על הקישור **Privacy Policy**: מדיניות הפרטיות נפתחת בחלון קופץ, לפני שהחשבון קיים.
5. לוחצים **Accept and close** (התיבה **I accept the Privacy Policy** מסומנת והכפתור הופך לכחול), ואז **Create simulated account**.
6. הדשבורד הריק מופיע. מצביעים על הכפתור **Import JSON** ומעבירים את העכבר ל-Presenter 2.

## מה הכי חשוב להעביר

- המסר: **אפס חסם כניסה**. שדה אחד, קליק אחד, והסטודנט בפנים.
- הכניסה המדומה היא **החלטה מודעת** (DEC-23), לא חוסר: לא אוספים פרטים אישיים אמיתיים במוצר אקדמי.
- הפרטיות מגיעה **לפני** החשבון: אי אפשר להירשם בלי לאשר את המדיניות. זה גם PRD (NFR-04) וגם אמון של המשתמש.
- כל פעולה שמראים היא **מבחן קבלה שעובר**. אומרים את מספר ה-AT בקול, בקצרה.

## אם משהו משתבש (Plan B)

- אם ההרשמה נכשלת או שהשרת לא עונה: "הנה אותו שלב מהרצת הבדיקות שלנו", ומציגים את צילום המסך המוכן.
- אם יש הודעת שגיאה על השם: מקלידים שם אחר עם אותיות ומספרים בלבד (בלי @).

**משפט המעבר (באנגלית, בזמן שהבא בתור לוקח את העכבר):** "Presenter 2 will fill this semester in about ten seconds."

</div>

---

## English speaking script

_Lines that start with `>` are spoken; *[brackets]* are actions. Source: `MVP_Demo_Presentation.md`, section 5._

**Slide 1 (0:00–0:25)**

> Hi, we're presenting **Study Planner**. Students keep their courses, assignments and deadlines in many places: Moodle, e-mails, chats, notes. The result is missed deadlines and time lost deciding what to do first. Our MVP fixes that, and we'll show it live: everything you see is working software.

*[Switch to the browser: the sign-in page.]*

**Live (0:25–1:20)**

> This is the start page. It says what the product does: **all your courses and deadlines in one place**, always with a clear next step.
>
> For the academic MVP, sign-in is **simulated**. This was a PM decision (DEC-23), so we never collect real e-mails or passwords.

*[Click **Create a simulated account**. Type "Demo Student 7".]*

*[Click the **Privacy Policy** link: the policy opens in a pop-up.]*

> Registration takes one field. Before any account exists, the student must accept our **Privacy Policy**: what we store, and that analytics never contain their content. Until they accept it, the **Create** button stays disabled. That's acceptance tests **AT-01** and **AT-18**.

*[**Accept and close** (the box is now ticked) → **Create simulated account**.]*

> And we're in. An empty dashboard, with a clear next action (**AT-15**). Now let's add a real semester.

**Hand-over:** "*Presenter 2 will fill this semester in about ten seconds.*"
