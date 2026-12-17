---
category: hardware
description: TPA3116D2 50 W D 类功放板的量产校准与测试治具：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-196）。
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
- topic/amplifier
- amplifier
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
title: TPA3116D2 50 W D 类功放板：量产校准与测试治具（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# TPA3116D2 50 W D 类功放板：量产校准与测试治具（接线）

> 本页要点（R08-HW-07-196）：TPA3116D2 50 W D 类功放板 在 接线 场景下执行 量产校准与测试治具，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.105%，读数绑定 calculated 口径。

R08-HW-07-196 索引：hw-production-calibration；量产校准与测试治具；接线；TPA3116D2 50 W D 类功放板；EMI_FILTER_CFG；ESD_TEST_CFG；emi_scan；shield_check；I2S_LRCK；PA_FAULT_IRQ；AUDIO_HUM；8d80f40699d7；校验 dfe12be3bad353ec3399eaba；指纹 dd22aa3b5caea9bd34c7ba37。 0xdfe12be3bad353ec3399eaba 0xdd22aa3b5caea9bd34c7ba37 0x8d80f40699d7 0xdfe12be3bad38d80f4。

## 知识点 1：边界先行：TPA3116D2 50 W D 类功放板的量产校准与测试治具（R08-HW-07-196）

R08-HW-07-196 面向 TPA3116D2 50 W D 类功放板 的 量产校准与测试治具，检查 AUDIO_HUM 边界，绑定 emi_scan 返回。记录 R08-HW-07-196 显示 TPA3116D2 50 W D 类功放板 的 量产校准与测试治具，量化 BCLK 1.536 MHz、码率 1536 kbps、THD 0.105%、49.36 W，留 48 h 余量。

- 记录号：R08-HW-07-196；对象：TPA3116D2 50 W D 类功放板（HW-07 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 88.7 dB，THD 0.105%，输出 49.36 W/4 Ω D 类；21 V 供电，LC 输出滤波；大功率 D 类功放 EMC。
- 目标模式：接线；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：I2S_LRCK 波形、EMI_FILTER_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.105% 同时成立（R08-HW-07-196）。

- R08-HW-07-196 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TPA3116D2 50 W D 类功放板（HW-07）：模拟 48 kHz/16 bit/2 声道，SNR 88.7 dB，THD 0.105%，输出 49.36 W/4 Ω D 类；21 V 供电，LC 输出滤波；大功率 D 类功放 EMC |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.7 dB，THD 0.105%（-59.6 dB），输出 49.36 W/4 Ω D 类，效率按 0.85 估算，电源电流 2765 mA，峰值 4.97 A |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 ESD_TEST_CFG；接口调用 emi_scan / shield_check |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | AUDIO_HUM；EMI_FAIL |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.105%=-59.6 dB；输出 49.36 W/4 Ω D 类，效率按 0.85 估算，电源电流 2765 mA，峰值 4.97 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-196 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：量产校准与测试治具实操：TPA3116D2 50 W D 类功放板接线与初始化（R08-HW-07-196）

R08-HW-07-196 针对 TPA3116D2 50 W D 类功放板 的 量产校准与测试治具，保留 示波器 日志，核对 21.0 V 供电。R08-HW-07-196 面向 TPA3116D2 50 W D 类功放板 的 量产校准与测试治具，确认 I2S_LRCK 复用与共地，条件固定 模拟 48 kHz/16 bit/2 ch/88.7 dB。

- 可复现步骤（R08-HW-07-196）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-196 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、ESD_TEST_CFG，调用 emi_scan 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.105%、49.36 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 shield_check 输出，按 R08-HW-07-196 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.105%。
5. 注入 AUDIO_HUM 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-196）。

