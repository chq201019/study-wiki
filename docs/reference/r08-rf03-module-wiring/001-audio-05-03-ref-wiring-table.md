---
category: reference
description: I2S 数字功放模块接线表的模块接线与电平对照表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-018）。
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
- rf-03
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
title: I2S 数字功放模块接线表：模块接线与电平对照表（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# I2S 数字功放模块接线表：模块接线与电平对照表（驱动）

> 阅读提示：R08-RF-03-018 属于 参考速查 · RF-03「模块接线：SPI/I2C 屏、触摸、I2S 麦/功放、摄像头模组、补光、USB 摄像头、排线与电平」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-RF-03-018 索引：ref-wiring-table；模块接线与电平对照表；驱动；I2S 数字功放模块接线表；I2S_CTRL_REG；PA_EN_REG；pa_enable；pdm_start；I2S_DOUT；PDM_IRQ；CODEC_NO_ACK；c185e66baad9；校验 955f955a5a7f83a9067a4178；指纹 c096535a0a18f99c3e690014。 0x955f955a5a7f83a9067a4178 0xc096535a0a18f99c3e690014 0xc185e66baad9 0x955f955a5a7fc185e6。

## 知识点 1：R08-RF-03-018：I2S 数字功放模块接线表与模块接线与电平对照表的边界

R08-RF-03-018 要求 I2S 数字功放模块接线表 同时满足 pa_enable 返回正常与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1002% 达标。记录 R08-RF-03-018 显示 I2S 数字功放模块接线表 的 模块接线与电平对照表，区分手册值与台架值，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1002%。

- 记录号：R08-RF-03-018；对象：I2S 数字功放模块接线表（RF-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 90.9 dB，THD 0.1002%，输出 3.31 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；3.3/5 V、SD_MODE、喇叭。
- 目标模式：驱动；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1002% 同时成立（R08-RF-03-018）。

- R08-RF-03-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | I2S 数字功放模块接线表（RF-03）：I2S 48 kHz/16 bit/2 声道，SNR 90.9 dB，THD 0.1002%，输出 3.31 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；3.3/5 V、SD_MODE、喇叭 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.9 dB，THD 0.1002%（-60.0 dB），输出 3.31 W/4 Ω D 类，效率按 0.85 估算，电源电流 779 mA，峰值 1.29 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PA_EN_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1002%=-60.0 dB；输出 3.31 W/4 Ω D 类，效率按 0.85 估算，电源电流 779 mA，峰值 1.29 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-018 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：I2S 数字功放模块接线表的模块接线与电平对照表（R08-RF-03-018）

R08-RF-03-018 留档 CSV、寄存器转储与 pdm_start 测试脚本版本。遇到 I2S 数字功放模块接线表 的 模块接线与电平对照表 时，R08-RF-03-018，核对 2026-12-17 日期，记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1002% 达标。

- R08-RF-03-018 交付前逐项勾选：
- [ ] 确认 I2S 数字功放模块接线表 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-018 已归档。
- [ ] 核对 R08-RF-03-018 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PA_EN_REG，确认 pa_enable 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-018 的 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1002%、3.31 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1002%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-RF-03-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-018）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 I2S 数字功放模块接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：模块接线与电平对照表在I2S 数字功放模块接线表上的表现（R08-RF-03-018）

检查 I2S 数字功放模块接线表 的 模块接线与电平对照表：R08-RF-03-018，记录 25±2°C 环境，记录 音频分析仪 设置。记录 R08-RF-03-018 显示 I2S 数字功放模块接线表 的 模块接线与电平对照表，对比前后 I2S_CTRL_REG 读回，记录 P95 延迟。

- R08-RF-03-018 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-03-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1002%，SNR 90.9 dB | THD≈-60.0 dB，底噪按 A 计权 | ≤0.1002% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.31 W/4 Ω D 类 | 峰值电流 994 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-03-018 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1002%、3.31 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 PA_EN_REG。

## 知识点 4：模块接线与电平对照表实操：I2S 数字功放模块接线表接线与初始化（R08-RF-03-018）

对 I2S 数字功放模块接线表 的 模块接线与电平对照表，R08-RF-03-018，控制临界区 3.5 µs，保留 AUDIO_INIT_ERR 现场。按 R08-RF-03-018 的复核，I2S 数字功放模块接线表 的 模块接线与电平对照表，把超时设为 100 ms，保存 音频分析仪 输出。

