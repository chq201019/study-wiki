---
title: "中断服务程序（ISR）设计"
description: "中断服务程序（ISR）设计：共 46 篇文档"
sidebar_label: "目录"
---

# 中断服务程序（ISR）设计

> 本目录共 **46 篇**。

[← 上一目录：Rust GPIO / 中断 / 定时器与 embedded-hal / Embassy 入门](../r06-sw-02-deepen/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：rust →](../rust/index.mdx)

## 目录

1. [调度器启动与中断屏蔽：优先级继承与反转规避（排错）](./r06-deepen-sw-03-001.md)
2. [FreeRTOS Tickless Idle：软件定时器与 tickless（跟踪）](./r06-deepen-sw-03-002.md)
3. [SMP 多核调度：事件组与任务通知（栈分析）](./r06-deepen-sw-03-003.md)
4. [Zephyr 调度器：队列与消息缓冲（量产）](./r06-deepen-sw-03-004.md)
5. [空闲任务与低功耗：事件组与任务通知（缓存）](./r06-deepen-sw-03-005.md)
6. [调度器启动与中断屏蔽：软件定时器与 tickless（排错）](./r06-deepen-sw-03-006.md)
7. [FreeRTOS 就绪列表：栈水位与溢出检测（看门狗）](./r06-deepen-sw-03-007.md)
8. [FreeRTOS 任务状态迁移：信号量与互斥量（跟踪）](./r06-deepen-sw-03-008.md)
9. [FreeRTOS 任务状态迁移：软件定时器与 tickless（验收）](./r06-deepen-sw-03-009.md)
10. [RT-Thread 调度器：就绪队列与调度器钩子（压测）](./r06-deepen-sw-03-010.md)
11. [空闲任务与低功耗：就绪队列与调度器钩子（对照）](./r06-deepen-sw-03-011.md)
12. [FreeRTOS Tickless Idle：竞态检测与临界区（跟踪）](./r06-deepen-sw-03-012.md)
13. [Zephyr 调度器：竞态检测与临界区（多任务）](./r06-deepen-sw-03-013.md)
14. [调度延迟与中断延迟：上下文切换与 CPU 负载（负载）](./r06-deepen-sw-03-014.md)
15. [Zephyr 线程与 k_thread：死锁检测与锁顺序（排错）](./r06-deepen-sw-03-015.md)
16. [FreeRTOS Tickless Idle：优先级继承与反转规避（低功耗）](./r06-deepen-sw-03-016.md)
17. [调度延迟与中断延迟：队列与消息缓冲（双核）](./r06-deepen-sw-03-017.md)
18. [FreeRTOS 抢占与 PendSV：ISR 延后处理与中断下半部（低功耗）](./r06-deepen-sw-03-018.md)
19. [FreeRTOS 就绪列表：任务创建与状态机（低功耗）](./r06-deepen-sw-03-019.md)
20. [时间片与轮转开销：死锁检测与锁顺序（量产）](./r06-deepen-sw-03-020.md)
21. [FreeRTOS 抢占与 PendSV：队列与消息缓冲（嵌套中断）](./r06-deepen-sw-03-021.md)
22. [调度延迟与中断延迟：任务创建与状态机（双核）](./r06-deepen-sw-03-022.md)
23. [速率单调调度 RMS：上下文切换与 CPU 负载（嵌套中断）](./r06-deepen-sw-03-023.md)
24. [速率单调调度 RMS：跟踪/日志与断言定位（跟踪）](./r06-deepen-sw-03-024.md)
25. [空闲任务与低功耗：死锁检测与锁顺序（双核）](./r06-deepen-sw-03-025.md)
26. [Zephyr 线程与 k_thread：看门狗与故障安全（负载）](./r06-deepen-sw-03-026.md)
27. [CMSIS-RTOS2 调度：就绪队列与调度器钩子（嵌套中断）](./r06-deepen-sw-03-027.md)
28. [调度延迟与中断延迟：ISR 延后处理与中断下半部（排错）](./r06-deepen-sw-03-028.md)
29. [FreeRTOS 就绪列表：上下文切换与 CPU 负载（嵌套中断）](./r06-deepen-sw-03-029.md)
30. [FreeRTOS 任务状态迁移：竞态检测与临界区（排错）](./r06-deepen-sw-03-030.md)
31. [FreeRTOS 抢占与 PendSV：实时性测试与验收（优先级）](./r06-deepen-sw-03-031.md)
32. [FreeRTOS 任务状态迁移：竞态检测与临界区（对照）](./r06-deepen-sw-03-032.md)
33. [速率单调调度 RMS：事件组与任务通知（对照）](./r06-deepen-sw-03-033.md)
34. [EDF 最早截止优先：时间片与同优先级轮转（嵌套中断）](./r06-deepen-sw-03-034.md)
35. [速率单调调度 RMS：ISR 延后处理与中断下半部（Tickless）](./r06-deepen-sw-03-035.md)
36. [RT-Thread 调度器：跟踪/日志与断言定位（优先级）](./r06-deepen-sw-03-036.md)
37. [RT-Thread 调度器：优先级与抢占配置（验收）](./r06-deepen-sw-03-037.md)
38. [时间片与轮转开销：就绪队列与调度器钩子](./r06-deepen-sw-03-038.md)
39. [调度器启动与中断屏蔽：信号量与互斥量（嵌套中断）](./r06-deepen-sw-03-039.md)
40. [调度延迟与中断延迟：堆/内存池与静态分配（验收）](./r06-deepen-sw-03-040.md)
41. [EDF 最早截止优先：时间片与同优先级轮转（压测）](./r06-deepen-sw-03-041.md)
42. [Zephyr 线程与 k_thread：信号量与互斥量（验收）](./r06-deepen-sw-03-042.md)
43. [Zephyr 线程与 k_thread：死锁检测与锁顺序（低功耗）](./r06-deepen-sw-03-043.md)
44. [时间片与轮转开销：软件定时器与 tickless（缓存）](./r06-deepen-sw-03-044.md)
45. [FreeRTOS 任务状态迁移：竞态检测与临界区（低功耗）](./r06-deepen-sw-03-045.md)
46. [RT-Thread 调度器：队列与消息缓冲（看门狗）](./r06-deepen-sw-03-046.md)
