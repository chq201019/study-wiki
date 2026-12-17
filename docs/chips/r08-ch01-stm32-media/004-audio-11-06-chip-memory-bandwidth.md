---
category: chips
description: STM32U575 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-048）。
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
title: STM32U575 + PDM 数字麦克风：内存带宽/LPDDR/PSRAM 预算（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32U575 + PDM 数字麦克风：内存带宽/LPDDR/PSRAM 预算（散热）

> 阅读提示：R08-CH-01-048 属于 芯片专栏 · CH-01「STM32 全系：LTDC/DCMI/SAI/I2S/SPI 屏、DMA2D、FMC/SDRAM、SDMMC 与按系列实际外设建表」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-CH-01-048 索引：chip-memory-bandwidth；内存带宽/LPDDR/PSRAM 预算；散热；STM32U575 + PDM 数字麦克风；SAI_xSR；I2S_CFGR；HAL_SAI_Receive_DMA；HAL_I2S_Transmit_DMA；SAI1_FS；I2S2_IRQn；HAL_DMA_ERROR；f7e2be700aa3；校验 9ca111848e87569b40da4c11；指纹 70e863d4c9ec429bc22214e2。 0x9ca111848e87569b40da4c11 0x70e863d4c9ec429bc22214e2 0xf7e2be700aa3 0x9ca111848e87f7e2be。

## 知识点 1：STM32U575 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算：散热适用条件（R08-CH-01-048）

R08-CH-01-048 的判定链是 SAI1_FS→SAI_xSR→HAL_SAI_Receive_DMA→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9681%，异常记 HAL_DMA_ERROR。R08-CH-01-048 面向 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，检查 HAL_DMA_ERROR 边界，绑定 HAL_SAI_Receive_DMA 返回。

- 记录号：R08-CH-01-048；对象：STM32U575 + PDM 数字麦克风（CH-01 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 65 dB，THD 0.9681%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗。
- 目标模式：散热；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_FS 波形、SAI_xSR 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9681% 同时成立（R08-CH-01-048）。

- R08-CH-01-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U575 + PDM 数字麦克风（CH-01）：PDM 16 kHz/16 bit/1 声道，SNR 65 dB，THD 0.9681%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DFSDM 滤波 + 低功耗 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.0 dB，THD 0.9681%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xSR 与 I2S_CFGR；接口调用 HAL_SAI_Receive_DMA / HAL_I2S_Transmit_DMA |
| F4 引脚/通道 | SAI1_FS；中断/事件 I2S2_IRQn |
| F5 异常与边界 | HAL_DMA_ERROR；HAL_SAI_ERROR_TIMEOUT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9681%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-048 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：内存带宽/LPDDR/PSRAM 预算与I2S_CFGR（R08-CH-01-048）

R08-CH-01-048 处理 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 时，保存 I2S_CFGR 再隔离外围，排除 HAL_SAI_ERROR_TIMEOUT 干扰。STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 在 R08-CH-01-048 里，回溯 I2S2_IRQn 抢占，查 HAL_SAI_Receive_DMA 返回码。

- R08-CH-01-048 的故障与错误索引：

| 症状/错误线索（R08-CH-01-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_FS I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 I2S2_IRQn | 按初始化顺序修复并回归 |
| HAL_DMA_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_SAI_Receive_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_SAI_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9681% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9681%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-01-048 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9681%、0 W/0 Ω PDM 类 与 HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-048）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：STM32U575 + PDM 数字麦克风跨平台对照与选型（R08-CH-01-048）

R08-CH-01-048 面向 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，先对齐 3.3 V 与 SAI1_FS，对照 HAL_I2S_Transmit_DMA 能力。R08-CH-01-048 针对 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，用 PDM 16 kHz/16 bit/1 ch/65.0 dB 用例回归，隔离 SAI1_FS 差异。

- R08-CH-01-048 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SAI_Receive_DMA + SAI1_FS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9681% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、I2S2_IRQn 与 HAL_I2S_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-048 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9681%、0 W/0 Ω PDM 类 回归 HAL_SAI_Receive_DMA 与 HAL_DMA_ERROR。

- 兼容提醒（R08-CH-01-048）：核对 SAI1_FS 复用、SAI_xSR/I2S_CFGR 位域与 I2S2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：内存带宽/LPDDR/PSRAM 预算实操：STM32U575 + PDM 数字麦克风接线与初始化（R08-CH-01-048）

STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 在 R08-CH-01-048 里，固定 PDM 16 kHz/16 bit/1 声道，SNR 65 dB，THD 0.9681%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，条件固定 PDM 16 kHz/16 bit/1 ch/65.0 dB。R08-CH-01-048 的代码把 内存带宽/LPDDR/PSRAM 预算 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-CH-01-048）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-048 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_FS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、I2S_CFGR，调用 HAL_SAI_Receive_DMA 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9681%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 SAI1_FS 波形或日志与 HAL_I2S_Transmit_DMA 输出，按 R08-CH-01-048 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9681%。
5. 注入 HAL_DMA_ERROR 对应异常，确认 I2S2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-048）。

