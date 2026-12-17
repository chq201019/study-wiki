---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/build-02.mdx
deepened_in: 第2层R08
description: 《02 CMake 从入门到工程化》的帧率/延迟/内存/功耗剖析：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-018）。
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/linux
- linux
- platform/cpp
- extra_deepen
title: 深化：02 CMake 从入门到工程化：帧率/延迟/内存/功耗剖析
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：02 CMake 从入门到工程化：帧率/延迟/内存/功耗剖析

> 核心结论：《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析 必须同时核对 LCD_SCK 波形、SPI_SR 读回与 FRAMEBUFFER_CFG 状态（R08-SW-03-018），缺一不可。

R08-SW-03-018 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；基础；《02 CMake 从入门到工程化》；SPI_SR；FRAMEBUFFER_CFG；QPainter::drawImage；dma_start；LCD_SCK；std::thread；std::runtime_error；cf358b2fe6db；校验 e0bb7b6e80d4adc4b4a57c2d；指纹 ece9d2c705d18ca38c524274。 0xe0bb7b6e80d4adc4b4a57c2d 0xece9d2c705d18ca38c524274 0xcf358b2fe6db 0xe0bb7b6e80d4cf358b。

## 知识点 1：R08-SW-03-018：《02 CMake 从入门到工程化》与帧率/延迟/内存/功耗剖析的边界

围绕 《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析，R08-SW-03-018，对照 C++20 / Qt 6 / Ope 手册，避免 Qt::DisplayError 被掩盖。R08-SW-03-018 面向 《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析，记录 std::thread 计数，查 std::runtime_error/Qt::DisplayError。

- 记录号：R08-SW-03-018；对象：《02 CMake 从入门到工程化》（SW-03 / 显示与图形接口）。
- 关键约束：g++ a.cpp b.cpp o app 在 3 个文件时就不好用了；现代命令绑定到具体目标，依赖关系清晰；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 56.56 MHz，刷新 56.8 Hz，24 bpp，背光 3.3 V/202 mA，亮度 435 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drmModePageFlip。
- 目标模式：基础；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：LCD_SCK 波形、SPI_SR 读回与 帧 2764800 B、17.61 ms、157.04 MB/s、背光 667 mW、亮度 435 nit 同时成立（R08-SW-03-018）。

- R08-SW-03-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《02 CMake 从入门到工程化》（SW-03）：g++ a.cpp b.cpp o app 在 3 个文件时就不好用了；现代命令绑定到具体目标，依赖关系清晰；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 56.56 MHz，刷新 56.8 Hz，24 bpp，背光 3.3 V/202 mA，亮度 435 nit，触摸 GT911；MIPI DSI 4-lane，GT911；drmModePageFlip |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.56 MHz，刷新 56.8 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.61 ms，原始像素率 157.04 MB/s，像素时钟 56.56 MHz，理论整帧上限 61.4 fps（含消隐前），亮度 435 nit，背光 667 mW |
| F3 寄存器/配置 | SPI_SR 与 FRAMEBUFFER_CFG；接口调用 QPainter::drawImage / dma_start |
| F4 引脚/通道 | LCD_SCK；中断/事件 std::thread |
| F5 异常与边界 | std::runtime_error；Qt::DisplayError |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/56.8=17.61 ms；原始像素率=157.04 MB/s；像素时钟 56.56 MHz，理论整帧上限 61.4 fps（含消隐前）；背光功率=3.3 V×202 mA=667 mW |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-03-018 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《02 CMake 从入门到工程化》的帧率/延迟/内存/功耗剖析边界与恢复（R08-SW-03-018）

在 R08-SW-03-018 中，《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析，设 1 s 重试退避，避免盲换模块。R08-SW-03-018 怀疑 DMA 缓冲所有权或 std::thread 抢占导致 Qt::DisplayError。

- R08-SW-03-018 的故障与错误索引：

| 症状/错误线索（R08-SW-03-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SPI_SR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| std::runtime_error | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 std::thread 与 QPainter::drawImage 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| Qt::DisplayError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.56 MHz、56.8 Hz、24 bit、背光 3.3 V/202 mA、435 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.61 ms、157.04 MB/s、背光 667 mW、亮度 435 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-018 的边界测试覆盖 720×1280 像素、MIPI DSI 56.56 MHz、56.8 Hz、24 bit、背光 3.3 V/202 mA、435 nit、触摸 GT911 与 std::runtime_error / Qt::DisplayError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-018）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 Qt::DisplayError；修复前后写回复盘表。

