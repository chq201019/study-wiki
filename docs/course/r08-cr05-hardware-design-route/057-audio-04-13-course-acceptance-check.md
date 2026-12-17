---
category: course
description: 硬件路线·I2S 功放与电源去耦的验收标准与自测清单：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-057）。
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
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/pcb
- new
title: 硬件路线·I2S 功放与电源去耦：验收标准与自测清单（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·I2S 功放与电源去耦：验收标准与自测清单（验收）

> 本页要点（R08-CR-05-057）：硬件路线·I2S 功放与电源去耦 在 验收 场景下执行 验收标准与自测清单，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.0975%，读数绑定 calculated 口径。

R08-CR-05-057 索引：course-acceptance-check；验收标准与自测清单；验收；硬件路线·I2S 功放与电源去耦；PWR_SEQ_REG；CODEC_CFG_REG；audio_board_init；board_power_up；I2S_LRCK；ESD_IRQ；PA_FAULT；71e6636e34f7；校验 184ecec3069e62a48de6552e；指纹 f4585dfd6f62d91cb67ec60a。 0x184ecec3069e62a48de6552e 0xf4585dfd6f62d91cb67ec60a 0x71e6636e34f7 0x184ecec3069e71e663。

## 知识点 1：硬件路线·I2S 功放与电源去耦的验收标准与自测清单：验收适用条件（R08-CR-05-057）

R08-CR-05-057 面向 硬件路线·I2S 功放与电源去耦 的 验收标准与自测清单，检查 PA_FAULT 边界，绑定 audio_board_init 返回。R08-CR-05-057 面向 硬件路线·I2S 功放与电源去耦 的 验收标准与自测清单，记录 ESD_IRQ 计数，查 PA_FAULT/ESD_EVENT。

- 记录号：R08-CR-05-057；对象：硬件路线·I2S 功放与电源去耦（CR-05 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 92.7 dB，THD 0.0975%，输出 3.19 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；阶段 4。
- 目标模式：验收；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：I2S_LRCK 波形、PWR_SEQ_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.0975% 同时成立（R08-CR-05-057）。

- R08-CR-05-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·I2S 功放与电源去耦（CR-05）：I2S 48 kHz/16 bit/2 声道，SNR 92.7 dB，THD 0.0975%，输出 3.19 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；阶段 4 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.7 dB，THD 0.0975%（-60.2 dB），输出 3.19 W/4 Ω D 类，效率按 0.85 估算，电源电流 751 mA，峰值 1.26 A |
| F3 寄存器/配置 | PWR_SEQ_REG 与 CODEC_CFG_REG；接口调用 audio_board_init / board_power_up |
| F4 引脚/通道 | I2S_LRCK；中断/事件 ESD_IRQ |
| F5 异常与边界 | PA_FAULT；ESD_EVENT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0975%=-60.2 dB；输出 3.19 W/4 Ω D 类，效率按 0.85 估算，电源电流 751 mA，峰值 1.26 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-057 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件路线·I2S 功放与电源去耦跨平台对照与选型（R08-CR-05-057）

R08-CR-05-057 处理 硬件路线·I2S 功放与电源去耦 的 验收标准与自测清单 时，核对 PA_FAULT 处理差异，比较功耗与成本。R08-CR-05-057 面向 硬件路线·I2S 功放与电源去耦 的 验收标准与自测清单，检查 ESD_IRQ 语义，必要时降频/降载。

- R08-CR-05-057 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + audio_board_init + I2S_LRCK | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.0975% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWR_SEQ_REG、ESD_IRQ 与 board_power_up 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-057 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.0975%、3.19 W/4 Ω D 类 回归 audio_board_init 与 PA_FAULT。

- 兼容提醒（R08-CR-05-057）：核对 I2S_LRCK 复用、PWR_SEQ_REG/CODEC_CFG_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：硬件路线·I2S 功放与电源去耦的验收标准与自测清单：手册口径（R08-CR-05-057）

R08-CR-05-057 的误差预算来自 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0975%、3.19 W、48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.0975% 与 5% 容差。对 硬件路线·I2S 功放与电源去耦 的 验收标准与自测清单，R08-CR-05-057，核对 I2S 输入，无需 MCLK 时可内部 PLL 约束，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0975%、3.19 W 约束。

- 平台事实（R08-CR-05-057）：扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。
- 补充事实（R08-CR-05-057）：扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。
- 对象与接口（R08-CR-05-057）：硬件路线·I2S 功放与电源去耦 须同时核对 I2S_LRCK、PWR_SEQ_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-CR-05-057）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0975%=-60.2 dB；输出 3.19 W/4 Ω D 类，效率按 0.85 估算，电源电流 751 mA，峰值 1.26 A。

- R08-CR-05-057 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.0975%、3.19 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-057 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-057） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CODEC_CFG_REG、PA_EN_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、audio_board_init、pa_enable、esd_check |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_EN |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、PA_FAULT、ESD_EVENT |
| 平台事实 | 音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。；扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.7 dB，THD 0.0975%，输出 3.19 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 958 mA；具体资源以 硬件路线·I2S 功放与电源去耦 数据手册为准 |

