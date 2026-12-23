---
title: "RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗"
description: "RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗：共 40 篇文档"
sidebar_label: "目录"
---

# RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗

> 本目录共 **40 篇**。

[← 上一目录：ESP 家族 GPIO 矩阵 / 中断 / GPTimer / LEDC 与唤醒](../r06-ch02-esp-freertos/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r06-ch-01-deepen/index.md)

## 目录

1. [RP2040 双核 FIFO 与 SDK 多核：SysTick/系统定时器（负载）](./001-concurrency-01-04-systick-timer-map.md)
2. [RP2350 ARM/RISC-V 双核：多核/协核与 IPC（验收）](./002-rtos-kernel-03-07-multicore-ipc-map.md)
3. [RP2350 ARM/RISC-V 双核：SysTick/系统定时器（缓存）](./003-rtos-kernel-03-04-systick-timer-map.md)
4. [RP2040 alarm 与定时器：供电域/峰值电流与睡眠（缓存）](./004-rtos-04-17-power-domain-sleep.md)
5. [RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（低功耗）](./005-concurrency-01-11-mpu-stack-support.md)
6. [RP2040 alarm 与定时器：低功耗模式与唤醒源（对照）](./006-rtos-04-06-lowpower-wake-modes.md)
7. [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制](./007-concurrency-01-19-errata-rt-limits.md)
8. [RP2040 PIO 与中断优先级：看门狗/IWDG/WWDG（Tickless）](./008-isr-priority-05-09-watchdog-map.md)
9. [RP2040 双核 FIFO 与 SDK 多核：中断优先级与控制位（排错）](./009-concurrency-01-03-priority-bits-config.md)
10. [RP2040 PIO 与中断优先级：内核与中断控制器实例（压测）](./010-isr-priority-05-01-core-nvic-instances.md)
11. [RP2040 PIO 与中断优先级：中断向量表与异常入口（缓存）](./011-isr-priority-05-08-vector-table-map.md)
12. [RP2350 ARM/RISC-V 双核：实测基线与验收（低功耗）](./012-rtos-kernel-03-20-measured-rt-baseline.md)
13. [RP2040 PIO 与中断优先级：勘误与实时性限制（排错）](./013-isr-priority-05-19-errata-rt-limits.md)
14. [RP2040 FreeRTOS SMP 移植：勘误与实时性限制（压测）](./014-scheduling-02-19-errata-rt-limits.md)
15. [RP2040 PIO 与中断优先级：供电域/峰值电流与睡眠（Tickless）](./015-isr-priority-05-17-power-domain-sleep.md)
16. [RP2040 FreeRTOS SMP 移植：调试与 ETM/SWO 支持（嵌套中断）](./016-scheduling-02-16-debug-trace-support.md)
17. [RP2040 FreeRTOS SMP 移植：实测基线与验收（跟踪）](./017-scheduling-02-20-measured-rt-baseline.md)
18. [RP2040 FreeRTOS SMP 移植：HAL/LL/SDK RTOS 接口](./018-scheduling-02-13-hal-sdk-rtos-map.md)
19. [RP2040 alarm 与定时器：勘误与实时性限制（压测）](./019-rtos-04-19-errata-rt-limits.md)
20. [RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（双核）](./020-scheduling-02-07-multicore-ipc-map.md)
21. [RP2350 ARM/RISC-V 双核：调试与 ETM/SWO 支持（多任务）](./021-rtos-kernel-03-16-debug-trace-support.md)
22. [RP2040 PIO 与中断优先级：调试与 ETM/SWO 支持（双核）](./022-isr-priority-05-16-debug-trace-support.md)
23. [RP2040 PIO 与中断优先级：临界区与原子指令（排错）](./023-isr-priority-05-12-critical-atomic-support.md)
24. [RP2040 双核 FIFO 与 SDK 多核：多核/协核与 IPC（多任务）](./024-concurrency-01-07-multicore-ipc-map.md)
25. [RP2350 ARM/RISC-V 双核：定时器/PWM 触发同步（优先级）](./025-rtos-kernel-03-14-timer-pwm-trigger.md)
26. [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制（缓存）](./026-concurrency-01-19-errata-rt-limits.md)
27. [RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（清单）](./027-concurrency-01-11-mpu-stack-support.md)
28. [RP2040 FreeRTOS SMP 移植：HAL/LL/SDK RTOS 接口（跟踪）](./028-scheduling-02-13-hal-sdk-rtos-map.md)
29. [RP2040 alarm 与定时器：RTOS 支持与移植路径（压测）](./029-rtos-04-02-rtos-port-support.md)
30. [RP2040 FreeRTOS SMP 移植：定时器/PWM 触发同步（验收）](./030-scheduling-02-14-timer-pwm-trigger.md)
31. [RP2040 alarm 与定时器：勘误与实时性限制（栈分析）](./031-rtos-04-19-errata-rt-limits.md)
32. [RP2040 双核 FIFO 与 SDK 多核：内存保护/MPU/栈（排错）](./032-concurrency-01-11-mpu-stack-support.md)
33. [RP2040 PIO 与中断优先级：低功耗模式与唤醒源（嵌套中断）](./033-isr-priority-05-06-lowpower-wake-modes.md)
34. [RP2040 FreeRTOS SMP 移植：中断向量表与异常入口（低功耗）](./034-scheduling-02-08-vector-table-map.md)
35. [RP2040 双核 FIFO 与 SDK 多核：HAL/LL/SDK RTOS 接口（栈分析）](./035-concurrency-01-13-hal-sdk-rtos-map.md)
36. [RP2040 双核 FIFO 与 SDK 多核：RTOS 支持与移植路径（多任务）](./036-concurrency-01-02-rtos-port-support.md)
37. [RP2040 alarm 与定时器：DMA 与中断并发（量产）](./037-rtos-04-15-dma-irq-concurrency.md)
38. [RP2040 PIO 与中断优先级：RTOS 支持与移植路径（清单）](./038-isr-priority-05-02-rtos-port-support.md)
39. [RP2040 alarm 与定时器：RTOS 支持与移植路径（优先级）](./039-rtos-04-02-rtos-port-support.md)
40. [RP2040 alarm 与定时器：定时器/PWM 触发同步（双核）](./040-rtos-04-14-timer-pwm-trigger.md)
