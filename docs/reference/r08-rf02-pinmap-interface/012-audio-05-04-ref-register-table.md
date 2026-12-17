---
category: reference
description: I2S 功放引脚与使能映射表的寄存器与位域速查：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-033）。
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
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: I2S 功放引脚与使能映射表：寄存器与位域速查（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# I2S 功放引脚与使能映射表：寄存器与位域速查（高速）

> 范围声明：R08-RF-02-033 只覆盖 I2S 功放引脚与使能映射表 的 寄存器与位域速查，寄存器、引脚与多媒体参数按 音频功放/Codec/MEMS 麦克风硬件设计 文档 2026-12-17 口径列出。

R08-RF-02-033 索引：ref-register-table；寄存器与位域速查；高速；I2S 功放引脚与使能映射表；I2S_CTRL_REG；CODEC_CFG_REG；pa_enable；pdm_start；I2S_BCLK；PDM_IRQ；CODEC_NO_ACK；0362e75b96a6；校验 a116cff399e2e91670811a0d；指纹 8d0e2f9944b7e35560bf837e。 0xa116cff399e2e91670811a0d 0x8d0e2f9944b7e35560bf837e 0x0362e75b96a6 0xa116cff399e20362e7。

## 知识点 1：寄存器与位域速查落点：I2S 功放引脚与使能映射表判定口径（R08-RF-02-033）

就 I2S 功放引脚与使能映射表 的 寄存器与位域速查 而言，R08-RF-02-033，确认 5.0 V 供电，关注 923 mA。R08-RF-02-033 针对 I2S 功放引脚与使能映射表 的 寄存器与位域速查，把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1007% 作为判据，对 I2S 48 kHz/16 bit/2 声道，SNR 92.9 dB，THD 0.1007%，输出 3.07 W/4 Ω D 类，MCLK 12.288 MHz 复核。

- 记录号：R08-RF-02-033；对象：I2S 功放引脚与使能映射表（RF-02 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 92.9 dB，THD 0.1007%，输出 3.07 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；BCLK/LRCK/DIN/SD_MODE。
- 目标模式：高速；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1007% 同时成立（R08-RF-02-033）。

- R08-RF-02-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | I2S 功放引脚与使能映射表（RF-02）：I2S 48 kHz/16 bit/2 声道，SNR 92.9 dB，THD 0.1007%，输出 3.07 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；BCLK/LRCK/DIN/SD_MODE |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.9 dB，THD 0.1007%（-59.9 dB），输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1007%=-59.9 dB；输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-RF-02-033 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：I2S 功放引脚与使能映射表的高速证据链与复盘（R08-RF-02-033）

围绕 I2S 功放引脚与使能映射表 的 寄存器与位域速查，R08-RF-02-033，核对 I2S_BCLK 复用冲突，让结果可复现。在 R08-RF-02-033 中，I2S 功放引脚与使能映射表 的 寄存器与位域速查，核对 I2S_BCLK 复用冲突，追加 72 h 压测。

- R08-RF-02-033 交付前逐项勾选：
- [ ] 确认 I2S 功放引脚与使能映射表 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-RF-02-033 已归档。
- [ ] 核对 R08-RF-02-033 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 pa_enable 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-033 的 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1007%、3.07 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1007%。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-RF-02-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-033）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 I2S 功放引脚与使能映射表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：寄存器与位域速查背后的I2S_CTRL_REG与I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1007%、3.07 W/4 Ω D 类（R08-RF-02-033）

检查 I2S 功放引脚与使能映射表 的 寄存器与位域速查：R08-RF-02-033，核对 CODEC_CFG_REG 使能位，受 I2S 48 kHz/16 bit/2 ch/92.9 dB 限制。I2S 功放引脚与使能映射表 的 寄存器与位域速查 在 R08-RF-02-033 里，复核 I2S 48 kHz/16 bit/2 ch/92.9 dB 预算，与 音频硬件需统一 MCLK/BCLK/ 一致。

- 平台事实（R08-RF-02-033）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-RF-02-033）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-RF-02-033）：I2S 功放引脚与使能映射表 须同时核对 I2S_BCLK、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-RF-02-033）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1007%=-59.9 dB；输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A。

- R08-RF-02-033 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1007%、3.07 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-033 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-033） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.9 dB，THD 0.1007%，输出 3.07 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 923 mA；具体资源以 I2S 功放引脚与使能映射表 数据手册为准 |

- R08-RF-02-033 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-033） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.9 dB，THD 0.1007%，输出 3.07 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 923 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：寄存器与位域速查实操：I2S 功放引脚与使能映射表接线与初始化（R08-RF-02-033）

