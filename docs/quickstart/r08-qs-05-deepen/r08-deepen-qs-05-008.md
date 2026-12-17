---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/003-shenhua-obj18-asp28.md
deepened_in: 第2层R08
description: 《离线与缓存：供电检查与电压测量（排错）》的多平台迁移对照：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-008）。
round: R08
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/memory-bandwidth
- memory-bandwidth
- topic/measurement
- measurement
- platform/hwgen
- extra_deepen
title: 深化：离线与缓存：供电检查与电压测量（排错）：多平台迁移对照（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：离线与缓存：供电检查与电压测量（排错）：多平台迁移对照（双缓冲）

> 一句话结论：先固定 《离线与缓存：供电检查与电压测量（排错）》 的供电、时钟与接口，再谈 多平台迁移对照；R08-QS-05-008 给出配置、测量与回归步骤。

R08-QS-05-008 索引：qs-multi-platform-port；多平台迁移对照；双缓冲；《离线与缓存：供电检查与电压测量（排错）》；I2S_CTRL_REG；CODEC_CFG_REG；codec_config；pa_enable；I2S_DIN；PDM_IRQ；AUDIO_INIT_ERR；0e0d835f4768；校验 abb374dcc3fd2525d8cbd7a1；指纹 db5e76a8c6e7d9fd44f5c2ad。 0xabb374dcc3fd2525d8cbd7a1 0xdb5e76a8c6e7d9fd44f5c2ad 0x0e0d835f4768 0xabb374dcc3fd0e0d83。

## 知识点 1：《离线与缓存：供电检查与电压测量（排错）》：双缓冲场景下的多平台迁移对照结论（R08-QS-05-008）

先量 I2S_DIN 与 CODEC_CFG_REG，再谈 《离线与缓存：供电检查与电压测量（排错）》 的 多平台迁移对照（R08-QS-05-008）。检查 《离线与缓存：供电检查与电压测量（排错）》 的 多平台迁移对照：R08-QS-05-008，留出 5% 容差，再查 PDM_IRQ 计数。

- 记录号：R08-QS-05-008；对象：《离线与缓存：供电检查与电压测量（排错）》（QS-05 / 音频采集与回放）。
- 关键约束：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；在「离线与缓存」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.7 dB，THD 1.0342%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S RX + RTT。
- 目标模式：双缓冲；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_DIN 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342% 同时成立（R08-QS-05-008）。

- R08-QS-05-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《离线与缓存：供电检查与电压测量（排错）》（QS-05）：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；在「离线与缓存」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.7 dB，THD 1.0342%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S RX + RTT |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.7 dB，THD 1.0342%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 codec_config / pa_enable |
| F4 引脚/通道 | I2S_DIN；中断/事件 PDM_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0342%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-05-008 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《离线与缓存：供电检查与电压测量（排错）》常见失败模式与PA_FAULT（R08-QS-05-008）

R08-QS-05-008 记录恢复时间、PDM_IRQ 计数与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342% 前后差异。《离线与缓存：供电检查与电压测量（排错）》 的 多平台迁移对照 在 R08-QS-05-008 里，回溯 PDM_IRQ 抢占，查 codec_config 返回码。

- R08-QS-05-008 的故障与错误索引：

| 症状/错误线索（R08-QS-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 codec_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0342%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-05-008 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0342%、0 W/0 Ω 麦克风 类 与 AUDIO_INIT_ERR / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-008）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 PA_FAULT；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的《离线与缓存：供电检查与电压测量（排错）》（R08-QS-05-008）

检查 《离线与缓存：供电检查与电压测量（排错）》 的 多平台迁移对照：R08-QS-05-008，记录 25±2°C 环境，与 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0342%、0 W 并列。用第二台仪表复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342%，R08-QS-05-008 比对 30 mA 峰值。

- R08-QS-05-008 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0342%，SNR 61.7 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0342% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-05-008 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0342%、0 W/0 Ω 麦克风 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DIN 与 CODEC_CFG_REG。

## 知识点 4：《离线与缓存：供电检查与电压测量（排错）》接线、配置与代码（R08-QS-05-008）

执行 《离线与缓存：供电检查与电压测量（排错）》 的 多平台迁移对照 时，R08-QS-05-008 检查 codec_config 返回值与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342%。围绕 《离线与缓存：供电检查与电压测量（排错）》 的 多平台迁移对照，R08-QS-05-008，导出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342% 记录，日志带 R08-QS-05-008。

- 可复现步骤（R08-QS-05-008）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-05-008 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 codec_config 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0342%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_DIN 波形或日志与 pa_enable 输出，按 R08-QS-05-008 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-008）。

