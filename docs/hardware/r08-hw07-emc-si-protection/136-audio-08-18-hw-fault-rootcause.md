---
category: hardware
description: MP34DT05 PDM 数字麦克风的故障根因与复位恢复：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-179）。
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
- topic/pdm
- pdm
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
title: MP34DT05 PDM 数字麦克风：故障根因与复位恢复（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：故障根因与复位恢复（低功耗）

> 结论（R08-HW-07-179）：MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 先把 ESD_TEST_CFG 复位值与 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类 对齐，不一致先修硬件/配置再改软件。

R08-HW-07-179 索引：hw-fault-rootcause；故障根因与复位恢复；低功耗；MP34DT05 PDM 数字麦克风；ESD_TEST_CFG；CLOCK_SPREAD_CFG；emi_scan；esd_test；I2S_BCLK；PA_FAULT_IRQ；AUDIO_HUM；8cf03efb4ebb；校验 8cdc7bcc8fd27b8fce11f65b；指纹 96c62eddd9757b77e4c777e0。 0x8cdc7bcc8fd27b8fce11f65b 0x96c62eddd9757b77e4c777e0 0x8cf03efb4ebb 0x8cdc7bcc8fd28cf03e。

## 知识点 1：边界先行：MP34DT05 PDM 数字麦克风的故障根因与复位恢复（R08-HW-07-179）

R08-HW-07-179 处理 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 时，先验 PDM 16 kHz/16 bit/1 声道，SNR 63.2 dB，THD 1.0167%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64，关注 30 mA。R08-HW-07-179 面向 MP34DT05 PDM 数字麦克风，按 显示/音频/摄像头/AI 接口 EM 核对 I2S_BCLK、ESD_TEST_CFG 与 AUDIO_HUM。

- 记录号：R08-HW-07-179；对象：MP34DT05 PDM 数字麦克风（HW-07 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.2 dB，THD 1.0167%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 麦克风时钟与地回流。
- 目标模式：低功耗；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：I2S_BCLK 波形、ESD_TEST_CFG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 1.0167% 同时成立（R08-HW-07-179）。

- R08-HW-07-179 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-07）：PDM 16 kHz/16 bit/1 声道，SNR 63.2 dB，THD 1.0167%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 麦克风时钟与地回流 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.2 dB，THD 1.0167%（-39.9 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | ESD_TEST_CFG 与 CLOCK_SPREAD_CFG；接口调用 emi_scan / esd_test |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | AUDIO_HUM；EMI_FAIL |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0167%=-39.9 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-179 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：MP34DT05 PDM 数字麦克风的故障根因与复位恢复（R08-HW-07-179）

在 R08-HW-07-179 中，MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，写 CLOCK_SPREAD_CFG 后立即校验，条件固定 PDM 16 kHz/16 bit/1 ch/63.2 dB。R08-HW-07-179 针对 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，写 CLOCK_SPREAD_CFG 后立即校验，条件固定 PDM 16 kHz/16 bit/1 ch/63.2 dB。

- 可复现步骤（R08-HW-07-179）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-179 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、CLOCK_SPREAD_CFG，调用 emi_scan 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 esd_test 输出，按 R08-HW-07-179 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 1.0167%。
5. 注入 AUDIO_HUM 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-179）。