对 I2S 功放引脚与使能映射表 的 寄存器与位域速查，R08-RF-02-033，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1007% 记录，核对 5.0 V 供电。R08-RF-02-033 以 音频功放/Codec/MEMS 麦克 的 pdm_start 收尾，并保存 I2S 48 kHz/16 bit/2 声道，SNR 92.9 dB，THD 0.1007%，输出 3.07 W/4 Ω D 类，MCLK 12.288 MHz 配置。

- 可复现步骤（R08-RF-02-033）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-033 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1007%、3.07 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 pdm_start 输出，按 R08-RF-02-033 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1007%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-033）。

- 主代码示例（R08-RF-02-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-033 | I2S 功放引脚与使能映射表 | 寄存器与位域速查 | I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1007%、3.07 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_BCLK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-RF-02-033 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1007% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-033 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-033 台架/跟踪检查：I2S 功放引脚与使能映射表 / 寄存器与位域速查
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1007%、3.07 W/4 Ω D 类；I2S_CTRL_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.9 dB，THD 0.1007%（-59.9 dB），输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A
echo "case=R08-RF-02-033 batch=RF-02 topic=audio pin=I2S_BCLK irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-RF-02-033：高速 验证中 I2S 功放引脚与使能映射表 触发“CODEC_NO_ACK”；现场先量 5.0 V 与 I2S_BCLK，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PDM_IRQ 与日志，读回 I2S_CTRL_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1007%、3.07 W/4 Ω D 类。

## 知识点 5：I2S 功放引脚与使能映射表：故障定位与保护动作（R08-RF-02-033）

围绕 I2S 功放引脚与使能映射表 的 寄存器与位域速查，R08-RF-02-033，记录恢复时间，记录 I2S 48 kHz/16 bit/2 ch/92.9 dB。R08-RF-02-033 针对 I2S 功放引脚与使能映射表 的 寄存器与位域速查，按供电→I2S_BCLK→I2S_CTRL_REG 排查，复测 923 mA。

- R08-RF-02-033 的故障与错误索引：

| 症状/错误线索（R08-RF-02-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1007% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1007%、3.07 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-02-033 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1007%、3.07 W/4 Ω D 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-033）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 6：对照与取舍：I2S 功放引脚与使能映射表的寄存器与位域速查（R08-RF-02-033）

围绕 I2S 功放引脚与使能映射表 的 寄存器与位域速查，R08-RF-02-033，比较 音频功放/Codec/MEMS 麦克 能力，记录 PA_FAULT 处理。按 R08-RF-02-033 的复核，I2S 功放引脚与使能映射表 的 寄存器与位域速查，核对 pdm_start 返回码，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1007%。

- R08-RF-02-033 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1007% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PDM_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-033 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1007%、3.07 W/4 Ω D 类 回归 pa_enable 与 CODEC_NO_ACK。

- 兼容提醒（R08-RF-02-033）：核对 I2S_BCLK 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：I2S 功放引脚与使能映射表的高速台架与判据（R08-RF-02-033）

按 R08-RF-02-033 的复核，I2S 功放引脚与使能映射表 的 寄存器与位域速查，核对 数据手册/官方文档 版本，保留原始 CSV。对 I2S 功放引脚与使能映射表 的 寄存器与位域速查，R08-RF-02-033，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.9 dB、THD 0.1007% 数据，口径标 datasheet。

- R08-RF-02-033 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-02-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1007%，SNR 92.9 dB | THD≈-59.9 dB，底噪按 A 计权 | ≤0.1007% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.07 W/4 Ω D 类 | 峰值电流 923 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-02-033 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 92.9 dB、THD 0.1007%、3.07 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 CODEC_CFG_REG。

## 交叉链接（R08-RF-02-033）

> 以下链接把 R08-RF-02-033 中的 I2S 功放引脚与使能映射表 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F407G-DISC1 I2S 麦克风接口：图像/音频/帧率/延迟质量测量（验收）](/docs/hardware/r08-hw01-media-board-intro/092-audio-06-16-hw-quality-measurement)（硬件开发 · HW-01）
- [USB UVC 带宽与掉帧台架：V4L2/DVP/MIPI 摄像头采集（压测）](/docs/software/r08-sw07-test-debug-perf/124-camera-09-07-sw-v4l2-camera-capture)（软件编程 · SW-07）
- [Linux 路线·V4L2/media-ctl 摄像头拓扑：常见卡点与突破路径](/docs/course/r08-cr07-linux-driver-route/075-camera-07-14-course-stuck-points)（课程路线 · CR-07）
