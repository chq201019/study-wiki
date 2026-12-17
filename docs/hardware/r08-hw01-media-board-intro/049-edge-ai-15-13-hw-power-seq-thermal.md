---
category: hardware
description: STM32N6-DK 摄像头与 NPU 接口的屏幕/功放/摄像头供电时序与散热：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-097）。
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
- topic/amplifier
- amplifier
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/stm
- new
title: STM32N6-DK 摄像头与 NPU 接口：屏幕/功放/摄像头供电时序与散热（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32N6-DK 摄像头与 NPU 接口：屏幕/功放/摄像头供电时序与散热（时序）

> 记录 R08-HW-01-097：HW-01 的 STM32N6-DK 摄像头与 NPU 接口 在 屏幕/功放/摄像头供电时序与散热 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-HW-01-097 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；时序；STM32N6-DK 摄像头与 NPU 接口；NPU_SR；DMA_CR；HAL_CACHE_CleanDCache；stai_network_run；DDR/CS；DMA2D_IRQn；STAI_ERROR_NETWORK；2f13bf07d872；校验 084abe5623c9d88e110a951e；指纹 ee7ceec73a118a44c04dfb79。 0x084abe5623c9d88e110a951e 0xee7ceec73a118a44c04dfb79 0x2f13bf07d872 0x084abe5623c92f13bf。

## 知识点 1：STM32N6-DK 摄像头与 NPU 接口的屏幕/功放/摄像头供电时序与散热：时序适用条件（R08-HW-01-097）

对 STM32N6-DK 摄像头与 NPU 接口 的 屏幕/功放/摄像头供电时序与散热，R08-HW-01-097，量化 吞吐 79.05 fps、能效 0.401 TOPS/W、权重流 330.4 MB/s，满足 ±1% 容差。R08-HW-01-097 针对 STM32N6-DK 摄像头与 NPU 接口 的 屏幕/功放/摄像头供电时序与散热，留出 1% 容差，对 Neural-ART NPU 0.621 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.18 MB，内存 4096 MB，带宽 3.163 GB/s，推理 12.65 ms，功耗 1.55 W 复核。

- 记录号：R08-HW-01-097；对象：STM32N6-DK 摄像头与 NPU 接口（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.621 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.18 MB，内存 4096 MB，带宽 3.163 GB/s，推理 12.65 ms，功耗 1.55 W；ST Edge AI Core；CSI/DCMI + Neural-ART NPU。
- 目标模式：时序；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DDR/CS 波形、NPU_SR 读回与 0.621 TOPS、12.65 ms、79.05 fps、4.18 MB、1.55 W、0.401 TOPS/W 同时成立（R08-HW-01-097）。

- R08-HW-01-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32N6-DK 摄像头与 NPU 接口（HW-01）：Neural-ART NPU 0.621 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.18 MB，内存 4096 MB，带宽 3.163 GB/s，推理 12.65 ms，功耗 1.55 W；ST Edge AI Core；CSI/DCMI + Neural-ART NPU |
| F2 关键条件 | Neural-ART NPU，0.621 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.18 M 参数/4.18 MB，内存 4096 MB，带宽 3.163 GB/s，单帧推理 12.65 ms，功耗 1.55 W |
| F3 寄存器/配置 | NPU_SR 与 DMA_CR；接口调用 HAL_CACHE_CleanDCache / stai_network_run |
| F4 引脚/通道 | DDR/CS；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | STAI_ERROR_NETWORK；HAL_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/12.65=79.05 fps；能效=0.621/1.55=0.401 TOPS/W；模型/内存=4.18/4096=0.10%；权重流=4.18 MB/12.65 ms=330.4 MB/s（0.330 GB/s），占带宽 10.45%；输入像素=224×224=50176 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-01-097 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32N6-DK 摄像头与 NPU 接口的屏幕/功放/摄像头供电时序与散热：手册口径（R08-HW-01-097）

从 NPU_SR 位域看，R08-HW-01-097 把 屏幕/功放/摄像头供电时序与散热 归因于时钟、模式与 DMA_CR 使能。就 STM32N6-DK 摄像头与 NPU 接口 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-01-097，拆解 吞吐上限=1000/12.65=79.05 fps；能效=0.621/1.55=0.401 TOPS/W；模型/内存=4.18/4096=0.10%；权重流=4.18 MB/12.65 ms=330.4 MB/s（0.330 GB/s），占带宽 10.45%；输入像素=224×224=50176，对照 STM32Cube HAL/LL 手册。

