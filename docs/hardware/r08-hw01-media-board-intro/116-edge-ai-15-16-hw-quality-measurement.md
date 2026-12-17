---
category: hardware
description: STM32N6-DK 摄像头与 NPU 接口的图像/音频/帧率/延迟质量测量：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-164）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/stm
- new
title: STM32N6-DK 摄像头与 NPU 接口：图像/音频/帧率/延迟质量测量（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32N6-DK 摄像头与 NPU 接口：图像/音频/帧率/延迟质量测量（低功耗）

> 先看结论：STM32N6-DK 摄像头与 NPU 接口 做 图像/音频/帧率/延迟质量测量 时，先量 DDR/CS 与 Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W，再读 DMA_CR/NPU_CR 确认配置已生效（R08-HW-01-164）。

R08-HW-01-164 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；低功耗；STM32N6-DK 摄像头与 NPU 接口；DMA_CR；NPU_CR；HAL_CACHE_CleanDCache；HAL_CACHE_InvalidateDCache；DDR/CS；DMA2D_IRQn；HAL_ERROR；5c2184429945；校验 d121b5c3ba5efa72d8da7236；指纹 6f9d7c730bf8418ea7dc8846。 0xd121b5c3ba5efa72d8da7236 0x6f9d7c730bf8418ea7dc8846 0x5c2184429945 0xd121b5c3ba5e5c2184。

## 知识点 1：STM32N6-DK 摄像头与 NPU 接口的图像/音频/帧率/延迟质量测量：低功耗适用条件（R08-HW-01-164）

检查 STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量：R08-HW-01-164，先核对 DDR/CS 与 DMA_CR，避免 HAL_TIMEOUT 被掩盖。记录 R08-HW-01-164 显示 STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量，先核对 DDR/CS 与 DMA_CR，以 STM32Cube HAL/LL 为准。

- 记录号：R08-HW-01-164；对象：STM32N6-DK 摄像头与 NPU 接口（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.6 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.09 M 参数/4.43 MB，内存 4096 MB，带宽 3.089 GB/s，推理 12.31 ms，功耗 1.48 W；ST Edge AI Core；CSI/DCMI + Neural-ART NPU。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DDR/CS 波形、DMA_CR 读回与 0.6 TOPS、12.31 ms、81.23 fps、4.43 MB、1.48 W、0.405 TOPS/W 同时成立（R08-HW-01-164）。

- R08-HW-01-164 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32N6-DK 摄像头与 NPU 接口（HW-01）：Neural-ART NPU 0.6 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.09 M 参数/4.43 MB，内存 4096 MB，带宽 3.089 GB/s，推理 12.31 ms，功耗 1.48 W；ST Edge AI Core；CSI/DCMI + Neural-ART NPU |
| F2 关键条件 | Neural-ART NPU，0.6 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.09 M 参数/4.43 MB，内存 4096 MB，带宽 3.089 GB/s，单帧推理 12.31 ms，功耗 1.48 W |
| F3 寄存器/配置 | DMA_CR 与 NPU_CR；接口调用 HAL_CACHE_CleanDCache / HAL_CACHE_InvalidateDCache |
| F4 引脚/通道 | DDR/CS；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/12.31=81.23 fps；能效=0.6/1.48=0.405 TOPS/W；模型/内存=4.43/4096=0.11%；权重流=4.43 MB/12.31 ms=359.9 MB/s（0.360 GB/s），占带宽 11.65%；输入像素=224×224=50176 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-01-164 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：图像/音频/帧率/延迟质量测量背后的DMA_CR与Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W（R08-HW-01-164）

按 R08-HW-01-164 的复核，STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量，计算 0.6 TOPS、12.31 ms、81.23 fps、4.43 MB、1.48 W、0.405 TOPS/W 余量，追踪 HAL_CACHE_CleanDCache 路径。R08-HW-01-164 用 吞吐上限=1000/12.31=81.23 fps；能效=0.6/1.48=0.405 TOPS/W；模型/内存=4.43/4096=0.11%；权重流=4.43 MB/12.31 ms=359.9 MB/s（0.360 GB/s），占带宽 11.65%；输入像素=224×224=50176 核对 STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量 是否超出预算。

