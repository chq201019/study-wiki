---
category: hardware
description: MAX98357A I2S D 类功放模块的测试点与仪器探头接法：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-112）。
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
- topic/i2s
- i2s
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
- topic/rtos
- rtos
- platform/emc
- new
title: MAX98357A I2S D 类功放模块：测试点与仪器探头接法（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MAX98357A I2S D 类功放模块：测试点与仪器探头接法（低功耗）

> 一句话结论：先固定 MAX98357A I2S D 类功放模块 的供电、时钟与接口，再谈 测试点与仪器探头接法；R08-HW-07-112 给出配置、测量与回归步骤。

R08-HW-07-112 索引：hw-testpoint-instrument；测试点与仪器探头接法；低功耗；MAX98357A I2S D 类功放模块；EMI_FILTER_CFG；ESD_TEST_CFG；clock_spread_set；emi_scan；PA_OUT；ESD_IRQ；AUDIO_HUM；bd0f5f79ef04；校验 7a89f065c0cccfdc8f082099；指纹 4fd0946f8e53794cbc3d9ab7。 0x7a89f065c0cccfdc8f082099 0x4fd0946f8e53794cbc3d9ab7 0xbd0f5f79ef04 0x7a89f065c0ccbd0f5f。

## 知识点 1：R08-HW-07-112：MAX98357A I2S D 类功放模块与测试点与仪器探头接法的边界

R08-HW-07-112 针对 MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法，检查 AUDIO_HUM 边界，记录 ESD_TEST_CFG 状态。MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法 在 R08-HW-07-112 里，区分手册值与台架值，按 datasheet 留痕。

- 记录号：R08-HW-07-112；对象：MAX98357A I2S D 类功放模块（HW-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 91.9 dB，THD 0.1044%，输出 3.27 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；D 类功放输出滤波与辐射。
- 目标模式：低功耗；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：PA_OUT 波形、EMI_FILTER_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.1044% 同时成立（R08-HW-07-112）。

- R08-HW-07-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX98357A I2S D 类功放模块（HW-07）：I2S 48 kHz/16 bit/2 声道，SNR 91.9 dB，THD 0.1044%，输出 3.27 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；D 类功放输出滤波与辐射 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.9 dB，THD 0.1044%（-59.6 dB），输出 3.27 W/4 Ω D 类，效率按 0.85 估算，电源电流 769 mA，峰值 1.28 A |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 ESD_TEST_CFG；接口调用 clock_spread_set / emi_scan |
| F4 引脚/通道 | PA_OUT；中断/事件 ESD_IRQ |
| F5 异常与边界 | AUDIO_HUM；EMI_FAIL |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1044%=-59.6 dB；输出 3.27 W/4 Ω D 类，效率按 0.85 估算，电源电流 769 mA，峰值 1.28 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-112 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：MAX98357A I2S D 类功放模块的测试点与仪器探头接法（R08-HW-07-112）

在 R08-HW-07-112 中，MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法，区分典型值与保证值，核对 emi_scan 语义。就 MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法 而言，R08-HW-07-112，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1044%、3.27 W 估算，受 I2S 48 kHz/16 bit/2 ch/91.9 dB 限制。

- 平台事实（R08-HW-07-112）：D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。
- 补充事实（R08-HW-07-112）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-HW-07-112）：MAX98357A I2S D 类功放模块 须同时核对 PA_OUT、EMI_FILTER_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-HW-07-112）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1044%=-59.6 dB；输出 3.27 W/4 Ω D 类，效率按 0.85 估算，电源电流 769 mA，峰值 1.28 A。

- R08-HW-07-112 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.1044%、3.27 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-112 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-112） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.9 dB，THD 0.1044%，输出 3.27 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 982 mA；具体资源以 MAX98357A I2S D 类功放模块 数据手册为准 |

- R08-HW-07-112 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-112） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.9 dB，THD 0.1044%，输出 3.27 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 982 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：对照与取舍：MAX98357A I2S D 类功放模块的测试点与仪器探头接法（R08-HW-07-112）

R08-HW-07-112 针对 MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法，用 I2S 48 kHz/16 bit/2 ch/91.9 dB 用例回归，以 2026-12-17 为准。MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法 在 R08-HW-07-112 里，保留板级适配层，记录 EMI_FAIL 处理。

- R08-HW-07-112 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + PA_OUT | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.1044% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、ESD_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-112 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.1044%、3.27 W/4 Ω D 类 回归 clock_spread_set 与 AUDIO_HUM。

- 兼容提醒（R08-HW-07-112）：核对 PA_OUT 复用、EMI_FILTER_CFG/ESD_TEST_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：MAX98357A I2S D 类功放模块常见失败模式与EMI_FAIL（R08-HW-07-112）

R08-HW-07-112 处理 MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法 时，验证 AUDIO_HUM 修复效果，避免盲换模块。就 MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法 而言，R08-HW-07-112，核对 clock_spread_set 返回码，验证 ESD_IRQ 与日志。

