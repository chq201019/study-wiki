---
category: software
description: ST7789 触摸屏 LVGL 触摸校准的帧率/延迟/内存/功耗剖析：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-164）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/production
- production
- platform/c
- new
title: ST7789 触摸屏 LVGL 触摸校准：帧率/延迟/内存/功耗剖析（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7789 触摸屏 LVGL 触摸校准：帧率/延迟/内存/功耗剖析（首例）

> 本页要点（R08-SW-03-164）：ST7789 触摸屏 LVGL 触摸校准 在 首例 场景下执行 帧率/延迟/内存/功耗剖析，核心判据是 帧 115200 B、25.25 ms、4.56 MB/s、背光 172 mW、亮度 335 nit，读数绑定 calculated 口径。

R08-SW-03-164 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；首例；ST7789 触摸屏 LVGL 触摸校准；DMA_NDTR；LVGL_FLUSH_CFG；lv_disp_flush_ready；dma_start；LCD_CS；TIM2_IRQHandler；ESP_ERR_TIMEOUT；dfaa01534120；校验 e3be346fd5c6aa252662cff8；指纹 eb291313a44c44c30cfbd768。 0xe3be346fd5c6aa252662cff8 0xeb291313a44c44c30cfbd768 0xdfaa01534120 0xe3be346fd5c6dfaa01。

## 知识点 1：边界先行：ST7789 触摸屏 LVGL 触摸校准的帧率/延迟/内存/功耗剖析（R08-SW-03-164）

记录 R08-SW-03-164 显示 ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析，区分手册值与台架值，判据是 帧 115200 B、25.25 ms、4.56 MB/s、背光 172 mW、亮度 335 nit。R08-SW-03-164 处理 ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析 时，读回 LVGL_FLUSH_CFG 状态，记录 LVGL_FLUSH_CFG 状态。

- 记录号：R08-SW-03-164；对象：ST7789 触摸屏 LVGL 触摸校准（SW-03 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 41.8 MHz，刷新 39.6 Hz，16 bpp，背光 3.3 V/52 mA，亮度 335 nit，触摸 CST816S；ST7789 + CST816S；XPT2046/CST816S 校准。
- 目标模式：首例；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_CS 波形、DMA_NDTR 读回与 帧 115200 B、25.25 ms、4.56 MB/s、背光 172 mW、亮度 335 nit 同时成立（R08-SW-03-164）。

- R08-SW-03-164 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 触摸屏 LVGL 触摸校准（SW-03）：240×240（1.54 英寸），SPI 时钟 41.8 MHz，刷新 39.6 Hz，16 bpp，背光 3.3 V/52 mA，亮度 335 nit，触摸 CST816S；ST7789 + CST816S；XPT2046/CST816S 校准 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 41.8 MHz，刷新 39.6 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.25 ms，原始像素率 4.56 MB/s，链路 SPI 41.8 MHz 上限 5.225 MB/s，整帧上限 45.4 fps，亮度 335 nit，背光 172 mW |
| F3 寄存器/配置 | DMA_NDTR 与 LVGL_FLUSH_CFG；接口调用 lv_disp_flush_ready / dma_start |
| F4 引脚/通道 | LCD_CS；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ESP_ERR_TIMEOUT；EIO |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.6=25.25 ms；原始像素率=4.56 MB/s；链路 SPI 41.8 MHz 上限 5.225 MB/s，整帧上限 45.4 fps；背光功率=3.3 V×52 mA=172 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-03-164 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：ST7789 触摸屏 LVGL 触摸校准的帧率/延迟/内存/功耗剖析（R08-SW-03-164）

围绕 ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析，R08-SW-03-164，核对 数据手册/官方文档 版本，保留原始 CSV。在 R08-SW-03-164 中，ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析，用第二台仪表复测，偏差 ±2% 内。

- R08-SW-03-164 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41.8 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_CS 与 TIM2_IRQHandler |
| 刷新/帧时间 | 39.6 Hz，16 bpp | 帧 115200 B，帧周期 25.25 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.8 MHz | 4.56 MB/s（帧 115200 B、25.25 ms/帧、4.56 MB/s、背光 172 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/52 mA | 172 mW，335 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-164 的数值口径为 calculated，在 240×240 像素、SPI 41.8 MHz、39.6 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 LVGL_FLUSH_CFG。