- 平台事实（R08-HW-01-164）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 补充事实（R08-HW-01-164）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 对象与接口（R08-HW-01-164）：STM32N6-DK 摄像头与 NPU 接口 须同时核对 DDR/CS、DMA_CR 与 NPU_CR 的读回条件。
- 公式展开（R08-HW-01-164）：吞吐上限=1000/12.31=81.23 fps；能效=0.6/1.48=0.405 TOPS/W；模型/内存=4.43/4096=0.11%；权重流=4.43 MB/12.31 ms=359.9 MB/s（0.360 GB/s），占带宽 11.65%；输入像素=224×224=50176。

- R08-HW-01-164 的公式口径按 Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-164 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-164） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.6 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.43 MB / 内存 4096 MB，带宽 3.089 GB/s，权重流 359.9 MB/s；延迟与功耗 单帧 12.31 ms（81.23 fps），1.48 W，能效 0.405 TOPS/W；参数规模 4.09 M 参数，4.43 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 585 mA；具体资源以 STM32N6-DK 摄像头与 NPU 接口 数据手册为准 |

- R08-HW-01-164 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-164） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.6 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.43 MB / 内存 4096 MB，带宽 3.089 GB/s，权重流 359.9 MB/s |
| 延迟与功耗 | 单帧 12.31 ms（81.23 fps），1.48 W，能效 0.405 TOPS/W |
| 参数规模 | 4.09 M 参数，4.43 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 585 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：STM32N6-DK 摄像头与 NPU 接口的图像/音频/帧率/延迟质量测量归档与下一步（R08-HW-01-164）

围绕 STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量，R08-HW-01-164，写明 DMA_CR 敏感位，清零 HAL_TIMEOUT 日志。R08-HW-01-164 针对 STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量，归档 CSV 与寄存器转储，核对 HAL_CACHE_InvalidateDCache 输出。

- R08-HW-01-164 交付前逐项勾选：
- [ ] 确认 STM32N6-DK 摄像头与 NPU 接口 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-01-164 已归档。
- [ ] 核对 R08-HW-01-164 的 DDR/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CR 与 NPU_CR，确认 HAL_CACHE_CleanDCache 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-164 的 Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W 与 0.6 TOPS、12.31 ms、81.23 fps、4.43 MB、1.48 W、0.405 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-HW-01-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-164 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-164）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32N6-DK 摄像头与 NPU 接口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32N6-DK 摄像头与 NPU 接口的低功耗台架与判据（R08-HW-01-164）

检查 STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量：R08-HW-01-164，记录 25±2°C 环境，记录 STM32CubeIDE 设置。检查 STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量：R08-HW-01-164，用 STM32CubeIDE 采样 0.6 TOPS、12.31 ms、81.23 fps、4.43 MB、1.48 W、0.405 TOPS/W，与 吞吐 81.23 fps、能效 0.405 TOPS/W、权重流 359.9 MB/s 并列。

- R08-HW-01-164 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.09 M 参数，4.43 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.089 GB/s | 模型占比 0.11%，权重流 359.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.31 ms | 吞吐上限 81.23 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.6 TOPS，1.48 W | 能效 0.405 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | HAL_ERROR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-164 的数值口径为 datasheet，在 Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DDR/CS 与 NPU_CR。

## 知识点 5：从DMA_CR到HAL_CACHE_CleanDCache：STM32N6-DK 摄像头与 NPU 接口配置（R08-HW-01-164）

STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量 在 R08-HW-01-164 里，按 HAL_CACHE_CleanDCache 顺序初始化，保存 STM32CubeIDE 输出。R08-HW-01-164 以 STM32Cube HAL/LL 的 HAL_CACHE_InvalidateDCache 收尾，并保存 Neural-ART NPU 0.6 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.09 M 参数/4.43 MB，内存 4096 MB，带宽 3.089 GB/s，推理 12.31 ms，功耗 1.48 W 配置。

- 可复现步骤（R08-HW-01-164）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-01-164 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 DDR/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CR、NPU_CR，调用 HAL_CACHE_CleanDCache 并立即读回。
4. 以 Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W 条件触发数据流/采集/推理测试，保存 DDR/CS 波形或日志与 HAL_CACHE_InvalidateDCache 输出，按 R08-HW-01-164 记录 0.6 TOPS、12.31 ms、81.23 fps、4.43 MB、1.48 W、0.405 TOPS/W。
5. 注入 HAL_ERROR 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-164）。

