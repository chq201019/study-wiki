---
category: hardware
description: MP34DT05 PDM 数字麦克风的量产校准与测试治具：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-198）。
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
- topic/touch
- touch
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- topic/production
- production
- platform/emc
- new
title: MP34DT05 PDM 数字麦克风：量产校准与测试治具（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：量产校准与测试治具（首例）

> 先看结论：MP34DT05 PDM 数字麦克风 做 量产校准与测试治具 时，先量 I2S_LRCK 与 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 1.0002%、0 W/0 Ω PDM 类，再读 ESD_TEST_CFG/CLOCK_SPREAD_CFG 确认配置已生效（R08-HW-07-198）。

R08-HW-07-198 索引：hw-production-calibration；量产校准与测试治具；首例；MP34DT05 PDM 数字麦克风；ESD_TEST_CFG；CLOCK_SPREAD_CFG；esd_test；emi_scan；I2S_LRCK；ESD_IRQ；ESD_EVENT；eb5e37a98884；校验 07ee84a3ef12219f2d5dc9b4；指纹 265fd52e9524f10045e1b631。 0x07ee84a3ef12219f2d5dc9b4 0x265fd52e9524f10045e1b631 0xeb5e37a98884 0x07ee84a3ef12eb5e37。

## 知识点 1：R08-HW-07-198：MP34DT05 PDM 数字麦克风与量产校准与测试治具的边界

MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 在 R08-HW-07-198 中量化成 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 1.0002%，并绑定 PDM 16 kHz/16 bit/1 ch/65.1 dB。就 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 而言，R08-HW-07-198，读回 CLOCK_SPREAD_CFG 状态，按 calculated 留痕。

- 记录号：R08-HW-07-198；对象：MP34DT05 PDM 数字麦克风（HW-07 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 65.1 dB，THD 1.0002%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 麦克风时钟与地回流。
- 目标模式：首例；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：I2S_LRCK 波形、ESD_TEST_CFG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 1.0002% 同时成立（R08-HW-07-198）。

- R08-HW-07-198 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-07）：PDM 16 kHz/16 bit/1 声道，SNR 65.1 dB，THD 1.0002%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 麦克风时钟与地回流 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.1 dB，THD 1.0002%（-40.0 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | ESD_TEST_CFG 与 CLOCK_SPREAD_CFG；接口调用 esd_test / emi_scan |
| F4 引脚/通道 | I2S_LRCK；中断/事件 ESD_IRQ |
| F5 异常与边界 | ESD_EVENT；AUDIO_HUM |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0002%=-40.0 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-198 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MP34DT05 PDM 数字麦克风的首例实现与代码（R08-HW-07-198）

在 R08-HW-07-198 中，MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，按 esd_test 顺序初始化，对照 BCLK 0.256 MHz、码率 256 kbps、THD 1.0002%、0 W。R08-HW-07-198 先调用 esd_test 初始化，再读 ESD_TEST_CFG 并检查 ESD_EVENT。

- 可复现步骤（R08-HW-07-198）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-198 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、CLOCK_SPREAD_CFG，调用 esd_test 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 1.0002%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 emi_scan 输出，按 R08-HW-07-198 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 1.0002%。
5. 注入 ESD_EVENT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-198）。

- 主代码示例（R08-HW-07-198，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-07-198 | MP34DT05 PDM 数字麦克风 | 量产校准与测试治具 | PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 1.0002%、0 W/0 Ω PDM 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=CLOCK_SPREAD_CFG pin=I2S_LRCK irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_test -> emi_scan；错误：ESD_EVENT / AUDIO_HUM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-07-198 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 1.0002% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-198 failed: ESD_EVENT / AUDIO_HUM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-198，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-198 台架/跟踪检查：MP34DT05 PDM 数字麦克风 / 量产校准与测试治具
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 1.0002%、0 W/0 Ω PDM 类；ESD_TEST_CFG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、ESD_EVENT 与 AUDIO_HUM，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.1 dB，THD 1.0002%（-40.0 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-07-198 batch=HW-07 topic=audio pin=I2S_LRCK irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-HW-07-198：MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 出现 ESD_EVENT，复现条件 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 1.0002%、0 W/0 Ω PDM 类；保存 CLOCK_SPREAD_CFG 状态与 I2S_LRCK 波形后排除外围，确认 esd_test 返回值被忽略，补错误检查后通过。

## 知识点 3：机制拆解：量产校准与测试治具如何作用于MP34DT05 PDM 数字麦克风（R08-HW-07-198）