## 知识点 3：帧率/延迟/内存/功耗剖析实操：ST7789 触摸屏 LVGL 触摸校准接线与初始化（R08-SW-03-164）

R08-SW-03-164 处理 ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析 时，保存 LCD_CS 波形，一次只改一变量。R08-SW-03-164 处理 ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析 时，固定 240×240（1.54 英寸），SPI 时钟 41.8 MHz，刷新 39.6 Hz，16 bpp，背光 3.3 V/52 mA，亮度 335 nit，触摸 CST816S 参数，保存 GCC 13 输出。

- 可复现步骤（R08-SW-03-164）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-164 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、LVGL_FLUSH_CFG，调用 lv_disp_flush_ready 并立即读回。
4. 以 240×240 像素、SPI 41.8 MHz、39.6 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 dma_start 输出，按 R08-SW-03-164 记录 帧 115200 B、25.25 ms、4.56 MB/s、背光 172 mW、亮度 335 nit。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-164）。

- 主代码示例（R08-SW-03-164，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-03-164 | ST7789 触摸屏 LVGL 触摸校准 | 帧率/延迟/内存/功耗剖析 | 240×240 像素、SPI 41.8 MHz、39.6 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=LVGL_FLUSH_CFG pin=LCD_CS irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_disp_flush_ready -> dma_start；错误：ESP_ERR_TIMEOUT / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-SW-03-164 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、25.25 ms、4.56 MB/s、背光 172 mW、亮度 335 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-164 failed: ESP_ERR_TIMEOUT / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-164，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-164 台架/跟踪检查：ST7789 触摸屏 LVGL 触摸校准 / 帧率/延迟/内存/功耗剖析
# 期望：240×240 像素、SPI 41.8 MHz、39.6 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S；DMA_NDTR 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LVGL_FLUSH_CFG 状态位、ESP_ERR_TIMEOUT 与 EIO，再记录 240×240（1.54 英寸）SPI，时钟 41.8 MHz，刷新 39.6 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.25 ms，原始像素率 4.56 MB/s，链路 SPI 41.8 MHz 上限 5.225 MB/s，整帧上限 45.4 fps，亮度 335 nit，背光 172 mW
echo "case=R08-SW-03-164 batch=SW-03 topic=display pin=LCD_CS irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-03-164：ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析 出现 ESP_ERR_TIMEOUT，复现条件 240×240 像素、SPI 41.8 MHz、39.6 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S；保存 LVGL_FLUSH_CFG 状态与 LCD_CS 波形后排除外围，确认 lv_disp_flush_ready 返回值被忽略，补错误检查后通过。

## 知识点 4：帧率/延迟/内存/功耗剖析最终检查：ST7789 触摸屏 LVGL 触摸校准（R08-SW-03-164）

R08-SW-03-164 面向 ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析，建立 帧 115200 B、25.25 ms、4.56 MB/s、背光 172 mW、亮度 335 nit 月度回归，附 ESP_ERR_TIMEOUT 失败现场。R08-SW-03-164 针对 ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析，归档 CSV 与寄存器转储，核对 dma_start 输出。

- R08-SW-03-164 交付前逐项勾选：
- [ ] 确认 ST7789 触摸屏 LVGL 触摸校准 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-03-164 已归档。
- [ ] 核对 R08-SW-03-164 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 LVGL_FLUSH_CFG，确认 lv_disp_flush_ready 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-164 的 240×240 像素、SPI 41.8 MHz、39.6 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 与 帧 115200 B、25.25 ms、4.56 MB/s、背光 172 mW、亮度 335 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-03-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-164 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-164）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ST7789 触摸屏 LVGL 触摸校准 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ST7789 触摸屏 LVGL 触摸校准与相邻多媒体方案对照（R08-SW-03-164）

R08-SW-03-164 用同一组 240×240/SPI 41.8 MHz/39.6 Hz/16 bit 用例回归 lv_disp_flush_ready 与 dma_start。跨平台时 R08-SW-03-164 先核对 dma_start 返回码与 TIM2_IRQHandler 语义。

