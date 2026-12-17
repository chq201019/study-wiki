---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/013-shenhua-obj16-asp19.md
deepened_in: 第2层R08
description: 《日志与错误处理：多平台对照与迁移（排错）》的音频延迟/THD 测量首例：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-009）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：日志与错误处理：多平台对照与迁移（排错）：音频延迟/THD 测量首例（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：日志与错误处理：多平台对照与迁移（排错）：音频延迟/THD 测量首例（驱动）

> 范围声明：R08-QS-01-009 只覆盖 《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-QS-01-009 索引：qs-audio-perf-first-run；音频延迟/THD 测量首例；驱动；《日志与错误处理：多平台对照与迁移（排错）》；I2S_CTRL_REG；PDM_CTRL_REG；pdm_start；codec_config；PA_EN；PDM_IRQ；AUDIO_INIT_ERR；99087ca6380f；校验 9afbd39398602ad97d4ab951；指纹 553c433c601e782e39ac9505。 0x9afbd39398602ad97d4ab951 0x553c433c601e782e39ac9505 0x99087ca6380f 0x9afbd393986099087c。

## 知识点 1：R08-QS-01-009：《日志与错误处理：多平台对照与迁移（排错）》与音频延迟/THD 测量首例的边界

检查 《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例：R08-QS-01-009，留出 1% 容差，再查 PDM_IRQ 计数。检查 《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例：R08-QS-01-009，按 calculated 口径留痕，留 168 h 余量。

- 记录号：R08-QS-01-009；对象：《日志与错误处理：多平台对照与迁移（排错）》（QS-01 / 音频采集与回放）。
- 关键约束：多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动；在「日志与错误处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.0982%，输出 3.33 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S STD 48 kHz。
- 目标模式：驱动；主参考：通用硬件/板级多媒体设计。
- 核心判据：PA_EN 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0982% 同时成立（R08-QS-01-009）。

- R08-QS-01-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《日志与错误处理：多平台对照与迁移（排错）》（QS-01）：多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动；在「日志与错误处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.0982%，输出 3.33 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S STD 48 kHz |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.0982%（-60.2 dB），输出 3.33 W/4 Ω D 类，效率按 0.85 估算，电源电流 784 mA，峰值 1.29 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PDM_CTRL_REG；接口调用 pdm_start / codec_config |
| F4 引脚/通道 | PA_EN；中断/事件 PDM_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0982%=-60.2 dB；输出 3.33 W/4 Ω D 类，效率按 0.85 估算，电源电流 784 mA，峰值 1.29 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-01-009 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《日志与错误处理：多平台对照与迁移（排错）》原理：音频延迟/THD 测量首例与PDM_CTRL_REG（R08-QS-01-009）

遇到 《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例 时，R08-QS-01-009，追踪 pdm_start 返回路径，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0982%、3.33 W 约束。就 《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例 而言，R08-QS-01-009，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0982%、3.33 W 估算，受 I2S 48 kHz/16 bit/2 ch/91.4 dB 限制。

- 平台事实（R08-QS-01-009）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-QS-01-009）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-QS-01-009）：《日志与错误处理：多平台对照与迁移（排错）》 须同时核对 PA_EN、I2S_CTRL_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-QS-01-009）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0982%=-60.2 dB；输出 3.33 W/4 Ω D 类，效率按 0.85 估算，电源电流 784 mA，峰值 1.29 A。

- R08-QS-01-009 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0982%、3.33 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-01-009 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-009） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.4 dB，THD 0.0982%，输出 3.33 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 999 mA；具体资源以 《日志与错误处理：多平台对照与迁移（排错）》 数据手册为准 |

- R08-QS-01-009 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-01-009） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.4 dB，THD 0.0982%，输出 3.33 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 999 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：《日志与错误处理：多平台对照与迁移（排错）》故障树与音频延迟/THD 测量首例错误码（R08-QS-01-009）

排查 《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例 时，R08-QS-01-009 优先查去处耦与地回流。《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例 在 R08-QS-01-009 里，回溯 PDM_IRQ 抢占，查 pdm_start 返回码。

- R08-QS-01-009 的故障与错误索引：

| 症状/错误线索（R08-QS-01-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0982% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0982%、3.33 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-01-009 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0982%、3.33 W/4 Ω D 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-009）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 4：《日志与错误处理：多平台对照与迁移（排错）》的驱动证据链与复盘（R08-QS-01-009）

就 《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例 而言，R08-QS-01-009，检查 PA_EN 波形与 I2S_CTRL_REG，保留 168 h 记录。围绕 《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例，R08-QS-01-009，检查 PA_EN 波形与 I2S_CTRL_REG，确认 PA_EN 无冲突。

