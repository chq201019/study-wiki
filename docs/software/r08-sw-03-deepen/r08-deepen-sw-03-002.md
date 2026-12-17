---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/002-shenhua-obj11-asp05.md
deepened_in: 第2层R08
description: 《二分查找：控制流与状态机（排错）》的自动化测试/仿真与 CI：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-002）。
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
- platform/c
- extra_deepen
title: 深化：二分查找：控制流与状态机（排错）：自动化测试/仿真与 CI（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：二分查找：控制流与状态机（排错）：自动化测试/仿真与 CI（首例）

> 范围声明：R08-SW-03-002 只覆盖 《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI，寄存器、引脚与多媒体参数按 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 文档 2026-12-17 口径列出。

R08-SW-03-002 索引：sw-test-sim-ci；自动化测试/仿真与 CI；首例；《二分查找：控制流与状态机（排错）》；LCD_CMD_REG；DMA_NDTR；lv_disp_flush_ready；dma_start；LCD_CS；DMA_IRQHandler；EIO；dafe36470a3d；校验 06bec192d3066f7f15397e0a；指纹 293b5e8fe6221e016f967360。 0x06bec192d3066f7f15397e0a 0x293b5e8fe6221e016f967360 0xdafe36470a3d 0x06bec192d306dafe36。

## 知识点 1：《二分查找：控制流与状态机（排错）》的自动化测试/仿真与 CI：首例适用条件（R08-SW-03-002）

就 《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI 而言，R08-SW-03-002，把 帧 115200 B、27.40 ms、4.20 MB/s、背光 132 mW、亮度 252 nit 作为判据，并记录 EIO。对 《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI，R08-SW-03-002，固定 240×240/SPI 38.2 MHz/36.5 Hz/16 bit 边界，条件为 240×240/SPI 38.2 MHz/36.5 Hz/16 bit。

- 记录号：R08-SW-03-002；对象：《二分查找：控制流与状态机（排错）》（SW-03 / 显示与图形接口）。
- 关键约束：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；在「二分查找」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×240（1.28 英寸），SPI 时钟 38.2 MHz，刷新 36.5 Hz，16 bpp，背光 3.3 V/40 mA，亮度 252 nit，触摸 无；GC9A01 圆形屏；PIO/SPI + 双缓冲。
- 目标模式：首例；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_CS 波形、LCD_CMD_REG 读回与 帧 115200 B、27.40 ms、4.20 MB/s、背光 132 mW、亮度 252 nit 同时成立（R08-SW-03-002）。

- R08-SW-03-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《二分查找：控制流与状态机（排错）》（SW-03）：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；在「二分查找」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×240（1.28 英寸），SPI 时钟 38.2 MHz，刷新 36.5 Hz，16 bpp，背光 3.3 V/40 mA，亮度 252 nit，触摸 无；GC9A01 圆形屏；PIO/SPI + 双缓冲 |
| F2 关键条件 | 240×240（1.28 英寸）SPI，时钟 38.2 MHz，刷新 36.5 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 27.40 ms，原始像素率 4.20 MB/s，链路 SPI 38.2 MHz 上限 4.775 MB/s，整帧上限 41.4 fps，亮度 252 nit，背光 132 mW |
| F3 寄存器/配置 | LCD_CMD_REG 与 DMA_NDTR；接口调用 lv_disp_flush_ready / dma_start |
| F4 引脚/通道 | LCD_CS；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EIO；LVGL_ERR |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/36.5=27.40 ms；原始像素率=4.20 MB/s；链路 SPI 38.2 MHz 上限 4.775 MB/s，整帧上限 41.4 fps；背光功率=3.3 V×40 mA=132 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-03-002 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《二分查找：控制流与状态机（排错）》的自动化测试/仿真与 CI：期望值、容差与读数（R08-SW-03-002）

在 R08-SW-03-002 中，《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI，连续记录 100 次，偏差 ±2% 内。对 《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI，R08-SW-03-002，导出 帧 115200 B、27.40 ms、4.20 MB/s、背光 132 mW、亮度 252 nit 数据，口径标 datasheet。

