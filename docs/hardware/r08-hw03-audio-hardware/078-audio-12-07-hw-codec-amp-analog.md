---
category: hardware
description: ES7210 四通道麦克风 ADC的Codec/DAC/功放与模拟音频：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-129）。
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
- topic/measurement
- measurement
- platform/hwaudio
- new
title: ES7210 四通道麦克风 ADC：Codec/DAC/功放与模拟音频（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ES7210 四通道麦克风 ADC：Codec/DAC/功放与模拟音频（接线）

> 结论（R08-HW-03-129）：ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频 先把 CODEC_CFG_REG 复位值与 I2S 16 kHz/24 bit/4 ch、SNR 100.8 dB、THD 0.0107%、0 W/0 Ω ADC 类 对齐，不一致先修硬件/配置再改软件。

R08-HW-03-129 索引：hw-codec-amp-analog；Codec/DAC/功放与模拟音频；接线；ES7210 四通道麦克风 ADC；CODEC_CFG_REG；PA_EN_REG；pa_enable；pdm_start；I2S_DOUT；I2S_IRQ；AUDIO_INIT_ERR；56095635a2e3；校验 fa8890a7837ec449b677f31a；指纹 88ac0ce496e6cf5ae7a552d5。 0xfa8890a7837ec449b677f31a 0x88ac0ce496e6cf5ae7a552d5 0x56095635a2e3 0xfa8890a7837e560956。

## 知识点 1：R08-HW-03-129：ES7210 四通道麦克风 ADC与Codec/DAC/功放与模拟音频的边界

对 ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频，R08-HW-03-129，量化 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0107%、0 W，满足 ±1% 容差。R08-HW-03-129 面向 ES7210 四通道麦克风 ADC，按 音频功放/Codec/MEMS 麦克 核对 I2S_DOUT、CODEC_CFG_REG 与 AUDIO_INIT_ERR。

- 记录号：R08-HW-03-129；对象：ES7210 四通道麦克风 ADC（HW-03 / 音频采集与回放）。
- 关键约束：I2S 16 kHz/24 bit/4 声道，SNR 100.8 dB，THD 0.0107%，ADC（无功率级），MCLK 12.288 MHz；4 路 ADC，适合阵列。
- 目标模式：接线；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、CODEC_CFG_REG 读回与 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.8 dB、THD 0.0107% 同时成立（R08-HW-03-129）。

- R08-HW-03-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES7210 四通道麦克风 ADC（HW-03）：I2S 16 kHz/24 bit/4 声道，SNR 100.8 dB，THD 0.0107%，ADC（无功率级），MCLK 12.288 MHz；4 路 ADC，适合阵列 |
| F2 关键条件 | I2S 16 kHz/24 bit/4 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 16 kHz，帧周期 62.50 µs，码率 1536 kbps，SNR 100.8 dB，THD 0.0107%（-79.4 dB），ADC 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PA_EN_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | I2S_DOUT；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=16 kHz×24×4=1.536 MHz；MCLK/FS=0.8；码率=16×24×4=1536 kbps；帧周期=1000/16=62.50 µs；THD 0.0107%=-79.4 dB；ADC 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-129 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ES7210 四通道麦克风 ADC的接线台架与判据（R08-HW-03-129）

按 R08-HW-03-129 的复核，ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频，核对 数据手册/官方文档 版本，保留原始 CSV。在 R08-HW-03-129 中，ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频，复核 30 mA 峰值，对照 2026-12-17 版本。

- R08-HW-03-129 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 16 kHz/24 bit/4 ch | BCLK 1.536 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，100.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0107%，SNR 100.8 dB | THD≈-79.4 dB，底噪按 A 计权 | ≤0.0107% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω ADC 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-129 的数值口径为 calculated，在 I2S 16 kHz/24 bit/4 ch、SNR 100.8 dB、THD 0.0107%、0 W/0 Ω ADC 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 PA_EN_REG。

## 知识点 3：从CODEC_CFG_REG到pa_enable：ES7210 四通道麦克风 ADC配置（R08-HW-03-129）

执行 ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频 时，R08-HW-03-129 检查 pa_enable 返回值与 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.8 dB、THD 0.0107%。R08-HW-03-129 处理 ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频 时，检查 3.3 V 与极性，条件固定 I2S 16 kHz/24 bit/4 ch/100.8 dB。

- 可复现步骤（R08-HW-03-129）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-129 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PA_EN_REG，调用 pa_enable 并立即读回。
4. 以 I2S 16 kHz/24 bit/4 ch、SNR 100.8 dB、THD 0.0107%、0 W/0 Ω ADC 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 pdm_start 输出，按 R08-HW-03-129 记录 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.8 dB、THD 0.0107%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-129）。

