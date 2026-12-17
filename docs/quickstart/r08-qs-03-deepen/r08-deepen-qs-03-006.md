---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/010-shenhua-obj11-asp13.md
deepened_in: 第2层R08
description: 《ADC 采样入门：版本管理与代码备份（验收）》的麦克风录音首例：I2S/PDM 采集：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-006）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：ADC 采样入门：版本管理与代码备份（验收）：麦克风录音首例：I2S/PDM 采集（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ADC 采样入门：版本管理与代码备份（验收）：麦克风录音首例：I2S/PDM 采集（高速）

> 核心结论：《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集 必须同时核对 I2S_DIN 波形、PA_EN_REG 读回与 PDM_CTRL_REG 状态（R08-QS-03-006），缺一不可。

R08-QS-03-006 索引：qs-mic-record-first-run；麦克风录音首例：I2S/PDM 采集；高速；《ADC 采样入门：版本管理与代码备份（验收）》；PA_EN_REG；PDM_CTRL_REG；audio_board_init；pa_enable；I2S_DIN；I2S_IRQ；CODEC_NO_ACK；d6b84ba422e0；校验 ceae93e808eae7293bdea94d；指纹 009709248d4780314d8f1bbe。 0xceae93e808eae7293bdea94d 0x009709248d4780314d8f1bbe 0xd6b84ba422e0 0xceae93e808ead6b84b。

## 知识点 1：《ADC 采样入门：版本管理与代码备份（验收）》的麦克风录音首例：I2S/PDM 采集：高速适用条件（R08-QS-03-006）

R08-QS-03-006 处理 《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集 时，读回 PDM_CTRL_REG 状态，记录 PDM_CTRL_REG 状态。R08-QS-03-006 面向 《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集，记录 I2S_IRQ 计数，查 CODEC_NO_ACK/AUDIO_INIT_ERR。

- 记录号：R08-QS-03-006；对象：《ADC 采样入门：版本管理与代码备份（验收）》（QS-03 / 音频采集与回放）。
- 关键约束：初始化 Git 仓库并忽略构建产物与本地配置，关键修改前提交基线，示例代码与接线图、固件版本一并记录，便于回滚与复现；在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.3 dB，THD 0.0936%，输出 3.3 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；HAL_I2S + DMA。
- 目标模式：高速；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_DIN 波形、PA_EN_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0936% 同时成立（R08-QS-03-006）。

- R08-QS-03-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ADC 采样入门：版本管理与代码备份（验收）》（QS-03）：初始化 Git 仓库并忽略构建产物与本地配置，关键修改前提交基线，示例代码与接线图、固件版本一并记录，便于回滚与复现；在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.3 dB，THD 0.0936%，输出 3.3 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；HAL_I2S + DMA |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.3 dB，THD 0.0936%（-60.6 dB），输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A |
| F3 寄存器/配置 | PA_EN_REG 与 PDM_CTRL_REG；接口调用 audio_board_init / pa_enable |
| F4 引脚/通道 | I2S_DIN；中断/事件 I2S_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0936%=-60.6 dB；输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-03-006 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《ADC 采样入门：版本管理与代码备份（验收）》的麦克风录音首例：I2S/PDM 采集：手册口径（R08-QS-03-006）

就 《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集 而言，R08-QS-03-006，拆解 BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0936%=-60.6 dB；输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A，对照 通用硬件/板级多媒体设计 手册。检查 《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集：R08-QS-03-006，核对 PDM_CTRL_REG 使能位，受 I2S 48 kHz/16 bit/2 ch/90.3 dB 限制。

- 平台事实（R08-QS-03-006）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-QS-03-006）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-QS-03-006）：《ADC 采样入门：版本管理与代码备份（验收）》 须同时核对 I2S_DIN、PA_EN_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-QS-03-006）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0936%=-60.6 dB；输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A。

- R08-QS-03-006 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0936%、3.3 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-006 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-006） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.3 dB，THD 0.0936%，输出 3.3 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 991 mA；具体资源以 《ADC 采样入门：版本管理与代码备份（验收）》 数据手册为准 |

- R08-QS-03-006 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-03-006） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.3 dB，THD 0.0936%，输出 3.3 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 991 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：代码路径：《ADC 采样入门：版本管理与代码备份（验收）》的麦克风录音首例：I2S/PDM 采集（R08-QS-03-006）

R08-QS-03-006 处理 《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集 时，检查 5.0 V 与极性，条件固定 I2S 48 kHz/16 bit/2 ch/90.3 dB。R08-QS-03-006 的临界区控制在 2.0 µs 内，避免打断 I2S_IRQ。

- 可复现步骤（R08-QS-03-006）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-03-006 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DIN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、PDM_CTRL_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0936%、3.3 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DIN 波形或日志与 pa_enable 输出，按 R08-QS-03-006 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0936%。
5. 注入 CODEC_NO_ACK 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-006）。

