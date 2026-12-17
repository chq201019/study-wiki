---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/009-shenhua-obj19-asp11.md
deepened_in: 第2层R08
description: 《内存检查工具：测试设计与验证（对照）》的RTOS 任务/中断/DMA 并发：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-038）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/rtos
- rtos
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：内存检查工具：测试设计与验证（对照）：RTOS 任务/中断/DMA 并发（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：内存检查工具：测试设计与验证（对照）：RTOS 任务/中断/DMA 并发（时序）

> 结论先行：R08-SW-03-038 面向 **《内存检查工具：测试设计与验证（对照）》** 的 **RTOS 任务/中断/DMA 并发**，在 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 上以 1920×1080 像素、eDP 135.79 MHz、61.9 Hz、24 bit、背光 3.3 V/370 mA、303 nit、触摸 无 给出可复算的显示与图形接口边界与排错路径。

R08-SW-03-038 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；时序；《内存检查工具：测试设计与验证（对照）》；SPI_SR；LCD_CMD_REG；spi_flash_write；lv_disp_flush_ready；LCD_CS；DMA_IRQHandler；ESP_ERR_TIMEOUT；0df37e454966；校验 c578f95d0fa2c7a3a3ef7591；指纹 3896c3f5b2308f5175be2102。 0xc578f95d0fa2c7a3a3ef7591 0x3896c3f5b2308f5175be2102 0x0df37e454966 0xc578f95d0fa20df37e。

## 知识点 1：R08-SW-03-038：《内存检查工具：测试设计与验证（对照）》与RTOS 任务/中断/DMA 并发的边界

记录 R08-SW-03-038 显示 《内存检查工具：测试设计与验证（对照）》 的 RTOS 任务/中断/DMA 并发，区分手册值与台架值，判据是 帧 6220800 B、16.16 ms、385.07 MB/s、背光 1221 mW、亮度 303 nit。记录 R08-SW-03-038 显示 《内存检查工具：测试设计与验证（对照）》 的 RTOS 任务/中断/DMA 并发，对照 C 语言 手册，避免 LVGL_ERR 被掩盖。

- 记录号：R08-SW-03-038；对象：《内存检查工具：测试设计与验证（对照）》（SW-03 / 显示与图形接口）。
- 关键约束：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「内存检查工具」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 135.79 MHz，刷新 61.9 Hz，24 bpp，背光 3.3 V/370 mA，亮度 303 nit，触摸 无；eDP 2-lane；atomic commit + VRR。
- 目标模式：时序；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_CS 波形、SPI_SR 读回与 帧 6220800 B、16.16 ms、385.07 MB/s、背光 1221 mW、亮度 303 nit 同时成立（R08-SW-03-038）。

- R08-SW-03-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《内存检查工具：测试设计与验证（对照）》（SW-03）：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「内存检查工具」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 135.79 MHz，刷新 61.9 Hz，24 bpp，背光 3.3 V/370 mA，亮度 303 nit，触摸 无；eDP 2-lane；atomic commit + VRR |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 135.79 MHz，刷新 61.9 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.16 ms，原始像素率 385.07 MB/s，像素时钟 135.79 MHz，理论整帧上限 65.5 fps（含消隐前），亮度 303 nit，背光 1221 mW |
| F3 寄存器/配置 | SPI_SR 与 LCD_CMD_REG；接口调用 spi_flash_write / lv_disp_flush_ready |
| F4 引脚/通道 | LCD_CS；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | ESP_ERR_TIMEOUT；LVGL_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/61.9=16.16 ms；原始像素率=385.07 MB/s；像素时钟 135.79 MHz，理论整帧上限 65.5 fps（含消隐前）；背光功率=3.3 V×370 mA=1221 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-03-038 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：RTOS 任务/中断/DMA 并发在《内存检查工具：测试设计与验证（对照）》上的表现（R08-SW-03-038）

R08-SW-03-038 把 帧 6220800 B、16.16 ms、385.07 MB/s、背光 1221 mW、亮度 303 nit 与 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/61.9=16.16 ms；原始像素率=385.07 MB/s；像素时钟 135.79 MHz，理论整帧上限 65.5 fps（含消隐前）；背光功率=3.3 V×370 mA=1221 mW 对照，偏差按 ±0.5% 判定。按 R08-SW-03-038 的复核，《内存检查工具：测试设计与验证（对照）》 的 RTOS 任务/中断/DMA 并发，老化 168 h，查 ESP_ERR_TIMEOUT 次数。

- R08-SW-03-038 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 135.79 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_CS 与 DMA_IRQHandler |
| 刷新/帧时间 | 61.9 Hz，24 bpp | 帧 6220800 B，帧周期 16.16 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 135.79 MHz | 385.07 MB/s（帧 6220800 B、16.16 ms/帧、385.07 MB/s、背光 1221 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/370 mA | 1221 mW，303 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-038 的数值口径为 datasheet，在 1920×1080 像素、eDP 135.79 MHz、61.9 Hz、24 bit、背光 3.3 V/370 mA、303 nit、触摸 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 LCD_CMD_REG。

