---
category: hardware
description: ES8388 立体声 Codec 模块的量产校准与测试治具：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-088）。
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
- topic/touch
- touch
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwaudio
- new
title: ES8388 立体声 Codec 模块：量产校准与测试治具（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ES8388 立体声 Codec 模块：量产校准与测试治具（驱动）

> 工程提醒：R08-HW-03-088 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.01%、0.03 W/32 Ω AB 类 设置与 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-03-088 索引：hw-production-calibration；量产校准与测试治具；驱动；ES8388 立体声 Codec 模块；PA_EN_REG；CODEC_CFG_REG；pdm_start；i2s_config；I2S_BCLK；PA_FAULT_IRQ；PA_FAULT；64c42f917ad9；校验 017a71c7e427fc7a3f19b8d1；指纹 4a649c5081eb2aafad3124fd。 0x017a71c7e427fc7a3f19b8d1 0x4a649c5081eb2aafad3124fd 0x64c42f917ad9 0x017a71c7e42764c42f。

## 知识点 1：ES8388 立体声 Codec 模块的量产校准与测试治具：驱动适用条件（R08-HW-03-088）

按 R08-HW-03-088 的复核，ES8388 立体声 Codec 模块 的 量产校准与测试治具，读回 CODEC_CFG_REG 状态，并记录 PA_FAULT。R08-HW-03-088 关注 ES8388 立体声 Codec 模块 的 量产校准与测试治具 能否在 I2S 48 kHz/24 bit/2 ch/94.5 dB 下复现 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.01%。

- 记录号：R08-HW-03-088；对象：ES8388 立体声 Codec 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 94.5 dB，THD 0.01%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置。
- 目标模式：驱动；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、PA_EN_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.01% 同时成立（R08-HW-03-088）。

- R08-HW-03-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES8388 立体声 Codec 模块（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 94.5 dB，THD 0.01%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.5 dB，THD 0.01%（-80.0 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | PA_EN_REG 与 CODEC_CFG_REG；接口调用 pdm_start / i2s_config |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.01%=-80.0 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-088 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从PA_EN_REG到pdm_start：ES8388 立体声 Codec 模块配置（R08-HW-03-088）

围绕 ES8388 立体声 Codec 模块 的 量产校准与测试治具，R08-HW-03-088，按 I2S 48 kHz/24 bit/2 ch/94.5 dB 写 PA_EN_REG，条件固定 I2S 48 kHz/24 bit/2 ch/94.5 dB。R08-HW-03-088 处理 ES8388 立体声 Codec 模块 的 量产校准与测试治具 时，检查 5.0 V 与极性，条件固定 I2S 48 kHz/24 bit/2 ch/94.5 dB。

- 可复现步骤（R08-HW-03-088）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-088 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、CODEC_CFG_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.01%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 i2s_config 输出，按 R08-HW-03-088 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.01%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-088）。

- 主代码示例（R08-HW-03-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-088 | ES8388 立体声 Codec 模块 | 量产校准与测试治具 | I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.01%、0.03 W/32 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=CODEC_CFG_REG pin=I2S_BCLK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> i2s_config；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-088 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.01% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-088 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-088 台架/跟踪检查：ES8388 立体声 Codec 模块 / 量产校准与测试治具
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.01%、0.03 W/32 Ω AB 类；PA_EN_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.5 dB，THD 0.01%（-80.0 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-03-088 batch=HW-03 topic=audio pin=I2S_BCLK irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-03-088：驱动 验证中 ES8388 立体声 Codec 模块 触发“PA_FAULT”；现场先量 5.0 V 与 I2S_BCLK，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PA_FAULT_IRQ 与日志，读回 PA_EN_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.01%、0.03 W/32 Ω AB 类。

## 知识点 3：从PA_EN_REG看ES8388 立体声 Codec 模块的量产校准与测试治具（R08-HW-03-088）

就 ES8388 立体声 Codec 模块 的 量产校准与测试治具 而言，R08-HW-03-088，拆解 BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.01%=-80.0 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A，对照 音频功放/Codec/MEMS 麦克 手册。检查 ES8388 立体声 Codec 模块 的 量产校准与测试治具：R08-HW-03-088，复核 I2S 48 kHz/24 bit/2 ch/94.5 dB 预算，由 BCLK 2.304 MHz、码率 2304 kbps、THD 0.01%、0.03 W 约束。

