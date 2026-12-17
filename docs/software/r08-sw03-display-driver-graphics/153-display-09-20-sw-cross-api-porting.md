---
category: software
description: ST7796 SPI 屏 C++ 字体渲染与图片解码的跨平台 API 对照与移植：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-199）。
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
- topic/rtos
- rtos
- platform/cpp
- new
title: ST7796 SPI 屏 C++ 字体渲染与图片解码：跨平台 API 对照与移植（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7796 SPI 屏 C++ 字体渲染与图片解码：跨平台 API 对照与移植（低功耗）

> 记录 R08-SW-03-199：SW-03 的 ST7796 SPI 屏 C++ 字体渲染与图片解码 在 跨平台 API 对照与移植 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-SW-03-199 索引：sw-cross-api-porting；跨平台 API 对照与移植；低功耗；ST7796 SPI 屏 C++ 字体渲染与图片解码；SPI_SR；std::atomic＜uint32_t>；std::atomic::fetch_add；QImage::bits；LCD_SCK；timerfd；EIO；a1f56afab5ff；校验 384965ed6c8946417cde6ee4；指纹 314613dfdf1a215a4d4b174b。 0x384965ed6c8946417cde6ee4 0x314613dfdf1a215a4d4b174b 0xa1f56afab5ff 0x384965ed6c89a1f56a。

## 知识点 1：边界先行：ST7796 SPI 屏 C++ 字体渲染与图片解码的跨平台 API 对照与移植（R08-SW-03-199）

R08-SW-03-199 面向 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植，读回 std::atomic＜uint32_t> 状态，按 calculated 留痕。R08-SW-03-199 面向 ST7796 SPI 屏 C++ 字体渲染与图片解码，按 C++20 / Qt 6 / Ope 核对 LCD_SCK、SPI_SR 与 EIO。

- 记录号：R08-SW-03-199；对象：ST7796 SPI 屏 C++ 字体渲染与图片解码（SW-03 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 77.4 MHz，刷新 27.7 Hz，16 bpp，背光 3.3 V/93 mA，亮度 338 nit，触摸 FT6236；ST7796S；LVGL + PNG 解码。
- 目标模式：低功耗；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：LCD_SCK 波形、SPI_SR 读回与 帧 307200 B、36.10 ms、8.51 MB/s、背光 307 mW、亮度 338 nit 同时成立（R08-SW-03-199）。

- R08-SW-03-199 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7796 SPI 屏 C++ 字体渲染与图片解码（SW-03）：320×480（4 英寸），SPI 时钟 77.4 MHz，刷新 27.7 Hz，16 bpp，背光 3.3 V/93 mA，亮度 338 nit，触摸 FT6236；ST7796S；LVGL + PNG 解码 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 77.4 MHz，刷新 27.7 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 36.10 ms，原始像素率 8.51 MB/s，链路 SPI 77.4 MHz 上限 9.675 MB/s，整帧上限 31.5 fps，亮度 338 nit，背光 307 mW |
| F3 寄存器/配置 | SPI_SR 与 std::atomic＜uint32_t>；接口调用 std::atomic::fetch_add / QImage::bits |
| F4 引脚/通道 | LCD_SCK；中断/事件 timerfd |
| F5 异常与边界 | EIO；std::runtime_error |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.7=36.10 ms；原始像素率=8.51 MB/s；链路 SPI 77.4 MHz 上限 9.675 MB/s，整帧上限 31.5 fps；背光功率=3.3 V×93 mA=307 mW |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-03-199 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ST7796 SPI 屏 C++ 字体渲染与图片解码验收清单与归档（R08-SW-03-199）

在 R08-SW-03-199 中，ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植，核对 320×480/SPI 77.4 MHz/27.7 Hz/16 bit 与 帧 307200 B、36.10 ms、8.51 MB/s、背光 307 mW、亮度 338 nit，核对 QImage::bits 输出。围绕 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植，R08-SW-03-199，写明 SPI_SR 敏感位，清零 std::runtime_error 日志。

- R08-SW-03-199 交付前逐项勾选：
- [ ] 确认 ST7796 SPI 屏 C++ 字体渲染与图片解码 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-03-199 已归档。
- [ ] 核对 R08-SW-03-199 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 std::atomic＜uint32_t>，确认 std::atomic::fetch_add 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-199 的 320×480 像素、SPI 77.4 MHz、27.7 Hz、16 bit、背光 3.3 V/93 mA、338 nit、触摸 FT6236 与 帧 307200 B、36.10 ms、8.51 MB/s、背光 307 mW、亮度 338 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-03-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-199 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-199）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ST7796 SPI 屏 C++ 字体渲染与图片解码 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：ST7796 SPI 屏 C++ 字体渲染与图片解码的跨平台 API 对照与移植（R08-SW-03-199）

