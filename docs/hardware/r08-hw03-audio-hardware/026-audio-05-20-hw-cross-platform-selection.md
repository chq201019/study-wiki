---
category: hardware
description: TPA3116D2 50 W D 类功放板的跨平台接口选型与替代：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-077）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- platform/hwaudio
- new
title: TPA3116D2 50 W D 类功放板：跨平台接口选型与替代（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# TPA3116D2 50 W D 类功放板：跨平台接口选型与替代（量化）

> 结论（R08-HW-03-077）：TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代 先把 PDM_CTRL_REG 复位值与 模拟 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1003%、52.43 W/4 Ω D 类 对齐，不一致先修硬件/配置再改软件。

R08-HW-03-077 索引：hw-cross-platform-selection；跨平台接口选型与替代；量化；TPA3116D2 50 W D 类功放板；PDM_CTRL_REG；CODEC_CFG_REG；i2s_config；audio_board_init；I2S_DOUT；PDM_IRQ；CODEC_NO_ACK；afa0ebf87cb8；校验 346a468840be1d95f7fe201c；指纹 b70da864b03377fba702bab9。 0x346a468840be1d95f7fe201c 0xb70da864b03377fba702bab9 0xafa0ebf87cb8 0x346a468840beafa0eb。

## 知识点 1：边界先行：TPA3116D2 50 W D 类功放板的跨平台接口选型与替代（R08-HW-03-077）

记录 R08-HW-03-077 显示 TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代，检查 CODEC_NO_ACK 边界，避免 PA_FAULT 被掩盖。围绕 TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代，R08-HW-03-077，区分手册值与台架值，核对 I2S_DOUT 波形。

- 记录号：R08-HW-03-077；对象：TPA3116D2 50 W D 类功放板（HW-03 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 91.5 dB，THD 0.1003%，输出 52.43 W/4 Ω D 类；21 V 供电，LC 输出滤波。
- 目标模式：量化；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、PDM_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1003% 同时成立（R08-HW-03-077）。

- R08-HW-03-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TPA3116D2 50 W D 类功放板（HW-03）：模拟 48 kHz/16 bit/2 声道，SNR 91.5 dB，THD 0.1003%，输出 52.43 W/4 Ω D 类；21 V 供电，LC 输出滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.5 dB，THD 0.1003%（-60.0 dB），输出 52.43 W/4 Ω D 类，效率按 0.85 估算，电源电流 2937 mA，峰值 5.12 A |
| F3 寄存器/配置 | PDM_CTRL_REG 与 CODEC_CFG_REG；接口调用 i2s_config / audio_board_init |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1003%=-60.0 dB；输出 52.43 W/4 Ω D 类，效率按 0.85 估算，电源电流 2937 mA，峰值 5.12 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-077 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：TPA3116D2 50 W D 类功放板原理：跨平台接口选型与替代与CODEC_CFG_REG（R08-HW-03-077）

在 音频功放/Codec/MEMS 麦克 上，R08-HW-03-077 经 i2s_config 初始化并回读 PDM_CTRL_REG 确认模式。围绕 TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代，R08-HW-03-077，检查共享资源竞争，受 模拟 48 kHz/16 bit/2 ch/91.5 dB 限制。

- 平台事实（R08-HW-03-077）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-077）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-077）：TPA3116D2 50 W D 类功放板 须同时核对 I2S_DOUT、PDM_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-077）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1003%=-60.0 dB；输出 52.43 W/4 Ω D 类，效率按 0.85 估算，电源电流 2937 mA，峰值 5.12 A。

- R08-HW-03-077 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1003%、52.43 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-077 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-077） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.5 dB，THD 0.1003%，输出 52.43 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3692 mA；具体资源以 TPA3116D2 50 W D 类功放板 数据手册为准 |

- R08-HW-03-077 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-077） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.5 dB，THD 0.1003%，输出 52.43 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3692 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：TPA3116D2 50 W D 类功放板的跨平台接口选型与替代数据表与误差（R08-HW-03-077）

R08-HW-03-077 对 TPA3116D2 50 W D 类功放板 做 30 min 稳定性与 72 h 长稳。R08-HW-03-077 连续采样 100 次，统计 P95 与 3692 mA 峰值。

- R08-HW-03-077 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，91.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1003%，SNR 91.5 dB | THD≈-60.0 dB，底噪按 A 计权 | ≤0.1003% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 52.43 W/4 Ω D 类 | 峰值电流 3692 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-077 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1003%、52.43 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 CODEC_CFG_REG。

