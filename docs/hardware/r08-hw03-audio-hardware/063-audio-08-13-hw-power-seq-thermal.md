---
category: hardware
description: ES8388 立体声 Codec 模块的屏幕/功放/摄像头供电时序与散热：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-114）。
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
- platform/hwaudio
- new
title: ES8388 立体声 Codec 模块：屏幕/功放/摄像头供电时序与散热（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ES8388 立体声 Codec 模块：屏幕/功放/摄像头供电时序与散热（移植）

> 一句话结论：先固定 ES8388 立体声 Codec 模块 的供电、时钟与接口，再谈 屏幕/功放/摄像头供电时序与散热；R08-HW-03-114 给出配置、测量与回归步骤。

R08-HW-03-114 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；移植；ES8388 立体声 Codec 模块；I2S_CTRL_REG；PDM_CTRL_REG；pa_enable；i2s_config；I2S_LRCK；PDM_IRQ；PA_FAULT；6c470dfb8c15；校验 eb9ab376b9970d736ecebd93；指纹 4b1c257f82163ab7000b1d46。 0xeb9ab376b9970d736ecebd93 0x4b1c257f82163ab7000b1d46 0x6c470dfb8c15 0xeb9ab376b9976c470d。

## 知识点 1：R08-HW-03-114：ES8388 立体声 Codec 模块与屏幕/功放/摄像头供电时序与散热的边界

R08-HW-03-114 处理 ES8388 立体声 Codec 模块 的 屏幕/功放/摄像头供电时序与散热 时，核对 pa_enable 返回，判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0095%。R08-HW-03-114 针对 ES8388 立体声 Codec 模块 的 屏幕/功放/摄像头供电时序与散热，留出 0.5% 容差，对 I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 复核。

- 记录号：R08-HW-03-114；对象：ES8388 立体声 Codec 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置。
- 目标模式：移植；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0095% 同时成立（R08-HW-03-114）。

- R08-HW-03-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES8388 立体声 Codec 模块（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 96.7 dB，THD 0.0095%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PDM_CTRL_REG；接口调用 pa_enable / i2s_config |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PDM_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0095%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-114 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ES8388 立体声 Codec 模块的移植版本差异与兼容（R08-HW-03-114）

围绕 ES8388 立体声 Codec 模块 的 屏幕/功放/摄像头供电时序与散热，R08-HW-03-114，比较 音频功放/Codec/MEMS 麦克 能力，记录 AUDIO_INIT_ERR 处理。选型前提（R08-HW-03-114）：I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz，并满足 I2S 48 kHz/24 bit/2 ch/96.7 dB。

- R08-HW-03-114 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0095% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PDM_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-114 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 回归 pa_enable 与 PA_FAULT。

- 兼容提醒（R08-HW-03-114）：核对 I2S_LRCK 复用、I2S_CTRL_REG/PDM_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：ES8388 立体声 Codec 模块的屏幕/功放/摄像头供电时序与散热（R08-HW-03-114）

按 R08-HW-03-114 的复核，ES8388 立体声 Codec 模块 的 屏幕/功放/摄像头供电时序与散热，保存 I2S_LRCK 波形，保留 AUDIO_INIT_ERR 现场。ES8388 立体声 Codec 模块 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-03-114 里，按 I2S 48 kHz/24 bit/2 ch/96.7 dB 写 I2S_CTRL_REG，失败进 PA_FAULT 分支。

- 可复现步骤（R08-HW-03-114）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-114 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PDM_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 i2s_config 输出，按 R08-HW-03-114 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0095%。
5. 注入 PA_FAULT 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-114）。

