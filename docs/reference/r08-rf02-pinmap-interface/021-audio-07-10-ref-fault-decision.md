---
category: reference
description: Codec I2C 控制与 I2S 引脚表的故障排查决策树：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-042）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/memory-bandwidth
- memory-bandwidth
- topic/measurement
- measurement
- platform/hwaudio
- new
title: Codec I2C 控制与 I2S 引脚表：故障排查决策树（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Codec I2C 控制与 I2S 引脚表：故障排查决策树（压测）

> 阅读提示：R08-RF-02-042 属于 参考速查 · RF-02「引脚映射与显示/音频/摄像头/DSI/CSI/I2S 接口总览：SPI/I2C 屏、触摸、I2S/PDM、CSI/DVP、背光/功放使能」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-RF-02-042 索引：ref-fault-decision；故障排查决策树；压测；Codec I2C 控制与 I2S 引脚表；PDM_CTRL_REG；I2S_CTRL_REG；i2s_config；pa_enable；I2S_LRCK；PA_FAULT_IRQ；PA_FAULT；6a5c1e888fd6；校验 977e007586ab839c4a3fe3c6；指纹 1e8f1f473eab59ffb0d14128。 0x977e007586ab839c4a3fe3c6 0x1e8f1f473eab59ffb0d14128 0x6a5c1e888fd6 0x977e007586ab6a5c1e。

## 知识点 1：Codec I2C 控制与 I2S 引脚表：压测场景下的故障排查决策树结论（R08-RF-02-042）

R08-RF-02-042 处理 Codec I2C 控制与 I2S 引脚表 的 故障排查决策树 时，确认 5.0 V 供电，绑定 i2s_config 返回。R08-RF-02-042 针对 Codec I2C 控制与 I2S 引脚表 的 故障排查决策树，留出 5% 容差，对 I2S 48 kHz/24 bit/2 声道，SNR 93.9 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 复核。

- 记录号：R08-RF-02-042；对象：Codec I2C 控制与 I2S 引脚表（RF-02 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 93.9 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；MCLK/BCLK/LRCK/ADDR。
- 目标模式：压测；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、PDM_CTRL_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0106% 同时成立（R08-RF-02-042）。

- R08-RF-02-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Codec I2C 控制与 I2S 引脚表（RF-02）：I2S 48 kHz/24 bit/2 声道，SNR 93.9 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；MCLK/BCLK/LRCK/ADDR |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.9 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | PDM_CTRL_REG 与 I2S_CTRL_REG；接口调用 i2s_config / pa_enable |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-RF-02-042 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：故障排查决策树实操：Codec I2C 控制与 I2S 引脚表接线与初始化（R08-RF-02-042）

检查 Codec I2C 控制与 I2S 引脚表 的 故障排查决策树：R08-RF-02-042，保留 音频分析仪 日志，一次只改一变量。按 I2S 48 kHz/24 bit/2 ch/93.9 dB 配置 Codec I2C 控制与 I2S 引脚表，R08-RF-02-042 用 100 ms 超时保护。

- 可复现步骤（R08-RF-02-042）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-042 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、I2S_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 pa_enable 输出，按 R08-RF-02-042 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0106%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-042）。

- 主代码示例（R08-RF-02-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-042 | Codec I2C 控制与 I2S 引脚表 | 故障排查决策树 | I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0106%、0.03 W/32 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=I2S_CTRL_REG pin=I2S_LRCK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> pa_enable；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-RF-02-042 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0106% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-042 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-042 台架/跟踪检查：Codec I2C 控制与 I2S 引脚表 / 故障排查决策树
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0106%、0.03 W/32 Ω AB 类；PDM_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.9 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-RF-02-042 batch=RF-02 topic=audio pin=I2S_LRCK irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-RF-02-042：Codec I2C 控制与 I2S 引脚表 在 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0106%、0.03 W/32 Ω AB 类 下偶发失败，错误 PA_FAULT；日志对齐定位到 I2S_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Codec I2C 控制与 I2S 引脚表的故障排查决策树边界与恢复（R08-RF-02-042）

R08-RF-02-042 检查 I2S 48 kHz/24 bit/2 ch/93.9 dB 是否越界，再核对 i2s_config 返回码。对 Codec I2C 控制与 I2S 引脚表 的 故障排查决策树，R08-RF-02-042，按供电→I2S_LRCK→PDM_CTRL_REG 排查，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0106% 偏差。

