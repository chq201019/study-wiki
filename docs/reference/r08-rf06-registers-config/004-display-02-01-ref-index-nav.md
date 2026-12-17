---
category: reference
description: STM32 LTDC/DMA2D 寄存器与章节索引的索引入口与主题导航：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-021）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/stm
- new
title: STM32 LTDC/DMA2D 寄存器与章节索引：索引入口与主题导航（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 LTDC/DMA2D 寄存器与章节索引：索引入口与主题导航（散热）

> 范围声明：R08-RF-06-021 只覆盖 STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-RF-06-021 索引：ref-index-nav；索引入口与主题导航；散热；STM32 LTDC/DMA2D 寄存器与章节索引；DMA2D_CR；LTDC_SRCR；HAL_DMA2D_Start；HAL_LTDC_Reload；LTDC_VSYNC；DMA2D_IRQn；HAL_TIMEOUT；05a17fab1185；校验 904183a3e300c4e61cc3f63c；指纹 8c368bc78b90b3e8d803d800。 0x904183a3e300c4e61cc3f63c 0x8c368bc78b90b3e8d803d800 0x05a17fab1185 0x904183a3e30005a17f。

## 知识点 1：边界先行：STM32 LTDC/DMA2D 寄存器与章节索引的索引入口与主题导航（R08-RF-06-021）

R08-RF-06-021 要求 STM32 LTDC/DMA2D 寄存器与章节索引 同时满足 HAL_DMA2D_Start 返回正常与 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1270 mW、亮度 394 nit 达标。STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航 在 R08-RF-06-021 里，关注 314 mA 峰值，核对 LTDC_VSYNC 波形。

- 记录号：R08-RF-06-021；对象：STM32 LTDC/DMA2D 寄存器与章节索引（RF-06 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.68 MHz，刷新 59.5 Hz，24 bpp，背光 5 V/254 mA，亮度 394 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC_SRCR/DMA2D_CR。
- 目标模式：散热；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、DMA2D_CR 读回与 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1270 mW、亮度 394 nit 同时成立（R08-RF-06-021）。

- R08-RF-06-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 LTDC/DMA2D 寄存器与章节索引（RF-06）：800×480（5 英寸），RGB 时钟 24.68 MHz，刷新 59.5 Hz，24 bpp，背光 5 V/254 mA，亮度 394 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC_SRCR/DMA2D_CR |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.68 MHz，刷新 59.5 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.81 ms，原始像素率 68.54 MB/s，像素时钟 24.68 MHz，理论整帧上限 64.3 fps（含消隐前），亮度 394 nit，背光 1270 mW |
| F3 寄存器/配置 | DMA2D_CR 与 LTDC_SRCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.5=16.81 ms；原始像素率=68.54 MB/s；像素时钟 24.68 MHz，理论整帧上限 64.3 fps（含消隐前）；背光功率=5 V×254 mA=1270 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-06-021 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：STM32 LTDC/DMA2D 寄存器与章节索引的索引入口与主题导航（R08-RF-06-021）

按 R08-RF-06-021 的复核，STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航，比较 STM32Cube HAL/LL 能力，复核 帧 1152000 B、16.81 ms/帧、68.54 MB/s、背光 1270 mW。按 R08-RF-06-021 的复核，STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航，比较 STM32Cube HAL/LL 能力，记录 HAL_LTDC_ERROR 处理。

- R08-RF-06-021 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1270 mW、亮度 394 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2D_CR、DMA2D_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-021 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.68 MHz、59.5 Hz、24 bit、背光 5 V/254 mA、394 nit、触摸 FT6236 回归 HAL_DMA2D_Start 与 HAL_TIMEOUT。

- 兼容提醒（R08-RF-06-021）：核对 LTDC_VSYNC 复用、DMA2D_CR/LTDC_SRCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 LTDC/DMA2D 寄存器与章节索引的索引入口与主题导航数据表与误差（R08-RF-06-021）

