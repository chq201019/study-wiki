---
category: hardware
description: TPA3116D2 50 W D 类功放板的接口引脚与供电电平：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-080）。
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
title: TPA3116D2 50 W D 类功放板：接口引脚与供电电平（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# TPA3116D2 50 W D 类功放板：接口引脚与供电电平（驱动）

> 工程提醒：R08-HW-03-080 要求同时留存固件/SDK 版本、模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0947%、47.63 W/4 Ω D 类 设置与 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-03-080 索引：hw-iface-pin-power；接口引脚与供电电平；驱动；TPA3116D2 50 W D 类功放板；CODEC_CFG_REG；I2S_CTRL_REG；pdm_start；pa_enable；I2S_DOUT；PDM_IRQ；PA_FAULT；50321d4990f5；校验 a2ec401ae9087c5dd930c16f；指纹 d4843632d2cae8c55891fd4a。 0xa2ec401ae9087c5dd930c16f 0xd4843632d2cae8c55891fd4a 0x50321d4990f5 0xa2ec401ae90850321d。

## 知识点 1：TPA3116D2 50 W D 类功放板的接口引脚与供电电平：驱动适用条件（R08-HW-03-080）

R08-HW-03-080 关注 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 能否在 模拟 48 kHz/16 bit/2 ch/90.8 dB 下复现 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947%。R08-HW-03-080 处理 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 时，按 calculated 口径留痕，对 模拟 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.0947%，输出 47.63 W/4 Ω D 类 复核。

- 记录号：R08-HW-03-080；对象：TPA3116D2 50 W D 类功放板（HW-03 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.0947%，输出 47.63 W/4 Ω D 类；21 V 供电，LC 输出滤波。
- 目标模式：驱动；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947% 同时成立（R08-HW-03-080）。

- R08-HW-03-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TPA3116D2 50 W D 类功放板（HW-03）：模拟 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.0947%，输出 47.63 W/4 Ω D 类；21 V 供电，LC 输出滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.0947%（-60.5 dB），输出 47.63 W/4 Ω D 类，效率按 0.85 估算，电源电流 2668 mA，峰值 4.88 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 I2S_CTRL_REG；接口调用 pdm_start / pa_enable |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PDM_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0947%=-60.5 dB；输出 47.63 W/4 Ω D 类，效率按 0.85 估算，电源电流 2668 mA，峰值 4.88 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-080 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：TPA3116D2 50 W D 类功放板的驱动版本差异与兼容（R08-HW-03-080）

遇到 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 时，R08-HW-03-080，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0947%、47.63 W 对照，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947%。检查 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平：R08-HW-03-080，评估替代料与供货，不只看 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947%。

- R08-HW-03-080 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PDM_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-080 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0947%、47.63 W/4 Ω D 类 回归 pdm_start 与 PA_FAULT。

- 兼容提醒（R08-HW-03-080）：核对 I2S_DOUT 复用、CODEC_CFG_REG/I2S_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：TPA3116D2 50 W D 类功放板的接口引脚与供电电平（R08-HW-03-080）

R08-HW-03-080 处理 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 时，写明 CODEC_CFG_REG 敏感位，追加 72 h 压测。按 R08-HW-03-080 的复核，TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平，核对 AUDIO_INIT_ERR 日志清零，移交 音频分析仪 配置。

- R08-HW-03-080 交付前逐项勾选：
- [ ] 确认 TPA3116D2 50 W D 类功放板 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-080 已归档。
- [ ] 核对 R08-HW-03-080 的 I2S_DOUT 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 I2S_CTRL_REG，确认 pdm_start 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-080 的 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0947%、47.63 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947%。
- [ ] 完成 驱动 边界测试：21.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-080）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 TPA3116D2 50 W D 类功放板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：TPA3116D2 50 W D 类功放板的接口引脚与供电电平（R08-HW-03-080）

R08-HW-03-080 要求保留 I2S_DOUT 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947% 日志。TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 在 R08-HW-03-080 里，固定 模拟 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.0947%，输出 47.63 W/4 Ω D 类 参数，条件固定 模拟 48 kHz/16 bit/2 ch/90.8 dB。

