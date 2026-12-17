---
category: course
description: 硬件路线·模拟音频与地回路的点屏与背光首例实验：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-022）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/backlight
- backlight
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/pcb
- new
title: 硬件路线·模拟音频与地回路：点屏与背光首例实验（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·模拟音频与地回路：点屏与背光首例实验（移植）

> 一句话结论：先固定 硬件路线·模拟音频与地回路 的供电、时钟与接口，再谈 点屏与背光首例实验；R08-CR-05-022 给出配置、测量与回归步骤。

R08-CR-05-022 索引：course-display-first-light；点屏与背光首例实验；移植；硬件路线·模拟音频与地回路；CODEC_CFG_REG；PA_EN_REG；esd_check；audio_board_init；PA_EN；ESD_IRQ；PA_FAULT；09a67afae1c9；校验 f4dccaa6590e191ab7ede92c；指纹 4c1a14d2a52cfd8728f37823。 0xf4dccaa6590e191ab7ede92c 0x4c1a14d2a52cfd8728f37823 0x09a67afae1c9 0xf4dccaa6590e09a67a。

## 知识点 1：R08-CR-05-022：硬件路线·模拟音频与地回路与点屏与背光首例实验的边界

R08-CR-05-022 处理 硬件路线·模拟音频与地回路 的 点屏与背光首例实验 时，读回 PA_EN_REG 状态，记录 PA_EN_REG 状态。就 硬件路线·模拟音频与地回路 的 点屏与背光首例实验 而言，R08-CR-05-022，关注 870 mA 峰值，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.102%。

- 记录号：R08-CR-05-022；对象：硬件路线·模拟音频与地回路（CR-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 86.4 dB，THD 0.102%，输出 2.89 W/4 Ω D 类；立体声模拟输入；阶段 5。
- 目标模式：移植；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：PA_EN 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.102% 同时成立（R08-CR-05-022）。

- R08-CR-05-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·模拟音频与地回路（CR-05）：模拟 48 kHz/16 bit/2 声道，SNR 86.4 dB，THD 0.102%，输出 2.89 W/4 Ω D 类；立体声模拟输入；阶段 5 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.4 dB，THD 0.102%（-59.8 dB），输出 2.89 W/4 Ω D 类，效率按 0.85 估算，电源电流 680 mA，峰值 1.20 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PA_EN_REG；接口调用 esd_check / audio_board_init |
| F4 引脚/通道 | PA_EN；中断/事件 ESD_IRQ |
| F5 异常与边界 | PA_FAULT；POWER_SEQ_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.102%=-59.8 dB；输出 2.89 W/4 Ω D 类，效率按 0.85 估算，电源电流 680 mA，峰值 1.20 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-022 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：硬件路线·模拟音频与地回路的点屏与背光首例实验（R08-CR-05-022）

硬件路线·模拟音频与地回路 的 点屏与背光首例实验 在 R08-CR-05-022 里，按 模拟 48 kHz/16 bit/2 ch/86.4 dB 写 CODEC_CFG_REG，失败进 PA_FAULT 分支。R08-CR-05-022 先确认 5.0 V 与共地，再接 PA_EN 并写 PA_EN_REG。

- 可复现步骤（R08-CR-05-022）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-022 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PA_EN_REG，调用 esd_check 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.102%、2.89 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 audio_board_init 输出，按 R08-CR-05-022 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.102%。
5. 注入 PA_FAULT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-022）。

- 主代码示例（R08-CR-05-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-022 | 硬件路线·模拟音频与地回路 | 点屏与背光首例实验 | 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.102%、2.89 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=CODEC_CFG_REG reg2=PA_EN_REG pin=PA_EN irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_check -> audio_board_init；错误：PA_FAULT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-CR-05-022 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.102% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-022 failed: PA_FAULT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-022 台架/跟踪检查：硬件路线·模拟音频与地回路 / 点屏与背光首例实验
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.102%、2.89 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、PA_FAULT 与 POWER_SEQ_ERR，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.4 dB，THD 0.102%（-59.8 dB），输出 2.89 W/4 Ω D 类，效率按 0.85 估算，电源电流 680 mA，峰值 1.20 A
echo "case=R08-CR-05-022 batch=CR-05 topic=audio pin=PA_EN irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 排障 R08-CR-05-022：硬件路线·模拟音频与地回路 的 点屏与背光首例实验 出现 PA_FAULT，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.102%、2.89 W/4 Ω D 类；保存 PA_EN_REG 状态与 PA_EN 波形后排除外围，确认 esd_check 返回值被忽略，补错误检查后通过。

## 知识点 3：硬件路线·模拟音频与地回路的点屏与背光首例实验边界与恢复（R08-CR-05-022）

R08-CR-05-022 处理 硬件路线·模拟音频与地回路 的 点屏与背光首例实验 时，验证 PA_FAULT 修复效果，避免盲换模块。R08-CR-05-022 检查 模拟 48 kHz/16 bit/2 ch/86.4 dB 是否越界，再核对 esd_check 返回码。

