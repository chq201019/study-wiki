---
title: "RISC-V 与国产 MCU 中断 / GPIO / 定时器对照"
description: "RISC-V 与国产 MCU 中断 / GPIO / 定时器对照：共 50 篇文档"
sidebar_label: "目录"
---

# RISC-V 与国产 MCU 中断 / GPIO / 定时器对照

> 本目录共 **50 篇**。

[← 上一目录：AVR / 8051 / MSP430 中断、定时器与低功耗](../r06-ch05-avr-51-msp-rtos/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r06-ch-01-deepen/index.md)

## 目录

1. [GD32F4 FreeRTOS 移植：内核与中断控制器实例（双核）](./001-rtos-kernel-01-01-core-nvic-instances.md)
2. [CH32V307 PLIC 与 RTOS：DMA 与中断并发（Tickless）](./002-isr-priority-02-15-dma-irq-concurrency.md)
3. [HC32F460 RT-Thread 与中断：实测基线与验收（嵌套中断）](./003-rtos-kernel-04-20-measured-rt-baseline.md)
4. [HC32F460 RT-Thread 与中断：跨系列移植差异（优先级）](./004-rtos-kernel-04-18-cross-series-port-diff.md)
5. [BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（跟踪）](./005-concurrency-03-13-hal-sdk-rtos-map.md)
6. [CH32V307 PLIC 与 RTOS：中断向量表与异常入口（缓存）](./006-isr-priority-02-08-vector-table-map.md)
7. [BL602/BL808 RT-Thread：中断优先级与控制位（嵌套中断）](./007-concurrency-03-03-priority-bits-config.md)
8. [BL602/BL808 RT-Thread：定时器/PWM 触发同步（栈分析）](./008-concurrency-03-14-timer-pwm-trigger.md)
9. [GD32F4 FreeRTOS 移植：跨系列移植差异（Tickless）](./009-rtos-kernel-01-18-cross-series-port-diff.md)
10. [GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（优先级）](./010-rtos-kernel-01-02-rtos-port-support.md)
11. [HC32F460 RT-Thread 与中断：RTOS 支持与移植路径（看门狗）](./011-rtos-kernel-04-02-rtos-port-support.md)
12. [BL602/BL808 RT-Thread：临界区与原子指令（双核）](./012-concurrency-03-12-critical-atomic-support.md)
13. [BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（栈分析）](./013-concurrency-03-13-hal-sdk-rtos-map.md)
14. [HC32F460 RT-Thread 与中断：多核/协核与 IPC（清单）](./014-rtos-kernel-04-07-multicore-ipc-map.md)
15. [CH32V307 PLIC 与 RTOS：调试与 ETM/SWO 支持（优先级）](./015-isr-priority-02-16-debug-trace-support.md)
16. [GD32F4 FreeRTOS 移植：中断向量表与异常入口（验收）](./016-rtos-kernel-01-08-vector-table-map.md)
17. [HC32F460 RT-Thread 与中断：内核与中断控制器实例（Tickless）](./017-rtos-kernel-04-01-core-nvic-instances.md)
18. [CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（双核）](./018-isr-priority-02-09-watchdog-map.md)
19. [GD32F4 FreeRTOS 移植：内存保护/MPU/栈](./019-rtos-kernel-01-11-mpu-stack-support.md)
20. [GD32F4 FreeRTOS 移植：内存保护/MPU/栈（双核）](./020-rtos-kernel-01-11-mpu-stack-support.md)
21. [BL602/BL808 RT-Thread：跨系列移植差异（双核）](./021-concurrency-03-18-cross-series-port-diff.md)
22. [CH32V307 PLIC 与 RTOS：内存保护/MPU/栈（跟踪）](./022-isr-priority-02-11-mpu-stack-support.md)
23. [BL602/BL808 RT-Thread：多核/协核与 IPC（栈分析）](./023-concurrency-03-07-multicore-ipc-map.md)
24. [CH32V307 PLIC 与 RTOS：HAL/LL/SDK RTOS 接口（Tickless）](./024-isr-priority-02-13-hal-sdk-rtos-map.md)
25. [GD32F4 FreeRTOS 移植：实测基线与验收（栈分析）](./025-rtos-kernel-01-20-measured-rt-baseline.md)
26. [CH32V307 PLIC 与 RTOS：实测基线与验收（验收）](./026-isr-priority-02-20-measured-rt-baseline.md)
27. [CH32V307 PLIC 与 RTOS：RTOS 支持与移植路径（清单）](./027-isr-priority-02-02-rtos-port-support.md)
28. [HC32F460 RT-Thread 与中断：任务上下文切换实现（嵌套中断）](./028-rtos-kernel-04-10-ctxswitch-implementation.md)
29. [BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（量产）](./029-concurrency-03-13-hal-sdk-rtos-map.md)
30. [GD32F4 FreeRTOS 移植：供电域/峰值电流与睡眠（嵌套中断）](./030-rtos-kernel-01-17-power-domain-sleep.md)
31. [CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（看门狗）](./031-isr-priority-02-17-power-domain-sleep.md)
32. [GD32F4 FreeRTOS 移植：时钟树与 tick 源（双核）](./032-rtos-kernel-01-05-clock-tree-tick.md)
33. [CH32V307 PLIC 与 RTOS：中断优先级与控制位](./033-isr-priority-02-03-priority-bits-config.md)
34. [GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（看门狗）](./034-rtos-kernel-01-02-rtos-port-support.md)
35. [GD32F4 FreeRTOS 移植：看门狗/IWDG/WWDG（嵌套中断）](./035-rtos-kernel-01-09-watchdog-map.md)
36. [HC32F460 RT-Thread 与中断：RTOS 支持与移植路径（排错）](./036-rtos-kernel-04-02-rtos-port-support.md)
37. [BL602/BL808 RT-Thread：时钟树与 tick 源（Tickless）](./037-concurrency-03-05-clock-tree-tick.md)
38. [HC32F460 RT-Thread 与中断：低功耗模式与唤醒源（缓存）](./038-rtos-kernel-04-06-lowpower-wake-modes.md)
39. [CH32V307 PLIC 与 RTOS：中断向量表与异常入口（跟踪）](./039-isr-priority-02-08-vector-table-map.md)
40. [CH32V307 PLIC 与 RTOS：调试与 ETM/SWO 支持（验收）](./040-isr-priority-02-16-debug-trace-support.md)
41. [CH32V307 PLIC 与 RTOS：勘误与实时性限制](./041-isr-priority-02-19-errata-rt-limits.md)
42. [CH32V307 PLIC 与 RTOS：内核与中断控制器实例（对照）](./042-isr-priority-02-01-core-nvic-instances.md)
43. [HC32F460 RT-Thread 与中断：定时器/PWM 触发同步（优先级）](./043-rtos-kernel-04-14-timer-pwm-trigger.md)
44. [CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（双核）](./044-isr-priority-02-17-power-domain-sleep.md)
45. [CH32V307 PLIC 与 RTOS：中断优先级与控制位（看门狗）](./045-isr-priority-02-03-priority-bits-config.md)
46. [HC32F460 RT-Thread 与中断：实测基线与验收（负载）](./046-rtos-kernel-04-20-measured-rt-baseline.md)
47. [GD32F4 FreeRTOS 移植：中断向量表与异常入口（负载）](./047-rtos-kernel-01-08-vector-table-map.md)
48. [CH32V307 PLIC 与 RTOS：多核/协核与 IPC（看门狗）](./048-isr-priority-02-07-multicore-ipc-map.md)
49. [CH32V307 PLIC 与 RTOS：看门狗/IWDG/WWDG（低功耗）](./049-isr-priority-02-09-watchdog-map.md)
50. [BL602/BL808 RT-Thread：中断优先级与控制位（Tickless）](./050-concurrency-03-03-priority-bits-config.md)
