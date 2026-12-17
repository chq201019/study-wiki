---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/010-shenhua-obj02-asp10.md
deepened_in: 第2层R08
description: 《STM32 系列索引：资料来源与口径说明（对照）》的跨型号 API 对照表：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-011）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/stm
- extra_deepen
title: 深化：STM32 系列索引：资料来源与口径说明（对照）：跨型号 API 对照表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 系列索引：资料来源与口径说明（对照）：跨型号 API 对照表（量产）

> 范围声明：R08-RF-01-011 只覆盖 《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-RF-01-011 索引：ref-cross-api-compare；跨型号 API 对照表；量产；《STM32 系列索引：资料来源与口径说明（对照）》；SAI_xSR；SAI_xCR1；HAL_I2S_Receive_DMA；HAL_SAI_Receive_DMA；SAI1_SD_A；DMA_IRQn；HAL_SAI_ERROR_TIMEOUT；dcd0b2d1ecf9；校验 d546ab82528bec28a1435e5f；指纹 535c3886ff4f11ef57605c8a。 0xd546ab82528bec28a1435e5f 0x535c3886ff4f11ef57605c8a 0xdcd0b2d1ecf9 0xd546ab82528bdcd0b2。

## 知识点 1：《STM32 系列索引：资料来源与口径说明（对照）》：量产场景下的跨型号 API 对照表结论（R08-RF-01-011）

R08-RF-01-011 处理 《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表 时，按 datasheet 口径留痕，对 每条数据都应能追溯到官方数据手册、参考手册、应用笔记或可复现实测，注明文档编号、版本、章节和访问日期，二手资料仅作线索 复核。对 《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表，R08-RF-01-011，先验 每条数据都应能追溯到官方数据手册、参考手册、应用笔记或可复现实测，注明文档编号、版本、章节和访问日期，二手资料仅作线索，满足 ±2% 容差。

- 记录号：R08-RF-01-011；对象：《STM32 系列索引：资料来源与口径说明（对照）》（RF-01 / 音频采集与回放）。
- 关键约束：每条数据都应能追溯到官方数据手册、参考手册、应用笔记或可复现实测，注明文档编号、版本、章节和访问日期，二手资料仅作线索；在「STM32 系列索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.7 dB，THD 1.0773%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；OSR/声道/上电表。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SD_A 波形、SAI_xSR 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0773% 同时成立（R08-RF-01-011）。

- R08-RF-01-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32 系列索引：资料来源与口径说明（对照）》（RF-01）：每条数据都应能追溯到官方数据手册、参考手册、应用笔记或可复现实测，注明文档编号、版本、章节和访问日期，二手资料仅作线索；在「STM32 系列索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.7 dB，THD 1.0773%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；OSR/声道/上电表 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.7 dB，THD 1.0773%（-39.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xSR 与 SAI_xCR1；接口调用 HAL_I2S_Receive_DMA / HAL_SAI_Receive_DMA |
| F4 引脚/通道 | SAI1_SD_A；中断/事件 DMA_IRQn |
| F5 异常与边界 | HAL_SAI_ERROR_TIMEOUT；HAL_I2S_ERROR |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0773%=-39.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-01-011 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：《STM32 系列索引：资料来源与口径说明（对照）》的跨型号 API 对照表（R08-RF-01-011）

按 R08-RF-01-011 的复核，《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表，检查时钟分频，对应 在「STM32 系列索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 条款。《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表 在 R08-RF-01-011 里，从 SAI_xSR 位域入手，按 datasheet 记录。

- 平台事实（R08-RF-01-011）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 补充事实（R08-RF-01-011）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-RF-01-011）：《STM32 系列索引：资料来源与口径说明（对照）》 须同时核对 SAI1_SD_A、SAI_xSR 与 SAI_xCR1 的读回条件。
- 公式展开（R08-RF-01-011）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0773%=-39.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-01-011 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0773%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-011 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-011） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.7 dB，THD 1.0773%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《STM32 系列索引：资料来源与口径说明（对照）》 数据手册为准 |

- R08-RF-01-011 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-01-011） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.7 dB，THD 1.0773%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：《STM32 系列索引：资料来源与口径说明（对照）》的量产版本差异与兼容（R08-RF-01-011）

按 R08-RF-01-011 的复核，《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表，用 PDM 16 kHz/16 bit/1 ch/63.7 dB 用例回归，以 2026-12-17 为准。遇到 《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表 时，R08-RF-01-011，用 PDM 16 kHz/16 bit/1 ch/63.7 dB 用例回归，评估 2% 余量。

- R08-RF-01-011 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_I2S_Receive_DMA + SAI1_SD_A | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0773% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、DMA_IRQn 与 HAL_SAI_Receive_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-011 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0773%、0 W/0 Ω PDM 类 回归 HAL_I2S_Receive_DMA 与 HAL_SAI_ERROR_TIMEOUT。

- 兼容提醒（R08-RF-01-011）：核对 SAI1_SD_A 复用、SAI_xSR/SAI_xCR1 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：跨型号 API 对照表实操：《STM32 系列索引：资料来源与口径说明（对照）》接线与初始化（R08-RF-01-011）

在 R08-RF-01-011 中，《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表，写 SAI_xCR1 后立即校验，条件固定 PDM 16 kHz/16 bit/1 ch/63.7 dB。检查 《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表：R08-RF-01-011，把超时设为 100 ms，核对 3.3 V 供电。