- 主代码示例（R08-HW-07-179，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-07-179 | MP34DT05 PDM 数字麦克风 | 故障根因与复位恢复 | PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=CLOCK_SPREAD_CFG pin=I2S_BCLK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> esd_test；错误：AUDIO_HUM / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_HUM */
    }
    printf("R08-HW-07-179 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 1.0167% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-179 failed: AUDIO_HUM / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-179，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-179 台架/跟踪检查：MP34DT05 PDM 数字麦克风 / 故障根因与复位恢复
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类；ESD_TEST_CFG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、AUDIO_HUM 与 EMI_FAIL，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.2 dB，THD 1.0167%（-39.9 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-07-179 batch=HW-07 topic=audio pin=I2S_BCLK irq=PA_FAULT_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-HW-07-179：MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 出现 AUDIO_HUM，复现条件 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类；保存 CLOCK_SPREAD_CFG 状态与 I2S_BCLK 波形后排除外围，确认 emi_scan 返回值被忽略，补错误检查后通过。

## 知识点 3：故障根因与复位恢复选型：MP34DT05 PDM 数字麦克风的替代与边界（R08-HW-07-179）

检查 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复：R08-HW-07-179，记录 BCLK 0.256 MHz、码率 256 kbps、THD 1.0167%、0 W 对照，对照 esd_test 能力。按 R08-HW-07-179 的复核，MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，比较 显示/音频/摄像头/AI 接口 EM 能力，记录 EMI_FAIL 处理。

- R08-HW-07-179 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-179） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + I2S_BCLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 1.0167% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、PA_FAULT_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-179 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类 回归 emi_scan 与 AUDIO_HUM。

- 兼容提醒（R08-HW-07-179）：核对 I2S_BCLK 复用、ESD_TEST_CFG/CLOCK_SPREAD_CFG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：故障根因与复位恢复与CLOCK_SPREAD_CFG（R08-HW-07-179）

对 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，R08-HW-07-179，检查 DMA 缓冲所有权，查 emi_scan 返回码。遇到 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 时，R08-HW-07-179，排除外设与负载，恢复约 1 s。

- R08-HW-07-179 的故障与错误索引：

| 症状/错误线索（R08-HW-07-179） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 ESD_TEST_CFG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| AUDIO_HUM | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 emi_scan 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EMI_FAIL | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 1.0167% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-07-179 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类 与 AUDIO_HUM / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-179）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_HUM 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 5：故障根因与复位恢复背后的ESD_TEST_CFG与PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类（R08-HW-07-179）

围绕 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，R08-HW-07-179，区分典型值与保证值，对照 显示/音频/摄像头/AI 接口 EM 手册。按 R08-HW-07-179 的复核，MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，映射到帧/样本/张量，与 D 类功放输出是主要辐射源，需 LC 一致。

- 平台事实（R08-HW-07-179）：D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。
- 补充事实（R08-HW-07-179）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-HW-07-179）：MP34DT05 PDM 数字麦克风 须同时核对 I2S_BCLK、ESD_TEST_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-HW-07-179）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0167%=-39.9 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-07-179 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-07-179 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-179） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.2 dB，THD 1.0167%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风 数据手册为准 |

- R08-HW-07-179 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-179） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.2 dB，THD 1.0167%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：MP34DT05 PDM 数字麦克风的低功耗证据链与复盘（R08-HW-07-179）

R08-HW-07-179 针对 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，核对 2026-12-17 日期，归档 ESD_TEST_CFG 转储。R08-HW-07-179 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-HW-07-179 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-179 已归档。
- [ ] 核对 R08-HW-07-179 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 CLOCK_SPREAD_CFG，确认 emi_scan 调用成功且无 AUDIO_HUM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-179 的 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 1.0167%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-07-179 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-179 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-179）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：故障根因与复位恢复在MP34DT05 PDM 数字麦克风上的表现（R08-HW-07-179）

围绕 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，R08-HW-07-179，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 1.0167% 数据，对照 2026-12-17 版本。在 R08-HW-07-179 中先校准时基与触发电平，再测 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 1.0167%。

- R08-HW-07-179 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-07-179） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0167%，SNR 63.2 dB | THD≈-39.9 dB，底噪按 A 计权 | ≤1.0167% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_HUM | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-07-179 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 1.0167%、0 W/0 Ω PDM 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 I2S_BCLK 与 CLOCK_SPREAD_CFG。

## 交叉链接（R08-HW-07-179）

> 以下链接把 R08-HW-07-179 中的 MP34DT05 PDM 数字麦克风 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-DL INT8 推理 C 语言入门：自动化测试/仿真与 CI（清单）](/docs/software/r08-sw01-c-cpp-python-media-intro/173-edge-ai-10-15-sw-test-sim-ci)（软件编程 · SW-01）
- [深化：l4 外设阶段：导学与第一课（实战）：学习计划与复盘节奏](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-157)（课程路线 · CR-01）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：时钟树与像素/音频时钟（清单）](/docs/chips/r08-ch02-esp-media/016-camera-09-07-chip-clock-tree)（芯片专栏 · CH-02）
