---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/build-01.mdx
deepened_in: 第2层R08
description: 《01 构建与工具链》的帧率/延迟/内存/功耗剖析：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-031）。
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
- platform/cpp
- extra_deepen
title: 深化：01 构建与工具链：帧率/延迟/内存/功耗剖析（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：01 构建与工具链：帧率/延迟/内存/功耗剖析（干扰）

> 实测导向（R08-SW-03-031）：《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析 采用 calculated 口径，数值条件为 800×480 像素、RGB 24.04 MHz、58.0 Hz、24 bit、背光 5 V/254 mA、398 nit、触摸 FT6236，禁止把计算值当实测。

R08-SW-03-031 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；干扰；《01 构建与工具链》；FRAMEBUFFER_CFG；DMA_NDTR；dma_start；std::atomic::fetch_add；LCD_DC；futex_wake；EIO；bb331866f4ce；校验 75b205610b48ec3ae470d9a3；指纹 c35a9c894ccf98432afeac5d。 0x75b205610b48ec3ae470d9a3 0xc35a9c894ccf98432afeac5d 0xbb331866f4ce 0x75b205610b48bb3318。

## 知识点 1：R08-SW-03-031：《01 构建与工具链》与帧率/延迟/内存/功耗剖析的边界

对 《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析，R08-SW-03-031，区分手册值与台架值，并记录 EIO。记录 R08-SW-03-031 显示 《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析，检查 EIO 边界，避免 Qt::DisplayError 被掩盖。

- 记录号：R08-SW-03-031；对象：《01 构建与工具链》（SW-03 / 显示与图形接口）。
- 关键约束：这里解决一个问题：为什么"我这边能编译，他那边一堆 undefined reference"，以及怎么用 CMake 管理一个真正的工程；C++ 的构建模型继承自 C，是 1970 年代的设计—— 分离编译 + 文本包含；R08 参照模块：800×480（5 英寸），RGB 时钟 24.04 MHz，刷新 58 Hz，24 bpp，背光 5 V/254 mA，亮度 398 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；双帧缓冲 + SDRAM。
- 目标模式：干扰；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：LCD_DC 波形、FRAMEBUFFER_CFG 读回与 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1270 mW、亮度 398 nit 同时成立（R08-SW-03-031）。

- R08-SW-03-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 构建与工具链》（SW-03）：这里解决一个问题：为什么"我这边能编译，他那边一堆 undefined reference"，以及怎么用 CMake 管理一个真正的工程；C++ 的构建模型继承自 C，是 1970 年代的设计—— 分离编译 + 文本包含；R08 参照模块：800×480（5 英寸），RGB 时钟 24.04 MHz，刷新 58 Hz，24 bpp，背光 5 V/254 mA，亮度 398 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；双帧缓冲 + SDRAM |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.04 MHz，刷新 58.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.24 ms，原始像素率 66.82 MB/s，像素时钟 24.04 MHz，理论整帧上限 62.6 fps（含消隐前），亮度 398 nit，背光 1270 mW |
| F3 寄存器/配置 | FRAMEBUFFER_CFG 与 DMA_NDTR；接口调用 dma_start / std::atomic::fetch_add |
| F4 引脚/通道 | LCD_DC；中断/事件 futex_wake |
| F5 异常与边界 | EIO；Qt::DisplayError |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.0=17.24 ms；原始像素率=66.82 MB/s；像素时钟 24.04 MHz，理论整帧上限 62.6 fps（含消隐前）；背光功率=5 V×254 mA=1270 mW |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-03-031 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：《01 构建与工具链》的帧率/延迟/内存/功耗剖析（R08-SW-03-031）

R08-SW-03-031 留档 CSV、寄存器转储与 std::atomic::fetch_add 测试脚本版本。记录 R08-SW-03-031 显示 《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析，建立 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1270 mW、亮度 398 nit 月度回归，附 EIO 失败现场。

- R08-SW-03-031 交付前逐项勾选：
- [ ] 确认 《01 构建与工具链》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-03-031 已归档。
- [ ] 核对 R08-SW-03-031 的 LCD_DC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FRAMEBUFFER_CFG 与 DMA_NDTR，确认 dma_start 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-031 的 800×480 像素、RGB 24.04 MHz、58.0 Hz、24 bit、背光 5 V/254 mA、398 nit、触摸 FT6236 与 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1270 mW、亮度 398 nit。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、Qt::DisplayError 注入。
- [ ] 保存 R08-SW-03-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-031）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《01 构建与工具链》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《01 构建与工具链》的帧率/延迟/内存/功耗剖析：手册口径（R08-SW-03-031）

