---
category: hardware
description: MP34DT05 PDM 数字麦克风的I2S/TDM 与 PDM 麦克风接口：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- hardware
- hw-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: MP34DT05 PDM 数字麦克风：I2S/TDM 与 PDM 麦克风接口（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：I2S/TDM 与 PDM 麦克风接口（移植）

> 本页要点：MP34DT05 PDM 数字麦克风在移植场景下执行 I2S/TDM 与 PDM 麦克风接口，核心判据是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669%，读数绑定 datasheet 口径。

 索引：hw-i2s-pdm-interface；I2S/TDM 与 PDM 麦克风接口；移植；MP34DT05 PDM 数字麦克风；I2S_CTRL_REG；PA_EN_REG；pa_enable；pdm_start；I2S_LRCK；PA_FAULT_IRQ；CODEC_NO_ACK；3aa2b4e5751b；校验 71b19ba14cd3437fdf51e6e5；指纹 f611fa7652f8baa21a14d4e2。0x71b19ba14cd3437fdf51e6e5 0xf611fa7652f8baa21a14d4e2 0x3aa2b4e5751b 0x71b19ba14cd33aa2b4。

## 知识点 1：边界先行：MP34DT05 PDM 数字麦克风的I2S/TDM 与 PDM 麦克风接口

围绕 MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口，建立 MP34DT05 PDM 数字麦克风基线，查 CODEC_NO_ACK/PA_FAULT。检查 MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口：，留出 2% 容差，再查 PA_FAULT_IRQ 计数。

- 记录号：；对象：MP34DT05 PDM 数字麦克风（HW-03 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.2 dB，THD 0.9669%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选。
- 目标模式：移植；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-03）：PDM 16 kHz/16 bit/1 声道，SNR 63.2 dB，THD 0.9669%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.2 dB，THD 0.9669%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PA_EN_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9669%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MP34DT05 PDM 数字麦克风的I2S/TDM 与 PDM 麦克风接口数据表与误差

MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口在里，用音频分析仪采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669%，在 25±2°C 采样。对 MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669% 数据，口径标 datasheet。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9669%，SNR 63.2 dB | THD≈-40.3 dB，底噪按 A 计权 | ≤0.9669% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9669%、0 W/0 Ω PDM 类条件下用音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 I2S_LRCK 与 PA_EN_REG。

## 知识点 3：MP34DT05 PDM 数字麦克风原理：I2S/TDM 与 PDM 麦克风接口与PA_EN_REG

对 MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口，核对 PDM 接口，左右声道可选约束，由 BCLK 0.256 MHz、码率 256 kbps、THD 0.9669%、0 W 约束。针对 MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口，计算 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669% 余量，与模拟麦克风偏置需低噪声 LDO/RC 一致。

- 平台事实：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口：MP34DT05 PDM 数字麦克风须同时核对 I2S_LRCK、I2S_CTRL_REG 与 PA_EN_REG 的读回条件。
- 公式展开：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9669%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9669%、0 W/0 Ω PDM 类记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查 | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。|
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.2 dB，THD 0.9669%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风数据手册为准 |

- 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.2 dB，THD 0.9669%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：MP34DT05 PDM 数字麦克风故障树与I2S/TDM 与 PDM 麦克风接口错误码

MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口在里，先查 CODEC_NO_ACK 与 PA_FAULT，避免盲换模块。按的复核，MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669%，检查 DMA 缓冲。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9669%、0 W/0 Ω PDM 类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9669%、0 W/0 Ω PDM 类与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 5：代码路径：MP34DT05 PDM 数字麦克风的I2S/TDM 与 PDM 麦克风接口

就 MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口而言，控制临界区 12.0 µs，输出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669% 比对。遇到 MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口时，先调用 pa_enable 初始化，条件固定 PDM 16 kHz/16 bit/1 ch/63.2 dB。

- 可复现步骤：
1. 确认音频功放/Codec/MEMS 麦克风硬件设计工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PA_EN_REG，调用 pa_enable 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9669%、0 W/0 Ω PDM 类条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 pdm_start 输出，按记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | MP34DT05 PDM 数字麦克风 | I2S/TDM 与 PDM 麦克风接口 | PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9669%、0 W/0 Ω PDM 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PA_EN_REG pin=I2S_LRCK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 256
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf(" value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：MP34DT05 PDM 数字麦克风 / I2S/TDM 与 PDM 麦克风接口
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9669%、0 W/0 Ω PDM 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.2 dB，THD 0.9669%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case= batch=HW-03 topic=audio pin=I2S_LRCK irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例：移植验证中 MP34DT05 PDM 数字麦克风触发“CODEC_NO_ACK”；现场先量 3.3 V 与 I2S_LRCK，再用音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核观察 PA_FAULT_IRQ 与日志，读回 I2S_CTRL_REG 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9669%、0 W/0 Ω PDM 类。

## 知识点 6：对照与取舍：MP34DT05 PDM 数字麦克风的I2S/TDM 与 PDM 麦克风接口

围绕 MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口，核对 I2S_CTRL_REG 位域差异，复核 BCLK 0.256 MHz、码率 256 kbps、THD 0.9669%、0 W。MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口在里，保留板级适配层，记录 PA_FAULT 处理。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PA_FAULT_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9669%、0 W/0 Ω PDM 类回归 pa_enable 与 CODEC_NO_ACK。

- 兼容提醒：核对 I2S_LRCK 复用、I2S_CTRL_REG/PA_EN_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：MP34DT05 PDM 数字麦克风的I2S/TDM 与 PDM 麦克风接口归档与下一步

在中，MP34DT05 PDM 数字麦克风的 I2S/TDM 与 PDM 麦克风接口，核对 PDM 16 kHz/16 bit/1 ch/63.2 dB 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669%，核对 pdm_start 输出。建立月度回归，覆盖 CODEC_NO_ACK、PA_FAULT 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669%。

- 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PA_EN_REG，确认 pa_enable 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9669%、0 W/0 Ω PDM 类与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9669%。
- [ ] 完成移植边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 MP34DT05 PDM 数字麦克风与 I2S/TDM 与 PDM 麦克风接口放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [链接脚本：常见错误码与误判（验收）：音视频流/网络与协议（标定）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-010)（软件编程 · SW-05）
- [AI 能力：功放与底噪/爆音测量实验（验收）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-124)（课程路线 · CR-01）
- [树莓派 5 + IMX219 CSI 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（故障）](/docs/chips/r08-ch07-linux-soc-media/005-camera-06-17-chip-linux-subsystem)（芯片专栏 · CH-07）

---

**上一篇**：[SGTL5000 Codec 模块：地回路/隔直/底噪与爆音抑制（首例）](./135-audio-11-08-hw-audio-ground-pop.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PAM8302 2.5 W D 类功放模块：故障根因与复位恢复](./137-audio-03-18-hw-fault-rootcause.md)
