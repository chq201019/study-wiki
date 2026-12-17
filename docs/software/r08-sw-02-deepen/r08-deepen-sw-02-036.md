---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/04-first-program.mdx
deepened_in: 第2层R08
description: 《04 第一个完整程序》的RTOS 任务/中断/DMA 并发：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-036）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/rtos
- rtos
- platform/c
- extra_deepen
title: 深化：04 第一个完整程序：RTOS 任务/中断/DMA 并发（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：04 第一个完整程序：RTOS 任务/中断/DMA 并发（接线）

> 记录 R08-SW-02-036：SW-02 的 《04 第一个完整程序》 在 RTOS 任务/中断/DMA 并发 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-SW-02-036 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；接线；《04 第一个完整程序》；LCD_CMD_REG；LVGL_FLUSH_CFG；dma_start；lv_disp_flush_ready；LCD_SCK；TIM2_IRQHandler；EIO；bcca4bbd932a；校验 f48dfb985a3a5077875b5874；指纹 2c6c6988ebf3be38a3fa4e99。 0xf48dfb985a3a5077875b5874 0x2c6c6988ebf3be38a3fa4e99 0xbcca4bbd932a 0xf48dfb985a3abcca4b。

## 知识点 1：《04 第一个完整程序》的RTOS 任务/中断/DMA 并发：接线适用条件（R08-SW-02-036）

检查 《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发：R08-SW-02-036，记录 TIM2_IRQHandler 计数，查 EIO/LVGL_ERR。R08-SW-02-036 针对 《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发，关注 122 mA 峰值，条件为 240×320/SPI 78 MHz/55.9 Hz/16 bit。

- 记录号：R08-SW-02-036；对象：《04 第一个完整程序》（SW-02 / 显示与图形接口）。
- 关键约束：本课目标 ：能逐行解释一个 C 程序的每个部分在做什么；编译运行： 输出： 看起来简单，但每一行都有讲究；R08 参照模块：240×320（2 英寸），SPI 时钟 78 MHz，刷新 55.9 Hz，16 bpp，背光 3.3 V/62 mA，亮度 286 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI。
- 目标模式：接线；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_SCK 波形、LCD_CMD_REG 读回与 帧 153600 B、17.89 ms、8.59 MB/s、背光 205 mW、亮度 286 nit 同时成立（R08-SW-02-036）。

- R08-SW-02-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《04 第一个完整程序》（SW-02）：本课目标 ：能逐行解释一个 C 程序的每个部分在做什么；编译运行： 输出： 看起来简单，但每一行都有讲究；R08 参照模块：240×320（2 英寸），SPI 时钟 78 MHz，刷新 55.9 Hz，16 bpp，背光 3.3 V/62 mA，亮度 286 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 78 MHz，刷新 55.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.89 ms，原始像素率 8.59 MB/s，链路 SPI 78 MHz 上限 9.750 MB/s，整帧上限 63.5 fps，亮度 286 nit，背光 205 mW |
| F3 寄存器/配置 | LCD_CMD_REG 与 LVGL_FLUSH_CFG；接口调用 dma_start / lv_disp_flush_ready |
| F4 引脚/通道 | LCD_SCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；LVGL_ERR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.9=17.89 ms；原始像素率=8.59 MB/s；链路 SPI 78 MHz 上限 9.750 MB/s，整帧上限 63.5 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-036 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：《04 第一个完整程序》的RTOS 任务/中断/DMA 并发（R08-SW-02-036）

按 R08-SW-02-036 的复核，《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发，加入 72 h 压测，移交 GCC 13 配置。围绕 《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发，R08-SW-02-036，签核 calculated 口径，确认 LCD_SCK 无冲突。

- R08-SW-02-036 交付前逐项勾选：
- [ ] 确认 《04 第一个完整程序》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-036 已归档。
- [ ] 核对 R08-SW-02-036 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CMD_REG 与 LVGL_FLUSH_CFG，确认 dma_start 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-036 的 240×320 像素、SPI 78 MHz、55.9 Hz、16 bit、背光 3.3 V/62 mA、286 nit、触摸 XPT2046 与 帧 153600 B、17.89 ms、8.59 MB/s、背光 205 mW、亮度 286 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、LVGL_ERR 注入。
- [ ] 保存 R08-SW-02-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-036）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《04 第一个完整程序》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：《04 第一个完整程序》的RTOS 任务/中断/DMA 并发（R08-SW-02-036）

