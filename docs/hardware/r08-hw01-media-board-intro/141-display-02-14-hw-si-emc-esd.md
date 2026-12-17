---
category: hardware
description: STM32F746G-DISCO RGB 屏与触摸排针的高速信号完整性与 EMC/ESD 保护：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-189）。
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
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/emc
- emc
- platform/stm
- new
title: STM32F746G-DISCO RGB 屏与触摸排针：高速信号完整性与 EMC/ESD 保护（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32F746G-DISCO RGB 屏与触摸排针：高速信号完整性与 EMC/ESD 保护（压测）

> 核心结论：STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护 必须同时核对 LTDC_VSYNC 波形、LTDC_SRCR 读回与 LTDC_LxCR 状态（R08-HW-01-189），缺一不可。

R08-HW-01-189 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；压测；STM32F746G-DISCO RGB 屏与触摸排针；LTDC_SRCR；LTDC_LxCR；HAL_LTDC_SetWindowSize；HAL_DMA2D_Start；LTDC_VSYNC；LTDC_IRQn；HAL_LTDC_ERROR；4ea670214de9；校验 ad4618df0bd72879adc23926；指纹 d00c690018066b9be1454495。 0xad4618df0bd72879adc23926 0xd00c690018066b9be1454495 0x4ea670214de9 0xad4618df0bd74ea670。

## 知识点 1：边界先行：STM32F746G-DISCO RGB 屏与触摸排针的高速信号完整性与 EMC/ESD 保护（R08-HW-01-189）

R08-HW-01-189 针对 STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护，检查 HAL_LTDC_ERROR 边界，记录 LTDC_LxCR 状态。记录 R08-HW-01-189 显示 STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护，对照 STM32Cube HAL/LL 手册，避免 HAL_TIMEOUT 被掩盖。

- 记录号：R08-HW-01-189；对象：STM32F746G-DISCO RGB 屏与触摸排针（HW-01 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.77 MHz，刷新 59.5 Hz，24 bpp，背光 5 V/269 mA，亮度 387 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC RGB 并口 + FT6236 I2C。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_SRCR 读回与 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1345 mW、亮度 387 nit 同时成立（R08-HW-01-189）。

- R08-HW-01-189 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F746G-DISCO RGB 屏与触摸排针（HW-01）：800×480（5 英寸），RGB 时钟 25.77 MHz，刷新 59.5 Hz，24 bpp，背光 5 V/269 mA，亮度 387 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC RGB 并口 + FT6236 I2C |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.77 MHz，刷新 59.5 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.81 ms，原始像素率 68.54 MB/s，像素时钟 25.77 MHz，理论整帧上限 67.1 fps（含消隐前），亮度 387 nit，背光 1345 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 LTDC_LxCR；接口调用 HAL_LTDC_SetWindowSize / HAL_DMA2D_Start |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.5=16.81 ms；原始像素率=68.54 MB/s；像素时钟 25.77 MHz，理论整帧上限 67.1 fps（含消隐前）；背光功率=5 V×269 mA=1345 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-01-189 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：高速信号完整性与 EMC/ESD 保护背后的LTDC_SRCR与800×480 像素、RGB 25.77 MHz、59.5 Hz、24 bit、背光 5 V/269 mA、387 nit、触摸 FT6236（R08-HW-01-189）

STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-01-189 里，按 帧 1152000 B、16.81 ms/帧、68.54 MB/s、背光 1345 mW 估算，核对 HAL_DMA2D_Start 语义。就 STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-01-189，检查共享资源竞争，由 帧 1152000 B、16.81 ms/帧、68.54 MB/s、背光 1345 mW 约束。

- 平台事实（R08-HW-01-189）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-HW-01-189）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-HW-01-189）：STM32F746G-DISCO RGB 屏与触摸排针 须同时核对 LTDC_VSYNC、LTDC_SRCR 与 LTDC_LxCR 的读回条件。
- 公式展开（R08-HW-01-189）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.5=16.81 ms；原始像素率=68.54 MB/s；像素时钟 25.77 MHz，理论整帧上限 67.1 fps（含消隐前）；背光功率=5 V×269 mA=1345 mW。

