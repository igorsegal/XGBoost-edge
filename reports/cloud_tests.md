# Облачная сборка и тесты

Запуск: 2026-12-02 05:10 UTC, версия программ: 3d014d1.
Экзамен (с 2025 года) в облаке не открывается.

## База: сверка с локальной

| Файл | Баров в облаке | Баров локально | Итог |
|---|---|---|---|
| EURUSD_M5 | 473741 | 473741 | совпал полностью |
| EURUSD_M15 | 157955 | 157955 | совпал полностью |
| EURUSD_M30 | 78982 | 78982 | совпал полностью |
| EURUSD_H1 | 39491 | 39491 | совпал полностью |
| EURUSD_H4 | 10207 | 10207 | совпал полностью |
| EURUSD_D1 | 1652 | 1652 | совпал полностью |
| EURUSD_W1 | 330 | 330 | совпал полностью |
| GBPUSD_M5 | 473612 | 473612 | совпал полностью |
| GBPUSD_M15 | 157938 | 157938 | совпал полностью |
| GBPUSD_M30 | 78975 | 78975 | совпал полностью |
| GBPUSD_H1 | 39489 | 39489 | совпал полностью |
| GBPUSD_H4 | 10206 | 10206 | совпал полностью |
| GBPUSD_D1 | 1652 | 1652 | совпал полностью |
| GBPUSD_W1 | 330 | 330 | совпал полностью |
| USDJPY_M5 | 471246 | 471246 | совпал полностью |
| USDJPY_M15 | 157108 | 157108 | совпал полностью |
| USDJPY_M30 | 78556 | 78556 | совпал полностью |
| USDJPY_H1 | 39279 | 39279 | совпал полностью |
| USDJPY_H4 | 10208 | 10208 | совпал полностью |
| USDJPY_D1 | 1652 | 1652 | совпал полностью |
| USDJPY_W1 | 330 | 330 | совпал полностью |
| AUDUSD_M5 | 452719 | 452719 | совпал полностью |
| AUDUSD_M15 | 150964 | 150964 | совпал полностью |
| AUDUSD_M30 | 75486 | 75486 | совпал полностью |
| AUDUSD_H1 | 37745 | 37745 | совпал полностью |
| AUDUSD_H4 | 9810 | 9810 | совпал полностью |
| AUDUSD_D1 | 1587 | 1587 | совпал полностью |
| AUDUSD_W1 | 318 | 318 | совпал полностью |
| XAUUSD_M5 | 441431 | 441431 | совпал полностью |
| XAUUSD_M15 | 147149 | 147149 | совпал полностью |
| XAUUSD_M30 | 73580 | 73580 | совпал полностью |
| XAUUSD_H1 | 36804 | 36804 | совпал полностью |
| XAUUSD_H4 | 9963 | 9963 | совпал полностью |
| XAUUSD_D1 | 1617 | 1617 | совпал полностью |
| XAUUSD_W1 | 325 | 325 | совпал полностью |

## Проверки программы

| Проверка | Итог |
|---|---|
| реестр правил | пройдена |
| индикаторы, часть 1 | пройдена |
| индикаторы, часть 2 | пройдена |
| Лондонский капкан, EURUSD | пройдена |
| Лондонский капкан, GBPUSD | пройдена |
| Лондонский капкан, USDJPY | пройдена |
| Классический след, EURUSD | пройдена |
| Классический след, GBPUSD | пройдена |
| Классический след, USDJPY | пройдена |
| Продолжение в Нью-Йорк, EURUSD | пройдена |
| Продолжение в Нью-Йорк, GBPUSD | пройдена |
| Продолжение в Нью-Йорк, USDJPY | пройдена |
| Охота за стопами, EURUSD | пройдена |
| Охота за стопами 2, EURUSD | пройдена |
| Охота за стопами, GBPUSD | пройдена |
| Охота за стопами 2, GBPUSD | пройдена |
| Охота за стопами, USDJPY | пройдена |
| Охота за стопами 2, USDJPY | пройдена |
| Охота за стопами, AUDUSD | пройдена |
| Охота за стопами 2, AUDUSD | пройдена |

## Тесты, разработка 2020–2024