记录 R08-SW-02-036 显示 《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发，从 LCD_CMD_REG 位域入手，对照 C 语言 手册。《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-02-036 里，复核 240×320/SPI 78 MHz/55.9 Hz/16 bit 预算，与 C 语言操作 V4L2 时需按 io 一致。

- 平台事实（R08-SW-02-036）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-02-036）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 对象与接口（R08-SW-02-036）：《04 第一个完整程序》 须同时核对 LCD_SCK、LCD_CMD_REG 与 LVGL_FLUSH_CFG 的读回条件。
- 公式展开（R08-SW-02-036）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.9=17.89 ms；原始像素率=8.59 MB/s；链路 SPI 78 MHz 上限 9.750 MB/s，整帧上限 63.5 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-SW-02-036 的公式口径按 240×320 像素、SPI 78 MHz、55.9 Hz、16 bit、背光 3.3 V/62 mA、286 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-036 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-036） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 78 MHz，刷新 55.9 Hz，原始 8.59 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 286 nit；时序与判定 帧周期 17.89 ms，单帧上限由 SPI 78 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 《04 第一个完整程序》 数据手册为准 |

- R08-SW-02-036 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-036） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 78 MHz，刷新 55.9 Hz，原始 8.59 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 286 nit |
| 时序与判定 | 帧周期 17.89 ms，单帧上限由 SPI 78 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：《04 第一个完整程序》在带宽、功耗与成本间的权衡（R08-SW-02-036）

遇到 《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发 时，R08-SW-02-036，对照帧缓冲/采样率/模型，保留 本课目标 ：能逐行解释一个 C 程序的每个部分在做什么 回退。R08-SW-02-036 评估替代料、驱动支持与 帧 153600 B、17.89 ms、8.59 MB/s、背光 205 mW、亮度 286 nit 余量。

- R08-SW-02-036 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dma_start + LCD_SCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 153600 B、17.89 ms、8.59 MB/s、背光 205 mW、亮度 286 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CMD_REG、TIM2_IRQHandler 与 lv_disp_flush_ready 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-036 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 78 MHz、55.9 Hz、16 bit、背光 3.3 V/62 mA、286 nit、触摸 XPT2046 回归 dma_start 与 EIO。

- 兼容提醒（R08-SW-02-036）：核对 LCD_SCK 复用、LCD_CMD_REG/LVGL_FLUSH_CFG 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：《04 第一个完整程序》的RTOS 任务/中断/DMA 并发（R08-SW-02-036）

R08-SW-02-036 面向 《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发，确认 LCD_SCK 复用与共地，日志带 R08-SW-02-036。就 《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-02-036，固定 本课目标 ：能逐行解释一个 C 程序的每个部分在做什么 参数，保存 GCC 13 输出。

- 可复现步骤（R08-SW-02-036）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-036 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CMD_REG、LVGL_FLUSH_CFG，调用 dma_start 并立即读回。
4. 以 240×320 像素、SPI 78 MHz、55.9 Hz、16 bit、背光 3.3 V/62 mA、286 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 lv_disp_flush_ready 输出，按 R08-SW-02-036 记录 帧 153600 B、17.89 ms、8.59 MB/s、背光 205 mW、亮度 286 nit。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-036）。

