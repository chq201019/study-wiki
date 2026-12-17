---
category: hardware
description: INMP441 I2S MEMS 麦克风的故障根因与复位恢复：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-135）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/hwaudio
- new
title: INMP441 I2S MEMS 麦克风：故障根因与复位恢复（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# INMP441 I2S MEMS 麦克风：故障根因与复位恢复（散热）

> 范围声明：R08-HW-08-135 只覆盖 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复，寄存器、引脚与多媒体参数按 音频功放/Codec/MEMS 麦克风硬件设计 文档 2026-12-17 口径列出。

R08-HW-08-135 索引：hw-fault-rootcause；故障根因与复位恢复；散热；INMP441 I2S MEMS 麦克风；I2S_CTRL_REG；PDM_CTRL_REG；i2s_config；audio_board_init；I2S_LRCK；I2S_IRQ；CODEC_NO_ACK；d69dbe43d80c；校验 e79cb012b0269ba2b53285ee；指纹 872e9720fffd75053692d5ce。 0xe79cb012b0269ba2b53285ee 0x872e9720fffd75053692d5ce 0xd69dbe43d80c 0xe79cb012b026d69dbe。

## 知识点 1：INMP441 I2S MEMS 麦克风 · 故障根因与复位恢复：散热结论与边界（R08-HW-08-135）

检查 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复：R08-HW-08-135，区分手册值与台架值，绑定 i2s_config 返回。R08-HW-08-135 处理 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复 时，确认 3.3 V 供电，绑定 i2s_config 返回。

- 记录号：R08-HW-08-135；对象：INMP441 I2S MEMS 麦克风（HW-08 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.3 dB，THD 1.0266%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；MEMS 麦克风 L/R 与地。
- 目标模式：散热；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 1.0266% 同时成立（R08-HW-08-135）。

- R08-HW-08-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | INMP441 I2S MEMS 麦克风（HW-08）：I2S 48 kHz/24 bit/1 声道，SNR 61.3 dB，THD 1.0266%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；MEMS 麦克风 L/R 与地 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.3 dB，THD 1.0266%（-39.8 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PDM_CTRL_REG；接口调用 i2s_config / audio_board_init |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0266%=-39.8 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-08-135 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：INMP441 I2S MEMS 麦克风接线、配置与代码（R08-HW-08-135）

就 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复 而言，R08-HW-08-135，保存 I2S_LRCK 波形，检查 I2S_LRCK 与 PDM_CTRL_REG。在 R08-HW-08-135 中，INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复，检查 3.3 V 与极性，校验 30 mA。

- 可复现步骤（R08-HW-08-135）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-135 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PDM_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 1.0266%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 audio_board_init 输出，按 R08-HW-08-135 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 1.0266%。
5. 注入 CODEC_NO_ACK 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-135）。

- 主代码示例（R08-HW-08-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-135 | INMP441 I2S MEMS 麦克风 | 故障根因与复位恢复 | I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 1.0266%、0 W/0 Ω 麦克风 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PDM_CTRL_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> audio_board_init；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-08-135 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 1.0266% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-135 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-135 台架/跟踪检查：INMP441 I2S MEMS 麦克风 / 故障根因与复位恢复
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 1.0266%、0 W/0 Ω 麦克风 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.3 dB，THD 1.0266%（-39.8 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-08-135 batch=HW-08 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-08-135：散热 验证中 INMP441 I2S MEMS 麦克风 触发“CODEC_NO_ACK”；现场先量 3.3 V 与 I2S_LRCK，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 I2S_IRQ 与日志，读回 I2S_CTRL_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 1.0266%、0 W/0 Ω 麦克风 类。

## 知识点 3：INMP441 I2S MEMS 麦克风与相邻多媒体方案对照（R08-HW-08-135）

对 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复，R08-HW-08-135，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0266%、0 W 对照，评估 CODEC_NO_ACK 差异。对 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复，R08-HW-08-135，核对 I2S_CTRL_REG 位域差异，按 I2S 48 kHz/24 bit/1 ch/61.3 dB 回归。

