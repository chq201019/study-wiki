---
title: "时序图与数据手册阅读：中断 / 复位 / PWM / 看门狗"
description: "时序图与数据手册阅读：中断 / 复位 / PWM / 看门狗：共 54 篇文档"
sidebar_label: "目录"
---

# 时序图与数据手册阅读：中断 / 复位 / PWM / 看门狗

> 本目录共 **54 篇**。

[← 上一目录：时钟树 / 定时器寄存器 / 中断向量 / 低功耗模式对照](../r08-rf06-registers-config/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：速查表入口与 GPIO/中断/定时器主题导航 →](../r08-rf-01-deepen/index.md)

## 目录

1. [SPI 屏刷新与命令时序阅读表：跨型号 API 对照表（驱动）](./001-display-01-11-ref-cross-api-compare.md)
2. [PDM 时钟/OSR/抽取时序阅读表：错误码与故障索引（驱动）](./002-audio-05-09-ref-error-index.md)
3. [SPI 屏刷新与命令时序阅读表：资料版本与勘误入口](./003-display-01-15-ref-version-errata.md)
4. [SPI 屏刷新与命令时序阅读表：测试点与仪器接线表（驱动）](./004-display-01-17-ref-testpoint-instrument.md)
5. [LVDS 像素时钟与双通道时序表：引脚映射与接口总表（双缓冲）](./005-display-03-02-ref-pin-table.md)
6. [I2S 采样率/BCLK/LRCK 时序阅读表：音频采样/位深/时钟/功率表（双缓冲）](./006-audio-04-06-ref-audio-clock-table.md)
7. [MIPI CSI-2 Lane 速率/带宽/时序表：错误码与故障索引（驱动）](./007-camera-08-09-ref-error-index.md)
8. [LVDS 像素时钟与双通道时序表：故障排查决策树（清单）](./008-display-03-10-ref-fault-decision.md)
9. [摄像头曝光/帧时长/快门时序表：引脚映射与接口总表（驱动）](./009-camera-09-02-ref-pin-table.md)
10. [SPI 屏刷新与命令时序阅读表：寄存器与位域速查（高速）](./010-display-01-04-ref-register-table.md)
11. [DVP PCLK/VSYNC/HREF 时序阅读表：迁移步骤与检查表（双缓冲）](./011-camera-07-12-ref-migration-step.md)
12. [摄像头曝光/帧时长/快门时序表：引脚映射与接口总表（首例）](./012-camera-09-02-ref-pin-table.md)
13. [DVP PCLK/VSYNC/HREF 时序阅读表：摄像头分辨率/接口/带宽表（标定）](./013-camera-07-07-ref-camera-bandwidth-table.md)
14. [PDM 时钟/OSR/抽取时序阅读表：寄存器与位域速查（对照）](./014-audio-05-04-ref-register-table.md)
15. [摄像头曝光/帧时长/快门时序表：性能/质量指标基线表（高速）](./015-camera-09-20-ref-quality-metric-baseline.md)
16. [I2S 采样率/BCLK/LRCK 时序阅读表：资料版本与勘误入口（量化）](./016-audio-04-15-ref-version-errata.md)
17. [NPU 推理时延/带宽/内存占用表：跨型号 API 对照表（量化）](./017-edge-ai-10-11-ref-cross-api-compare.md)
18. [DVP PCLK/VSYNC/HREF 时序阅读表：安全/隐私/许可清单（干扰）](./018-camera-07-19-ref-security-privacy-license.md)
19. [功放使能/静音/爆音时序表：寄存器与位域速查（高速）](./019-audio-06-04-ref-register-table.md)
20. [功放使能/静音/爆音时序表：兼容矩阵与选型表（低功耗）](./020-audio-06-14-ref-compat-selection.md)
21. [DVP PCLK/VSYNC/HREF 时序阅读表：摄像头分辨率/接口/带宽表（移植）](./021-camera-07-07-ref-camera-bandwidth-table.md)
22. [I2S 采样率/BCLK/LRCK 时序阅读表：跨型号 API 对照表（压测）](./022-audio-04-11-ref-cross-api-compare.md)
23. [摄像头曝光/帧时长/快门时序表：寄存器与位域速查（标定）](./023-camera-09-04-ref-register-table.md)
24. [PDM 时钟/OSR/抽取时序阅读表：迁移步骤与检查表（量化）](./024-audio-05-12-ref-migration-step.md)
25. [SPI 屏刷新与命令时序阅读表：错误码与故障索引（低功耗）](./025-display-01-09-ref-error-index.md)
26. [LVDS 像素时钟与双通道时序表：量产校准与检查表（干扰）](./026-display-03-18-ref-production-calibration.md)
27. [SPI 屏刷新与命令时序阅读表：故障排查决策树（压测）](./027-display-01-10-ref-fault-decision.md)
28. [SPI 屏刷新与命令时序阅读表：模块接线与电平对照表（时序）](./028-display-01-03-ref-wiring-table.md)
29. [功放使能/静音/爆音时序表：索引入口与主题导航（双缓冲）](./029-audio-06-01-ref-index-nav.md)
30. [MIPI DSI 时序与像素时钟阅读表：量产校准与检查表（首例）](./030-display-02-18-ref-production-calibration.md)
31. [MIPI CSI-2 Lane 速率/带宽/时序表：迁移步骤与检查表（验收）](./031-camera-08-12-ref-migration-step.md)
32. [SPI 屏刷新与命令时序阅读表：测试点与仪器接线表（接线）](./032-display-01-17-ref-testpoint-instrument.md)
33. [LVDS 像素时钟与双通道时序表：命令与工具链速查（压测）](./033-display-03-16-ref-command-toolchain.md)
34. [MIPI CSI-2 Lane 速率/带宽/时序表：寄存器与位域速查（高速）](./034-camera-08-04-ref-register-table.md)
35. [功放使能/静音/爆音时序表：故障排查决策树](./035-audio-06-10-ref-fault-decision.md)
36. [摄像头曝光/帧时长/快门时序表：性能/质量指标基线表（散热）](./036-camera-09-20-ref-quality-metric-baseline.md)
37. [DVP PCLK/VSYNC/HREF 时序阅读表：量产校准与检查表（散热）](./037-camera-07-18-ref-production-calibration.md)
38. [摄像头曝光/帧时长/快门时序表：跨型号 API 对照表（标定）](./038-camera-09-11-ref-cross-api-compare.md)
39. [I2S 采样率/BCLK/LRCK 时序阅读表：资料版本与勘误入口（时序）](./039-audio-04-15-ref-version-errata.md)
40. [摄像头曝光/帧时长/快门时序表：索引入口与主题导航（清单）](./040-camera-09-01-ref-index-nav.md)
41. [LVDS 像素时钟与双通道时序表：跨型号 API 对照表（故障）](./041-display-03-11-ref-cross-api-compare.md)
42. [PDM 时钟/OSR/抽取时序阅读表：测试点与仪器接线表（移植）](./042-audio-05-17-ref-testpoint-instrument.md)
43. [NPU 推理时延/带宽/内存占用表：索引入口与主题导航（干扰）](./043-edge-ai-10-01-ref-index-nav.md)
44. [DVP PCLK/VSYNC/HREF 时序阅读表：寄存器与位域速查（干扰）](./044-camera-07-04-ref-register-table.md)
45. [PDM 时钟/OSR/抽取时序阅读表：命令与工具链速查（量产）](./045-audio-05-16-ref-command-toolchain.md)
46. [LVDS 像素时钟与双通道时序表：显示分辨率/时序/背光表（移植）](./046-display-03-05-ref-display-timing-table.md)
47. [SPI 屏刷新与命令时序阅读表：测试点与仪器接线表（低功耗）](./047-display-01-17-ref-testpoint-instrument.md)
48. [MIPI DSI 时序与像素时钟阅读表：兼容矩阵与选型表（验收）](./048-display-02-14-ref-compat-selection.md)
49. [MIPI CSI-2 Lane 速率/带宽/时序表：命令与工具链速查（时序）](./049-camera-08-16-ref-command-toolchain.md)
50. [SPI 屏刷新与命令时序阅读表：资料版本与勘误入口（干扰）](./050-display-01-15-ref-version-errata.md)
51. [MIPI CSI-2 Lane 速率/带宽/时序表：迁移步骤与检查表（低功耗）](./051-camera-08-12-ref-migration-step.md)
52. [DVP PCLK/VSYNC/HREF 时序阅读表：引脚映射与接口总表（首例）](./052-camera-07-02-ref-pin-table.md)
53. [DVP PCLK/VSYNC/HREF 时序阅读表：故障排查决策树（量产）](./053-camera-07-10-ref-fault-decision.md)
54. [LVDS 像素时钟与双通道时序表：错误码与故障索引（对照）](./054-display-03-09-ref-error-index.md)