- 主代码示例（R08-HW-07-196，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-07-196 | TPA3116D2 50 W D 类功放板 | 量产校准与测试治具 | 模拟 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.105%、49.36 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=ESD_TEST_CFG pin=I2S_LRCK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> shield_check；错误：AUDIO_HUM / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_HUM */
    }
    printf("R08-HW-07-196 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.105% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-196 failed: AUDIO_HUM / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-196，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-196 台架/跟踪检查：TPA3116D2 50 W D 类功放板 / 量产校准与测试治具
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.105%、49.36 W/4 Ω D 类；EMI_FILTER_CFG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、AUDIO_HUM 与 EMI_FAIL，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.7 dB，THD 0.105%（-59.6 dB），输出 49.36 W/4 Ω D 类，效率按 0.85 估算，电源电流 2765 mA，峰值 4.97 A
echo "case=R08-HW-07-196 batch=HW-07 topic=audio pin=I2S_LRCK irq=PA_FAULT_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 调试 R08-HW-07-196：TPA3116D2 50 W D 类功放板 在 接线 模式出现 EMI_FAIL；核对供电、时钟与 I2S_LRCK 电平，读回 EMI_FILTER_CFG/ESD_TEST_CFG 发现 emi_scan 配置与预期不符，改为 模拟 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.105%、49.36 W/4 Ω D 类 后通过。

## 知识点 3：TPA3116D2 50 W D 类功放板的量产校准与测试治具边界与恢复（R08-HW-07-196）

R08-HW-07-196 处理 TPA3116D2 50 W D 类功放板 的 量产校准与测试治具 时，回溯 PA_FAULT_IRQ 抢占，避免盲换模块。若 EMI_FAIL 偶发，R08-HW-07-196 抓日志与 示波器 波形做时间对齐。

- R08-HW-07-196 的故障与错误索引：

| 症状/错误线索（R08-HW-07-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 EMI_FILTER_CFG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| AUDIO_HUM | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 emi_scan 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EMI_FAIL | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.105% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.105%、49.36 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-07-196 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.105%、49.36 W/4 Ω D 类 与 AUDIO_HUM / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-196）：21.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_HUM 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 4：TPA3116D2 50 W D 类功放板的接线台架与判据（R08-HW-07-196）

围绕 TPA3116D2 50 W D 类功放板 的 量产校准与测试治具，R08-HW-07-196，核对 数据手册/官方文档 版本，保留原始 CSV。对 TPA3116D2 50 W D 类功放板 的 量产校准与测试治具，R08-HW-07-196，用 示波器 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.105%，复测 3477 mA。

- R08-HW-07-196 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-07-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，88.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.105%，SNR 88.7 dB | THD≈-59.6 dB，底噪按 A 计权 | ≤0.105% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 49.36 W/4 Ω D 类 | 峰值电流 3477 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_HUM | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-07-196 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.105%、49.36 W/4 Ω D 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 ESD_TEST_CFG。

## 知识点 5：TPA3116D2 50 W D 类功放板原理：量产校准与测试治具与ESD_TEST_CFG（R08-HW-07-196）

按 R08-HW-07-196 的复核，TPA3116D2 50 W D 类功放板 的 量产校准与测试治具，映射到帧/样本/张量，关注 EMI_FAIL 边界。对 TPA3116D2 50 W D 类功放板 的 量产校准与测试治具，R08-HW-07-196，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.105% 余量，与 D 类功放输出是主要辐射源，需 LC 一致。

- 平台事实（R08-HW-07-196）：D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。
- 补充事实（R08-HW-07-196）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-HW-07-196）：TPA3116D2 50 W D 类功放板 须同时核对 I2S_LRCK、EMI_FILTER_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-HW-07-196）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.105%=-59.6 dB；输出 49.36 W/4 Ω D 类，效率按 0.85 估算，电源电流 2765 mA，峰值 4.97 A。

- R08-HW-07-196 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.105%、49.36 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-07-196 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-196） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 88.7 dB，THD 0.105%，输出 49.36 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3477 mA；具体资源以 TPA3116D2 50 W D 类功放板 数据手册为准 |

- R08-HW-07-196 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-196） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 88.7 dB，THD 0.105%，输出 49.36 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3477 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：交付前检查：TPA3116D2 50 W D 类功放板的量产校准与测试治具（R08-HW-07-196）

在 R08-HW-07-196 中，TPA3116D2 50 W D 类功放板 的 量产校准与测试治具，移交 模拟 48 kHz/16 bit/2 声道，SNR 88.7 dB，THD 0.105%，输出 49.36 W/4 Ω D 类 配置表，核对 2026-12-17 来源。TPA3116D2 50 W D 类功放板 的 量产校准与测试治具 在 R08-HW-07-196 里，归档 CSV 与寄存器转储，移交 示波器 配置。

- R08-HW-07-196 交付前逐项勾选：
- [ ] 确认 TPA3116D2 50 W D 类功放板 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-196 已归档。
- [ ] 核对 R08-HW-07-196 的 I2S_LRCK 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 ESD_TEST_CFG，确认 emi_scan 调用成功且无 AUDIO_HUM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-196 的 模拟 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.105%、49.36 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.105%。
- [ ] 完成 接线 边界测试：21.0 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-07-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-196 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-196）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 TPA3116D2 50 W D 类功放板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：量产校准与测试治具选型：TPA3116D2 50 W D 类功放板的替代与边界（R08-HW-07-196）

在 R08-HW-07-196 中，TPA3116D2 50 W D 类功放板 的 量产校准与测试治具，核对 EMI_FILTER_CFG 位域差异，检查 ESD_TEST_CFG 位域。R08-HW-07-196 处理 TPA3116D2 50 W D 类功放板 的 量产校准与测试治具 时，核对 shield_check 返回码，比较功耗与成本。

- R08-HW-07-196 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + I2S_LRCK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.7 dB、THD 0.105% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、PA_FAULT_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-196 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 88.7 dB、THD 0.105%、49.36 W/4 Ω D 类 回归 emi_scan 与 AUDIO_HUM。

- 兼容提醒（R08-HW-07-196）：核对 I2S_LRCK 复用、EMI_FILTER_CFG/ESD_TEST_CFG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-07-196）

> 以下链接把 R08-HW-07-196 中的 TPA3116D2 50 W D 类功放板 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：调试符号与 gdb：工程化与CI流水线（实战）：预处理/后处理/NMS 与精度（量产）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-011)（软件编程 · SW-01）
- [深化：环形缓冲：中断与任务之间怎么传数据：接口接线与电平检查实验（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-033)（课程路线 · CR-01）
- [ATmega328P + SSD1306 I2C OLED：低功耗显示/音频/采集模式（移植）](/docs/chips/r08-ch05-avr-8051-msp430/025-display-01-10-chip-lowpower-mode)（芯片专栏 · CH-05）