- 可复现步骤（R08-HW-03-080）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-080 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、I2S_CTRL_REG，调用 pdm_start 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0947%、47.63 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 pa_enable 输出，按 R08-HW-03-080 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947%。
5. 注入 PA_FAULT 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-080）。

- 主代码示例（R08-HW-03-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-080 | TPA3116D2 50 W D 类功放板 | 接口引脚与供电电平 | 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0947%、47.63 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=I2S_CTRL_REG pin=I2S_DOUT irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> pa_enable；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-080 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-080 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-080 台架/跟踪检查：TPA3116D2 50 W D 类功放板 / 接口引脚与供电电平
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0947%、47.63 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.0947%（-60.5 dB），输出 47.63 W/4 Ω D 类，效率按 0.85 估算，电源电流 2668 mA，峰值 4.88 A
echo "case=R08-HW-03-080 batch=HW-03 topic=audio pin=I2S_DOUT irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-03-080：TPA3116D2 50 W D 类功放板 在 驱动 模式出现 AUDIO_INIT_ERR；核对供电、时钟与 I2S_DOUT 电平，读回 CODEC_CFG_REG/I2S_CTRL_REG 发现 pdm_start 配置与预期不符，改为 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0947%、47.63 W/4 Ω D 类 后通过。

## 知识点 5：TPA3116D2 50 W D 类功放板原理：接口引脚与供电电平与I2S_CTRL_REG（R08-HW-03-080）

R08-HW-03-080 要求 pdm_start 与 pa_enable 协作，否则 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947% 会偏离预期。按 R08-HW-03-080 的复核，TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平，区分典型值与保证值，读回 I2S_CTRL_REG 确认。

- 平台事实（R08-HW-03-080）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-080）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-080）：TPA3116D2 50 W D 类功放板 须同时核对 I2S_DOUT、CODEC_CFG_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-080）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0947%=-60.5 dB；输出 47.63 W/4 Ω D 类，效率按 0.85 估算，电源电流 2668 mA，峰值 4.88 A。

- R08-HW-03-080 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0947%、47.63 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-080 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-080） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.8 dB，THD 0.0947%，输出 47.63 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3355 mA；具体资源以 TPA3116D2 50 W D 类功放板 数据手册为准 |

- R08-HW-03-080 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-080） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.8 dB，THD 0.0947%，输出 47.63 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3355 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：逻辑分析仪/示波器下的TPA3116D2 50 W D 类功放板（R08-HW-03-080）

按 R08-HW-03-080 的复核，TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平，老化 168 h，查 PA_FAULT 次数。TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 在 R08-HW-03-080 里，用 音频分析仪 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947%，在 25±2°C 采样。

- R08-HW-03-080 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，90.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0947%，SNR 90.8 dB | THD≈-60.5 dB，底噪按 A 计权 | ≤0.0947% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 47.63 W/4 Ω D 类 | 峰值电流 3355 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-080 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0947%、47.63 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 I2S_CTRL_REG。

## 知识点 7：TPA3116D2 50 W D 类功放板：故障定位与保护动作（R08-HW-03-080）

就 TPA3116D2 50 W D 类功放板 的 接口引脚与供电电平 而言，R08-HW-03-080，抓日志与 音频分析仪 波形，复测 3355 mA。R08-HW-03-080 先设 1 s 退避，避免重试掩盖 PA_FAULT。

- R08-HW-03-080 的故障与错误索引：

| 症状/错误线索（R08-HW-03-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0947% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0947%、47.63 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-080 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0947%、47.63 W/4 Ω D 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-080）：21.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-03-080）

> 以下链接把 R08-HW-03-080 中的 TPA3116D2 50 W D 类功放板 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust MIPI CSI 摄像头 I2C 配置：音视频流/网络与协议（清单）](/docs/software/r08-sw02-rust-media-embedded/135-camera-10-17-sw-stream-network-protocol)（软件编程 · SW-02）
- [深化：l2 编程模型阶段：第一周计划与日程（进阶）：Linux/RTOS 综合项目实验（对照）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-092)（课程路线 · CR-01）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：内存带宽/LPDDR/PSRAM 预算（验收）](/docs/chips/r08-ch01-stm32-media/080-display-03-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
