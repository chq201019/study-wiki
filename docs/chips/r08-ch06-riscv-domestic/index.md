---
title: "RISC-V 与国产 MCU 中断 / GPIO / 定时器对照"
description: "RISC-V 与国产 MCU 中断 / GPIO / 定时器对照：共 50 篇文档"
sidebar_label: "目录"
---

# RISC-V 与国产 MCU 中断 / GPIO / 定时器对照

> 本目录共 **50 篇**。

[← 上一目录：AVR / 8051 / MSP430 中断、定时器与低功耗](../r08-ch05-avr-8051-msp430/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r08-ch-01-deepen/index.md)

## 目录

1. [GD32F407 + ILI9341 SPI 屏：寄存器位域与复位值（时序）](./001-display-02-15-chip-register-bitfield.md)
2. [GD32F407 + I2S ES8388 Codec：内存带宽/LPDDR/PSRAM 预算（接线）](./002-audio-05-06-chip-memory-bandwidth.md)
3. [CH32V307 + I2S MAX98357A：低功耗显示/音频/采集模式（故障）](./003-audio-04-10-chip-lowpower-mode.md)
4. [Kendryte K210 KPU 摄像头开发板：时钟树与像素/音频时钟（散热）](./004-edge-ai-09-07-chip-clock-tree.md)
5. [GD32H759 + RGB 屏与 JPEG 解码：选型替代与供货（故障）](./005-display-03-20-chip-selection-alternate.md)
6. [BL808 三核 RISC-V NPU 视觉：DMA 通道与双核任务分配（双缓冲）](./006-edge-ai-10-09-chip-dma-dualcore.md)
7. [GD32F407 + I2S ES8388 Codec：GPU/DMA2D/2D 图形加速（干扰）](./007-audio-05-04-chip-gpu-dma2d.md)
8. [CH32V307 + ST7789 SPI 屏：跨系列能力差异对照（验收）](./008-display-01-13-chip-cross-series-diff.md)
9. [CH32V307 + ST7789 SPI 屏：选型替代与供货（低功耗）](./009-display-01-20-chip-selection-alternate.md)
10. [GD32F407 + I2S ES8388 Codec：选型替代与供货](./010-audio-05-20-chip-selection-alternate.md)
11. [GD32F407 + I2S ES8388 Codec：性能基线与实测（对照）](./011-audio-05-18-chip-measured-baseline.md)
12. [GD32H759 + RGB 屏与 JPEG 解码：勘误/限制与规避（双缓冲）](./012-display-03-14-chip-errata-limit.md)
13. [CH32V307 + DVP OV2640：内存带宽/LPDDR/PSRAM 预算（散热）](./013-camera-06-06-chip-memory-bandwidth.md)
14. [CH32V307 + ST7789 SPI 屏：DMA 通道与双核任务分配（清单）](./014-display-01-09-chip-dma-dualcore.md)
15. [BL808 + MIPI CSI IMX219：内存带宽/LPDDR/PSRAM 预算（首例）](./015-camera-08-06-chip-memory-bandwidth.md)
16. [CH32V307 + ST7789 SPI 屏：引脚复用与排针冲突（接线）](./016-display-01-08-chip-pinmux-conflict.md)
17. [CH32V307 + ST7789 SPI 屏：SDK/驱动 API 与头文件（标定）](./017-display-01-16-chip-sdk-api-header.md)
18. [CH32V307 + DVP OV2640：选型替代与供货（高速）](./018-camera-06-20-chip-selection-alternate.md)
19. [GD32F407 + ILI9341 SPI 屏：DMA 通道与双核任务分配](./019-display-02-09-chip-dma-dualcore.md)
20. [HC32F460 + DVP OV5640：内存带宽/LPDDR/PSRAM 预算（接线）](./020-camera-07-06-chip-memory-bandwidth.md)
21. [GD32F407 + ILI9341 SPI 屏：跨系列能力差异对照（清单）](./021-display-02-13-chip-cross-series-diff.md)
22. [BL808 + MIPI CSI IMX219：供电/去耦与热设计（干扰）](./022-camera-08-11-chip-power-thermal.md)
23. [GD32H759 + RGB 屏与 JPEG 解码：DMA 通道与双核任务分配（移植）](./023-display-03-09-chip-dma-dualcore.md)
24. [BL808 三核 RISC-V NPU 视觉：内存带宽/LPDDR/PSRAM 预算（高速）](./024-edge-ai-10-06-chip-memory-bandwidth.md)
25. [Kendryte K210 KPU 摄像头开发板：量产测试与配置烧录](./025-edge-ai-09-19-chip-production-test.md)
26. [CH32V307 + I2S MAX98357A：Linux DRM/KMS/ALSA/V4L2/NPU（验收）](./026-audio-04-17-chip-linux-subsystem.md)
27. [CH32V307 + I2S MAX98357A：寄存器位域与复位值（接线）](./027-audio-04-15-chip-register-bitfield.md)
28. [GD32H759 + RGB 屏与 JPEG 解码：跨系列能力差异对照（量化）](./028-display-03-13-chip-cross-series-diff.md)
29. [GD32F407 + ILI9341 SPI 屏：性能基线与实测（验收）](./029-display-02-18-chip-measured-baseline.md)
30. [BL808 三核 RISC-V NPU 视觉：低功耗显示/音频/采集模式（接线）](./030-edge-ai-10-10-chip-lowpower-mode.md)
31. [GD32F407 + I2S ES8388 Codec：供电/去耦与热设计（标定）](./031-audio-05-11-chip-power-thermal.md)
32. [GD32F407 + I2S ES8388 Codec：引脚复用与排针冲突（散热）](./032-audio-05-08-chip-pinmux-conflict.md)
33. [HC32F460 + DVP OV5640：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）](./033-camera-07-17-chip-linux-subsystem.md)
34. [BL808 + MIPI CSI IMX219：时钟树与像素/音频时钟（故障）](./034-camera-08-07-chip-clock-tree.md)
35. [CH32V307 + DVP OV2640：性能基线与实测（首例）](./035-camera-06-18-chip-measured-baseline.md)
36. [GD32F407 + I2S ES8388 Codec：低功耗显示/音频/采集模式（驱动）](./036-audio-05-10-chip-lowpower-mode.md)
37. [HC32F460 + DVP OV5640：引脚复用与排针冲突（散热）](./037-camera-07-08-chip-pinmux-conflict.md)
38. [CH32V307 + DVP OV2640：性能基线与实测（时序）](./038-camera-06-18-chip-measured-baseline.md)
39. [BL808 三核 RISC-V NPU 视觉：GPU/DMA2D/2D 图形加速（散热）](./039-edge-ai-10-04-chip-gpu-dma2d.md)
40. [BL808 三核 RISC-V NPU 视觉：DMA 通道与双核任务分配（验收）](./040-edge-ai-10-09-chip-dma-dualcore.md)
41. [Kendryte K210 KPU 摄像头开发板：时钟树与像素/音频时钟（标定）](./041-edge-ai-09-07-chip-clock-tree.md)
42. [HC32F460 + DVP OV5640：引脚复用与排针冲突（双缓冲）](./042-camera-07-08-chip-pinmux-conflict.md)
43. [Kendryte K210 KPU 摄像头开发板：SDK/驱动 API 与头文件](./043-edge-ai-09-16-chip-sdk-api-header.md)
44. [CH32V307 + ST7789 SPI 屏：勘误/限制与规避（双缓冲）](./044-display-01-14-chip-errata-limit.md)
45. [BL808 + MIPI CSI IMX219：SDK/驱动 API 与头文件（压测）](./045-camera-08-16-chip-sdk-api-header.md)
46. [GD32H759 + RGB 屏与 JPEG 解码：低功耗显示/音频/采集模式（标定）](./046-display-03-10-chip-lowpower-mode.md)
47. [CH32V307 + ST7789 SPI 屏：内存带宽/LPDDR/PSRAM 预算（干扰）](./047-display-01-06-chip-memory-bandwidth.md)
48. [BL808 三核 RISC-V NPU 视觉：跨系列能力差异对照（量化）](./048-edge-ai-10-13-chip-cross-series-diff.md)
49. [Kendryte K210 KPU 摄像头开发板：内存带宽/LPDDR/PSRAM 预算（标定）](./049-edge-ai-09-06-chip-memory-bandwidth.md)
50. [CH32V307 + DVP OV2640：引脚复用与排针冲突（移植）](./050-camera-06-08-chip-pinmux-conflict.md)