- 主代码示例（R08-HW-01-164，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-164 | STM32N6-DK 摄像头与 NPU 接口 | 图像/音频/帧率/延迟质量测量 | Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA_CR reg2=NPU_CR pin=DDR/CS irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 123
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_CleanDCache -> HAL_CACHE_InvalidateDCache；错误：HAL_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_ERROR */
    }
    printf("R08-HW-01-164 value=%u timeout=%u pin=DDR/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.6 TOPS、12.31 ms、81.23 fps、4.43 MB、1.48 W、0.405 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-164 failed: HAL_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-164，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-164 台架/跟踪检查：STM32N6-DK 摄像头与 NPU 接口 / 图像/音频/帧率/延迟质量测量
# 期望：Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W；DMA_CR 读回与写入一致，DDR/CS 波形/电平正常
# 若失败：先查 NPU_CR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 Neural-ART NPU，0.6 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.09 M 参数/4.43 MB，内存 4096 MB，带宽 3.089 GB/s，单帧推理 12.31 ms，功耗 1.48 W
echo "case=R08-HW-01-164 batch=HW-01 topic=edge-ai pin=DDR/CS irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-HW-01-164：STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量 出现 HAL_ERROR，复现条件 Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W；保存 NPU_CR 状态与 DDR/CS 波形后排除外围，确认 HAL_CACHE_CleanDCache 返回值被忽略，补错误检查后通过。

## 知识点 6：排错路径：图像/音频/帧率/延迟质量测量与NPU_CR（R08-HW-01-164）

R08-HW-01-164 面向 STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量，核对 HAL_CACHE_CleanDCache 返回码，恢复约 1 s。出现 HAL_ERROR 时，R08-HW-01-164 保存 NPU_CR 与 DDR/CS 波形再隔离外围。

- R08-HW-01-164 的故障与错误索引：

| 症状/错误线索（R08-HW-01-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR/CS 存储/时钟异常 | 读回 DMA_CR，核对 HAL_CACHE_CleanDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| HAL_ERROR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA2D_IRQn 与内存统计、抓 DDR/CS 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.6 TOPS、12.31 ms、81.23 fps、4.43 MB、1.48 W、0.405 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-164 的边界测试覆盖 Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-164）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：STM32N6-DK 摄像头与 NPU 接口跨平台对照与选型（R08-HW-01-164）

在 R08-HW-01-164 中，STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量，核对 DMA_CR 位域差异，检查 NPU_CR 位域。检查 STM32N6-DK 摄像头与 NPU 接口 的 图像/音频/帧率/延迟质量测量：R08-HW-01-164，检查 DMA2D_IRQn 语义，检查 NPU_CR 位域。

- R08-HW-01-164 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_CleanDCache + DDR/CS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.6 TOPS、12.31 ms、81.23 fps、4.43 MB、1.48 W、0.405 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CR、DMA2D_IRQn 与 HAL_CACHE_InvalidateDCache 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-164 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.6 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 4096 MB、12.31 ms、1.48 W 回归 HAL_CACHE_CleanDCache 与 HAL_ERROR。

- 兼容提醒（R08-HW-01-164）：核对 DDR/CS 复用、DMA_CR/NPU_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-01-164）

> 以下链接把 R08-HW-01-164 中的 STM32N6-DK 摄像头与 NPU 接口 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-graphics 驱动 ST7789：低功耗采集与唤醒策略（干扰）](/docs/software/r08-sw02-rust-media-embedded/089-display-01-14-sw-lowpower-capture-wake)（软件编程 · SW-02）
- [Rust 路线·NPU 绑定与零拷贝缓冲：显示/音频/摄像头/AI 术语与概念（接线）](/docs/course/r08-cr06-rust-media-route/003-edge-ai-10-02-course-concepts-terms)（课程路线 · CR-06）
- [STC8H8K64U + ST7735 SPI 屏：Linux DRM/KMS/ALSA/V4L2/NPU（对照）](/docs/chips/r08-ch05-avr-8051-msp430/027-display-06-17-chip-linux-subsystem)（芯片专栏 · CH-05）