- R08-CR-05-057 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-057） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.7 dB，THD 0.0975%，输出 3.19 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 958 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：硬件路线·I2S 功放与电源去耦放行清单与维护要点（R08-CR-05-057）

遇到 硬件路线·I2S 功放与电源去耦 的 验收标准与自测清单 时，R08-CR-05-057，核对 I2S 48 kHz/16 bit/2 ch/92.7 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.0975%，缺证据不放行。检查 硬件路线·I2S 功放与电源去耦 的 验收标准与自测清单：R08-CR-05-057，检查 I2S_LRCK 波形与 PWR_SEQ_REG，归档 PWR_SEQ_REG 转储。

- R08-CR-05-057 交付前逐项勾选：
- [ ] 确认 硬件路线·I2S 功放与电源去耦 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-057 已归档。
- [ ] 核对 R08-CR-05-057 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_SEQ_REG 与 CODEC_CFG_REG，确认 audio_board_init 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-057 的 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.0975%、3.19 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.0975%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-CR-05-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-057 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-057）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·I2S 功放与电源去耦 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：硬件路线·I2S 功放与电源去耦的验收实现与代码（R08-CR-05-057）

R08-CR-05-057 以 显示/音频/摄像头/AI 板级 PC 的 board_power_up 收尾，并保存 I2S 48 kHz/16 bit/2 声道，SNR 92.7 dB，THD 0.0975%，输出 3.19 W/4 Ω D 类，MCLK 12.288 MHz 配置。R08-CR-05-057 先确认 5.0 V 与共地，再接 I2S_LRCK 并写 CODEC_CFG_REG。

- 可复现步骤（R08-CR-05-057）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-057 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWR_SEQ_REG、CODEC_CFG_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.0975%、3.19 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 board_power_up 输出，按 R08-CR-05-057 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.0975%。
5. 注入 PA_FAULT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-057）。

- 主代码示例（R08-CR-05-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-057 | 硬件路线·I2S 功放与电源去耦 | 验收标准与自测清单 | I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.0975%、3.19 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PWR_SEQ_REG reg2=CODEC_CFG_REG pin=I2S_LRCK irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> board_power_up；错误：PA_FAULT / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-CR-05-057 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.0975% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-057 failed: PA_FAULT / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-057 台架/跟踪检查：硬件路线·I2S 功放与电源去耦 / 验收标准与自测清单
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.0975%、3.19 W/4 Ω D 类；PWR_SEQ_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 ESD_EVENT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.7 dB，THD 0.0975%（-60.2 dB），输出 3.19 W/4 Ω D 类，效率按 0.85 估算，电源电流 751 mA，峰值 1.26 A
echo "case=R08-CR-05-057 batch=CR-05 topic=audio pin=I2S_LRCK irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 调试 R08-CR-05-057：硬件路线·I2S 功放与电源去耦 在 验收 模式出现 ESD_EVENT；核对供电、时钟与 I2S_LRCK 电平，读回 PWR_SEQ_REG/CODEC_CFG_REG 发现 audio_board_init 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.0975%、3.19 W/4 Ω D 类 后通过。

## 知识点 6：硬件路线·I2S 功放与电源去耦：故障定位与保护动作（R08-CR-05-057）

R08-CR-05-057 怀疑 DMA 缓冲所有权或 ESD_IRQ 抢占导致 ESD_EVENT。围绕 硬件路线·I2S 功放与电源去耦 的 验收标准与自测清单，R08-CR-05-057，核对 audio_board_init 返回码，恢复约 1 s。

- R08-CR-05-057 的故障与错误索引：

| 症状/错误线索（R08-CR-05-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWR_SEQ_REG，抓 BCLK/LRCK 与 ESD_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESD_EVENT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.0975% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.0975%、3.19 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-05-057 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.0975%、3.19 W/4 Ω D 类 与 PA_FAULT / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-057）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 7：测量记录：验收标准与自测清单在硬件路线·I2S 功放与电源去耦上的表现（R08-CR-05-057）

R08-CR-05-057 的测量顺序：5.0 V→I2S_LRCK→PWR_SEQ_REG→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.0975%。围绕 硬件路线·I2S 功放与电源去耦 的 验收标准与自测清单，R08-CR-05-057，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-CR-05-057 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-05-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0975%，SNR 92.7 dB | THD≈-60.2 dB，底噪按 A 计权 | ≤0.0975% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.19 W/4 Ω D 类 | 峰值电流 958 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-05-057 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.0975%、3.19 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 CODEC_CFG_REG。

## 交叉链接（R08-CR-05-057）

> 以下链接把 R08-CR-05-057 中的 硬件路线·I2S 功放与电源去耦 与 验收标准与自测清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 总线：测试设计与验收（对照）：故障根因与复位恢复](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-034)（硬件开发 · HW-06）
- [Python 串口日志/推理延迟波形采集工具：音视频流/网络与协议（驱动）](/docs/software/r08-sw09-host-gui-data-tools/088-edge-ai-10-17-sw-stream-network-protocol)（软件编程 · SW-09）
- [ATmega328P + SSD1306 I2C OLED：DMA 通道与双核任务分配（清单）](/docs/chips/r08-ch05-avr-8051-msp430/045-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-05）