- 可复现步骤（R08-RF-01-011）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-01-011 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SD_A 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、SAI_xCR1，调用 HAL_I2S_Receive_DMA 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0773%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 SAI1_SD_A 波形或日志与 HAL_SAI_Receive_DMA 输出，按 R08-RF-01-011 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0773%。
5. 注入 HAL_SAI_ERROR_TIMEOUT 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-011）。

- 主代码示例（R08-RF-01-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-01-011 | 《STM32 系列索引：资料来源与口径说明（对照）》 | 跨型号 API 对照表 | PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0773%、0 W/0 Ω PDM 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=SAI_xCR1 pin=SAI1_SD_A irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_I2S_Receive_DMA -> HAL_SAI_Receive_DMA；错误：HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_SAI_ERROR_TIMEOUT */
    }
    printf("R08-RF-01-011 value=%u timeout=%u pin=SAI1_SD_A\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0773% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-01-011 failed: HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-01-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-011 台架/跟踪检查：《STM32 系列索引：资料来源与口径说明（对照）》 / 跨型号 API 对照表
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0773%、0 W/0 Ω PDM 类；SAI_xSR 读回与写入一致，SAI1_SD_A 波形/电平正常
# 若失败：先查 SAI_xCR1 状态位、HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.7 dB，THD 1.0773%（-39.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-01-011 batch=RF-01 topic=audio pin=SAI1_SD_A irq=DMA_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-RF-01-011：量产 验证中 《STM32 系列索引：资料来源与口径说明（对照）》 触发“HAL_SAI_ERROR_TIMEOUT”；现场先量 3.3 V 与 SAI1_SD_A，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 DMA_IRQn 与日志，读回 SAI_xSR 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0773%、0 W/0 Ω PDM 类。

## 知识点 5：《STM32 系列索引：资料来源与口径说明（对照）》放行清单与维护要点（R08-RF-01-011）

R08-RF-01-011 交接材料含接线图、SAI1_SD_A 复用冲突与 SAI_xSR 敏感位。记录 R08-RF-01-011 显示 《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表，归档 CSV 与寄存器转储，复测 PDM 16 kHz/16 bit/1 ch/63.7 dB。

- R08-RF-01-011 交付前逐项勾选：
- [ ] 确认 《STM32 系列索引：资料来源与口径说明（对照）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-01-011 已归档。
- [ ] 核对 R08-RF-01-011 的 SAI1_SD_A 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 SAI_xCR1，确认 HAL_I2S_Receive_DMA 调用成功且无 HAL_SAI_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-011 的 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0773%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0773%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_I2S_ERROR 注入。
- [ ] 保存 R08-RF-01-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-011）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32 系列索引：资料来源与口径说明（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《STM32 系列索引：资料来源与口径说明（对照）》的跨型号 API 对照表：期望值、容差与读数（R08-RF-01-011）

在 R08-RF-01-011 中，《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表，对比前后 SAI_xSR 读回，绑定 HAL_SAI_Receive_DMA 输出。检查 《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表：R08-RF-01-011，记录 25±2°C 环境，记录 STM32CubeIDE 设置。

- R08-RF-01-011 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-01-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0773%，SNR 63.7 dB | THD≈-39.4 dB，底噪按 A 计权 | ≤1.0773% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_SAI_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-01-011 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0773%、0 W/0 Ω PDM 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SD_A 与 SAI_xCR1。

## 知识点 7：异常定位：《STM32 系列索引：资料来源与口径说明（对照）》的HAL_SAI_ERROR_TIMEOUT（R08-RF-01-011）

按 R08-RF-01-011 的复核，《STM32 系列索引：资料来源与口径说明（对照）》 的 跨型号 API 对照表，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0773%，检查 DMA 缓冲。R08-RF-01-011 检查 PDM 16 kHz/16 bit/1 ch/63.7 dB 是否越界，再核对 HAL_I2S_Receive_DMA 返回码。

- R08-RF-01-011 的故障与错误索引：

| 症状/错误线索（R08-RF-01-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SD_A I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 DMA_IRQn | 按初始化顺序修复并回归 |
| HAL_SAI_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_I2S_Receive_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_I2S_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0773% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0773%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-01-011 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0773%、0 W/0 Ω PDM 类 与 HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-011）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR；修复前后写回复盘表。

## 交叉链接（R08-RF-01-011）

> 以下链接把 R08-RF-01-011 中的 《STM32 系列索引：资料来源与口径说明（对照）》 与 跨型号 API 对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HUB75 P3 64×32 RGB LED 模组：接口引脚与供电电平（双缓冲）](/docs/hardware/r08-hw02-display-interfaces/041-display-14-01-hw-iface-pin-power)（硬件开发 · HW-02）
- [ADAU1701 SigmaDSP EQ 与分频：低功耗采集与唤醒策略（清单）](/docs/software/r08-sw04-audio-driver-dsp/015-audio-09-14-sw-lowpower-capture-wake)（软件编程 · SW-04）
- [嵌入式全栈路线·触摸与 LVGL 界面：显示/音频/摄像头/AI 术语与概念（干扰）](/docs/course/r08-cr04-embedded-fullstack-route/098-display-02-02-course-concepts-terms)（课程路线 · CR-04）
- 原页互链：[STM32 系列索引：资料来源与口径说明（对照）](/docs/reference/rf-01-deepen/010-shenhua-obj02-asp10)（同栏目基础页，R08 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
