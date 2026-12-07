"""مولّد تلقائياً — مكتبة costream لـ APL.

مكتبة costream للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية costream، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COSTREAM_FUNCS = {
    "كوستريم_بيانات_لودير_جمّع_فيليس_حسب_سوبجيكت": "costream.data.loader.group_files_by_subject",
    "كوستريم_بيانات_لودير_ماك_كسف_لودير": "costream.data.loader.make_csv_loader",
    "كوستريم_بيانات_وتيلس_جلب_يفينت_ستارتس": "costream.data.utils.get_event_starts",
    "كوستريم_بيانات_وتيلس_يكستراكت_ستريمينج_بيانات": "costream.data.utils.extract_streaming_data",
    "كوستريم_سيجمينتاتيون_ترينينج_سيجمينتير_إنشاء_ترينينج_بيانات": "costream.segmentation.training_segmenter.create_training_data",
    "كوستريم_سيجمينتاتيون_جات_يمباكت_فاس_جات": "costream.segmentation.gate.impact_phase_gate",
    "كوستريم_سيجمينتاتيون_ستريمينج_سيجمينتير_بريديكت_نافذة_سكوريس": "costream.segmentation.streaming_segmenter.predict_window_scores",
    "كوستريم_سيجمينتاتيون_ستريمينج_سيجمينتير_جينيرات_منزلق_نوافذ": "costream.segmentation.streaming_segmenter.generate_sliding_windows",
    "كوستريم_سيجمينتاتيون_ستريمينج_سيجمينتير_كومبوت_كونفيدينك_طبّق": "costream.segmentation.streaming_segmenter.compute_confidence_map",
    "كوستريم_سيجمينتاتيون_ستريمينج_سيجمينتير_منزلق_نافذة_ينفيرينك": "costream.segmentation.streaming_segmenter.sliding_window_inference",
    "كوستريم_موديل_سبيكس_جلب_موديل_سبيكس": "costream.model.specs.get_model_specs",
    "كوستريم_موديل_سبيكس_موديل_سبيك": "costream.model.specs.ModelSpec",
    "كوستريم_موديل_كوست_كلاسيفير_كف_كوست_كلاسيفير_CV": "costream.model.cost_classifier_cv.CostClassifierCV",
    "كوستريم_موديل_كوست_كلاسيفير_كف_كوست_كلاسيفير_CV_بريديكت": "costream.model.cost_classifier_cv.CostClassifierCV.predict",
    "كوستريم_موديل_كوست_كلاسيفير_كف_كوست_كلاسيفير_CV_بريديكت_بروبا": "costream.model.cost_classifier_cv.CostClassifierCV.predict_proba",
    "كوستريم_موديل_كوست_كلاسيفير_كف_كوست_كلاسيفير_CV_ضبط_سكور_ريكويست": "costream.model.cost_classifier_cv.CostClassifierCV.set_score_request",
    "كوستريم_موديل_كوست_كلاسيفير_كف_كوست_كلاسيفير_CV_فيت": "costream.model.cost_classifier_cv.CostClassifierCV.fit",
    "كوستريم_موديل_ميتريكس_اجريجات_ميتريكس": "costream.model.metrics.aggregate_metrics",
    "كوستريم_موديل_ميتريكس_ريجيستير": "costream.model.metrics.register",
    "كوستريم_موديل_ميتريكس_كوست_سكور": "costream.model.metrics.cost_score",
    "كوستريم_موديل_ميتريكس_كومبوت_ميتريكس_فروم_كم": "costream.model.metrics.compute_metrics_from_cm",
    "كوستريم_موديل_ميتريكس_متري": "costream.model.metrics.Metric",
    "كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_بروبابيليتي_ذاكرة_مؤقتة": "costream.evaluation.probability_cache.ProbabilityCache",
    "كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_بروبابيليتي_ذاكرة_مؤقتة_بوت": "costream.evaluation.probability_cache.ProbabilityCache.put",
    "كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_بروبابيليتي_ذاكرة_مؤقتة_جلب": "costream.evaluation.probability_cache.ProbabilityCache.get",
    "كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_بروبابيليتي_ذاكرة_مؤقتة_جلب_ور_كومبوت": "costream.evaluation.probability_cache.ProbabilityCache.get_or_compute",
    "كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_بروبابيليتي_ذاكرة_مؤقتة_يملك": "costream.evaluation.probability_cache.ProbabilityCache.has",
    "كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مفتاح": "costream.evaluation.probability_cache.CacheKey",
    "كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مفتاح_ريلباث": "costream.evaluation.probability_cache.CacheKey.relpath",
    "كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_مخزّن_ينتري": "costream.evaluation.probability_cache.CachedEntry",
    "كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_مخزّن_ينتري_كونفيدينك_طبّق": "costream.evaluation.probability_cache.CachedEntry.confidence_map",
    "كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_مخزّن_ينتري_ه_فول": "costream.evaluation.probability_cache.CachedEntry.h_full",
    "كوستريم_يفالواتيون_بريسيجمينتيد_يفالوات_بريسيجمينتيد": "costream.evaluation.presegmented.evaluate_presegmented",
    "كوستريم_يفالواتيون_تشيكس_اسيرت_ادل_يكسكلوسيون_زون": "costream.evaluation.checks.assert_adl_exclusion_zone",
    "كوستريم_يفالواتيون_تشيكس_اسيرت_جات_ابليد_يدينتيكالي": "costream.evaluation.checks.assert_gate_applied_identically",
    "كوستريم_يفالواتيون_تيستير_ترين_موديلس": "costream.evaluation.tester.train_models",
    "كوستريم_يفالواتيون_تيستير_ريسامبل_ترينينج_بيانات": "costream.evaluation.tester.resample_training_data",
    "كوستريم_يفالواتيون_تيستير_شغّل_يكسبيريمينت": "costream.evaluation.tester.run_experiment",
    "كوستريم_يفالواتيون_تيستير_موديل_سبيك": "costream.evaluation.tester.ModelSpec",
    "كوستريم_يفالواتيون_تيستير_موديل_سبيك_كلون": "costream.evaluation.tester.ModelSpec.clone",
    "كوستريم_يفالواتيون_تيستير_يفالوات_موديلس": "costream.evaluation.tester.evaluate_models",
    "كوستريم_يفالواتيون_فيسواليزاتيون_بلوت_ثريشولد_كورف": "costream.evaluation.visualization.plot_threshold_curve",
    "كوستريم_يفالواتيون_فيسواليزاتيون_بلوت_ديتيكتيون": "costream.evaluation.visualization.plot_detection",
    "كوستريم_يفالواتيون_فيسواليزاتيون_بلوت_كم_كومباريسون": "costream.evaluation.visualization.plot_cm_comparison",
    "كوستريم_يفالواتيون_فيسواليزاتيون_بلوت_كونفيدينك": "costream.evaluation.visualization.plot_confidence",
    "كوستريم_يفالواتيون_فيسواليزاتيون_بلوت_مجمّع_ستاكيد": "costream.evaluation.visualization.plot_grouped_stacked",
    "كوستريم_يفالواتيون_فيسواليزاتيون_ساف_كونفوسيون_ماتريكس": "costream.evaluation.visualization.save_confusion_matrix",
    "كوستريم_يفالواتيون_فيسواليزاتيون_ضبط_ستيل": "costream.evaluation.visualization.set_style",
    "كوستريم_يفالواتيون_فيسواليزاتيون_كريتيكال_فرق": "costream.evaluation.visualization.critical_difference",
    "كوستريم_يفالواتيون_فيسواليزاتيون_متري_بوكس": "costream.evaluation.visualization.metric_box",
    "كوستريم_يفالواتيون_فيسواليزاتيون_متري_جريد": "costream.evaluation.visualization.metric_grid",
    "كوستريم_يفالواتيون_فيسواليزاتيون_نافذة_بار": "costream.evaluation.visualization.window_bar",
    "كوستريم_يفالواتيون_كروس_فاليداتيون_اجريجات_كف_ريسولتس": "costream.evaluation.cross_validation.aggregate_cv_results",
    "كوستريم_يفالواتيون_كروس_فاليداتيون_شغّل_سوبجيكت_كف": "costream.evaluation.cross_validation.run_subject_cv",
    "كوستريم_يفالواتيون_يفينت_ديتيكتيون_جلب_هيغ_كونفيدينك_ريجيونس": "costream.evaluation.event_detection.get_high_confidence_regions",
    "كوستريم_يفالواتيون_يفينت_ديتيكتيون_خطأ_بوسيتيف": "costream.evaluation.event_detection.FalsePositive",
    "كوستريم_يفالواتيون_يفينت_ديتيكتيون_ياو": "costream.evaluation.event_detection.iou",
    "كوستريم_يفالواتيون_يفينت_ديتيكتيون_يفالوات_ريكوردينج": "costream.evaluation.event_detection.evaluate_recording",
}

COSTREAM_CONSTS = {
}

IMPORT_MODULES = ['costream', 'costream.data.loader', 'costream.data.utils', 'costream.evaluation.checks', 'costream.evaluation.cross_validation', 'costream.evaluation.event_detection', 'costream.evaluation.presegmented', 'costream.evaluation.probability_cache', 'costream.evaluation.tester', 'costream.evaluation.visualization', 'costream.model.cost_classifier_cv', 'costream.model.metrics', 'costream.model.specs', 'costream.segmentation.gate', 'costream.segmentation.streaming_segmenter', 'costream.segmentation.training_segmenter']
IMPORT_CHECK = r"(?<![\w.])(?:costream)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COSTREAM_HELP = [
    "# costream - مكتبة costream للغة APL",
]

_COSTREAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _costream_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COSTREAM_CONSTS:
        return COSTREAM_CONSTS[word]
    if word in COSTREAM_FUNCS:
        return COSTREAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COSTREAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COSTREAM_TOKEN.sub(_costream_replace, text)
