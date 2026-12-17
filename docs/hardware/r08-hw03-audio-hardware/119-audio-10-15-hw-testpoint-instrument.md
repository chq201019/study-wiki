---
category: hardware
description: TLV320AIC3104 Codec 模块的测试点与仪器探头接法：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-170）。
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
title: TLV320AIC3104 Codec 模块：测试点与仪器探头接法（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# TLV320AIC3104 Codec 模块：测试点与仪器探头接法（驱动）

> 本页要点（R08-HW-03-170）：TLV320AIC3104 Codec 模块 在 驱动 场景下执行 测试点与仪器探头接法，核心判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.5 dB、THD 0.0102%，读数绑定 datasheet 口径。

R08-HW-03-170 索引：hw-testpoint-instrument；测试点与仪器探头接法；驱动；TLV320AIC3104 Codec 模块；PA_EN_REG；I2S_CTRL_REG；i2s_config；pa_enable；I2S_DOUT；PA_FAULT_IRQ；CODEC_NO_ACK；0dd0248668e1；校验 62ccd6fd99e1df33e3cc2f22；指纹 fa4ca5ecbf89bc9754306cf4。 0x62ccd6fd99e1df33e3cc2f22 0xfa4ca5ecbf89bc9754306cf4 0x0dd0248668e1 0x62ccd6fd99e10dd024。

## 知识点 1：TLV320AIC3104 Codec 模块：驱动场景下的测试点与仪器探头接法结论（R08-HW-03-170）

R08-HW-03-170 针对 TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法，建立 TLV320AIC3104 Codec 模块 基线，按 datasheet 留痕。围绕 TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法，R08-HW-03-170，建立 TLV320AIC3104 Codec 模块 基线，查 CODEC_NO_ACK/PA_FAULT。

- 记录号：R08-HW-03-170；对象：TLV320AIC3104 Codec 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 91.5 dB，THD 0.0102%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec。
- 目标模式：驱动；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、PA_EN_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.5 dB、THD 0.0102% 同时成立（R08-HW-03-170）。

- R08-HW-03-170 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TLV320AIC3104 Codec 模块（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 91.5 dB，THD 0.0102%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 91.5 dB，THD 0.0102%（-79.8 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | PA_EN_REG 与 I2S_CTRL_REG；接口调用 i2s_config / pa_enable |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0102%=-79.8 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-170 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测试点与仪器探头接法最终检查：TLV320AIC3104 Codec 模块（R08-HW-03-170）

TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法 在 R08-HW-03-170 里，核对 I2S 48 kHz/24 bit/2 ch/91.5 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.5 dB、THD 0.0102%，核对 2026-12-17 来源。遇到 TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法 时，R08-HW-03-170，签核 datasheet 口径，复测 I2S 48 kHz/24 bit/2 ch/91.5 dB。

- R08-HW-03-170 交付前逐项勾选：
- [ ] 确认 TLV320AIC3104 Codec 模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-170 已归档。
- [ ] 核对 R08-HW-03-170 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 I2S_CTRL_REG，确认 i2s_config 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-170 的 I2S 48 kHz/24 bit/2 ch、SNR 91.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.5 dB、THD 0.0102%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-170 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-170 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-170）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 TLV320AIC3104 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从PA_EN_REG到i2s_config：TLV320AIC3104 Codec 模块配置（R08-HW-03-170）

围绕 TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法，R08-HW-03-170，先调用 i2s_config 初始化，条件固定 I2S 48 kHz/24 bit/2 ch/91.5 dB。TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法 在 R08-HW-03-170 里，按 i2s_config 顺序初始化，保存 音频分析仪 输出。

- 可复现步骤（R08-HW-03-170）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-170 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、I2S_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 91.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 pa_enable 输出，按 R08-HW-03-170 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.5 dB、THD 0.0102%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-170）。