| Тест | Правило | Сделок | Пунктов | Профит-фактор | Критерии | Сверка с локальным |
|---|---|---|---|---|---|---|
| classic_trace_EURUSD_M5_wf | CLASSIC_TRACE_01 | 948 | -1446.5 | 0.659 | FAIL | совпал |
| classic_trace_GBPUSD_M5_wf | CLASSIC_TRACE_01 | 957 | -1584.3 | 0.748 | FAIL | совпал |
| classic_trace_USDJPY_M5_wf | CLASSIC_TRACE_01 | 946 | 271.0 | 1.048 | FAIL | совпал |
| example_expr_EURUSD_H1_wf | EXAMPLE_RSI_PULLBACK_01 | 58 | 32.4 | 1.034 | FAIL | совпал |
| hedge_EURUSD_H1_wf | HEDGE_ENS_01 | 1057 | -77.4 | 0.995 | FAIL | совпал |
| hedge_EURUSD_H1_conf040_wf | HEDGE_ENS_01 | 996 | 197.8 | 1.013 | FAIL | совпал |
| hedge_EURUSD_H1_conf060_wf | HEDGE_ENS_01 | 909 | 160.8 | 1.011 | FAIL | совпал |
| hedge_EURUSD_H1_don_excl_wf | HEDGE_ENS_01 | 1056 | -119.2 | 0.993 | FAIL | совпал |
| hedge_EURUSD_M15_wf | HEDGE_ENS_01 | 2920 | -1715.0 | 0.931 | FAIL | совпал |
| hedge_GBPUSD_H1_wf | HEDGE_ENS_01 | 923 | 1268.0 | 1.064 | FAIL | совпал |
| hedge_GBPUSD_M15_wf | HEDGE_ENS_01 | 2929 | -4146.6 | 0.882 | FAIL | совпал |
| iso_pnn_AUDUSD_H4 | ISO_PNN_01 | 323 | -3621.8 | 0.664 | FAIL | совпал |
| iso_pnn_AUDUSD_H4_pnn | ISO_PNN_01 | 362 | -2601.9 | 0.777 | FAIL | совпал |
| iso_pnn_EURUSD_H4 | ISO_PNN_01 | 335 | -2096.3 | 0.815 | FAIL | совпал |
| iso_pnn_EURUSD_H4_pnn | ISO_PNN_01 | 381 | -2121.8 | 0.834 | FAIL | совпал |
| iso_pnn_GBPUSD_H4 | ISO_PNN_01 | 361 | -696.1 | 0.956 | FAIL | совпал |
| iso_pnn_GBPUSD_H4_pnn | ISO_PNN_01 | 391 | -463.3 | 0.973 | FAIL | совпал |
| iso_pnn_USDJPY_H4 | ISO_PNN_01 | 369 | 1437.5 | 1.086 | FAIL | совпал |
| iso_pnn_USDJPY_H4_pnn | ISO_PNN_01 | 391 | 986.9 | 1.055 | FAIL | совпал |
| iso_pnn_XAUUSD_H4 | ISO_PNN_01 | 343 | 25289.8 | 1.068 | FAIL | совпал |
| iso_pnn_XAUUSD_H4_pnn | ISO_PNN_01 | 368 | 38858.7 | 1.099 | FAIL | совпал |
| london_trap_EURUSD_M5_wf | LONDON_TRAP_01 | 225 | -175.8 | 0.784 | FAIL | совпал |
| london_trap_GBPUSD_M5_wf | LONDON_TRAP_01 | 202 | -59.6 | 0.942 | FAIL | совпал |
| london_trap_USDJPY_M5_wf | LONDON_TRAP_01 | 107 | -276.0 | 0.483 | FAIL | совпал |
| ny_continuation_EURUSD_M5_wf | NY_CONTINUATION_01 | 26 | -299.0 | 0.378 | FAIL | совпал |
| ny_continuation_GBPUSD_M5_wf | NY_CONTINUATION_01 | 35 | 197.6 | 1.256 | FAIL | совпал |
| ny_continuation_USDJPY_M5_wf | NY_CONTINUATION_01 | 24 | -489.8 | 0.182 | FAIL | совпал |
| savgol_EURUSD_H1 | SAVGOL_01 | 1012 | -1900.1 | 0.846 | FAIL | совпал |
| savgol_GBPUSD_M15 | SAVGOL_01 | 4227 | -11592.0 | 0.657 | FAIL | совпал |
| savgol_XAUUSD_M5 | SAVGOL_01 | 12002 | -550423.1 | 0.628 | FAIL | совпал |
| stophunt2_AUDUSD_M15 | STOPHUNT_02 | 336 | -44.1 | 0.982 | FAIL | локального результата нет |
| stophunt2_EURUSD_M15 | STOPHUNT_02 | 374 | -207.4 | 0.922 | FAIL | локального результата нет |
| stophunt2_GBPUSD_M15 | STOPHUNT_02 | 334 | -602.3 | 0.808 | FAIL | локального результата нет |
| stophunt2_USDJPY_M15 | STOPHUNT_02 | 246 | -466.0 | 0.77 | FAIL | локального результата нет |
| stophunt_AUDUSD_M15 | STOPHUNT_01 | 4 | 122.0 | 5.403 | FAIL | локального результата нет |
| stophunt_EURUSD_M15 | STOPHUNT_01 | 8 | -59.2 | 0.371 | FAIL | локального результата нет |
| stophunt_GBPUSD_M15 | STOPHUNT_01 | 10 | 57.1 | 1.382 | FAIL | локального результата нет |
| stophunt_USDJPY_M15 | STOPHUNT_01 | 6 | 59.4 | 1.735 | FAIL | локального результата нет |
| tokyo_break_EURUSD_M15 | TOKYO_BREAK_01 | 164 | -73.1 | 0.941 | FAIL | совпал |
| tokyo_break_GBPUSD_M15 | TOKYO_BREAK_01 | 141 | 80.6 | 1.063 | FAIL | совпал |

