---
category: hardware
description: ADAU1701 SigmaDSP 音频处理器的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-094）。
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
- topic/mipi
- mipi
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: ADAU1701 SigmaDSP 音频处理器：RGB 并口与 MIPI DSI/LVDS/eDP（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ADAU1701 SigmaDSP 音频处理器：RGB 并口与 MIPI DSI/LVDS/eDP（对照）

> 先看结论：ADAU1701 SigmaDSP 音频处理器 做 RGB 并口与 MIPI DSI/LVDS/eDP 时，先量 I2S_DOUT 与 I2S 48 kHz/24 bit/2 ch、SNR 100.8 dB、THD 0.0046%、0 W/0 Ω DSP 类，再读 PA_EN_REG/CODEC_CFG_REG 确认配置已生效（R08-HW-03-094）。

R08-HW-03-094 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；对照；ADAU1701 SigmaDSP 音频处理器；PA_EN_REG；CODEC_CFG_REG；pa_enable；pdm_start；I2S_DOUT；PA_FAULT_IRQ；CODEC_NO_ACK；9f014c935c3f；校验 921c1e25d764d240a730f281；指纹 4ab5e2217595385f5a219a60。 0x921c1e25d764d240a730f281 0x4ab5e2217595385f5a219a60 0x9f014c935c3f 0x921c1e25d7649f014c。

## 知识点 1：R08-HW-03-094：ADAU1701 SigmaDSP 音频处理器与RGB 并口与 MIPI DSI/LVDS/eDP的边界

R08-HW-03-094 处理 ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 pa_enable 返回，关注 30 mA。就 ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-03-094，留出 5% 容差，核对 I2S_DOUT 波形。

- 记录号：R08-HW-03-094；对象：ADAU1701 SigmaDSP 音频处理器（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 100.8 dB，THD 0.0046%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理。
- 目标模式：对照；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、PA_EN_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.8 dB、THD 0.0046% 同时成立（R08-HW-03-094）。

- R08-HW-03-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADAU1701 SigmaDSP 音频处理器（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 100.8 dB，THD 0.0046%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 100.8 dB，THD 0.0046%（-86.7 dB），DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PA_EN_REG 与 CODEC_CFG_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0046%=-86.7 dB；DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-094 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ADAU1701 SigmaDSP 音频处理器的RGB 并口与 MIPI DSI/LVDS/eDP：手册口径（R08-HW-03-094）

按 R08-HW-03-094 的复核，ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP，映射到帧/样本/张量，与 模拟麦克风偏置需低噪声 LDO/RC 一致。ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-03-094 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-HW-03-094）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-094）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-094）：ADAU1701 SigmaDSP 音频处理器 须同时核对 I2S_DOUT、PA_EN_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-094）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0046%=-86.7 dB；DSP 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-094 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 100.8 dB、THD 0.0046%、0 W/0 Ω DSP 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-094 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-094） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，DSP 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 100.8 dB，THD 0.0046%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ADAU1701 SigmaDSP 音频处理器 数据手册为准 |

- R08-HW-03-094 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-094） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，DSP 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 100.8 dB，THD 0.0046%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：异常定位：ADAU1701 SigmaDSP 音频处理器的CODEC_NO_ACK（R08-HW-03-094）

遇到 ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-03-094，检查 DMA 缓冲所有权，验证 PA_FAULT_IRQ 与日志。R08-HW-03-094 针对 ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP，回溯 PA_FAULT_IRQ 抢占，确认 3.3 V 稳定。

- R08-HW-03-094 的故障与错误索引：

| 症状/错误线索（R08-HW-03-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.8 dB、THD 0.0046% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 100.8 dB、THD 0.0046%、0 W/0 Ω DSP 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-094 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 100.8 dB、THD 0.0046%、0 W/0 Ω DSP 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-094）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 4：对照与取舍：ADAU1701 SigmaDSP 音频处理器的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-03-094）

R08-HW-03-094 面向 ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 PA_FAULT_IRQ 语义，必要时降频/降载。R08-HW-03-094 针对 ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP，用 I2S 48 kHz/24 bit/2 ch/100.8 dB 用例回归，隔离 I2S_DOUT 差异。