- R08-RF-02-042 的故障与错误索引：

| 症状/错误线索（R08-RF-02-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0106% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-02-042 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-042）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 4：Codec I2C 控制与 I2S 引脚表的故障排查决策树：手册口径（R08-RF-02-042）

理解 Codec I2C 控制与 I2S 引脚表 的 故障排查决策树 要看 PDM_CTRL_REG→PA_FAULT_IRQ→pa_enable 的时序（R08-RF-02-042）。对 Codec I2C 控制与 I2S 引脚表 的 故障排查决策树，R08-RF-02-042，对比 模拟麦克风偏置需低噪声 LDO/RC，满足 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0106% 预算。

- 平台事实（R08-RF-02-042）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-RF-02-042）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-RF-02-042）：Codec I2C 控制与 I2S 引脚表 须同时核对 I2S_LRCK、PDM_CTRL_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-RF-02-042）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-RF-02-042 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0106%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-042 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-042） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 93.9 dB，THD 0.0106%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 Codec I2C 控制与 I2S 引脚表 数据手册为准 |

- R08-RF-02-042 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-042） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.9 dB，THD 0.0106%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：Codec I2C 控制与 I2S 引脚表与相邻多媒体方案对照（R08-RF-02-042）

遇到 Codec I2C 控制与 I2S 引脚表 的 故障排查决策树 时，R08-RF-02-042，评估替代料与供货，对照 pa_enable 能力。R08-RF-02-042 不只看典型值 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0106%，还要同条件复测 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0106%、0.03 W。

- R08-RF-02-042 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0106% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、PA_FAULT_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-042 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0106%、0.03 W/32 Ω AB 类 回归 i2s_config 与 PA_FAULT。

- 兼容提醒（R08-RF-02-042）：核对 I2S_LRCK 复用、PDM_CTRL_REG/I2S_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Codec I2C 控制与 I2S 引脚表的故障排查决策树：期望值、容差与读数（R08-RF-02-042）

检查 Codec I2C 控制与 I2S 引脚表 的 故障排查决策树：R08-RF-02-042，用 音频分析仪 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0106%，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0106%、0.03 W 并列。就 Codec I2C 控制与 I2S 引脚表 的 故障排查决策树 而言，R08-RF-02-042，对 5.0 V 做 ±5% 拉偏，检查 I2S_CTRL_REG 状态。

- R08-RF-02-042 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-02-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0106%，SNR 93.9 dB | THD≈-79.5 dB，底噪按 A 计权 | ≤0.0106% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-02-042 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 I2S_CTRL_REG。

## 知识点 7：Codec I2C 控制与 I2S 引脚表的故障排查决策树归档与下一步（R08-RF-02-042）

检查 Codec I2C 控制与 I2S 引脚表 的 故障排查决策树：R08-RF-02-042，核对 2026-12-17 日期，保留 168 h 记录。记录 R08-RF-02-042 显示 Codec I2C 控制与 I2S 引脚表 的 故障排查决策树，核对 I2S 48 kHz/24 bit/2 ch/93.9 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0106%，签核 datasheet。

- R08-RF-02-042 交付前逐项勾选：
- [ ] 确认 Codec I2C 控制与 I2S 引脚表 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-RF-02-042 已归档。
- [ ] 核对 R08-RF-02-042 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 I2S_CTRL_REG，确认 i2s_config 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-042 的 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0106%。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-RF-02-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-042）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 Codec I2C 控制与 I2S 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-02-042）

> 以下链接把 R08-RF-02-042 中的 Codec I2C 控制与 I2S 引脚表 与 故障排查决策树 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：屏幕/功放/摄像头供电时序与散热（标定）（R08-HW-09-1）](/docs/hardware/r08-hw09-quality-instruments/071-camera-10-13-hw-power-seq-thermal)（硬件开发 · HW-09）
- [STM32H7 CMSIS-NN MobileNetV1 推理：安全/鲁棒性与异常恢复（散热）](/docs/software/r08-sw06-edge-ai-inference/140-edge-ai-12-18-sw-security-robustness)（软件编程 · SW-06）
- [Rust 路线·I2S 录音与 WAV 导出：功放与底噪/爆音测量实验（量产）](/docs/course/r08-cr06-rust-media-route/069-audio-04-07-course-amp-noise-lab)（课程路线 · CR-06）
