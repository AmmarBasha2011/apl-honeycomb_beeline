# مكتبة honeycomb_beeline للغة APL

مكتبة beeline للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `beeline`.

## التثبيت

```
عمار مكتبة تحميل honeycomb_beeline
```

أو من داخل مشروعك:

```apl
استورد beeline
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `beeline`، فلازم تكون متسطبة:

```
pip install honeycomb-beeline
```

## الكلمات اللي بتضيفها

**207 عنصراً عربياً** (الدوال: 200، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيلين_أضف` | `beeline.add` | دالة |
| `بيلين_أضف_تراك_فيلد` | `beeline.add_trace_field` | دالة |
| `بيلين_أضف_رولوب_فيلد` | `beeline.add_rollup_field` | دالة |
| `بيلين_أضف_فيلد` | `beeline.add_field` | دالة |
| `بيلين_أضف_كونتيكست` | `beeline.add_context` | دالة |
| `بيلين_أضف_كونتيكست_فيلد` | `beeline.add_context_field` | دالة |
| `بيلين_أغلق` | `beeline.close` | دالة |
| `بيلين_احذف_تراك_فيلد` | `beeline.remove_trace_field` | دالة |
| `بيلين_احذف_كونتيكست_فيلد` | `beeline.remove_context_field` | دالة |
| `بيلين_باتش_تورنادو_سجل_استثناء` | `beeline.patch.tornado.log_exception` | دالة |
| `بيلين_باتش_تورنادو_سجل_ريكويست` | `beeline.patch.tornado.log_request` | دالة |
| `بيلين_باتش_ريكويستس_ريكويست` | `beeline.patch.requests.request` | دالة |
| `بيلين_بدء_تراك` | `beeline.start_trace` | دالة |
| `بيلين_بدء_سبان` | `beeline.start_span` | دالة |
| `بيلين_بروباجات_اند_بدء_تراك` | `beeline.propagate_and_start_trace` | دالة |
| `بيلين_بروباجاتيون_افتراضي_هتب_تراك_بارسير_هوك` | `beeline.propagation.default.http_trace_parser_hook` | دالة |
| `بيلين_بروباجاتيون_افتراضي_هتب_تراك_بروباجاتيون_هوك` | `beeline.propagation.default.http_trace_propagation_hook` | دالة |
| `بيلين_بروباجاتيون_بروباجات_داتاسيت` | `beeline.propagation.propagate_dataset` | دالة |
| `بيلين_بروباجاتيون_بروباجاتيون_كونتيكست` | `beeline.propagation.PropagationContext` | دالة |
| `بيلين_بروباجاتيون_تيست_بروباجاتيون_تيست_قاموس_ريكويست` | `beeline.propagation.test_propagation.TestDictRequest` | دالة |
| `بيلين_بروباجاتيون_تيست_بروباجاتيون_تيست_قاموس_ريكويست_تيست_ريكويست_بروبس` | `beeline.propagation.test_propagation.TestDictRequest.test_request_props` | دالة |
| `بيلين_بروباجاتيون_تيست_بروباجاتيون_تيست_قاموس_ريكويست_تيست_هيديرس` | `beeline.propagation.test_propagation.TestDictRequest.test_headers` | دالة |
| `بيلين_بروباجاتيون_تيست_هونيكومب_تيست_مارشال_ونمارشال` | `beeline.propagation.test_honeycomb.TestMarshalUnmarshal` | دالة |
| `بيلين_بروباجاتيون_تيست_هونيكومب_تيست_مارشال_ونمارشال_تيست_راوندتريب` | `beeline.propagation.test_honeycomb.TestMarshalUnmarshal.test_roundtrip` | دالة |
| `بيلين_بروباجاتيون_تيست_هونيكومب_تيست_مارشال_ونمارشال_تيست_راوندتريب_ويث_داتاسيت` | `beeline.propagation.test_honeycomb.TestMarshalUnmarshal.test_roundtrip_with_dataset` | دالة |
| `بيلين_بروباجاتيون_تيست_هونيكومب_تيست_مارشال_ونمارشال_تيست_راوندتريب_ويث_داتاسيت_بروباجاتيون_ديسابليد` | `beeline.propagation.test_honeycomb.TestMarshalUnmarshal.test_roundtrip_with_dataset_propagation_disabled` | دالة |
| `بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بارسير_هوك` | `beeline.propagation.test_honeycomb.TestHoneycombHTTPTraceParserHook` | دالة |
| `بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بارسير_هوك_تيست_نو_هيدير` | `beeline.propagation.test_honeycomb.TestHoneycombHTTPTraceParserHook.test_no_header` | دالة |
| `بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بارسير_هوك_تيست_يملك_هيدير` | `beeline.propagation.test_honeycomb.TestHoneycombHTTPTraceParserHook.test_has_header` | دالة |
| `بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بروباجاتيون_هوك` | `beeline.propagation.test_honeycomb.TestHoneycombHTTPTracePropagationHook` | دالة |
| `بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بروباجاتيون_هوك_تيست_جينيراتيس_كوريكت_هيدير` | `beeline.propagation.test_honeycomb.TestHoneycombHTTPTracePropagationHook.test_generates_correct_header` | دالة |
| `بيلين_بروباجاتيون_تيست_هونيكومب_تيست_هونيكومب_HTTP_تراك_بروباجاتيون_هوك_تيست_جينيراتيس_كوريكت_هيدير_ويث_داتاسيت_بروباجاتيون_ديسابليد` | `beeline.propagation.test_honeycomb.TestHoneycombHTTPTracePropagationHook.test_generates_correct_header_with_dataset_propagation_disabled` | دالة |
| `بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بارسير_هوك` | `beeline.propagation.test_w3c.TestW3CHTTPTraceParserHook` | دالة |
| `بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بارسير_هوك_تيست_نو_هيدير` | `beeline.propagation.test_w3c.TestW3CHTTPTraceParserHook.test_no_header` | دالة |
| `بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بارسير_هوك_تيست_يملك_هيدير` | `beeline.propagation.test_w3c.TestW3CHTTPTraceParserHook.test_has_header` | دالة |
| `بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بروباجاتيون_هوك` | `beeline.propagation.test_w3c.TestW3CHTTPTracePropagationHook` | دالة |
| `بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بروباجاتيون_هوك_تيست_جينيراتيس_كوريكت_هيديرس` | `beeline.propagation.test_w3c.TestW3CHTTPTracePropagationHook.test_generates_correct_headers` | دالة |
| `بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_CHTTP_تراك_بروباجاتيون_هوك_تيست_ديفاولتس_تراك_أعلام_إلى_سامبليد` | `beeline.propagation.test_w3c.TestW3CHTTPTracePropagationHook.test_defaults_trace_flags_to_sampled` | دالة |
| `بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_C_مارشال_ونمارشال` | `beeline.propagation.test_w3c.TestW3CMarshalUnmarshal` | دالة |
| `بيلين_بروباجاتيون_تيست_و_3_ك_تيست_W_3_C_مارشال_ونمارشال_تيست_راوندتريب` | `beeline.propagation.test_w3c.TestW3CMarshalUnmarshal.test_roundtrip` | دالة |
| `بيلين_بروباجاتيون_ريكويست` | `beeline.propagation.Request` | دالة |
| `بيلين_بروباجاتيون_ريكويست_ستشيم` | `beeline.propagation.Request.scheme` | دالة |
| `بيلين_بروباجاتيون_ريكويست_كويري` | `beeline.propagation.Request.query` | دالة |
| `بيلين_بروباجاتيون_ريكويست_مسار` | `beeline.propagation.Request.path` | دالة |
| `بيلين_بروباجاتيون_ريكويست_ميثود` | `beeline.propagation.Request.method` | دالة |
| `بيلين_بروباجاتيون_ريكويست_ميدليوار_ريكويست` | `beeline.propagation.Request.middleware_request` | دالة |
| `بيلين_بروباجاتيون_ريكويست_هوست` | `beeline.propagation.Request.host` | دالة |
| `بيلين_بروباجاتيون_ريكويست_هيدير` | `beeline.propagation.Request.header` | دالة |
| `بيلين_بروباجاتيون_قاموس_ريكويست` | `beeline.propagation.DictRequest` | دالة |
| `بيلين_بروباجاتيون_قاموس_ريكويست_ستشيم` | `beeline.propagation.DictRequest.scheme` | دالة |
| `بيلين_بروباجاتيون_قاموس_ريكويست_كويري` | `beeline.propagation.DictRequest.query` | دالة |
| `بيلين_بروباجاتيون_قاموس_ريكويست_مسار` | `beeline.propagation.DictRequest.path` | دالة |
| `بيلين_بروباجاتيون_قاموس_ريكويست_ميثود` | `beeline.propagation.DictRequest.method` | دالة |
| `بيلين_بروباجاتيون_قاموس_ريكويست_ميدليوار_ريكويست` | `beeline.propagation.DictRequest.middleware_request` | دالة |
| `بيلين_بروباجاتيون_قاموس_ريكويست_هوست` | `beeline.propagation.DictRequest.host` | دالة |
| `بيلين_بروباجاتيون_قاموس_ريكويست_هيدير` | `beeline.propagation.DictRequest.header` | دالة |
| `بيلين_بروباجاتيون_هونيكومب_مارشال_بروباجاتيون_كونتيكست` | `beeline.propagation.honeycomb.marshal_propagation_context` | دالة |
| `بيلين_بروباجاتيون_هونيكومب_هتب_تراك_بارسير_هوك` | `beeline.propagation.honeycomb.http_trace_parser_hook` | دالة |
| `بيلين_بروباجاتيون_هونيكومب_هتب_تراك_بروباجاتيون_هوك` | `beeline.propagation.honeycomb.http_trace_propagation_hook` | دالة |
| `بيلين_بروباجاتيون_هونيكومب_ونمارشال_بروباجاتيون_كونتيكست` | `beeline.propagation.honeycomb.unmarshal_propagation_context` | دالة |
| `بيلين_بروباجاتيون_هونيكومب_ونمارشال_بروباجاتيون_كونتيكست_ويث_داتاسيت` | `beeline.propagation.honeycomb.unmarshal_propagation_context_with_dataset` | دالة |
| `بيلين_بروباجاتيون_و_3_ك_مارشال_تراسيبارينت` | `beeline.propagation.w3c.marshal_traceparent` | دالة |
| `بيلين_بروباجاتيون_و_3_ك_مارشال_تراسيستات` | `beeline.propagation.w3c.marshal_tracestate` | دالة |
| `بيلين_بروباجاتيون_و_3_ك_هتب_تراك_بارسير_هوك` | `beeline.propagation.w3c.http_trace_parser_hook` | دالة |
| `بيلين_بروباجاتيون_و_3_ك_هتب_تراك_بروباجاتيون_هوك` | `beeline.propagation.w3c.http_trace_propagation_hook` | دالة |
| `بيلين_بروباجاتيون_و_3_ك_ونمارشال_تراسيبارينت` | `beeline.propagation.w3c.unmarshal_traceparent` | دالة |
| `بيلين_بروباجاتيون_و_3_ك_ونمارشال_تراسيستات` | `beeline.propagation.w3c.unmarshal_tracestate` | دالة |
| `بيلين_بيلين` | `beeline.Beeline` | دالة |
| `بيلين_بيلين_أضف` | `beeline.Beeline.add` | دالة |
| `بيلين_بيلين_أضف_فيلد` | `beeline.Beeline.add_field` | دالة |
| `بيلين_بيلين_أغلق` | `beeline.Beeline.close` | دالة |
| `بيلين_بيلين_تراسيد` | `beeline.Beeline.traced` | دالة |
| `بيلين_بيلين_تراسيد_ثريد` | `beeline.Beeline.traced_thread` | دالة |
| `بيلين_بيلين_تراسير` | `beeline.Beeline.tracer` | دالة |
| `بيلين_بيلين_جديد_يفينت` | `beeline.Beeline.new_event` | دالة |
| `بيلين_بيلين_جلب_ريسبونسيس_كويوي` | `beeline.Beeline.get_responses_queue` | دالة |
| `بيلين_بيلين_سجل` | `beeline.Beeline.log` | دالة |
| `بيلين_بيلين_سيند_كل` | `beeline.Beeline.send_all` | دالة |
| `بيلين_بيلين_سيند_نو` | `beeline.Beeline.send_now` | دالة |
| `بيلين_بيلين_سيند_يفينت` | `beeline.Beeline.send_event` | دالة |
| `بيلين_تراسيد` | `beeline.traced` | دالة |
| `بيلين_تراسيد_ثريد` | `beeline.traced_thread` | دالة |
| `بيلين_تراسير` | `beeline.tracer` | دالة |
| `بيلين_تراك_تراسيد_يمبل` | `beeline.trace.traced_impl` | دالة |
| `بيلين_تراك_تراسير` | `beeline.trace.Tracer` | دالة |
| `بيلين_تراك_تراسير_أضف_تراك_فيلد` | `beeline.trace.Tracer.add_trace_field` | دالة |
| `بيلين_تراك_تراسير_أضف_رولوب_فيلد` | `beeline.trace.Tracer.add_rollup_field` | دالة |
| `بيلين_تراك_تراسير_أضف_كونتيكست` | `beeline.trace.Tracer.add_context` | دالة |
| `بيلين_تراك_تراسير_أضف_كونتيكست_فيلد` | `beeline.trace.Tracer.add_context_field` | دالة |
| `بيلين_تراك_تراسير_احذف_تراك_فيلد` | `beeline.trace.Tracer.remove_trace_field` | دالة |
| `بيلين_تراك_تراسير_احذف_كونتيكست_فيلد` | `beeline.trace.Tracer.remove_context_field` | دالة |
| `بيلين_تراك_تراسير_بارس_هتب_تراك` | `beeline.trace.Tracer.parse_http_trace` | دالة |
| `بيلين_تراك_تراسير_بدء_تراك` | `beeline.trace.Tracer.start_trace` | دالة |
| `بيلين_تراك_تراسير_بدء_سبان` | `beeline.trace.Tracer.start_span` | دالة |
| `بيلين_تراك_تراسير_بروباجات_اند_بدء_تراك` | `beeline.trace.Tracer.propagate_and_start_trace` | دالة |
| `بيلين_تراك_تراسير_جلب_اكتيف_تراك_يد` | `beeline.trace.Tracer.get_active_trace_id` | دالة |
| `بيلين_تراك_تراسير_جلب_اكتيف_سبان` | `beeline.trace.Tracer.get_active_span` | دالة |
| `بيلين_تراك_تراسير_جلب_بروباجاتيون_كونتيكست` | `beeline.trace.Tracer.get_propagation_context` | دالة |
| `بيلين_تراك_تراسير_ريجيستير_هوكس` | `beeline.trace.Tracer.register_hooks` | دالة |
| `بيلين_تراك_تراسير_فينيش_تراك` | `beeline.trace.Tracer.finish_trace` | دالة |
| `بيلين_تراك_تراسير_فينيش_سبان` | `beeline.trace.Tracer.finish_span` | دالة |
| `بيلين_تراك_تراسير_مارشال_تراك_كونتيكست` | `beeline.trace.Tracer.marshal_trace_context` | دالة |
| `بيلين_تراك_تراك` | `beeline.trace.Trace` | دالة |
| `بيلين_تراك_تراك_انسخ` | `beeline.trace.Trace.copy` | دالة |
| `بيلين_تراك_جينيرات_تراك_يد` | `beeline.trace.generate_trace_id` | دالة |
| `بيلين_تراك_جينيرات_سبان_يد` | `beeline.trace.generate_span_id` | دالة |
| `بيلين_تراك_سبان` | `beeline.trace.Span` | دالة |
| `بيلين_تراك_سبان_أضف_كونتيكست` | `beeline.trace.Span.add_context` | دالة |
| `بيلين_تراك_سبان_أضف_كونتيكست_فيلد` | `beeline.trace.Span.add_context_field` | دالة |
| `بيلين_تراك_سبان_احذف_كونتيكست_فيلد` | `beeline.trace.Span.remove_context_field` | دالة |
| `بيلين_تراك_سبان_هل_روت` | `beeline.trace.Span.is_root` | دالة |
| `بيلين_تراك_سينتشروناوس_تراسير` | `beeline.trace.SynchronousTracer` | دالة |
| `بيلين_تراك_مارشال_تراك_كونتيكست` | `beeline.trace.marshal_trace_context` | دالة |
| `بيلين_تراك_ونمارشال_تراك_كونتيكست` | `beeline.trace.unmarshal_trace_context` | دالة |
| `بيلين_تيست_اسينك_اسينك_تيست` | `beeline.test_async.async_test` | دالة |
| `بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير` | `beeline.test_async.TestAsynchronousTracer` | دالة |
| `بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_اسينك_سيتوب` | `beeline.test_async.TestAsynchronousTracer.async_setup` | دالة |
| `بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_تراسيد_ثريد_شاولد_ورك_ويث_اسينك_تراسير` | `beeline.test_async.TestAsynchronousTracer.test_traced_thread_should_work_with_async_tracer` | دالة |
| `بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_تراسيد_ديكوراتورس` | `beeline.test_async.TestAsynchronousTracer.test_traced_decorators` | دالة |
| `بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_تراسيس_ستارتيد_ين_ديفيرينت_تاسكس_شاولد_بي_ينديبيندينت` | `beeline.test_async.TestAsynchronousTracer.test_traces_started_in_different_tasks_should_be_independent` | دالة |
| `بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_تراسيليس_سبانس_ين_وثير_تاسكس_شاولد_بي_يجنوريد` | `beeline.test_async.TestAsynchronousTracer.test_traceless_spans_in_other_tasks_should_be_ignored` | دالة |
| `بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_تراسينج_ين_جديد_تاسكس_شاولد_ورك` | `beeline.test_async.TestAsynchronousTracer.test_tracing_in_new_tasks_should_work` | دالة |
| `بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_جديد_تاسكس_شاولد_تراك_ين_باراليل` | `beeline.test_async.TestAsynchronousTracer.test_new_tasks_should_trace_in_parallel` | دالة |
| `بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_ونتراسيد_اسينك_فونكتيونس_شاولد_ورك` | `beeline.test_async.TestAsynchronousTracer.test_untraced_async_functions_should_work` | دالة |
| `بيلين_تيست_اسينك_تيست_اسينتشروناوس_تراسير_تيست_ونتراسيد_سينتشروناوس_فونكتيونس_شاولد_ورك` | `beeline.test_async.TestAsynchronousTracer.test_untraced_synchronous_functions_should_work` | دالة |
| `بيلين_تيست_اسينك_تيست_تراسير_يمبل_تشويك` | `beeline.test_async.TestTracerImplChoice` | دالة |
| `بيلين_تيست_اسينك_تيست_تراسير_يمبل_تشويك_تيست_اسينسيو_تراسير_شاولد_بي_وسيد_ين_اسينك_كود` | `beeline.test_async.TestTracerImplChoice.test_asyncio_tracer_should_be_used_in_async_code` | دالة |
| `بيلين_تيست_اسينك_تيست_تراسير_يمبل_تشويك_تيست_سينتشروناوس_تراسير_شاولد_بي_وسيد_حسب_افتراضي` | `beeline.test_async.TestTracerImplChoice.test_synchronous_tracer_should_be_used_by_default` | دالة |
| `بيلين_تيست_اسينك_سبان_بيانات` | `beeline.test_async.span_data` | دالة |
| `بيلين_تيست_سويت_جلب_تيست_سويت` | `beeline.test_suite.get_test_suite` | دالة |
| `بيلين_تيست_سويت_شغّل_تيستس` | `beeline.test_suite.run_tests` | دالة |
| `بيلين_تيست_ينتيرنال_تيست_ينتيرنال` | `beeline.test_internal.TestInternal` | دالة |
| `بيلين_تيست_ينتيرنال_تيست_ينتيرنال_تيست_سترينجيفي_استثناء` | `beeline.test_internal.TestInternal.test_stringify_exception` | دالة |
| `بيلين_جديد_يفينت` | `beeline.new_event` | دالة |
| `بيلين_جلب_بيلين` | `beeline.get_beeline` | دالة |
| `بيلين_جلب_ريسبونسيس_كويوي` | `beeline.get_responses_queue` | دالة |
| `بيلين_سيند_كل` | `beeline.send_all` | دالة |
| `بيلين_سيند_نو` | `beeline.send_now` | دالة |
| `بيلين_سيند_يفينت` | `beeline.send_event` | دالة |
| `بيلين_فينيش_تراك` | `beeline.finish_trace` | دالة |
| `بيلين_فينيش_سبان` | `beeline.finish_span` | دالة |
| `بيلين_مارشال_تراك_كونتيكست` | `beeline.marshal_trace_context` | دالة |
| `بيلين_ميدليوار_اوسلامبدا_بيلين_غلاف` | `beeline.middleware.awslambda.beeline_wrapper` | دالة |
| `بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست` | `beeline.middleware.awslambda.LambdaRequest` | دالة |
| `بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_ستشيم` | `beeline.middleware.awslambda.LambdaRequest.scheme` | دالة |
| `بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_كويري` | `beeline.middleware.awslambda.LambdaRequest.query` | دالة |
| `بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_مسار` | `beeline.middleware.awslambda.LambdaRequest.path` | دالة |
| `بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_ميثود` | `beeline.middleware.awslambda.LambdaRequest.method` | دالة |
| `بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_ميدليوار_ريكويست` | `beeline.middleware.awslambda.LambdaRequest.middleware_request` | دالة |
| `بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_هوست` | `beeline.middleware.awslambda.LambdaRequest.host` | دالة |
| `بيلين_ميدليوار_اوسلامبدا_لامبدا_ريكويست_هيدير` | `beeline.middleware.awslambda.LambdaRequest.header` | دالة |
| `بيلين_ميدليوار_بوتل_هوني_WSGI_ميدليوار` | `beeline.middleware.bottle.HoneyWSGIMiddleware` | دالة |
| `بيلين_ميدليوار_دجانجو_دجانجو_ريكويست` | `beeline.middleware.django.DjangoRequest` | دالة |
| `بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_ستشيم` | `beeline.middleware.django.DjangoRequest.scheme` | دالة |
| `بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_كويري` | `beeline.middleware.django.DjangoRequest.query` | دالة |
| `بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_مسار` | `beeline.middleware.django.DjangoRequest.path` | دالة |
| `بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_ميثود` | `beeline.middleware.django.DjangoRequest.method` | دالة |
| `بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_ميدليوار_ريكويست` | `beeline.middleware.django.DjangoRequest.middleware_request` | دالة |
| `بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_هوست` | `beeline.middleware.django.DjangoRequest.host` | دالة |
| `بيلين_ميدليوار_دجانجو_دجانجو_ريكويست_هيدير` | `beeline.middleware.django.DjangoRequest.header` | دالة |
| `بيلين_ميدليوار_دجانجو_هوني_DB_غلاف` | `beeline.middleware.django.HoneyDBWrapper` | دالة |
| `بيلين_ميدليوار_دجانجو_هوني_ميدليوار` | `beeline.middleware.django.HoneyMiddleware` | دالة |
| `بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس` | `beeline.middleware.django.HoneyMiddlewareBase` | دالة |
| `بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس_إنشاء_هتب_يفينت` | `beeline.middleware.django.HoneyMiddlewareBase.create_http_event` | دالة |
| `بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس_بروسيس_استثناء` | `beeline.middleware.django.HoneyMiddlewareBase.process_exception` | دالة |
| `بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس_بروسيس_عرض` | `beeline.middleware.django.HoneyMiddlewareBase.process_view` | دالة |
| `بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس_جلب_كونتيكست_فروم_ريسبونس` | `beeline.middleware.django.HoneyMiddlewareBase.get_context_from_response` | دالة |
| `بيلين_ميدليوار_دجانجو_هوني_ميدليوار_أساس_جلب_كونتيكست_فروم_ريكويست` | `beeline.middleware.django.HoneyMiddlewareBase.get_context_from_request` | دالة |
| `بيلين_ميدليوار_دجانجو_هوني_ميدليوار_هتب` | `beeline.middleware.django.HoneyMiddlewareHttp` | دالة |
| `بيلين_ميدليوار_دجانجو_هوني_ميدليوار_ويث_POST` | `beeline.middleware.django.HoneyMiddlewareWithPOST` | دالة |
| `بيلين_ميدليوار_دجانجو_هوني_ميدليوار_ويث_POST_جلب_كونتيكست_فروم_ريكويست` | `beeline.middleware.django.HoneyMiddlewareWithPOST.get_context_from_request` | دالة |
| `بيلين_ميدليوار_فلاسك_هوني_DB_ميدليوار` | `beeline.middleware.flask.HoneyDBMiddleware` | دالة |
| `بيلين_ميدليوار_فلاسك_هوني_DB_ميدليوار_بعد_كورسور_يكسيكوت` | `beeline.middleware.flask.HoneyDBMiddleware.after_cursor_execute` | دالة |
| `بيلين_ميدليوار_فلاسك_هوني_DB_ميدليوار_قبل_كورسور_يكسيكوت` | `beeline.middleware.flask.HoneyDBMiddleware.before_cursor_execute` | دالة |
| `بيلين_ميدليوار_فلاسك_هوني_DB_ميدليوار_هاندل_خطأ` | `beeline.middleware.flask.HoneyDBMiddleware.handle_error` | دالة |
| `بيلين_ميدليوار_فلاسك_هوني_DB_ميدليوار_ينيت_اب` | `beeline.middleware.flask.HoneyDBMiddleware.init_app` | دالة |
| `بيلين_ميدليوار_فلاسك_هوني_WSGI_ميدليوار` | `beeline.middleware.flask.HoneyWSGIMiddleware` | دالة |
| `بيلين_ميدليوار_فلاسك_هوني_ميدليوار` | `beeline.middleware.flask.HoneyMiddleware` | دالة |
| `بيلين_ميدليوار_وسجي_WSGI_ريكويست` | `beeline.middleware.wsgi.WSGIRequest` | دالة |
| `بيلين_ميدليوار_وسجي_WSGI_ريكويست_ريكويست_كونتيكست` | `beeline.middleware.wsgi.WSGIRequest.request_context` | دالة |
| `بيلين_ميدليوار_وسجي_WSGI_ريكويست_ستشيم` | `beeline.middleware.wsgi.WSGIRequest.scheme` | دالة |
| `بيلين_ميدليوار_وسجي_WSGI_ريكويست_كويري` | `beeline.middleware.wsgi.WSGIRequest.query` | دالة |
| `بيلين_ميدليوار_وسجي_WSGI_ريكويست_مسار` | `beeline.middleware.wsgi.WSGIRequest.path` | دالة |
| `بيلين_ميدليوار_وسجي_WSGI_ريكويست_ميثود` | `beeline.middleware.wsgi.WSGIRequest.method` | دالة |
| `بيلين_ميدليوار_وسجي_WSGI_ريكويست_ميدليوار_ريكويست` | `beeline.middleware.wsgi.WSGIRequest.middleware_request` | دالة |
| `بيلين_ميدليوار_وسجي_WSGI_ريكويست_هوست` | `beeline.middleware.wsgi.WSGIRequest.host` | دالة |
| `بيلين_ميدليوار_وسجي_WSGI_ريكويست_هيدير` | `beeline.middleware.wsgi.WSGIRequest.header` | دالة |
| `بيلين_ميدليوار_ويركزيوج_هوني_WSGI_ميدليوار` | `beeline.middleware.werkzeug.HoneyWSGIMiddleware` | دالة |
| `بيلين_هتب_تراك_بارسير_هوك` | `beeline.http_trace_parser_hook` | دالة |
| `بيلين_هتب_تراك_بروباجاتيون_هوك` | `beeline.http_trace_propagation_hook` | دالة |
| `بيلين_ين_اسينك_كود` | `beeline.in_async_code` | دالة |
| `بيلين_ينتيرنال_سترينجيفي_استثناء` | `beeline.internal.stringify_exception` | دالة |
| `بيلين_ينتيرنال_سجل` | `beeline.internal.log` | دالة |
| `بيلين_ينتيرنال_سيند_كل` | `beeline.internal.send_all` | دالة |
| `بيلين_ينتيرنال_سيند_يفينت` | `beeline.internal.send_event` | دالة |
| `بيلين_ينيت` | `beeline.init` | دالة |
| `بيلين_يوتراك_إنشاء_تاسك_فاكتوري` | `beeline.aiotrace.create_task_factory` | دالة |
| `بيلين_يوتراك_اسينسيو_تراسير` | `beeline.aiotrace.AsyncioTracer` | دالة |
| `بيلين_يوتراك_تراسيد_يمبل` | `beeline.aiotrace.traced_impl` | دالة |
| `بيلين_يوتراك_ونتراسيد` | `beeline.aiotrace.untraced` | دالة |
| `بيلين_USER_AGENT_اديتيون` | `beeline.USER_AGENT_ADDITION` | ثابت |
| `بيلين_تراك_MAX_INT32` | `beeline.trace.MAX_INT32` | ثابت |
| `بيلين_تراك_SPAN_ID_BYTES` | `beeline.trace.SPAN_ID_BYTES` | ثابت |
| `بيلين_تراك_TRACE_ID_BYTES` | `beeline.trace.TRACE_ID_BYTES` | ثابت |
| `بيلين_فيرسيون` | `beeline.VERSION` | ثابت |
| `بيلين_فيرسيون_فيرسيون` | `beeline.version.VERSION` | ثابت |
| `بيلين_ميدليوار_اوسلامبدا_COLD_START` | `beeline.middleware.awslambda.COLD_START` | ثابت |