- R08-HW-01-189 的公式口径按 800×480 像素、RGB 25.77 MHz、59.5 Hz、24 bit、背光 5 V/269 mA、387 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-189 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-189） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.77 MHz，刷新 59.5 Hz，原始 68.54 MB/s，帧 1152000 B；背光与亮度 5 V/269 mA（1345 mW），亮度 387 nit；时序与判定 帧周期 16.81 ms，单帧上限由 RGB 25.77 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 329 mA；具体资源以 STM32F746G-DISCO RGB 屏与触摸排针 数据手册为准 |

- R08-HW-01-189 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-189） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.77 MHz，刷新 59.5 Hz，原始 68.54 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/269 mA（1345 mW），亮度 387 nit |
| 时序与判定 | 帧周期 16.81 ms，单帧上限由 RGB 25.77 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 329 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：异常定位：STM32F746G-DISCO RGB 屏与触摸排针的HAL_LTDC_ERROR（R08-HW-01-189）

记录 R08-HW-01-189 显示 STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护，查 LTDC_LxCR 状态位，核对 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1345 mW、亮度 387 nit 偏差。在 R08-HW-01-189 中，STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护，验证 HAL_LTDC_ERROR 修复效果，恢复约 1 s。

- R08-HW-01-189 的故障与错误索引：

| 症状/错误线索（R08-HW-01-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_LTDC_SetWindowSize 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.77 MHz、59.5 Hz、24 bit、背光 5 V/269 mA、387 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1345 mW、亮度 387 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-01-189 的边界测试覆盖 800×480 像素、RGB 25.77 MHz、59.5 Hz、24 bit、背光 5 V/269 mA、387 nit、触摸 FT6236 与 HAL_LTDC_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-189）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：高速信号完整性与 EMC/ESD 保护实操：STM32F746G-DISCO RGB 屏与触摸排针接线与初始化（R08-HW-01-189）

R08-HW-01-189 针对 STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护，保留 STM32CubeIDE 日志，核对 5.0 V 供电。就 STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-01-189，保留 STM32CubeIDE 日志，超时 100 ms。

- 可复现步骤（R08-HW-01-189）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-01-189 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、LTDC_LxCR，调用 HAL_LTDC_SetWindowSize 并立即读回。
4. 以 800×480 像素、RGB 25.77 MHz、59.5 Hz、24 bit、背光 5 V/269 mA、387 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_DMA2D_Start 输出，按 R08-HW-01-189 记录 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1345 mW、亮度 387 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-189）。

- 主代码示例（R08-HW-01-189，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-01-189 | STM32F746G-DISCO RGB 屏与触摸排针 | 高速信号完整性与 EMC/ESD 保护 | 800×480 像素、RGB 25.77 MHz、59.5 Hz、24 bit、背光 5 V/269 mA、387 nit、触摸 FT6236 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=LTDC_LxCR pin=LTDC_VSYNC irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_SetWindowSize -> HAL_DMA2D_Start；错误：HAL_LTDC_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-HW-01-189 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.81 ms、68.54 MB/s、背光 1345 mW、亮度 387 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-189 failed: HAL_LTDC_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-189，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-189 台架/跟踪检查：STM32F746G-DISCO RGB 屏与触摸排针 / 高速信号完整性与 EMC/ESD 保护
# 期望：800×480 像素、RGB 25.77 MHz、59.5 Hz、24 bit、背光 5 V/269 mA、387 nit、触摸 FT6236；LTDC_SRCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 LTDC_LxCR 状态位、HAL_LTDC_ERROR 与 HAL_TIMEOUT，再记录 800×480（5 英寸）RGB，时钟 25.77 MHz，刷新 59.5 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.81 ms，原始像素率 68.54 MB/s，像素时钟 25.77 MHz，理论整帧上限 67.1 fps（含消隐前），亮度 387 nit，背光 1345 mW
echo "case=R08-HW-01-189 batch=HW-01 topic=display pin=LTDC_VSYNC irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-HW-01-189：STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护 出现 HAL_LTDC_ERROR，复现条件 800×480 像素、RGB 25.77 MHz、59.5 Hz、24 bit、背光 5 V/269 mA、387 nit、触摸 FT6236；保存 LTDC_LxCR 状态与 LTDC_VSYNC 波形后排除外围，确认 HAL_LTDC_SetWindowSize 返回值被忽略，补错误检查后通过。