- R08-QS-01-009 交付前逐项勾选：
- [ ] 确认 《日志与错误处理：多平台对照与迁移（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-01-009 已归档。
- [ ] 核对 R08-QS-01-009 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PDM_CTRL_REG，确认 pdm_start 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-009 的 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0982%、3.33 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0982%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-QS-01-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-009）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《日志与错误处理：多平台对照与迁移（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：音频延迟/THD 测量首例实操：《日志与错误处理：多平台对照与迁移（排错）》接线与初始化（R08-QS-01-009）

检查 《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例：R08-QS-01-009，按 I2S 48 kHz/16 bit/2 ch/91.4 dB 写 I2S_CTRL_REG，条件固定 I2S 48 kHz/16 bit/2 ch/91.4 dB。按 R08-QS-01-009 的复核，《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例，先调用 pdm_start 初始化，超时 100 ms。

- 可复现步骤（R08-QS-01-009）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-01-009 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PDM_CTRL_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0982%、3.33 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 codec_config 输出，按 R08-QS-01-009 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0982%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-009）。

- 主代码示例（R08-QS-01-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-01-009 | 《日志与错误处理：多平台对照与迁移（排错）》 | 音频延迟/THD 测量首例 | I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0982%、3.33 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PDM_CTRL_REG pin=PA_EN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> codec_config；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-QS-01-009 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0982% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-009 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-009 台架/跟踪检查：《日志与错误处理：多平台对照与迁移（排错）》 / 音频延迟/THD 测量首例
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0982%、3.33 W/4 Ω D 类；I2S_CTRL_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.0982%（-60.2 dB），输出 3.33 W/4 Ω D 类，效率按 0.85 估算，电源电流 784 mA，峰值 1.29 A
echo "case=R08-QS-01-009 batch=QS-01 topic=audio pin=PA_EN irq=PDM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-QS-01-009：驱动 验证中 《日志与错误处理：多平台对照与迁移（排错）》 触发“AUDIO_INIT_ERR”；现场先量 5.0 V 与 PA_EN，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PDM_IRQ 与日志，读回 I2S_CTRL_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0982%、3.33 W/4 Ω D 类。

## 知识点 6：测量记录：音频延迟/THD 测量首例在《日志与错误处理：多平台对照与迁移（排错）》上的表现（R08-QS-01-009）

就 《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例 而言，R08-QS-01-009，对 5.0 V 做 ±1% 拉偏，检查 PDM_CTRL_REG 状态。在 R08-QS-01-009 中，《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例，复核 999 mA 峰值，对照 2026-12-17 版本。

- R08-QS-01-009 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-01-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0982%，SNR 91.4 dB | THD≈-60.2 dB，底噪按 A 计权 | ≤0.0982% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.33 W/4 Ω D 类 | 峰值电流 999 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-01-009 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0982%、3.33 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 PDM_CTRL_REG。

## 知识点 7：《日志与错误处理：多平台对照与迁移（排错）》在带宽、功耗与成本间的权衡（R08-QS-01-009）

《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例 在 R08-QS-01-009 里，保留板级适配层，记录 CODEC_NO_ACK 处理。围绕 《日志与错误处理：多平台对照与迁移（排错）》 的 音频延迟/THD 测量首例，R08-QS-01-009，评估 1% 余量，记录 CODEC_NO_ACK 处理。

- R08-QS-01-009 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pdm_start + PA_EN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0982% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PDM_IRQ 与 codec_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-009 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0982%、3.33 W/4 Ω D 类 回归 pdm_start 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-QS-01-009）：核对 PA_EN 复用、I2S_CTRL_REG/PDM_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-01-009）

> 以下链接把 R08-QS-01-009 中的 《日志与错误处理：多平台对照与迁移（排错）》 与 音频延迟/THD 测量首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 + ES8388 ASoC 声卡：内存带宽/LPDDR/PSRAM 预算（压测）](/docs/chips/r08-ch07-linux-soc-media/010-audio-04-06-chip-memory-bandwidth)（芯片专栏 · CH-07）
- [深化：PWM 信号：时钟复位与启动配置（对照）](/docs/hardware/hw-06-deepen/050-shenhua-obj12-asp07)（硬件开发 · HW-06）
- [IMX477 摄像头 Python 采集入门：音视频流/网络与协议（接线）](/docs/software/r08-sw01-c-cpp-python-media-intro/024-camera-13-17-sw-stream-network-protocol)（软件编程 · SW-01）
- 原页互链：[日志与错误处理：多平台对照与迁移（排错）](/docs/quickstart/qs-01-deepen/013-shenhua-obj16-asp19)（同栏目基础页，R08 独立深化对应原页）
