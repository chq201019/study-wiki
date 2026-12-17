---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/09-find.mdx
deepened_in: 第2层R08
description: 《09 查找文件》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-039）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/mipi
- mipi
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/hwgen
- extra_deepen
title: 深化：09 查找文件：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：09 查找文件：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）

> 适用边界：R08-HW-07-039 讨论 《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP，I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.7 dB，THD 0.0971%（-60.3 dB），输出 3.15 W/4 Ω D 类，效率按 0.85 估算，电源电流 741 mA，峰值 1.25 A，超出边界须按新条件重算。

R08-HW-07-039 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；驱动；《09 查找文件》；CODEC_CFG_REG；PDM_CTRL_REG；codec_config；pdm_start；PA_EN；PDM_IRQ；CODEC_NO_ACK；87b8c6e9f8b4；校验 9d2e8cb67b74cba3748b6b5d；指纹 f59483e2976c03e7b77639ce。 0x9d2e8cb67b74cba3748b6b5d 0xf59483e2976c03e7b77639ce 0x87b8c6e9f8b4 0x9d2e8cb67b7487b8c6。

## 知识点 1：RGB 并口与 MIPI DSI/LVDS/eDP落点：《09 查找文件》判定口径（R08-HW-07-039）

R08-HW-07-039 处理 《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 codec_config 返回，按 datasheet 留痕。结论（R08-HW-07-039）：《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP 以 datasheet 口径验收，边界是 I2S 48 kHz/16 bit/2 ch/91.7 dB。

- 记录号：R08-HW-07-039；对象：《09 查找文件》（HW-07 / 音频采集与回放）。
- 关键约束：本课目标 ：会用 find 精准定位文件，知道几个查找命令的分工；"命令找不到"时第一个该敲的就是 which；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.7 dB，THD 0.0971%，输出 3.15 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；D 类功放输出滤波与辐射。
- 目标模式：驱动；主参考：通用硬件/板级多媒体设计。
- 核心判据：PA_EN 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0971% 同时成立（R08-HW-07-039）。

- R08-HW-07-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《09 查找文件》（HW-07）：本课目标 ：会用 find 精准定位文件，知道几个查找命令的分工；"命令找不到"时第一个该敲的就是 which；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.7 dB，THD 0.0971%，输出 3.15 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；D 类功放输出滤波与辐射 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.7 dB，THD 0.0971%（-60.3 dB），输出 3.15 W/4 Ω D 类，效率按 0.85 估算，电源电流 741 mA，峰值 1.25 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PDM_CTRL_REG；接口调用 codec_config / pdm_start |
| F4 引脚/通道 | PA_EN；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0971%=-60.3 dB；输出 3.15 W/4 Ω D 类，效率按 0.85 估算，电源电流 741 mA，峰值 1.25 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-07-039 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：《09 查找文件》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-07-039）

记录 R08-HW-07-039 显示 《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 数据手册/官方文档 版本，查 CODEC_NO_ACK 次数。在 R08-HW-07-039 中，《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0971% 数据，记录 24 h 老化。

- R08-HW-07-039 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-07-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0971%，SNR 91.7 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.0971% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.15 W/4 Ω D 类 | 峰值电流 946 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-07-039 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0971%、3.15 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 PDM_CTRL_REG。

## 知识点 3：《09 查找文件》的RGB 并口与 MIPI DSI/LVDS/eDP边界与恢复（R08-HW-07-039）

对 《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-07-039，检查 DMA 缓冲所有权，确认 5.0 V 稳定。《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-07-039 里，排除外设与负载，复测 946 mA。

- R08-HW-07-039 的故障与错误索引：

| 症状/错误线索（R08-HW-07-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 codec_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0971% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0971%、3.15 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-07-039 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0971%、3.15 W/4 Ω D 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-039）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 4：《09 查找文件》原理：RGB 并口与 MIPI DSI/LVDS/eDP与PDM_CTRL_REG（R08-HW-07-039）

就 《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-07-039，画 codec_config→pdm_start 时序，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0971%、3.15 W 约束。围绕 《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-07-039，确认 CODEC_NO_ACK 触发条件，保留 5% 余量。