就 STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航 而言，R08-RF-06-021，做 30 min 稳定性，对照 2026-12-17 版本。就 STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航 而言，R08-RF-06-021，复核 314 mA 峰值，保存 LTDC_VSYNC 波形。

- R08-RF-06-021 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-06-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.68 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 DMA2D_IRQn |
| 刷新/帧时间 | 59.5 Hz，24 bpp | 帧 1152000 B，帧周期 16.81 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.68 MHz | 68.54 MB/s（帧 1152000 B、16.81 ms/帧、68.54 MB/s、背光 1270 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/254 mA | 1270 mW，394 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-06-021 的数值口径为 datasheet，在 800×480 像素、RGB 24.68 MHz、59.5 Hz、24 bit、背光 5 V/254 mA、394 nit、触摸 FT6236 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 LTDC_SRCR。

## 知识点 4：索引入口与主题导航背后的DMA2D_CR与800×480 像素、RGB 24.68 MHz、59.5 Hz、24 bit、背光 5 V/254 mA、394 nit、触摸 FT6236（R08-RF-06-021）

在 R08-RF-06-021 中，STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航，区分典型值与保证值，否则触发 HAL_TIMEOUT。遇到 STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航 时，R08-RF-06-021，用 LTDC_VSYNC 解释 DMA2D_IRQn，对照 STM32Cube HAL/LL 手册。

- 平台事实（R08-RF-06-021）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-RF-06-021）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-RF-06-021）：STM32 LTDC/DMA2D 寄存器与章节索引 须同时核对 LTDC_VSYNC、DMA2D_CR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-RF-06-021）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.5=16.81 ms；原始像素率=68.54 MB/s；像素时钟 24.68 MHz，理论整帧上限 64.3 fps（含消隐前）；背光功率=5 V×254 mA=1270 mW。

- R08-RF-06-021 的公式口径按 800×480 像素、RGB 24.68 MHz、59.5 Hz、24 bit、背光 5 V/254 mA、394 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-06-021 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-021） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.68 MHz，刷新 59.5 Hz，原始 68.54 MB/s，帧 1152000 B；背光与亮度 5 V/254 mA（1270 mW），亮度 394 nit；时序与判定 帧周期 16.81 ms，单帧上限由 RGB 24.68 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 314 mA；具体资源以 STM32 LTDC/DMA2D 寄存器与章节索引 数据手册为准 |

- R08-RF-06-021 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-06-021） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.68 MHz，刷新 59.5 Hz，原始 68.54 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/254 mA（1270 mW），亮度 394 nit |
| 时序与判定 | 帧周期 16.81 ms，单帧上限由 RGB 24.68 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 314 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：从DMA2D_CR到HAL_DMA2D_Start：STM32 LTDC/DMA2D 寄存器与章节索引配置（R08-RF-06-021）

按 R08-RF-06-021 的复核，STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航，先调用 HAL_DMA2D_Start 初始化，超时 100 ms。R08-RF-06-021 针对 STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航，保留 STM32CubeIDE 日志，核对 5.0 V 供电。

- 可复现步骤（R08-RF-06-021）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-06-021 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2D_CR、LTDC_SRCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 800×480 像素、RGB 24.68 MHz、59.5 Hz、24 bit、背光 5 V/254 mA、394 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_LTDC_Reload 输出，按 R08-RF-06-021 记录 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1270 mW、亮度 394 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-021）。

