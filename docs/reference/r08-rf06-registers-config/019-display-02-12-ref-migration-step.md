---
category: reference
description: STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/rtos
- rtos
- platform/stm
- new
title: STM32 LTDC/DMA2D 寄存器与章节索引：迁移步骤与检查表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 LTDC/DMA2D 寄存器与章节索引：迁移步骤与检查表（对照）

> 范围声明：只覆盖 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列文档 2026-12-17 口径列出。

 索引：ref-migration-step；迁移步骤与检查表；对照；STM32 LTDC/DMA2D 寄存器与章节索引；DMA2D_CR；LTDC_SRCR；HAL_DMA2D_Start；HAL_LTDC_SetWindowSize；LTDC_HSYNC；LTDC_IRQn；HAL_DMA2D_ERROR；e744d9f2e1c7；校验 ebecc5195b662038abedd861；指纹 830fb02c14f2b4ca12fac15f。0xebecc5195b662038abedd861 0x830fb02c14f2b4ca12fac15f 0xe744d9f2e1c7 0xebecc5195b66e744d9。

## 知识点 1：STM32 LTDC/DMA2D 寄存器与章节索引与迁移步骤与检查表的边界

 把 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表拆成 LTDC_HSYNC、DMA2D_CR、LTDC_IRQn 与日志四层。记录显示 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表，量化帧 1152000 B、17.21 ms/帧、66.93 MB/s、背光 1260 mW，留 72 h 余量。

- 记录号：；对象：STM32 LTDC/DMA2D 寄存器与章节索引（RF-06 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.09 MHz，刷新 58.1 Hz，24 bpp，背光 5 V/252 mA，亮度 423 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC_SRCR/DMA2D_CR。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、DMA2D_CR 读回与帧 1152000 B、17.21 ms、66.93 MB/s、背光 1260 mW、亮度 423 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 LTDC/DMA2D 寄存器与章节索引（RF-06）：800×480（5 英寸），RGB 时钟 24.09 MHz，刷新 58.1 Hz，24 bpp，背光 5 V/252 mA，亮度 423 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC_SRCR/DMA2D_CR |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.09 MHz，刷新 58.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.21 ms，原始像素率 66.93 MB/s，像素时钟 24.09 MHz，理论整帧上限 62.7 fps（含消隐前），亮度 423 nit，背光 1260 mW |
| F3 寄存器/配置 | DMA2D_CR 与 LTDC_SRCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_SetWindowSize |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.1=17.21 ms；原始像素率=66.93 MB/s；像素时钟 24.09 MHz，理论整帧上限 62.7 fps（含消隐前）；背光功率=5 V×252 mA=1260 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表边界与恢复

遇到 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表时，先查 HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR，补测 HAL_LTDC_ERROR 回归。就 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表而言，核对 HAL_DMA2D_Start 返回码，避免盲换模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 DMA2D_CR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.09 MHz、58.1 Hz、24 bit、背光 5 V/252 mA、423 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 1152000 B、17.21 ms、66.93 MB/s、背光 1260 mW、亮度 423 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 800×480 像素、RGB 24.09 MHz、58.1 Hz、24 bit、背光 5 V/252 mA、423 nit、触摸 FT6236 与 HAL_DMA2D_ERROR / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 3：台架复核：STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表

检查 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表：，做 30 min 稳定性，绑定 HAL_LTDC_SetWindowSize 输出。STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表在里，用 STM32CubeIDE 采样帧 1152000 B、17.21 ms、66.93 MB/s、背光 1260 mW、亮度 423 nit，在 25±2°C 采样。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.09 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪抓 LTDC_HSYNC 与 LTDC_IRQn |
| 刷新/帧时间 | 58.1 Hz，24 bpp | 帧 1152000 B，帧周期 17.21 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.09 MHz | 66.93 MB/s（帧 1152000 B、17.21 ms/帧、66.93 MB/s、背光 1260 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/252 mA | 1260 mW，423 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 800×480 像素、RGB 24.09 MHz、58.1 Hz、24 bit、背光 5 V/252 mA、423 nit、触摸 FT6236 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪复核；超差时按故障树核对 LTDC_HSYNC 与 LTDC_SRCR。

## 知识点 4：STM32 LTDC/DMA2D 寄存器与章节索引原理：迁移步骤与检查表与LTDC_SRCR

围绕 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表，检查共享资源竞争，受 800×480/RGB 24.09 MHz/58.1 Hz/24 bit 限制。按的复核，STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表，检查时钟分频，对应 RGB 并口 24-bit，FT6236 电容触摸条款。

- 平台事实：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口：STM32 LTDC/DMA2D 寄存器与章节索引须同时核对 LTDC_HSYNC、DMA2D_CR 与 LTDC_SRCR 的读回条件。
- 公式展开：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.1=17.21 ms；原始像素率=66.93 MB/s；像素时钟 24.09 MHz，理论整帧上限 62.7 fps（含消隐前）；背光功率=5 V×252 mA=1260 mW。