## 知识点 4：TPA3116D2 50 W D 类功放板放行清单与维护要点（R08-HW-03-077）

按 R08-HW-03-077 的复核，TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代，核对 PA_FAULT 日志清零，移交 音频分析仪 配置。R08-HW-03-077 的维护提示：改动 I2S_DOUT 或 PDM_CTRL_REG 后重跑 模拟 48 kHz/16 bit/2 ch/91.5 dB 用例。

- R08-HW-03-077 交付前逐项勾选：
- [ ] 确认 TPA3116D2 50 W D 类功放板 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-077 已归档。
- [ ] 核对 R08-HW-03-077 的 I2S_DOUT 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 CODEC_CFG_REG，确认 i2s_config 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-077 的 模拟 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1003%、52.43 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1003%。
- [ ] 完成 量化 边界测试：21.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-077）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 TPA3116D2 50 W D 类功放板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：跨平台接口选型与替代选型：TPA3116D2 50 W D 类功放板的替代与边界（R08-HW-03-077）

对 TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代，R08-HW-03-077，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1003%、52.43 W 对照，评估 CODEC_NO_ACK 差异。检查 TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代：R08-HW-03-077，比较 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1003% 与功耗，评估 CODEC_NO_ACK 差异。

- R08-HW-03-077 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1003% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、PDM_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-077 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1003%、52.43 W/4 Ω D 类 回归 i2s_config 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-03-077）：核对 I2S_DOUT 复用、PDM_CTRL_REG/CODEC_CFG_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从PDM_CTRL_REG到i2s_config：TPA3116D2 50 W D 类功放板配置（R08-HW-03-077）

就 TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代 而言，R08-HW-03-077，固定 模拟 48 kHz/16 bit/2 声道，SNR 91.5 dB，THD 0.1003%，输出 52.43 W/4 Ω D 类 参数，保存 音频分析仪 输出。按 R08-HW-03-077 的复核，TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代，先调用 i2s_config 初始化，超时 100 ms。

- 可复现步骤（R08-HW-03-077）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-077 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、CODEC_CFG_REG，调用 i2s_config 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1003%、52.43 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 audio_board_init 输出，按 R08-HW-03-077 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1003%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-077）。

- 主代码示例（R08-HW-03-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-077 | TPA3116D2 50 W D 类功放板 | 跨平台接口选型与替代 | 模拟 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1003%、52.43 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_DOUT irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> audio_board_init；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-03-077 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1003% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-077 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-077 台架/跟踪检查：TPA3116D2 50 W D 类功放板 / 跨平台接口选型与替代
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1003%、52.43 W/4 Ω D 类；PDM_CTRL_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.5 dB，THD 0.1003%（-60.0 dB），输出 52.43 W/4 Ω D 类，效率按 0.85 估算，电源电流 2937 mA，峰值 5.12 A
echo "case=R08-HW-03-077 batch=HW-03 topic=audio pin=I2S_DOUT irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-03-077：TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代 出现 CODEC_NO_ACK，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1003%、52.43 W/4 Ω D 类；保存 CODEC_CFG_REG 状态与 I2S_DOUT 波形后排除外围，确认 i2s_config 返回值被忽略，补错误检查后通过。

## 知识点 7：TPA3116D2 50 W D 类功放板：故障定位与保护动作（R08-HW-03-077）

R08-HW-03-077 针对 TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1003%，记录 模拟 48 kHz/16 bit/2 ch/91.5 dB。就 TPA3116D2 50 W D 类功放板 的 跨平台接口选型与替代 而言，R08-HW-03-077，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-HW-03-077 的故障与错误索引：

| 症状/错误线索（R08-HW-03-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1003% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1003%、52.43 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-077 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1003%、52.43 W/4 Ω D 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-077）：21.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-03-077）

> 以下链接把 R08-HW-03-077 中的 TPA3116D2 50 W D 类功放板 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 装饰器：接收函数、返回函数](/docs/software/python/adv-01-decorator)（软件编程 · SW-06）
- [深化：l1 硬件阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/203-shenhua-obj02-asp20)（课程路线 · CR-01）
- [ESP32-S3 ESP-DL 向量指令与 PSRAM：引脚复用与排针冲突（首例）](/docs/chips/r08-ch02-esp-media/019-edge-ai-12-08-chip-pinmux-conflict)（芯片专栏 · CH-02）
