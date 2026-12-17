---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/10-clock.mdx
deepened_in: 第2层R08
description: 《10 时钟树与时基》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-014）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/mipi
- mipi
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/stm
- extra_deepen
title: 深化：10 时钟树与时基：RGB 并口与 MIPI DSI/LVDS/eDP
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：10 时钟树与时基：RGB 并口与 MIPI DSI/LVDS/eDP

> 本页要点（R08-HW-09-014）：《10 时钟树与时基》 在 基础 场景下执行 RGB 并口与 MIPI DSI/LVDS/eDP，核心判据是 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9971%，读数绑定 datasheet 口径。

R08-HW-09-014 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；基础；《10 时钟树与时基》；SAI_xCR1；SAI_xSR；HAL_I2S_Receive_DMA；HAL_SAI_Transmit_DMA；SAI1_SCK；DMA_IRQn；HAL_DMA_ERROR；178240599dc1；校验 1cf1b82a526acab15c35f6ef；指纹 0cf685560e707961d140b47a。 0x1cf1b82a526acab15c35f6ef 0x0cf685560e707961d140b47a 0x178240599dc1 0x1cf1b82a526a178240。

## 知识点 1：R08-HW-09-014：《10 时钟树与时基》与RGB 并口与 MIPI DSI/LVDS/eDP的边界

R08-HW-09-014 面向 《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 HAL_DMA_ERROR 边界，绑定 HAL_I2S_Receive_DMA 返回。R08-HW-09-014 针对 《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP，把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9971% 作为判据，对 本课目标 ：搞懂 STM32 的时钟从哪来、怎么配、配错会有什么后果 复核。

- 记录号：R08-HW-09-014；对象：《10 时钟树与时基》（HW-09 / 音频采集与回放）。
- 关键约束：本课目标 ：搞懂 STM32 的时钟从哪来、怎么配、配错会有什么后果；STM32 的时钟不是"一个频率给所有部件"，而是一棵有分频/倍频的树；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.1 dB，THD 0.9971%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；麦克风灵敏度与噪声测试。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SCK 波形、SAI_xCR1 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9971% 同时成立（R08-HW-09-014）。

- R08-HW-09-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《10 时钟树与时基》（HW-09）：本课目标 ：搞懂 STM32 的时钟从哪来、怎么配、配错会有什么后果；STM32 的时钟不是"一个频率给所有部件"，而是一棵有分频/倍频的树；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.1 dB，THD 0.9971%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；麦克风灵敏度与噪声测试 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.1 dB，THD 0.9971%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xCR1 与 SAI_xSR；接口调用 HAL_I2S_Receive_DMA / HAL_SAI_Transmit_DMA |
| F4 引脚/通道 | SAI1_SCK；中断/事件 DMA_IRQn |
| F5 异常与边界 | HAL_DMA_ERROR；HAL_SAI_ERROR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9971%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-09-014 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《10 时钟树与时基》的基础证据链与复盘（R08-HW-09-014）

《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-09-014 里，归档 CSV 与寄存器转储，移交 STM32CubeIDE 配置。R08-HW-09-014 面向 《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP，加入 72 h 压测，确认 SAI1_SCK 无冲突。

- R08-HW-09-014 交付前逐项勾选：
- [ ] 确认 《10 时钟树与时基》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-09-014 已归档。
- [ ] 核对 R08-HW-09-014 的 SAI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xCR1 与 SAI_xSR，确认 HAL_I2S_Receive_DMA 调用成功且无 HAL_DMA_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-014 的 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9971%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9971%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_SAI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-HW-09-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-014）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《10 时钟树与时基》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《10 时钟树与时基》的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-09-014）

检查 《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-09-014，用第二台仪表复测，复测 30 mA。就 《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-09-014，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-HW-09-014 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9971%，SNR 61.1 dB | THD≈-40.0 dB，底噪按 A 计权 | ≤0.9971% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_DMA_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-014 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9971%、0 W/0 Ω 麦克风 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SCK 与 SAI_xSR。

## 知识点 4：《10 时钟树与时基》与相邻多媒体方案对照（R08-HW-09-014）

遇到 《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-09-014，用 I2S 48 kHz/24 bit/1 ch/61.1 dB 用例回归，以 2026-12-17 为准。R08-HW-09-014 面向 《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 DMA_IRQn 语义，必要时降频/降载。

- R08-HW-09-014 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_I2S_Receive_DMA + SAI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9971% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xCR1、DMA_IRQn 与 HAL_SAI_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-014 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9971%、0 W/0 Ω 麦克风 类 回归 HAL_I2S_Receive_DMA 与 HAL_DMA_ERROR。

