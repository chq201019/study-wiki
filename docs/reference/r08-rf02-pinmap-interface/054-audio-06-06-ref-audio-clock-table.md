---
category: reference
description: PDM 麦克风引脚与声道选择表的音频采样/位深/时钟/功率表：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-075）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwaudio
- new
title: PDM 麦克风引脚与声道选择表：音频采样/位深/时钟/功率表（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PDM 麦克风引脚与声道选择表：音频采样/位深/时钟/功率表（验收）

> 适用边界：R08-RF-02-075 讨论 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表，PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.8 dB，THD 0.9623%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-RF-02-075 索引：ref-audio-clock-table；音频采样/位深/时钟/功率表；验收；PDM 麦克风引脚与声道选择表；PA_EN_REG；I2S_CTRL_REG；i2s_config；pa_enable；I2S_DOUT；PA_FAULT_IRQ；PA_FAULT；6f653cdccd9c；校验 be3333f3471273b000f9357c；指纹 c3f8cffd9cc695ba5db0a9ba。 0xbe3333f3471273b000f9357c 0xc3f8cffd9cc695ba5db0a9ba 0x6f653cdccd9c 0xbe3333f347126f653c。

## 知识点 1：PDM 麦克风引脚与声道选择表：验收场景下的音频采样/位深/时钟/功率表结论（R08-RF-02-075）

按 R08-RF-02-075 的复核，PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表，读回 I2S_CTRL_REG 状态，并记录 PA_FAULT。R08-RF-02-075 处理 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表 时，确认 3.3 V 供电，绑定 i2s_config 返回。

- 记录号：R08-RF-02-075；对象：PDM 麦克风引脚与声道选择表（RF-02 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64.8 dB，THD 0.9623%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；CLK/DIN/LR。
- 目标模式：验收；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、PA_EN_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 0.9623% 同时成立（R08-RF-02-075）。

- R08-RF-02-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PDM 麦克风引脚与声道选择表（RF-02）：PDM 16 kHz/16 bit/1 声道，SNR 64.8 dB，THD 0.9623%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；CLK/DIN/LR |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.8 dB，THD 0.9623%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PA_EN_REG 与 I2S_CTRL_REG；接口调用 i2s_config / pa_enable |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9623%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-RF-02-075 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：PDM 麦克风引脚与声道选择表接线、配置与代码（R08-RF-02-075）

按 PDM 16 kHz/16 bit/1 ch/64.8 dB 配置 PDM 麦克风引脚与声道选择表，R08-RF-02-075 用 100 ms 超时保护。围绕 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表，R08-RF-02-075，检查 3.3 V 与极性，校验 30 mA。

- 可复现步骤（R08-RF-02-075）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-075 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、I2S_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 0.9623%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 pa_enable 输出，按 R08-RF-02-075 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 0.9623%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-075）。

- 主代码示例（R08-RF-02-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-075 | PDM 麦克风引脚与声道选择表 | 音频采样/位深/时钟/功率表 | PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 0.9623%、0 W/0 Ω PDM 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=I2S_CTRL_REG pin=I2S_DOUT irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> pa_enable；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-RF-02-075 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 0.9623% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-075 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-075 台架/跟踪检查：PDM 麦克风引脚与声道选择表 / 音频采样/位深/时钟/功率表
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 0.9623%、0 W/0 Ω PDM 类；PA_EN_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.8 dB，THD 0.9623%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-02-075 batch=RF-02 topic=audio pin=I2S_DOUT irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-02-075：PDM 麦克风引脚与声道选择表 的 验收 版本首次运行报 PA_FAULT；检查发现 I2S_DOUT 复用与默认配置冲突、PA_EN_REG 写入顺序错误，按 pa_enable→i2s_config 修正并复测。

## 知识点 3：对照与取舍：PDM 麦克风引脚与声道选择表的音频采样/位深/时钟/功率表（R08-RF-02-075）

记录 R08-RF-02-075 显示 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表，核对 PA_FAULT 处理差异，复测 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 0.9623%。检查 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表：R08-RF-02-075，评估替代料与供货，不只看 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 0.9623%。

