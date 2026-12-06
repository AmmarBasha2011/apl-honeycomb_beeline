"""مولّد تلقائياً — مكتبة honeycomb_beeline لـ APL.

مكتبة beeline للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية beeline، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HONEYCOMB_BEELINE_FUNCS = {
    "بيلين_أضف": "beeline.add",
    "بيلين_أضف_تراك_فيلد": "beeline.add_trace_field",
    "بيلين_أضف_رولوب_فيلد": "beeline.add_rollup_field",
    "بيلين_أضف_فيلد": "beeline.add_field",
    "بيلين_أضف_كونتيكست": "beeline.add_context",
    "بيلين_أضف_كونتيكست_فيلد": "beeline.add_context_field",
    "بيلين_أغلق": "beeline.close",
    "بيلين_احذف_تراك_فيلد": "beeline.remove_trace_field",
    "بيلين_احذف_كونتيكست_فيلد": "beeline.remove_context_field",
    "بيلين_باتش_تورنادو_سجل_استثناء": "beeline.patch.tornado.log_exception",
    "بيلين_باتش_تورنادو_سجل_ريكويست": "beeline.patch.tornado.log_request",
    "بيلين_باتش_ريكويستس_ريكويست": "beeline.patch.requests.request",
    "بيلين_بدء_تراك": "beeline.start_trace",
    "بيلين_بدء_سبان": "beeline.start_span",
    "بيلين_بروباجات_اند_بدء_تراك": "beeline.propagate_and_start_trace",
    "بيلين_بروباجاتيون_افتراضي_هتب_تراك_بارسير_هوك": "beeline.propagation.default.http_trace_parser_hook",
    "بيلين_بروباجاتيون_افتراضي_هتب_تراك_بروباجاتيون_هوك": "beeline.propagation.default.http_trace_propagation_hook",
    "بيلين_بروباجاتيون_بروباجات_داتاسيت": "beeline.propagation.propagate_dataset",
    "بيلين_بروباجاتيون_بروباجاتيون_كونتيكست": "beeline.propagation.PropagationContext",
    "بيلين_بروباجاتيون_تيست_بروباجاتيون_تيست_قاموس_ريكويست": "beeline.propagation.test_propagation.TestDictRequest",
    "بيلين_بروباجاتيون_تيست_بروباجاتيون_تيست_قاموس_ريكويست_تيست_ريكويست_بروبس": "beeline.propagation.test_propagation.TestDictRequest.test_request_props",
    "بيلين_بروباجاتيون_تيست_بروباجاتيون_تيست_قاموس_ريكويست_تيست_هيديرس": "beeline.propagation.test_propagation.TestDictRequest.test_headers",
    "بيلين_بروباجاتيون_تيست_هونيكومب_تيست_مارشال_ونمارشال": "beeline.propagation.test_honeycomb.TestMarshalUnmarshal",
    "بيلين_بروباجاتيون_تيست_هونيكومب_تيست_مارشال_ونمارشال_تيست_راوندتريب": "beeline.propagation.test_honeycomb.TestMarshalUnmarshal.test_roundtrip",
    "بيلين_بروباجاتيون_تيست_هونيكومب_تيست_مارشال_ونمارشال_تيست_راوندتريب_ويث_داتاسيت": "beeline.propagation.test_honeycomb.TestMarshalUnmarshal.test_roundtrip_with_dataset",
    "بيلين_بروباجاتيون_تيست_هونيكومب_تيست_مارشال_ونمارشال_تيست_راوندتريب_ويث_داتاسيت_بروباجاتيون_ديسابليد": "beeline.propagation.test_honeycomb.TestMarshalUnmarshal.test_roundtrip_with_dataset_propagation_disabled",
    "بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بارسير_هوك": "beeline.propagation.test_honeycomb.TestHoneycombHTTPTraceParserHook",
    "بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بارسير_هوك_تيست_نو_هيدير": "beeline.propagation.test_honeycomb.TestHoneycombHTTPTraceParserHook.test_no_header",
    "بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بارسير_هوك_تيست_يملك_هيدير": "beeline.propagation.test_honeycomb.TestHoneycombHTTPTraceParserHook.test_has_header",
    "بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بروباجاتيون_هوك": "beeline.propagation.test_honeycomb.TestHoneycombHTTPTracePropagationHook",
    "بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بروباجاتيون_هوك_تيست_جينيراتيس_كوريكت_هيدير": "beeline.propagation.test_honeycomb.TestHoneycombHTTPTracePropagationHook.test_generates_correct_header",
    "بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بروباجاتيون_هوك_تيست_جينيراتيس_كوريكت_هيدير_ويث_داتاسيت_بروباجاتيون_ديسابليد": "beeline.propagation.test_honeycomb.TestHoneycombHTTPTracePropagationHook.test_generates_correct_header_with_dataset_propagation_disabled",
    "بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بارسير_هوك": "beeline.propagation.test_w3c.TestW3CHTTPTraceParserHook",
    "بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بارسير_هوك_تيست_نو_هيدير": "beeline.propagation.test_w3c.TestW3CHTTPTraceParserHook.test_no_header",
    "بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بارسير_هوك_تيست_يملك_هيدير": "beeline.propagation.test_w3c.TestW3CHTTPTraceParserHook.test_has_header",
    "بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بروباجاتيون_هوك": "beeline.propagation.test_w3c.TestW3CHTTPTracePropagationHook",
    "بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بروباجاتيون_هوك_تيست_جينيراتيس_كوريكت_هيديرس": "beeline.propagation.test_w3c.TestW3CHTTPTracePropagationHook.test_generates_correct_headers",
    "بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بروباجاتيون_هوك_تيست_ديفاولتس_تراك_أعلام_إلى_سامبليد": "beeline.propagation.test_w3c.TestW3CHTTPTracePropagationHook.test_defaults_trace_flags_to_sampled",
    "بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_C_مارشال_ونمارشال": "beeline.propagation.test_w3c.TestW3CMarshalUnmarshal",
    "بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_C_مارشال_ونمارشال_تيست_راوندتريب": "beeline.propagation.test_w3c.TestW3CMarshalUnmarshal.test_roundtrip",
    "بيلين_بروباجاتيون_ريكويست": "beeline.propagation.Request",
    "بيلين_بروباجاتيون_ريكويست_ستشيم": "beeline.propagation.Request.scheme",
    "بيلين_بروباجاتيون_ريكويست_كويري": "beeline.propagation.Request.query",
    "بيلين_بروباجاتيون_ريكويست_مسار": "beeline.propagation.Request.path",
    "بيلين_بروباجاتيون_ريكويست_ميثود": "beeline.propagation.Request.method",
    "بيلين_بروباجاتيون_ريكويست_ميدليوار_ريكويست": "beeline.propagation.Request.middleware_request",
    "بيلين_بروباجاتيون_ريكويست_هوست": "beeline.propagation.Request.host",
    "بيلين_بروباجاتيون_ريكويست_هيدير": "beeline.propagation.Request.header",
    "بيلين_بروباجاتيون_قاموس_ريكويست": "beeline.propagation.DictRequest",
    "بيلين_بروباجاتيون_قاموس_ريكويست_ستشيم": "beeline.propagation.DictRequest.scheme",
    "بيلين_بروباجاتيون_قاموس_ريكويست_كويري": "beeline.propagation.DictRequest.query",
    "بيلين_بروباجاتيون_قاموس_ريكويست_مسار": "beeline.propagation.DictRequest.path",
    "بيلين_بروباجاتيون_قاموس_ريكويست_ميثود": "beeline.propagation.DictRequest.method",
    "بيلين_بروباجاتيون_قاموس_ريكويست_ميدليوار_ريكويست": "beeline.propagation.DictRequest.middleware_request",
    "بيلين_بروباجاتيون_قاموس_ريكويست_هوست": "beeline.propagation.DictRequest.host",
    "بيلين_بروباجاتيون_قاموس_ريكويست_هيدير": "beeline.propagation.DictRequest.header",
    "بيلين_بروباجاتيون_هونيكومب_مارشال_بروباجاتيون_كونتيكست": "beeline.propagation.honeycomb.marshal_propagation_context",
    "بيلين_بروباجاتيون_هونيكومب_هتب_تراك_بارسير_هوك": "beeline.propagation.honeycomb.http_trace_parser_hook",
    "بيلين_بروباجاتيون_هونيكومب_هتب_تراك_بروباجاتيون_هوك": "beeline.propagation.honeycomb.http_trace_propagation_hook",
    "بيلين_بروباجاتيون_هونيكومب_ونمارشال_بروباجاتيون_كونتيكست": "beeline.propagation.honeycomb.unmarshal_propagation_context",
    "بيلين_بروباجاتيون_هونيكومب_ونمارشال_بروباجاتيون_كونتيكست_ويث_داتاسيت": "beeline.propagation.honeycomb.unmarshal_propagation_context_with_dataset",
    "بيلين_بروباجاتيون_و_3_ك_مارشال_تراسيبارينت": "beeline.propagation.w3c.marshal_traceparent",
    "بيلين_بروباجاتيون_و_3_ك_مارشال_تراسيستات": "beeline.propagation.w3c.marshal_tracestate",
    "بيلين_بروباجاتيون_و_3_ك_هتب_تراك_بارسير_هوك": "beeline.propagation.w3c.http_trace_parser_hook",
    "بيلين_بروباجاتيون_و_3_ك_هتب_تراك_بروباجاتيون_هوك": "beeline.propagation.w3c.http_trace_propagation_hook",
    "بيلين_بروباجاتيون_و_3_ك_ونمارشال_تراسيبارينت": "beeline.propagation.w3c.unmarshal_traceparent",
    "بيلين_بروباجاتيون_و_3_ك_ونمارشال_تراسيستات": "beeline.propagation.w3c.unmarshal_tracestate",
    "بيلين_بيلين": "beeline.Beeline",
    "بيلين_بيلين_أضف": "beeline.Beeline.add",
    "بيلين_بيلين_أضف_فيلد": "beeline.Beeline.add_field",
    "بيلين_بيلين_أغلق": "beeline.Beeline.close",
    "بيلين_بيلين_تراسيد": "beeline.Beeline.traced",
    "بيلين_بيلين_تراسيد_ثريد": "beeline.Beeline.traced_thread",
    "بيلين_بيلين_تراسير": "beeline.Beeline.tracer",
    "بيلين_بيلين_جديد_يفينت": "beeline.Beeline.new_event",
    "بيلين_بيلين_جلب_ريسبونسيس_كويوي": "beeline.Beeline.get_responses_queue",
    "بيلين_بيلين_سجل": "beeline.Beeline.log",
    "بيلين_بيلين_سيند_كل": "beeline.Beeline.send_all",
    "بيلين_بيلين_سيند_نو": "beeline.Beeline.send_now",
    "بيلين_بيلين_سيند_يفينت": "beeline.Beeline.send_event",
    "بيلين_تراسيد": "beeline.traced",
    "بيلين_تراسيد_ثريد": "beeline.traced_thread",
    "بيلين_تراسير": "beeline.tracer",
    "بيلين_تراك_تراسيد_يمبل": "beeline.trace.traced_impl",
    "بيلين_تراك_تراسير": "beeline.trace.Tracer",
    "بيلين_تراك_تراسير_أضف_تراك_فيلد": "beeline.trace.Tracer.add_trace_field",
    "بيلين_تراك_تراسير_أضف_رولوب_فيلد": "beeline.trace.Tracer.add_rollup_field",
    "بيلين_تراك_تراسير_أضف_كونتيكست": "beeline.trace.Tracer.add_context",
    "بيلين_تراك_تراسير_أضف_كونتيكست_فيلد": "beeline.trace.Tracer.add_context_field",
    "بيلين_تراك_تراسير_احذف_تراك_فيلد": "beeline.trace.Tracer.remove_trace_field",
    "بيلين_تراك_تراسير_احذف_كونتيكست_فيلد": "beeline.trace.Tracer.remove_context_field",
    "بيلين_تراك_تراسير_بارس_هتب_تراك": "beeline.trace.Tracer.parse_http_trace",
    "بيلين_تراك_تراسير_بدء_تراك": "beeline.trace.Tracer.start_trace",
    "بيلين_تراك_تراسير_بدء_سبان": "beeline.trace.Tracer.start_span",
    "بيلين_تراك_تراسير_بروباجات_اند_بدء_تراك": "beeline.trace.Tracer.propagate_and_start_trace",
    "بيلين_تراك_تراسير_جلب_اكتيف_تراك_يد": "beeline.trace.Tracer.get_active_trace_id",
    "بيلين_تراك_تراسير_جلب_اكتيف_سبان": "beeline.trace.Tracer.get_active_span",
    "بيلين_تراك_تراسير_جلب_بروباجاتيون_كونتيكست": "beeline.trace.Tracer.get_propagation_context",
    "بيلين_تراك_تراسير_ريجيستير_هوكس": "beeline.trace.Tracer.register_hooks",
    "بيلين_تراك_تراسير_فينيش_تراك": "beeline.trace.Tracer.finish_trace",
    "بيلين_تراك_تراسير_فينيش_سبان": "beeline.trace.Tracer.finish_span",
    "بيلين_تراك_تراسير_مارشال_تراك_كونتيكست": "beeline.trace.Tracer.marshal_trace_context",
    "بيلين_تراك_تراك": "beeline.trace.Trace",
    "بيلين_تراك_تراك_انسخ": "beeline.trace.Trace.copy",
    "بيلين_تراك_جينيرات_تراك_يد": "beeline.trace.generate_trace_id",
    "بيلين_تراك_جينيرات_سبان_يد": "beeline.trace.generate_span_id",
    "بيلين_تراك_سبان": "beeline.trace.Span",
    "بيلين_تراك_سبان_أضف_كونتيكست": "beeline.trace.Span.add_context",
    "بيلين_تراك_سبان_أضف_كونتيكست_فيلد": "beeline.trace.Span.add_context_field",
    "بيلين_تراك_سبان_احذف_كونتيكست_فيلد": "beeline.trace.Span.remove_context_field",
    "بيلين_تراك_سبان_هل_روت": "beeline.trace.Span.is_root",
    "بيلين_تراك_سينتشروناوس_تراسير": "beeline.trace.SynchronousTracer",
    "بيلين_تراك_مارشال_تراك_كونتيكست": "beeline.trace.marshal_trace_context",
    "بيلين_تراك_ونمارشال_تراك_كونتيكست": "beeline.trace.unmarshal_trace_context",
    "بيلين_تيست_اسينك_اسينك_تيست": "beeline.test_async.async_test",
    "بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير": "beeline.test_async.TestAsynchronousTracer",
    "بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_اسينك_سيتوب": "beeline.test_async.TestAsynchronousTracer.async_setup",
    "بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_تراسيد_ثريد_شاولد_ورك_ويث_اسينك_تراسير": "beeline.test_async.TestAsynchronousTracer.test_traced_thread_should_work_with_async_tracer",
    "بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_تراسيد_ديكوراتورس": "beeline.test_async.TestAsynchronousTracer.test_traced_decorators",
    "بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_تراسيس_ستارتيد_ين_ديفيرينت_تاسكس_شاولد_بي_ينديبيندينت": "beeline.test_async.TestAsynchronousTracer.test_traces_started_in_different_tasks_should_be_independent",
    "بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_تراسيليس_سبانس_ين_وثير_تاسكس_شاولد_بي_يجنوريد": "beeline.test_async.TestAsynchronousTracer.test_traceless_spans_in_other_tasks_should_be_ignored",
    "بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_تراسينج_ين_جديد_تاسكس_شاولد_ورك": "beeline.test_async.TestAsynchronousTracer.test_tracing_in_new_tasks_should_work",
    "بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_جديد_تاسكس_شاولد_تراك_ين_باراليل": "beeline.test_async.TestAsynchronousTracer.test_new_tasks_should_trace_in_parallel",
    "بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_ونتراسيد_اسينك_فونكتيونس_شاولد_ورك": "beeline.test_async.TestAsynchronousTracer.test_untraced_async_functions_should_work",
    "بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_ونتراسيد_سينتشروناوس_فونكتيونس_شاولد_ورك": "beeline.test_async.TestAsynchronousTracer.test_untraced_synchronous_functions_should_work",
    "بيلين_تيست_اسينك_تيست_تراسير_يمبل_تشويك": "beeline.test_async.TestTracerImplChoice",
    "بيلين_تيست_اسينك_تيست_تراسير_يمبل_تشويك_تيست_اسينسيو_تراسير_شاولد_بي_وسيد_ين_اسينك_كود": "beeline.test_async.TestTracerImplChoice.test_asyncio_tracer_should_be_used_in_async_code",
    "بيلين_تيست_اسينك_تيست_تراسير_يمبل_تشويك_تيست_سينتشروناوس_تراسير_شاولد_بي_وسيد_حسب_افتراضي": "beeline.test_async.TestTracerImplChoice.test_synchronous_tracer_should_be_used_by_default",
    "بيلين_تيست_اسينك_سبان_بيانات": "beeline.test_async.span_data",
    "بيلين_تيست_سويت_جلب_تيست_سويت": "beeline.test_suite.get_test_suite",
    "بيلين_تيست_سويت_شغّل_تيستس": "beeline.test_suite.run_tests",
    "بيلين_تيست_ينتيرنال_تيست_ينتيرنال": "beeline.test_internal.TestInternal",
    "بيلين_تيست_ينتيرنال_تيست_ينتيرنال_تيست_سترينجيفي_استثناء": "beeline.test_internal.TestInternal.test_stringify_exception",
    "بيلين_جديد_يفينت": "beeline.new_event",
    "بيلين_جلب_بيلين": "beeline.get_beeline",
    "بيلين_جلب_ريسبونسيس_كويوي": "beeline.get_responses_queue",
    "بيلين_سيند_كل": "beeline.send_all",
    "بيلين_سيند_نو": "beeline.send_now",
    "بيلين_سيند_يفينت": "beeline.send_event",
    "بيلين_فينيش_تراك": "beeline.finish_trace",
    "بيلين_فينيش_سبان": "beeline.finish_span",
    "بيلين_مارشال_تراك_كونتيكست": "beeline.marshal_trace_context",
    "بيلين_ميدليوار_اوسلامبدا_بيلين_غلاف": "beeline.middleware.awslambda.beeline_wrapper",
    "بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست": "beeline.middleware.awslambda.LambdaRequest",
    "بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_ستشيم": "beeline.middleware.awslambda.LambdaRequest.scheme",
    "بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_كويري": "beeline.middleware.awslambda.LambdaRequest.query",
    "بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_مسار": "beeline.middleware.awslambda.LambdaRequest.path",
    "بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_ميثود": "beeline.middleware.awslambda.LambdaRequest.method",
    "بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_ميدليوار_ريكويست": "beeline.middleware.awslambda.LambdaRequest.middleware_request",
    "بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_هوست": "beeline.middleware.awslambda.LambdaRequest.host",
    "بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_هيدير": "beeline.middleware.awslambda.LambdaRequest.header",
    "بيلين_ميدليوار_بوتل_هوني_WSGI_ميدليوار": "beeline.middleware.bottle.HoneyWSGIMiddleware",
    "بيلين_ميدليوار_دجانجو_دجانجو_ريكويست": "beeline.middleware.django.DjangoRequest",
    "بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_ستشيم": "beeline.middleware.django.DjangoRequest.scheme",
    "بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_كويري": "beeline.middleware.django.DjangoRequest.query",
    "بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_مسار": "beeline.middleware.django.DjangoRequest.path",
    "بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_ميثود": "beeline.middleware.django.DjangoRequest.method",
    "بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_ميدليوار_ريكويست": "beeline.middleware.django.DjangoRequest.middleware_request",
    "بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_هوست": "beeline.middleware.django.DjangoRequest.host",
    "بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_هيدير": "beeline.middleware.django.DjangoRequest.header",
    "بيلين_ميدليوار_دجانجو_هوني_DB_غلاف": "beeline.middleware.django.HoneyDBWrapper",
    "بيلين_ميدليوار_دجانجو_هوني_ميدليوار": "beeline.middleware.django.HoneyMiddleware",
    "بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس": "beeline.middleware.django.HoneyMiddlewareBase",
    "بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس_إنشاء_هتب_يفينت": "beeline.middleware.django.HoneyMiddlewareBase.create_http_event",
    "بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس_بروسيس_استثناء": "beeline.middleware.django.HoneyMiddlewareBase.process_exception",
    "بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس_بروسيس_عرض": "beeline.middleware.django.HoneyMiddlewareBase.process_view",
    "بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس_جلب_كونتيكست_فروم_ريسبونس": "beeline.middleware.django.HoneyMiddlewareBase.get_context_from_response",
    "بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس_جلب_كونتيكست_فروم_ريكويست": "beeline.middleware.django.HoneyMiddlewareBase.get_context_from_request",
    "بيلين_ميدليوار_دجانجو_هوني_ميدليوار_هتب": "beeline.middleware.django.HoneyMiddlewareHttp",
    "بيلين_ميدليوار_دجانجو_هوني_ميدليوار_ويث_POST": "beeline.middleware.django.HoneyMiddlewareWithPOST",
    "بيلين_ميدليوار_دجانجو_هوني_ميدليوار_ويث_POST_جلب_كونتيكست_فروم_ريكويست": "beeline.middleware.django.HoneyMiddlewareWithPOST.get_context_from_request",
    "بيلين_ميدليوار_فلاسك_هوني_DB_ميدليوار": "beeline.middleware.flask.HoneyDBMiddleware",
    "بيلين_ميدليوار_فلاسك_هوني_DB_ميدليوار_بعد_كورسور_يكسيكوت": "beeline.middleware.flask.HoneyDBMiddleware.after_cursor_execute",
    "بيلين_ميدليوار_فلاسك_هوني_DB_ميدليوار_قبل_كورسور_يكسيكوت": "beeline.middleware.flask.HoneyDBMiddleware.before_cursor_execute",
    "بيلين_ميدليوار_فلاسك_هوني_DB_ميدليوار_هاندل_خطأ": "beeline.middleware.flask.HoneyDBMiddleware.handle_error",
    "بيلين_ميدليوار_فلاسك_هوني_DB_ميدليوار_ينيت_اب": "beeline.middleware.flask.HoneyDBMiddleware.init_app",
    "بيلين_ميدليوار_فلاسك_هوني_WSGI_ميدليوار": "beeline.middleware.flask.HoneyWSGIMiddleware",
    "بيلين_ميدليوار_فلاسك_هوني_ميدليوار": "beeline.middleware.flask.HoneyMiddleware",
    "بيلين_ميدليوار_وسجي_WSGI_ريكويست": "beeline.middleware.wsgi.WSGIRequest",
    "بيلين_ميدليوار_وسجي_WSGI_ريكويست_ريكويست_كونتيكست": "beeline.middleware.wsgi.WSGIRequest.request_context",
    "بيلين_ميدليوار_وسجي_WSGI_ريكويست_ستشيم": "beeline.middleware.wsgi.WSGIRequest.scheme",
    "بيلين_ميدليوار_وسجي_WSGI_ريكويست_كويري": "beeline.middleware.wsgi.WSGIRequest.query",
    "بيلين_ميدليوار_وسجي_WSGI_ريكويست_مسار": "beeline.middleware.wsgi.WSGIRequest.path",
    "بيلين_ميدليوار_وسجي_WSGI_ريكويست_ميثود": "beeline.middleware.wsgi.WSGIRequest.method",
    "بيلين_ميدليوار_وسجي_WSGI_ريكويست_ميدليوار_ريكويست": "beeline.middleware.wsgi.WSGIRequest.middleware_request",
    "بيلين_ميدليوار_وسجي_WSGI_ريكويست_هوست": "beeline.middleware.wsgi.WSGIRequest.host",
    "بيلين_ميدليوار_وسجي_WSGI_ريكويست_هيدير": "beeline.middleware.wsgi.WSGIRequest.header",
    "بيلين_ميدليوار_ويركزيوج_هوني_WSGI_ميدليوار": "beeline.middleware.werkzeug.HoneyWSGIMiddleware",
    "بيلين_هتب_تراك_بارسير_هوك": "beeline.http_trace_parser_hook",
    "بيلين_هتب_تراك_بروباجاتيون_هوك": "beeline.http_trace_propagation_hook",
    "بيلين_ين_اسينك_كود": "beeline.in_async_code",
    "بيلين_ينتيرنال_سترينجيفي_استثناء": "beeline.internal.stringify_exception",
    "بيلين_ينتيرنال_سجل": "beeline.internal.log",
    "بيلين_ينتيرنال_سيند_كل": "beeline.internal.send_all",
    "بيلين_ينتيرنال_سيند_يفينت": "beeline.internal.send_event",
    "بيلين_ينيت": "beeline.init",
    "بيلين_يوتراك_إنشاء_تاسك_فاكتوري": "beeline.aiotrace.create_task_factory",
    "بيلين_يوتراك_اسينسيو_تراسير": "beeline.aiotrace.AsyncioTracer",
    "بيلين_يوتراك_تراسيد_يمبل": "beeline.aiotrace.traced_impl",
    "بيلين_يوتراك_ونتراسيد": "beeline.aiotrace.untraced",
}

HONEYCOMB_BEELINE_CONSTS = {
    "بيلين_USER_AGENT_اديتيون": "beeline.USER_AGENT_ADDITION",
    "بيلين_تراك_MAX_INT32": "beeline.trace.MAX_INT32",
    "بيلين_تراك_SPAN_ID_BYTES": "beeline.trace.SPAN_ID_BYTES",
    "بيلين_تراك_TRACE_ID_BYTES": "beeline.trace.TRACE_ID_BYTES",
    "بيلين_فيرسيون": "beeline.VERSION",
    "بيلين_فيرسيون_فيرسيون": "beeline.version.VERSION",
    "بيلين_ميدليوار_اوسلامبدا_COLD_START": "beeline.middleware.awslambda.COLD_START",
}

IMPORT_MODULES = ['beeline', 'beeline.aiotrace', 'beeline.internal', 'beeline.middleware.awslambda', 'beeline.middleware.bottle', 'beeline.middleware.django', 'beeline.middleware.flask', 'beeline.middleware.werkzeug', 'beeline.middleware.wsgi', 'beeline.patch.requests', 'beeline.patch.tornado', 'beeline.propagation', 'beeline.propagation.default', 'beeline.propagation.honeycomb', 'beeline.propagation.test_honeycomb', 'beeline.propagation.test_propagation', 'beeline.propagation.test_w3c', 'beeline.propagation.w3c', 'beeline.test_async', 'beeline.test_internal', 'beeline.test_suite', 'beeline.trace', 'beeline.version']
IMPORT_CHECK = r"(?<![\w.])(?:beeline)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HONEYCOMB_BEELINE_HELP = [
    "# honeycomb_beeline - مكتبة beeline للغة APL",
]

_HONEYCOMB_BEELINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _honeycomb_beeline_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HONEYCOMB_BEELINE_CONSTS:
        return HONEYCOMB_BEELINE_CONSTS[word]
    if word in HONEYCOMB_BEELINE_FUNCS:
        return HONEYCOMB_BEELINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HONEYCOMB_BEELINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HONEYCOMB_BEELINE_TOKEN.sub(_honeycomb_beeline_replace, text)
