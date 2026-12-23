---
title: "RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗"
description: "RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗：共 40 篇文档"
sidebar_label: "目录"
---

# RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗

> 本目录共 **40 篇**。

[← 上一目录：ESP 家族 GPIO 矩阵 / 中断 / GPTimer / LEDC 与唤醒](../r08-ch02-esp-media/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r08-ch-01-deepen/index.md)

## 目录

1. [RP2040 Pico + ILI9341 SPI 屏：量产测试与配置烧录（散热）](./001-display-02-19-chip-production-test.md)
2. [RP2040 Pico + MAX98357A PIO I2S：供电/去耦与热设计（清单）](./002-audio-05-11-chip-power-thermal.md)
3. [RP2040 Pico + SSD1306 I2C OLED：GPU/DMA2D/2D 图形加速（散热）](./003-display-03-04-chip-gpu-dma2d.md)
4. [RP2040 Pico + MAX98357A PIO I2S：引脚复用与排针冲突（干扰）](./004-audio-05-08-chip-pinmux-conflict.md)
5. [RP2040 Pico + MAX98357A PIO I2S：跨系列能力差异对照（量产）](./005-audio-05-13-chip-cross-series-diff.md)
6. [RP2040 Pico + ST7789 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（移植）](./006-display-01-01-chip-display-controller.md)
7. [RP2040 Pico + SSD1306 I2C OLED：选型替代与供货（接线）](./007-display-03-20-chip-selection-alternate.md)
8. [RP2040 Pico + SSD1306 I2C OLED：低功耗显示/音频/采集模式（干扰）](./008-display-03-10-chip-lowpower-mode.md)
9. [RP2040 Pico + OV2640 PIO 采集：低功耗显示/音频/采集模式（对照）](./009-camera-08-10-chip-lowpower-mode.md)
10. [RP2040 Pico PIO 录音 INMP441：跨系列能力差异对照（接线）](./010-audio-07-13-chip-cross-series-diff.md)
11. [RP2040 Pico + OV2640 PIO 采集：Linux DRM/KMS/ALSA/V4L2/NPU（清单）](./011-camera-08-17-chip-linux-subsystem.md)
12. [RP2040 Pico + ILI9341 SPI 屏：性能基线与实测（验收）](./012-display-02-18-chip-measured-baseline.md)
13. [RP2350 Pico 2 + RGB 屏 PIO 驱动：显示控制器 LCD/LTDC/DSI 配置（标定）](./013-display-04-01-chip-display-controller.md)
14. [RP2040 Pico TensorFlow Lite Micro：低功耗显示/音频/采集模式（接线）](./014-edge-ai-09-10-chip-lowpower-mode.md)
15. [RP2040 Pico + OV2640 PIO 采集：SDK/驱动 API 与头文件（时序）](./015-camera-08-16-chip-sdk-api-header.md)
16. [RP2040 Pico + OV2640 PIO 采集：时钟树与像素/音频时钟（故障）](./016-camera-08-07-chip-clock-tree.md)
17. [RP2040 Pico + MAX98357A PIO I2S：内存带宽/LPDDR/PSRAM 预算（时序）](./017-audio-05-06-chip-memory-bandwidth.md)
18. [RP2040 Pico + OV2640 PIO 采集：时钟树与像素/音频时钟（高速）](./018-camera-08-07-chip-clock-tree.md)
19. [RP2040 Pico + OV2640 PIO 采集：寄存器位域与复位值（干扰）](./019-camera-08-15-chip-register-bitfield.md)
20. [RP2040 Pico PIO 录音 INMP441：性能基线与实测（低功耗）](./020-audio-07-18-chip-measured-baseline.md)
21. [RP2350 Pico 2 + 2.13 英寸电子纸：寄存器位域与复位值（标定）](./021-display-10-15-chip-register-bitfield.md)
22. [RP2040 Pico PWM 音频 + PAM8403：跨系列能力差异对照（时序）](./022-audio-06-13-chip-cross-series-diff.md)
23. [RP2040 Pico + ILI9341 SPI 屏：内存带宽/LPDDR/PSRAM 预算（高速）](./023-display-02-06-chip-memory-bandwidth.md)
24. [RP2040 Pico + MAX98357A PIO I2S：引脚复用与排针冲突（首例）](./024-audio-05-08-chip-pinmux-conflict.md)
25. [RP2040 Pico + ST7789 SPI 屏：勘误/限制与规避（低功耗）](./025-display-01-14-chip-errata-limit.md)
26. [RP2040 Pico + ILI9341 SPI 屏：选型替代与供货（故障）](./026-display-02-20-chip-selection-alternate.md)
27. [RP2040 Pico TensorFlow Lite Micro：时钟树与像素/音频时钟（故障）](./027-edge-ai-09-07-chip-clock-tree.md)
28. [RP2040 Pico PWM 音频 + PAM8403：低功耗显示/音频/采集模式（低功耗）](./028-audio-06-10-chip-lowpower-mode.md)
29. [RP2040 Pico PIO 录音 INMP441：性能基线与实测（驱动）](./029-audio-07-18-chip-measured-baseline.md)
30. [RP2350 Pico 2 + RGB 屏 PIO 驱动：低功耗显示/音频/采集模式（双缓冲）](./030-display-04-10-chip-lowpower-mode.md)
31. [RP2040 Pico + MAX98357A PIO I2S：低功耗显示/音频/采集模式（验收）](./031-audio-05-10-chip-lowpower-mode.md)
32. [RP2040 Pico TensorFlow Lite Micro：低功耗显示/音频/采集模式（故障）](./032-edge-ai-09-10-chip-lowpower-mode.md)
33. [RP2040 Pico + MAX98357A PIO I2S：供电/去耦与热设计（双缓冲）](./033-audio-05-11-chip-power-thermal.md)
34. [RP2040 Pico + ST7789 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（接线）](./034-display-01-01-chip-display-controller.md)
35. [RP2040 Pico + ILI9341 SPI 屏：寄存器位域与复位值（干扰）](./035-display-02-15-chip-register-bitfield.md)
36. [RP2040 Pico TensorFlow Lite Micro：AI 模型存储/启动与安全（时序）](./036-edge-ai-09-12-chip-model-storage-boot.md)
37. [RP2040 Pico TensorFlow Lite Micro：DMA 通道与双核任务分配（移植）](./037-edge-ai-09-09-chip-dma-dualcore.md)
38. [RP2040 Pico + OV2640 PIO 采集：量产测试与配置烧录（移植）](./038-camera-08-19-chip-production-test.md)
39. [RP2040 Pico + MAX98357A PIO I2S：引脚复用与排针冲突（驱动）](./039-audio-05-08-chip-pinmux-conflict.md)
40. [RP2040 Pico + OV2640 PIO 采集：Linux DRM/KMS/ALSA/V4L2/NPU](./040-camera-08-17-chip-linux-subsystem.md)
