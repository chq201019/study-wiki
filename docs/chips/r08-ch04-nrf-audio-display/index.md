---
title: "nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时"
description: "nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时：共 35 篇文档"
sidebar_label: "目录"
---

# nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时

> 本目录共 **35 篇**。

[← 上一目录：RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗](../r08-ch03-rp2040-rp2350/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r08-ch-01-deepen/index.md)

## 目录

1. [nRF5340 DK + 外部 SPI 摄像头桥：DMA 通道与双核任务分配（驱动）](./001-camera-06-09-chip-dma-dualcore.md)
2. [nRF5340 DK + PDM MP34DT05：寄存器位域与复位值（驱动）](./002-audio-04-15-chip-register-bitfield.md)
3. [nRF5340 DK + ST7789 SPI 屏：性能基线与实测（对照）](./003-display-02-18-chip-measured-baseline.md)
4. [nRF52840 + SH1106 低功耗 OLED 面板：跨系列能力差异对照（故障）](./004-display-08-13-chip-cross-series-diff.md)
5. [nRF52840 DK + SSD1306 I2C OLED：时钟树与像素/音频时钟（高速）](./005-display-01-07-chip-clock-tree.md)
6. [nRF5340 DK + ST7789 SPI 屏：引脚复用与排针冲突（标定）](./006-display-02-08-chip-pinmux-conflict.md)
7. [nRF52840 + SH1106 低功耗 OLED 面板：勘误/限制与规避（高速）](./007-display-08-14-chip-errata-limit.md)
8. [nRF5340 Edge Impulse 关键词识别：跨系列能力差异对照（双缓冲）](./008-edge-ai-07-13-chip-cross-series-diff.md)
9. [nRF5340 Edge Impulse 关键词识别：寄存器位域与复位值（双缓冲）](./009-edge-ai-07-15-chip-register-bitfield.md)
10. [nRF52840 DK + I2S MAX98357A：量产测试与配置烧录（压测）](./010-audio-03-19-chip-production-test.md)
11. [nRF5340 Edge Impulse 关键词识别：GPU/DMA2D/2D 图形加速（低功耗）](./011-edge-ai-07-04-chip-gpu-dma2d.md)
12. [nRF5340 DK + ST7789 SPI 屏：供电/去耦与热设计（驱动）](./012-display-02-11-chip-power-thermal.md)
13. [nRF5340 DK + ST7789 SPI 屏：Linux DRM/KMS/ALSA/V4L2/NPU（量产）](./013-display-02-17-chip-linux-subsystem.md)
14. [nRF52840 DK + SSD1306 I2C OLED：内存带宽/LPDDR/PSRAM 预算（接线）](./014-display-01-06-chip-memory-bandwidth.md)
15. [nRF5340 DK + ST7789 SPI 屏：性能基线与实测（标定）](./015-display-02-18-chip-measured-baseline.md)
16. [nRF52840 DK + SSD1306 I2C OLED：GPU/DMA2D/2D 图形加速（低功耗）](./016-display-01-04-chip-gpu-dma2d.md)
17. [nRF54L15 DK + I2S MEMS 麦克风：供电/去耦与热设计（干扰）](./017-audio-05-11-chip-power-thermal.md)
18. [nRF52840 + SH1106 低功耗 OLED 面板：低功耗显示/音频/采集模式（首例）](./018-display-08-10-chip-lowpower-mode.md)
19. [nRF5340 Edge Impulse 关键词识别：勘误/限制与规避（验收）](./019-edge-ai-07-14-chip-errata-limit.md)
20. [nRF5340 Edge Impulse 关键词识别：GPU/DMA2D/2D 图形加速（双缓冲）](./020-edge-ai-07-04-chip-gpu-dma2d.md)
21. [nRF52840 DK + SSD1306 I2C OLED：性能基线与实测（双缓冲）](./021-display-01-18-chip-measured-baseline.md)
22. [nRF5340 DK + PDM MP34DT05：量产测试与配置烧录（移植）](./022-audio-04-19-chip-production-test.md)
23. [nRF52840 DK + SSD1306 I2C OLED：勘误/限制与规避（接线）](./023-display-01-14-chip-errata-limit.md)
24. [nRF5340 Edge Impulse 关键词识别：寄存器位域与复位值（干扰）](./024-edge-ai-07-15-chip-register-bitfield.md)
25. [nRF52840 DK + SSD1306 I2C OLED：跨系列能力差异对照](./025-display-01-13-chip-cross-series-diff.md)
26. [nRF5340 DK + 外部 SPI 摄像头桥：内存带宽/LPDDR/PSRAM 预算（双缓冲）](./026-camera-06-06-chip-memory-bandwidth.md)
27. [nRF52840 DK + SSD1306 I2C OLED：勘误/限制与规避（低功耗）](./027-display-01-14-chip-errata-limit.md)
28. [nRF54L15 DK + I2S MEMS 麦克风：性能基线与实测（双缓冲）](./028-audio-05-18-chip-measured-baseline.md)
29. [nRF52840 + SH1106 低功耗 OLED 面板：性能基线与实测（故障）](./029-display-08-18-chip-measured-baseline.md)
30. [nRF52840 DK + I2S MAX98357A：寄存器位域与复位值（首例）](./030-audio-03-15-chip-register-bitfield.md)
31. [nRF52840 DK + SSD1306 I2C OLED：引脚复用与排针冲突（移植）](./031-display-01-08-chip-pinmux-conflict.md)
32. [nRF5340 DK + 外部 SPI 摄像头桥：摄像头接口 DVP/DCMI/CSI 配置（量产）](./032-camera-06-03-chip-camera-interface.md)
33. [nRF52840 DK + I2S MAX98357A：Linux DRM/KMS/ALSA/V4L2/NPU（量化）](./033-audio-03-17-chip-linux-subsystem.md)
34. [nRF5340 DK + ST7789 SPI 屏：选型替代与供货（量产）](./034-display-02-20-chip-selection-alternate.md)
35. [nRF52840 DK + I2S MAX98357A：内存带宽/LPDDR/PSRAM 预算（对照）](./035-audio-03-06-chip-memory-bandwidth.md)