R08-SW-03-031 的机制起点是 FRAMEBUFFER_CFG 与 DMA_NDTR，读回值须匹配 800×480/RGB 24.04 MHz/58 Hz/24 bit。遇到 《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析 时，R08-SW-03-031，用 LCD_DC 解释 futex_wake，对照 C++20 / Qt 6 / Ope 手册。

- 平台事实（R08-SW-03-031）：C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。
- 补充事实（R08-SW-03-031）：Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。
- 对象与接口（R08-SW-03-031）：《01 构建与工具链》 须同时核对 LCD_DC、FRAMEBUFFER_CFG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-03-031）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.0=17.24 ms；原始像素率=66.82 MB/s；像素时钟 24.04 MHz，理论整帧上限 62.6 fps（含消隐前）；背光功率=5 V×254 mA=1270 mW。

- R08-SW-03-031 的公式口径按 800×480 像素、RGB 24.04 MHz、58.0 Hz、24 bit、背光 5 V/254 mA、398 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-031 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-031） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、DMA_NDTR、SPI_SR、FRAMEBUFFER_CFG |
| 接口调用 | QImage::bits、QPainter::drawImage、std::atomic::fetch_add、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EIO、Qt::DisplayError |
| 平台事实 | Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。；C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.04 MHz，刷新 58.0 Hz，原始 66.82 MB/s，帧 1152000 B；背光与亮度 5 V/254 mA（1270 mW），亮度 398 nit；时序与判定 帧周期 17.24 ms，单帧上限由 RGB 24.04 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 314 mA；具体资源以 《01 构建与工具链》 数据手册为准 |

- R08-SW-03-031 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-03-031） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.04 MHz，刷新 58.0 Hz，原始 66.82 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/254 mA（1270 mW），亮度 398 nit |
| 时序与判定 | 帧周期 17.24 ms，单帧上限由 RGB 24.04 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 314 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：排错路径：帧率/延迟/内存/功耗剖析与DMA_NDTR（R08-SW-03-031）

对 《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析，R08-SW-03-031，回溯 futex_wake 抢占，验证 futex_wake 与日志。在 R08-SW-03-031 中，《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析，设 1 s 重试退避，避免盲换模块。

- R08-SW-03-031 的故障与错误索引：

| 症状/错误线索（R08-SW-03-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 FRAMEBUFFER_CFG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EIO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 futex_wake 与 dma_start 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| Qt::DisplayError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.04 MHz、58.0 Hz、24 bit、背光 5 V/254 mA、398 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1270 mW、亮度 398 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-031 的边界测试覆盖 800×480 像素、RGB 24.04 MHz、58.0 Hz、24 bit、背光 5 V/254 mA、398 nit、触摸 FT6236 与 EIO / Qt::DisplayError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-031）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 Qt::DisplayError；修复前后写回复盘表。

## 知识点 5：逻辑分析仪/示波器下的《01 构建与工具链》（R08-SW-03-031）

遇到 《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析 时，R08-SW-03-031，测 P95 与超差次数，核对 800×480/RGB 24.04 MHz/58 Hz/24 bit。《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析 在 R08-SW-03-031 里，连续记录 100 次，绑定 std::atomic::fetch_add 输出。

- R08-SW-03-031 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.04 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 LCD_DC 与 futex_wake |
| 刷新/帧时间 | 58.0 Hz，24 bpp | 帧 1152000 B，帧周期 17.24 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.04 MHz | 66.82 MB/s（帧 1152000 B、17.24 ms/帧、66.82 MB/s、背光 1270 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/254 mA | 1270 mW，398 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EIO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-031 的数值口径为 calculated，在 800×480 像素、RGB 24.04 MHz、58.0 Hz、24 bit、背光 5 V/254 mA、398 nit、触摸 FT6236 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 DMA_NDTR。

## 知识点 6：帧率/延迟/内存/功耗剖析实操：《01 构建与工具链》接线与初始化（R08-SW-03-031）

