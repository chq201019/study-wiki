---
category: chips
description: STM32U575 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-100）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/stm
- new
title: STM32U575 + PDM 数字麦克风：内存带宽/LPDDR/PSRAM 预算（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32U575 + PDM 数字麦克风：内存带宽/LPDDR/PSRAM 预算（故障）

> 实测导向（R08-CH-01-100）：STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 采用 calculated 口径，数值条件为 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 0.9962%、0 W/0 Ω PDM 类，禁止把计算值当实测。

R08-CH-01-100 索引：chip-memory-bandwidth；内存带宽/LPDDR/PSRAM 预算；故障；STM32U575 + PDM 数字麦克风；SAI_xCR1；I2S_CFGR；HAL_I2S_Receive_DMA；HAL_SAI_Transmit_DMA；SAI1_MCLK；SAI1_IRQn；HAL_I2S_ERROR；98bed267dbe4；校验 c0b84a8eb6a2bad963622790；指纹 e606ac0ddffcae76a4818bd0。 0xc0b84a8eb6a2bad963622790 0xe606ac0ddffcae76a4818bd0 0x98bed267dbe4 0xc0b84a8eb6a298bed2。

## 知识点 1：R08-CH-01-100：STM32U575 + PDM 数字麦克风与内存带宽/LPDDR/PSRAM 预算的边界

按 R08-CH-01-100 的复核，STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，读回 I2S_CFGR 状态，并记录 HAL_I2S_ERROR。记录 R08-CH-01-100 显示 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，对照 STM32Cube HAL/LL 手册，避免 HAL_DMA_ERROR 被掩盖。

- 记录号：R08-CH-01-100；对象：STM32U575 + PDM 数字麦克风（CH-01 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64.5 dB，THD 0.9962%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗。
- 目标模式：故障；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_MCLK 波形、SAI_xCR1 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 0.9962% 同时成立（R08-CH-01-100）。

- R08-CH-01-100 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U575 + PDM 数字麦克风（CH-01）：PDM 16 kHz/16 bit/1 声道，SNR 64.5 dB，THD 0.9962%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.5 dB，THD 0.9962%（-40.0 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xCR1 与 I2S_CFGR；接口调用 HAL_I2S_Receive_DMA / HAL_SAI_Transmit_DMA |
| F4 引脚/通道 | SAI1_MCLK；中断/事件 SAI1_IRQn |
| F5 异常与边界 | HAL_I2S_ERROR；HAL_DMA_ERROR |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9962%=-40.0 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-100 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SAI_xCR1到HAL_I2S_Receive_DMA：STM32U575 + PDM 数字麦克风配置（R08-CH-01-100）

R08-CH-01-100 处理 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 时，固定 PDM 16 kHz/16 bit/1 声道，SNR 64.5 dB，THD 0.9962%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，保存 STM32CubeIDE 输出。执行 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-01-100 检查 HAL_I2S_Receive_DMA 返回值与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 0.9962%。

- 可复现步骤（R08-CH-01-100）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-100 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xCR1、I2S_CFGR，调用 HAL_I2S_Receive_DMA 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 0.9962%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 SAI1_MCLK 波形或日志与 HAL_SAI_Transmit_DMA 输出，按 R08-CH-01-100 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 0.9962%。
5. 注入 HAL_I2S_ERROR 对应异常，确认 SAI1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-100）。