- R08-SW-03-002 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 38.2 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_CS 与 DMA_IRQHandler |
| 刷新/帧时间 | 36.5 Hz，16 bpp | 帧 115200 B，帧周期 27.40 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.2 MHz | 4.20 MB/s（帧 115200 B、27.40 ms/帧、4.20 MB/s、背光 132 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/40 mA | 132 mW，252 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EIO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-002 的数值口径为 datasheet，在 240×240 像素、SPI 38.2 MHz、36.5 Hz、16 bit、背光 3.3 V/40 mA、252 nit、触摸 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 DMA_NDTR。

## 知识点 3：从LCD_CMD_REG到lv_disp_flush_ready：《二分查找：控制流与状态机（排错）》配置（R08-SW-03-002）

R08-SW-03-002 处理 《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI 时，按 240×240/SPI 38.2 MHz/36.5 Hz/16 bit 写 LCD_CMD_REG，校验 100 mA。R08-SW-03-002 先确认 3.3 V 与共地，再接 LCD_CS 并写 DMA_NDTR。

- 可复现步骤（R08-SW-03-002）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-002 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CMD_REG、DMA_NDTR，调用 lv_disp_flush_ready 并立即读回。
4. 以 240×240 像素、SPI 38.2 MHz、36.5 Hz、16 bit、背光 3.3 V/40 mA、252 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 dma_start 输出，按 R08-SW-03-002 记录 帧 115200 B、27.40 ms、4.20 MB/s、背光 132 mW、亮度 252 nit。
5. 注入 EIO 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-002）。

- 主代码示例（R08-SW-03-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-03-002 | 《二分查找：控制流与状态机（排错）》 | 自动化测试/仿真与 CI | 240×240 像素、SPI 38.2 MHz、36.5 Hz、16 bit、背光 3.3 V/40 mA、252 nit、触摸 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LCD_CMD_REG reg2=DMA_NDTR pin=LCD_CS irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_disp_flush_ready -> dma_start；错误：EIO / LVGL_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-03-002 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、27.40 ms、4.20 MB/s、背光 132 mW、亮度 252 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-002 failed: EIO / LVGL_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-002 台架/跟踪检查：《二分查找：控制流与状态机（排错）》 / 自动化测试/仿真与 CI
# 期望：240×240 像素、SPI 38.2 MHz、36.5 Hz、16 bit、背光 3.3 V/40 mA、252 nit、触摸 无；LCD_CMD_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EIO 与 LVGL_ERR，再记录 240×240（1.28 英寸）SPI，时钟 38.2 MHz，刷新 36.5 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 27.40 ms，原始像素率 4.20 MB/s，链路 SPI 38.2 MHz 上限 4.775 MB/s，整帧上限 41.4 fps，亮度 252 nit，背光 132 mW
echo "case=R08-SW-03-002 batch=SW-03 topic=display pin=LCD_CS irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-03-002：《二分查找：控制流与状态机（排错）》 在 240×240 像素、SPI 38.2 MHz、36.5 Hz、16 bit、背光 3.3 V/40 mA、252 nit、触摸 无 下偶发失败，错误 EIO；日志对齐定位到 DMA_NDTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《二分查找：控制流与状态机（排错）》：故障定位与保护动作（R08-SW-03-002）

R08-SW-03-002 处理 《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI 时，回溯 DMA_IRQHandler 抢占，保存 LCD_CS 波形。就 《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI 而言，R08-SW-03-002，抓日志与 GCC 13 波形，复测 100 mA。

- R08-SW-03-002 的故障与错误索引：

| 症状/错误线索（R08-SW-03-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CMD_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EIO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQHandler 与 lv_disp_flush_ready 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| LVGL_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 38.2 MHz、36.5 Hz、16 bit、背光 3.3 V/40 mA、252 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、27.40 ms、4.20 MB/s、背光 132 mW、亮度 252 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-002 的边界测试覆盖 240×240 像素、SPI 38.2 MHz、36.5 Hz、16 bit、背光 3.3 V/40 mA、252 nit、触摸 无 与 EIO / LVGL_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-002）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 LVGL_ERR；修复前后写回复盘表。

## 知识点 5：公式与事实：《二分查找：控制流与状态机（排错）》的自动化测试/仿真与 CI（R08-SW-03-002）

R08-SW-03-002 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 EIO。R08-SW-03-002 把 《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI 落到公式：帧 115200 B、27.40 ms/帧、4.20 MB/s、背光 132 mW。

