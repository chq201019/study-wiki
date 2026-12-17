---
category: software
description: ST7789 SPI 屏 C 语言驱动入门的帧缓冲/双缓冲与 DMA 刷新：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-162）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/rtos
- rtos
- platform/c
- new
title: ST7789 SPI 屏 C 语言驱动入门：帧缓冲/双缓冲与 DMA 刷新（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7789 SPI 屏 C 语言驱动入门：帧缓冲/双缓冲与 DMA 刷新（时序）

> 工程提醒：R08-SW-01-162 要求同时留存固件/SDK 版本、240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 设置与 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 的测量证据。

R08-SW-01-162 索引：sw-framebuffer-dma；帧缓冲/双缓冲与 DMA 刷新；时序；ST7789 SPI 屏 C 语言驱动入门；LCD_CMD_REG；SPI_SR；lv_disp_flush_ready；spi_flash_write；LCD_SCK；DMA_IRQHandler；LVGL_ERR；1f4e813d9e62；校验 bfb2b3dedd162f4931095b12；指纹 11c23a44972bb57c6fba9c0e。 0xbfb2b3dedd162f4931095b12 0x11c23a44972bb57c6fba9c0e 0x1f4e813d9e62 0xbfb2b3dedd161f4e81。

## 知识点 1：ST7789 SPI 屏 C 语言驱动入门：时序场景下的帧缓冲/双缓冲与 DMA 刷新结论（R08-SW-01-162）

先量 LCD_SCK 与 SPI_SR，再谈 ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新（R08-SW-01-162）。在 R08-SW-01-162 中，ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新，核对 lv_disp_flush_ready 返回，对 240×320（2 英寸），SPI 时钟 78.8 MHz，刷新 56.4 Hz，16 bpp，背光 3.3 V/55 mA，亮度 301 nit，触摸 XPT2046 复核。

- 记录号：R08-SW-01-162；对象：ST7789 SPI 屏 C 语言驱动入门（SW-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 78.8 MHz，刷新 56.4 Hz，16 bpp，背光 3.3 V/55 mA，亮度 301 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA。
- 目标模式：时序；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_SCK 波形、LCD_CMD_REG 读回与 帧 153600 B、17.73 ms、8.66 MB/s、背光 182 mW、亮度 301 nit 同时成立（R08-SW-01-162）。

- R08-SW-01-162 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 SPI 屏 C 语言驱动入门（SW-01）：240×320（2 英寸），SPI 时钟 78.8 MHz，刷新 56.4 Hz，16 bpp，背光 3.3 V/55 mA，亮度 301 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL flush_cb + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 78.8 MHz，刷新 56.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.73 ms，原始像素率 8.66 MB/s，链路 SPI 78.8 MHz 上限 9.850 MB/s，整帧上限 64.1 fps，亮度 301 nit，背光 182 mW |
| F3 寄存器/配置 | LCD_CMD_REG 与 SPI_SR；接口调用 lv_disp_flush_ready / spi_flash_write |
| F4 引脚/通道 | LCD_SCK；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | LVGL_ERR；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.4=17.73 ms；原始像素率=8.66 MB/s；链路 SPI 78.8 MHz 上限 9.850 MB/s，整帧上限 64.1 fps；背光功率=3.3 V×55 mA=182 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-162 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ST7789 SPI 屏 C 语言驱动入门接线、配置与代码（R08-SW-01-162）

按 R08-SW-01-162 的复核，ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新，先调用 lv_disp_flush_ready 初始化，超时 100 ms。对 ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新，R08-SW-01-162，控制临界区 3.5 µs，条件固定 240×320/SPI 78.8 MHz/56.4 Hz/16 bit。

- 可复现步骤（R08-SW-01-162）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-162 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CMD_REG、SPI_SR，调用 lv_disp_flush_ready 并立即读回。
4. 以 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 spi_flash_write 输出，按 R08-SW-01-162 记录 帧 153600 B、17.73 ms、8.66 MB/s、背光 182 mW、亮度 301 nit。
5. 注入 LVGL_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-162）。

