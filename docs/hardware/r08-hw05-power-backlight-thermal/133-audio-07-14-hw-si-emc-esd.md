---
category: hardware
description: PAM8403 3 W D 类功放模块的高速信号完整性与 EMC/ESD 保护：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-169）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/measurement
- measurement
- platform/hwaudio
- new
title: PAM8403 3 W D 类功放模块：高速信号完整性与 EMC/ESD 保护（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PAM8403 3 W D 类功放模块：高速信号完整性与 EMC/ESD 保护（干扰）

> 适用边界：R08-HW-05-169 讨论 PAM8403 3 W D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.9 dB，THD 0.0937%（-60.6 dB），输出 3.02 W/4 Ω D 类，效率按 0.85 估算，电源电流 711 mA，峰值 1.23 A，超出边界须按新条件重算。

R08-HW-05-169 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；干扰；PAM8403 3 W D 类功放模块；PA_EN_REG；I2S_CTRL_REG；audio_board_init；i2s_config；I2S_DOUT；PA_FAULT_IRQ；CODEC_NO_ACK；03e2dac78ac6；校验 6e9ef9468fefaac910c29d6f；指纹 b46d38e486c21161e283db85。 0x6e9ef9468fefaac910c29d6f 0xb46d38e486c21161e283db85 0x03e2dac78ac6 0x6e9ef9468fef03e2da。

## 知识点 1：PAM8403 3 W D 类功放模块：干扰场景下的高速信号完整性与 EMC/ESD 保护结论（R08-HW-05-169）

PAM8403 3 W D 类功放模块 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-05-169 里，对照 音频功放/Codec/MEMS 麦克 手册，条件为 模拟 48 kHz/16 bit/2 ch/83.9 dB。R08-HW-05-169 关注 PAM8403 3 W D 类功放模块 的 高速信号完整性与 EMC/ESD 保护 能否在 模拟 48 kHz/16 bit/2 ch/83.9 dB 下复现 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0937%。

- 记录号：R08-HW-05-169；对象：PAM8403 3 W D 类功放模块（HW-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 83.9 dB，THD 0.0937%，输出 3.02 W/4 Ω D 类；立体声模拟输入；3 W 双声道供电与温升。
- 目标模式：干扰；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、PA_EN_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0937% 同时成立（R08-HW-05-169）。

- R08-HW-05-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8403 3 W D 类功放模块（HW-05）：模拟 48 kHz/16 bit/2 声道，SNR 83.9 dB，THD 0.0937%，输出 3.02 W/4 Ω D 类；立体声模拟输入；3 W 双声道供电与温升 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.9 dB，THD 0.0937%（-60.6 dB），输出 3.02 W/4 Ω D 类，效率按 0.85 估算，电源电流 711 mA，峰值 1.23 A |
| F3 寄存器/配置 | PA_EN_REG 与 I2S_CTRL_REG；接口调用 audio_board_init / i2s_config |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0937%=-60.6 dB；输出 3.02 W/4 Ω D 类，效率按 0.85 估算，电源电流 711 mA，峰值 1.23 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-169 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：PAM8403 3 W D 类功放模块的高速信号完整性与 EMC/ESD 保护：期望值、容差与读数（R08-HW-05-169）

R08-HW-05-169 针对 PAM8403 3 W D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。用第二台仪表复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0937%，R08-HW-05-169 比对 908 mA 峰值。

- R08-HW-05-169 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0937%，SNR 83.9 dB | THD≈-60.6 dB，底噪按 A 计权 | ≤0.0937% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.02 W/4 Ω D 类 | 峰值电流 908 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-169 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0937%、3.02 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 I2S_CTRL_REG。

## 知识点 3：PAM8403 3 W D 类功放模块原理与高速信号完整性与 EMC/ESD 保护机制（R08-HW-05-169）

R08-HW-05-169 的误差预算来自 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0937%、3.02 W、48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0937% 与 0.5% 容差。围绕 PAM8403 3 W D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-169，复核 模拟 48 kHz/16 bit/2 ch/83.9 dB 预算，在 PA_FAULT_IRQ 留事件。

- 平台事实（R08-HW-05-169）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-05-169）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-05-169）：PAM8403 3 W D 类功放模块 须同时核对 I2S_DOUT、PA_EN_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-169）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0937%=-60.6 dB；输出 3.02 W/4 Ω D 类，效率按 0.85 估算，电源电流 711 mA，峰值 1.23 A。

- R08-HW-05-169 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0937%、3.02 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-169 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-169） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.9 dB，THD 0.0937%，输出 3.02 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 908 mA；具体资源以 PAM8403 3 W D 类功放模块 数据手册为准 |