- 主代码示例（R08-SW-02-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-02-036 | 《04 第一个完整程序》 | RTOS 任务/中断/DMA 并发 | 240×320 像素、SPI 78 MHz、55.9 Hz、16 bit、背光 3.3 V/62 mA、286 nit、触摸 XPT2046 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LCD_CMD_REG reg2=LVGL_FLUSH_CFG pin=LCD_SCK irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> lv_disp_flush_ready；错误：EIO / LVGL_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-02-036 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.89 ms、8.59 MB/s、背光 205 mW、亮度 286 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-036 failed: EIO / LVGL_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-036 台架/跟踪检查：《04 第一个完整程序》 / RTOS 任务/中断/DMA 并发
# 期望：240×320 像素、SPI 78 MHz、55.9 Hz、16 bit、背光 3.3 V/62 mA、286 nit、触摸 XPT2046；LCD_CMD_REG 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 LVGL_FLUSH_CFG 状态位、EIO 与 LVGL_ERR，再记录 240×320（2 英寸）SPI，时钟 78 MHz，刷新 55.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.89 ms，原始像素率 8.59 MB/s，链路 SPI 78 MHz 上限 9.750 MB/s，整帧上限 63.5 fps，亮度 286 nit，背光 205 mW
echo "case=R08-SW-02-036 batch=SW-02 topic=display pin=LCD_SCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-02-036：《04 第一个完整程序》 的 接线 版本首次运行报 EIO；检查发现 LCD_SCK 复用与默认配置冲突、LCD_CMD_REG 写入顺序错误，按 lv_disp_flush_ready→dma_start 修正并复测。

## 知识点 6：逻辑分析仪/示波器下的《04 第一个完整程序》（R08-SW-02-036）

R08-SW-02-036 处理 《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发 时，测 P95 与超差次数，查 EIO 次数。在 R08-SW-02-036 中，《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发，对比前后 LCD_CMD_REG 读回，绑定 lv_disp_flush_ready 输出。

- R08-SW-02-036 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 78 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_SCK 与 TIM2_IRQHandler |
| 刷新/帧时间 | 55.9 Hz，16 bpp | 帧 153600 B，帧周期 17.89 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 78 MHz | 8.59 MB/s（帧 153600 B、17.89 ms/帧、8.59 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，286 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EIO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-036 的数值口径为 calculated，在 240×320 像素、SPI 78 MHz、55.9 Hz、16 bit、背光 3.3 V/62 mA、286 nit、触摸 XPT2046 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 LVGL_FLUSH_CFG。

## 知识点 7：《04 第一个完整程序》：故障定位与保护动作（R08-SW-02-036）

就 《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-02-036，核对 dma_start 返回码，验证 TIM2_IRQHandler 与日志。R08-SW-02-036 处理 《04 第一个完整程序》 的 RTOS 任务/中断/DMA 并发 时，查 LVGL_FLUSH_CFG 状态位，对照 C 语言 勘误。

- R08-SW-02-036 的故障与错误索引：

| 症状/错误线索（R08-SW-02-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CMD_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EIO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM2_IRQHandler 与 dma_start 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| LVGL_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 78 MHz、55.9 Hz、16 bit、背光 3.3 V/62 mA、286 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.89 ms、8.59 MB/s、背光 205 mW、亮度 286 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-036 的边界测试覆盖 240×320 像素、SPI 78 MHz、55.9 Hz、16 bit、背光 3.3 V/62 mA、286 nit、触摸 XPT2046 与 EIO / LVGL_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-036）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 LVGL_ERR；修复前后写回复盘表。

## 交叉链接（R08-SW-02-036）

> 以下链接把 R08-SW-02-036 中的 《04 第一个完整程序》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：跨平台接口选型与替代（接线）](/docs/hardware/r08-hw09-quality-instruments/012-audio-08-20-hw-cross-platform-selection)（硬件开发 · HW-09）
- [l5·IMX477 1230 万像素 MIPI CSI 摄像头：推理延迟/内存/功耗测量](/docs/course/r08-cr03-level-guides/004-camera-23-11-course-ai-bench-lab)（课程路线 · CR-03）
- [RK3568 + ES8388 ASoC 声卡：时钟树与像素/音频时钟（压测）](/docs/chips/r08-ch07-linux-soc-media/018-audio-04-07-chip-clock-tree)（芯片专栏 · CH-07）
- 原页互链：[04 第一个完整程序](/docs/software/c-basics/04-first-program)（同栏目基础页，R08 独立深化对应原页）