### Воронка отбора сигналов (разработка)

- classic_trace_EURUSD_M5_wf: breakouts 4935, true_moves 1531, returns 2280, rej_spread 5, rej_busy 563, rej_losses 419, landmark 119, rej_gap 0, rej_target 176, rej_rr 26, limit_placed 993, limit_dropped 143, entries_market 98, entries_limit 850
- classic_trace_GBPUSD_M5_wf: breakouts 5278, true_moves 1589, returns 2424, rej_spread 7, rej_busy 524, rej_losses 407, landmark 165, rej_gap 0, rej_target 291, rej_rr 48, limit_placed 1019, limit_dropped 190, entries_market 128, entries_limit 829
- classic_trace_USDJPY_M5_wf: breakouts 5715, true_moves 1793, returns 2658, rej_spread 12, rej_busy 748, rej_losses 386, landmark 120, rej_gap 0, rej_target 372, rej_rr 19, limit_placed 1033, limit_dropped 175, entries_market 88, entries_limit 858
- london_trap_EURUSD_M5_wf: days 1173, days_bias 844, days_asia_ok 954, days_ready 710, days_swept 412, true_moves 305, returns 466, rej_spread 4, rej_busy 98, rej_gap 0, rej_losses 10, rej_rr 129, entries 225
- london_trap_GBPUSD_M5_wf: days 1172, days_bias 847, days_asia_ok 933, days_ready 678, days_swept 382, true_moves 300, returns 444, rej_spread 7, rej_busy 93, rej_gap 0, rej_losses 8, rej_rr 134, entries 202
- london_trap_USDJPY_M5_wf: days 1173, days_bias 865, days_asia_ok 639, days_ready 495, days_swept 205, true_moves 155, returns 197, rej_spread 2, rej_busy 70, rej_gap 0, rej_losses 2, rej_rr 16, entries 107
- ny_continuation_EURUSD_M5_wf: days 1170, days_bias 705, days_impulse 496, days_pullback 137, days_too_deep 253, signals 53, rej_spread 0, rej_busy 1, rej_losses 0, rej_gap 0, rej_target 8, rej_rr 18, entries 26
- ny_continuation_GBPUSD_M5_wf: days 1170, days_bias 762, days_impulse 526, days_pullback 146, days_too_deep 251, signals 69, rej_spread 0, rej_busy 7, rej_losses 0, rej_gap 0, rej_target 4, rej_rr 23, entries 35
- ny_continuation_USDJPY_M5_wf: days 1169, days_bias 846, days_impulse 566, days_pullback 152, days_too_deep 247, signals 64, rej_spread 0, rej_busy 0, rej_losses 0, rej_gap 0, rej_target 12, rej_rr 28, entries 24
- savgol_EURUSD_H1: entries 1012, exit_stop 71, exit_target 21, exit_signal 920
- savgol_GBPUSD_M15: entries 4227, exit_stop 78, exit_target 28, exit_signal 4121
- savgol_XAUUSD_M5: entries 12002, exit_stop 659, exit_target 361, exit_signal 10982
- stophunt2_AUDUSD_M15: sweeps 1822, true_breakouts 617, too_deep 6, too_shallow 862, returns 337, rej_busy 1, rej_gap 0, rej_risk 0, entries 336, exit_stop 212, exit_target 93, exit_time 31, exit_end 0
- stophunt2_EURUSD_M15: sweeps 1708, true_breakouts 510, too_deep 11, too_shallow 810, returns 377, rej_busy 3, rej_gap 0, rej_risk 0, entries 374, exit_stop 222, exit_target 119, exit_time 33, exit_end 0
- stophunt2_GBPUSD_M15: sweeps 1139, true_breakouts 321, too_deep 12, too_shallow 469, returns 337, rej_busy 3, rej_gap 0, rej_risk 0, entries 334, exit_stop 219, exit_target 86, exit_time 29, exit_end 0
- stophunt2_USDJPY_M15: sweeps 1247, true_breakouts 433, too_deep 5, too_shallow 561, returns 248, rej_busy 1, rej_gap 1, rej_risk 0, entries 246, exit_stop 161, exit_target 74, exit_time 11, exit_end 0
- stophunt_AUDUSD_M15: sweeps 1822, true_breakouts 617, too_deep 6, too_shallow 1195, returns 4, rej_busy 0, rej_gap 0, rej_risk 0, entries 4, exit_stop 0, exit_target 1, exit_time 3, exit_end 0
- stophunt_EURUSD_M15: sweeps 1708, true_breakouts 510, too_deep 11, too_shallow 1179, returns 8, rej_busy 0, rej_gap 0, rej_risk 0, entries 8, exit_stop 2, exit_target 0, exit_time 6, exit_end 0
- stophunt_GBPUSD_M15: sweeps 1139, true_breakouts 321, too_deep 12, too_shallow 796, returns 10, rej_busy 0, rej_gap 0, rej_risk 0, entries 10, exit_stop 4, exit_target 1, exit_time 5, exit_end 0
- stophunt_USDJPY_M15: sweeps 1247, true_breakouts 433, too_deep 5, too_shallow 803, returns 6, rej_busy 0, rej_gap 0, rej_risk 0, entries 6, exit_stop 3, exit_target 1, exit_time 2, exit_end 0
- tokyo_break_EURUSD_M15: ranges 1173, breakouts 1474, rej_location 1018, rej_body 292, rej_stop_passed 0, rej_target_reached 0, entries 164
- tokyo_break_GBPUSD_M15: ranges 1173, breakouts 1500, rej_location 1045, rej_body 314, rej_stop_passed 0, rej_target_reached 0, entries 141