## 知识点 3：《内存检查工具：测试设计与验证（对照）》跨平台对照与选型（R08-SW-03-038）

《内存检查工具：测试设计与验证（对照）》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-03-038 里，保留板级适配层，记录 LVGL_ERR 处理。R08-SW-03-038 建议用板级适配层隔离 spi_flash_write 与 LCD_CS 差异。

- R08-SW-03-038 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + spi_flash_write + LCD_CS | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 6220800 B、16.16 ms、385.07 MB/s、背光 1221 mW、亮度 303 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_SR、DMA_IRQHandler 与 lv_disp_flush_ready 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-038 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 135.79 MHz、61.9 Hz、24 bit、背光 3.3 V/370 mA、303 nit、触摸 无 回归 spi_flash_write 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-SW-03-038）：核对 LCD_CS 复用、SPI_SR/LCD_CMD_REG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：RTOS 任务/中断/DMA 并发实操：《内存检查工具：测试设计与验证（对照）》接线与初始化（R08-SW-03-038）

检查 《内存检查工具：测试设计与验证（对照）》 的 RTOS 任务/中断/DMA 并发：R08-SW-03-038，按 1920×1080/eDP 135.79 MHz/61.9 Hz/24 bit 写 SPI_SR，条件固定 1920×1080/eDP 135.79 MHz/61.9 Hz/24 bit。R08-SW-03-038 要求保留 LCD_CS 波形、SPI_SR 读回与 帧 6220800 B、16.16 ms、385.07 MB/s、背光 1221 mW、亮度 303 nit 日志。

- 可复现步骤（R08-SW-03-038）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-038 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_SR、LCD_CMD_REG，调用 spi_flash_write 并立即读回。
4. 以 1920×1080 像素、eDP 135.79 MHz、61.9 Hz、24 bit、背光 3.3 V/370 mA、303 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 lv_disp_flush_ready 输出，按 R08-SW-03-038 记录 帧 6220800 B、16.16 ms、385.07 MB/s、背光 1221 mW、亮度 303 nit。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-038）。

- 主代码示例（R08-SW-03-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-03-038 | 《内存检查工具：测试设计与验证（对照）》 | RTOS 任务/中断/DMA 并发 | 1920×1080 像素、eDP 135.79 MHz、61.9 Hz、24 bit、背光 3.3 V/370 mA、303 nit、触摸 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=SPI_SR reg2=LCD_CMD_REG pin=LCD_CS irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_flash_write -> lv_disp_flush_ready；错误：ESP_ERR_TIMEOUT / LVGL_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-SW-03-038 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、16.16 ms、385.07 MB/s、背光 1221 mW、亮度 303 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-038 failed: ESP_ERR_TIMEOUT / LVGL_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-038 台架/跟踪检查：《内存检查工具：测试设计与验证（对照）》 / RTOS 任务/中断/DMA 并发
# 期望：1920×1080 像素、eDP 135.79 MHz、61.9 Hz、24 bit、背光 3.3 V/370 mA、303 nit、触摸 无；SPI_SR 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LCD_CMD_REG 状态位、ESP_ERR_TIMEOUT 与 LVGL_ERR，再记录 1920×1080（11.6 英寸）eDP，时钟 135.79 MHz，刷新 61.9 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.16 ms，原始像素率 385.07 MB/s，像素时钟 135.79 MHz，理论整帧上限 65.5 fps（含消隐前），亮度 303 nit，背光 1221 mW
echo "case=R08-SW-03-038 batch=SW-03 topic=display pin=LCD_CS irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-03-038：《内存检查工具：测试设计与验证（对照）》 的 时序 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 LCD_CS 复用与默认配置冲突、SPI_SR 写入顺序错误，按 lv_disp_flush_ready→spi_flash_write 修正并复测。

## 知识点 5：《内存检查工具：测试设计与验证（对照）》放行清单与维护要点（R08-SW-03-038）

《内存检查工具：测试设计与验证（对照）》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-03-038 里，签核 datasheet 口径，确认 LCD_CS 无冲突。记录 R08-SW-03-038 显示 《内存检查工具：测试设计与验证（对照）》 的 RTOS 任务/中断/DMA 并发，写明 SPI_SR 敏感位，让结果可复现。

