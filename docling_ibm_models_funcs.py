"""مولّد تلقائياً — مكتبة docling_ibm_models لـ APL.

مكتبة docling_ibm_models للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docling_ibm_models، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCLING_IBM_MODELS_FUNCS = {
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_ترانسفورمس_ريسيز": "docling_ibm_models.tableformer.data_management.transforms.Resize",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_ترانسفورمس_نورماليز": "docling_ibm_models.tableformer.data_management.transforms.Normalize",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_TF_بريديكتور": "docling_ibm_models.tableformer.data_management.tf_predictor.TFPredictor",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_TF_بريديكتور_باج_كوردس_إلى_تابل_كوردس": "docling_ibm_models.tableformer.data_management.tf_predictor.TFPredictor.page_coords_to_table_coords",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_TF_بريديكتور_بريديكت": "docling_ibm_models.tableformer.data_management.tf_predictor.TFPredictor.predict",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_TF_بريديكتور_بريديكت_دومي": "docling_ibm_models.tableformer.data_management.tf_predictor.TFPredictor.predict_dummy",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_TF_بريديكتور_جلب_ديفيك": "docling_ibm_models.tableformer.data_management.tf_predictor.TFPredictor.get_device",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_TF_بريديكتور_جلب_موديل": "docling_ibm_models.tableformer.data_management.tf_predictor.TFPredictor.get_model",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_TF_بريديكتور_جلب_موديل_نوع": "docling_ibm_models.tableformer.data_management.tf_predictor.TFPredictor.get_model_type",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_TF_بريديكتور_جلب_ينيت_بيانات": "docling_ibm_models.tableformer.data_management.tf_predictor.TFPredictor.get_init_data",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_TF_بريديكتور_ريسيز_يمج": "docling_ibm_models.tableformer.data_management.tf_predictor.TFPredictor.resize_img",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_TF_بريديكتور_مولتي_تابل_بريديكت": "docling_ibm_models.tableformer.data_management.tf_predictor.TFPredictor.multi_table_predict",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_بكولورس": "docling_ibm_models.tableformer.data_management.tf_predictor.bcolors",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_وتسل_سقر_تشك": "docling_ibm_models.tableformer.data_management.tf_predictor.otsl_sqr_chk",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_جد_تقاطع": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.find_intersection",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_سيل_ماتشير": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.CellMatcher",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_سيل_ماتشير_طابق_سيلس": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.CellMatcher.match_cells",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_سيل_ماتشير_طابق_سيلس_دومي": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.CellMatcher.match_cells_dummy",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_فاليدات_بوكسيس_باج": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.validate_bboxes_page",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_فونكتيونال_ريسيز": "docling_ibm_models.tableformer.data_management.functional.resize",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_فونكتيونال_نورماليز": "docling_ibm_models.tableformer.data_management.functional.normalize",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_ماتشينج_بوست_بروسيسور_ماتشينج_بوست_بروسيسور": "docling_ibm_models.tableformer.data_management.matching_post_processor.MatchingPostProcessor",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_ماتشينج_بوست_بروسيسور_ماتشينج_بوست_بروسيسور_بروسيس": "docling_ibm_models.tableformer.data_management.matching_post_processor.MatchingPostProcessor.process",
    "دوكلينج_يبم_موديلس_تابليفورمير_سيتينجس_جلب_كوستوم_لوجير": "docling_ibm_models.tableformer.settings.get_custom_logger",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_بوكس_ديكودير_لير": "docling_ibm_models.tableformer_v2.model.BboxDecoderLayer",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_بوكس_ديكودير_لير_فوروارد": "docling_ibm_models.tableformer_v2.model.BboxDecoderLayer.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_بوكس_رأس": "docling_ibm_models.tableformer_v2.model.BboxHead",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_بوكس_رأس_فوروارد": "docling_ibm_models.tableformer_v2.model.BboxHead.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_تابل_فورمير_V_2": "docling_ibm_models.tableformer_v2.model.TableFormerV2",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_تابل_فورمير_V_2_إعداد": "docling_ibm_models.tableformer_v2.model.TableFormerV2Config",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_تابل_فورمير_V_2_اوتبوت": "docling_ibm_models.tableformer_v2.model.TableFormerV2Output",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_تابل_فورمير_V_2_بريبار_ينبوتس_فور_جينيراتيون": "docling_ibm_models.tableformer_v2.model.TableFormerV2.prepare_inputs_for_generation",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_تابل_فورمير_V_2_جينيرات": "docling_ibm_models.tableformer_v2.model.TableFormerV2.generate",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_تابل_فورمير_V_2_فوروارد": "docling_ibm_models.tableformer_v2.model.TableFormerV2.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_تابل_فورمير_V_2_ينكود_يماجيس": "docling_ibm_models.tableformer_v2.model.TableFormerV2.encode_images",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_ديبثويس_سيبارابل_بلوك": "docling_ibm_models.tableformer_v2.model.DepthwiseSeparableBlock",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_ديبثويس_سيبارابل_بلوك_فوروارد": "docling_ibm_models.tableformer_v2.model.DepthwiseSeparableBlock.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_سكويز_يكسيتاتيون": "docling_ibm_models.tableformer_v2.model.SqueezeExcitation",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_سكويز_يكسيتاتيون_فوروارد": "docling_ibm_models.tableformer_v2.model.SqueezeExcitation.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_سيمبل_FPN": "docling_ibm_models.tableformer_v2.model.SimpleFPN",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_سيمبل_FPN_فوروارد": "docling_ibm_models.tableformer_v2.model.SimpleFPN.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_مخزّن_ترانسفورمير_ديكودير": "docling_ibm_models.tableformer_v2.model.CachedTransformerDecoder",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_مخزّن_ترانسفورمير_ديكودير_فوروارد": "docling_ibm_models.tableformer_v2.model.CachedTransformerDecoder.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_مخزّن_ترانسفورمير_ديكودير_لير": "docling_ibm_models.tableformer_v2.model.CachedTransformerDecoderLayer",
    "دوكلينج_يبم_موديلس_تابليفورمير_ف_2_موديل_مخزّن_ترانسفورمير_ديكودير_لير_فوروارد": "docling_ibm_models.tableformer_v2.model.CachedTransformerDecoderLayer.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_كومون_اقرأ_إعداد": "docling_ibm_models.tableformer.common.read_config",
    "دوكلينج_يبم_موديلس_تابليفورمير_كومون_جلب_بريباريد_بيانات_فيلينام": "docling_ibm_models.tableformer.common.get_prepared_data_filename",
    "دوكلينج_يبم_موديلس_تابليفورمير_كومون_ساف_جلب_باراميتير": "docling_ibm_models.tableformer.common.safe_get_parameter",
    "دوكلينج_يبم_موديلس_تابليفورمير_كومون_فاليدات_إعداد": "docling_ibm_models.tableformer.common.validate_config",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_بوكس_ديكودير_رس_B_بوكس_ديكودير": "docling_ibm_models.tableformer.models.table04_rs.bbox_decoder_rs.BBoxDecoder",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_بوكس_ديكودير_رس_B_بوكس_ديكودير_ينفيرينك": "docling_ibm_models.tableformer.models.table04_rs.bbox_decoder_rs.BBoxDecoder.inference",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_بوكس_ديكودير_رس_سيل_اتينتيون": "docling_ibm_models.tableformer.models.table04_rs.bbox_decoder_rs.CellAttention",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_بوكس_ديكودير_رس_سيل_اتينتيون_فوروارد": "docling_ibm_models.tableformer.models.table04_rs.bbox_decoder_rs.CellAttention.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_تابليموديل_04_رس_تابل_موديل_04_رس": "docling_ibm_models.tableformer.models.table04_rs.tablemodel04_rs.TableModel04_rs",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_تابليموديل_04_رس_تابل_موديل_04_رس_بريديكت": "docling_ibm_models.tableformer.models.table04_rs.tablemodel04_rs.TableModel04_rs.predict",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_تابليموديل_04_رس_تابل_موديل_04_رس_ميرجيبوكسيس": "docling_ibm_models.tableformer.models.table04_rs.tablemodel04_rs.TableModel04_rs.mergebboxes",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ترانسفورمير_رس_TM_ترانسفورمير_ديكودير": "docling_ibm_models.tableformer.models.table04_rs.transformer_rs.TMTransformerDecoder",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ترانسفورمير_رس_TM_ترانسفورمير_ديكودير_فوروارد": "docling_ibm_models.tableformer.models.table04_rs.transformer_rs.TMTransformerDecoder.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ترانسفورمير_رس_TM_ترانسفورمير_ديكودير_لير": "docling_ibm_models.tableformer.models.table04_rs.transformer_rs.TMTransformerDecoderLayer",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ترانسفورمير_رس_TM_ترانسفورمير_ديكودير_لير_فوروارد": "docling_ibm_models.tableformer.models.table04_rs.transformer_rs.TMTransformerDecoderLayer.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ترانسفورمير_رس_بوسيتيونال_ينكودينج": "docling_ibm_models.tableformer.models.table04_rs.transformer_rs.PositionalEncoding",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ترانسفورمير_رس_بوسيتيونال_ينكودينج_فوروارد": "docling_ibm_models.tableformer.models.table04_rs.transformer_rs.PositionalEncoding.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ترانسفورمير_رس_تاج_ترانسفورمير": "docling_ibm_models.tableformer.models.table04_rs.transformer_rs.Tag_Transformer",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ترانسفورمير_رس_تاج_ترانسفورمير_ينفيرينك": "docling_ibm_models.tableformer.models.table04_rs.transformer_rs.Tag_Transformer.inference",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ينكودير_04_رس_ينكودير_04": "docling_ibm_models.tableformer.models.table04_rs.encoder04_rs.Encoder04",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ينكودير_04_رس_ينكودير_04_جلب_ينكودير_ديم": "docling_ibm_models.tableformer.models.table04_rs.encoder04_rs.Encoder04.get_encoder_dim",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ينكودير_04_رس_ينكودير_04_فوروارد": "docling_ibm_models.tableformer.models.table04_rs.encoder04_rs.Encoder04.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_كومون_أساس_موديل_أساس_موديل": "docling_ibm_models.tableformer.models.common.base_model.BaseModel",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_كومون_أساس_موديل_أساس_موديل_بريديكت": "docling_ibm_models.tableformer.models.common.base_model.BaseModel.predict",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_كومون_أساس_موديل_أساس_موديل_جلب_ساف_ديريكتوري": "docling_ibm_models.tableformer.models.common.base_model.BaseModel.get_save_directory",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_كومون_أساس_موديل_أساس_موديل_جلب_كود_فيرسيون": "docling_ibm_models.tableformer.models.common.base_model.BaseModel.get_code_version",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_كومون_أساس_موديل_أساس_موديل_حمّل": "docling_ibm_models.tableformer.models.common.base_model.BaseModel.load",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_كومون_أساس_موديل_أساس_موديل_ساف": "docling_ibm_models.tableformer.models.common.base_model.BaseModel.save",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_كومون_أساس_موديل_أساس_موديل_عدد_باراميتيرس": "docling_ibm_models.tableformer.models.common.base_model.BaseModel.count_parameters",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_كومون_أساس_موديل_أساس_موديل_هل_سافيد": "docling_ibm_models.tableformer.models.common.base_model.BaseModel.is_saved",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_بكولورس": "docling_ibm_models.tableformer.otsl.bcolors",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_هتمل_إلى_وتسل": "docling_ibm_models.tableformer.otsl.html_to_otsl",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_وتسل_إلى_هتمل": "docling_ibm_models.tableformer.otsl.otsl_to_html",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_وتسل_تاجس_سيلس_تزامن_تشك": "docling_ibm_models.tableformer.otsl.otsl_tags_cells_sync_chk",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_وتسل_تشيك_دون": "docling_ibm_models.tableformer.otsl.otsl_check_down",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_وتسل_تشيك_يمين": "docling_ibm_models.tableformer.otsl.otsl_check_right",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_وتسل_حشو_إلى_سقر": "docling_ibm_models.tableformer.otsl.otsl_pad_to_sqr",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_وتسل_سقر_تشك": "docling_ibm_models.tableformer.otsl.otsl_sqr_chk",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_وتسل_كلين": "docling_ibm_models.tableformer.otsl.otsl_clean",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_اب_بروفيلير_اب_بروفيلير": "docling_ibm_models.tableformer.utils.app_profiler.AppProfiler",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_اب_بروفيلير_اج_بروفيلير": "docling_ibm_models.tableformer.utils.app_profiler.AggProfiler",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_اب_بروفيلير_اج_بروفيلير_بدء_اج": "docling_ibm_models.tableformer.utils.app_profiler.AggProfiler.start_agg",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_اب_بروفيلير_اج_بروفيلير_بداية": "docling_ibm_models.tableformer.utils.app_profiler.AggProfiler.begin",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_اب_بروفيلير_اج_بروفيلير_جلب_بيانات": "docling_ibm_models.tableformer.utils.app_profiler.AggProfiler.get_data",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_اب_بروفيلير_اج_بروفيلير_نهاية": "docling_ibm_models.tableformer.utils.app_profiler.AggProfiler.end",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_اب_بروفيلير_بروفيلير": "docling_ibm_models.tableformer.utils.app_profiler.Profiler",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_اب_بروفيلير_بروفيلير_بداية": "docling_ibm_models.tableformer.utils.app_profiler.Profiler.begin",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_اب_بروفيلير_بروفيلير_جلب_بيانات": "docling_ibm_models.tableformer.utils.app_profiler.Profiler.get_data",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_اب_بروفيلير_بروفيلير_نهاية": "docling_ibm_models.tableformer.utils.app_profiler.Profiler.end",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_اب_بروفيلير_سينجليتون_كلاس": "docling_ibm_models.tableformer.utils.app_profiler.SingletonClass",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_ميم_مونيتور_ميم_مونيتور": "docling_ibm_models.tableformer.utils.mem_monitor.MemMonitor",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_ميم_مونيتور_ميم_مونيتور_جلب_ميموري": "docling_ibm_models.tableformer.utils.mem_monitor.MemMonitor.get_memory",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_ميم_مونيتور_ميم_مونيتور_جلب_ميموري_فول": "docling_ibm_models.tableformer.utils.mem_monitor.MemMonitor.get_memory_full",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_MLP": "docling_ibm_models.tableformer.utils.utils.MLP",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_MLP_فوروارد": "docling_ibm_models.tableformer.utils.utils.MLP.forward",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_احذف_بادينج": "docling_ibm_models.tableformer.utils.utils.remove_padding",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_اكوراسي": "docling_ibm_models.tableformer.utils.utils.accuracy",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_بروبابيليتيس_إلى_بريديكتيونس": "docling_ibm_models.tableformer.utils.utils.probabilities_to_predictions",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_برينت_تارجيت_بريديكت": "docling_ibm_models.tableformer.utils.utils.print_target_predict",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_برينت_قائمة": "docling_ibm_models.tableformer.utils.utils.print_list",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_برينت_قاموس": "docling_ibm_models.tableformer.utils.utils.print_dict",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_بوكس_كسيكسي_إلى_كسيوه": "docling_ibm_models.tableformer.utils.utils.box_xyxy_to_cxcywh",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_بوكس_كسيوه_إلى_كسيكسي": "docling_ibm_models.tableformer.utils.utils.box_cxcywh_to_xyxy",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_بوكس_ياو": "docling_ibm_models.tableformer.utils.utils.box_iou",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_بيب_اكوراسي": "docling_ibm_models.tableformer.utils.utils.bip_accuracy",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_جينيرات_سكوار_سوبسيكوينت_ماسك": "docling_ibm_models.tableformer.utils.utils.generate_square_subsequent_mask",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_جينيراليزيد_بوكس_ياو": "docling_ibm_models.tableformer.utils.utils.generalized_box_iou",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_حمّل_يماج": "docling_ibm_models.tableformer.utils.utils.load_image",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_ريباكاج_هيدين": "docling_ibm_models.tableformer.utils.utils.repackage_hidden",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_ريسنيت_بلوك": "docling_ibm_models.tableformer.utils.utils.resnet_block",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_كليب_جرادينت": "docling_ibm_models.tableformer.utils.utils.clip_gradient",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_متوسط_ميتير": "docling_ibm_models.tableformer.utils.utils.AverageMeter",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_متوسط_ميتير_حدّث": "docling_ibm_models.tableformer.utils.utils.AverageMeter.update",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_متوسط_ميتير_ريسيت": "docling_ibm_models.tableformer.utils.utils.AverageMeter.reset",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتيلس_وتيلس_يرلي_ستوبينج": "docling_ibm_models.tableformer.utils.utils.EarlyStopping",
}

DOCLING_IBM_MODELS_CONSTS = {
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_LOG_LEVEL": "docling_ibm_models.tableformer.data_management.tf_predictor.LOG_LEVEL",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_بكولورس_BOLD": "docling_ibm_models.tableformer.data_management.tf_predictor.bcolors.BOLD",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_بكولورس_ENDC": "docling_ibm_models.tableformer.data_management.tf_predictor.bcolors.ENDC",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_بكولورس_FAIL": "docling_ibm_models.tableformer.data_management.tf_predictor.bcolors.FAIL",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_بكولورس_هيدير": "docling_ibm_models.tableformer.data_management.tf_predictor.bcolors.HEADER",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_بكولورس_وارنينج": "docling_ibm_models.tableformer.data_management.tf_predictor.bcolors.WARNING",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_بكولورس_وكبلوي": "docling_ibm_models.tableformer.data_management.tf_predictor.bcolors.OKBLUE",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_بكولورس_وكجرين": "docling_ibm_models.tableformer.data_management.tf_predictor.bcolors.OKGREEN",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_بكولورس_وكسيان": "docling_ibm_models.tableformer.data_management.tf_predictor.bcolors.OKCYAN",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_بريديكتور_بكولورس_ونديرلين": "docling_ibm_models.tableformer.data_management.tf_predictor.bcolors.UNDERLINE",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_BODY": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.BODY",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_COL_هيدير": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.COL_HEADER",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_LOG_LEVEL": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.LOG_LEVEL",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_MULTI_COL": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.MULTI_COL",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_MULTI_COL_هيدير": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.MULTI_COL_HEADER",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_MULTI_ROW": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.MULTI_ROW",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_تف_سيل_ماتشير_MULTI_ROW_هيدير": "docling_ibm_models.tableformer.data_management.tf_cell_matcher.MULTI_ROW_HEADER",
    "دوكلينج_يبم_موديلس_تابليفورمير_بيانات_ماناجيمينت_ماتشينج_بوست_بروسيسور_LOG_LEVEL": "docling_ibm_models.tableformer.data_management.matching_post_processor.LOG_LEVEL",
    "دوكلينج_يبم_موديلس_تابليفورمير_سيتينجس_DDP_CPU_WORLD_SIZE": "docling_ibm_models.tableformer.settings.DDP_CPU_WORLD_SIZE",
    "دوكلينج_يبم_موديلس_تابليفورمير_سيتينجس_TEST_SPLIT": "docling_ibm_models.tableformer.settings.TEST_SPLIT",
    "دوكلينج_يبم_موديلس_تابليفورمير_سيتينجس_TEST_بوربوس": "docling_ibm_models.tableformer.settings.TEST_PURPOSE",
    "دوكلينج_يبم_موديلس_تابليفورمير_سيتينجس_TRAIN_SPLIT": "docling_ibm_models.tableformer.settings.TRAIN_SPLIT",
    "دوكلينج_يبم_موديلس_تابليفورمير_سيتينجس_TRAIN_بوربوس": "docling_ibm_models.tableformer.settings.TRAIN_PURPOSE",
    "دوكلينج_يبم_موديلس_تابليفورمير_سيتينجس_VAL_SPLIT": "docling_ibm_models.tableformer.settings.VAL_SPLIT",
    "دوكلينج_يبم_موديلس_تابليفورمير_سيتينجس_VAL_بوربوس": "docling_ibm_models.tableformer.settings.VAL_PURPOSE",
    "دوكلينج_يبم_موديلس_تابليفورمير_سيتينجس_بريديكت_بوربوس": "docling_ibm_models.tableformer.settings.PREDICT_PURPOSE",
    "دوكلينج_يبم_موديلس_تابليفورمير_كومون_LOG_LEVEL": "docling_ibm_models.tableformer.common.LOG_LEVEL",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_بوكس_ديكودير_رس_LOG_LEVEL": "docling_ibm_models.tableformer.models.table04_rs.bbox_decoder_rs.LOG_LEVEL",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_تابليموديل_04_رس_LOG_LEVEL": "docling_ibm_models.tableformer.models.table04_rs.tablemodel04_rs.LOG_LEVEL",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ترانسفورمير_رس_LOG_LEVEL": "docling_ibm_models.tableformer.models.table04_rs.transformer_rs.LOG_LEVEL",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_تابل_04_رس_ينكودير_04_رس_LOG_LEVEL": "docling_ibm_models.tableformer.models.table04_rs.encoder04_rs.LOG_LEVEL",
    "دوكلينج_يبم_موديلس_تابليفورمير_موديلس_كومون_أساس_موديل_LOG_LEVEL": "docling_ibm_models.tableformer.models.common.base_model.LOG_LEVEL",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_LOG_LEVEL": "docling_ibm_models.tableformer.otsl.LOG_LEVEL",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_بكولورس_BOLD": "docling_ibm_models.tableformer.otsl.bcolors.BOLD",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_بكولورس_ENDC": "docling_ibm_models.tableformer.otsl.bcolors.ENDC",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_بكولورس_FAIL": "docling_ibm_models.tableformer.otsl.bcolors.FAIL",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_بكولورس_هيدير": "docling_ibm_models.tableformer.otsl.bcolors.HEADER",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_بكولورس_وارنينج": "docling_ibm_models.tableformer.otsl.bcolors.WARNING",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_بكولورس_وكبلوي": "docling_ibm_models.tableformer.otsl.bcolors.OKBLUE",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_بكولورس_وكجرين": "docling_ibm_models.tableformer.otsl.bcolors.OKGREEN",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_بكولورس_وكسيان": "docling_ibm_models.tableformer.otsl.bcolors.OKCYAN",
    "دوكلينج_يبم_موديلس_تابليفورمير_وتسل_بكولورس_ونديرلين": "docling_ibm_models.tableformer.otsl.bcolors.UNDERLINE",
}

IMPORT_MODULES = ['docling_ibm_models', 'docling_ibm_models.tableformer.common', 'docling_ibm_models.tableformer.data_management.functional', 'docling_ibm_models.tableformer.data_management.matching_post_processor', 'docling_ibm_models.tableformer.data_management.tf_cell_matcher', 'docling_ibm_models.tableformer.data_management.tf_predictor', 'docling_ibm_models.tableformer.data_management.transforms', 'docling_ibm_models.tableformer.models.common.base_model', 'docling_ibm_models.tableformer.models.table04_rs.bbox_decoder_rs', 'docling_ibm_models.tableformer.models.table04_rs.encoder04_rs', 'docling_ibm_models.tableformer.models.table04_rs.tablemodel04_rs', 'docling_ibm_models.tableformer.models.table04_rs.transformer_rs', 'docling_ibm_models.tableformer.otsl', 'docling_ibm_models.tableformer.settings', 'docling_ibm_models.tableformer.utils.app_profiler', 'docling_ibm_models.tableformer.utils.mem_monitor', 'docling_ibm_models.tableformer.utils.utils', 'docling_ibm_models.tableformer_v2.model']
IMPORT_CHECK = r"(?<![\w.])(?:docling_ibm_models)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCLING_IBM_MODELS_HELP = [
    "# docling_ibm_models - مكتبة docling_ibm_models للغة APL",
]

_DOCLING_IBM_MODELS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docling_ibm_models_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCLING_IBM_MODELS_CONSTS:
        return DOCLING_IBM_MODELS_CONSTS[word]
    if word in DOCLING_IBM_MODELS_FUNCS:
        return DOCLING_IBM_MODELS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCLING_IBM_MODELS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCLING_IBM_MODELS_TOKEN.sub(_docling_ibm_models_replace, text)