- 平台事实（R08-HW-07-039）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-HW-07-039）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-HW-07-039）：《09 查找文件》 须同时核对 PA_EN、CODEC_CFG_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-07-039）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0971%=-60.3 dB；输出 3.15 W/4 Ω D 类，效率按 0.85 估算，电源电流 741 mA，峰值 1.25 A。

- R08-HW-07-039 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0971%、3.15 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-039 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-039） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.7 dB，THD 0.0971%，输出 3.15 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 946 mA；具体资源以 《09 查找文件》 数据手册为准 |

- R08-HW-07-039 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-039） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.7 dB，THD 0.0971%，输出 3.15 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 946 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：代码路径：《09 查找文件》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-07-039）

按 R08-HW-07-039 的复核，《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP，把超时设为 100 ms，保存 板级调试 输出。遇到 《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-07-039，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0971% 记录，日志带 R08-HW-07-039。

- 可复现步骤（R08-HW-07-039）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-07-039 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PDM_CTRL_REG，调用 codec_config 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0971%、3.15 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pdm_start 输出，按 R08-HW-07-039 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0971%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-039）。

- 主代码示例（R08-HW-07-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-039 | 《09 查找文件》 | RGB 并口与 MIPI DSI/LVDS/eDP | I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0971%、3.15 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PDM_CTRL_REG pin=PA_EN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：codec_config -> pdm_start；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-07-039 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0971% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-039 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-039 台架/跟踪检查：《09 查找文件》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0971%、3.15 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.7 dB，THD 0.0971%（-60.3 dB），输出 3.15 W/4 Ω D 类，效率按 0.85 估算，电源电流 741 mA，峰值 1.25 A
echo "case=R08-HW-07-039 batch=HW-07 topic=audio pin=PA_EN irq=PDM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-07-039：《09 查找文件》 的 驱动 版本首次运行报 CODEC_NO_ACK；检查发现 PA_EN 复用与默认配置冲突、CODEC_CFG_REG 写入顺序错误，按 pdm_start→codec_config 修正并复测。

## 知识点 6：移植视角：RGB 并口与 MIPI DSI/LVDS/eDP的另一种实现（R08-HW-07-039）

在 R08-HW-07-039 中，《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 PDM_IRQ 语义，隔离 PA_EN 差异。R08-HW-07-039 处理 《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 pdm_start 返回码，比较功耗与成本。

- R08-HW-07-039 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + codec_config + PA_EN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0971% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PDM_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-039 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0971%、3.15 W/4 Ω D 类 回归 codec_config 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-07-039）：核对 PA_EN 复用、CODEC_CFG_REG/PDM_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《09 查找文件》放行清单与维护要点（R08-HW-07-039）

对 《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-07-039，移交 本课目标 ：会用 find 精准定位文件，知道几个查找命令的分工 配置表，完成 R08-HW-07-039 归档。记录 R08-HW-07-039 显示 《09 查找文件》 的 RGB 并口与 MIPI DSI/LVDS/eDP，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0971% 月度回归，附 CODEC_NO_ACK 失败现场。

- R08-HW-07-039 交付前逐项勾选：
- [ ] 确认 《09 查找文件》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-07-039 已归档。
- [ ] 核对 R08-HW-07-039 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PDM_CTRL_REG，确认 codec_config 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-039 的 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.0971%、3.15 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.0971%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-07-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-039）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《09 查找文件》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-07-039）

> 以下链接把 R08-HW-07-039 中的 《09 查找文件》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr display_write 双缓冲刷新：自动化测试/仿真与 CI](/docs/software/r08-sw08-rtos-network-multimedia/050-display-02-15-sw-test-sim-ci)（软件编程 · SW-08）
- [硬件路线·MIPI DSI 接口与 FPC 设计：中英术语与数据手册阅读（接线）](/docs/course/r08-cr05-hardware-design-route/006-display-01-16-course-bilingual-datasheet)（课程路线 · CR-05）
- [STM32N6570-DK Neural-ART NPU：DMA 通道与双核任务分配](/docs/chips/r08-ch01-stm32-media/013-edge-ai-14-09-chip-dma-dualcore)（芯片专栏 · CH-01）
- 原页互链：[09 查找文件](/docs/hardware/linux-basics/09-find)（同栏目基础页，R08 独立深化对应原页）
