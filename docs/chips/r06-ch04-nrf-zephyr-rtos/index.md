---
title: "nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时"
description: "nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时：共 35 篇文档"
sidebar_label: "目录"
---

# nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时

> 本目录共 **35 篇**。

[← 上一目录：RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗](../r06-ch03-rp2040-2350-rtos/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r06-ch-01-deepen/index.md)

## 目录

1. [nRF5340 应用核/网络核 IPC：临界区与原子指令（清单）](./001-concurrency-02-12-critical-atomic-support.md)
2. [nRF5340 应用核/网络核 IPC：SysTick/系统定时器（低功耗）](./002-concurrency-02-04-systick-timer-map.md)
3. [nRF PPI 与中断优先级：调试与 ETM/SWO 支持（Tickless）](./003-isr-priority-05-16-debug-trace-support.md)
4. [nRF PPI 与中断优先级：DMA 与中断并发（嵌套中断）](./004-isr-priority-05-15-dma-irq-concurrency.md)
5. [nRF Connect SDK 线程与信号量：跨系列移植差异（看门狗）](./005-rtos-kernel-04-18-cross-series-port-diff.md)
6. [nRF52840 Zephyr RTOS：RTOS 支持与移植路径（看门狗）](./006-rtos-kernel-01-02-rtos-port-support.md)
7. [nRF PPI 与中断优先级：跨系列移植差异（排错）](./007-isr-priority-05-18-cross-series-port-diff.md)
8. [nRF5340 应用核/网络核 IPC：时钟树与 tick 源（量产）](./008-concurrency-02-05-clock-tree-tick.md)
9. [nRF54L15 低功耗与 Zephyr：低功耗模式与唤醒源（低功耗）](./009-rtos-03-06-lowpower-wake-modes.md)
10. [nRF Connect SDK 线程与信号量：调试与 ETM/SWO 支持（负载）](./010-rtos-kernel-04-16-debug-trace-support.md)
11. [nRF Connect SDK 线程与信号量：实测基线与验收（嵌套中断）](./011-rtos-kernel-04-20-measured-rt-baseline.md)
12. [nRF54L15 低功耗与 Zephyr：实测基线与验收（嵌套中断）](./012-rtos-03-20-measured-rt-baseline.md)
13. [nRF Connect SDK 线程与信号量：任务上下文切换实现（验收）](./013-rtos-kernel-04-10-ctxswitch-implementation.md)
14. [nRF5340 应用核/网络核 IPC：勘误与实时性限制（多任务）](./014-concurrency-02-19-errata-rt-limits.md)
15. [nRF54L15 低功耗与 Zephyr：内核与中断控制器实例（负载）](./015-rtos-03-01-core-nvic-instances.md)
16. [nRF Connect SDK 线程与信号量：任务上下文切换实现（跟踪）](./016-rtos-kernel-04-10-ctxswitch-implementation.md)
17. [nRF54L15 低功耗与 Zephyr：内核与中断控制器实例（缓存）](./017-rtos-03-01-core-nvic-instances.md)
18. [nRF52840 Zephyr RTOS：勘误与实时性限制（双核）](./018-rtos-kernel-01-19-errata-rt-limits.md)
19. [nRF PPI 与中断优先级：多核/协核与 IPC（压测）](./019-isr-priority-05-07-multicore-ipc-map.md)
20. [nRF52840 Zephyr RTOS：看门狗/IWDG/WWDG（跟踪）](./020-rtos-kernel-01-09-watchdog-map.md)
21. [nRF54L15 低功耗与 Zephyr：内存保护/MPU/栈（排错）](./021-rtos-03-11-mpu-stack-support.md)
22. [nRF54L15 低功耗与 Zephyr：实测基线与验收（多任务）](./022-rtos-03-20-measured-rt-baseline.md)
23. [nRF PPI 与中断优先级：优先级分组与抢占位（负载）](./023-isr-priority-05-03-priority-bits-config.md)
24. [nRF52840 Zephyr RTOS：内存保护/MPU/栈（验收）](./024-rtos-kernel-01-11-mpu-stack-support.md)
25. [nRF52840 Zephyr RTOS：低功耗模式与唤醒源（缓存）](./025-rtos-kernel-01-06-lowpower-wake-modes.md)
26. [nRF Connect SDK 线程与信号量：中断向量表与异常入口（量产）](./026-rtos-kernel-04-08-vector-table-map.md)
27. [nRF52840 Zephyr RTOS：临界区与原子指令（Tickless）](./027-rtos-kernel-01-12-critical-atomic-support.md)
28. [nRF PPI 与中断优先级：内存保护/MPU/栈（低功耗）](./028-isr-priority-05-11-mpu-stack-support.md)
29. [nRF52840 Zephyr RTOS：时钟树与 tick 源（优先级）](./029-rtos-kernel-01-05-clock-tree-tick.md)
30. [nRF Connect SDK 线程与信号量：内存保护/MPU/栈（缓存）](./030-rtos-kernel-04-11-mpu-stack-support.md)
31. [nRF54L15 低功耗与 Zephyr：时钟树与 tick 源（低功耗）](./031-rtos-03-05-clock-tree-tick.md)
32. [nRF54L15 低功耗与 Zephyr：定时器/PWM 触发同步（嵌套中断）](./032-rtos-03-14-timer-pwm-trigger.md)
33. [nRF52840 Zephyr RTOS：低功耗模式与唤醒源（量产）](./033-rtos-kernel-01-06-lowpower-wake-modes.md)
34. [nRF54L15 低功耗与 Zephyr：勘误与实时性限制（双核）](./034-rtos-03-19-errata-rt-limits.md)
35. [nRF5340 应用核/网络核 IPC：内存保护/MPU/栈（验收）](./035-concurrency-02-11-mpu-stack-support.md)