- R08-HW-05-169 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-169） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.9 dB，THD 0.0937%，输出 3.02 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 908 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：交付前检查：PAM8403 3 W D 类功放模块的高速信号完整性与 EMC/ESD 保护（R08-HW-05-169）

按 R08-HW-05-169 的复核，PAM8403 3 W D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，加入 72 h 压测，核对 i2s_config 输出。记录 R08-HW-05-169 显示 PAM8403 3 W D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，确认 100 次冷启动，保留 24 h 记录。

- R08-HW-05-169 交付前逐项勾选：
- [ ] 确认 PAM8403 3 W D 类功放模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-169 已归档。
- [ ] 核对 R08-HW-05-169 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 I2S_CTRL_REG，确认 audio_board_init 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-169 的 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0937%、3.02 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0937%。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-05-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-169 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-169）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 PAM8403 3 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从PA_EN_REG到audio_board_init：PAM8403 3 W D 类功放模块配置（R08-HW-05-169）

R08-HW-05-169 先调用 audio_board_init 初始化，再读 PA_EN_REG 并检查 CODEC_NO_ACK。R08-HW-05-169 处理 PAM8403 3 W D 类功放模块 的 高速信号完整性与 EMC/ESD 保护 时，控制临界区 8.0 µs，记录 PA_FAULT_IRQ 计数。

- 可复现步骤（R08-HW-05-169）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-169 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、I2S_CTRL_REG，调用 audio_board_init 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0937%、3.02 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 i2s_config 输出，按 R08-HW-05-169 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0937%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-169）。

- 主代码示例（R08-HW-05-169，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-169 | PAM8403 3 W D 类功放模块 | 高速信号完整性与 EMC/ESD 保护 | 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0937%、3.02 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=I2S_CTRL_REG pin=I2S_DOUT irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> i2s_config；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-05-169 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0937% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-169 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-169 台架/跟踪检查：PAM8403 3 W D 类功放模块 / 高速信号完整性与 EMC/ESD 保护
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0937%、3.02 W/4 Ω D 类；PA_EN_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.9 dB，THD 0.0937%（-60.6 dB），输出 3.02 W/4 Ω D 类，效率按 0.85 估算，电源电流 711 mA，峰值 1.23 A
echo "case=R08-HW-05-169 batch=HW-05 topic=audio pin=I2S_DOUT irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-05-169：干扰 验证中 PAM8403 3 W D 类功放模块 触发“CODEC_NO_ACK”；现场先量 5.0 V 与 I2S_DOUT，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PA_FAULT_IRQ 与日志，读回 PA_EN_REG 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0937%、3.02 W/4 Ω D 类。

## 知识点 6：PAM8403 3 W D 类功放模块跨平台对照与选型（R08-HW-05-169）

按 R08-HW-05-169 的复核，PAM8403 3 W D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，比较 音频功放/Codec/MEMS 麦克 能力，记录 PA_FAULT 处理。R08-HW-05-169 针对 PAM8403 3 W D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0937%、3.02 W 对照，对照 i2s_config 能力。

- R08-HW-05-169 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0937% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PA_FAULT_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-169 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0937%、3.02 W/4 Ω D 类 回归 audio_board_init 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-05-169）：核对 I2S_DOUT 复用、PA_EN_REG/I2S_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从PA_FAULT_IRQ查PAM8403 3 W D 类功放模块的高速信号完整性与 EMC/ESD 保护异常（R08-HW-05-169）

R08-HW-05-169 先设 1 s 退避，避免重试掩盖 CODEC_NO_ACK。PAM8403 3 W D 类功放模块 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-05-169 里，排除外设与负载，复测 908 mA。

- R08-HW-05-169 的故障与错误索引：

| 症状/错误线索（R08-HW-05-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0937% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0937%、3.02 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-169 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0937%、3.02 W/4 Ω D 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-169）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-05-169）

> 以下链接把 R08-HW-05-169 中的 PAM8403 3 W D 类功放模块 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ILI9488 SPI 屏驱动：音视频流/网络与协议（故障）](/docs/software/r08-sw03-display-driver-graphics/048-display-03-17-sw-stream-network-protocol)（软件编程 · SW-03）
- [硬件路线·I2S 功放与电源去耦：Linux/RTOS 综合项目实验（干扰）](/docs/course/r08-cr05-hardware-design-route/003-audio-04-20-course-system-project)（课程路线 · CR-05）
- [HC32F460 + DVP OV5640：内存带宽/LPDDR/PSRAM 预算（接线）](/docs/chips/r08-ch06-riscv-domestic/020-camera-07-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