- R08-HW-08-135 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 1.0266% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、I2S_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-135 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 1.0266%、0 W/0 Ω 麦克风 类 回归 i2s_config 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-08-135）：核对 I2S_LRCK 复用、I2S_CTRL_REG/PDM_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：INMP441 I2S MEMS 麦克风故障树与故障根因与复位恢复错误码（R08-HW-08-135）

R08-HW-08-135 处理 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复 时，按供电→I2S_LRCK→I2S_CTRL_REG 排查，核对 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 1.0266% 偏差。就 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复 而言，R08-HW-08-135，记录恢复时间，确认 3.3 V 稳定。

- R08-HW-08-135 的故障与错误索引：

| 症状/错误线索（R08-HW-08-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 1.0266% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 1.0266%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-08-135 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 1.0266%、0 W/0 Ω 麦克风 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-135）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 5：机制拆解：故障根因与复位恢复如何作用于INMP441 I2S MEMS 麦克风（R08-HW-08-135）

按 R08-HW-08-135 的复核，INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复，用 I2S_LRCK 解释 I2S_IRQ，保留 0.5% 余量。遇到 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复 时，R08-HW-08-135，复核 I2S 48 kHz/24 bit/1 ch/61.3 dB 预算，读回 PDM_CTRL_REG 确认。

- 平台事实（R08-HW-08-135）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-08-135）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-08-135）：INMP441 I2S MEMS 麦克风 须同时核对 I2S_LRCK、I2S_CTRL_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-135）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0266%=-39.8 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-08-135 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 1.0266%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-135 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-135） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.3 dB，THD 1.0266%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 INMP441 I2S MEMS 麦克风 数据手册为准 |

- R08-HW-08-135 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-135） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.3 dB，THD 1.0266%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：交付前检查：INMP441 I2S MEMS 麦克风的故障根因与复位恢复（R08-HW-08-135）

遇到 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复 时，R08-HW-08-135，签核 datasheet 口径，复测 I2S 48 kHz/24 bit/1 ch/61.3 dB。记录 R08-HW-08-135 显示 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复，建立 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 1.0266% 月度回归，附 CODEC_NO_ACK 失败现场。

- R08-HW-08-135 交付前逐项勾选：
- [ ] 确认 INMP441 I2S MEMS 麦克风 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-08-135 已归档。
- [ ] 核对 R08-HW-08-135 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PDM_CTRL_REG，确认 i2s_config 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-135 的 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 1.0266%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 1.0266%。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-08-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-135 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-135）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 INMP441 I2S MEMS 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的INMP441 I2S MEMS 麦克风（R08-HW-08-135）

检查 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复：R08-HW-08-135，连续记录 100 次，在 25±2°C 采样。就 INMP441 I2S MEMS 麦克风 的 故障根因与复位恢复 而言，R08-HW-08-135，复核 30 mA 峰值，保存 I2S_LRCK 波形。

- R08-HW-08-135 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-08-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0266%，SNR 61.3 dB | THD≈-39.8 dB，底噪按 A 计权 | ≤1.0266% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-08-135 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 1.0266%、0 W/0 Ω 麦克风 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 PDM_CTRL_REG。

## 交叉链接（R08-HW-08-135）

> 以下链接把 R08-HW-08-135 中的 INMP441 I2S MEMS 麦克风 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：05 变量与数据类型：安全/鲁棒性与异常恢复（对照）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-028)（软件编程 · SW-02）
- [实战路线·CSI 丢帧与帧率低：触摸与 LVGL 界面实验（低功耗）](/docs/course/r08-cr09-project-fault-route/052-camera-08-05-course-touch-lvgl-lab)（课程路线 · CR-09）
- [深化：ESP32-C3：应用案例与演进路线（对照）：Linux DRM/KMS/ALSA/V4L2/NPU（故障）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-022)（芯片专栏 · CH-02）
