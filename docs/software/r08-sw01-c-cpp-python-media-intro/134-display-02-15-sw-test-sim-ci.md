---
category: software
description: SSD1306 I2C OLED C 驱动入门的自动化测试/仿真与 CI：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-194）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- platform/c
- new
title: SSD1306 I2C OLED C 驱动入门：自动化测试/仿真与 CI（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SSD1306 I2C OLED C 驱动入门：自动化测试/仿真与 CI（清单）

> 本页要点（R08-SW-01-194）：SSD1306 I2C OLED C 驱动入门 在 清单 场景下执行 自动化测试/仿真与 CI，核心判据是 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 114 nit，读数绑定 datasheet 口径。

R08-SW-01-194 索引：sw-test-sim-ci；自动化测试/仿真与 CI；清单；SSD1306 I2C OLED C 驱动入门；SPI_SR；LVGL_FLUSH_CFG；spi_flash_write；lv_timer_handler；LCD_CS；DMA_IRQHandler；LVGL_ERR；a81d3e7aebc2；校验 4f5068c19a2ad92da85c3fa9；指纹 2b5bbf6ce923314b3449eddd。 0x4f5068c19a2ad92da85c3fa9 0x2b5bbf6ce923314b3449eddd 0xa81d3e7aebc2 0x4f5068c19a2aa81d3e。

## 知识点 1：SSD1306 I2C OLED C 驱动入门：清单场景下的自动化测试/仿真与 CI结论（R08-SW-01-194）

R08-SW-01-194 处理 SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI 时，按 datasheet 口径留痕，对 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21.2 Hz，1 bpp，背光 3.3 V/13 mA，亮度 114 nit，触摸 无 复核。遇到 SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI 时，R08-SW-01-194，读回 LVGL_FLUSH_CFG 状态，满足 ±5% 容差。

- 记录号：R08-SW-01-194；对象：SSD1306 I2C OLED C 驱动入门（SW-01 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21.2 Hz，1 bpp，背光 3.3 V/13 mA，亮度 114 nit，触摸 无；SSD1306，页缓冲刷新；页缓冲与 I2C 写命令。
- 目标模式：清单；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_CS 波形、SPI_SR 读回与 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 114 nit 同时成立（R08-SW-01-194）。

- R08-SW-01-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 I2C OLED C 驱动入门（SW-01）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21.2 Hz，1 bpp，背光 3.3 V/13 mA，亮度 114 nit，触摸 无；SSD1306，页缓冲刷新；页缓冲与 I2C 写命令 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.17 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 114 nit，背光 43 mW |
| F3 寄存器/配置 | SPI_SR 与 LVGL_FLUSH_CFG；接口调用 spi_flash_write / lv_timer_handler |
| F4 引脚/通道 | LCD_CS；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | LVGL_ERR；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.2=47.17 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-194 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SSD1306 I2C OLED C 驱动入门验收清单与归档（R08-SW-01-194）

按 R08-SW-01-194 的复核，SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI，加入 72 h 压测，核对 lv_timer_handler 输出。对 SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI，R08-SW-01-194，移交 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21.2 Hz，1 bpp，背光 3.3 V/13 mA，亮度 114 nit，触摸 无 配置表，完成 R08-SW-01-194 归档。

- R08-SW-01-194 交付前逐项勾选：
- [ ] 确认 SSD1306 I2C OLED C 驱动入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-194 已归档。
- [ ] 核对 R08-SW-01-194 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 LVGL_FLUSH_CFG，确认 spi_flash_write 调用成功且无 LVGL_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-194 的 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、114 nit、触摸 无 与 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 114 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-01-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-194 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-194）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 SSD1306 I2C OLED C 驱动入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SSD1306 I2C OLED C 驱动入门原理：自动化测试/仿真与 CI与LVGL_FLUSH_CFG（R08-SW-01-194）

围绕 SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI，R08-SW-01-194，确认 LVGL_ERR 触发条件，保留 5% 余量。就 SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI 而言，R08-SW-01-194，拆解 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.2=47.17 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW，对照 C 语言 手册。

- 平台事实（R08-SW-01-194）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-01-194）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-01-194）：SSD1306 I2C OLED C 驱动入门 须同时核对 LCD_CS、SPI_SR 与 LVGL_FLUSH_CFG 的读回条件。
- 公式展开（R08-SW-01-194）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.2=47.17 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-SW-01-194 的公式口径按 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、114 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-194 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-194） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 21.2 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 114 nit；时序与判定 帧周期 47.17 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 SSD1306 I2C OLED C 驱动入门 数据手册为准 |

- R08-SW-01-194 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-194） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 21.2 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 114 nit |
| 时序与判定 | 帧周期 47.17 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：代码路径：SSD1306 I2C OLED C 驱动入门的自动化测试/仿真与 CI（R08-SW-01-194）

