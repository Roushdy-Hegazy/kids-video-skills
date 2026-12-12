# من فين جت الـ pipelines

الاتنين اتنسخوا **كما هم** (من غير تعديل كود) في ١٢ ديسمبر ٢٠٢٦.

| المجلد | الأصل | الـ commit | اللي اتنسخ | اللي ما اتنسخش |
|---|---|---|---|---|
| `stickman/` | https://github.com/moaazroushdy/studio-stick-man-wow | `1b082395fb33820856ce8c6fbf829ddbfdafa3e3` | skills, workflows, engine, build, agents, audio-library, fonts, studio, teardowns, profiles, gate.py, measure.py، والـ README/AGENTS/INDEX | `out/` (٤٢MB، أفلام جاهزة)، `docs/` (٣.٥MB صور)، `ref/`، `site/`، `index.html` |
| `closa/` | https://github.com/moaazroushdy/closa-shorts-line | `7c6613c677136fa34b3844d0a2f7d893db8dd7a7` | README, SKILL.md, pipeline, references, workflows | `assets/` (صورتين مثال) |

## ملاحظات مهمة
1. **الأصل المطلوب `closa-studio` مش موجود** (GitHub رجّع 404 باسم moaazroushdy/closa-studio). استخدمنا `closa-shorts-line`. لو ريبو تاني هو المقصود، يتضاف هنا.
2. الريبوهات الأصلية اتغيّرت ممكن بعد النسخ. للتحديث، قارن بالـ commit فوق.
3. **الترخيص:** الـ stickman بيقول في `LICENCES.md` إن مفيش ترخيص كود لحد دلوقتي (الصوت CC0، الخطوط SIL/Bitstream). ما فيش ملف ترخيص في Closa اتأكدنا منه. لما بتدمج، اتأكد من صاحب الريبو (moaazroushdy) إنه موافق على النسخ والنشر العام.
4. **`python3 studio doctor` من جوه `pipelines/stickman/`** بيعدّي كل الفحوصات ماعدا "library manifest" (digest مش متطابق: manifest `34c42d743630` مقابل disk `6a9f5432d8c6`). **نفس النتيجة على الريبو الأصلي**، فده مش من الدمج. ومعنى "FAIL" في الأداة: "Nothing renders until they pass". يعني الـ render هيحتاج إعادة بناء الـ manifest أو تجاهل الخطوة. ما صلّحناش ده.
5. **ما شغّلناش render ولا `make_film_v2.py`** هنا.
6. المسارات جوه الأكواد نسبية لجذر كل pipeline، فشغّل الأوامر من جوه `pipelines/stickman/` أو `pipelines/closa/`.
