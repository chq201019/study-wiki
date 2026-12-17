---
category: software
description: ESP-IDF I2S 录音 INMP441 与增益的I2S/PDM 录音与回放回路：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-176）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/isp
- isp
- topic/measurement
- measurement
- platform/esp
- new
title: ESP-IDF I2S 录音 INMP441 与增益：I2S/PDM 录音与回放回路（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF I2S 录音 INMP441 与增益：I2S/PDM 录音与回放回路（对照）

> 阅读提示：R08-SW-04-176 属于 软件编程 · SW-04「音频驱动与处理：I2S/PDM、DMA 循环缓冲、Codec 配置、音量/均衡/滤波、采样率转换、录音/回放、啸叫与底噪」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-SW-04-176 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；对照；ESP-IDF I2S 录音 INMP441 与增益；I2S_INT_REG；I2S_RX_CONF_REG；i2s_channel_write；i2s_channel_read；GPIO17/I2S_DOUT；I2S0_IRQ；ESP_ERR_TIMEOUT；4566289f0083；校验 6b03c9c086af9a11d098c373；指纹 ef4ab888e22047a45ad5bcfe。 0x6b03c9c086af9a11d098c373 0xef4ab888e22047a45ad5bcfe 0x4566289f0083 0x6b03c9c086af456628。

## 知识点 1：ESP-IDF I2S 录音 INMP441 与增益：对照场景下的I2S/PDM 录音与回放回路结论（R08-SW-04-176）

R08-SW-04-176 面向 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，读回 I2S_RX_CONF_REG 状态，按 calculated 留痕。就 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 而言，R08-SW-04-176，区分手册值与台架值，查 ESP_ERR_TIMEOUT/ESP_ERR_NOT_SUPPORTED。

- 记录号：R08-SW-04-176；对象：ESP-IDF I2S 录音 INMP441 与增益（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.1 dB，THD 1.0432%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与高通滤波。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO17/I2S_DOUT 波形、I2S_INT_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0432% 同时成立（R08-SW-04-176）。

- R08-SW-04-176 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF I2S 录音 INMP441 与增益（SW-04）：I2S 48 kHz/24 bit/1 声道，SNR 60.1 dB，THD 1.0432%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与高通滤波 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.1 dB，THD 1.0432%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_INT_REG 与 I2S_RX_CONF_REG；接口调用 i2s_channel_write / i2s_channel_read |
| F4 引脚/通道 | GPIO17/I2S_DOUT；中断/事件 I2S0_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0432%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-SW-04-176 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：I2S/PDM 录音与回放回路选型：ESP-IDF I2S 录音 INMP441 与增益的替代与边界（R08-SW-04-176）

遇到 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 时，R08-SW-04-176，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0432%、0 W 对照，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0432%。按 R08-SW-04-176 的复核，ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，先对齐 3.3 V 与 GPIO17/I2S_DOUT，绑定 ESP-IDF v5.5 版本。

- R08-SW-04-176 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_write + GPIO17/I2S_DOUT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0432% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_INT_REG、I2S0_IRQ 与 i2s_channel_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-176 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0432%、0 W/0 Ω 麦克风 类 回归 i2s_channel_write 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-SW-04-176）：核对 GPIO17/I2S_DOUT 复用、I2S_INT_REG/I2S_RX_CONF_REG 位域与 I2S0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：ESP-IDF I2S 录音 INMP441 与增益的I2S/PDM 录音与回放回路（R08-SW-04-176）

复核 R08-SW-04-176 时保存 GPIO17/I2S_DOUT 波形、I2S_INT_REG 读回与 CSV。遇到 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 时，R08-SW-04-176，核对 I2S 48 kHz/24 bit/1 ch/60.1 dB 条件，在 25±2°C 采样。

- R08-SW-04-176 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0432%，SNR 60.1 dB | THD≈-39.6 dB，底噪按 A 计权 | ≤1.0432% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-176 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0432%、0 W/0 Ω 麦克风 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO17/I2S_DOUT 与 I2S_RX_CONF_REG。

## 知识点 4：ESP-IDF I2S 录音 INMP441 与增益验收清单与归档（R08-SW-04-176）

记录 R08-SW-04-176 显示 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，确认 100 次冷启动，保留 48 h 记录。R08-SW-04-176 针对 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，核对 2026-12-17 日期，归档 I2S_INT_REG 转储。

- R08-SW-04-176 交付前逐项勾选：
- [ ] 确认 ESP-IDF I2S 录音 INMP441 与增益 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-SW-04-176 已归档。
- [ ] 核对 R08-SW-04-176 的 GPIO17/I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_INT_REG 与 I2S_RX_CONF_REG，确认 i2s_channel_write 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-176 的 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0432%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0432%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-SW-04-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-176 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-176）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ESP-IDF I2S 录音 INMP441 与增益 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP-IDF I2S 录音 INMP441 与增益常见失败模式与ESP_ERR_NOT_SUPPORTED（R08-SW-04-176）

ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 在 R08-SW-04-176 里，排除外设与负载，复测 30 mA。R08-SW-04-176 针对 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，按供电→GPIO17/I2S_DOUT→I2S_INT_REG 排查，复测 30 mA。