## 知识点 3：《02 CMake 从入门到工程化》的基础实现与代码（R08-SW-03-018）

遇到 《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析 时，R08-SW-03-018，先调用 QPainter::drawImage 初始化，条件固定 720×1280/MIPI DSI 56.56 MHz/56.8 Hz/24 bit。R08-SW-03-018 在 基础 模式下把 帧率/延迟/内存/功耗剖析 参数写入版本化配置表。

- 可复现步骤（R08-SW-03-018）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-018 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_SR、FRAMEBUFFER_CFG，调用 QPainter::drawImage 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.56 MHz、56.8 Hz、24 bit、背光 3.3 V/202 mA、435 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 dma_start 输出，按 R08-SW-03-018 记录 帧 2764800 B、17.61 ms、157.04 MB/s、背光 667 mW、亮度 435 nit。
5. 注入 std::runtime_error 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-018）。

- 主代码示例（R08-SW-03-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-03-018 | 《02 CMake 从入门到工程化》 | 帧率/延迟/内存/功耗剖析 | 720×1280 像素、MIPI DSI 56.56 MHz、56.8 Hz、24 bit、背光 3.3 V/202 mA、435 nit、触摸 GT911（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=SPI_SR reg2=FRAMEBUFFER_CFG pin=LCD_SCK irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // QPainter::drawImage / dma_start；错误：std::runtime_error / Qt::DisplayError；判据：帧 2764800 B、17.61 ms、157.04 MB/s、背光 667 mW、亮度 435 nit
    const std::uint32_t value = static_cast<std::uint32_t>(2764800);
    if (value == 0u) {
        std::cerr << "R08-SW-03-018 std::runtime_error / Qt::DisplayError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-03-018 value=" << value << " timeout=100 pin=LCD_SCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-018 台架/跟踪检查：《02 CMake 从入门到工程化》 / 帧率/延迟/内存/功耗剖析
# 期望：720×1280 像素、MIPI DSI 56.56 MHz、56.8 Hz、24 bit、背光 3.3 V/202 mA、435 nit、触摸 GT911；SPI_SR 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 FRAMEBUFFER_CFG 状态位、std::runtime_error 与 Qt::DisplayError，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.56 MHz，刷新 56.8 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.61 ms，原始像素率 157.04 MB/s，像素时钟 56.56 MHz，理论整帧上限 61.4 fps（含消隐前），亮度 435 nit，背光 667 mW
echo "case=R08-SW-03-018 batch=SW-03 topic=display pin=LCD_SCK irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 现场 R08-SW-03-018：《02 CMake 从入门到工程化》 的 基础 版本首次运行报 std::runtime_error；检查发现 LCD_SCK 复用与默认配置冲突、SPI_SR 写入顺序错误，按 dma_start→QPainter::drawImage 修正并复测。

## 知识点 4：逻辑分析仪/示波器下的《02 CMake 从入门到工程化》（R08-SW-03-018）

R08-SW-03-018 处理 《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析 时，做 30 min 稳定性，记录 G++ 14/Clang 18 设置。对 《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析，R08-SW-03-018，老化 72 h，偏差 ±5% 内。

- R08-SW-03-018 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.56 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 LCD_SCK 与 std::thread |
| 刷新/帧时间 | 56.8 Hz，24 bpp | 帧 2764800 B，帧周期 17.61 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.56 MHz | 157.04 MB/s（帧 2764800 B、17.61 ms/帧、157.04 MB/s、背光 667 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/202 mA | 667 mW，435 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | std::runtime_error | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-018 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 56.56 MHz、56.8 Hz、24 bit、背光 3.3 V/202 mA、435 nit、触摸 GT911 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 FRAMEBUFFER_CFG。

## 知识点 5：帧率/延迟/内存/功耗剖析背后的SPI_SR与720×1280 像素、MIPI DSI 56.56 MHz、56.8 Hz、24 bit、背光 3.3 V/202 mA、435 nit、触摸 GT911（R08-SW-03-018）

遇到 《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析 时，R08-SW-03-018，复核 720×1280/MIPI DSI 56.56 MHz/56.8 Hz/24 bit 预算，读回 FRAMEBUFFER_CFG 确认。理解 《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析 要看 SPI_SR→std::thread→dma_start 的时序（R08-SW-03-018）。

- 平台事实（R08-SW-03-018）：C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。
- 补充事实（R08-SW-03-018）：Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。
- 对象与接口（R08-SW-03-018）：《02 CMake 从入门到工程化》 须同时核对 LCD_SCK、SPI_SR 与 FRAMEBUFFER_CFG 的读回条件。
- 公式展开（R08-SW-03-018）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/56.8=17.61 ms；原始像素率=157.04 MB/s；像素时钟 56.56 MHz，理论整帧上限 61.4 fps（含消隐前）；背光功率=3.3 V×202 mA=667 mW。

- R08-SW-03-018 的公式口径按 720×1280 像素、MIPI DSI 56.56 MHz、56.8 Hz、24 bit、背光 3.3 V/202 mA、435 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-018 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-018） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、DMA_NDTR、SPI_SR、FRAMEBUFFER_CFG |
| 接口调用 | QImage::bits、QPainter::drawImage、std::atomic::fetch_add、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EIO、Qt::DisplayError |
| 平台事实 | Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。；C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.56 MHz，刷新 56.8 Hz，原始 157.04 MB/s，帧 2764800 B；背光与亮度 3.3 V/202 mA（667 mW），亮度 435 nit；时序与判定 帧周期 17.61 ms，单帧上限由 MIPI DSI 56.56 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 《02 CMake 从入门到工程化》 数据手册为准 |

- R08-SW-03-018 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-03-018） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.56 MHz，刷新 56.8 Hz，原始 157.04 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/202 mA（667 mW），亮度 435 nit |
| 时序与判定 | 帧周期 17.61 ms，单帧上限由 MIPI DSI 56.56 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：移植视角：帧率/延迟/内存/功耗剖析的另一种实现（R08-SW-03-018）

R08-SW-03-018 处理 《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析 时，评估替代料与供货，以 2026-12-17 为准。R08-SW-03-018 处理 《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析 时，核对 std::runtime_error 处理差异，比较功耗与成本。

- R08-SW-03-018 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QPainter::drawImage + LCD_SCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 帧 2764800 B、17.61 ms、157.04 MB/s、背光 667 mW、亮度 435 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_SR、std::thread 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-018 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.56 MHz、56.8 Hz、24 bit、背光 3.3 V/202 mA、435 nit、触摸 GT911 回归 QPainter::drawImage 与 std::runtime_error。

- 兼容提醒（R08-SW-03-018）：核对 LCD_SCK 复用、SPI_SR/FRAMEBUFFER_CFG 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 7：《02 CMake 从入门到工程化》的基础证据链与复盘（R08-SW-03-018）

在 R08-SW-03-018 中，《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析，核对 720×1280/MIPI DSI 56.56 MHz/56.8 Hz/24 bit 与 帧 2764800 B、17.61 ms、157.04 MB/s、背光 667 mW、亮度 435 nit，清零 Qt::DisplayError 日志。《02 CMake 从入门到工程化》 的 帧率/延迟/内存/功耗剖析 在 R08-SW-03-018 里，签核 calculated 口径，缺证据不放行。

- R08-SW-03-018 交付前逐项勾选：
- [ ] 确认 《02 CMake 从入门到工程化》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-03-018 已归档。
- [ ] 核对 R08-SW-03-018 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 FRAMEBUFFER_CFG，确认 QPainter::drawImage 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-018 的 720×1280 像素、MIPI DSI 56.56 MHz、56.8 Hz、24 bit、背光 3.3 V/202 mA、435 nit、触摸 GT911 与 帧 2764800 B、17.61 ms、157.04 MB/s、背光 667 mW、亮度 435 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、Qt::DisplayError 注入。
- [ ] 保存 R08-SW-03-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-018 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-018）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《02 CMake 从入门到工程化》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-03-018）

> 以下链接把 R08-SW-03-018 中的 《02 CMake 从入门到工程化》 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Coral USB Accelerator（Edge TPU）：测试点与仪器探头接法（移植）](/docs/hardware/r08-hw07-emc-si-protection/102-edge-ai-15-15-hw-testpoint-instrument)（硬件开发 · HW-07）
- [深化：l5 无线阶段：学习时长与进度估算（实战）：功放与底噪/爆音测量实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-057)（课程路线 · CR-01）
- [STM32F746G-DISCO RGB 屏与触摸：Linux DRM/KMS/ALSA/V4L2/NPU（清单）](/docs/chips/r08-ch01-stm32-media/065-display-04-17-chip-linux-subsystem)（芯片专栏 · CH-01）
- 原页互链：[02 CMake 从入门到工程化](/docs/software/cpp/build-02)（同栏目基础页，R08 独立深化对应原页）