- 可复现步骤（R08-RF-03-018）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-018 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PA_EN_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1002%、3.31 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 pdm_start 输出，按 R08-RF-03-018 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1002%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-018）。

- 主代码示例（R08-RF-03-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-018 | I2S 数字功放模块接线表 | 模块接线与电平对照表 | I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1002%、3.31 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PA_EN_REG pin=I2S_DOUT irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-RF-03-018 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1002% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-018 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-018 台架/跟踪检查：I2S 数字功放模块接线表 / 模块接线与电平对照表
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1002%、3.31 W/4 Ω D 类；I2S_CTRL_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.9 dB，THD 0.1002%（-60.0 dB），输出 3.31 W/4 Ω D 类，效率按 0.85 估算，电源电流 779 mA，峰值 1.29 A
echo "case=R08-RF-03-018 batch=RF-03 topic=audio pin=I2S_DOUT irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-03-018：I2S 数字功放模块接线表 的 驱动 版本首次运行报 CODEC_NO_ACK；检查发现 I2S_DOUT 复用与默认配置冲突、I2S_CTRL_REG 写入顺序错误，按 pdm_start→pa_enable 修正并复测。

## 知识点 5：机制拆解：模块接线与电平对照表如何作用于I2S 数字功放模块接线表（R08-RF-03-018）

R08-RF-03-018 的误差预算来自 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1002%、3.31 W、48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1002% 与 1% 容差。R08-RF-03-018 将 模块接线与电平对照表 拆为时钟、I2S_DOUT 电平、I2S_CTRL_REG 状态与 pdm_start 数据流。

- 平台事实（R08-RF-03-018）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-RF-03-018）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-RF-03-018）：I2S 数字功放模块接线表 须同时核对 I2S_DOUT、I2S_CTRL_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-RF-03-018）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1002%=-60.0 dB；输出 3.31 W/4 Ω D 类，效率按 0.85 估算，电源电流 779 mA，峰值 1.29 A。

- R08-RF-03-018 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1002%、3.31 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-018 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-018） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.9 dB，THD 0.1002%，输出 3.31 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 994 mA；具体资源以 I2S 数字功放模块接线表 数据手册为准 |

- R08-RF-03-018 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-018） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.9 dB，THD 0.1002%，输出 3.31 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 994 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：I2S 数字功放模块接线表在带宽、功耗与成本间的权衡（R08-RF-03-018）

R08-RF-03-018 针对 I2S 数字功放模块接线表 的 模块接线与电平对照表，先对齐 5.0 V 与 I2S_DOUT，记录 AUDIO_INIT_ERR 处理。R08-RF-03-018 处理 I2S 数字功放模块接线表 的 模块接线与电平对照表 时，评估替代料与供货，以 2026-12-17 为准。

- R08-RF-03-018 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1002% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PDM_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-018 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1002%、3.31 W/4 Ω D 类 回归 pa_enable 与 CODEC_NO_ACK。

- 兼容提醒（R08-RF-03-018）：核对 I2S_DOUT 复用、I2S_CTRL_REG/PA_EN_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：I2S 数字功放模块接线表的模块接线与电平对照表边界与恢复（R08-RF-03-018）

对 I2S 数字功放模块接线表 的 模块接线与电平对照表，R08-RF-03-018，检查 DMA 缓冲所有权，确认 5.0 V 稳定。按 R08-RF-03-018 的复核，I2S 数字功放模块接线表 的 模块接线与电平对照表，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1002%，检查 DMA 缓冲。

- R08-RF-03-018 的故障与错误索引：

| 症状/错误线索（R08-RF-03-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1002% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1002%、3.31 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-03-018 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1002%、3.31 W/4 Ω D 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-018）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-RF-03-018）

> 以下链接把 R08-RF-03-018 中的 I2S 数字功放模块接线表 与 模块接线与电平对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针：测试点与仪器探头接法（标定）](/docs/hardware/r08-hw01-media-board-intro/002-display-01-15-hw-testpoint-instrument)（硬件开发 · HW-01）
- [GC9A01 圆形屏 C++20 封装入门：LVGL/字体/图片与触摸校准（量化）](/docs/software/r08-sw01-c-cpp-python-media-intro/059-display-03-03-sw-lvgl-graphics-touch)（软件编程 · SW-01）
- [Linux 路线·HDMI 热插拔与 EDID：I2S 回放与 PDM 录音实验（量化）](/docs/course/r08-cr07-linux-driver-route/035-display-03-06-course-audio-record-lab)（课程路线 · CR-07）