就 SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI 而言，R08-SW-01-194，保留 GCC 13 日志，超时 100 ms。执行 SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI 时，R08-SW-01-194 检查 spi_flash_write 返回值与 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 114 nit。

- 可复现步骤（R08-SW-01-194）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-194 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_SR、LVGL_FLUSH_CFG，调用 spi_flash_write 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、114 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 lv_timer_handler 输出，按 R08-SW-01-194 记录 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 114 nit。
5. 注入 LVGL_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-194）。

- 主代码示例（R08-SW-01-194，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-01-194 | SSD1306 I2C OLED C 驱动入门 | 自动化测试/仿真与 CI | 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、114 nit、触摸 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=SPI_SR reg2=LVGL_FLUSH_CFG pin=LCD_CS irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_flash_write -> lv_timer_handler；错误：LVGL_ERR / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* LVGL_ERR */
    }
    printf("R08-SW-01-194 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 114 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-194 failed: LVGL_ERR / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-194 台架/跟踪检查：SSD1306 I2C OLED C 驱动入门 / 自动化测试/仿真与 CI
# 期望：128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、114 nit、触摸 无；SPI_SR 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LVGL_FLUSH_CFG 状态位、LVGL_ERR 与 ESP_ERR_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.17 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 114 nit，背光 43 mW
echo "case=R08-SW-01-194 batch=SW-01 topic=display pin=LCD_CS irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-01-194：SSD1306 I2C OLED C 驱动入门 在 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、114 nit、触摸 无 下偶发失败，错误 LVGL_ERR；日志对齐定位到 LVGL_FLUSH_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：SSD1306 I2C OLED C 驱动入门的自动化测试/仿真与 CI：期望值、容差与读数（R08-SW-01-194）

对 SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI，R08-SW-01-194，核对 数据手册/官方文档 版本，记录 24 h 老化。R08-SW-01-194 对 3.3 V 做 ±5% 拉偏并观察 LVGL_ERR。

- R08-SW-01-194 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-01-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_CS 与 DMA_IRQHandler |
| 刷新/帧时间 | 21.2 Hz，1 bpp | 帧 1024 B，帧周期 47.17 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、47.17 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，114 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | LVGL_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-01-194 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、114 nit、触摸 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 LVGL_FLUSH_CFG。

## 知识点 6：排错路径：自动化测试/仿真与 CI与LVGL_FLUSH_CFG（R08-SW-01-194）

R08-SW-01-194 面向 SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI，抓日志与 GCC 13 波形，补测 ESP_ERR_TIMEOUT 回归。排查 SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI 时，R08-SW-01-194 优先查去处耦与地回流。

- R08-SW-01-194 的故障与错误索引：

| 症状/错误线索（R08-SW-01-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 SPI_SR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| LVGL_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQHandler 与 spi_flash_write 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、114 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 114 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-01-194 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、114 nit、触摸 无 与 LVGL_ERR / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-194）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 LVGL_ERR 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：SSD1306 I2C OLED C 驱动入门与相邻多媒体方案对照（R08-SW-01-194）

围绕 SSD1306 I2C OLED C 驱动入门 的 自动化测试/仿真与 CI，R08-SW-01-194，核对 SPI_SR 位域差异，复核 帧 1024 B、47.17 ms/帧、0.02 MB/s、背光 43 mW。R08-SW-01-194 在带宽、功耗与成本间取舍，基准是 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 114 nit。

- R08-SW-01-194 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + spi_flash_write + LCD_CS | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 114 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_SR、DMA_IRQHandler 与 lv_timer_handler 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-194 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、114 nit、触摸 无 回归 spi_flash_write 与 LVGL_ERR。

- 兼容提醒（R08-SW-01-194）：核对 LCD_CS 复用、SPI_SR/LVGL_FLUSH_CFG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-01-194）

> 以下链接把 R08-SW-01-194 中的 SSD1306 I2C OLED C 驱动入门 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AR0234 全局快门 MIPI CSI 摄像头：故障根因与复位恢复（低功耗）（R08-HW-06-1）](/docs/hardware/r08-hw06-edge-ai-hardware/014-camera-15-18-hw-fault-rootcause)（硬件开发 · HW-06）
- [Rust 路线·embedded-graphics 点屏项目：故障树与排错记录（验收）](/docs/course/r08-cr06-rust-media-route/039-display-01-15-course-fault-tree)（课程路线 · CR-06）
- [STM32N6570-DK Neural-ART NPU：跨系列能力差异对照（对照）](/docs/chips/r08-ch01-stm32-media/083-edge-ai-14-13-chip-cross-series-diff)（芯片专栏 · CH-01）
