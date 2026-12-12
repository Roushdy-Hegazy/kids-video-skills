# حقيبة مهارات فيديو الأطفال (kids-video-skills)

مجموعة **skills** عربية لصناعة فيديوهات أطفال مشدودة من أول ثانية لآخر فيديو في السلسلة، مبنية على بحث موثّق، ومدموجة مع خطّي الإنتاج:
- **الستيك مان** (`moaazroushdy/studio-stick-man-wow`): رسم وحركة بالكود.
- **Closa** (`moaazroushdy/closa-shorts-line`): صور مولّدة بشخصية ثابتة.

> English pointer: [README.en.md](README.en.md)

## ابدأ منين
1. اقرا [`skills/kids-idea-to-video-checklist`](skills/kids-idea-to-video-checklist/SKILL.md): قايمة من الفكرة للفيديو.
2. شوف المثال الجاهز: [`examples/worked-scene`](examples/worked-scene/README.md) ← «بيبو بيعد البالونات» (٢٥ث، ٣-٦ سنين) بالـ spec والـ storyboard والسكريبت.
3. افحص أي spec: `python3 tools/kids_gate.py <spec.json>`.

![storyboard](examples/worked-scene/storyboard.png)

## إيه جوه
| المجلد | المحتوى |
|---|---|
| `skills/` | ٩ skills: انتباه وسن، قصة وخطاف، تصميم بصري، صوت وموسيقى، أمان وأخلاق، خط الستيك مان، خط Closa، بوابة الجودة، قايمة الإنتاج |
| `research/` | **١٠ كتب، ١٠ شخصيات، ١٠ قنوات، ١٠ فيديوهات ناجحة**، والدراسات، وملف `UNVERIFIED.md` بالفجوات |
| `examples/worked-scene/` | مثال كامل مفحوص |
| `tools/kids_gate.py` + `rules/kids_rules.json` + `tests/` | فحص رقمي للـ spec (١٠ اختبارات) |
| `pipelines/stickman/`, `pipelines/closa/` | نسخة من الخطّين (المصدر والـ commit في `pipelines/UPSTREAM.md`) |

## علامات الثقة (مهم)
كل قاعدة في الـ skills معلّمة:
- **[مصدر]**: مثبتة بدراسة أو إرشاد رسمي مفتوح الرابط في `research/studies.md` (AAP, WHO, Blue's Clues, Kuhl, Hirsh-Pasek, WCAG...).
- **[ممارسة]**: قاعدة تشغيل مبدئية من خبرة الصناعة. **جرّبها وقِسها.**
- **[فرضية]**: تخمين معقول لسه ما اتجرّبش.

**الأرقام زي طول اللقطة (٤ث للـ٣-٦ و٦ث للـ٦-١٠) مش من دراسة.** ما لقيناش رقم مثبت. هي نقطة بداية.

## اللي لسه ناقص (بصراحة)
اقرا [`research/UNVERIFIED.md`](research/UNVERIFIED.md). باختصار:
- ما اتعملش render لفيديو فعلي، ولا اختبار على أطفال.
- الفيديوهات العشرة ما اتحلّلتش لقطة بلقطة.
- محتاج موسيقى مرخصة وصوت راوي، وشخصية أطفال (Lamis في Closa ست بالغة مش للأطفال).
- الستيك مان بيطلب فيديو مرجعي مقاس، والمثال ما اتقاسش على مرجع.
- أصل `closa-studio` مش موجود، استخدمنا `closa-shorts-line`.

## تشغيل الفحص
```bash
python3 tools/kids_gate.py examples/worked-scene/scene.spec.json   # PASSED
python3 tests/test_kids_gate.py                                    # 10 tests passed
python3 examples/worked-scene/make_storyboard.py                   # يعيد رسم الـ storyboard (Pillow)
```

## الترخيص
الكود والنصوص اللي كتبناها هنا: **لسه ما اتحدّدش ترخيص** (صاحب الريبو يقرر). المجلدات في `pipelines/` من ريبوهات مواقعها في `pipelines/UPSTREAM.md` وليها شروطها (`pipelines/stickman/LICENCES.md`). الأعمال المذكورة في `research/` ملك أصحابها وبنربط لها بس.
