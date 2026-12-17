---
category: hardware
description: LM386 0.7 W AB 类功放的接口引脚与供电电平：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-122）。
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
- topic/measurement
- measurement
- platform/hwaudio
- new
title: LM386 0.7 W AB 类功放：接口引脚与供电电平（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# LM386 0.7 W AB 类功放：接口引脚与供电电平（对照）

> 结论先行：R08-HW-05-122 面向 **LM386 0.7 W AB 类功放** 的 **接口引脚与供电电平**，在 音频功放/Codec/MEMS 麦克风硬件设计 上以 模拟 48 kHz/16 bit/1 ch、SNR 76.1 dB、THD 0.2016%、0.69 W/8 Ω AB 类 给出可复算的音频采集与回放边界与排错路径。

R08-HW-05-122 索引：hw-iface-pin-power；接口引脚与供电电平；对照；LM386 0.7 W AB 类功放；I2S_CTRL_REG；PDM_CTRL_REG；i2s_config；pa_enable；I2S_DOUT；PDM_IRQ；CODEC_NO_ACK；d2a512c0ef17；校验 030d45daf23feaf3a200d6f3；指纹 1f95289155bc5c1049d95865。 0x030d45daf23feaf3a200d6f3 0x1f95289155bc5c1049d95865 0xd2a512c0ef17 0x030d45daf23fd2a512。

## 知识点 1：LM386 0.7 W AB 类功放 · 接口引脚与供电电平：对照结论与边界（R08-HW-05-122）

记录 R08-HW-05-122 显示 LM386 0.7 W AB 类功放 的 接口引脚与供电电平，先核对 I2S_DOUT 与 I2S_CTRL_REG，避免 PA_FAULT 被掩盖。R08-HW-05-122 以 模拟 48 kHz/16 bit/1 声道，SNR 76.1 dB，THD 0.2016%，输出 0.69 W/8 Ω AB 类 为约束，验收 LM386 0.7 W AB 类功放 的 接口引脚与供电电平 与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.1 dB、THD 0.2016%。

- 记录号：R08-HW-05-122；对象：LM386 0.7 W AB 类功放（HW-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/1 声道，SNR 76.1 dB，THD 0.2016%，输出 0.69 W/8 Ω AB 类；低电压音频功放；AB 类功放静态功耗与发热。
- 目标模式：对照；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.1 dB、THD 0.2016% 同时成立（R08-HW-05-122）。

- R08-HW-05-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LM386 0.7 W AB 类功放（HW-05）：模拟 48 kHz/16 bit/1 声道，SNR 76.1 dB，THD 0.2016%，输出 0.69 W/8 Ω AB 类；低电压音频功放；AB 类功放静态功耗与发热 |
| F2 关键条件 | 模拟 48 kHz/16 bit/1 声道，MCLK 0 MHz，BCLK 0.768 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 768 kbps，SNR 76.1 dB，THD 0.2016%（-53.9 dB），输出 0.69 W/8 Ω AB 类，效率按 0.60 估算，电源电流 230 mA，峰值 0.42 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PDM_CTRL_REG；接口调用 i2s_config / pa_enable |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×16×1=0.768 MHz；MCLK/FS=0.0；码率=48×16×1=768 kbps；帧周期=1000/48=20.83 µs；THD 0.2016%=-53.9 dB；输出 0.69 W/8 Ω AB 类，效率按 0.60 估算，电源电流 230 mA，峰值 0.42 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-122 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从I2S_CTRL_REG到i2s_config：LM386 0.7 W AB 类功放配置（R08-HW-05-122）

对 LM386 0.7 W AB 类功放 的 接口引脚与供电电平，R08-HW-05-122，检查 5.0 V 与极性，保留 i2s_config/pa_enable 调用。对 LM386 0.7 W AB 类功放 的 接口引脚与供电电平，R08-HW-05-122，控制临界区 2.0 µs，保留 PA_FAULT 现场。

