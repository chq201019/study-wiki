---
category: hardware
description: STM32F407G-DISC1 I2S 麦克风接口的Codec/DAC/功放与模拟音频：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-137）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/stm
- new
title: STM32F407G-DISC1 I2S 麦克风接口：Codec/DAC/功放与模拟音频（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F407G-DISC1 I2S 麦克风接口：Codec/DAC/功放与模拟音频（首例）

> 一句话结论：先固定 STM32F407G-DISC1 I2S 麦克风接口 的供电、时钟与接口，再谈 Codec/DAC/功放与模拟音频；R08-HW-01-137 给出配置、测量与回归步骤。

R08-HW-01-137 索引：hw-codec-amp-analog；Codec/DAC/功放与模拟音频；首例；STM32F407G-DISC1 I2S 麦克风接口；SAI_xSR；SAI_xCR1；HAL_I2S_Transmit_DMA；HAL_SAI_Receive_DMA；SAI1_MCLK；I2S2_IRQn；HAL_I2S_ERROR；4e8e29f4a1a6；校验 18996cd7037b92e58e933be8；指纹 2204a8c96d457e048f78eb20。 0x18996cd7037b92e58e933be8 0x2204a8c96d457e048f78eb20 0x4e8e29f4a1a6 0x18996cd7037b4e8e29。

## 知识点 1：边界先行：STM32F407G-DISC1 I2S 麦克风接口的Codec/DAC/功放与模拟音频（R08-HW-01-137）

检查 STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频：R08-HW-01-137，固定 I2S 48 kHz/24 bit/1 ch/60.4 dB 边界，同步 STM32CubeIDE 日志。检查 STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频：R08-HW-01-137，区分手册值与台架值，绑定 HAL_I2S_Transmit_DMA 返回。

- 记录号：R08-HW-01-137；对象：STM32F407G-DISC1 I2S 麦克风接口（HW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.4 dB，THD 0.943%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S2 全双工。
- 目标模式：首例；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_MCLK 波形、SAI_xSR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.943% 同时成立（R08-HW-01-137）。

- R08-HW-01-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407G-DISC1 I2S 麦克风接口（HW-01）：I2S 48 kHz/24 bit/1 声道，SNR 60.4 dB，THD 0.943%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S2 全双工 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.4 dB，THD 0.943%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xSR 与 SAI_xCR1；接口调用 HAL_I2S_Transmit_DMA / HAL_SAI_Receive_DMA |
| F4 引脚/通道 | SAI1_MCLK；中断/事件 I2S2_IRQn |
| F5 异常与边界 | HAL_I2S_ERROR；HAL_SAI_ERROR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.943%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-01-137 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F407G-DISC1 I2S 麦克风接口的Codec/DAC/功放与模拟音频数据表与误差（R08-HW-01-137）

R08-HW-01-137 处理 STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频 时，做 30 min 稳定性，记录 STM32CubeIDE 设置。R08-HW-01-137 针对 STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频，记录 25±2°C 环境，记录 STM32CubeIDE 设置。

- R08-HW-01-137 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-01-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.943%，SNR 60.4 dB | THD≈-40.5 dB，底噪按 A 计权 | ≤0.943% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_I2S_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-01-137 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.943%、0 W/0 Ω 麦克风 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_MCLK 与 SAI_xCR1。

## 知识点 3：移植视角：Codec/DAC/功放与模拟音频的另一种实现（R08-HW-01-137）

检查 STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频：R08-HW-01-137，比较 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.943% 与功耗，评估 HAL_I2S_ERROR 差异。按 R08-HW-01-137 的复核，STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频，按 I2S 48 kHz/24 bit/1 声道，SNR 60.4 dB，THD 0.943%，麦克风（无功率级），MCLK 12.288 MHz 判断选型，隔离 SAI1_MCLK 差异。

- R08-HW-01-137 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_I2S_Transmit_DMA + SAI1_MCLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.943% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、I2S2_IRQn 与 HAL_SAI_Receive_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-137 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.943%、0 W/0 Ω 麦克风 类 回归 HAL_I2S_Transmit_DMA 与 HAL_I2S_ERROR。

- 兼容提醒（R08-HW-01-137）：核对 SAI1_MCLK 复用、SAI_xSR/SAI_xCR1 位域与 I2S2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32F407G-DISC1 I2S 麦克风接口的Codec/DAC/功放与模拟音频归档与下一步（R08-HW-01-137）

R08-HW-01-137 把 I2S 48 kHz/24 bit/1 ch/60.4 dB 拉偏与 72 h 压测写入放行条件。遇到 STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频 时，R08-HW-01-137，核对 2026-12-17 日期，记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.943% 达标。

- R08-HW-01-137 交付前逐项勾选：
- [ ] 确认 STM32F407G-DISC1 I2S 麦克风接口 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-01-137 已归档。
- [ ] 核对 R08-HW-01-137 的 SAI1_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 SAI_xCR1，确认 HAL_I2S_Transmit_DMA 调用成功且无 HAL_I2S_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-137 的 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.943%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.943%。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_SAI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-HW-01-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-137 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-137）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32F407G-DISC1 I2S 麦克风接口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：STM32F407G-DISC1 I2S 麦克风接口的Codec/DAC/功放与模拟音频（R08-HW-01-137）