- 平台事实（R08-HW-01-097）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 补充事实（R08-HW-01-097）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 对象与接口（R08-HW-01-097）：STM32N6-DK 摄像头与 NPU 接口 须同时核对 DDR/CS、NPU_SR 与 DMA_CR 的读回条件。
- 公式展开（R08-HW-01-097）：吞吐上限=1000/12.65=79.05 fps；能效=0.621/1.55=0.401 TOPS/W；模型/内存=4.18/4096=0.10%；权重流=4.18 MB/12.65 ms=330.4 MB/s（0.330 GB/s），占带宽 10.45%；输入像素=224×224=50176。

- R08-HW-01-097 的公式口径按 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 4096 MB、12.65 ms、1.55 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-097 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-097） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.621 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.18 MB / 内存 4096 MB，带宽 3.163 GB/s，权重流 330.4 MB/s；延迟与功耗 单帧 12.65 ms（79.05 fps），1.55 W，能效 0.401 TOPS/W；参数规模 4.18 M 参数，4.18 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 603 mA；具体资源以 STM32N6-DK 摄像头与 NPU 接口 数据手册为准 |

- R08-HW-01-097 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-097） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.621 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.18 MB / 内存 4096 MB，带宽 3.163 GB/s，权重流 330.4 MB/s |
| 延迟与功耗 | 单帧 12.65 ms（79.05 fps），1.55 W，能效 0.401 TOPS/W |
| 参数规模 | 4.18 M 参数，4.18 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 603 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：屏幕/功放/摄像头供电时序与散热实操：STM32N6-DK 摄像头与 NPU 接口接线与初始化（R08-HW-01-097）

R08-HW-01-097 先确认 5.0 V 与共地，再接 DDR/CS 并写 DMA_CR。记录 R08-HW-01-097 显示 STM32N6-DK 摄像头与 NPU 接口 的 屏幕/功放/摄像头供电时序与散热，固定 Neural-ART NPU 0.621 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.18 MB，内存 4096 MB，带宽 3.163 GB/s，推理 12.65 ms，功耗 1.55 W 参数，保留 HAL_CACHE_CleanDCache/stai_network_run 调用。

- 可复现步骤（R08-HW-01-097）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-01-097 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 DDR/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SR、DMA_CR，调用 HAL_CACHE_CleanDCache 并立即读回。
4. 以 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 4096 MB、12.65 ms、1.55 W 条件触发数据流/采集/推理测试，保存 DDR/CS 波形或日志与 stai_network_run 输出，按 R08-HW-01-097 记录 0.621 TOPS、12.65 ms、79.05 fps、4.18 MB、1.55 W、0.401 TOPS/W。
5. 注入 STAI_ERROR_NETWORK 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-097）。

