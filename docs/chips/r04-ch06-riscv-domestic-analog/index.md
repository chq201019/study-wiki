---
title: "RISC-V 与国产 MCU 中断 / GPIO / 定时器对照"
description: "RISC-V 与国产 MCU 中断 / GPIO / 定时器对照：共 50 篇文档"
sidebar_label: "目录"
---

# RISC-V 与国产 MCU 中断 / GPIO / 定时器对照

> 本目录共 **50 篇**。

[← 上一目录：AVR / 8051 / MSP430 中断、定时器与低功耗](../r04-ch05-avr-8051-msp-analog/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r04-ch-01-deepen/index.md)

## 目录

1. [GD32F303 ADC 与高级定时器：采样时间与输入阻抗（安全）](./001-pwm-01-03-sample-time-impedance.md)
2. [HC32F460/BL602/BL808 模拟差异：模拟前端与阈值监测（验收）](./002-adc-03-10-opamp-comparator.md)
3. [HC32F460/BL602/BL808 模拟差异：电池/温度监测（量产）](./003-battery-03-14-battery-temp-monitor.md)
4. [GD32F303 ADC 与高级定时器：ADC 校准与偏移（成本）](./004-pwm-01-15-adc-calibration-offset.md)
5. [GD32F303 ADC 与高级定时器：DMA 通道与双缓冲（排错）](./005-pwm-01-07-dma-double-buffer.md)
6. [GD32F303 ADC 与高级定时器：分辨率与参考电压（面试）](./006-pwm-01-02-resolution-vref.md)
7. [CH32V307 RISC-V 模拟外设：稳压器/PMIC 配置（热设计）](./007-power-02-13-regulator-pmic.md)
8. [HC32F460/BL602/BL808 模拟差异：电气阈值与驱动能力（实战）](./008-pwm-03-19-electrical-drive.md)
9. [GD32F303 ADC 与高级定时器：定时器与互补 PWM（复盘）](./009-pwm-01-09-advanced-timer-hrtim.md)
10. [HC32F460/BL602/BL808 模拟差异：模拟输出与滤波缓冲（标定）](./010-adc-03-11-dac-buffer.md)
11. [CH32V307 RISC-V 模拟外设：采样时间与输入阻抗（进阶）](./011-pwm-02-03-sample-time-impedance.md)
12. [CH32V307 RISC-V 模拟外设：实测基线与验收（对照）](./012-pwm-02-20-measured-baseline.md)
13. [GD32F303 ADC 与高级定时器：实测基线与验收（边界与异常）](./013-pwm-01-20-measured-baseline.md)
14. [GD32F303 ADC 与高级定时器：寄存器位域与初始化（进阶）](./014-pwm-01-05-reg-init-order.md)
15. [CH32V307 RISC-V 模拟外设：DMA 通道与双缓冲（对照）](./015-pwm-02-07-dma-double-buffer.md)
16. [HC32F460/BL602/BL808 模拟差异：采样时间与输入阻抗（边界与异常）](./016-adc-03-03-sample-time-impedance.md)
17. [CH32V307 RISC-V 模拟外设：PWM 定时器与死区](./017-pwm-02-08-pwm-deadtime.md)
18. [GD32F303 ADC 与高级定时器：电气阈值与驱动能力（清单）](./018-pwm-01-19-electrical-drive.md)
19. [HC32F460/BL602/BL808 模拟差异：分辨率与参考电压（低功耗）](./019-adc-03-02-resolution-vref.md)
20. [GD32F303 ADC 与高级定时器：引脚复用与冲突（安全）](./020-pwm-01-18-pinmux-conflict.md)
21. [CH32V307 RISC-V 模拟外设：电气阈值与驱动能力（验收）](./021-pwm-02-19-electrical-drive.md)
22. [CH32V307 RISC-V 模拟外设：跨系列移植对照（量产）](./022-pwm-02-16-cross-series-porting.md)
23. [CH32V307 RISC-V 模拟外设：电源域与低功耗（成本）](./023-power-02-12-power-domain-lowpower.md)
24. [HC32F460/BL602/BL808 模拟差异：时钟树与分频配置（排错）](./024-adc-03-04-clock-tree-divider.md)
25. [CH32V307 RISC-V 模拟外设：中断/错误标志（面试）](./025-pwm-02-06-irq-error-flags.md)
26. [HC32F460/BL602/BL808 模拟差异：外设实例与通道数量（热设计）](./026-power-03-01-instances-channels.md)
27. [GD32F303 ADC 与高级定时器：模拟前端与阈值监测（实战）](./027-pwm-01-10-opamp-comparator.md)
28. [CH32V307 RISC-V 模拟外设：HAL/LL/SDK API 映射（复盘）](./028-pwm-02-17-hal-ll-sdk-map.md)
29. [HC32F460/BL602/BL808 模拟差异：中断/错误标志（标定）](./029-adc-03-06-irq-error-flags.md)
30. [GD32F303 ADC 与高级定时器：中断/错误标志（实战）](./030-pwm-01-06-irq-error-flags.md)
31. [CH32V307 RISC-V 模拟外设：定时器与互补 PWM（复盘）](./031-pwm-02-09-advanced-timer-hrtim.md)
32. [CH32V307 RISC-V 模拟外设：时钟树与分频配置（标定）](./032-pwm-02-04-clock-tree-divider.md)
33. [CH32V307 RISC-V 模拟外设：外设实例与通道数量（进阶）](./033-pwm-02-01-instances-channels.md)
34. [CH32V307 RISC-V 模拟外设：DAC 缓冲与输出（对照）](./034-pwm-02-11-dac-buffer.md)
35. [GD32F303 ADC 与高级定时器：外设实例与通道数量（边界与异常）](./035-pwm-01-01-instances-channels.md)
36. [CH32V307 RISC-V 模拟外设：寄存器位域与初始化](./036-pwm-02-05-reg-init-order.md)
37. [HC32F460/BL602/BL808 模拟差异：HAL/LL/SDK API 映射（清单）](./037-adc-03-17-hal-ll-sdk-map.md)
38. [HC32F460/BL602/BL808 模拟差异：寄存器位域与初始化（低功耗）](./038-adc-03-05-reg-init-order.md)
39. [HC32F460/BL602/BL808 模拟差异：跨系列移植对照（安全）](./039-adc-03-16-cross-series-porting.md)
40. [HC32F460/BL602/BL808 模拟差异：DMA 通道与双缓冲（验收）](./040-adc-03-07-dma-double-buffer.md)
41. [GD32F303 ADC 与高级定时器：电池/温度监测（量产）](./041-battery-01-14-battery-temp-monitor.md)
42. [GD32F303 ADC 与高级定时器：稳压器/PMIC 配置（成本）](./042-power-01-13-regulator-pmic.md)
43. [HC32F460/BL602/BL808 模拟差异：引脚复用与冲突（排错）](./043-adc-03-18-pinmux-conflict.md)
44. [GD32F303 ADC 与高级定时器：PWM 定时器与死区（面试）](./044-pwm-01-08-pwm-deadtime.md)
45. [GD32F303 ADC 与高级定时器：跨系列移植对照（热设计）](./045-power-01-16-cross-series-porting.md)
46. [CH32V307 RISC-V 模拟外设：电池/温度监测（排错）](./046-battery-02-14-battery-temp-monitor.md)
47. [GD32F303 ADC 与高级定时器：电源域与低功耗（面试）](./047-power-01-12-power-domain-lowpower.md)
48. [HC32F460/BL602/BL808 模拟差异：电源域与低功耗（热设计）](./048-power-03-12-power-domain-lowpower.md)
49. [HC32F460/BL602/BL808 模拟差异：PWM 定时器与死区（实战）](./049-pwm-03-08-pwm-deadtime.md)
50. [CH32V307 RISC-V 模拟外设：ADC 校准与偏移（复盘）](./050-pwm-02-15-adc-calibration-offset.md)
