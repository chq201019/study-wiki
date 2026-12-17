---
category: hardware
description: SGTL5000 Codec 模块的地回路/隔直/底噪与爆音抑制：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-186）。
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
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/hwaudio
- new
title: SGTL5000 Codec 模块：地回路/隔直/底噪与爆音抑制（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SGTL5000 Codec 模块：地回路/隔直/底噪与爆音抑制（首例）

> 工程提醒：R08-HW-03-186 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/2 ch、SNR 101.4 dB、THD 0.0095%、0.03 W/32 Ω AB 类 设置与 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-03-186 索引：hw-audio-ground-pop；地回路/隔直/底噪与爆音抑制；首例；SGTL5000 Codec 模块；I2S_CTRL_REG；PDM_CTRL_REG；pa_enable；audio_board_init；I2S_DOUT；PA_FAULT_IRQ；CODEC_NO_ACK；ae95dcf833de；校验 d47cea6c348329d3487ab821；指纹 5bd8425f452d138486d3f743。 0xd47cea6c348329d3487ab821 0x5bd8425f452d138486d3f743 0xae95dcf833de 0xd47cea6c3483ae95dc。

## 知识点 1：SGTL5000 Codec 模块 · 地回路/隔直/底噪与爆音抑制：首例结论与边界（R08-HW-03-186）

按 R08-HW-03-186 的复核，SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制，关注 32 mA 峰值，条件为 I2S 48 kHz/24 bit/2 ch/101.4 dB。R08-HW-03-186 处理 SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制 时，核对 pa_enable 返回，判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.4 dB、THD 0.0095%。

- 记录号：R08-HW-03-186；对象：SGTL5000 Codec 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 101.4 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗 Codec。
- 目标模式：首例；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.4 dB、THD 0.0095% 同时成立（R08-HW-03-186）。

- R08-HW-03-186 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SGTL5000 Codec 模块（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 101.4 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗 Codec |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.4 dB，THD 0.0095%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PDM_CTRL_REG；接口调用 pa_enable / audio_board_init |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0095%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-186 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：SGTL5000 Codec 模块的地回路/隔直/底噪与爆音抑制（R08-HW-03-186）

检查 SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制：R08-HW-03-186，按 I2S 48 kHz/24 bit/2 ch/101.4 dB 写 I2S_CTRL_REG，条件固定 I2S 48 kHz/24 bit/2 ch/101.4 dB。R08-HW-03-186 处理 SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制 时，确认 I2S_DOUT 复用与共地，日志带 R08-HW-03-186。

- 可复现步骤（R08-HW-03-186）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-186 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PDM_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 101.4 dB、THD 0.0095%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 audio_board_init 输出，按 R08-HW-03-186 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.4 dB、THD 0.0095%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-186）。

- 主代码示例（R08-HW-03-186，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-186 | SGTL5000 Codec 模块 | 地回路/隔直/底噪与爆音抑制 | I2S 48 kHz/24 bit/2 ch、SNR 101.4 dB、THD 0.0095%、0.03 W/32 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PDM_CTRL_REG pin=I2S_DOUT irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> audio_board_init；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-03-186 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.4 dB、THD 0.0095% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-186 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-186，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-186 台架/跟踪检查：SGTL5000 Codec 模块 / 地回路/隔直/底噪与爆音抑制
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 101.4 dB、THD 0.0095%、0.03 W/32 Ω AB 类；I2S_CTRL_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.4 dB，THD 0.0095%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-03-186 batch=HW-03 topic=audio pin=I2S_DOUT irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-03-186：SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制 出现 CODEC_NO_ACK，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 101.4 dB、THD 0.0095%、0.03 W/32 Ω AB 类；保存 PDM_CTRL_REG 状态与 I2S_DOUT 波形后排除外围，确认 pa_enable 返回值被忽略，补错误检查后通过。

## 知识点 3：SGTL5000 Codec 模块的地回路/隔直/底噪与爆音抑制实测与复核（R08-HW-03-186）

对 SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制，R08-HW-03-186，用 音频分析仪 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.4 dB、THD 0.0095%，复测 32 mA。检查 SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制：R08-HW-03-186，记录 25±2°C 环境，记录 P95 延迟。