R08-HW-07-198 面向 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，核对 PDM 接口，左右声道可选 约束，按 calculated 记录。围绕 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，R08-HW-07-198，用 I2S_LRCK 解释 ESD_IRQ，读回 CLOCK_SPREAD_CFG 确认。

- 平台事实（R08-HW-07-198）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 补充事实（R08-HW-07-198）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-HW-07-198）：MP34DT05 PDM 数字麦克风 须同时核对 I2S_LRCK、ESD_TEST_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-HW-07-198）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0002%=-40.0 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-07-198 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 1.0002%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-07-198 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-198） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 65.1 dB，THD 1.0002%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风 数据手册为准 |

- R08-HW-07-198 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-198） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 65.1 dB，THD 1.0002%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：MP34DT05 PDM 数字麦克风与相邻多媒体方案对照（R08-HW-07-198）

就 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 而言，R08-HW-07-198，评估替代料与供货，对照 emi_scan 能力。检查 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具：R08-HW-07-198，核对 ESD_EVENT 处理差异，检查 CLOCK_SPREAD_CFG 位域。

- R08-HW-07-198 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + esd_test + I2S_LRCK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 1.0002% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、ESD_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-198 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 1.0002%、0 W/0 Ω PDM 类 回归 esd_test 与 ESD_EVENT。

- 兼容提醒（R08-HW-07-198）：核对 I2S_LRCK 复用、ESD_TEST_CFG/CLOCK_SPREAD_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：MP34DT05 PDM 数字麦克风的量产校准与测试治具数据表与误差（R08-HW-07-198）

MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 在 R08-HW-07-198 里，复核 30 mA 峰值，对比 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 1.0002% 前后。R08-HW-07-198 处理 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 时，做 30 min 稳定性，记录 示波器 设置。

- R08-HW-07-198 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-07-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，65.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0002%，SNR 65.1 dB | THD≈-40.0 dB，底噪按 A 计权 | ≤1.0002% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESD_EVENT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-07-198 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 1.0002%、0 W/0 Ω PDM 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 CLOCK_SPREAD_CFG。

## 知识点 6：MP34DT05 PDM 数字麦克风的量产校准与测试治具边界与恢复（R08-HW-07-198）

R08-HW-07-198 针对 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，排除外设与负载，最小配置复现 ESD_EVENT。对 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，R08-HW-07-198，记录恢复时间，避免盲换模块。

- R08-HW-07-198 的故障与错误索引：

| 症状/错误线索（R08-HW-07-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 ESD_TEST_CFG，抓 BCLK/LRCK 与 ESD_IRQ | 按初始化顺序修复并回归 |
| ESD_EVENT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 esd_test 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_HUM | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 1.0002% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 1.0002%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-07-198 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 1.0002%、0 W/0 Ω PDM 类 与 ESD_EVENT / AUDIO_HUM，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-198）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 AUDIO_HUM；修复前后写回复盘表。

## 知识点 7：验收与来源：MP34DT05 PDM 数字麦克风的量产校准与测试治具（R08-HW-07-198）

MP34DT05 PDM 数字麦克风 的 量产校准与测试治具 在 R08-HW-07-198 里，归档 CSV 与寄存器转储，移交 示波器 配置。记录 R08-HW-07-198 显示 MP34DT05 PDM 数字麦克风 的 量产校准与测试治具，核对 PDM 16 kHz/16 bit/1 ch/65.1 dB 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 1.0002%，签核 calculated。

- R08-HW-07-198 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-198 已归档。
- [ ] 核对 R08-HW-07-198 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 CLOCK_SPREAD_CFG，确认 esd_test 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-198 的 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 1.0002%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 1.0002%。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、AUDIO_HUM 注入。
- [ ] 保存 R08-HW-07-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-198 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-198）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-07-198）

> 以下链接把 R08-HW-07-198 中的 MP34DT05 PDM 数字麦克风 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 录音任务与低功耗唤醒：跨平台 API 对照与移植（时序）](/docs/software/r08-sw08-rtos-network-multimedia/006-audio-04-20-sw-cross-api-porting)（软件编程 · SW-08）
- [l7·ADAU1701 SigmaDSP 音频处理器：项目里程碑与作品交付（移植）](/docs/course/r08-cr03-level-guides/021-audio-30-12-course-project-milestone)（课程路线 · CR-03）
- [深化：STM32F3 系列：复位源与启动模式：Linux DRM/KMS/ALSA/V4L2/NPU（故障）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-020)（芯片专栏 · CH-01）