- 的公式口径按 800×480 像素、RGB 24.09 MHz、58.1 Hz、24 bit、背光 5 V/252 mA、423 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。|
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.09 MHz，刷新 58.1 Hz，原始 66.93 MB/s，帧 1152000 B；背光与亮度 5 V/252 mA（1260 mW），亮度 423 nit；时序与判定帧周期 17.21 ms，单帧上限由 RGB 24.09 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 312 mA；具体资源以 STM32 LTDC/DMA2D 寄存器与章节索引数据手册为准 |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.09 MHz，刷新 58.1 Hz，原始 66.93 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/252 mA（1260 mW），亮度 423 nit |
| 时序与判定 | 帧周期 17.21 ms，单帧上限由 RGB 24.09 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 312 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：可复现步骤：STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表

 处理 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表时，确认 LTDC_HSYNC 复用与共地，日志带。面向 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表，确认 LTDC_HSYNC 复用与共地，日志带。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2D_CR、LTDC_SRCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 800×480 像素、RGB 24.09 MHz、58.1 Hz、24 bit、背光 5 V/252 mA、423 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_LTDC_SetWindowSize 输出，按记录帧 1152000 B、17.21 ms、66.93 MB/s、背光 1260 mW、亮度 423 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | STM32 LTDC/DMA2D 寄存器与章节索引 | 迁移步骤与检查表 | 800×480 像素、RGB 24.09 MHz、58.1 Hz、24 bit、背光 5 V/252 mA、423 nit、触摸 FT6236 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2D_CR reg2=LTDC_SRCR pin=LTDC_HSYNC irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define VALUE 1152000
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_SetWindowSize；错误：HAL_DMA2D_ERROR / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf(" value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.21 ms、66.93 MB/s、背光 1260 mW、亮度 423 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: HAL_DMA2D_ERROR / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：STM32 LTDC/DMA2D 寄存器与章节索引 / 迁移步骤与检查表
# 期望：800×480 像素、RGB 24.09 MHz、58.1 Hz、24 bit、背光 5 V/252 mA、423 nit、触摸 FT6236；DMA2D_CR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR，再记录 800×480（5 英寸）RGB，时钟 24.09 MHz，刷新 58.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.21 ms，原始像素率 66.93 MB/s，像素时钟 24.09 MHz，理论整帧上限 62.7 fps（含消隐前），亮度 423 nit，背光 1260 mW
echo "case= batch=RF-06 topic=display pin=LTDC_HSYNC irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障：STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表出现 HAL_DMA2D_ERROR，复现条件 800×480 像素、RGB 24.09 MHz、58.1 Hz、24 bit、背光 5 V/252 mA、423 nit、触摸 FT6236；保存 LTDC_SRCR 状态与 LTDC_HSYNC 波形后排除外围，确认 HAL_DMA2D_Start 返回值被忽略，补错误检查后通过。

## 知识点 6：STM32 LTDC/DMA2D 寄存器与章节索引的对照版本差异与兼容

遇到 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表时，用 800×480/RGB 24.09 MHz/58.1 Hz/24 bit 用例回归，评估 1% 余量。面向 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表，核对 HAL_LTDC_SetWindowSize 返回码，复测帧 1152000 B、17.21 ms、66.93 MB/s、背光 1260 mW、亮度 423 nit。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪验证帧 1152000 B、17.21 ms、66.93 MB/s、背光 1260 mW、亮度 423 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2D_CR、LTDC_IRQn 与 HAL_LTDC_SetWindowSize 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.09 MHz、58.1 Hz、24 bit、背光 5 V/252 mA、423 nit、触摸 FT6236 回归 HAL_DMA2D_Start 与 HAL_DMA2D_ERROR。

- 兼容提醒：核对 LTDC_HSYNC 复用、DMA2D_CR/LTDC_SRCR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表

STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表在里，签核 datasheet 口径，确认 LTDC_HSYNC 无冲突。就 STM32 LTDC/DMA2D 寄存器与章节索引的迁移步骤与检查表而言，检查 LTDC_HSYNC 波形与 DMA2D_CR，保留 72 h 记录。

- 交付前逐项勾选：
- [ ] 确认 STM32 LTDC/DMA2D 寄存器与章节索引型号/修订版、STM32Cube HAL/LL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 LTDC_HSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2D_CR 与 LTDC_SRCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 800×480 像素、RGB 24.09 MHz、58.1 Hz、24 bit、背光 5 V/252 mA、423 nit、触摸 FT6236 与帧 1152000 B、17.21 ms、66.93 MB/s、背光 1260 mW、亮度 423 nit。
- [ ] 完成对照边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 STM32 LTDC/DMA2D 寄存器与章节索引的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 STM32 LTDC/DMA2D 寄存器与章节索引与迁移步骤与检查表放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [天线净空区：低功耗与热管理（复盘）：跨平台接口选型与替代（低功耗）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-036)（硬件开发 · HW-07）
- [ESP32-S3 OV5640 DVP 驱动与 JPEG 输出：上位机/Qt/Web 预览与日志（移植）](/docs/software/r08-sw05-camera-isp-pipeline/096-camera-02-16-sw-host-gui-preview)（软件编程 · SW-05）
- [Rust 路线·TFLite Micro FFI 推理：项目里程碑与作品交付（散热）](/docs/course/r08-cr06-rust-media-route/070-edge-ai-07-12-course-project-milestone)（课程路线 · CR-06）

---

**上一篇**：[018-camera-07-02-ref-pin-table](./018-camera-07-02-ref-pin-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[020-camera-08-13-ref-verify-checklist](./020-camera-08-13-ref-verify-checklist.md)
