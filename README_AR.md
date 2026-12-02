<div dir="rtl">

# ProofSmith

[![CI](https://github.com/Alqudimi/proofsmith/actions/workflows/ci.yml/badge.svg)](https://github.com/Alqudimi/proofsmith/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://github.com/Alqudimi/proofsmith/blob/main/LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![GitHub stars](https://img.shields.io/github/stars/Alqudimi/proofsmith?style=social)](https://github.com/Alqudimi/proofsmith/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/Alqudimi/proofsmith)](https://github.com/Alqudimi/proofsmith/issues)

**حزم أدلة حتمية قابلة لإعادة التشغيل لتغييرات كود ودمج مدعوم بالذكاء الاصطناعي**

Deterministic, replayable evidence bundles for safer code changes and AI-assisted merges

> بناء وصيانة [Abdulaziz Mohammed Alqudimi](https://github.com/Alqudimi) — Alqudimi Technology · abodx1234freey@gmail.com

---

## جدول المحتويات

- [نظرة عامة](#نظرة-عامة)
- [الميزات الرئيسية](#الميزات-الرئيسية)
- [كيف يعمل](#كيف-يعمل)
- [البدء السريع](#البدء-السريع)
  - [المتطلبات](#المتطلبات)
  - [التثبيت](#التثبيت)
  - [الاستخدام](#الاستخدام)
- [بنية المشروع](#بنية-المشروع)
- [التوثيق](#التوثيق)
- [المساهمة](#المساهمة)
- [الأمان](#الأمان)
- [الترخيص](#الترخيص)
- [الدعم](#الدعم)

## نظرة عامة

Turn a diff into evidence: ProofSmith is a deterministic, local-first verification harness for code changes produced by humans or AI — runs checks, freezes results into replayable evidence bundles.

**ProofSmith** أحد مشاريع مجموعة [Alqudimi](https://github.com/Alqudimi?tab=repositories) — ذكاء اصطناعي، معالجة لغة عربية، أدوات مطورين، وهندسة قائمة على الأدلة. هذا المستودع يخدم مجال **agent-infra** وهو من نوع **library**.

**التقنيات المستخدمة:** TypeScript · Node.js

## الميزات الرئيسية

- تشغيل تحقق حتمي فوق الـdiff (بناء، اختبار، تنسيق، فحوص مخصصة)
- حزم أدلة قابلة لإعادة التشغيل: يمكن لأي أحد التحقق مجدداً
- محلي أولاً: لا يترك كودك جهازك
- مصمم للتغييرات المدعومة بالذكاء الاصطناعي التي يجب أن تثبت نفسها
- خط CI مدمج

## كيف يعمل

A manifest declares checks; the harness executes them deterministically (pinned env, fixed seeds), records outputs with hashes, and freezes everything into a signed bundle others can replay.

## البدء السريع

### المتطلبات

- بايثون 3.10 أو أحدث
- أداة pip (تأتي مع بايثون)

### التثبيت

```bash
npm install
npm run build
```

### الاستخدام

```bash
npm test
```

## بنية المشروع

| المسار | الغرض |
|---|---|
| `src/` | Harness and bundle format |
| `tests/` | Test suite |
| `.github/workflows/ci.yml` | CI |

## التوثيق

| المستند | اللغة | الغرض |
|---|---|---|
| [README_AR.md](README_AR.md) | العربية | هذا الملف — الدليل العربي الشامل |
| [README.md](README.md) | English | Project overview in English |
| [docs/GUIDE_AR.md](docs/GUIDE_AR.md) | العربية | الدليل الكامل خطوة بخطوة |
| [docs/GUIDE.md](docs/GUIDE.md) | English | Complete step-by-step guide |
| [docs/FAQ.md](docs/FAQ.md) | عربي + English | الأسئلة الشائعة |
| [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) | عربي + English | حل المشاكل الشائعة |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | English | تصميم النظام |
| [docs/SETUP.md](docs/SETUP.md) | English | التهيئة التفصيلية |
| [CONTRIBUTING.md](CONTRIBUTING.md) | English | دليل المساهمة |
| [SECURITY.md](SECURITY.md) | English | سياسة الأمان |

## المساهمة

المساهمات مرحب بها! اقرأ [CONTRIBUTING.md](CONTRIBUTING.md) لمعرفة سير العمل والمعايير. نُقدّر بشكل خاص مساهمات التوثيق بالعربية والإنجليزية معاً.

1. اعمل Fork للمستودع
2. أنشئ فرعاً (`git checkout -b feature/amazing`)
3. ارفع تغييراتك (`git commit -m "إضافة: ميزة رائعة"`)
4. ادفع الفرع (`git push origin feature/amazing`)
5. افتح Pull Request

## الأمان

وجدت مشكلة أمنية؟ اقرأ [SECURITY.md](SECURITY.md) — أبلغ عنها بشكل خاص فقط، وليس عبر المشاكل العامة.

## الترخيص

مرخص بموجب **رخصة MIT** — راجع [LICENSE](LICENSE) للنص الكامل.

```
MIT License — Copyright (c) 2026 Abdulaziz Mohammed Alqudimi
```

## الدعم

- 📖 راجع [التوثيق](#التوثيق) و[الأسئلة الشائعة](docs/FAQ.md) أولاً
- 🐛 [افتح مشكلة](../../issues/new/choose) للأخطاء أو طلبات الميزات
- 📧 راسل المشرف: abodx1234freey@gmail.com
- ⭐ امنح المستودع نجمة إذا ساعدك

---

**[⬆ العودة للأعلى](#readme)**

صُنع بـ ❤️ بواسطة [Abdulaziz Mohammed Alqudimi](https://github.com/Alqudimi) · [Alqudimi Technology](https://github.com/Alqudimi)

</div>