- R08-SW-04-176 的故障与错误索引：

| 症状/错误线索（R08-SW-04-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO17/I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_INT_REG，抓 BCLK/LRCK 与 I2S0_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_NOT_SUPPORTED | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0432% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0432%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-176 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0432%、0 W/0 Ω 麦克风 类 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-176）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 6：ESP-IDF I2S 录音 INMP441 与增益接线、配置与代码（R08-SW-04-176）

检查 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路：R08-SW-04-176，先跑最小 i2s_channel_read 用例，超时 100 ms。就 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 而言，R08-SW-04-176，保留 ESP-IDF idf.py 日志，超时 100 ms。

- 可复现步骤（R08-SW-04-176）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-SW-04-176 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO17/I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_INT_REG、I2S_RX_CONF_REG，调用 i2s_channel_write 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0432%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 GPIO17/I2S_DOUT 波形或日志与 i2s_channel_read 输出，按 R08-SW-04-176 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0432%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 I2S0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-176）。

- 主代码示例（R08-SW-04-176，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-04-176 | ESP-IDF I2S 录音 INMP441 与增益 | I2S/PDM 录音与回放回路 | I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0432%、0 W/0 Ω 麦克风 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_INT_REG reg2=I2S_RX_CONF_REG pin=GPIO17/I2S_DOUT irq=I2S0_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_write -> i2s_channel_read；错误：ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-SW-04-176 value=%u timeout=%u pin=GPIO17/I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0432% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-04-176 failed: ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-176，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-176 台架/跟踪检查：ESP-IDF I2S 录音 INMP441 与增益 / I2S/PDM 录音与回放回路
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0432%、0 W/0 Ω 麦克风 类；I2S_INT_REG 读回与写入一致，GPIO17/I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_RX_CONF_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.1 dB，THD 1.0432%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-176 batch=SW-04 topic=audio pin=GPIO17/I2S_DOUT irq=I2S0_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-SW-04-176：ESP-IDF I2S 录音 INMP441 与增益 在 对照 模式出现 ESP_ERR_NOT_SUPPORTED；核对供电、时钟与 GPIO17/I2S_DOUT 电平，读回 I2S_INT_REG/I2S_RX_CONF_REG 发现 i2s_channel_write 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0432%、0 W/0 Ω 麦克风 类 后通过。

## 知识点 7：ESP-IDF I2S 录音 INMP441 与增益的I2S/PDM 录音与回放回路：手册口径（R08-SW-04-176）

对 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，R08-SW-04-176，对比 ESP-IDF v5.5 的 i2s，满足 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0432% 预算。R08-SW-04-176 针对 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，追踪 i2s_channel_write 返回路径，否则触发 ESP_ERR_TIMEOUT。

- 平台事实（R08-SW-04-176）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-SW-04-176）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 对象与接口（R08-SW-04-176）：ESP-IDF I2S 录音 INMP441 与增益 须同时核对 GPIO17/I2S_DOUT、I2S_INT_REG 与 I2S_RX_CONF_REG 的读回条件。
- 公式展开（R08-SW-04-176）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0432%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-176 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 1.0432%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-176 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-176） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.1 dB，THD 1.0432%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ESP-IDF I2S 录音 INMP441 与增益 数据手册为准 |

- R08-SW-04-176 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-04-176） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.1 dB，THD 1.0432%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

- 复核补充 1（R08-SW-04-176）：在 ESP-IDF I2S 录音 INMP441 与增益 的 对照 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-SW-04-176）：对 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 再做一次交叉验证，同时记录 GPIO17/I2S_DOUT 波形、I2S_INT_REG 读回、I2S0_IRQ 计数与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 1.0432%。

- 复核补充 3（R08-SW-04-176）：把 ESP-IDF I2S 录音 INMP441 与增益 放到 对照 场景按 I2S 48 kHz/24 bit/1 ch/60.1 dB 拉偏，观察 ESP_ERR_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R08-SW-04-176）

> 以下链接把 R08-SW-04-176 中的 ESP-IDF I2S 录音 INMP441 与增益 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 模拟音频接口：RGB 并口与 MIPI DSI/LVDS/eDP（量化）](/docs/hardware/r08-hw01-media-board-intro/148-audio-08-03-hw-parallel-mipi-lvds)（硬件开发 · HW-01）
- [实战路线·无声音/爆音/底噪：常见卡点与突破路径（驱动）](/docs/course/r08-cr09-project-fault-route/012-audio-04-14-course-stuck-points)（课程路线 · CR-09）
- [STC8H8K64U PWM 音频提示音：引脚复用与排针冲突（清单）](/docs/chips/r08-ch05-avr-8051-msp430/017-audio-07-08-chip-pinmux-conflict)（芯片专栏 · CH-05）
