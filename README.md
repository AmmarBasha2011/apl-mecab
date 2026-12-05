# مكتبة mecab للغة APL

مكتبة MeCab للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `MeCab`.

## التثبيت

```
عمار مكتبة تحميل mecab
```

أو من داخل مشروعك:

```apl
استورد MeCab
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `MeCab`، فلازم تكون متسطبة:

```
pip install mecab
```

## الكلمات اللي بتضيفها

**83 عنصراً عربياً** (الدوال: 64، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مي_كاب_تاجير` | `MeCab.Tagger` | دالة |
| `مي_كاب_تاجير_التالي` | `MeCab.Tagger.next` | دالة |
| `مي_كاب_تاجير_التالي_نود` | `MeCab.Tagger.nextNode` | دالة |
| `مي_كاب_تاجير_بارتيال` | `MeCab.Tagger.partial` | دالة |
| `مي_كاب_تاجير_بارس` | `MeCab.Tagger.parse` | دالة |
| `مي_كاب_تاجير_بارس_N_بيست` | `MeCab.Tagger.parseNBest` | دالة |
| `مي_كاب_تاجير_بارس_N_بيست_ينيت` | `MeCab.Tagger.parseNBestInit` | دالة |
| `مي_كاب_تاجير_بارس_إلى_نص` | `MeCab.Tagger.parseToString` | دالة |
| `مي_كاب_تاجير_بارس_إلى_نود` | `MeCab.Tagger.parseToNode` | دالة |
| `مي_كاب_تاجير_ثيتا` | `MeCab.Tagger.theta` | دالة |
| `مي_كاب_تاجير_ديكتيوناري_معلومات` | `MeCab.Tagger.dictionary_info` | دالة |
| `مي_كاب_تاجير_ريكويست_نوع` | `MeCab.Tagger.request_type` | دالة |
| `مي_كاب_تاجير_ضبط_بارتيال` | `MeCab.Tagger.set_partial` | دالة |
| `مي_كاب_تاجير_ضبط_ثيتا` | `MeCab.Tagger.set_theta` | دالة |
| `مي_كاب_تاجير_ضبط_ريكويست_نوع` | `MeCab.Tagger.set_request_type` | دالة |
| `مي_كاب_تاجير_ضبط_كل_مورفس` | `MeCab.Tagger.set_all_morphs` | دالة |
| `مي_كاب_تاجير_ضبط_لاتيك_ليفيل` | `MeCab.Tagger.set_lattice_level` | دالة |
| `مي_كاب_تاجير_فورمات_نود` | `MeCab.Tagger.formatNode` | دالة |
| `مي_كاب_تاجير_فيرسيون` | `MeCab.Tagger.version` | دالة |
| `مي_كاب_تاجير_كل_مورفس` | `MeCab.Tagger.all_morphs` | دالة |
| `مي_كاب_تاجير_لاتيك_ليفيل` | `MeCab.Tagger.lattice_level` | دالة |
| `مي_كاب_تاجير_وهات` | `MeCab.Tagger.what` | دالة |
| `مي_كاب_ديكتيوناري_معلومات` | `MeCab.DictionaryInfo` | دالة |
| `مي_كاب_لاتيك` | `MeCab.Lattice` | دالة |
| `مي_كاب_لاتيك_Z` | `MeCab.Lattice.Z` | دالة |
| `مي_كاب_لاتيك_أضف_ريكويست_نوع` | `MeCab.Lattice.add_request_type` | دالة |
| `مي_كاب_لاتيك_إلى_نص` | `MeCab.Lattice.toString` | دالة |
| `مي_كاب_لاتيك_احذف_ريكويست_نوع` | `MeCab.Lattice.remove_request_type` | دالة |
| `مي_كاب_لاتيك_التالي` | `MeCab.Lattice.next` | دالة |
| `مي_كاب_لاتيك_امسح` | `MeCab.Lattice.clear` | دالة |
| `مي_كاب_لاتيك_باونداري_كونسترينت` | `MeCab.Lattice.boundary_constraint` | دالة |
| `مي_كاب_لاتيك_بداية_نوديس` | `MeCab.Lattice.begin_nodes` | دالة |
| `مي_كاب_لاتيك_بوس_نود` | `MeCab.Lattice.bos_node` | دالة |
| `مي_كاب_لاتيك_ثيتا` | `MeCab.Lattice.theta` | دالة |
| `مي_كاب_لاتيك_جديد_نود` | `MeCab.Lattice.newNode` | دالة |
| `مي_كاب_لاتيك_حجم` | `MeCab.Lattice.size` | دالة |
| `مي_كاب_لاتيك_ريكويست_نوع` | `MeCab.Lattice.request_type` | دالة |
| `مي_كاب_لاتيك_سينتينك` | `MeCab.Lattice.sentence` | دالة |
| `مي_كاب_لاتيك_ضبط_Z` | `MeCab.Lattice.set_Z` | دالة |
| `مي_كاب_لاتيك_ضبط_باونداري_كونسترينت` | `MeCab.Lattice.set_boundary_constraint` | دالة |
| `مي_كاب_لاتيك_ضبط_ثيتا` | `MeCab.Lattice.set_theta` | دالة |
| `مي_كاب_لاتيك_ضبط_ريكويست_نوع` | `MeCab.Lattice.set_request_type` | دالة |
| `مي_كاب_لاتيك_ضبط_سينتينك` | `MeCab.Lattice.set_sentence` | دالة |
| `مي_كاب_لاتيك_ضبط_فيتور_كونسترينت` | `MeCab.Lattice.set_feature_constraint` | دالة |
| `مي_كاب_لاتيك_ضبط_نتيجة` | `MeCab.Lattice.set_result` | دالة |
| `مي_كاب_لاتيك_ضبط_وهات` | `MeCab.Lattice.set_what` | دالة |
| `مي_كاب_لاتيك_فيتور_كونسترينت` | `MeCab.Lattice.feature_constraint` | دالة |
| `مي_كاب_لاتيك_نهاية_نوديس` | `MeCab.Lattice.end_nodes` | دالة |
| `مي_كاب_لاتيك_هل_افيلابل` | `MeCab.Lattice.is_available` | دالة |
| `مي_كاب_لاتيك_وهات` | `MeCab.Lattice.what` | دالة |
| `مي_كاب_لاتيك_يملك_ريكويست_نوع` | `MeCab.Lattice.has_request_type` | دالة |
| `مي_كاب_لاتيك_يملك_كونسترينت` | `MeCab.Lattice.has_constraint` | دالة |
| `مي_كاب_لاتيك_ينوم_N_بيست_اس_نص` | `MeCab.Lattice.enumNBestAsString` | دالة |
| `مي_كاب_لاتيك_يوس_نود` | `MeCab.Lattice.eos_node` | دالة |
| `مي_كاب_مسار` | `MeCab.Path` | دالة |
| `مي_كاب_موديل` | `MeCab.Model` | دالة |
| `مي_كاب_موديل_إنشاء_تاجير` | `MeCab.Model.createTagger` | دالة |
| `مي_كاب_موديل_إنشاء_لاتيك` | `MeCab.Model.createLattice` | دالة |
| `مي_كاب_موديل_ترانسيتيون_كوست` | `MeCab.Model.transition_cost` | دالة |
| `مي_كاب_موديل_ديكتيوناري_معلومات` | `MeCab.Model.dictionary_info` | دالة |
| `مي_كاب_موديل_سواب` | `MeCab.Model.swap` | دالة |
| `مي_كاب_موديل_فيرسيون` | `MeCab.Model.version` | دالة |
| `مي_كاب_موديل_لوكوب` | `MeCab.Model.lookup` | دالة |
| `مي_كاب_نود` | `MeCab.Node` | دالة |
| `مي_كاب_MECAB_ALL_مورفس` | `MeCab.MECAB_ALL_MORPHS` | ثابت |
| `مي_كاب_MECAB_ANY_باونداري` | `MeCab.MECAB_ANY_BOUNDARY` | ثابت |
| `مي_كاب_MECAB_BOS_NODE` | `MeCab.MECAB_BOS_NODE` | ثابت |
| `مي_كاب_MECAB_EON_NODE` | `MeCab.MECAB_EON_NODE` | ثابت |
| `مي_كاب_MECAB_EOS_NODE` | `MeCab.MECAB_EOS_NODE` | ثابت |
| `مي_كاب_MECAB_NBEST` | `MeCab.MECAB_NBEST` | ثابت |
| `مي_كاب_MECAB_NOR_NODE` | `MeCab.MECAB_NOR_NODE` | ثابت |
| `مي_كاب_MECAB_ONE_BEST` | `MeCab.MECAB_ONE_BEST` | ثابت |
| `مي_كاب_MECAB_SYS_DIC` | `MeCab.MECAB_SYS_DIC` | ثابت |
| `مي_كاب_MECAB_TOKEN_باونداري` | `MeCab.MECAB_TOKEN_BOUNDARY` | ثابت |
| `مي_كاب_MECAB_UNK_DIC` | `MeCab.MECAB_UNK_DIC` | ثابت |
| `مي_كاب_MECAB_UNK_NODE` | `MeCab.MECAB_UNK_NODE` | ثابت |
| `مي_كاب_MECAB_USR_DIC` | `MeCab.MECAB_USR_DIC` | ثابت |
| `مي_كاب_MECAB_التيرناتيف` | `MeCab.MECAB_ALTERNATIVE` | ثابت |
| `مي_كاب_MECAB_الوكات_سينتينك` | `MeCab.MECAB_ALLOCATE_SENTENCE` | ثابت |
| `مي_كاب_MECAB_بارتيال` | `MeCab.MECAB_PARTIAL` | ثابت |
| `مي_كاب_MECAB_مارجينال_PROB` | `MeCab.MECAB_MARGINAL_PROB` | ثابت |
| `مي_كاب_MECAB_ينسيد_TOKEN` | `MeCab.MECAB_INSIDE_TOKEN` | ثابت |
| `مي_كاب_فيرسيون` | `MeCab.VERSION` | ثابت |