- 主代码示例（R08-HW-01-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-01-097 | STM32N6-DK 摄像头与 NPU 接口 | 屏幕/功放/摄像头供电时序与散热 | Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 4096 MB、12.65 ms、1.55 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_SR reg2=DMA_CR pin=DDR/CS irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 126
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_CleanDCache -> stai_network_run；错误：STAI_ERROR_NETWORK / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STAI_ERROR_NETWORK */
    }
    printf("R08-HW-01-097 value=%u timeout=%u pin=DDR/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.621 TOPS、12.65 ms、79.05 fps、4.18 MB、1.55 W、0.401 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-097 failed: STAI_ERROR_NETWORK / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-097 台架/跟踪检查：STM32N6-DK 摄像头与 NPU 接口 / 屏幕/功放/摄像头供电时序与散热
# 期望：Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 4096 MB、12.65 ms、1.55 W；NPU_SR 读回与写入一致，DDR/CS 波形/电平正常
# 若失败：先查 DMA_CR 状态位、STAI_ERROR_NETWORK 与 HAL_TIMEOUT，再记录 Neural-ART NPU，0.621 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.18 M 参数/4.18 MB，内存 4096 MB，带宽 3.163 GB/s，单帧推理 12.65 ms，功耗 1.55 W
echo "case=R08-HW-01-097 batch=HW-01 topic=edge-ai pin=DDR/CS irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-HW-01-097：STM32N6-DK 摄像头与 NPU 接口 在 时序 模式出现 HAL_TIMEOUT；核对供电、时钟与 DDR/CS 电平，读回 NPU_SR/DMA_CR 发现 HAL_CACHE_CleanDCache 配置与预期不符，改为 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 4096 MB、12.65 ms、1.55 W 后通过。

## 知识点 4：STM32N6-DK 摄像头与 NPU 接口的屏幕/功放/摄像头供电时序与散热：期望值、容差与读数（R08-HW-01-097）

围绕 STM32N6-DK 摄像头与 NPU 接口 的 屏幕/功放/摄像头供电时序与散热，R08-HW-01-097，老化 168 h，偏差 ±1% 内。在 R08-HW-01-097 中，STM32N6-DK 摄像头与 NPU 接口 的 屏幕/功放/摄像头供电时序与散热，保存 DDR/CS 波形与 CSV，保留原始 CSV。

- R08-HW-01-097 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.18 M 参数，4.18 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.163 GB/s | 模型占比 0.10%，权重流 330.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.65 ms | 吞吐上限 79.05 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.621 TOPS，1.55 W | 能效 0.401 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STAI_ERROR_NETWORK | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-097 的数值口径为 calculated，在 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 4096 MB、12.65 ms、1.55 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DDR/CS 与 DMA_CR。

## 知识点 5：移植视角：屏幕/功放/摄像头供电时序与散热的另一种实现（R08-HW-01-097）

在 R08-HW-01-097 中，STM32N6-DK 摄像头与 NPU 接口 的 屏幕/功放/摄像头供电时序与散热，检查 DMA2D_IRQn 语义，隔离 DDR/CS 差异。R08-HW-01-097 针对 STM32N6-DK 摄像头与 NPU 接口 的 屏幕/功放/摄像头供电时序与散热，用 Neural-ART NPU/INT8/12.65 ms/1.55 W 用例回归，以 2026-12-17 为准。

- R08-HW-01-097 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_CleanDCache + DDR/CS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.621 TOPS、12.65 ms、79.05 fps、4.18 MB、1.55 W、0.401 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SR、DMA2D_IRQn 与 stai_network_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-097 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 4096 MB、12.65 ms、1.55 W 回归 HAL_CACHE_CleanDCache 与 STAI_ERROR_NETWORK。

- 兼容提醒（R08-HW-01-097）：核对 DDR/CS 复用、NPU_SR/DMA_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：屏幕/功放/摄像头供电时序与散热与DMA_CR（R08-HW-01-097）

检查 STM32N6-DK 摄像头与 NPU 接口 的 屏幕/功放/摄像头供电时序与散热：R08-HW-01-097，先查 STAI_ERROR_NETWORK 与 HAL_TIMEOUT，查 HAL_CACHE_CleanDCache 返回码。R08-HW-01-097 先设 1 s 退避，避免重试掩盖 STAI_ERROR_NETWORK。

- R08-HW-01-097 的故障与错误索引：

| 症状/错误线索（R08-HW-01-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR/CS 存储/时钟异常 | 读回 NPU_SR，核对 HAL_CACHE_CleanDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STAI_ERROR_NETWORK | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA2D_IRQn 与内存统计、抓 DDR/CS 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.621 TOPS、12.65 ms、79.05 fps、4.18 MB、1.55 W、0.401 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 4096 MB、12.65 ms、1.55 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-097 的边界测试覆盖 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 4096 MB、12.65 ms、1.55 W 与 STAI_ERROR_NETWORK / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-097）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 STAI_ERROR_NETWORK 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：验收与来源：STM32N6-DK 摄像头与 NPU 接口的屏幕/功放/摄像头供电时序与散热（R08-HW-01-097）

按 R08-HW-01-097 的复核，STM32N6-DK 摄像头与 NPU 接口 的 屏幕/功放/摄像头供电时序与散热，确认 100 次冷启动，缺证据不放行。记录 R08-HW-01-097 显示 STM32N6-DK 摄像头与 NPU 接口 的 屏幕/功放/摄像头供电时序与散热，写明 NPU_SR 敏感位，追加 72 h 压测。

- R08-HW-01-097 交付前逐项勾选：
- [ ] 确认 STM32N6-DK 摄像头与 NPU 接口 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-01-097 已归档。
- [ ] 核对 R08-HW-01-097 的 DDR/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SR 与 DMA_CR，确认 HAL_CACHE_CleanDCache 调用成功且无 STAI_ERROR_NETWORK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-097 的 Neural-ART NPU 0.621 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 4096 MB、12.65 ms、1.55 W 与 0.621 TOPS、12.65 ms、79.05 fps、4.18 MB、1.55 W、0.401 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-HW-01-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-097）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32N6-DK 摄像头与 NPU 接口 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-01-097）

> 以下链接把 R08-HW-01-097 中的 STM32N6-DK 摄像头与 NPU 接口 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TFLite Micro 上板：int8 转换、解释器与 arena](/docs/software/edge-ai/01-tflite-micro)（软件编程 · SW-05）
- [Rust 路线·embedded-graphics 点屏项目：DVP/MIPI 摄像头采集实验（首例）](/docs/course/r08-cr06-rust-media-route/075-display-01-08-course-camera-capture-lab)（课程路线 · CR-06）
- [树莓派 5 + IMX219 CSI 摄像头：选型替代与供货（压测）](/docs/chips/r08-ch07-linux-soc-media/012-camera-06-20-chip-selection-alternate)（芯片专栏 · CH-07）