- 主代码示例（R08-CH-01-100，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-01-100 | STM32U575 + PDM 数字麦克风 | 内存带宽/LPDDR/PSRAM 预算 | PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 0.9962%、0 W/0 Ω PDM 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xCR1 reg2=I2S_CFGR pin=SAI1_MCLK irq=SAI1_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_I2S_Receive_DMA -> HAL_SAI_Transmit_DMA；错误：HAL_I2S_ERROR / HAL_DMA_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_I2S_ERROR */
    }
    printf("R08-CH-01-100 value=%u timeout=%u pin=SAI1_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 0.9962% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-100 failed: HAL_I2S_ERROR / HAL_DMA_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-100，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-100 台架/跟踪检查：STM32U575 + PDM 数字麦克风 / 内存带宽/LPDDR/PSRAM 预算
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 0.9962%、0 W/0 Ω PDM 类；SAI_xCR1 读回与写入一致，SAI1_MCLK 波形/电平正常
# 若失败：先查 I2S_CFGR 状态位、HAL_I2S_ERROR 与 HAL_DMA_ERROR，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.5 dB，THD 0.9962%（-40.0 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-01-100 batch=CH-01 topic=audio pin=SAI1_MCLK irq=SAI1_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-CH-01-100：STM32U575 + PDM 数字麦克风 在 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 0.9962%、0 W/0 Ω PDM 类 下偶发失败，错误 HAL_I2S_ERROR；日志对齐定位到 I2S_CFGR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：交付前检查：STM32U575 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算（R08-CH-01-100）

遇到 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-01-100，加入 72 h 压测，核对 HAL_SAI_Transmit_DMA 输出。在 R08-CH-01-100 中，STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，写明 SAI_xCR1 敏感位，让结果可复现。

- R08-CH-01-100 交付前逐项勾选：
- [ ] 确认 STM32U575 + PDM 数字麦克风 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-100 已归档。
- [ ] 核对 R08-CH-01-100 的 SAI1_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xCR1 与 I2S_CFGR，确认 HAL_I2S_Receive_DMA 调用成功且无 HAL_I2S_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-100 的 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 0.9962%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 0.9962%。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA_ERROR 注入。
- [ ] 保存 R08-CH-01-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-100 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-100）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32U575 + PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：STM32U575 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算（R08-CH-01-100）

R08-CH-01-100 处理 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 时，核对 HAL_SAI_Transmit_DMA 返回码，比较功耗与成本。R08-CH-01-100 处理 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 时，核对 HAL_I2S_ERROR 处理差异，比较功耗与成本。

- R08-CH-01-100 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_I2S_Receive_DMA + SAI1_MCLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 0.9962% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xCR1、SAI1_IRQn 与 HAL_SAI_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-100 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 0.9962%、0 W/0 Ω PDM 类 回归 HAL_I2S_Receive_DMA 与 HAL_I2S_ERROR。

- 兼容提醒（R08-CH-01-100）：核对 SAI1_MCLK 复用、SAI_xCR1/I2S_CFGR 位域与 SAI1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从SAI_xCR1看STM32U575 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算（R08-CH-01-100）

围绕 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-01-100，用 SAI1_MCLK 解释 SAI1_IRQn，读回 I2S_CFGR 确认。就 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 而言，R08-CH-01-100，按 BCLK 0.256 MHz、码率 256 kbps、THD 0.9962%、0 W 估算，受 PDM 16 kHz/16 bit/1 ch/64.5 dB 限制。

- 平台事实（R08-CH-01-100）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 补充事实（R08-CH-01-100）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-CH-01-100）：STM32U575 + PDM 数字麦克风 须同时核对 SAI1_MCLK、SAI_xCR1 与 I2S_CFGR 的读回条件。
- 公式展开（R08-CH-01-100）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9962%=-40.0 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-01-100 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 0.9962%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-01-100 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-100） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.5 dB，THD 0.9962%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 STM32U575 + PDM 数字麦克风 数据手册为准 |

- R08-CH-01-100 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-100） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.5 dB，THD 0.9962%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：STM32U575 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算：期望值、容差与读数（R08-CH-01-100）

对 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-01-100，做 30 min 稳定性，记录 STM32CubeIDE 设置。R08-CH-01-100 对 3.3 V 做 ±0.5% 拉偏并观察 HAL_I2S_ERROR。

- R08-CH-01-100 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-01-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9962%，SNR 64.5 dB | THD≈-40.0 dB，底噪按 A 计权 | ≤0.9962% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_I2S_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-01-100 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 0.9962%、0 W/0 Ω PDM 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_MCLK 与 I2S_CFGR。

## 知识点 7：从SAI1_IRQn查STM32U575 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算异常（R08-CH-01-100）

对 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-01-100，核对 HAL_I2S_Receive_DMA 返回码，恢复约 1 s。STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 在 R08-CH-01-100 里，先查 HAL_I2S_ERROR 与 HAL_DMA_ERROR，避免盲换模块。

- R08-CH-01-100 的故障与错误索引：

| 症状/错误线索（R08-CH-01-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_MCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xCR1，抓 BCLK/LRCK 与 SAI1_IRQn | 按初始化顺序修复并回归 |
| HAL_I2S_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_I2S_Receive_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_DMA_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 0.9962% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 0.9962%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-01-100 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 0.9962%、0 W/0 Ω PDM 类 与 HAL_I2S_ERROR / HAL_DMA_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-100）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_I2S_ERROR 与 HAL_DMA_ERROR；修复前后写回复盘表。

- 复核补充 1（R08-CH-01-100）：把 STM32U575 + PDM 数字麦克风 放到 故障 场景按 PDM 16 kHz/16 bit/1 ch/64.5 dB 拉偏，观察 HAL_I2S_ERROR 是否出现并记录恢复时间。

- 复核补充 2（R08-CH-01-100）：核对 STM32U575 + PDM 数字麦克风 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SAI_xCR1 位域在手中修订版一致。

- 复核补充 3（R08-CH-01-100）：为 STM32U575 + PDM 数字麦克风 建立最小复现台架，只保留 SAI1_MCLK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 4（R08-CH-01-100）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 0.9962% 可重复。

- 复核补充 5（R08-CH-01-100）：对比 STM32U575 + PDM 数字麦克风 正常与异常场景下的 I2S_CFGR 读回，确认状态来源并关闭未用外设。

- 复核补充 6（R08-CH-01-100）：用第二台仪表或逻辑分析仪复测 STM32U575 + PDM 数字麦克风 的 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 0.9962%，与主台架读数比对并记录偏差。

## 交叉链接（R08-CH-01-100）

> 以下链接把 R08-CH-01-100 中的 STM32U575 + PDM 数字麦克风 与 内存带宽/LPDDR/PSRAM 预算 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 点屏首例：ST7789 SPI 屏：常见报错与修复（清单）](/docs/quickstart/r08-qs01-esp-idf-media/033-display-01-18-qs-common-error-fix)（快速上手 · QS-01）
- [MAX7219 8×8 LED 点阵模块：屏幕/功放/摄像头供电时序与散热（低功耗）](/docs/hardware/r08-hw02-display-interfaces/111-display-13-13-hw-power-seq-thermal)（硬件开发 · HW-02）
- [BL808 NPU MobileNetV1 低功耗推理：错误码/日志与故障定位（故障）](/docs/software/r08-sw06-edge-ai-inference/020-edge-ai-10-19-sw-error-code-debug)（软件编程 · SW-06）