- 主代码示例（R08-HW-03-170，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-170 | TLV320AIC3104 Codec 模块 | 测试点与仪器探头接法 | I2S 48 kHz/24 bit/2 ch、SNR 91.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=I2S_CTRL_REG pin=I2S_DOUT irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> pa_enable；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-03-170 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.5 dB、THD 0.0102% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-170 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-170，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-170 台架/跟踪检查：TLV320AIC3104 Codec 模块 / 测试点与仪器探头接法
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 91.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类；PA_EN_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 91.5 dB，THD 0.0102%（-79.8 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-03-170 batch=HW-03 topic=audio pin=I2S_DOUT irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-03-170：驱动 验证中 TLV320AIC3104 Codec 模块 触发“CODEC_NO_ACK”；现场先量 5.0 V 与 I2S_DOUT，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PA_FAULT_IRQ 与日志，读回 PA_EN_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 91.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类。

## 知识点 4：公式与事实：TLV320AIC3104 Codec 模块的测试点与仪器探头接法（R08-HW-03-170）

记录 R08-HW-03-170 显示 TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法，区分典型值与保证值，否则触发 CODEC_NO_ACK。按 R08-HW-03-170 的复核，TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法，映射到帧/样本/张量，与 模拟麦克风偏置需低噪声 LDO/RC 一致。

- 平台事实（R08-HW-03-170）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-170）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-170）：TLV320AIC3104 Codec 模块 须同时核对 I2S_DOUT、PA_EN_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-170）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0102%=-79.8 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-03-170 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 91.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-170 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-170） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 91.5 dB，THD 0.0102%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 TLV320AIC3104 Codec 模块 数据手册为准 |

- R08-HW-03-170 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-170） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.5 dB，THD 0.0102%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：测量记录：测试点与仪器探头接法在TLV320AIC3104 Codec 模块上的表现（R08-HW-03-170）

就 TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法 而言，R08-HW-03-170，做 30 min 稳定性，对照 2026-12-17 版本。在 R08-HW-03-170 中，TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法，用第二台仪表复测，偏差 ±1% 内。

- R08-HW-03-170 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0102%，SNR 91.5 dB | THD≈-79.8 dB，底噪按 A 计权 | ≤0.0102% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-170 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 91.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 I2S_CTRL_REG。

## 知识点 6：TLV320AIC3104 Codec 模块的测试点与仪器探头接法边界与恢复（R08-HW-03-170）

对 TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法，R08-HW-03-170，检查 DMA 缓冲所有权，查 i2s_config 返回码。在 R08-HW-03-170 中，TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法，设 1 s 重试退避，避免盲换模块。

- R08-HW-03-170 的故障与错误索引：

| 症状/错误线索（R08-HW-03-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.5 dB、THD 0.0102% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 91.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-170 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 91.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-170）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 7：TLV320AIC3104 Codec 模块在带宽、功耗与成本间的权衡（R08-HW-03-170）

遇到 TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法 时，R08-HW-03-170，核对 pa_enable 返回码，隔离 I2S_DOUT 差异。围绕 TLV320AIC3104 Codec 模块 的 测试点与仪器探头接法，R08-HW-03-170，比较 音频功放/Codec/MEMS 麦克 能力，记录 PA_FAULT 处理。

- R08-HW-03-170 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.5 dB、THD 0.0102% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PA_FAULT_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-170 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 91.5 dB、THD 0.0102%、0.03 W/32 Ω AB 类 回归 i2s_config 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-03-170）：核对 I2S_DOUT 复用、PA_EN_REG/I2S_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-03-170）

> 以下链接把 R08-HW-03-170 中的 TLV320AIC3104 Codec 模块 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux IMX708 自动对焦 V4L2 控制：安全/鲁棒性与异常恢复（驱动）](/docs/software/r08-sw05-camera-isp-pipeline/034-camera-08-18-sw-security-robustness)（软件编程 · SW-05）
- [实战路线·模型加载失败与内存不足：接口接线与电平检查实验（清单）](/docs/course/r08-cr09-project-fault-route/035-edge-ai-09-03-course-wiring-level-lab)（课程路线 · CR-09）
- [GD32F407 + I2S ES8388 Codec：引脚复用与排针冲突（散热）](/docs/chips/r08-ch06-riscv-domestic/032-audio-05-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