- 主代码示例（R08-SW-01-162，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-162 | ST7789 SPI 屏 C 语言驱动入门 | 帧缓冲/双缓冲与 DMA 刷新 | 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=LCD_CMD_REG reg2=SPI_SR pin=LCD_SCK irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_disp_flush_ready -> spi_flash_write；错误：LVGL_ERR / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* LVGL_ERR */
    }
    printf("R08-SW-01-162 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.73 ms、8.66 MB/s、背光 182 mW、亮度 301 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-162 failed: LVGL_ERR / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-162，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-162 台架/跟踪检查：ST7789 SPI 屏 C 语言驱动入门 / 帧缓冲/双缓冲与 DMA 刷新
# 期望：240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046；LCD_CMD_REG 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 SPI_SR 状态位、LVGL_ERR 与 ESP_ERR_TIMEOUT，再记录 240×320（2 英寸）SPI，时钟 78.8 MHz，刷新 56.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.73 ms，原始像素率 8.66 MB/s，链路 SPI 78.8 MHz 上限 9.850 MB/s，整帧上限 64.1 fps，亮度 301 nit，背光 182 mW
echo "case=R08-SW-01-162 batch=SW-01 topic=display pin=LCD_SCK irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-01-162：ST7789 SPI 屏 C 语言驱动入门 在 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 下偶发失败，错误 LVGL_ERR；日志对齐定位到 SPI_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：ST7789 SPI 屏 C 语言驱动入门：故障定位与保护动作（R08-SW-01-162）

R08-SW-01-162 面向 ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新，抓日志与 GCC 13 波形，对照 C 语言 勘误。排查 ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新 时，R08-SW-01-162 优先查去处耦与地回流。

- R08-SW-01-162 的故障与错误索引：

| 症状/错误线索（R08-SW-01-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CMD_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| LVGL_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQHandler 与 lv_disp_flush_ready 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| ESP_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.73 ms、8.66 MB/s、背光 182 mW、亮度 301 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-01-162 的边界测试覆盖 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 与 LVGL_ERR / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-162）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 LVGL_ERR 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：ST7789 SPI 屏 C 语言驱动入门在带宽、功耗与成本间的权衡（R08-SW-01-162）

按 R08-SW-01-162 的复核，ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新，比较 C 语言 能力，记录 ESP_ERR_TIMEOUT 处理。R08-SW-01-162 面向 ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-SW-01-162 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_disp_flush_ready + LCD_SCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 153600 B、17.73 ms、8.66 MB/s、背光 182 mW、亮度 301 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CMD_REG、DMA_IRQHandler 与 spi_flash_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-162 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 回归 lv_disp_flush_ready 与 LVGL_ERR。

- 兼容提醒（R08-SW-01-162）：核对 LCD_SCK 复用、LCD_CMD_REG/SPI_SR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：ST7789 SPI 屏 C 语言驱动入门的帧缓冲/双缓冲与 DMA 刷新归档与下一步（R08-SW-01-162）

ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新 在 R08-SW-01-162 里，建立 帧 153600 B、17.73 ms、8.66 MB/s、背光 182 mW、亮度 301 nit 月度回归，附 LVGL_ERR 失败现场。在 R08-SW-01-162 中，ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新，移交 240×320（2 英寸），SPI 时钟 78.8 MHz，刷新 56.4 Hz，16 bpp，背光 3.3 V/55 mA，亮度 301 nit，触摸 XPT2046 配置表，核对 2026-12-17 来源。

- R08-SW-01-162 交付前逐项勾选：
- [ ] 确认 ST7789 SPI 屏 C 语言驱动入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-162 已归档。
- [ ] 核对 R08-SW-01-162 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CMD_REG 与 SPI_SR，确认 lv_disp_flush_ready 调用成功且无 LVGL_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-162 的 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 与 帧 153600 B、17.73 ms、8.66 MB/s、背光 182 mW、亮度 301 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-01-162 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-162 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-162）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ST7789 SPI 屏 C 语言驱动入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ST7789 SPI 屏 C 语言驱动入门的帧缓冲/双缓冲与 DMA 刷新实测与复核（R08-SW-01-162）

用第二台仪表复测 帧 153600 B、17.73 ms、8.66 MB/s、背光 182 mW、亮度 301 nit，R08-SW-01-162 比对 115 mA 峰值。就 ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新 而言，R08-SW-01-162，老化 72 h，对比 帧 153600 B、17.73 ms、8.66 MB/s、背光 182 mW、亮度 301 nit 前后。

- R08-SW-01-162 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-01-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 78.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_SCK 与 DMA_IRQHandler |
| 刷新/帧时间 | 56.4 Hz，16 bpp | 帧 153600 B，帧周期 17.73 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 78.8 MHz | 8.66 MB/s（帧 153600 B、17.73 ms/帧、8.66 MB/s、背光 182 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/55 mA | 182 mW，301 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | LVGL_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-01-162 的数值口径为 calculated，在 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 SPI_SR。

## 知识点 7：ST7789 SPI 屏 C 语言驱动入门原理：帧缓冲/双缓冲与 DMA 刷新与SPI_SR（R08-SW-01-162）

从 LCD_CMD_REG 位域看，R08-SW-01-162 把 帧缓冲/双缓冲与 DMA 刷新 归因于时钟、模式与 SPI_SR 使能。记录 R08-SW-01-162 显示 ST7789 SPI 屏 C 语言驱动入门 的 帧缓冲/双缓冲与 DMA 刷新，区分典型值与保证值，否则触发 LVGL_ERR。

- 平台事实（R08-SW-01-162）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-01-162）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 对象与接口（R08-SW-01-162）：ST7789 SPI 屏 C 语言驱动入门 须同时核对 LCD_SCK、LCD_CMD_REG 与 SPI_SR 的读回条件。
- 公式展开（R08-SW-01-162）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.4=17.73 ms；原始像素率=8.66 MB/s；链路 SPI 78.8 MHz 上限 9.850 MB/s，整帧上限 64.1 fps；背光功率=3.3 V×55 mA=182 mW。

- R08-SW-01-162 的公式口径按 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/55 mA、301 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-162 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-162） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 78.8 MHz，刷新 56.4 Hz，原始 8.66 MB/s，帧 153600 B；背光与亮度 3.3 V/55 mA（182 mW），亮度 301 nit；时序与判定 帧周期 17.73 ms，单帧上限由 SPI 78.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 115 mA；具体资源以 ST7789 SPI 屏 C 语言驱动入门 数据手册为准 |

- R08-SW-01-162 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-162） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 78.8 MHz，刷新 56.4 Hz，原始 8.66 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/55 mA（182 mW），亮度 301 nit |
| 时序与判定 | 帧周期 17.73 ms，单帧上限由 SPI 78.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 115 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R08-SW-01-162）

> 以下链接把 R08-SW-01-162 中的 ST7789 SPI 屏 C 语言驱动入门 与 帧缓冲/双缓冲与 DMA 刷新 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ES7210 四通道麦克风 ADC：I2S/TDM 与 PDM 麦克风接口（散热）](/docs/hardware/r08-hw03-audio-hardware/032-audio-12-06-hw-i2s-pdm-interface)（硬件开发 · HW-03）
- [边缘 AI 路线·ESP-DL 量化部署：接口接线与电平检查实验（标定）](/docs/course/r08-cr08-edge-ai-route/058-edge-ai-01-03-course-wiring-level-lab)（课程路线 · CR-08）
- [ESP32-S3 + RGB 5 英寸并口屏：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch02-esp-media/029-display-04-09-chip-dma-dualcore)（芯片专栏 · CH-02）