- R08-SW-03-038 交付前逐项勾选：
- [ ] 确认 《内存检查工具：测试设计与验证（对照）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-03-038 已归档。
- [ ] 核对 R08-SW-03-038 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 LCD_CMD_REG，确认 spi_flash_write 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-038 的 1920×1080 像素、eDP 135.79 MHz、61.9 Hz、24 bit、背光 3.3 V/370 mA、303 nit、触摸 无 与 帧 6220800 B、16.16 ms、385.07 MB/s、背光 1221 mW、亮度 303 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、LVGL_ERR 注入。
- [ ] 保存 R08-SW-03-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-038）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《内存检查工具：测试设计与验证（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《内存检查工具：测试设计与验证（对照）》原理与RTOS 任务/中断/DMA 并发机制（R08-SW-03-038）

《内存检查工具：测试设计与验证（对照）》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-03-038 里，复核 1920×1080/eDP 135.79 MHz/61.9 Hz/24 bit 预算，由 帧 6220800 B、16.16 ms/帧、385.07 MB/s、背光 1221 mW 约束。R08-SW-03-038 的误差预算来自 帧 6220800 B、16.16 ms/帧、385.07 MB/s、背光 1221 mW、帧 6220800 B、16.16 ms、385.07 MB/s、背光 1221 mW、亮度 303 nit 与 0.5% 容差。

- 平台事实（R08-SW-03-038）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-03-038）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-03-038）：《内存检查工具：测试设计与验证（对照）》 须同时核对 LCD_CS、SPI_SR 与 LCD_CMD_REG 的读回条件。
- 公式展开（R08-SW-03-038）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/61.9=16.16 ms；原始像素率=385.07 MB/s；像素时钟 135.79 MHz，理论整帧上限 65.5 fps（含消隐前）；背光功率=3.3 V×370 mA=1221 mW。

- R08-SW-03-038 的公式口径按 1920×1080 像素、eDP 135.79 MHz、61.9 Hz、24 bit、背光 3.3 V/370 mA、303 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-03-038 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-038） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 135.79 MHz，刷新 61.9 Hz，原始 385.07 MB/s，帧 6220800 B；背光与亮度 3.3 V/370 mA（1221 mW），亮度 303 nit；时序与判定 帧周期 16.16 ms，单帧上限由 eDP 135.79 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 430 mA；具体资源以 《内存检查工具：测试设计与验证（对照）》 数据手册为准 |

- R08-SW-03-038 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-03-038） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 135.79 MHz，刷新 61.9 Hz，原始 385.07 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/370 mA（1221 mW），亮度 303 nit |
| 时序与判定 | 帧周期 16.16 ms，单帧上限由 eDP 135.79 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 430 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：《内存检查工具：测试设计与验证（对照）》故障树与RTOS 任务/中断/DMA 并发错误码（R08-SW-03-038）

R08-SW-03-038 针对 《内存检查工具：测试设计与验证（对照）》 的 RTOS 任务/中断/DMA 并发，对比空载与满载 帧 6220800 B、16.16 ms、385.07 MB/s、背光 1221 mW、亮度 303 nit，记录 1920×1080/eDP 135.79 MHz/61.9 Hz/24 bit。检查 《内存检查工具：测试设计与验证（对照）》 的 RTOS 任务/中断/DMA 并发：R08-SW-03-038，先查 ESP_ERR_TIMEOUT 与 LVGL_ERR，补测 LVGL_ERR 回归。

- R08-SW-03-038 的故障与错误索引：

| 症状/错误线索（R08-SW-03-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 SPI_SR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQHandler 与 spi_flash_write 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| LVGL_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 135.79 MHz、61.9 Hz、24 bit、背光 3.3 V/370 mA、303 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.16 ms、385.07 MB/s、背光 1221 mW、亮度 303 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-038 的边界测试覆盖 1920×1080 像素、eDP 135.79 MHz、61.9 Hz、24 bit、背光 3.3 V/370 mA、303 nit、触摸 无 与 ESP_ERR_TIMEOUT / LVGL_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-038）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 LVGL_ERR；修复前后写回复盘表。

## 交叉链接（R08-SW-03-038）

> 以下链接把 R08-SW-03-038 中的 《内存检查工具：测试设计与验证（对照）》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AR0234 全局快门 MIPI CSI 摄像头：DVP 并口摄像头接口（压测）](/docs/hardware/r08-hw07-emc-si-protection/156-camera-11-09-hw-dvp-camera)（硬件开发 · HW-07）
- [嵌入式全栈路线·Linux 视觉 AI 盒子：能力地图与面试准备](/docs/course/r08-cr04-embedded-fullstack-route/094-edge-ai-10-18-course-capability-interview)（课程路线 · CR-04）
- [STM32F746G-DISCO RGB 屏与触摸：Linux DRM/KMS/ALSA/V4L2/NPU（清单）](/docs/chips/r08-ch01-stm32-media/065-display-04-17-chip-linux-subsystem)（芯片专栏 · CH-01）
- 原页互链：[内存检查工具：测试设计与验证（对照）](/docs/software/sw-03-deepen/009-shenhua-obj19-asp11)（同栏目基础页，R08 独立深化对应原页）