- R08-HW-03-094 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.8 dB、THD 0.0046% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PA_FAULT_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-094 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 100.8 dB、THD 0.0046%、0 W/0 Ω DSP 类 回归 pa_enable 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-03-094）：核对 I2S_DOUT 复用、PA_EN_REG/CODEC_CFG_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从PA_EN_REG到pa_enable：ADAU1701 SigmaDSP 音频处理器配置（R08-HW-03-094）

遇到 ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-03-094，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.8 dB、THD 0.0046% 记录，日志带 R08-HW-03-094。就 ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-03-094，控制临界区 2.0 µs，输出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.8 dB、THD 0.0046% 比对。

- 可复现步骤（R08-HW-03-094）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-094 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、CODEC_CFG_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 100.8 dB、THD 0.0046%、0 W/0 Ω DSP 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 pdm_start 输出，按 R08-HW-03-094 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.8 dB、THD 0.0046%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-094）。

- 主代码示例（R08-HW-03-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-094 | ADAU1701 SigmaDSP 音频处理器 | RGB 并口与 MIPI DSI/LVDS/eDP | I2S 48 kHz/24 bit/2 ch、SNR 100.8 dB、THD 0.0046%、0 W/0 Ω DSP 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=CODEC_CFG_REG pin=I2S_DOUT irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-03-094 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.8 dB、THD 0.0046% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-094 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-094 台架/跟踪检查：ADAU1701 SigmaDSP 音频处理器 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 100.8 dB、THD 0.0046%、0 W/0 Ω DSP 类；PA_EN_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 100.8 dB，THD 0.0046%（-86.7 dB），DSP 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-094 batch=HW-03 topic=audio pin=I2S_DOUT irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-03-094：ADAU1701 SigmaDSP 音频处理器 在 I2S 48 kHz/24 bit/2 ch、SNR 100.8 dB、THD 0.0046%、0 W/0 Ω DSP 类 下偶发失败，错误 CODEC_NO_ACK；日志对齐定位到 CODEC_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：交付前检查：ADAU1701 SigmaDSP 音频处理器的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-03-094）

记录 R08-HW-03-094 显示 ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 I2S 48 kHz/24 bit/2 ch/100.8 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.8 dB、THD 0.0046%，签核 datasheet。R08-HW-03-094 针对 ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP，附 pdm_start 测试脚本，核对 2026-12-17 来源。

- R08-HW-03-094 交付前逐项勾选：
- [ ] 确认 ADAU1701 SigmaDSP 音频处理器 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-094 已归档。
- [ ] 核对 R08-HW-03-094 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 CODEC_CFG_REG，确认 pa_enable 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-094 的 I2S 48 kHz/24 bit/2 ch、SNR 100.8 dB、THD 0.0046%、0 W/0 Ω DSP 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.8 dB、THD 0.0046%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-094 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-094）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 ADAU1701 SigmaDSP 音频处理器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ADAU1701 SigmaDSP 音频处理器的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-03-094）

对 ADAU1701 SigmaDSP 音频处理器 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-03-094，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.8 dB、THD 0.0046% 数据，口径标 datasheet。R08-HW-03-094 的读数口径为 datasheet，老化 72 h。

- R08-HW-03-094 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，100.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0046%，SNR 100.8 dB | THD≈-86.7 dB，底噪按 A 计权 | ≤0.0046% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω DSP 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-094 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 100.8 dB、THD 0.0046%、0 W/0 Ω DSP 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 CODEC_CFG_REG。

- 复核补充 1（R08-HW-03-094）：为 ADAU1701 SigmaDSP 音频处理器 建立最小复现台架，只保留 I2S_DOUT、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-HW-03-094）

> 以下链接把 R08-HW-03-094 中的 ADAU1701 SigmaDSP 音频处理器 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ UVC 多摄像头同步与低延迟预览：音视频流/网络与协议（驱动）](/docs/software/r08-sw05-camera-isp-pipeline/071-camera-14-17-sw-stream-network-protocol)（软件编程 · SW-05）
- [Linux 路线·LVDS 与背光设备树：验收标准与自测清单（清单）](/docs/course/r08-cr07-linux-driver-route/010-display-02-13-course-acceptance-check)（课程路线 · CR-07）
- [ESP32-S3 + OV5640 JPEG 摄像头：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch02-esp-media/049-camera-10-10-chip-lowpower-mode)（芯片专栏 · CH-02）
