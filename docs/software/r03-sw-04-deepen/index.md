---
title: "定时器 / 计数器 / PWM / 输入捕获驱动与时间基准"
description: "定时器 / 计数器 / PWM / 输入捕获驱动与时间基准：共 47 篇文档"
sidebar_label: "目录"
---

# 定时器 / 计数器 / PWM / 输入捕获驱动与时间基准

> 本目录共 **47 篇**。

[← 上一目录：中断服务程序（ISR）设计](../r03-sw-03-deepen/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：rust →](../rust/index.mdx)

## 目录

1. [SPI NOR Flash 扇区擦写：总线仲裁与多主处理（对照）](./r03-deepen-sw-04-001.md)
2. [SPI 双线/四线扩展模式：时序模拟与位定时计算（边界与异常）](./r03-deepen-sw-04-002.md)
3. [Linux spidev 事务：协议帧解析与分帧（验收）](./r03-deepen-sw-04-003.md)
4. [SPI TFT 屏初始化驱动：NACK与错误帧处理（量产）](./r03-deepen-sw-04-004.md)
5. [SPI DMA 全双工收发：DMA与环形缓冲实现（实战）](./r03-deepen-sw-04-005.md)
6. [STM32 SPI 寄存器配置：时序模拟与位定时计算（复盘）](./r03-deepen-sw-04-006.md)
7. [ESP-IDF SPI DMA 与总线：状态机与超时重试](./r03-deepen-sw-04-007.md)
8. [SPI 模式 0–3 配置：DMA与环形缓冲实现（清单）](./r03-deepen-sw-04-008.md)
9. [SPI CRC 与超时重试：协议帧解析与分帧（低功耗）](./r03-deepen-sw-04-009.md)
10. [Linux spidev 事务：并发互斥与线程安全（排错）](./r03-deepen-sw-04-010.md)
11. [SPI Flash 读取 JEDEC ID：NACK与错误帧处理（面试）](./r03-deepen-sw-04-011.md)
12. [SPI Flash 读取 JEDEC ID：看门狗与故障恢复（进阶）](./r03-deepen-sw-04-012.md)
13. [Linux spidev 事务：阻塞与中断模式取舍（复盘）](./r03-deepen-sw-04-013.md)
14. [SPI CRC 与超时重试：驱动分层与接口抽象](./r03-deepen-sw-04-014.md)
15. [SPI 双线/四线扩展模式：协议帧解析与分帧（清单）](./r03-deepen-sw-04-015.md)
16. [SPI 双线/四线扩展模式：阻塞与中断模式取舍（低功耗）](./r03-deepen-sw-04-016.md)
17. [SPI NOR Flash 扇区擦写：边界条件与异常注入（排错）](./r03-deepen-sw-04-017.md)
18. [SPI Flash 读取 JEDEC ID：边界条件与异常注入（面试）](./r03-deepen-sw-04-018.md)
19. [Linux spidev 事务：时序模拟与位定时计算（进阶）](./r03-deepen-sw-04-019.md)
20. [SPI 模式 0–3 配置：状态机与超时重试（对照）](./r03-deepen-sw-04-020.md)
21. [SPI NOR Flash 扇区擦写：吞吐与延迟性能分析（边界与异常）](./r03-deepen-sw-04-021.md)
22. [SPI DMA 全双工收发：驱动分层与接口抽象（验收）](./r03-deepen-sw-04-022.md)
23. [SPI NOR Flash 扇区擦写：日志抓包与可观测性（量产）](./r03-deepen-sw-04-023.md)
24. [SPI CRC 与超时重试：单元测试与mock总线（实战）](./r03-deepen-sw-04-024.md)
25. [SPI 片选时序驱动：总线仲裁与多主处理（面试）](./r03-deepen-sw-04-025.md)
26. [SPI NOR Flash 扇区擦写：NACK与错误帧处理（进阶）](./r03-deepen-sw-04-026.md)
27. [Linux spidev 事务：驱动分层与接口抽象（对照）](./r03-deepen-sw-04-027.md)
28. [SPI 事务队列与互斥：状态机与超时重试（边界与异常）](./r03-deepen-sw-04-028.md)
29. [ESP-IDF SPI DMA 与总线：边界条件与异常注入（验收）](./r03-deepen-sw-04-029.md)
30. [SPI 双线/四线扩展模式：低功耗唤醒与总线保持（量产）](./r03-deepen-sw-04-030.md)
31. [SPI NOR Flash 扇区擦写：时序模拟与位定时计算（实战）](./r03-deepen-sw-04-031.md)
32. [SPI 位操作与模拟实现：低功耗唤醒与总线保持（复盘）](./r03-deepen-sw-04-032.md)
33. [SPI 模式 0–3 配置：并发互斥与线程安全](./r03-deepen-sw-04-033.md)
34. [SPI 片选时序驱动：低功耗唤醒与总线保持（清单）](./r03-deepen-sw-04-034.md)
35. [SPI 双线/四线扩展模式：错误码与恢复策略（低功耗）](./r03-deepen-sw-04-035.md)
36. [STM32 SPI 寄存器配置：阻塞与中断模式取舍（排错）](./r03-deepen-sw-04-036.md)
37. [STM32 SPI 寄存器配置：错误码与恢复策略（量产）](./r03-deepen-sw-04-037.md)
38. [SPI Flash 读取 JEDEC ID：单元测试与mock总线（实战）](./r03-deepen-sw-04-038.md)
39. [SPI TFT 屏初始化驱动：错误码与恢复策略（复盘）](./r03-deepen-sw-04-039.md)
40. [SPI TFT 屏初始化驱动：吞吐与延迟性能分析](./r03-deepen-sw-04-040.md)
41. [SPI 事务队列与互斥：寄存器与HAL双写法（清单）](./r03-deepen-sw-04-041.md)
42. [SPI 双线/四线扩展模式：状态机与超时重试（低功耗）](./r03-deepen-sw-04-042.md)
43. [SPI CRC 与超时重试：CI门禁与回归测试（排错）](./r03-deepen-sw-04-043.md)
44. [SPI 双线/四线扩展模式：NACK与错误帧处理（面试）](./r03-deepen-sw-04-044.md)
45. [SPI DMA 全双工收发：并发互斥与线程安全（进阶）](./r03-deepen-sw-04-045.md)
46. [SPI Flash 读取 JEDEC ID：CI门禁与回归测试（对照）](./r03-deepen-sw-04-046.md)
47. [STM32 SPI 寄存器配置：寄存器与HAL双写法（边界与异常）](./r03-deepen-sw-04-047.md)