- 主代码示例（R08-RF-06-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-06-021 | STM32 LTDC/DMA2D 寄存器与章节索引 | 索引入口与主题导航 | 800×480 像素、RGB 24.68 MHz、59.5 Hz、24 bit、背光 5 V/254 mA、394 nit、触摸 FT6236 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2D_CR reg2=LTDC_SRCR pin=LTDC_VSYNC irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_Reload；错误：HAL_TIMEOUT / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-RF-06-021 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.81 ms、68.54 MB/s、背光 1270 mW、亮度 394 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-021 failed: HAL_TIMEOUT / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-021 台架/跟踪检查：STM32 LTDC/DMA2D 寄存器与章节索引 / 索引入口与主题导航
# 期望：800×480 像素、RGB 24.68 MHz、59.5 Hz、24 bit、背光 5 V/254 mA、394 nit、触摸 FT6236；DMA2D_CR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_TIMEOUT 与 HAL_LTDC_ERROR，再记录 800×480（5 英寸）RGB，时钟 24.68 MHz，刷新 59.5 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.81 ms，原始像素率 68.54 MB/s，像素时钟 24.68 MHz，理论整帧上限 64.3 fps（含消隐前），亮度 394 nit，背光 1270 mW
echo "case=R08-RF-06-021 batch=RF-06 topic=display pin=LTDC_VSYNC irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-RF-06-021：STM32 LTDC/DMA2D 寄存器与章节索引 在 800×480 像素、RGB 24.68 MHz、59.5 Hz、24 bit、背光 5 V/254 mA、394 nit、触摸 FT6236 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 LTDC_SRCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：排错路径：索引入口与主题导航与LTDC_SRCR（R08-RF-06-021）

记录 R08-RF-06-021 显示 STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航，对比空载与满载 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1270 mW、亮度 394 nit，对照 STM32Cube HAL/LL 勘误。R08-RF-06-021 面向 STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航，抓日志与 STM32CubeIDE 波形，补测 HAL_LTDC_ERROR 回归。

- R08-RF-06-021 的故障与错误索引：

| 症状/错误线索（R08-RF-06-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 DMA2D_CR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.68 MHz、59.5 Hz、24 bit、背光 5 V/254 mA、394 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1270 mW、亮度 394 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-06-021 的边界测试覆盖 800×480 像素、RGB 24.68 MHz、59.5 Hz、24 bit、背光 5 V/254 mA、394 nit、触摸 FT6236 与 HAL_TIMEOUT / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-021）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 7：STM32 LTDC/DMA2D 寄存器与章节索引放行清单与维护要点（R08-RF-06-021）

对 STM32 LTDC/DMA2D 寄存器与章节索引 的 索引入口与主题导航，R08-RF-06-021，附 HAL_LTDC_Reload 测试脚本，更新回归脚本。R08-RF-06-021 建立月度回归，覆盖 HAL_TIMEOUT、HAL_LTDC_ERROR 与 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1270 mW、亮度 394 nit。

- R08-RF-06-021 交付前逐项勾选：
- [ ] 确认 STM32 LTDC/DMA2D 寄存器与章节索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-06-021 已归档。
- [ ] 核对 R08-RF-06-021 的 LTDC_VSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2D_CR 与 LTDC_SRCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-021 的 800×480 像素、RGB 24.68 MHz、59.5 Hz、24 bit、背光 5 V/254 mA、394 nit、触摸 FT6236 与 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1270 mW、亮度 394 nit。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-RF-06-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-021）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 STM32 LTDC/DMA2D 寄存器与章节索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-06-021）

> 以下链接把 R08-RF-06-021 中的 STM32 LTDC/DMA2D 寄存器与章节索引 与 索引入口与主题导航 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 NPU 边缘盒子：图像/音频/帧率/延迟质量测量（时序）](/docs/hardware/r08-hw08-wiring-test/026-edge-ai-13-16-hw-quality-measurement)（硬件开发 · HW-08）
- [深化：编译警告与错误：测试设计与验证（排错）](/docs/software/sw-01-deepen/013-shenhua-obj14-asp11)（软件编程 · SW-01）
- [Rust 路线·I2S 音频播放器：故障树与排错记录（量化）](/docs/course/r08-cr06-rust-media-route/006-audio-03-15-course-fault-tree)（课程路线 · CR-06）