## XGBoost (XGB_WF_01), разработка 2020–2024

Версия библиотеки: 2.1.4. Свопы не учтены.

| Инструмент | Сделок | Прибыльных, % | Пунктов | Профит-фактор | Средний R | Просадка, пунктов | Плюсовых окон | Ночей на сделку | Пунктов на ночь | Критерии | Проверки |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EURUSD | 1600 | 36.69 | -1298.9 | 0.948 | -0.0263 | 1746.6 | 12/27 | 0.90 | -0.90 | FAIL | пройдены |
| GBPUSD | 1598 | 37.23 | -1744.7 | 0.951 | -0.0091 | 2372.5 | 11/27 | 0.89 | -1.23 | FAIL | пройдены |
| USDJPY | 1629 | 36.59 | -1185.0 | 0.968 | 0.0033 | 3240.9 | 14/27 | 0.91 | -0.80 | FAIL | пройдены |
| AUDUSD | 1444 | 36.08 | -2076.1 | 0.908 | -0.0706 | 2605.0 | 9/25 | 0.90 | -1.60 | FAIL | пройдены |
| XAUUSD | 1506 | 37.18 | 9977.4 | 1.012 | -0.0109 | 93698.3 | 13/27 | 0.94 | 7.03 | FAIL | пройдены |

