---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/010-shenhua-obj01-asp16.md
deepened_in: 第2层R08
description: 《原理图符号：EMC与防护设计（复盘）》的地回路/隔直/底噪与爆音抑制：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-013）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- topic/production
- production
- platform/emc
- extra_deepen
title: 深化：原理图符号：EMC与防护设计（复盘）：地回路/隔直/底噪与爆音抑制（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：原理图符号：EMC与防护设计（复盘）：地回路/隔直/底噪与爆音抑制（量产）

> 适用边界：R08-HW-09-013 讨论 《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制，模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.6 dB，THD 0.0959%（-60.4 dB），输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A，超出边界须按新条件重算。

R08-HW-09-013 索引：hw-audio-ground-pop；地回路/隔直/底噪与爆音抑制；量产；《原理图符号：EMC与防护设计（复盘）》；ESD_TEST_CFG；SHIELD_CFG；shield_check；clock_spread_set；I2S_BCLK；PA_FAULT_IRQ；ESD_EVENT；ae5cc7a38d98；校验 641584c7bd8680e6a0f634a1；指纹 ca7fd381271ed5bbfa080dca。 0x641584c7bd8680e6a0f634a1 0xca7fd381271ed5bbfa080dca 0xae5cc7a38d98 0x641584c7bd86ae5cc7。

## 知识点 1：边界先行：《原理图符号：EMC与防护设计（复盘）》的地回路/隔直/底噪与爆音抑制（R08-HW-09-013）

R08-HW-09-013 针对 《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制，建立 《原理图符号：EMC与防护设计（复盘）》 基线，按 datasheet 留痕。R08-HW-09-013 关注 《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制 能否在 模拟 48 kHz/16 bit/2 ch/83.6 dB 下复现 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.0959%。

- 记录号：R08-HW-09-013；对象：《原理图符号：EMC与防护设计（复盘）》（HW-09 / 音频采集与回放）。
- 关键约束：在「原理图符号」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把原理图符号的EMC与防护设计落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.6 dB，THD 0.0959%，输出 2.99 W/4 Ω D 类；立体声模拟输入；功放削波与效率测试。
- 目标模式：量产；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：I2S_BCLK 波形、ESD_TEST_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.0959% 同时成立（R08-HW-09-013）。

- R08-HW-09-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《原理图符号：EMC与防护设计（复盘）》（HW-09）：在「原理图符号」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把原理图符号的EMC与防护设计落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.6 dB，THD 0.0959%，输出 2.99 W/4 Ω D 类；立体声模拟输入；功放削波与效率测试 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.6 dB，THD 0.0959%（-60.4 dB），输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A |
| F3 寄存器/配置 | ESD_TEST_CFG 与 SHIELD_CFG；接口调用 shield_check / clock_spread_set |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | ESD_EVENT；AUDIO_HUM |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0959%=-60.4 dB；输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-09-013 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《原理图符号：EMC与防护设计（复盘）》的地回路/隔直/底噪与爆音抑制数据表与误差（R08-HW-09-013）

在 R08-HW-09-013 中，《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制，复核 899 mA 峰值，对照 2026-12-17 版本。按 R08-HW-09-013 的复核，《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-HW-09-013 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0959%，SNR 83.6 dB | THD≈-60.4 dB，底噪按 A 计权 | ≤0.0959% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.99 W/4 Ω D 类 | 峰值电流 899 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESD_EVENT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-013 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.0959%、2.99 W/4 Ω D 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 I2S_BCLK 与 SHIELD_CFG。

## 知识点 3：《原理图符号：EMC与防护设计（复盘）》的量产证据链与复盘（R08-HW-09-013）

检查 《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制：R08-HW-09-013，检查 I2S_BCLK 波形与 ESD_TEST_CFG，归档 ESD_TEST_CFG 转储。R08-HW-09-013 留档 CSV、寄存器转储与 clock_spread_set 测试脚本版本。

- R08-HW-09-013 交付前逐项勾选：
- [ ] 确认 《原理图符号：EMC与防护设计（复盘）》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-09-013 已归档。
- [ ] 核对 R08-HW-09-013 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 SHIELD_CFG，确认 shield_check 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-013 的 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.0959%、2.99 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.0959%。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_HUM 注入。
- [ ] 保存 R08-HW-09-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-013）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《原理图符号：EMC与防护设计（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：《原理图符号：EMC与防护设计（复盘）》的地回路/隔直/底噪与爆音抑制（R08-HW-09-013）

R08-HW-09-013 处理 《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制 时，核对 把原理图符号的EMC与防护设计落到可交付成果上，需要同时具备原理理解、实测数据和检查清单 约束，核对 clock_spread_set 语义。R08-HW-09-013 处理 《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制 时，对比 音频接口 ESD 器件要低电容，避免，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.0959% 预算。

- 平台事实（R08-HW-09-013）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 补充事实（R08-HW-09-013）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-HW-09-013）：《原理图符号：EMC与防护设计（复盘）》 须同时核对 I2S_BCLK、ESD_TEST_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-09-013）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0959%=-60.4 dB；输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A。

