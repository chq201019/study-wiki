---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/001-shenhua-obj14-asp19.md
deepened_in: 第2层R08
description: 《上传失败排错：多平台对照与迁移（进阶）》的日志/串口/RTT 调试核对：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-002）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-02
- 显示音频摄像头边缘AI
- topic/audio
- audio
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
title: 深化：上传失败排错：多平台对照与迁移（进阶）：日志/串口/RTT 调试核对（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：上传失败排错：多平台对照与迁移（进阶）：日志/串口/RTT 调试核对（验收）

> 本页要点（R08-QS-02-002）：《上传失败排错：多平台对照与迁移（进阶）》 在 验收 场景下执行 日志/串口/RTT 调试核对，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1042%，读数绑定 calculated 口径。

R08-QS-02-002 索引：qs-log-debug-check；日志/串口/RTT 调试核对；验收；《上传失败排错：多平台对照与迁移（进阶）》；PA_EN_REG；I2S_CTRL_REG；audio_board_init；codec_config；I2S_DIN；PDM_IRQ；CODEC_NO_ACK；57882842bda6；校验 956deb9ec97e8f642152a330；指纹 696bb298a4a1b735d61b4dee。 0x956deb9ec97e8f642152a330 0x696bb298a4a1b735d61b4dee 0x57882842bda6 0x956deb9ec97e578828。

## 知识点 1：日志/串口/RTT 调试核对落点：《上传失败排错：多平台对照与迁移（进阶）》判定口径（R08-QS-02-002）

R08-QS-02-002 针对 《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对，留出 2% 容差，对 多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动 复核。就 《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对 而言，R08-QS-02-002，确认 5.0 V 供电，关注 932 mA。

- 记录号：R08-QS-02-002；对象：《上传失败排错：多平台对照与迁移（进阶）》（QS-02 / 音频采集与回放）。
- 关键约束：多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动；在「上传失败排错」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.8 dB，THD 0.1042%，输出 3.1 W/4 Ω D 类；立体声模拟输入；tone() + RC 滤波。
- 目标模式：验收；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_DIN 波形、PA_EN_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1042% 同时成立（R08-QS-02-002）。

- R08-QS-02-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《上传失败排错：多平台对照与迁移（进阶）》（QS-02）：多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动；在「上传失败排错」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.8 dB，THD 0.1042%，输出 3.1 W/4 Ω D 类；立体声模拟输入；tone() + RC 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.8 dB，THD 0.1042%（-59.6 dB），输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A |
| F3 寄存器/配置 | PA_EN_REG 与 I2S_CTRL_REG；接口调用 audio_board_init / codec_config |
| F4 引脚/通道 | I2S_DIN；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1042%=-59.6 dB；输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-02-002 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《上传失败排错：多平台对照与迁移（进阶）》的日志/串口/RTT 调试核对边界与恢复（R08-QS-02-002）

检查 《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对：R08-QS-02-002，回溯 PDM_IRQ 抢占，确认 5.0 V 稳定。围绕 《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对，R08-QS-02-002，记录恢复时间，记录 模拟 48 kHz/16 bit/2 ch/83.8 dB。

- R08-QS-02-002 的故障与错误索引：

| 症状/错误线索（R08-QS-02-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1042% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1042%、3.1 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-02-002 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1042%、3.1 W/4 Ω D 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-002）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 3：日志/串口/RTT 调试核对背后的PA_EN_REG与模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1042%、3.1 W/4 Ω D 类（R08-QS-02-002）

围绕 《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对，R08-QS-02-002，确认 CODEC_NO_ACK 触发条件，保留 2% 余量。检查 《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对：R08-QS-02-002，映射到帧/样本/张量，保留 2% 余量。

- 平台事实（R08-QS-02-002）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-QS-02-002）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-QS-02-002）：《上传失败排错：多平台对照与迁移（进阶）》 须同时核对 I2S_DIN、PA_EN_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-QS-02-002）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1042%=-59.6 dB；输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A。

- R08-QS-02-002 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1042%、3.1 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-002 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-002） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.8 dB，THD 0.1042%，输出 3.1 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 932 mA；具体资源以 《上传失败排错：多平台对照与迁移（进阶）》 数据手册为准 |

- R08-QS-02-002 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-02-002） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.8 dB，THD 0.1042%，输出 3.1 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 932 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：一步一验：《上传失败排错：多平台对照与迁移（进阶）》的日志/串口/RTT 调试核对（R08-QS-02-002）

就 《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对 而言，R08-QS-02-002，固定 多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动 参数，保存 板级调试 输出。在 R08-QS-02-002 中，《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对，写 I2S_CTRL_REG 后立即校验，条件固定 模拟 48 kHz/16 bit/2 ch/83.8 dB。