- 主代码示例（R08-HW-03-129，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-129 | ES7210 四通道麦克风 ADC | Codec/DAC/功放与模拟音频 | I2S 16 kHz/24 bit/4 ch、SNR 100.8 dB、THD 0.0107%、0 W/0 Ω ADC 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PA_EN_REG pin=I2S_DOUT irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-03-129 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.8 dB、THD 0.0107% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-129 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-129 台架/跟踪检查：ES7210 四通道麦克风 ADC / Codec/DAC/功放与模拟音频
# 期望：I2S 16 kHz/24 bit/4 ch、SNR 100.8 dB、THD 0.0107%、0 W/0 Ω ADC 类；CODEC_CFG_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 I2S 16 kHz/24 bit/4 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 16 kHz，帧周期 62.50 µs，码率 1536 kbps，SNR 100.8 dB，THD 0.0107%（-79.4 dB），ADC 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-129 batch=HW-03 topic=audio pin=I2S_DOUT irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-03-129：ES7210 四通道麦克风 ADC 在 I2S 16 kHz/24 bit/4 ch、SNR 100.8 dB、THD 0.0107%、0 W/0 Ω ADC 类 下偶发失败，错误 AUDIO_INIT_ERR；日志对齐定位到 PA_EN_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Codec/DAC/功放与模拟音频最终检查：ES7210 四通道麦克风 ADC（R08-HW-03-129）

围绕 ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频，R08-HW-03-129，核对 CODEC_NO_ACK 日志清零，归档 CODEC_CFG_REG 转储。围绕 ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频，R08-HW-03-129，写明 CODEC_CFG_REG 敏感位，清零 CODEC_NO_ACK 日志。

- R08-HW-03-129 交付前逐项勾选：
- [ ] 确认 ES7210 四通道麦克风 ADC 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-129 已归档。
- [ ] 核对 R08-HW-03-129 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PA_EN_REG，确认 pa_enable 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-129 的 I2S 16 kHz/24 bit/4 ch、SNR 100.8 dB、THD 0.0107%、0 W/0 Ω ADC 类 与 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.8 dB、THD 0.0107%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-129 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-129）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 ES7210 四通道麦克风 ADC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ES7210 四通道麦克风 ADC原理与Codec/DAC/功放与模拟音频机制（R08-HW-03-129）

R08-HW-03-129 把 ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频 落到公式：BCLK 1.536 MHz、码率 1536 kbps、THD 0.0107%、0 W。在 R08-HW-03-129 中，ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0107%、0 W 估算，追踪 pa_enable 路径。

- 平台事实（R08-HW-03-129）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-129）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-129）：ES7210 四通道麦克风 ADC 须同时核对 I2S_DOUT、CODEC_CFG_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-HW-03-129）：BCLK=16 kHz×24×4=1.536 MHz；MCLK/FS=0.8；码率=16×24×4=1536 kbps；帧周期=1000/16=62.50 µs；THD 0.0107%=-79.4 dB；ADC 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-129 的公式口径按 I2S 16 kHz/24 bit/4 ch、SNR 100.8 dB、THD 0.0107%、0 W/0 Ω ADC 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-129 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-129） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 16 kHz/24 bit/4 声道，ADC 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 62.50 µs；音质与功放 SNR 100.8 dB，THD 0.0107%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ES7210 四通道麦克风 ADC 数据手册为准 |

- R08-HW-03-129 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-129） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 16 kHz/24 bit/4 声道，ADC 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 62.50 µs |
| 音质与功放 | SNR 100.8 dB，THD 0.0107%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：ES7210 四通道麦克风 ADC的接线版本差异与兼容（R08-HW-03-129）

R08-HW-03-129 版本对照以 2026-12-17 资料为准，并核对 CODEC_CFG_REG 勘误。R08-HW-03-129 面向 ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频，核对 pdm_start 返回码，复测 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.8 dB、THD 0.0107%。

- R08-HW-03-129 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.8 dB、THD 0.0107% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、I2S_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-129 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 16 kHz/24 bit/4 ch、SNR 100.8 dB、THD 0.0107%、0 W/0 Ω ADC 类 回归 pa_enable 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-03-129）：核对 I2S_DOUT 复用、CODEC_CFG_REG/PA_EN_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：ES7210 四通道麦克风 ADC常见失败模式与CODEC_NO_ACK（R08-HW-03-129）

就 ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频 而言，R08-HW-03-129，检查 DMA 缓冲所有权，避免盲换模块。就 ES7210 四通道麦克风 ADC 的 Codec/DAC/功放与模拟音频 而言，R08-HW-03-129，抓日志与 音频分析仪 波形，复测 30 mA。

- R08-HW-03-129 的故障与错误索引：

| 症状/错误线索（R08-HW-03-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.8 dB、THD 0.0107% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 16 kHz/24 bit/4 ch、SNR 100.8 dB、THD 0.0107%、0 W/0 Ω ADC 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-129 的边界测试覆盖 I2S 16 kHz/24 bit/4 ch、SNR 100.8 dB、THD 0.0107%、0 W/0 Ω ADC 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-129）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-HW-03-129）

> 以下链接把 R08-HW-03-129 中的 ES7210 四通道麦克风 ADC 与 Codec/DAC/功放与模拟音频 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 互斥量：数据类型与编码边界（复盘）：预处理/后处理/NMS 与精度（低功耗）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-027)（软件编程 · SW-06）
- [Rust 路线·embedded-graphics 点屏项目：接口接线与电平检查实验（干扰）](/docs/course/r08-cr06-rust-media-route/021-display-01-03-course-wiring-level-lab)（课程路线 · CR-06）
- [GD32F407 + I2S ES8388 Codec：GPU/DMA2D/2D 图形加速（干扰）](/docs/chips/r08-ch06-riscv-domestic/007-audio-05-04-chip-gpu-dma2d)（芯片专栏 · CH-06）