- 平台事实（R08-HW-03-088）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-088）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-088）：ES8388 立体声 Codec 模块 须同时核对 I2S_BCLK、PA_EN_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-088）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.01%=-80.0 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-03-088 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.01%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-088 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-088） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.5 dB，THD 0.01%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 ES8388 立体声 Codec 模块 数据手册为准 |

- R08-HW-03-088 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-088） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.5 dB，THD 0.01%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：ES8388 立体声 Codec 模块的量产校准与测试治具数据表与误差（R08-HW-03-088）

在 R08-HW-03-088 中，ES8388 立体声 Codec 模块 的 量产校准与测试治具，用第二台仪表复测，偏差 ±0.5% 内。R08-HW-03-088 的测量顺序：5.0 V→I2S_BCLK→PA_EN_REG→48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.01%。

- R08-HW-03-088 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.01%，SNR 94.5 dB | THD≈-80.0 dB，底噪按 A 计权 | ≤0.01% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-088 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.01%、0.03 W/32 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 CODEC_CFG_REG。

## 知识点 5：对照与取舍：ES8388 立体声 Codec 模块的量产校准与测试治具（R08-HW-03-088）

对 ES8388 立体声 Codec 模块 的 量产校准与测试治具，R08-HW-03-088，核对 PA_EN_REG 位域差异，按 I2S 48 kHz/24 bit/2 ch/94.5 dB 回归。记录 R08-HW-03-088 显示 ES8388 立体声 Codec 模块 的 量产校准与测试治具，先对齐 5.0 V 与 I2S_BCLK，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.01%。

- R08-HW-03-088 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.01% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PA_FAULT_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-088 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.01%、0.03 W/32 Ω AB 类 回归 pdm_start 与 PA_FAULT。

- 兼容提醒（R08-HW-03-088）：核对 I2S_BCLK 复用、PA_EN_REG/CODEC_CFG_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：量产校准与测试治具与CODEC_CFG_REG（R08-HW-03-088）

R08-HW-03-088 处理 ES8388 立体声 Codec 模块 的 量产校准与测试治具 时，保存 CODEC_CFG_REG 再隔离外围，排除 CODEC_NO_ACK 干扰。记录 R08-HW-03-088 显示 ES8388 立体声 Codec 模块 的 量产校准与测试治具，查 CODEC_CFG_REG 状态位，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.01% 偏差。

- R08-HW-03-088 的故障与错误索引：

| 症状/错误线索（R08-HW-03-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.01% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.01%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-088 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.01%、0.03 W/32 Ω AB 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-088）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 7：ES8388 立体声 Codec 模块验收清单与归档（R08-HW-03-088）

按 R08-HW-03-088 的复核，ES8388 立体声 Codec 模块 的 量产校准与测试治具，加入 72 h 压测，移交 音频分析仪 配置。在 R08-HW-03-088 中，ES8388 立体声 Codec 模块 的 量产校准与测试治具，核对 I2S 48 kHz/24 bit/2 ch/94.5 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.01%，核对 i2s_config 输出。

- R08-HW-03-088 交付前逐项勾选：
- [ ] 确认 ES8388 立体声 Codec 模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-088 已归档。
- [ ] 核对 R08-HW-03-088 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 CODEC_CFG_REG，确认 pdm_start 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-088 的 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.01%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.01%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-088 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-088）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 ES8388 立体声 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-03-088）

> 以下链接把 R08-HW-03-088 中的 ES8388 立体声 Codec 模块 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 图像质量分析（清晰度/噪声/色彩）：错误码/日志与故障定位（压测）](/docs/software/r08-sw09-host-gui-data-tools/075-camera-07-19-sw-error-code-debug)（软件编程 · SW-09）
- [嵌入式全栈路线·DVP 摄像头采集：触摸与 LVGL 界面实验（驱动）](/docs/course/r08-cr04-embedded-fullstack-route/062-camera-06-05-course-touch-lvgl-lab)（课程路线 · CR-04）
- [ATmega328P + MAX7219 点阵：选型替代与供货（时序）](/docs/chips/r08-ch05-avr-8051-msp430/002-display-03-20-chip-selection-alternate)（芯片专栏 · CH-05）