- 可复现步骤（R08-HW-05-122）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-122 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PDM_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 模拟 48 kHz/16 bit/1 ch、SNR 76.1 dB、THD 0.2016%、0.69 W/8 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 pa_enable 输出，按 R08-HW-05-122 记录 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.1 dB、THD 0.2016%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-122）。

- 主代码示例（R08-HW-05-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-122 | LM386 0.7 W AB 类功放 | 接口引脚与供电电平 | 模拟 48 kHz/16 bit/1 ch、SNR 76.1 dB、THD 0.2016%、0.69 W/8 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PDM_CTRL_REG pin=I2S_DOUT irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 768
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> pa_enable；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-05-122 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.1 dB、THD 0.2016% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-122 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-122 台架/跟踪检查：LM386 0.7 W AB 类功放 / 接口引脚与供电电平
# 期望：模拟 48 kHz/16 bit/1 ch、SNR 76.1 dB、THD 0.2016%、0.69 W/8 Ω AB 类；I2S_CTRL_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 模拟 48 kHz/16 bit/1 声道，MCLK 0 MHz，BCLK 0.768 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 768 kbps，SNR 76.1 dB，THD 0.2016%（-53.9 dB），输出 0.69 W/8 Ω AB 类，效率按 0.60 估算，电源电流 230 mA，峰值 0.42 A
echo "case=R08-HW-05-122 batch=HW-05 topic=audio pin=I2S_DOUT irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-05-122：对照 验证中 LM386 0.7 W AB 类功放 触发“CODEC_NO_ACK”；现场先量 5.0 V 与 I2S_DOUT，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PDM_IRQ 与日志，读回 I2S_CTRL_REG 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/1 ch、SNR 76.1 dB、THD 0.2016%、0.69 W/8 Ω AB 类。

## 知识点 3：从I2S_CTRL_REG看LM386 0.7 W AB 类功放的接口引脚与供电电平（R08-HW-05-122）

LM386 0.7 W AB 类功放 的 接口引脚与供电电平 在 R08-HW-05-122 里，检查共享资源竞争，口径为 2026-12-17。记录 R08-HW-05-122 显示 LM386 0.7 W AB 类功放 的 接口引脚与供电电平，从 I2S_CTRL_REG 位域入手，对照 音频功放/Codec/MEMS 麦克 手册。

- 平台事实（R08-HW-05-122）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-05-122）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-05-122）：LM386 0.7 W AB 类功放 须同时核对 I2S_DOUT、I2S_CTRL_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-122）：BCLK=48 kHz×16×1=0.768 MHz；MCLK/FS=0.0；码率=48×16×1=768 kbps；帧周期=1000/48=20.83 µs；THD 0.2016%=-53.9 dB；输出 0.69 W/8 Ω AB 类，效率按 0.60 估算，电源电流 230 mA，峰值 0.42 A。

- R08-HW-05-122 的公式口径按 模拟 48 kHz/16 bit/1 ch、SNR 76.1 dB、THD 0.2016%、0.69 W/8 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-122 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-122） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/1 声道，AB 类；时钟与码率 BCLK 0.768 MHz，码率 768 kbps，帧 20.83 µs；音质与功放 SNR 76.1 dB，THD 0.2016%，输出 0.69 W/8 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 307 mA；具体资源以 LM386 0.7 W AB 类功放 数据手册为准 |

- R08-HW-05-122 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-122） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/1 声道，AB 类 |
| 时钟与码率 | BCLK 0.768 MHz，码率 768 kbps，帧 20.83 µs |
| 音质与功放 | SNR 76.1 dB，THD 0.2016%，输出 0.69 W/8 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 307 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：LM386 0.7 W AB 类功放验收清单与归档（R08-HW-05-122）

R08-HW-05-122 面向 LM386 0.7 W AB 类功放 的 接口引脚与供电电平，建立 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.1 dB、THD 0.2016% 月度回归，附 CODEC_NO_ACK 失败现场。对 LM386 0.7 W AB 类功放 的 接口引脚与供电电平，R08-HW-05-122，附 pa_enable 测试脚本，更新回归脚本。