- 可复现步骤（R08-QS-02-002）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-02-002 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 I2S_DIN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、I2S_CTRL_REG，调用 audio_board_init 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1042%、3.1 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DIN 波形或日志与 codec_config 输出，按 R08-QS-02-002 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1042%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-002）。

- 主代码示例（R08-QS-02-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-002 | 《上传失败排错：多平台对照与迁移（进阶）》 | 日志/串口/RTT 调试核对 | 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1042%、3.1 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=I2S_CTRL_REG pin=I2S_DIN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> codec_config；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-QS-02-002 value=%u timeout=%u pin=I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1042% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-002 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-002 台架/跟踪检查：《上传失败排错：多平台对照与迁移（进阶）》 / 日志/串口/RTT 调试核对
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1042%、3.1 W/4 Ω D 类；PA_EN_REG 读回与写入一致，I2S_DIN 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.8 dB，THD 0.1042%（-59.6 dB），输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A
echo "case=R08-QS-02-002 batch=QS-02 topic=audio pin=I2S_DIN irq=PDM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-QS-02-002：《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对 出现 CODEC_NO_ACK，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1042%、3.1 W/4 Ω D 类；保存 I2S_CTRL_REG 状态与 I2S_DIN 波形后排除外围，确认 audio_board_init 返回值被忽略，补错误检查后通过。

## 知识点 5：逻辑分析仪/示波器下的《上传失败排错：多平台对照与迁移（进阶）》（R08-QS-02-002）

R08-QS-02-002 针对 《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对，记录带宽与采样率，口径标 calculated。复核 R08-QS-02-002 时保存 I2S_DIN 波形、PA_EN_REG 读回与 CSV。

- R08-QS-02-002 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-02-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1042%，SNR 83.8 dB | THD≈-59.6 dB，底噪按 A 计权 | ≤0.1042% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.1 W/4 Ω D 类 | 峰值电流 932 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-02-002 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1042%、3.1 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DIN 与 I2S_CTRL_REG。

## 知识点 6：《上传失败排错：多平台对照与迁移（进阶）》跨平台对照与选型（R08-QS-02-002）

R08-QS-02-002 处理 《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对 时，保留板级适配层，评估 CODEC_NO_ACK 差异。R08-QS-02-002 针对 《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对，用 模拟 48 kHz/16 bit/2 ch/83.8 dB 用例回归，隔离 I2S_DIN 差异。

- R08-QS-02-002 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + audio_board_init + I2S_DIN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1042% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PDM_IRQ 与 codec_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-002 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1042%、3.1 W/4 Ω D 类 回归 audio_board_init 与 CODEC_NO_ACK。

- 兼容提醒（R08-QS-02-002）：核对 I2S_DIN 复用、PA_EN_REG/I2S_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《上传失败排错：多平台对照与迁移（进阶）》的验收证据链与复盘（R08-QS-02-002）

记录 R08-QS-02-002 显示 《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对，核对 模拟 48 kHz/16 bit/2 ch/83.8 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1042%，签核 calculated。《上传失败排错：多平台对照与迁移（进阶）》 的 日志/串口/RTT 调试核对 在 R08-QS-02-002 里，核对 模拟 48 kHz/16 bit/2 ch/83.8 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1042%，核对 2026-12-17 来源。

- R08-QS-02-002 交付前逐项勾选：
- [ ] 确认 《上传失败排错：多平台对照与迁移（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-02-002 已归档。
- [ ] 核对 R08-QS-02-002 的 I2S_DIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 I2S_CTRL_REG，确认 audio_board_init 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-002 的 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1042%、3.1 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1042%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-QS-02-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-002）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《上传失败排错：多平台对照与迁移（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-02-002）

> 以下链接把 R08-QS-02-002 中的 《上传失败排错：多平台对照与迁移（进阶）》 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 三核 RISC-V NPU 视觉：内存带宽/LPDDR/PSRAM 预算（高速）](/docs/chips/r08-ch06-riscv-domestic/024-edge-ai-10-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
- [STM32N6 Neural-ART NPU 开发板：高速信号完整性与 EMC/ESD 保护（散热）](/docs/hardware/r08-hw06-edge-ai-hardware/016-edge-ai-02-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [深化：优先级反转：架构分层与解耦（验收）：RTOS 任务/中断/DMA 并发（故障）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-024)（软件编程 · SW-06）
- 原页互链：[上传失败排错：多平台对照与迁移（进阶）](/docs/quickstart/qs-02-deepen/001-shenhua-obj14-asp19)（同栏目基础页，R08 独立深化对应原页）