## XGB_WF_01: есть ли сигнал без расходов (XGB_DIAG_01)

| Инструмент | Сделок без расходов | Пунктов на сделку: с расходами | без расходов | спред и комиссия | R на сделку без расходов | Случайные, середина | Случайных хуже модели, % |
|---|---|---|---|---|---|---|---|
| EURUSD | 1589 | -0.81 | 0.29 | 1.04 | 0.0180 | 0.0086 | 61.3 |
| GBPUSD | 1575 | -1.09 | 0.77 | 1.73 | 0.0457 | 0.0027 | 90.9 |
| USDJPY | 1613 | -0.73 | 1.38 | 1.54 | 0.0695 | 0.0257 | 88.1 |
| AUDUSD | 1394 | -1.44 | 0.82 | 1.89 | 0.0229 | -0.0134 | 83.9 |
| XAUUSD | 1472 | 6.63 | 46.70 | 44.20 | 0.0345 | 0.0133 | 72.4 |

Все пять вместе: сделок 7643, средний результат без расходов 0.0387 R, середина случайных 0.0082 R, случайных хуже модели 96.9 %, p = 0.0320 (порог 0.05).

Для сведения, сдвиг по всему периоду: середина случайных 0.0154 R, случайных хуже модели 87.0 %, p = 0.1309.

**Вывод по записанному критерию: сигнал есть.**

Проверки (две сверки с тестером и подставные сигналы) пройдены по каждому разобранному инструменту.

## XGBoost (XGB_WF_02), разработка 2020–2024

Версия библиотеки: 2.1.4. Свопы не учтены.

| Инструмент | Сделок | Прибыльных, % | Пунктов | Профит-фактор | Средний R | Просадка, пунктов | Плюсовых окон | Ночей на сделку | Пунктов на ночь | Критерии | Проверки |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EURUSD | 378 | 33.86 | -408.9 | 0.969 | -0.0673 | 2377.3 | 13/27 | 4.18 | -0.26 | FAIL | пройдены |
| GBPUSD | 388 | 33.51 | -2851.5 | 0.852 | -0.0902 | 2993.5 | 11/27 | 4.04 | -1.82 | FAIL | пройдены |
| USDJPY | 392 | 31.89 | -4658.7 | 0.791 | -0.0617 | 7458.2 | 10/27 | 4.04 | -2.94 | FAIL | пройдены |
| AUDUSD | 333 | 34.83 | -1441.7 | 0.867 | -0.0934 | 2119.9 | 10/25 | 4.36 | -0.99 | FAIL | пройдены |
| XAUUSD | 355 | 36.34 | 19249.2 | 1.044 | 0.0593 | 60916.3 | 15/27 | 4.46 | 12.15 | FAIL | пройдены |

## XGB_WF_02: есть ли сигнал без расходов (XGB_DIAG_01)

| Инструмент | Сделок без расходов | Пунктов на сделку: с расходами | без расходов | спред и комиссия | R на сделку без расходов | Случайные, середина | Случайных хуже модели, % |
|---|---|---|---|---|---|---|---|
| EURUSD | 377 | -1.08 | -0.76 | 1.04 | -0.0606 | 0.0271 | 7.1 |
| GBPUSD | 382 | -7.35 | -5.36 | 1.62 | -0.0796 | -0.0154 | 15.0 |
| USDJPY | 383 | -11.88 | -9.29 | 1.51 | -0.0465 | -0.0474 | 50.9 |
| AUDUSD | 324 | -4.33 | -1.35 | 1.81 | -0.0296 | -0.0484 | 60.9 |
| XAUUSD | 348 | 54.22 | 115.31 | 43.85 | 0.0457 | 0.0402 | 52.9 |

Все пять вместе: сделок 1814, средний результат без расходов -0.0357 R, середина случайных -0.0079 R, случайных хуже модели 19.7 %, p = 0.8032 (порог 0.025).

Для сведения, сдвиг по всему периоду: середина случайных 0.0061 R, случайных хуже модели 15.1 %, p = 0.8492.

**Вывод по записанному критерию: сигнал от случая не отличим.**

Проверки (две сверки с тестером и подставные сигналы) пройдены по каждому разобранному инструменту.

## Итог

ВСЁ СОВПАЛО
