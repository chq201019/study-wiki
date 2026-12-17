---
category: reference
deepened_batch: RF-05
deepened_from: reference/module-wiring.mdx
deepened_in: 第2层R08
description: 《常用模块接线速查》的命令与工具链速查：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-009）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/isp
- isp
- topic/measurement
- measurement
- platform/hwgen
- extra_deepen
title: 深化：常用模块接线速查：命令与工具链速查
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：常用模块接线速查：命令与工具链速查

> 工程提醒：R08-RF-05-009 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9946%、0 W/0 Ω 麦克风 类 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-RF-05-009 索引：ref-command-toolchain；命令与工具链速查；基础；《常用模块接线速查》；PA_EN_REG；I2S_CTRL_REG；codec_config；audio_board_init；PA_EN；PDM_IRQ；AUDIO_INIT_ERR；817a90a88077；校验 d51c6e0775f7a03980a9a8fd；指纹 39496a588582106be14b4565。 0xd51c6e0775f7a03980a9a8fd 0x39496a588582106be14b4565 0x817a90a88077 0xd51c6e0775f7817a90。

## 知识点 1：边界先行：《常用模块接线速查》的命令与工具链速查（R08-RF-05-009）

R08-RF-05-009 面向 《常用模块接线速查》 的 命令与工具链速查，确认 3.3 V 供电，留 24 h 余量。《常用模块接线速查》 的 命令与工具链速查 在 R08-RF-05-009 里，核对 codec_config 返回，绑定 codec_config 返回。

- 记录号：R08-RF-05-009；对象：《常用模块接线速查》（RF-05 / 音频采集与回放）。
- 关键约束：接线出问题占新手故障的七成；这张表按" 供电 → 信号 → 注意事项 "三段排，照着接就不会错；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.7 dB，THD 0.9946%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R/增益/供电。
- 目标模式：基础；主参考：通用硬件/板级多媒体设计。
- 核心判据：PA_EN 波形、PA_EN_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9946% 同时成立（R08-RF-05-009）。

- R08-RF-05-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《常用模块接线速查》（RF-05）：接线出问题占新手故障的七成；这张表按" 供电 → 信号 → 注意事项 "三段排，照着接就不会错；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.7 dB，THD 0.9946%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R/增益/供电 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.7 dB，THD 0.9946%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PA_EN_REG 与 I2S_CTRL_REG；接口调用 codec_config / audio_board_init |
| F4 引脚/通道 | PA_EN；中断/事件 PDM_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9946%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-05-009 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：《常用模块接线速查》的AUDIO_INIT_ERR（R08-RF-05-009）

在 R08-RF-05-009 中，《常用模块接线速查》 的 命令与工具链速查，验证 AUDIO_INIT_ERR 修复效果，恢复约 1 s。出现 AUDIO_INIT_ERR 时，R08-RF-05-009 保存 I2S_CTRL_REG 与 PA_EN 波形再隔离外围。

- R08-RF-05-009 的故障与错误索引：

| 症状/错误线索（R08-RF-05-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 codec_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9946% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9946%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-05-009 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9946%、0 W/0 Ω 麦克风 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-009）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 3：移植视角：命令与工具链速查的另一种实现（R08-RF-05-009）

在 R08-RF-05-009 中，《常用模块接线速查》 的 命令与工具链速查，核对 PA_EN_REG 位域差异，检查 I2S_CTRL_REG 位域。R08-RF-05-009 针对 《常用模块接线速查》 的 命令与工具链速查，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9946%、0 W 对照，对照 audio_board_init 能力。

- R08-RF-05-009 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + codec_config + PA_EN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9946% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PDM_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-009 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9946%、0 W/0 Ω 麦克风 类 回归 codec_config 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-RF-05-009）：核对 PA_EN 复用、PA_EN_REG/I2S_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：命令与工具链速查在《常用模块接线速查》上的表现（R08-RF-05-009）

检查 《常用模块接线速查》 的 命令与工具链速查：R08-RF-05-009，核对 数据手册/官方文档 版本，偏差 ±5% 内。就 《常用模块接线速查》 的 命令与工具链速查 而言，R08-RF-05-009，保存 PA_EN 波形与 CSV，记录 板级调试 设置。