按 R08-SW-03-199 的复核，ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植，计算 帧 307200 B、36.10 ms、8.51 MB/s、背光 307 mW、亮度 338 nit 余量，关注 std::runtime_error 边界。就 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植 而言，R08-SW-03-199，按 帧 307200 B、36.10 ms/帧、8.51 MB/s、背光 307 mW 估算，受 320×480/SPI 77.4 MHz/27.7 Hz/16 bit 限制。

- 平台事实（R08-SW-03-199）：C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。
- 补充事实（R08-SW-03-199）：C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。
- 对象与接口（R08-SW-03-199）：ST7796 SPI 屏 C++ 字体渲染与图片解码 须同时核对 LCD_SCK、SPI_SR 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-03-199）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.7=36.10 ms；原始像素率=8.51 MB/s；链路 SPI 77.4 MHz 上限 9.675 MB/s，整帧上限 31.5 fps；背光功率=3.3 V×93 mA=307 mW。

- R08-SW-03-199 的公式口径按 320×480 像素、SPI 77.4 MHz、27.7 Hz、16 bit、背光 3.3 V/93 mA、338 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-199 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-199） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、DMA_NDTR、SPI_SR、FRAMEBUFFER_CFG |
| 接口调用 | QImage::bits、QPainter::drawImage、std::atomic::fetch_add、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EIO、Qt::DisplayError |
| 平台事实 | Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。；C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 77.4 MHz，刷新 27.7 Hz，原始 8.51 MB/s，帧 307200 B；背光与亮度 3.3 V/93 mA（307 mW），亮度 338 nit；时序与判定 帧周期 36.10 ms，单帧上限由 SPI 77.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 153 mA；具体资源以 ST7796 SPI 屏 C++ 字体渲染与图片解码 数据手册为准 |

- R08-SW-03-199 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-03-199） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 77.4 MHz，刷新 27.7 Hz，原始 8.51 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/93 mA（307 mW），亮度 338 nit |
| 时序与判定 | 帧周期 36.10 ms，单帧上限由 SPI 77.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 153 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：可复现步骤：ST7796 SPI 屏 C++ 字体渲染与图片解码的跨平台 API 对照与移植（R08-SW-03-199）

按 R08-SW-03-199 的复核，ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植，保存 LCD_SCK 波形，保留 std::runtime_error 现场。在 R08-SW-03-199 中，ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植，写 std::atomic＜uint32_t> 后立即校验，条件固定 320×480/SPI 77.4 MHz/27.7 Hz/16 bit。

- 可复现步骤（R08-SW-03-199）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-199 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_SR、std::atomic＜uint32_t>，调用 std::atomic::fetch_add 并立即读回。
4. 以 320×480 像素、SPI 77.4 MHz、27.7 Hz、16 bit、背光 3.3 V/93 mA、338 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 QImage::bits 输出，按 R08-SW-03-199 记录 帧 307200 B、36.10 ms、8.51 MB/s、背光 307 mW、亮度 338 nit。
5. 注入 EIO 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-199）。