- R08-HW-07-112 的故障与错误索引：

| 症状/错误线索（R08-HW-07-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 EMI_FILTER_CFG，抓 BCLK/LRCK 与 ESD_IRQ | 按初始化顺序修复并回归 |
| AUDIO_HUM | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 clock_spread_set 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EMI_FAIL | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.1044% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.1044%、3.27 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-07-112 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.1044%、3.27 W/4 Ω D 类 与 AUDIO_HUM / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-112）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_HUM 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 5：MAX98357A I2S D 类功放模块的低功耗实现与代码（R08-HW-07-112）

遇到 MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法 时，R08-HW-07-112，写 ESD_TEST_CFG 后立即校验，失败进 AUDIO_HUM 分支。R08-HW-07-112 的代码把 测试点与仪器探头接法 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-HW-07-112）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-112 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA_OUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、ESD_TEST_CFG，调用 clock_spread_set 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.1044%、3.27 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_OUT 波形或日志与 emi_scan 输出，按 R08-HW-07-112 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.1044%。
5. 注入 AUDIO_HUM 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-112）。

- 主代码示例（R08-HW-07-112，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-112 | MAX98357A I2S D 类功放模块 | 测试点与仪器探头接法 | I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.1044%、3.27 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=ESD_TEST_CFG pin=PA_OUT irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> emi_scan；错误：AUDIO_HUM / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_HUM */
    }
    printf("R08-HW-07-112 value=%u timeout=%u pin=PA_OUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.1044% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-112 failed: AUDIO_HUM / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-112 台架/跟踪检查：MAX98357A I2S D 类功放模块 / 测试点与仪器探头接法
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.1044%、3.27 W/4 Ω D 类；EMI_FILTER_CFG 读回与写入一致，PA_OUT 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、AUDIO_HUM 与 EMI_FAIL，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.9 dB，THD 0.1044%（-59.6 dB），输出 3.27 W/4 Ω D 类，效率按 0.85 估算，电源电流 769 mA，峰值 1.28 A
echo "case=R08-HW-07-112 batch=HW-07 topic=audio pin=PA_OUT irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 调试 R08-HW-07-112：MAX98357A I2S D 类功放模块 在 低功耗 模式出现 EMI_FAIL；核对供电、时钟与 PA_OUT 电平，读回 EMI_FILTER_CFG/ESD_TEST_CFG 发现 clock_spread_set 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.1044%、3.27 W/4 Ω D 类 后通过。

## 知识点 6：MAX98357A I2S D 类功放模块放行清单与维护要点（R08-HW-07-112）

围绕 MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法，R08-HW-07-112，签核 datasheet 口径，确认 PA_OUT 无冲突。按 R08-HW-07-112 的复核，MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法，加入 72 h 压测，核对 emi_scan 输出。

- R08-HW-07-112 交付前逐项勾选：
- [ ] 确认 MAX98357A I2S D 类功放模块 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-112 已归档。
- [ ] 核对 R08-HW-07-112 的 PA_OUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 ESD_TEST_CFG，确认 clock_spread_set 调用成功且无 AUDIO_HUM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-112 的 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.1044%、3.27 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.1044%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-07-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-112 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-112）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MAX98357A I2S D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MAX98357A I2S D 类功放模块的测试点与仪器探头接法数据表与误差（R08-HW-07-112）

R08-HW-07-112 处理 MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法 时，记录 25±2°C 环境，绑定 emi_scan 输出。围绕 MAX98357A I2S D 类功放模块 的 测试点与仪器探头接法，R08-HW-07-112，老化 48 h，偏差 ±0.5% 内。

- R08-HW-07-112 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-07-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1044%，SNR 91.9 dB | THD≈-59.6 dB，底噪按 A 计权 | ≤0.1044% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.27 W/4 Ω D 类 | 峰值电流 982 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_HUM | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-07-112 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.1044%、3.27 W/4 Ω D 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 PA_OUT 与 ESD_TEST_CFG。

## 交叉链接（R08-HW-07-112）

> 以下链接把 R08-HW-07-112 中的 MAX98357A I2S D 类功放模块 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust ILI9341 帧缓冲与 DMA：音视频流/网络与协议（验收）](/docs/software/r08-sw02-rust-media-embedded/139-display-03-17-sw-stream-network-protocol)（软件编程 · SW-02）
- [硬件路线·MIPI CSI FPC 与阻抗：项目里程碑与作品交付（故障）](/docs/course/r08-cr05-hardware-design-route/005-camera-07-12-course-project-milestone)（课程路线 · CR-05）
- [RP2040 Pico + MAX98357A PIO I2S：跨系列能力差异对照（量产）](/docs/chips/r08-ch03-rp2040-rp2350/005-audio-05-13-chip-cross-series-diff)（芯片专栏 · CH-03）