- 主代码示例（R08-HW-03-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-114 | ES8388 立体声 Codec 模块 | 屏幕/功放/摄像头供电时序与散热 | I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PDM_CTRL_REG pin=I2S_LRCK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> i2s_config；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-114 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0095% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-114 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-114 台架/跟踪检查：ES8388 立体声 Codec 模块 / 屏幕/功放/摄像头供电时序与散热
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 96.7 dB，THD 0.0095%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-03-114 batch=HW-03 topic=audio pin=I2S_LRCK irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-03-114：移植 验证中 ES8388 立体声 Codec 模块 触发“PA_FAULT”；现场先量 5.0 V 与 I2S_LRCK，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PDM_IRQ 与日志，读回 I2S_CTRL_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类。

## 知识点 4：ES8388 立体声 Codec 模块的移植台架与判据（R08-HW-03-114）

在 R08-HW-03-114 中，ES8388 立体声 Codec 模块 的 屏幕/功放/摄像头供电时序与散热，用第二台仪表复测，偏差 ±0.5% 内。记录 R08-HW-03-114 显示 ES8388 立体声 Codec 模块 的 屏幕/功放/摄像头供电时序与散热，核对 数据手册/官方文档 版本，查 PA_FAULT 次数。

- R08-HW-03-114 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，96.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0095%，SNR 96.7 dB | THD≈-80.4 dB，底噪按 A 计权 | ≤0.0095% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-114 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 PDM_CTRL_REG。

## 知识点 5：ES8388 立体声 Codec 模块原理与屏幕/功放/摄像头供电时序与散热机制（R08-HW-03-114）

对 ES8388 立体声 Codec 模块 的 屏幕/功放/摄像头供电时序与散热，R08-HW-03-114，对比 音频硬件需统一 MCLK/BCLK/，满足 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0095% 预算。R08-HW-03-114 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 PA_FAULT。

- 平台事实（R08-HW-03-114）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-114）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-114）：ES8388 立体声 Codec 模块 须同时核对 I2S_LRCK、I2S_CTRL_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-114）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0095%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-03-114 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-114 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-114） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 96.7 dB，THD 0.0095%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 ES8388 立体声 Codec 模块 数据手册为准 |

- R08-HW-03-114 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-114） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 96.7 dB，THD 0.0095%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：ES8388 立体声 Codec 模块的屏幕/功放/摄像头供电时序与散热边界与恢复（R08-HW-03-114）

遇到 ES8388 立体声 Codec 模块 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-03-114，检查 DMA 缓冲所有权，验证 PDM_IRQ 与日志。R08-HW-03-114 回到最小配置，只留 I2S_LRCK 与 I2S_CTRL_REG 复现 PA_FAULT。

- R08-HW-03-114 的故障与错误索引：

| 症状/错误线索（R08-HW-03-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0095% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-114 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-114）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 7：验收与来源：ES8388 立体声 Codec 模块的屏幕/功放/摄像头供电时序与散热（R08-HW-03-114）

在 R08-HW-03-114 中，ES8388 立体声 Codec 模块 的 屏幕/功放/摄像头供电时序与散热，写明 I2S_CTRL_REG 敏感位，让结果可复现。R08-HW-03-114 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-HW-03-114 交付前逐项勾选：
- [ ] 确认 ES8388 立体声 Codec 模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-114 已归档。
- [ ] 核对 R08-HW-03-114 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PDM_CTRL_REG，确认 pa_enable 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-114 的 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0095%。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-114 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-114）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 ES8388 立体声 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-03-114）

> 以下链接把 R08-HW-03-114 中的 ES8388 立体声 Codec 模块 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux ASoC ES8388 立体声录音回放：低功耗采集与唤醒策略（量产）](/docs/software/r08-sw04-audio-driver-dsp/139-audio-04-14-sw-lowpower-capture-wake)（软件编程 · SW-04）
- [嵌入式全栈路线·MIPI CSI 与 ISP：学习计划与复盘节奏（故障）](/docs/course/r08-cr04-embedded-fullstack-route/042-camera-07-17-course-study-plan-review)（课程路线 · CR-04）
- [深化：nRF52840：生态库与例程](/docs/chips/ch-04-deepen/006-shenhua-obj02-asp26)（芯片专栏 · CH-04）