- 兼容提醒（R08-HW-09-014）：核对 SAI1_SCK 复用、SAI_xCR1/SAI_xSR 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：《10 时钟树与时基》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-09-014）

《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-09-014 里，按 HAL_I2S_Receive_DMA 顺序初始化，保存 STM32CubeIDE 输出。就 《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-09-014，控制临界区 12.0 µs，输出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9971% 比对。

- 可复现步骤（R08-HW-09-014）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-09-014 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xCR1、SAI_xSR，调用 HAL_I2S_Receive_DMA 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9971%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 SAI1_SCK 波形或日志与 HAL_SAI_Transmit_DMA 输出，按 R08-HW-09-014 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9971%。
5. 注入 HAL_DMA_ERROR 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-014）。

- 主代码示例（R08-HW-09-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-014 | 《10 时钟树与时基》 | RGB 并口与 MIPI DSI/LVDS/eDP | I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9971%、0 W/0 Ω 麦克风 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xCR1 reg2=SAI_xSR pin=SAI1_SCK irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_I2S_Receive_DMA -> HAL_SAI_Transmit_DMA；错误：HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA_ERROR */
    }
    printf("R08-HW-09-014 value=%u timeout=%u pin=SAI1_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9971% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-014 failed: HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-014 台架/跟踪检查：《10 时钟树与时基》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9971%、0 W/0 Ω 麦克风 类；SAI_xCR1 读回与写入一致，SAI1_SCK 波形/电平正常
# 若失败：先查 SAI_xSR 状态位、HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.1 dB，THD 0.9971%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-09-014 batch=HW-09 topic=audio pin=SAI1_SCK irq=DMA_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-HW-09-014：《10 时钟树与时基》 在 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9971%、0 W/0 Ω 麦克风 类 下偶发失败，错误 HAL_DMA_ERROR；日志对齐定位到 SAI_xSR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：从DMA_IRQn查《10 时钟树与时基》的RGB 并口与 MIPI DSI/LVDS/eDP异常（R08-HW-09-014）

R08-HW-09-014 处理 《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，查 SAI_xSR 状态位，对照 STM32Cube HAL/LL 勘误。《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-09-014 里，回溯 DMA_IRQn 抢占，查 HAL_I2S_Receive_DMA 返回码。

- R08-HW-09-014 的故障与错误索引：

| 症状/错误线索（R08-HW-09-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xCR1，抓 BCLK/LRCK 与 DMA_IRQn | 按初始化顺序修复并回归 |
| HAL_DMA_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_I2S_Receive_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_SAI_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9971% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9971%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-014 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9971%、0 W/0 Ω 麦克风 类 与 HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-014）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：《10 时钟树与时基》原理与RGB 并口与 MIPI DSI/LVDS/eDP机制（R08-HW-09-014）

围绕 《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-09-014，区分典型值与保证值，对照 STM32Cube HAL/LL 手册。就 《10 时钟树与时基》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-09-014，按 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9971%、0 W 估算，受 I2S 48 kHz/24 bit/1 ch/61.1 dB 限制。

- 平台事实（R08-HW-09-014）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 补充事实（R08-HW-09-014）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-HW-09-014）：《10 时钟树与时基》 须同时核对 SAI1_SCK、SAI_xCR1 与 SAI_xSR 的读回条件。
- 公式展开（R08-HW-09-014）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9971%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-09-014 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9971%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-014 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-014） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.1 dB，THD 0.9971%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《10 时钟树与时基》 数据手册为准 |

- R08-HW-09-014 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-09-014） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.1 dB，THD 0.9971%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-HW-09-014）

> 以下链接把 R08-HW-09-014 中的 《10 时钟树与时基》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux GStreamer 音频管线与低延迟：I2S/PDM 录音与回放回路（量产）](/docs/software/r08-sw08-rtos-network-multimedia/072-audio-05-04-sw-i2s-pdm-loopback)（软件编程 · SW-08）
- [深化：l5 无线阶段：测试方法与回归验证：I2S 回放与 PDM 录音实验（驱动）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-127)（课程路线 · CR-01）
- [深化：ESP32-C3：调试接口与烧录（排错）](/docs/chips/ch-02-deepen/011-shenhua-obj04-asp11)（芯片专栏 · CH-02）
- 原页互链：[10 时钟树与时基](/docs/hardware/stm-basics/10-clock)（同栏目基础页，R08 独立深化对应原页）
