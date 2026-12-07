# مكتبة costream للغة APL

مكتبة costream للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `costream`.

## التثبيت

```
عمار مكتبة تحميل costream
```

أو من داخل مشروعك:

```apl
استورد costream
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `costream`، فلازم تكون متسطبة:

```
pip install costream
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 58، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوستريم_بيانات_لودير_جمّع_فيليس_حسب_سوبجيكت` | `costream.data.loader.group_files_by_subject` | دالة |
| `كوستريم_بيانات_لودير_ماك_كسف_لودير` | `costream.data.loader.make_csv_loader` | دالة |
| `كوستريم_بيانات_وتيلس_جلب_يفينت_ستارتس` | `costream.data.utils.get_event_starts` | دالة |
| `كوستريم_بيانات_وتيلس_يكستراكت_ستريمينج_بيانات` | `costream.data.utils.extract_streaming_data` | دالة |
| `كوستريم_سيجمينتاتيون_ترينينج_سيجمينتير_إنشاء_ترينينج_بيانات` | `costream.segmentation.training_segmenter.create_training_data` | دالة |
| `كوستريم_سيجمينتاتيون_جات_يمباكت_فاس_جات` | `costream.segmentation.gate.impact_phase_gate` | دالة |
| `كوستريم_سيجمينتاتيون_ستريمينج_سيجمينتير_بريديكت_نافذة_سكوريس` | `costream.segmentation.streaming_segmenter.predict_window_scores` | دالة |
| `كوستريم_سيجمينتاتيون_ستريمينج_سيجمينتير_جينيرات_منزلق_نوافذ` | `costream.segmentation.streaming_segmenter.generate_sliding_windows` | دالة |
| `كوستريم_سيجمينتاتيون_ستريمينج_سيجمينتير_كومبوت_كونفيدينك_طبّق` | `costream.segmentation.streaming_segmenter.compute_confidence_map` | دالة |
| `كوستريم_سيجمينتاتيون_ستريمينج_سيجمينتير_منزلق_نافذة_ينفيرينك` | `costream.segmentation.streaming_segmenter.sliding_window_inference` | دالة |
| `كوستريم_موديل_سبيكس_جلب_موديل_سبيكس` | `costream.model.specs.get_model_specs` | دالة |
| `كوستريم_موديل_سبيكس_موديل_سبيك` | `costream.model.specs.ModelSpec` | دالة |
| `كوستريم_موديل_كوست_كلاسيفير_كف_كوست_كلاسيفير_CV` | `costream.model.cost_classifier_cv.CostClassifierCV` | دالة |
| `كوستريم_موديل_كوست_كلاسيفير_كف_كوست_كلاسيفير_CV_بريديكت` | `costream.model.cost_classifier_cv.CostClassifierCV.predict` | دالة |
| `كوستريم_موديل_كوست_كلاسيفير_كف_كوست_كلاسيفير_CV_بريديكت_بروبا` | `costream.model.cost_classifier_cv.CostClassifierCV.predict_proba` | دالة |
| `كوستريم_موديل_كوست_كلاسيفير_كف_كوست_كلاسيفير_CV_ضبط_سكور_ريكويست` | `costream.model.cost_classifier_cv.CostClassifierCV.set_score_request` | دالة |
| `كوستريم_موديل_كوست_كلاسيفير_كف_كوست_كلاسيفير_CV_فيت` | `costream.model.cost_classifier_cv.CostClassifierCV.fit` | دالة |
| `كوستريم_موديل_ميتريكس_اجريجات_ميتريكس` | `costream.model.metrics.aggregate_metrics` | دالة |
| `كوستريم_موديل_ميتريكس_ريجيستير` | `costream.model.metrics.register` | دالة |
| `كوستريم_موديل_ميتريكس_كوست_سكور` | `costream.model.metrics.cost_score` | دالة |
| `كوستريم_موديل_ميتريكس_كومبوت_ميتريكس_فروم_كم` | `costream.model.metrics.compute_metrics_from_cm` | دالة |
| `كوستريم_موديل_ميتريكس_متري` | `costream.model.metrics.Metric` | دالة |
| `كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_بروبابيليتي_ذاكرة_مؤقتة` | `costream.evaluation.probability_cache.ProbabilityCache` | دالة |
| `كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_بروبابيليتي_ذاكرة_مؤقتة_بوت` | `costream.evaluation.probability_cache.ProbabilityCache.put` | دالة |
| `كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_بروبابيليتي_ذاكرة_مؤقتة_جلب` | `costream.evaluation.probability_cache.ProbabilityCache.get` | دالة |
| `كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_بروبابيليتي_ذاكرة_مؤقتة_جلب_ور_كومبوت` | `costream.evaluation.probability_cache.ProbabilityCache.get_or_compute` | دالة |
| `كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_بروبابيليتي_ذاكرة_مؤقتة_يملك` | `costream.evaluation.probability_cache.ProbabilityCache.has` | دالة |
| `كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مفتاح` | `costream.evaluation.probability_cache.CacheKey` | دالة |
| `كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مفتاح_ريلباث` | `costream.evaluation.probability_cache.CacheKey.relpath` | دالة |
| `كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_مخزّن_ينتري` | `costream.evaluation.probability_cache.CachedEntry` | دالة |
| `كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_مخزّن_ينتري_كونفيدينك_طبّق` | `costream.evaluation.probability_cache.CachedEntry.confidence_map` | دالة |
| `كوستريم_يفالواتيون_بروبابيليتي_ذاكرة_مؤقتة_مخزّن_ينتري_ه_فول` | `costream.evaluation.probability_cache.CachedEntry.h_full` | دالة |
| `كوستريم_يفالواتيون_بريسيجمينتيد_يفالوات_بريسيجمينتيد` | `costream.evaluation.presegmented.evaluate_presegmented` | دالة |
| `كوستريم_يفالواتيون_تشيكس_اسيرت_ادل_يكسكلوسيون_زون` | `costream.evaluation.checks.assert_adl_exclusion_zone` | دالة |
| `كوستريم_يفالواتيون_تشيكس_اسيرت_جات_ابليد_يدينتيكالي` | `costream.evaluation.checks.assert_gate_applied_identically` | دالة |
| `كوستريم_يفالواتيون_تيستير_ترين_موديلس` | `costream.evaluation.tester.train_models` | دالة |
| `كوستريم_يفالواتيون_تيستير_ريسامبل_ترينينج_بيانات` | `costream.evaluation.tester.resample_training_data` | دالة |
| `كوستريم_يفالواتيون_تيستير_شغّل_يكسبيريمينت` | `costream.evaluation.tester.run_experiment` | دالة |
| `كوستريم_يفالواتيون_تيستير_موديل_سبيك` | `costream.evaluation.tester.ModelSpec` | دالة |
| `كوستريم_يفالواتيون_تيستير_موديل_سبيك_كلون` | `costream.evaluation.tester.ModelSpec.clone` | دالة |
| `كوستريم_يفالواتيون_تيستير_يفالوات_موديلس` | `costream.evaluation.tester.evaluate_models` | دالة |
| `كوستريم_يفالواتيون_فيسواليزاتيون_بلوت_ثريشولد_كورف` | `costream.evaluation.visualization.plot_threshold_curve` | دالة |
| `كوستريم_يفالواتيون_فيسواليزاتيون_بلوت_ديتيكتيون` | `costream.evaluation.visualization.plot_detection` | دالة |
| `كوستريم_يفالواتيون_فيسواليزاتيون_بلوت_كم_كومباريسون` | `costream.evaluation.visualization.plot_cm_comparison` | دالة |
| `كوستريم_يفالواتيون_فيسواليزاتيون_بلوت_كونفيدينك` | `costream.evaluation.visualization.plot_confidence` | دالة |
| `كوستريم_يفالواتيون_فيسواليزاتيون_بلوت_مجمّع_ستاكيد` | `costream.evaluation.visualization.plot_grouped_stacked` | دالة |
| `كوستريم_يفالواتيون_فيسواليزاتيون_ساف_كونفوسيون_ماتريكس` | `costream.evaluation.visualization.save_confusion_matrix` | دالة |
| `كوستريم_يفالواتيون_فيسواليزاتيون_ضبط_ستيل` | `costream.evaluation.visualization.set_style` | دالة |
| `كوستريم_يفالواتيون_فيسواليزاتيون_كريتيكال_فرق` | `costream.evaluation.visualization.critical_difference` | دالة |
| `كوستريم_يفالواتيون_فيسواليزاتيون_متري_بوكس` | `costream.evaluation.visualization.metric_box` | دالة |
| `كوستريم_يفالواتيون_فيسواليزاتيون_متري_جريد` | `costream.evaluation.visualization.metric_grid` | دالة |
| `كوستريم_يفالواتيون_فيسواليزاتيون_نافذة_بار` | `costream.evaluation.visualization.window_bar` | دالة |
| `كوستريم_يفالواتيون_كروس_فاليداتيون_اجريجات_كف_ريسولتس` | `costream.evaluation.cross_validation.aggregate_cv_results` | دالة |
| `كوستريم_يفالواتيون_كروس_فاليداتيون_شغّل_سوبجيكت_كف` | `costream.evaluation.cross_validation.run_subject_cv` | دالة |
| `كوستريم_يفالواتيون_يفينت_ديتيكتيون_جلب_هيغ_كونفيدينك_ريجيونس` | `costream.evaluation.event_detection.get_high_confidence_regions` | دالة |
| `كوستريم_يفالواتيون_يفينت_ديتيكتيون_خطأ_بوسيتيف` | `costream.evaluation.event_detection.FalsePositive` | دالة |
| `كوستريم_يفالواتيون_يفينت_ديتيكتيون_ياو` | `costream.evaluation.event_detection.iou` | دالة |
| `كوستريم_يفالواتيون_يفينت_ديتيكتيون_يفالوات_ريكوردينج` | `costream.evaluation.event_detection.evaluate_recording` | دالة |