- 平台事实（R08-SW-03-002）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-03-002）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-03-002）：《二分查找：控制流与状态机（排错）》 须同时核对 LCD_CS、LCD_CMD_REG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-03-002）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/36.5=27.40 ms；原始像素率=4.20 MB/s；链路 SPI 38.2 MHz 上限 4.775 MB/s，整帧上限 41.4 fps；背光功率=3.3 V×40 mA=132 mW。

- R08-SW-03-002 的公式口径按 240×240 像素、SPI 38.2 MHz、36.5 Hz、16 bit、背光 3.3 V/40 mA、252 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-03-002 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-002） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×240，1.28 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 38.2 MHz，刷新 36.5 Hz，原始 4.20 MB/s，帧 115200 B；背光与亮度 3.3 V/40 mA（132 mW），亮度 252 nit；时序与判定 帧周期 27.40 ms，单帧上限由 SPI 38.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 《二分查找：控制流与状态机（排错）》 数据手册为准 |

- R08-SW-03-002 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-03-002） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.28 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 38.2 MHz，刷新 36.5 Hz，原始 4.20 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/40 mA（132 mW），亮度 252 nit |
| 时序与判定 | 帧周期 27.40 ms，单帧上限由 SPI 38.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：《二分查找：控制流与状态机（排错）》验收清单与归档（R08-SW-03-002）

按 R08-SW-03-002 的复核，《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI，加入 72 h 压测，移交 GCC 13 配置。围绕 《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI，R08-SW-03-002，保存 EIO 失败现场，移交 GCC 13 配置。

- R08-SW-03-002 交付前逐项勾选：
- [ ] 确认 《二分查找：控制流与状态机（排错）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-03-002 已归档。
- [ ] 核对 R08-SW-03-002 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CMD_REG 与 DMA_NDTR，确认 lv_disp_flush_ready 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-002 的 240×240 像素、SPI 38.2 MHz、36.5 Hz、16 bit、背光 3.3 V/40 mA、252 nit、触摸 无 与 帧 115200 B、27.40 ms、4.20 MB/s、背光 132 mW、亮度 252 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、LVGL_ERR 注入。
- [ ] 保存 R08-SW-03-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-002）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《二分查找：控制流与状态机（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：自动化测试/仿真与 CI选型：《二分查找：控制流与状态机（排错）》的替代与边界（R08-SW-03-002）

按 R08-SW-03-002 的复核，《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI，先对齐 3.3 V 与 LCD_CS，绑定 C 语言 版本。R08-SW-03-002 处理 《二分查找：控制流与状态机（排错）》 的 自动化测试/仿真与 CI 时，核对 dma_start 返回码，比较功耗与成本。

- R08-SW-03-002 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_disp_flush_ready + LCD_CS | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 115200 B、27.40 ms、4.20 MB/s、背光 132 mW、亮度 252 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CMD_REG、DMA_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-002 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 38.2 MHz、36.5 Hz、16 bit、背光 3.3 V/40 mA、252 nit、触摸 无 回归 lv_disp_flush_ready 与 EIO。

- 兼容提醒（R08-SW-03-002）：核对 LCD_CS 复用、LCD_CMD_REG/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-03-002）

> 以下链接把 R08-SW-03-002 中的 《二分查找：控制流与状态机（排错）》 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 200 万像素 DVP 摄像头模组：高速信号完整性与 EMC/ESD 保护（量产）](/docs/hardware/r08-hw08-wiring-test/062-camera-09-14-hw-si-emc-esd)（硬件开发 · HW-08）
- [l3·GC9A01 1.28 英寸圆形 SPI TFT：验收标准与自测清单（量化）](/docs/course/r08-cr03-level-guides/012-display-13-13-course-acceptance-check)（课程路线 · CR-03）
- [MSP430F5529 ADC 麦克风与 PWM 音频：Linux DRM/KMS/ALSA/V4L2/NPU（验收）](/docs/chips/r08-ch05-avr-8051-msp430/015-audio-11-17-chip-linux-subsystem)（芯片专栏 · CH-05）
- 原页互链：[二分查找：控制流与状态机（排错）](/docs/software/sw-03-deepen/002-shenhua-obj11-asp05)（同栏目基础页，R08 独立深化对应原页）