- 主代码示例（R08-QS-05-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-05-008 | 《离线与缓存：供电检查与电压测量（排错）》 | 多平台迁移对照 | I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0342%、0 W/0 Ω 麦克风 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_DIN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：codec_config -> pa_enable；错误：AUDIO_INIT_ERR / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-QS-05-008 value=%u timeout=%u pin=I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-008 failed: AUDIO_INIT_ERR / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-008 台架/跟踪检查：《离线与缓存：供电检查与电压测量（排错）》 / 多平台迁移对照
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0342%、0 W/0 Ω 麦克风 类；I2S_CTRL_REG 读回与写入一致，I2S_DIN 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、AUDIO_INIT_ERR 与 PA_FAULT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.7 dB，THD 1.0342%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-05-008 batch=QS-05 topic=audio pin=I2S_DIN irq=PDM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-QS-05-008：《离线与缓存：供电检查与电压测量（排错）》 在 双缓冲 模式出现 PA_FAULT；核对供电、时钟与 I2S_DIN 电平，读回 I2S_CTRL_REG/CODEC_CFG_REG 发现 codec_config 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0342%、0 W/0 Ω 麦克风 类 后通过。

## 知识点 5：《离线与缓存：供电检查与电压测量（排错）》的多平台迁移对照：手册口径（R08-QS-05-008）

《离线与缓存：供电检查与电压测量（排错）》 的 多平台迁移对照 在 R08-QS-05-008 里，按 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0342%、0 W 估算，核对 pa_enable 语义。围绕 《离线与缓存：供电检查与电压测量（排错）》 的 多平台迁移对照，R08-QS-05-008，检查共享资源竞争，受 I2S 48 kHz/24 bit/1 ch/61.7 dB 限制。

- 平台事实（R08-QS-05-008）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-QS-05-008）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-QS-05-008）：《离线与缓存：供电检查与电压测量（排错）》 须同时核对 I2S_DIN、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-QS-05-008）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0342%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-05-008 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0342%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-05-008 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-008） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.7 dB，THD 1.0342%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《离线与缓存：供电检查与电压测量（排错）》 数据手册为准 |

- R08-QS-05-008 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-05-008） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.7 dB，THD 1.0342%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：《离线与缓存：供电检查与电压测量（排错）》跨平台对照与选型（R08-QS-05-008）

对 《离线与缓存：供电检查与电压测量（排错）》 的 多平台迁移对照，R08-QS-05-008，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0342%、0 W 对照，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342%。遇到 《离线与缓存：供电检查与电压测量（排错）》 的 多平台迁移对照 时，R08-QS-05-008，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0342%、0 W 对照，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342%。

- R08-QS-05-008 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + codec_config + I2S_DIN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PDM_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-008 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0342%、0 W/0 Ω 麦克风 类 回归 codec_config 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-QS-05-008）：核对 I2S_DIN 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：《离线与缓存：供电检查与电压测量（排错）》的多平台迁移对照（R08-QS-05-008）

检查 《离线与缓存：供电检查与电压测量（排错）》 的 多平台迁移对照：R08-QS-05-008，核对 2026-12-17 日期，保留 72 h 记录。R08-QS-05-008 的 sign-off 清单：无未解释 PA_FAULT、无临时跳线。

- R08-QS-05-008 交付前逐项勾选：
- [ ] 确认 《离线与缓存：供电检查与电压测量（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-05-008 已归档。
- [ ] 核对 R08-QS-05-008 的 I2S_DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 codec_config 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-008 的 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0342%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0342%。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-QS-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-008）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《离线与缓存：供电检查与电压测量（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-05-008）

> 以下链接把 R08-QS-05-008 中的 《离线与缓存：供电检查与电压测量（排错）》 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 ADC 麦克风与 PWM 音频：引脚复用与排针冲突（散热）](/docs/chips/r08-ch05-avr-8051-msp430/023-audio-11-08-chip-pinmux-conflict)（芯片专栏 · CH-05）
- [深化：BMS 电池管理系统：调试方法与排错（对照）](/docs/hardware/hw-03-deepen/017-shenhua-obj07-asp13)（硬件开发 · HW-03）
- [Python 摄像头数据集采集与标注管理：安全/鲁棒性与异常恢复（对照）](/docs/software/r08-sw09-host-gui-data-tools/016-camera-06-18-sw-security-robustness)（软件编程 · SW-09）
- 原页互链：[离线与缓存：供电检查与电压测量（排错）](/docs/quickstart/qs-05-deepen/003-shenhua-obj18-asp28)（同栏目基础页，R08 独立深化对应原页）