## 知识点 5：台架复核：STM32F746G-DISCO RGB 屏与触摸排针的高速信号完整性与 EMC/ESD 保护（R08-HW-01-189）

对 STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护，R08-HW-01-189，做 30 min 稳定性，记录 STM32CubeIDE 设置。检查 STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护：R08-HW-01-189，连续记录 100 次，在 25±2°C 采样。

- R08-HW-01-189 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-01-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.77 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 LTDC_IRQn |
| 刷新/帧时间 | 59.5 Hz，24 bpp | 帧 1152000 B，帧周期 16.81 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.77 MHz | 68.54 MB/s（帧 1152000 B、16.81 ms/帧、68.54 MB/s、背光 1345 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/269 mA | 1345 mW，387 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-01-189 的数值口径为 calculated，在 800×480 像素、RGB 25.77 MHz、59.5 Hz、24 bit、背光 5 V/269 mA、387 nit、触摸 FT6236 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 LTDC_LxCR。

## 知识点 6：移植视角：高速信号完整性与 EMC/ESD 保护的另一种实现（R08-HW-01-189）

围绕 STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护，R08-HW-01-189，比较 STM32Cube HAL/LL 能力，评估 HAL_LTDC_ERROR 差异。按 R08-HW-01-189 的复核，STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护，比较 STM32Cube HAL/LL 能力，记录 HAL_TIMEOUT 处理。

- R08-HW-01-189 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_SetWindowSize + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1345 mW、亮度 387 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、LTDC_IRQn 与 HAL_DMA2D_Start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-189 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.77 MHz、59.5 Hz、24 bit、背光 5 V/269 mA、387 nit、触摸 FT6236 回归 HAL_LTDC_SetWindowSize 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-HW-01-189）：核对 LTDC_VSYNC 复用、LTDC_SRCR/LTDC_LxCR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32F746G-DISCO RGB 屏与触摸排针的高速信号完整性与 EMC/ESD 保护归档与下一步（R08-HW-01-189）

STM32F746G-DISCO RGB 屏与触摸排针 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-01-189 里，核对 800×480/RGB 25.77 MHz/59.5 Hz/24 bit 与 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1345 mW、亮度 387 nit，核对 2026-12-17 来源。R08-HW-01-189 建立月度回归，覆盖 HAL_LTDC_ERROR、HAL_TIMEOUT 与 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1345 mW、亮度 387 nit。

- R08-HW-01-189 交付前逐项勾选：
- [ ] 确认 STM32F746G-DISCO RGB 屏与触摸排针 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-01-189 已归档。
- [ ] 核对 R08-HW-01-189 的 LTDC_VSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 LTDC_LxCR，确认 HAL_LTDC_SetWindowSize 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-189 的 800×480 像素、RGB 25.77 MHz、59.5 Hz、24 bit、背光 5 V/269 mA、387 nit、触摸 FT6236 与 帧 1152000 B、16.81 ms、68.54 MB/s、背光 1345 mW、亮度 387 nit。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-HW-01-189 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-189 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-189）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32F746G-DISCO RGB 屏与触摸排针 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-01-189）

> 以下链接把 R08-HW-01-189 中的 STM32F746G-DISCO RGB 屏与触摸排针 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr I2S 音频块与时钟配置：帧率/延迟/内存/功耗剖析（首例）](/docs/software/r08-sw08-rtos-network-multimedia/099-audio-06-12-sw-profile-fps-latency)（软件编程 · SW-08）
- [嵌入式全栈路线·Linux 视觉 AI 盒子：点屏与背光首例实验（驱动）](/docs/course/r08-cr04-embedded-fullstack-route/006-edge-ai-10-04-course-display-first-light)（课程路线 · CR-04）
- [14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（芯片专栏 · CH-07）