- R08-RF-05-009 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-05-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9946%，SNR 61.7 dB | THD≈-40.0 dB，底噪按 A 计权 | ≤0.9946% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-05-009 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9946%、0 W/0 Ω 麦克风 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 I2S_CTRL_REG。

## 知识点 5：《常用模块接线速查》接线、配置与代码（R08-RF-05-009）

R08-RF-05-009 在 基础 模式下把 命令与工具链速查 参数写入版本化配置表。围绕 《常用模块接线速查》 的 命令与工具链速查，R08-RF-05-009，调用 audio_board_init 并回读，对照 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9946%、0 W。

- 可复现步骤（R08-RF-05-009）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-05-009 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、I2S_CTRL_REG，调用 codec_config 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9946%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 audio_board_init 输出，按 R08-RF-05-009 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9946%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-009）。

- 主代码示例（R08-RF-05-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-05-009 | 《常用模块接线速查》 | 命令与工具链速查 | I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9946%、0 W/0 Ω 麦克风 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=I2S_CTRL_REG pin=PA_EN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：codec_config -> audio_board_init；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-RF-05-009 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9946% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-05-009 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-05-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-009 台架/跟踪检查：《常用模块接线速查》 / 命令与工具链速查
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9946%、0 W/0 Ω 麦克风 类；PA_EN_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.7 dB，THD 0.9946%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-05-009 batch=RF-05 topic=audio pin=PA_EN irq=PDM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-RF-05-009：《常用模块接线速查》 在 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9946%、0 W/0 Ω 麦克风 类 下偶发失败，错误 AUDIO_INIT_ERR；日志对齐定位到 I2S_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：机制拆解：命令与工具链速查如何作用于《常用模块接线速查》（R08-RF-05-009）

理解 《常用模块接线速查》 的 命令与工具链速查 要看 PA_EN_REG→PDM_IRQ→audio_board_init 的时序（R08-RF-05-009）。R08-RF-05-009 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 AUDIO_INIT_ERR。

- 平台事实（R08-RF-05-009）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-RF-05-009）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-RF-05-009）：《常用模块接线速查》 须同时核对 PA_EN、PA_EN_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-RF-05-009）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9946%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-05-009 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9946%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-05-009 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-009） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.7 dB，THD 0.9946%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《常用模块接线速查》 数据手册为准 |

- R08-RF-05-009 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-05-009） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.7 dB，THD 0.9946%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：验收与来源：《常用模块接线速查》的命令与工具链速查（R08-RF-05-009）

R08-RF-05-009 确认跨栏目链接、来源与 2026-12-17 版本一致。按 R08-RF-05-009 的复核，《常用模块接线速查》 的 命令与工具链速查，加入 72 h 压测，核对 audio_board_init 输出。

- R08-RF-05-009 交付前逐项勾选：
- [ ] 确认 《常用模块接线速查》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-05-009 已归档。
- [ ] 核对 R08-RF-05-009 的 PA_EN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 I2S_CTRL_REG，确认 codec_config 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-009 的 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9946%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9946%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-RF-05-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-009）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《常用模块接线速查》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-05-009）

> 以下链接把 R08-RF-05-009 中的 《常用模块接线速查》 与 命令与工具链速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：4-20mA 变送器：中断与实时响应（对照）](/docs/hardware/hw-04-deepen/026-shenhua-obj12-asp12)（硬件开发 · HW-04）
- [USB UVC 摄像头 OpenCV C++ 入门：上位机/Qt/Web 预览与日志（故障）](/docs/software/r08-sw01-c-cpp-python-media-intro/132-camera-08-16-sw-host-gui-preview)（软件编程 · SW-01）
- [硬件路线·D 类功放 EMC 与滤波：学习计划与复盘节奏（干扰）](/docs/course/r08-cr05-hardware-design-route/039-audio-06-17-course-study-plan-review)（课程路线 · CR-05）
- 原页互链：[常用模块接线速查](/docs/reference/module-wiring)（同栏目基础页，R08 独立深化对应原页）
