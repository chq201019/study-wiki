---
title: "AVR / 8051 / MSP430 中断、定时器与低功耗"
description: "AVR / 8051 / MSP430 中断、定时器与低功耗：共 50 篇文档"
sidebar_label: "目录"
---

# AVR / 8051 / MSP430 中断、定时器与低功耗

> 本目录共 **50 篇**。

[← 上一目录：nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时](../r06-ch04-nrf-zephyr-rtos/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r06-ch-01-deepen/index.md)

## 目录

1. [MSP430 TI-RTOS 与 LPM：RTOS 支持与移植路径（优先级）](./001-rtos-04-02-rtos-port-support.md)
2. [MSP430 TI-RTOS 与 LPM：RTOS 支持与移植路径（负载）](./002-rtos-04-02-rtos-port-support.md)
3. [MSP430 TI-RTOS 与 LPM：勘误与实时性限制（栈分析）](./003-rtos-04-19-errata-rt-limits.md)
4. [8051 Keil RTX51/可重入栈：中断优先级与控制位（缓存）](./004-rtos-kernel-03-03-priority-bits-config.md)
5. [8051 Keil RTX51/可重入栈：内核与中断控制器实例（量产）](./005-rtos-kernel-03-01-core-nvic-instances.md)
6. [8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持（验收）](./006-rtos-kernel-03-16-debug-trace-support.md)
7. [ATmega328P FreeRTOS 移植：DMA 与中断并发（验收）](./007-rtos-kernel-01-15-dma-irq-concurrency.md)
8. [STC8H 中断与 RTOS 调度：时钟树与 tick 源（清单）](./008-isr-priority-02-05-clock-tree-tick.md)
9. [8051 Keil RTX51/可重入栈：DMA 与中断并发（负载）](./009-rtos-kernel-03-15-dma-irq-concurrency.md)
10. [8051 Keil RTX51/可重入栈：定时器/PWM 触发同步（优先级）](./010-rtos-kernel-03-14-timer-pwm-trigger.md)
11. [STC8H 中断与 RTOS 调度：实测基线与验收（跟踪）](./011-isr-priority-02-20-measured-rt-baseline.md)
12. [STC8H 中断与 RTOS 调度：定时器/PWM 触发同步（看门狗）](./012-isr-priority-02-14-timer-pwm-trigger.md)
13. [STC8H 中断与 RTOS 调度：定时器/PWM 触发同步（负载）](./013-isr-priority-02-14-timer-pwm-trigger.md)
14. [MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（缓存）](./014-rtos-04-09-watchdog-map.md)
15. [8051 Keil RTX51/可重入栈：临界区与原子指令（缓存）](./015-rtos-kernel-03-12-critical-atomic-support.md)
16. [8051 Keil RTX51/可重入栈：实测基线与验收（负载）](./016-rtos-kernel-03-20-measured-rt-baseline.md)
17. [ATmega328P FreeRTOS 移植：中断控制与状态位（负载）](./017-rtos-kernel-01-03-priority-bits-config.md)
18. [MSP430 TI-RTOS 与 LPM：定时器/PWM 触发同步](./018-rtos-04-14-timer-pwm-trigger.md)
19. [STC8H 中断与 RTOS 调度：调试与 ETM/SWO 支持（量产）](./019-isr-priority-02-16-debug-trace-support.md)
20. [STC8H 中断与 RTOS 调度：中断优先级与控制位](./020-isr-priority-02-03-priority-bits-config.md)
21. [ATmega328P FreeRTOS 移植：供电域/峰值电流与睡眠（优先级）](./021-rtos-kernel-01-17-power-domain-sleep.md)
22. [8051 Keil RTX51/可重入栈：DMA 与中断并发（Tickless）](./022-rtos-kernel-03-15-dma-irq-concurrency.md)
23. [ATmega328P FreeRTOS 移植：实测基线与验收](./023-rtos-kernel-01-20-measured-rt-baseline.md)
24. [8051 Keil RTX51/可重入栈：时钟树与 tick 源（清单）](./024-rtos-kernel-03-05-clock-tree-tick.md)
25. [STC8H 中断与 RTOS 调度：DMA 与中断并发（双核）](./025-isr-priority-02-15-dma-irq-concurrency.md)
26. [8051 Keil RTX51/可重入栈：调试与 ETM/SWO 支持](./026-rtos-kernel-03-16-debug-trace-support.md)
27. [ATmega328P FreeRTOS 移植：定时器/PWM 触发同步](./027-rtos-kernel-01-14-timer-pwm-trigger.md)
28. [MSP430 TI-RTOS 与 LPM：中断向量表与异常入口（对照）](./028-rtos-04-08-vector-table-map.md)
29. [ATmega328P FreeRTOS 移植：中断向量表与异常入口（对照）](./029-rtos-kernel-01-08-vector-table-map.md)
30. [ATmega328P FreeRTOS 移植：HAL/LL/SDK RTOS 接口（低功耗）](./030-rtos-kernel-01-13-hal-sdk-rtos-map.md)
31. [8051 Keil RTX51/可重入栈：低功耗模式与唤醒源（看门狗）](./031-rtos-kernel-03-06-lowpower-wake-modes.md)
32. [MSP430 TI-RTOS 与 LPM：时钟树与 tick 源（低功耗）](./032-rtos-04-05-clock-tree-tick.md)
33. [8051 Keil RTX51/可重入栈：HAL/LL/SDK RTOS 接口（缓存）](./033-rtos-kernel-03-13-hal-sdk-rtos-map.md)
34. [8051 Keil RTX51/可重入栈：任务上下文切换实现（缓存）](./034-rtos-kernel-03-10-ctxswitch-implementation.md)
35. [ATmega328P FreeRTOS 移植：勘误与实时性限制（排错）](./035-rtos-kernel-01-19-errata-rt-limits.md)
36. [ATmega328P FreeRTOS 移植：DMA 与中断并发（多任务）](./036-rtos-kernel-01-15-dma-irq-concurrency.md)
37. [8051 Keil RTX51/可重入栈：RTOS 支持与移植路径（优先级）](./037-rtos-kernel-03-02-rtos-port-support.md)
38. [MSP430 TI-RTOS 与 LPM：临界区与原子指令（优先级）](./038-rtos-04-12-critical-atomic-support.md)
39. [ATmega328P FreeRTOS 移植：时钟树与 tick 源（栈分析）](./039-rtos-kernel-01-05-clock-tree-tick.md)
40. [STC8H 中断与 RTOS 调度：多核/协核与 IPC（优先级）](./040-isr-priority-02-07-multicore-ipc-map.md)
41. [MSP430 TI-RTOS 与 LPM：HAL/LL/SDK RTOS 接口（对照）](./041-rtos-04-13-hal-sdk-rtos-map.md)
42. [8051 Keil RTX51/可重入栈：供电域/峰值电流与睡眠（量产）](./042-rtos-kernel-03-17-power-domain-sleep.md)
43. [ATmega328P FreeRTOS 移植：内存保护/MPU/栈（负载）](./043-rtos-kernel-01-11-mpu-stack-support.md)
44. [MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（排错）](./044-rtos-04-09-watchdog-map.md)
45. [STC8H 中断与 RTOS 调度：跨系列移植差异（多任务）](./045-isr-priority-02-18-cross-series-port-diff.md)
46. [8051 Keil RTX51/可重入栈：跨系列移植差异（对照）](./046-rtos-kernel-03-18-cross-series-port-diff.md)
47. [STC8H 中断与 RTOS 调度：低功耗模式与唤醒源（低功耗）](./047-isr-priority-02-06-lowpower-wake-modes.md)
48. [MSP430 TI-RTOS 与 LPM：SysTick/系统定时器（缓存）](./048-rtos-04-04-systick-timer-map.md)
49. [MSP430 TI-RTOS 与 LPM：SysTick/系统定时器（排错）](./049-rtos-04-04-systick-timer-map.md)
50. [STC8H 中断与 RTOS 调度：勘误与实时性限制（双核）](./050-isr-priority-02-19-errata-rt-limits.md)