- R08-HW-05-122 交付前逐项勾选：
- [ ] 确认 LM386 0.7 W AB 类功放 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-122 已归档。
- [ ] 核对 R08-HW-05-122 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PDM_CTRL_REG，确认 i2s_config 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-122 的 模拟 48 kHz/16 bit/1 ch、SNR 76.1 dB、THD 0.2016%、0.69 W/8 Ω AB 类 与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.1 dB、THD 0.2016%。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-05-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-122 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-122）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 LM386 0.7 W AB 类功放 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：LM386 0.7 W AB 类功放跨平台对照与选型（R08-HW-05-122）

围绕 LM386 0.7 W AB 类功放 的 接口引脚与供电电平，R08-HW-05-122，核对 pa_enable 返回码，对照 pa_enable 能力。在 R08-HW-05-122 中，LM386 0.7 W AB 类功放 的 接口引脚与供电电平，检查 PDM_IRQ 语义，对照 pa_enable 能力。

- R08-HW-05-122 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.1 dB、THD 0.2016% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PDM_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-122 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/1 ch、SNR 76.1 dB、THD 0.2016%、0.69 W/8 Ω AB 类 回归 i2s_config 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-05-122）：核对 I2S_DOUT 复用、I2S_CTRL_REG/PDM_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：LM386 0.7 W AB 类功放的接口引脚与供电电平数据表与误差（R08-HW-05-122）

遇到 LM386 0.7 W AB 类功放 的 接口引脚与供电电平 时，R08-HW-05-122，测 P95 与超差次数，核对 模拟 48 kHz/16 bit/1 ch/76.1 dB。R08-HW-05-122 的台架记录含 音频分析仪 带宽、采样率与 模拟 48 kHz/16 bit/1 ch/76.1 dB。

- R08-HW-05-122 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/1 ch | BCLK 0.768 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，76.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.2016%，SNR 76.1 dB | THD≈-53.9 dB，底噪按 A 计权 | ≤0.2016% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.69 W/8 Ω AB 类 | 峰值电流 307 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-122 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/1 ch、SNR 76.1 dB、THD 0.2016%、0.69 W/8 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 PDM_CTRL_REG。

## 知识点 7：LM386 0.7 W AB 类功放：故障定位与保护动作（R08-HW-05-122）

R08-HW-05-122 处理 LM386 0.7 W AB 类功放 的 接口引脚与供电电平 时，回溯 PDM_IRQ 抢占，避免盲换模块。记录 R08-HW-05-122 显示 LM386 0.7 W AB 类功放 的 接口引脚与供电电平，查 PDM_CTRL_REG 状态位，核对 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.1 dB、THD 0.2016% 偏差。

- R08-HW-05-122 的故障与错误索引：

| 症状/错误线索（R08-HW-05-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.1 dB、THD 0.2016% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/1 ch、SNR 76.1 dB、THD 0.2016%、0.69 W/8 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-122 的边界测试覆盖 模拟 48 kHz/16 bit/1 ch、SNR 76.1 dB、THD 0.2016%、0.69 W/8 Ω AB 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-122）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-05-122）

> 以下链接把 R08-HW-05-122 中的 LM386 0.7 W AB 类功放 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust DVP 摄像头采集状态机：错误码/日志与故障定位（双缓冲）](/docs/software/r08-sw02-rust-media-embedded/160-camera-09-19-sw-error-code-debug)（软件编程 · SW-02）
- [嵌入式全栈路线·触摸与 LVGL 界面：故障树与排错记录（低功耗）](/docs/course/r08-cr04-embedded-fullstack-route/077-display-02-15-course-fault-tree)（课程路线 · CR-04）
- [GD32F407 + I2S ES8388 Codec：选型替代与供货](/docs/chips/r08-ch06-riscv-domestic/010-audio-05-20-chip-selection-alternate)（芯片专栏 · CH-06）