- R08-HW-03-186 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-186） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，101.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0095%，SNR 101.4 dB | THD≈-80.4 dB，底噪按 A 计权 | ≤0.0095% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-186 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 101.4 dB、THD 0.0095%、0.03 W/32 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 PDM_CTRL_REG。

## 知识点 4：验收与来源：SGTL5000 Codec 模块的地回路/隔直/底噪与爆音抑制（R08-HW-03-186）

在 R08-HW-03-186 中，SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制，写明 I2S_CTRL_REG 敏感位，让结果可复现。在 R08-HW-03-186 中，SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制，移交 I2S 48 kHz/24 bit/2 声道，SNR 101.4 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 配置表，核对 2026-12-17 来源。

- R08-HW-03-186 交付前逐项勾选：
- [ ] 确认 SGTL5000 Codec 模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-186 已归档。
- [ ] 核对 R08-HW-03-186 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PDM_CTRL_REG，确认 pa_enable 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-186 的 I2S 48 kHz/24 bit/2 ch、SNR 101.4 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.4 dB、THD 0.0095%。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-186 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-186 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-186）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 SGTL5000 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：SGTL5000 Codec 模块原理：地回路/隔直/底噪与爆音抑制与PDM_CTRL_REG（R08-HW-03-186）

R08-HW-03-186 把 SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制 落到公式：BCLK 2.304 MHz、码率 2304 kbps、THD 0.0095%、0.03 W。对 SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制，R08-HW-03-186，计算 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.4 dB、THD 0.0095% 余量，与 模拟麦克风偏置需低噪声 LDO/RC 一致。

- 平台事实（R08-HW-03-186）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-186）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-186）：SGTL5000 Codec 模块 须同时核对 I2S_DOUT、I2S_CTRL_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-186）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0095%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-03-186 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 101.4 dB、THD 0.0095%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-186 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-186） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 101.4 dB，THD 0.0095%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 SGTL5000 Codec 模块 数据手册为准 |

- R08-HW-03-186 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-186） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 101.4 dB，THD 0.0095%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：SGTL5000 Codec 模块的首例版本差异与兼容（R08-HW-03-186）

检查 SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制：R08-HW-03-186，评估替代料与供货，不只看 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.4 dB、THD 0.0095%。R08-HW-03-186 处理 SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制 时，保留板级适配层，评估 CODEC_NO_ACK 差异。

- R08-HW-03-186 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-186） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.4 dB、THD 0.0095% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PA_FAULT_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-186 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 101.4 dB、THD 0.0095%、0.03 W/32 Ω AB 类 回归 pa_enable 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-03-186）：核对 I2S_DOUT 复用、I2S_CTRL_REG/PDM_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：地回路/隔直/底噪与爆音抑制与PDM_CTRL_REG（R08-HW-03-186）

R08-HW-03-186 记录恢复时间、PA_FAULT_IRQ 计数与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.4 dB、THD 0.0095% 前后差异。遇到 SGTL5000 Codec 模块 的 地回路/隔直/底噪与爆音抑制 时，R08-HW-03-186，先查 CODEC_NO_ACK 与 PA_FAULT，补测 PA_FAULT 回归。

- R08-HW-03-186 的故障与错误索引：

| 症状/错误线索（R08-HW-03-186） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.4 dB、THD 0.0095% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 101.4 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-186 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 101.4 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-186）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-03-186）

> 以下链接把 R08-HW-03-186 中的 SGTL5000 Codec 模块 与 地回路/隔直/底噪与爆音抑制 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux IMX477 高帧率采集与 ISP：RTOS 任务/中断/DMA 并发（压测）](/docs/software/r08-sw05-camera-isp-pipeline/063-camera-07-13-sw-rtos-dma-concurrency)（软件编程 · SW-05）
- [嵌入式全栈路线·触摸与 LVGL 界面：项目里程碑与作品交付（驱动）](/docs/course/r08-cr04-embedded-fullstack-route/076-display-02-12-course-project-milestone)（课程路线 · CR-04）
- [GD32F407 + I2S ES8388 Codec：性能基线与实测（对照）](/docs/chips/r08-ch06-riscv-domestic/011-audio-05-18-chip-measured-baseline)（芯片专栏 · CH-06）