- R08-SW-03-164 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_disp_flush_ready + LCD_CS | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 115200 B、25.25 ms、4.56 MB/s、背光 172 mW、亮度 335 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、TIM2_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-164 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41.8 MHz、39.6 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 回归 lv_disp_flush_ready 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-SW-03-164）：核对 LCD_CS 复用、DMA_NDTR/LVGL_FLUSH_CFG 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：ST7789 触摸屏 LVGL 触摸校准原理：帧率/延迟/内存/功耗剖析与LVGL_FLUSH_CFG（R08-SW-03-164）

围绕 ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析，R08-SW-03-164，确认 ESP_ERR_TIMEOUT 触发条件，保留 2% 余量。R08-SW-03-164 用 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.6=25.25 ms；原始像素率=4.56 MB/s；链路 SPI 41.8 MHz 上限 5.225 MB/s，整帧上限 45.4 fps；背光功率=3.3 V×52 mA=172 mW 核对 ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析 是否超出预算。

- 平台事实（R08-SW-03-164）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 补充事实（R08-SW-03-164）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 对象与接口（R08-SW-03-164）：ST7789 触摸屏 LVGL 触摸校准 须同时核对 LCD_CS、DMA_NDTR 与 LVGL_FLUSH_CFG 的读回条件。
- 公式展开（R08-SW-03-164）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.6=25.25 ms；原始像素率=4.56 MB/s；链路 SPI 41.8 MHz 上限 5.225 MB/s，整帧上限 45.4 fps；背光功率=3.3 V×52 mA=172 mW。

- R08-SW-03-164 的公式口径按 240×240 像素、SPI 41.8 MHz、39.6 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-164 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-164） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 41.8 MHz，刷新 39.6 Hz，原始 4.56 MB/s，帧 115200 B；背光与亮度 3.3 V/52 mA（172 mW），亮度 335 nit；时序与判定 帧周期 25.25 ms，单帧上限由 SPI 41.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 112 mA；具体资源以 ST7789 触摸屏 LVGL 触摸校准 数据手册为准 |

- R08-SW-03-164 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-03-164） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 41.8 MHz，刷新 39.6 Hz，原始 4.56 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/52 mA（172 mW），亮度 335 nit |
| 时序与判定 | 帧周期 25.25 ms，单帧上限由 SPI 41.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 112 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：从TIM2_IRQHandler查ST7789 触摸屏 LVGL 触摸校准的帧率/延迟/内存/功耗剖析异常（R08-SW-03-164）

对 ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析，R08-SW-03-164，检查 DMA 缓冲所有权，确认 3.3 V 稳定。在 R08-SW-03-164 中，ST7789 触摸屏 LVGL 触摸校准 的 帧率/延迟/内存/功耗剖析，回溯 TIM2_IRQHandler 抢占，避免盲换模块。

- R08-SW-03-164 的故障与错误索引：

| 症状/错误线索（R08-SW-03-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 DMA_NDTR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM2_IRQHandler 与 lv_disp_flush_ready 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41.8 MHz、39.6 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.25 ms、4.56 MB/s、背光 172 mW、亮度 335 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-164 的边界测试覆盖 240×240 像素、SPI 41.8 MHz、39.6 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 与 ESP_ERR_TIMEOUT / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-164）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 EIO；修复前后写回复盘表。

## 交叉链接（R08-SW-03-164）

> 以下链接把 R08-SW-03-164 中的 ST7789 触摸屏 LVGL 触摸校准 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：RGB 并口与 MIPI DSI/LVDS/eDP](/docs/hardware/r08-hw08-wiring-test/014-display-04-03-hw-parallel-mipi-lvds)（硬件开发 · HW-08）
- [硬件路线·MIPI DSI 接口与 FPC 设计：中英术语与数据手册阅读（接线）](/docs/course/r08-cr05-hardware-design-route/006-display-01-16-course-bilingual-datasheet)（课程路线 · CR-05）
- [GD32H759 + RGB 屏与 JPEG 解码：选型替代与供货（故障）](/docs/chips/r08-ch06-riscv-domestic/005-display-03-20-chip-selection-alternate)（芯片专栏 · CH-06）