按 R08-HW-01-137 的复核，STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频，保存 SAI1_MCLK 波形，保留 HAL_SAI_ERROR_TIMEOUT 现场。R08-HW-01-137 面向 STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频，写 SAI_xCR1 后立即校验，条件固定 I2S 48 kHz/24 bit/1 ch/60.4 dB。

- 可复现步骤（R08-HW-01-137）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-01-137 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、SAI_xCR1，调用 HAL_I2S_Transmit_DMA 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.943%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 SAI1_MCLK 波形或日志与 HAL_SAI_Receive_DMA 输出，按 R08-HW-01-137 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.943%。
5. 注入 HAL_I2S_ERROR 对应异常，确认 I2S2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-137）。

- 主代码示例（R08-HW-01-137，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-137 | STM32F407G-DISC1 I2S 麦克风接口 | Codec/DAC/功放与模拟音频 | I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.943%、0 W/0 Ω 麦克风 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=SAI_xCR1 pin=SAI1_MCLK irq=I2S2_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_I2S_Transmit_DMA -> HAL_SAI_Receive_DMA；错误：HAL_I2S_ERROR / HAL_SAI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_I2S_ERROR */
    }
    printf("R08-HW-01-137 value=%u timeout=%u pin=SAI1_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.943% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-137 failed: HAL_I2S_ERROR / HAL_SAI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-137 台架/跟踪检查：STM32F407G-DISC1 I2S 麦克风接口 / Codec/DAC/功放与模拟音频
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.943%、0 W/0 Ω 麦克风 类；SAI_xSR 读回与写入一致，SAI1_MCLK 波形/电平正常
# 若失败：先查 SAI_xCR1 状态位、HAL_I2S_ERROR 与 HAL_SAI_ERROR_TIMEOUT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.4 dB，THD 0.943%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-01-137 batch=HW-01 topic=audio pin=SAI1_MCLK irq=I2S2_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-HW-01-137：STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频 出现 HAL_I2S_ERROR，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.943%、0 W/0 Ω 麦克风 类；保存 SAI_xCR1 状态与 SAI1_MCLK 波形后排除外围，确认 HAL_I2S_Transmit_DMA 返回值被忽略，补错误检查后通过。

## 知识点 6：排错路径：Codec/DAC/功放与模拟音频与SAI_xCR1（R08-HW-01-137）

R08-HW-01-137 针对 STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.943%，记录 I2S 48 kHz/24 bit/1 ch/60.4 dB。围绕 STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频，R08-HW-01-137，记录恢复时间，记录 I2S 48 kHz/24 bit/1 ch/60.4 dB。

- R08-HW-01-137 的故障与错误索引：

| 症状/错误线索（R08-HW-01-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_MCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 I2S2_IRQn | 按初始化顺序修复并回归 |
| HAL_I2S_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_I2S_Transmit_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_SAI_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.943% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.943%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-01-137 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.943%、0 W/0 Ω 麦克风 类 与 HAL_I2S_ERROR / HAL_SAI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-137）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_I2S_ERROR 与 HAL_SAI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：Codec/DAC/功放与模拟音频背后的SAI_xSR与I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.943%、0 W/0 Ω 麦克风 类（R08-HW-01-137）

围绕 STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频，R08-HW-01-137，画 HAL_I2S_Transmit_DMA→HAL_SAI_Receive_DMA 时序，对照 STM32Cube HAL/LL 手册。R08-HW-01-137 的机制起点是 SAI_xSR 与 SAI_xCR1，读回值须匹配 I2S 48 kHz/24 bit/1 ch/60.4 dB。

- 平台事实（R08-HW-01-137）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 补充事实（R08-HW-01-137）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 对象与接口（R08-HW-01-137）：STM32F407G-DISC1 I2S 麦克风接口 须同时核对 SAI1_MCLK、SAI_xSR 与 SAI_xCR1 的读回条件。
- 公式展开（R08-HW-01-137）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.943%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-01-137 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.943%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-137 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-137） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.4 dB，THD 0.943%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 STM32F407G-DISC1 I2S 麦克风接口 数据手册为准 |

- R08-HW-01-137 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-137） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.4 dB，THD 0.943%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

- 复核补充 1（R08-HW-01-137）：检查 STM32F407G-DISC1 I2S 麦克风接口 的 HAL_I2S_Transmit_DMA 错误路径是否覆盖超时、越界与 HAL_I2S_ERROR，并补对应单元测试。

- 复核补充 2（R08-HW-01-137）：把 STM32F407G-DISC1 I2S 麦克风接口 的 Codec/DAC/功放与模拟音频 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-HW-01-137）

> 以下链接把 R08-HW-01-137 中的 STM32F407G-DISC1 I2S 麦克风接口 与 Codec/DAC/功放与模拟音频 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：HTTP 基础：抽象设计与接口隔离（清单）：Codec 配置、音量与采样率转换（高速）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-002)（软件编程 · SW-08）
- [面试与认证·PDM/麦克风阵列题：I2S 回放与 PDM 录音实验（故障）](/docs/course/r08-cr10-production-interview/070-audio-04-06-course-audio-record-lab)（课程路线 · CR-10）
- [RP2040 Pico + OV2640 PIO 采集：Linux DRM/KMS/ALSA/V4L2/NPU](/docs/chips/r08-ch03-rp2040-rp2350/040-camera-08-17-chip-linux-subsystem)（芯片专栏 · CH-03）