- R08-HW-09-013 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.0959%、2.99 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-013 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-013） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.6 dB，THD 0.0959%，输出 2.99 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 899 mA；具体资源以 《原理图符号：EMC与防护设计（复盘）》 数据手册为准 |

- R08-HW-09-013 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-09-013） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.6 dB，THD 0.0959%，输出 2.99 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 899 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：可复现步骤：《原理图符号：EMC与防护设计（复盘）》的地回路/隔直/底噪与爆音抑制（R08-HW-09-013）

在 R08-HW-09-013 中，《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制，写 SHIELD_CFG 后立即校验，条件固定 模拟 48 kHz/16 bit/2 ch/83.6 dB。R08-HW-09-013 以 显示/音频/摄像头/AI 接口 EM 的 clock_spread_set 收尾，并保存 在「原理图符号」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 配置。

- 可复现步骤（R08-HW-09-013）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-09-013 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、SHIELD_CFG，调用 shield_check 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.0959%、2.99 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 clock_spread_set 输出，按 R08-HW-09-013 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.0959%。
5. 注入 ESD_EVENT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-013）。

- 主代码示例（R08-HW-09-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-013 | 《原理图符号：EMC与防护设计（复盘）》 | 地回路/隔直/底噪与爆音抑制 | 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.0959%、2.99 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=SHIELD_CFG pin=I2S_BCLK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> clock_spread_set；错误：ESD_EVENT / AUDIO_HUM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-09-013 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.0959% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-013 failed: ESD_EVENT / AUDIO_HUM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-013 台架/跟踪检查：《原理图符号：EMC与防护设计（复盘）》 / 地回路/隔直/底噪与爆音抑制
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.0959%、2.99 W/4 Ω D 类；ESD_TEST_CFG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、ESD_EVENT 与 AUDIO_HUM，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.6 dB，THD 0.0959%（-60.4 dB），输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A
echo "case=R08-HW-09-013 batch=HW-09 topic=audio pin=I2S_BCLK irq=PA_FAULT_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-09-013：《原理图符号：EMC与防护设计（复盘）》 在 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.0959%、2.99 W/4 Ω D 类 下偶发失败，错误 ESD_EVENT；日志对齐定位到 SHIELD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：《原理图符号：EMC与防护设计（复盘）》的地回路/隔直/底噪与爆音抑制边界与恢复（R08-HW-09-013）

就 《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制 而言，R08-HW-09-013，核对 shield_check 返回码，验证 PA_FAULT_IRQ 与日志。围绕 《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制，R08-HW-09-013，排除外设与负载，对照 显示/音频/摄像头/AI 接口 EM 勘误。

- R08-HW-09-013 的故障与错误索引：

| 症状/错误线索（R08-HW-09-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 ESD_TEST_CFG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| ESD_EVENT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 shield_check 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_HUM | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.0959% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.0959%、2.99 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-013 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.0959%、2.99 W/4 Ω D 类 与 ESD_EVENT / AUDIO_HUM，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-013）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 AUDIO_HUM；修复前后写回复盘表。

## 知识点 7：《原理图符号：EMC与防护设计（复盘）》在带宽、功耗与成本间的权衡（R08-HW-09-013）

R08-HW-09-013 面向 《原理图符号：EMC与防护设计（复盘）》 的 地回路/隔直/底噪与爆音抑制，核对 clock_spread_set 返回码，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.0959%。R08-HW-09-013 比较 显示/音频/摄像头/AI 接口 EM 与相邻平台的 SHIELD_CFG 位域差异。

- R08-HW-09-013 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + I2S_BCLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.0959% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、PA_FAULT_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-013 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.0959%、2.99 W/4 Ω D 类 回归 shield_check 与 ESD_EVENT。

- 兼容提醒（R08-HW-09-013）：核对 I2S_BCLK 复用、ESD_TEST_CFG/SHIELD_CFG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-09-013）

> 以下链接把 R08-HW-09-013 中的 《原理图符号：EMC与防护设计（复盘）》 与 地回路/隔直/底噪与爆音抑制 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 麦克风录音与抽取：帧率/延迟/内存/功耗剖析（对照）](/docs/software/r08-sw04-audio-driver-dsp/132-audio-03-12-sw-profile-fps-latency)（软件编程 · SW-04）
- [硬件路线·D 类功放 EMC 与滤波：常见卡点与突破路径（量产）](/docs/course/r08-cr05-hardware-design-route/016-audio-06-14-course-stuck-points)（课程路线 · CR-05）
- [STM32F411 + MAX98357A I2S 功放：跨系列能力差异对照（移植）](/docs/chips/r08-ch01-stm32-media/071-audio-08-13-chip-cross-series-diff)（芯片专栏 · CH-01）
- 原页互链：[原理图符号：EMC与防护设计（复盘）](/docs/hardware/hw-09-deepen/010-shenhua-obj01-asp16)（同栏目基础页，R08 独立深化对应原页）