- 主代码示例（R08-SW-03-199，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-03-199 | ST7796 SPI 屏 C++ 字体渲染与图片解码 | 跨平台 API 对照与移植 | 320×480 像素、SPI 77.4 MHz、27.7 Hz、16 bit、背光 3.3 V/93 mA、338 nit、触摸 FT6236（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=SPI_SR reg2=std::atomic<uint32_t> pin=LCD_SCK irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // std::atomic::fetch_add / QImage::bits；错误：EIO / std::runtime_error；判据：帧 307200 B、36.10 ms、8.51 MB/s、背光 307 mW、亮度 338 nit
    const std::uint32_t value = static_cast<std::uint32_t>(307200);
    if (value == 0u) {
        std::cerr << "R08-SW-03-199 EIO / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-03-199 value=" << value << " timeout=100 pin=LCD_SCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-199，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-199 台架/跟踪检查：ST7796 SPI 屏 C++ 字体渲染与图片解码 / 跨平台 API 对照与移植
# 期望：320×480 像素、SPI 77.4 MHz、27.7 Hz、16 bit、背光 3.3 V/93 mA、338 nit、触摸 FT6236；SPI_SR 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、EIO 与 std::runtime_error，再记录 320×480（4 英寸）SPI，时钟 77.4 MHz，刷新 27.7 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 36.10 ms，原始像素率 8.51 MB/s，链路 SPI 77.4 MHz 上限 9.675 MB/s，整帧上限 31.5 fps，亮度 338 nit，背光 307 mW
echo "case=R08-SW-03-199 batch=SW-03 topic=display pin=LCD_SCK irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 现场 R08-SW-03-199：ST7796 SPI 屏 C++ 字体渲染与图片解码 的 低功耗 版本首次运行报 EIO；检查发现 LCD_SCK 复用与默认配置冲突、SPI_SR 写入顺序错误，按 QImage::bits→std::atomic::fetch_add 修正并复测。

## 知识点 5：测量记录：跨平台 API 对照与移植在ST7796 SPI 屏 C++ 字体渲染与图片解码上的表现（R08-SW-03-199）

在 R08-SW-03-199 中，ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植，对比前后 SPI_SR 读回，绑定 QImage::bits 输出。记录 R08-SW-03-199 显示 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植，核对 数据手册/官方文档 版本，查 EIO 次数。

- R08-SW-03-199 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 77.4 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 LCD_SCK 与 timerfd |
| 刷新/帧时间 | 27.7 Hz，16 bpp | 帧 307200 B，帧周期 36.10 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.4 MHz | 8.51 MB/s（帧 307200 B、36.10 ms/帧、8.51 MB/s、背光 307 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/93 mA | 307 mW，338 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EIO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-199 的数值口径为 calculated，在 320×480 像素、SPI 77.4 MHz、27.7 Hz、16 bit、背光 3.3 V/93 mA、338 nit、触摸 FT6236 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 std::atomic＜uint32_t>。

## 知识点 6：ST7796 SPI 屏 C++ 字体渲染与图片解码常见失败模式与std::runtime_error（R08-SW-03-199）

R08-SW-03-199 针对 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植，对比空载与满载 帧 307200 B、36.10 ms、8.51 MB/s、背光 307 mW、亮度 338 nit，记录 320×480/SPI 77.4 MHz/27.7 Hz/16 bit。对 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植，R08-SW-03-199，检查 DMA 缓冲所有权，确认 3.3 V 稳定。

- R08-SW-03-199 的故障与错误索引：

| 症状/错误线索（R08-SW-03-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SPI_SR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EIO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 timerfd 与 std::atomic::fetch_add 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| std::runtime_error | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 77.4 MHz、27.7 Hz、16 bit、背光 3.3 V/93 mA、338 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、36.10 ms、8.51 MB/s、背光 307 mW、亮度 338 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-199 的边界测试覆盖 320×480 像素、SPI 77.4 MHz、27.7 Hz、16 bit、背光 3.3 V/93 mA、338 nit、触摸 FT6236 与 EIO / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-199）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 std::runtime_error；修复前后写回复盘表。

## 知识点 7：跨平台 API 对照与移植选型：ST7796 SPI 屏 C++ 字体渲染与图片解码的替代与边界（R08-SW-03-199）

就 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植 而言，R08-SW-03-199，保留最小回退路径，评估 0.5% 余量。对 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 跨平台 API 对照与移植，R08-SW-03-199，记录 帧 307200 B、36.10 ms/帧、8.51 MB/s、背光 307 mW 对照，复测 帧 307200 B、36.10 ms、8.51 MB/s、背光 307 mW、亮度 338 nit。

- R08-SW-03-199 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + std::atomic::fetch_add + LCD_SCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 帧 307200 B、36.10 ms、8.51 MB/s、背光 307 mW、亮度 338 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_SR、timerfd 与 QImage::bits 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-199 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 77.4 MHz、27.7 Hz、16 bit、背光 3.3 V/93 mA、338 nit、触摸 FT6236 回归 std::atomic::fetch_add 与 EIO。

- 兼容提醒（R08-SW-03-199）：核对 LCD_SCK 复用、SPI_SR/std::atomic＜uint32_t> 位域与 timerfd 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-03-199）

> 以下链接把 R08-SW-03-199 中的 ST7796 SPI 屏 C++ 字体渲染与图片解码 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：跨平台接口选型与替代（干扰）](/docs/hardware/r08-hw08-wiring-test/049-audio-08-20-hw-cross-platform-selection)（硬件开发 · HW-08）
- [面试与认证·I2S 时钟与功放题：硬件设计路线与 EMC 实验（干扰）](/docs/course/r08-cr10-production-interview/011-audio-03-19-course-hardware-route)（课程路线 · CR-10）
- [STM32N6570-DK Neural-ART NPU：跨系列能力差异对照（清单）](/docs/chips/r08-ch01-stm32-media/032-edge-ai-14-13-chip-cross-series-diff)（芯片专栏 · CH-01）
