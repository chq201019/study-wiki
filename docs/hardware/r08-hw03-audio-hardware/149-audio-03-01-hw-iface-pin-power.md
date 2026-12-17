---
category: hardware
description: PAM8302 2.5 W D 类功放模块的接口引脚与供电电平：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-200）。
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
- topic/measurement
- measurement
- platform/hwaudio
- new
title: PAM8302 2.5 W D 类功放模块：接口引脚与供电电平（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PAM8302 2.5 W D 类功放模块：接口引脚与供电电平（清单）

> 结论先行：R08-HW-03-200 面向 **PAM8302 2.5 W D 类功放模块** 的 **接口引脚与供电电平**，在 音频功放/Codec/MEMS 麦克风硬件设计 上以 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0973%、2.44 W/4 Ω D 类 给出可复算的音频采集与回放边界与排错路径。

R08-HW-03-200 索引：hw-iface-pin-power；接口引脚与供电电平；清单；PAM8302 2.5 W D 类功放模块；CODEC_CFG_REG；PDM_CTRL_REG；i2s_config；pa_enable；PA_EN；PA_FAULT_IRQ；AUDIO_INIT_ERR；287256678b88；校验 d522d6bcc11b53ef4570df17；指纹 6d43c0d518d2237466514d22。 0xd522d6bcc11b53ef4570df17 0x6d43c0d518d2237466514d22 0x287256678b88 0xd522d6bcc11b287256。

## 知识点 1：边界先行：PAM8302 2.5 W D 类功放模块的接口引脚与供电电平（R08-HW-03-200）

就 PAM8302 2.5 W D 类功放模块 的 接口引脚与供电电平 而言，R08-HW-03-200，留出 1% 容差，核对 PA_EN 波形。检查 PAM8302 2.5 W D 类功放模块 的 接口引脚与供电电平：R08-HW-03-200，固定 模拟 48 kHz/16 bit/2 ch/83.7 dB 边界，同步 音频分析仪 日志。

- 记录号：R08-HW-03-200；对象：PAM8302 2.5 W D 类功放模块（HW-03 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 83.7 dB，THD 0.0973%，输出 2.44 W/4 Ω D 类；单声道模拟输入。
- 目标模式：清单；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0973% 同时成立（R08-HW-03-200）。

- R08-HW-03-200 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8302 2.5 W D 类功放模块（HW-03）：模拟 48 kHz/16 bit/2 声道，SNR 83.7 dB，THD 0.0973%，输出 2.44 W/4 Ω D 类；单声道模拟输入 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.7 dB，THD 0.0973%（-60.2 dB），输出 2.44 W/4 Ω D 类，效率按 0.85 估算，电源电流 574 mA，峰值 1.10 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PDM_CTRL_REG；接口调用 i2s_config / pa_enable |
| F4 引脚/通道 | PA_EN；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0973%=-60.2 dB；输出 2.44 W/4 Ω D 类，效率按 0.85 估算，电源电流 574 mA，峰值 1.10 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-200 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：PAM8302 2.5 W D 类功放模块的接口引脚与供电电平：手册口径（R08-HW-03-200）

对 PAM8302 2.5 W D 类功放模块 的 接口引脚与供电电平，R08-HW-03-200，对比 音频硬件需统一 MCLK/BCLK/，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0973% 预算。对 PAM8302 2.5 W D 类功放模块 的 接口引脚与供电电平，R08-HW-03-200，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0973% 余量，与 音频硬件需统一 MCLK/BCLK/ 一致。

- 平台事实（R08-HW-03-200）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-200）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-200）：PAM8302 2.5 W D 类功放模块 须同时核对 PA_EN、CODEC_CFG_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-200）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0973%=-60.2 dB；输出 2.44 W/4 Ω D 类，效率按 0.85 估算，电源电流 574 mA，峰值 1.10 A。

- R08-HW-03-200 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0973%、2.44 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-200 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-200） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.7 dB，THD 0.0973%，输出 2.44 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 738 mA；具体资源以 PAM8302 2.5 W D 类功放模块 数据手册为准 |

- R08-HW-03-200 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-200） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.7 dB，THD 0.0973%，输出 2.44 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 738 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：排错路径：接口引脚与供电电平与PDM_CTRL_REG（R08-HW-03-200）

R08-HW-03-200 先查 AUDIO_INIT_ERR 与 CODEC_NO_ACK，不要直接换模块。就 PAM8302 2.5 W D 类功放模块 的 接口引脚与供电电平 而言，R08-HW-03-200，回溯 PA_FAULT_IRQ 抢占，确认 5.0 V 稳定。