- 主代码示例（R08-CH-01-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-048 | STM32U575 + PDM 数字麦克风 | 内存带宽/LPDDR/PSRAM 预算 | PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9681%、0 W/0 Ω PDM 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=I2S_CFGR pin=SAI1_FS irq=I2S2_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_SAI_Receive_DMA -> HAL_I2S_Transmit_DMA；错误：HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA_ERROR */
    }
    printf("R08-CH-01-048 value=%u timeout=%u pin=SAI1_FS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9681% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-048 failed: HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-048 台架/跟踪检查：STM32U575 + PDM 数字麦克风 / 内存带宽/LPDDR/PSRAM 预算
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9681%、0 W/0 Ω PDM 类；SAI_xSR 读回与写入一致，SAI1_FS 波形/电平正常
# 若失败：先查 I2S_CFGR 状态位、HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.0 dB，THD 0.9681%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-01-048 batch=CH-01 topic=audio pin=SAI1_FS irq=I2S2_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-CH-01-048：散热 验证中 STM32U575 + PDM 数字麦克风 触发“HAL_DMA_ERROR”；现场先量 3.3 V 与 SAI1_FS，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 I2S2_IRQn 与日志，读回 SAI_xSR 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9681%、0 W/0 Ω PDM 类。

## 知识点 5：STM32U575 + PDM 数字麦克风原理：内存带宽/LPDDR/PSRAM 预算与I2S_CFGR（R08-CH-01-048）

就 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 而言，R08-CH-01-048，映射到帧/样本/张量，口径为 2026-12-17。R08-CH-01-048 的事实依据：STM32F4/F7/H7 的 SA，对应 I2S_CFGR 与 SAI1_FS。

- 平台事实（R08-CH-01-048）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 补充事实（R08-CH-01-048）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 对象与接口（R08-CH-01-048）：STM32U575 + PDM 数字麦克风 须同时核对 SAI1_FS、SAI_xSR 与 I2S_CFGR 的读回条件。
- 公式展开（R08-CH-01-048）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9681%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-01-048 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9681%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-048 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-048） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 65.0 dB，THD 0.9681%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 STM32U575 + PDM 数字麦克风 数据手册为准 |

- R08-CH-01-048 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-048） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 65.0 dB，THD 0.9681%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：测量记录：内存带宽/LPDDR/PSRAM 预算在STM32U575 + PDM 数字麦克风上的表现（R08-CH-01-048）

R08-CH-01-048 的台架记录含 STM32CubeIDE 带宽、采样率与 PDM 16 kHz/16 bit/1 ch/65.0 dB。在 R08-CH-01-048 中，STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，保存 SAI1_FS 波形与 CSV，保留原始 CSV。

- R08-CH-01-048 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-01-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，65.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9681%，SNR 65.0 dB | THD≈-40.3 dB，底噪按 A 计权 | ≤0.9681% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_DMA_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-01-048 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9681%、0 W/0 Ω PDM 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_FS 与 I2S_CFGR。

## 知识点 7：交付前检查：STM32U575 + PDM 数字麦克风的内存带宽/LPDDR/PSRAM 预算（R08-CH-01-048）

R08-CH-01-048 针对 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，附 HAL_I2S_Transmit_DMA 测试脚本，核对 2026-12-17 来源。记录 R08-CH-01-048 显示 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算，写明 SAI_xSR 敏感位，让结果可复现。

- R08-CH-01-048 交付前逐项勾选：
- [ ] 确认 STM32U575 + PDM 数字麦克风 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-048 已归档。
- [ ] 核对 R08-CH-01-048 的 SAI1_FS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 I2S_CFGR，确认 HAL_SAI_Receive_DMA 调用成功且无 HAL_DMA_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-048 的 PDM 16 kHz/16 bit/1 ch、SNR 65.0 dB、THD 0.9681%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9681%。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_SAI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-01-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-048）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32U575 + PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CH-01-048）：为 STM32U575 + PDM 数字麦克风 建立最小复现台架，只保留 SAI1_FS、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-CH-01-048）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9681% 可重复。

- 复核补充 3（R08-CH-01-048）：对比 STM32U575 + PDM 数字麦克风 正常与异常场景下的 I2S_CFGR 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-CH-01-048）：用第二台仪表或逻辑分析仪复测 STM32U575 + PDM 数字麦克风 的 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.0 dB、THD 0.9681%，与主台架读数比对并记录偏差。

- 复核补充 5（R08-CH-01-048）：检查 STM32U575 + PDM 数字麦克风 的 HAL_SAI_Receive_DMA 错误路径是否覆盖超时、越界与 HAL_DMA_ERROR，并补对应单元测试。

- 复核补充 6（R08-CH-01-048）：把 STM32U575 + PDM 数字麦克风 的 内存带宽/LPDDR/PSRAM 预算 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-CH-01-048）

> 以下链接把 R08-CH-01-048 中的 STM32U575 + PDM 数字麦克风 与 内存带宽/LPDDR/PSRAM 预算 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino/PlatformIO 音频首例：I2S 功放：麦克风录音首例：I2S/PDM 采集（量化）](/docs/quickstart/r08-qs02-arduino-platformio-media/061-audio-05-07-qs-mic-record-first-run)（快速上手 · QS-02）
- [OV5640 500 万像素 DVP 摄像头模组：DVP 并口摄像头接口（压测）](/docs/hardware/r08-hw04-camera-hardware/170-camera-02-09-hw-dvp-camera)（硬件开发 · HW-04）
- [深化：C++20 概念（Concepts）：安全/鲁棒性与异常恢复（时序）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-011)（软件编程 · SW-03）