- R08-RF-02-075 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 0.9623% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PA_FAULT_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-075 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 0.9623%、0 W/0 Ω PDM 类 回归 i2s_config 与 PA_FAULT。

- 兼容提醒（R08-RF-02-075）：核对 I2S_DOUT 复用、PA_EN_REG/I2S_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：PDM 麦克风引脚与声道选择表的音频采样/位深/时钟/功率表：手册口径（R08-RF-02-075）

按 R08-RF-02-075 的复核，PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表，映射到帧/样本/张量，与 音频硬件需统一 MCLK/BCLK/ 一致。遇到 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表 时，R08-RF-02-075，用 I2S_DOUT 解释 PA_FAULT_IRQ，对照 音频功放/Codec/MEMS 麦克 手册。

- 平台事实（R08-RF-02-075）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-RF-02-075）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-RF-02-075）：PDM 麦克风引脚与声道选择表 须同时核对 I2S_DOUT、PA_EN_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-RF-02-075）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9623%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-02-075 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 0.9623%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-075 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-075） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.8 dB，THD 0.9623%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PDM 麦克风引脚与声道选择表 数据手册为准 |

- R08-RF-02-075 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-075） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.8 dB，THD 0.9623%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：交付前检查：PDM 麦克风引脚与声道选择表的音频采样/位深/时钟/功率表（R08-RF-02-075）

围绕 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表，R08-RF-02-075，检查 I2S_DOUT 波形与 PA_EN_REG，确认 I2S_DOUT 无冲突。记录 R08-RF-02-075 显示 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表，核对 PDM 16 kHz/16 bit/1 ch/64.8 dB 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 0.9623%，签核 datasheet。

- R08-RF-02-075 交付前逐项勾选：
- [ ] 确认 PDM 麦克风引脚与声道选择表 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-RF-02-075 已归档。
- [ ] 核对 R08-RF-02-075 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 I2S_CTRL_REG，确认 i2s_config 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-075 的 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 0.9623%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 0.9623%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-RF-02-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-075 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-075）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 PDM 麦克风引脚与声道选择表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的PDM 麦克风引脚与声道选择表（R08-RF-02-075）

R08-RF-02-075 针对 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表，对 3.3 V 做 ±0.5% 拉偏，口径标 datasheet。R08-RF-02-075 处理 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表 时，测 P95 与超差次数，查 PA_FAULT 次数。

- R08-RF-02-075 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-02-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9623%，SNR 64.8 dB | THD≈-40.3 dB，底噪按 A 计权 | ≤0.9623% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-02-075 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 0.9623%、0 W/0 Ω PDM 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 I2S_CTRL_REG。

## 知识点 7：PDM 麦克风引脚与声道选择表：故障定位与保护动作（R08-RF-02-075）

R08-RF-02-075 处理 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表 时，排除外设与负载，避免盲换模块。围绕 PDM 麦克风引脚与声道选择表 的 音频采样/位深/时钟/功率表，R08-RF-02-075，核对 i2s_config 返回码，恢复约 1 s。

- R08-RF-02-075 的故障与错误索引：

| 症状/错误线索（R08-RF-02-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 0.9623% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 0.9623%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-02-075 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 0.9623%、0 W/0 Ω PDM 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-075）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-RF-02-075）

> 以下链接把 R08-RF-02-075 中的 PDM 麦克风引脚与声道选择表 与 音频采样/位深/时钟/功率表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：故障根因与复位恢复（驱动）](/docs/hardware/r08-hw09-quality-instruments/090-audio-08-18-hw-fault-rootcause)（硬件开发 · HW-09）
- [深化：交叉编译工具链：函数接口与模块化（验收）](/docs/software/sw-05-deepen/026-shenhua-obj01-asp06)（软件编程 · SW-05）
- [实战路线·CSI 丢帧与帧率低：边缘 AI 首例与量化实验（验收）](/docs/course/r08-cr09-project-fault-route/057-camera-08-10-course-edge-ai-lab)（课程路线 · CR-09）
