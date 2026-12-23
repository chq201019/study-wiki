---
title: "RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗"
description: "RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗：共 40 篇文档"
sidebar_label: "目录"
---

# RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗

> 本目录共 **40 篇**。

[← 上一目录：ESP 家族 GPIO 矩阵 / 中断 / GPTimer / LEDC 与唤醒](../r04-ch02-esp-analog/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r04-ch-01-deepen/index.md)

## 目录

1. [Pico 2 W 无线电源差异：分辨率与参考电压（量产）](./001-power-04-02-resolution-vref.md)
2. [Pico 电源管理与温度：ADC 校准与偏移（成本）](./002-power-03-15-adc-calibration-offset.md)
3. [Pico 2 W 无线电源差异：ADC 校准与偏移（验收）](./003-power-04-15-adc-calibration-offset.md)
4. [Pico 电源管理与温度：PWM 定时器与死区（量产）](./004-power-03-08-pwm-deadtime.md)
5. [Pico 电源管理与温度：定时器与互补 PWM（成本）](./005-power-03-09-advanced-timer-hrtim.md)
6. [RP2350 扩展 ADC 与 PWM：外设实例与通道数量（排错）](./006-pwm-02-01-instances-channels.md)
7. [RP2350 扩展 ADC 与 PWM：稳压器/PMIC 配置（面试）](./007-power-02-13-regulator-pmic.md)
8. [RP2350 扩展 ADC 与 PWM：电池/温度监测（热设计）](./008-battery-02-14-battery-temp-monitor.md)
9. [Pico 2 W 无线电源差异：中断/错误标志（实战）](./009-power-04-06-irq-error-flags.md)
10. [RP2040 ADC 与 PWM：稳压器/PMIC 配置（复盘）](./010-power-01-13-regulator-pmic.md)
11. [RP2350 扩展 ADC 与 PWM：采样时间与输入阻抗（标定）](./011-pwm-02-03-sample-time-impedance.md)
12. [Pico 2 W 无线电源差异：电气阈值与驱动能力（进阶）](./012-power-04-19-electrical-drive.md)
13. [RP2040 ADC 与 PWM：电池/温度监测（对照）](./013-battery-01-14-battery-temp-monitor.md)
14. [Pico 2 W 无线电源差异：HAL/LL/SDK API 映射（边界与异常）](./014-power-04-17-hal-ll-sdk-map.md)
15. [Pico 电源管理与温度：模拟输出与滤波缓冲](./015-power-03-11-dac-buffer.md)
16. [RP2350 扩展 ADC 与 PWM：中断/错误标志（清单）](./016-pwm-02-06-irq-error-flags.md)
17. [Pico 电源管理与温度：中断/错误标志（低功耗）](./017-power-03-06-irq-error-flags.md)
18. [Pico 2 W 无线电源差异：电池/温度监测（安全）](./018-battery-04-14-battery-temp-monitor.md)
19. [Pico 电源管理与温度：引脚复用与冲突（清单）](./019-power-03-18-pinmux-conflict.md)
20. [Pico 2 W 无线电源差异：PWM 定时器与死区（低功耗）](./020-power-04-08-pwm-deadtime.md)
21. [Pico 电源管理与温度：电源域与低功耗（安全）](./021-power-03-12-power-domain-lowpower.md)
22. [Pico 2 W 无线电源差异：时钟树与分频配置（验收）](./022-power-04-04-clock-tree-divider.md)
23. [Pico 2 W 无线电源差异：实测基线与验收（量产）](./023-power-04-20-measured-baseline.md)
24. [Pico 电源管理与温度：稳压器/PMIC 配置（成本）](./024-power-03-13-regulator-pmic.md)
25. [RP2040 ADC 与 PWM：DMA 通道与双缓冲（排错）](./025-pwm-01-07-dma-double-buffer.md)
26. [RP2040 ADC 与 PWM：电源域与低功耗（面试）](./026-power-01-12-power-domain-lowpower.md)
27. [RP2040 ADC 与 PWM：HAL/LL/SDK API 映射（热设计）](./027-power-01-17-hal-ll-sdk-map.md)
28. [Pico 电源管理与温度：寄存器位域与初始化（实战）](./028-power-03-05-reg-init-order.md)
29. [Pico 电源管理与温度：DMA 通道与双缓冲（复盘）](./029-power-03-07-dma-double-buffer.md)
30. [RP2040 ADC 与 PWM：定时器与互补 PWM（标定）](./030-pwm-01-09-advanced-timer-hrtim.md)
31. [Pico 2 W 无线电源差异：引脚复用与冲突（进阶）](./031-power-04-18-pinmux-conflict.md)
32. [RP2350 扩展 ADC 与 PWM：电源域与低功耗（对照）](./032-power-02-12-power-domain-lowpower.md)
33. [RP2040 ADC 与 PWM：中断/错误标志（边界与异常）](./033-pwm-01-06-irq-error-flags.md)
34. [RP2350 扩展 ADC 与 PWM：跨系列移植对照](./034-pwm-02-16-cross-series-porting.md)
35. [RP2350 扩展 ADC 与 PWM：PWM 定时器与死区（对照）](./035-pwm-02-08-pwm-deadtime.md)
36. [Pico 2 W 无线电源差异：稳压器/PMIC 配置（边界与异常）](./036-power-04-13-regulator-pmic.md)
37. [RP2040 ADC 与 PWM：引脚复用与冲突](./037-pwm-01-18-pinmux-conflict.md)
38. [Pico 2 W 无线电源差异：定时器与互补 PWM（清单）](./038-power-04-09-advanced-timer-hrtim.md)
39. [RP2040 ADC 与 PWM：PWM 定时器与死区（低功耗）](./039-pwm-01-08-pwm-deadtime.md)
40. [RP2040 ADC 与 PWM：分辨率与参考电压（安全）](./040-pwm-01-02-resolution-vref.md)