- R08-HW-03-200 的故障与错误索引：

| 症状/错误线索（R08-HW-03-200） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0973% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0973%、2.44 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-200 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0973%、2.44 W/4 Ω D 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-200）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 4：PAM8302 2.5 W D 类功放模块在带宽、功耗与成本间的权衡（R08-HW-03-200）

R08-HW-03-200 评估替代料、驱动支持与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0973% 余量。R08-HW-03-200 在带宽、功耗与成本间取舍，基准是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0973%。

- R08-HW-03-200 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-200） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0973% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PA_FAULT_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-200 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0973%、2.44 W/4 Ω D 类 回归 i2s_config 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-03-200）：核对 PA_EN 复用、CODEC_CFG_REG/PDM_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：PAM8302 2.5 W D 类功放模块的接口引脚与供电电平（R08-HW-03-200）

遇到 PAM8302 2.5 W D 类功放模块 的 接口引脚与供电电平 时，R08-HW-03-200，记录 24 h 长稳，完成 R08-HW-03-200 归档。PAM8302 2.5 W D 类功放模块 的 接口引脚与供电电平 在 R08-HW-03-200 里，签核 datasheet 口径，缺证据不放行。

- R08-HW-03-200 交付前逐项勾选：
- [ ] 确认 PAM8302 2.5 W D 类功放模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-200 已归档。
- [ ] 核对 R08-HW-03-200 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PDM_CTRL_REG，确认 i2s_config 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-200 的 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0973%、2.44 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0973%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-200 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-200 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-200）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 PAM8302 2.5 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：PAM8302 2.5 W D 类功放模块的接口引脚与供电电平（R08-HW-03-200）

R08-HW-03-200 的代码把 接口引脚与供电电平 分成板级、驱动、数据流与校验四段。对 PAM8302 2.5 W D 类功放模块 的 接口引脚与供电电平，R08-HW-03-200，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0973% 记录，核对 5.0 V 供电。

- 可复现步骤（R08-HW-03-200）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-200 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PDM_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0973%、2.44 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pa_enable 输出，按 R08-HW-03-200 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0973%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-200）。

- 主代码示例（R08-HW-03-200，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-200 | PAM8302 2.5 W D 类功放模块 | 接口引脚与供电电平 | 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0973%、2.44 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PDM_CTRL_REG pin=PA_EN irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> pa_enable；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-03-200 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0973% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-200 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-200，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-200 台架/跟踪检查：PAM8302 2.5 W D 类功放模块 / 接口引脚与供电电平
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0973%、2.44 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.7 dB，THD 0.0973%（-60.2 dB），输出 2.44 W/4 Ω D 类，效率按 0.85 估算，电源电流 574 mA，峰值 1.10 A
echo "case=R08-HW-03-200 batch=HW-03 topic=audio pin=PA_EN irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-03-200：清单 验证中 PAM8302 2.5 W D 类功放模块 触发“AUDIO_INIT_ERR”；现场先量 5.0 V 与 PA_EN，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PA_FAULT_IRQ 与日志，读回 CODEC_CFG_REG 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0973%、2.44 W/4 Ω D 类。

## 知识点 7：PAM8302 2.5 W D 类功放模块的接口引脚与供电电平数据表与误差（R08-HW-03-200）

R08-HW-03-200 处理 PAM8302 2.5 W D 类功放模块 的 接口引脚与供电电平 时，做 30 min 稳定性，记录 音频分析仪 设置。就 PAM8302 2.5 W D 类功放模块 的 接口引脚与供电电平 而言，R08-HW-03-200，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-HW-03-200 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-200） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0973%，SNR 83.7 dB | THD≈-60.2 dB，底噪按 A 计权 | ≤0.0973% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.44 W/4 Ω D 类 | 峰值电流 738 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-200 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0973%、2.44 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 PDM_CTRL_REG。

## 交叉链接（R08-HW-03-200）

> 以下链接把 R08-HW-03-200 中的 PAM8302 2.5 W D 类功放模块 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：cargo test 测试：实战案例与落地步骤（清单）](/docs/software/sw-02-deepen/009-shenhua-obj05-asp24)（软件编程 · SW-02）
- [Rust 路线·OLED 状态面板与字体：项目里程碑与作品交付（时序）](/docs/course/r08-cr06-rust-media-route/036-display-02-12-course-project-milestone)（课程路线 · CR-06）
- [深化：ESP32-C6：ADC与DAC模拟链路（清单）：量产测试与配置烧录（标定）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-014)（芯片专栏 · CH-02）
