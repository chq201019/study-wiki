---
title: "跨平台差异、勘误与移植验证清单"
description: "跨平台差异、勘误与移植验证清单：共 50 篇文档"
sidebar_label: "目录"
---

# 跨平台差异、勘误与移植验证清单

> 本目录共 **50 篇**。

[← 上一目录：时序图与数据手册阅读：中断 / 复位 / PWM / 看门狗](../r06-rf07-rtos-timing/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：速查表入口与 GPIO/中断/定时器主题导航 →](../r06-rf-01-deepen/index.md)

## 目录

1. [跨平台差异与迁移清单：故障排查树（栈分析）](./001-scheduling-02-15-rtos-fault-tree.md)
2. [来源版本与复核记录：故障排查树（排错）](./002-rtos-04-15-rtos-fault-tree.md)
3. [来源版本与复核记录：寄存器与位域总表（负载）](./003-rtos-04-04-reg-bitfield-table.md)
4. [实时性验证清单：寄存器与位域总表（跟踪）](./004-scheduling-03-04-reg-bitfield-table.md)
5. [跨平台差异与迁移清单：RTOS API 对照表（栈分析）](./005-scheduling-02-05-rtos-api-table.md)
6. [来源版本与复核记录：命令与跟踪记录（双核）](./006-rtos-04-19-command-trace-verify.md)
7. [芯片勘误与 RTOS 支持表：命令与跟踪记录（验收）](./007-rtos-kernel-01-19-command-trace-verify.md)
8. [来源版本与复核记录：调试探针与仪器接线（嵌套中断）](./008-rtos-04-07-probe-instrument-wiring.md)
9. [跨平台差异与迁移清单：时钟树与 tick 参数表（缓存）](./009-scheduling-02-09-clock-tick-table.md)
10. [来源版本与复核记录：中断延迟/抖动数据表（验收）](./010-rtos-04-12-latency-jitter-table.md)
11. [来源版本与复核记录：调试探针与仪器接线（排错）](./011-rtos-04-07-probe-instrument-wiring.md)
12. [跨平台差异与迁移清单：索引入口与导航结构（Tickless）](./012-scheduling-02-01-rtos-index-nav.md)
13. [芯片勘误与 RTOS 支持表：迁移检查与回归（缓存）](./013-rtos-kernel-01-20-migration-regression.md)
14. [实时性验证清单：中断延迟/抖动数据表（排错）](./014-scheduling-03-12-latency-jitter-table.md)
15. [实时性验证清单：内存/栈/堆配置表（验收）](./015-scheduling-03-08-memory-stack-table.md)
16. [跨平台差异与迁移清单：索引入口与导航结构（负载）](./016-scheduling-02-01-rtos-index-nav.md)
17. [来源版本与复核记录：测试点与验收清单（排错）](./017-rtos-04-18-testpoint-acceptance.md)
18. [来源版本与复核记录：内存/栈/堆配置表（嵌套中断）](./018-rtos-04-08-memory-stack-table.md)
19. [来源版本与复核记录：RTOS 配置项速查（双核）](./019-rtos-04-13-rtos-config-table.md)
20. [来源版本与复核记录：迁移检查与回归](./020-rtos-04-20-migration-regression.md)
21. [来源版本与复核记录：中断延迟/抖动数据表（双核）](./021-rtos-04-12-latency-jitter-table.md)
22. [跨平台差异与迁移清单：故障排查树（双核）](./022-scheduling-02-15-rtos-fault-tree.md)
23. [芯片勘误与 RTOS 支持表：跨型号兼容矩阵（双核）](./023-rtos-kernel-01-14-compat-matrix-rtos.md)
24. [实时性验证清单：迁移检查与回归（压测）](./024-scheduling-03-20-migration-regression.md)
25. [来源版本与复核记录：RTOS API 对照表（对照）](./025-rtos-04-05-rtos-api-table.md)
26. [跨平台差异与迁移清单：引脚/中断/定时器映射表（Tickless）](./026-scheduling-02-03-pin-irq-timer-map.md)
27. [实时性验证清单：选型与资源预算（优先级）](./027-scheduling-03-17-selection-resource.md)
28. [跨平台差异与迁移清单：调试探针与仪器接线（验收）](./028-scheduling-02-07-probe-instrument-wiring.md)
29. [跨平台差异与迁移清单：低功耗模式对照表（缓存）](./029-scheduling-02-10-lowpower-mode-table.md)
30. [实时性验证清单：命令与跟踪记录（跟踪）](./030-scheduling-03-19-command-trace-verify.md)
31. [跨平台差异与迁移清单：低功耗模式对照表（多任务）](./031-scheduling-02-10-lowpower-mode-table.md)
32. [实时性验证清单：寄存器与位域总表（排错）](./032-scheduling-03-04-reg-bitfield-table.md)
33. [跨平台差异与迁移清单：迁移检查与回归（栈分析）](./033-scheduling-02-20-migration-regression.md)
34. [实时性验证清单：命令与跟踪记录（压测）](./034-scheduling-03-19-command-trace-verify.md)
35. [芯片勘误与 RTOS 支持表：故障排查树（优先级）](./035-rtos-kernel-01-15-rtos-fault-tree.md)
36. [芯片勘误与 RTOS 支持表：命令与跟踪记录（栈分析）](./036-rtos-kernel-01-19-command-trace-verify.md)
37. [芯片勘误与 RTOS 支持表：调试探针与仪器接线（嵌套中断）](./037-rtos-kernel-01-07-probe-instrument-wiring.md)
38. [来源版本与复核记录：低功耗模式对照表（清单）](./038-rtos-04-10-lowpower-mode-table.md)
39. [跨平台差异与迁移清单：RTOS API 对照表（清单）](./039-scheduling-02-05-rtos-api-table.md)
40. [实时性验证清单：内存/栈/堆配置表（排错）](./040-scheduling-03-08-memory-stack-table.md)
41. [芯片勘误与 RTOS 支持表：索引入口与导航结构（排错）](./041-rtos-kernel-01-01-rtos-index-nav.md)
42. [实时性验证清单：低功耗模式对照表（负载）](./042-scheduling-03-10-lowpower-mode-table.md)
43. [实时性验证清单：寄存器与位域总表（看门狗）](./043-scheduling-03-04-reg-bitfield-table.md)
44. [来源版本与复核记录：索引入口与导航结构（缓存）](./044-rtos-04-01-rtos-index-nav.md)
45. [实时性验证清单：时钟树与 tick 参数表（看门狗）](./045-scheduling-03-09-clock-tick-table.md)
46. [实时性验证清单：RTOS API 对照表（嵌套中断）](./046-scheduling-03-05-rtos-api-table.md)
47. [芯片勘误与 RTOS 支持表：调试探针与仪器接线（Tickless）](./047-rtos-kernel-01-07-probe-instrument-wiring.md)
48. [实时性验证清单：低功耗模式对照表（优先级）](./048-scheduling-03-10-lowpower-mode-table.md)
49. [跨平台差异与迁移清单：测试点与验收清单（低功耗）](./049-scheduling-02-18-testpoint-acceptance.md)
50. [芯片勘误与 RTOS 支持表：资料版本与勘误（Tickless）](./050-rtos-kernel-01-16-version-errata-rtos.md)
