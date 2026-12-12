---
name: kids-pipeline-stickman
description: "إزاي نستخدم ستوديو الستيك مان (pipelines/stickman) لإنتاج فيديو أطفال: الأوامر بالترتيب، والقواعد اللي لازم تتعدّل للأطفال. حمّله لما تنتج فيديو بشخصية ستيك مان ورسم بالكود."
---
# خط إنتاج الستيك مان للأطفال

المصدر: `pipelines/stickman/` (نسخة من `moaazroushdy/studio-stick-man-wow`، الإصدار في `pipelines/UPSTREAM.md`). اقرا `pipelines/stickman/AGENTS.md` الأول: هو المرجع للأوامر.

## ١. الخطوات بالترتيب (من AGENTS.md)
| # | الأمر | بيعدّي لما |
|---|---|---|
| ١ | `python3 build/deconstruct.py --mp4 <ref>.mp4 --id <id> --scaffold-spec build/specs/<film>.spec.json --film <film>` | يطلع `profiles/<id>.json` |
| ٢ | `python3 build/plan.py --film <film> --idea "..." --hook "..." --source-video <id> --source-views <n> --source-structure "..." --cite <skill>/L<n>` | يتكتب plan بمصدر مقاس |
| ٣ | اكتب `build/specs/<film>.spec.json` (`skills/scene-description`) | كل لقطة فيها كل الأرقام |
| ٤ | `python3 build/spec_check.py --spec ... --profile ... --script ...` | ٠ أخطاء |
| ٥ | `python3 build/<film>.py --lang ar` | يطلع `out/<film>_ar.mp4` |
| ٦ | `python3 build/motion_qa.py out/<film>.mp4 --strip` | ٠ أخطاء حركة، وتبص على الـ strip |
| ٧ | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` | exit 0 |

شغّل الأوامر من جوه `pipelines/stickman/`.

## ٢. الخطوة الجديدة قبل الكل: `kids_gate`
قبل الخطوة ١، افحص الـ spec بتاعك: `python3 tools/kids_gate.py <spec>`. بيحمي من أخطاء الأطفال (لقطة طويلة، مفيش سكتة، وميض...). مفيش حاجة في الـ stickman gate بتعرف تفحص ده.

## ٣. قانون المرجع المقاس (مهم)
الـ pipeline **بيرفض** أي فكرة من غير فيديو مرجعي مقاس (`build/plan.py`). ده معناه:
1. اختار فيديو من `research/videos.md` (مثلاً أغنية عد أو ألوان).
2. نزّله بطريقة مسموح بها، وقيّسه بـ `deconstruct.py` (طول، قطعات، طاقة الحركة...).
3. الفيديو بتاعك بيتبني على **شكل** المرجع، مش محتواه. (الـ stickman بيقول: "the shape is reused, the content is ours".)
المثال في `examples/worked-scene` لسه **ما اتقاسش** على مرجع. ده شغل ناقص (`research/UNVERIFIED.md`).

## ٤. قواعد الستيك مان اللي **تتعدل** للأطفال
الستيك مان اتبنى لـ Shorts للكبار. بعض قواعده في `skills/studio-standard` مش مناسبة للأطفال. **ما عدّلناش الكود الأصلي.** دي قايمة للمراجعة، والتعديل الفعلي قرارك:

| قاعدة الستيك مان | للأطفال |
|---|---|
| "Principal picture progresses at least every 2.5 seconds" | تمام للـ ٣-٦ (قريب من حدّنا ٤ث)، بس **ما تقطعش أسرع من ثانية**: الطفل مش هيلحق |
| "Sound: at least one deliberate silence before the turn" | **ممتاز**، ده نفس لحظة السؤال |
| "Captions mandatory, 42px+" | الأطفال الصغار ما بيقروش: الكابشن للأهل، الصوت أهم. خليه قصير |
| طول ≤ ٣٠ ثانية (Shorts) | للأطفال ممكن ٣-٥ دقايق. الـ `2d-documentary` (16:9) أقرب للطويل، بس مصمم لوثائقي مش للأطفال |
| قياس "retention" | ما نحسّنش ضد "أطول مشاهدة". `kids-safety-and-ethics` |

## ٥. الشخصية
- استخدم `skills/character-design` و`drawing-and-colour` و`movement-and-animation` للشخصية.
- **كبّر الراس** وسيب الملامح بتتحرك. الـ engine بيبني **silhouette** مليان (`cmplib.solid_figure()`). مش stick رفيع. بس برضه تأكد من النتيجة بالبصر.
- ثبّت الشخصية: اسم، قبعة، لون، مواصفات في `character` جوه الـ spec.

## ٦. الصوت
- الـ `audio-library/starter` فيه أصوات CC0 بسيطة (click, thud, step, confirm) وbed بـ ١٢٠ BPM. دي بداية، مش موسيقى أطفال كاملة.
- بـ `skills/audio-synthesis-foley` تقدر تولّد مؤثرات بالكود.
- اللغة العربية: الـ engine بيستخدم Noto Sans Arabic (موجود في `fonts/`).

## ٧. لو الـ pipeline ما اشتغلتش
- `python3 studio doctor` بيفحص الجهاز. **في النسخة الأصلية بتفشل خطوة "library manifest" (digest مش متطابق)**، حصل نفس الشيء على الريبو الأصلي. ده خطأ في الأصل، مش في دمجنا. الباقي بيعدّي. صلّحه بإعادة بناء الـ manifest (`skills/build_manifest.py`) لو عايز.
- المتطلبات: `requirements.txt` (Python 3, numpy, Pillow, ffmpeg). مفيش GPU ولا API key بحسب README الأصل.