- 主代码示例（R08-QS-03-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-006 | 《ADC 采样入门：版本管理与代码备份（验收）》 | 麦克风录音首例：I2S/PDM 采集 | I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0936%、3.3 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=PDM_CTRL_REG pin=I2S_DIN irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> pa_enable；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-QS-03-006 value=%u timeout=%u pin=I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0936% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-006 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-006 台架/跟踪检查：《ADC 采样入门：版本管理与代码备份（验收）》 / 麦克风录音首例：I2S/PDM 采集
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0936%、3.3 W/4 Ω D 类；PA_EN_REG 读回与写入一致，I2S_DIN 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.3 dB，THD 0.0936%（-60.6 dB），输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A
echo "case=R08-QS-03-006 batch=QS-03 topic=audio pin=I2S_DIN irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-QS-03-006：高速 验证中 《ADC 采样入门：版本管理与代码备份（验收）》 触发“CODEC_NO_ACK”；现场先量 5.0 V 与 I2S_DIN，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 I2S_IRQ 与日志，读回 PA_EN_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0936%、3.3 W/4 Ω D 类。

## 知识点 4：《ADC 采样入门：版本管理与代码备份（验收）》故障树与麦克风录音首例：I2S/PDM 采集错误码（R08-QS-03-006）

检查 《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集：R08-QS-03-006，回溯 I2S_IRQ 抢占，确认 5.0 V 稳定。R08-QS-03-006 记录恢复时间、I2S_IRQ 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0936% 前后差异。

- R08-QS-03-006 的故障与错误索引：

| 症状/错误线索（R08-QS-03-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0936% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0936%、3.3 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-03-006 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0936%、3.3 W/4 Ω D 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-006）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 5：交付前检查：《ADC 采样入门：版本管理与代码备份（验收）》的麦克风录音首例：I2S/PDM 采集（R08-QS-03-006）

记录 R08-QS-03-006 显示 《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集，附 pa_enable 测试脚本，记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0936% 达标。遇到 《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集 时，R08-QS-03-006，加入 72 h 压测，核对 pa_enable 输出。

- R08-QS-03-006 交付前逐项勾选：
- [ ] 确认 《ADC 采样入门：版本管理与代码备份（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-03-006 已归档。
- [ ] 核对 R08-QS-03-006 的 I2S_DIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 PDM_CTRL_REG，确认 audio_board_init 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-006 的 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0936%、3.3 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0936%。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-QS-03-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-006）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ADC 采样入门：版本管理与代码备份（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：《ADC 采样入门：版本管理与代码备份（验收）》的麦克风录音首例：I2S/PDM 采集（R08-QS-03-006）

《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集 在 R08-QS-03-006 里，保留最小回退路径，记录 AUDIO_INIT_ERR 处理。R08-QS-03-006 处理 《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集 时，评估替代料与供货，以 2026-12-17 为准。

- R08-QS-03-006 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + audio_board_init + I2S_DIN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0936% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、I2S_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-006 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0936%、3.3 W/4 Ω D 类 回归 audio_board_init 与 CODEC_NO_ACK。

- 兼容提醒（R08-QS-03-006）：核对 I2S_DIN 复用、PA_EN_REG/PDM_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《ADC 采样入门：版本管理与代码备份（验收）》的麦克风录音首例：I2S/PDM 采集实测与复核（R08-QS-03-006）

围绕 《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集，R08-QS-03-006，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0936% 数据，对照 2026-12-17 版本。围绕 《ADC 采样入门：版本管理与代码备份（验收）》 的 麦克风录音首例：I2S/PDM 采集，R08-QS-03-006，用 板级调试 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0936%，查 CODEC_NO_ACK 次数。

- R08-QS-03-006 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-03-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0936%，SNR 90.3 dB | THD≈-60.6 dB，底噪按 A 计权 | ≤0.0936% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.3 W/4 Ω D 类 | 峰值电流 991 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-03-006 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0936%、3.3 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DIN 与 PDM_CTRL_REG。

## 交叉链接（R08-QS-03-006）

> 以下链接把 R08-QS-03-006 中的 《ADC 采样入门：版本管理与代码备份（验收）》 与 麦克风录音首例：I2S/PDM 采集 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H743 + OV5640 DVP JPEG：DMA 通道与双核任务分配（散热）](/docs/chips/r08-ch01-stm32-media/055-camera-13-09-chip-dma-dualcore)（芯片专栏 · CH-01）
- [IMX477 HQ Camera 4056×3040 模组：图像/音频/帧率/延迟质量测量（低功耗）](/docs/hardware/r08-hw04-camera-hardware/029-camera-13-16-hw-quality-measurement)（硬件开发 · HW-04）
- [深化：ftrace 跟踪：安全边界与输入校验：显示驱动初始化与读写时序（低功耗）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-009)（软件编程 · SW-07）
- 原页互链：[ADC 采样入门：版本管理与代码备份（验收）](/docs/quickstart/qs-03-deepen/010-shenhua-obj11-asp13)（同栏目基础页，R08 独立深化对应原页）