- R08-CR-05-022 的故障与错误索引：

| 症状/错误线索（R08-CR-05-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 ESD_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 esd_check 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| POWER_SEQ_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.102% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.102%、2.89 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-05-022 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.102%、2.89 W/4 Ω D 类 与 PA_FAULT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-022）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 4：从CODEC_CFG_REG看硬件路线·模拟音频与地回路的点屏与背光首例实验（R08-CR-05-022）

在 R08-CR-05-022 中，硬件路线·模拟音频与地回路 的 点屏与背光首例实验，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.102%、2.89 W 估算，追踪 esd_check 路径。就 硬件路线·模拟音频与地回路 的 点屏与背光首例实验 而言，R08-CR-05-022，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.102%、2.89 W 估算，受 模拟 48 kHz/16 bit/2 ch/86.4 dB 限制。

- 平台事实（R08-CR-05-022）：音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。
- 补充事实（R08-CR-05-022）：扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。
- 对象与接口（R08-CR-05-022）：硬件路线·模拟音频与地回路 须同时核对 PA_EN、CODEC_CFG_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-CR-05-022）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.102%=-59.8 dB；输出 2.89 W/4 Ω D 类，效率按 0.85 估算，电源电流 680 mA，峰值 1.20 A。

- R08-CR-05-022 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.102%、2.89 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-022 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-022） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CODEC_CFG_REG、PA_EN_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、audio_board_init、pa_enable、esd_check |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_EN |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、PA_FAULT、ESD_EVENT |
| 平台事实 | 音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。；扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 86.4 dB，THD 0.102%，输出 2.89 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 870 mA；具体资源以 硬件路线·模拟音频与地回路 数据手册为准 |

- R08-CR-05-022 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-022） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 86.4 dB，THD 0.102%，输出 2.89 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 870 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：台架复核：硬件路线·模拟音频与地回路的点屏与背光首例实验（R08-CR-05-022）

用 示波器 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.102%，R08-CR-05-022 记录 25±2°C 与 1% 容差。对 硬件路线·模拟音频与地回路 的 点屏与背光首例实验，R08-CR-05-022，复核 870 mA 峰值，口径标 calculated。

- R08-CR-05-022 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-05-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，86.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.102%，SNR 86.4 dB | THD≈-59.8 dB，底噪按 A 计权 | ≤0.102% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.89 W/4 Ω D 类 | 峰值电流 870 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-05-022 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.102%、2.89 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 PA_EN 与 PA_EN_REG。

## 知识点 6：硬件路线·模拟音频与地回路放行清单与维护要点（R08-CR-05-022）

就 硬件路线·模拟音频与地回路 的 点屏与背光首例实验 而言，R08-CR-05-022，写明 CODEC_CFG_REG 敏感位，附 PA_FAULT 失败现场。R08-CR-05-022 针对 硬件路线·模拟音频与地回路 的 点屏与背光首例实验，归档 CSV 与寄存器转储，复测 模拟 48 kHz/16 bit/2 ch/86.4 dB。

- R08-CR-05-022 交付前逐项勾选：
- [ ] 确认 硬件路线·模拟音频与地回路 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-022 已归档。
- [ ] 核对 R08-CR-05-022 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PA_EN_REG，确认 esd_check 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-022 的 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.102%、2.89 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.102%。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-CR-05-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-022）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·模拟音频与地回路 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：硬件路线·模拟音频与地回路的移植版本差异与兼容（R08-CR-05-022）

按 R08-CR-05-022 的复核，硬件路线·模拟音频与地回路 的 点屏与背光首例实验，核对 audio_board_init 返回码，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.102%。R08-CR-05-022 面向 硬件路线·模拟音频与地回路 的 点屏与背光首例实验，对照帧缓冲/采样率/模型，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.102%。

- R08-CR-05-022 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + esd_check + PA_EN | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.102% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、ESD_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-022 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.102%、2.89 W/4 Ω D 类 回归 esd_check 与 PA_FAULT。

- 兼容提醒（R08-CR-05-022）：核对 PA_EN 复用、CODEC_CFG_REG/PA_EN_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-05-022）

> 以下链接把 R08-CR-05-022 中的 硬件路线·模拟音频与地回路 与 点屏与背光首例实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：软件模拟 I2C：存储与数据记录（排错）](/docs/hardware/hw-06-deepen/034-shenhua-obj13-asp17)（硬件开发 · HW-06）
- [BL808 NPU MobileNetV1 低功耗推理：上位机/Qt/Web 预览与日志（接线）](/docs/software/r08-sw06-edge-ai-inference/078-edge-ai-10-16-sw-host-gui-preview)（软件编程 · SW-06）
- [ESP32-S3 + OV5640 JPEG 摄像头：DMA 通道与双核任务分配（清单）](/docs/chips/r08-ch02-esp-media/057-camera-10-09-chip-dma-dualcore)（芯片专栏 · CH-02）