对 《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析，R08-SW-03-031，导出 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1270 mW、亮度 398 nit 记录，核对 5.0 V 供电。对 《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析，R08-SW-03-031，核对 EIO 返回分支，保存 G++ 14/Clang 18 输出。

- 可复现步骤（R08-SW-03-031）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-031 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FRAMEBUFFER_CFG、DMA_NDTR，调用 dma_start 并立即读回。
4. 以 800×480 像素、RGB 24.04 MHz、58.0 Hz、24 bit、背光 5 V/254 mA、398 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 std::atomic::fetch_add 输出，按 R08-SW-03-031 记录 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1270 mW、亮度 398 nit。
5. 注入 EIO 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-031）。

- 主代码示例（R08-SW-03-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-03-031 | 《01 构建与工具链》 | 帧率/延迟/内存/功耗剖析 | 800×480 像素、RGB 24.04 MHz、58.0 Hz、24 bit、背光 5 V/254 mA、398 nit、触摸 FT6236（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=FRAMEBUFFER_CFG reg2=DMA_NDTR pin=LCD_DC irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / std::atomic::fetch_add；错误：EIO / Qt::DisplayError；判据：帧 1152000 B、17.24 ms、66.82 MB/s、背光 1270 mW、亮度 398 nit
    const std::uint32_t value = static_cast<std::uint32_t>(1152000);
    if (value == 0u) {
        std::cerr << "R08-SW-03-031 EIO / Qt::DisplayError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-03-031 value=" << value << " timeout=100 pin=LCD_DC" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-031 台架/跟踪检查：《01 构建与工具链》 / 帧率/延迟/内存/功耗剖析
# 期望：800×480 像素、RGB 24.04 MHz、58.0 Hz、24 bit、背光 5 V/254 mA、398 nit、触摸 FT6236；FRAMEBUFFER_CFG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EIO 与 Qt::DisplayError，再记录 800×480（5 英寸）RGB，时钟 24.04 MHz，刷新 58.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.24 ms，原始像素率 66.82 MB/s，像素时钟 24.04 MHz，理论整帧上限 62.6 fps（含消隐前），亮度 398 nit，背光 1270 mW
echo "case=R08-SW-03-031 batch=SW-03 topic=display pin=LCD_DC irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 复盘 R08-SW-03-031：《01 构建与工具链》 在 800×480 像素、RGB 24.04 MHz、58.0 Hz、24 bit、背光 5 V/254 mA、398 nit、触摸 FT6236 下偶发失败，错误 EIO；日志对齐定位到 DMA_NDTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：帧率/延迟/内存/功耗剖析选型：《01 构建与工具链》的替代与边界（R08-SW-03-031）

按 R08-SW-03-031 的复核，《01 构建与工具链》 的 帧率/延迟/内存/功耗剖析，先对齐 5.0 V 与 LCD_DC，绑定 C++20 / Qt 6 / Ope 版本。移植 《01 构建与工具链》 时，R08-SW-03-031 先对齐 5.0 V、LCD_DC 与 FRAMEBUFFER_CFG。

- R08-SW-03-031 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + LCD_DC | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1270 mW、亮度 398 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FRAMEBUFFER_CFG、futex_wake 与 std::atomic::fetch_add 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-031 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.04 MHz、58.0 Hz、24 bit、背光 5 V/254 mA、398 nit、触摸 FT6236 回归 dma_start 与 EIO。

- 兼容提醒（R08-SW-03-031）：核对 LCD_DC 复用、FRAMEBUFFER_CFG/DMA_NDTR 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-03-031）

> 以下链接把 R08-SW-03-031 中的 《01 构建与工具链》 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：10 ADC 读模拟量：RGB 并口与 MIPI DSI/LVDS/eDP（低功耗）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-048)（硬件开发 · HW-03）
- [实战路线·麦克风录音削波与噪声：常见卡点与突破路径（量化）](/docs/course/r08-cr09-project-fault-route/021-audio-05-14-course-stuck-points)（课程路线 · CR-09）
- [MSP430F5529 ADC 麦克风与 PWM 音频：选型替代与供货（压测）](/docs/chips/r08-ch05-avr-8051-msp430/049-audio-11-20-chip-selection-alternate)（芯片专栏 · CH-05）
- 原页互链：[01 构建与工具链](/docs/software/cpp/build-01)（同栏目基础页，R08 独立深化对应原页）
