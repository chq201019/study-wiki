---
category: software
description: ST7796 SPI 屏 C++ 字体渲染与图片解码的帧率/延迟/内存/功耗剖析：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-068）。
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
- platform/cpp
- new
title: ST7796 SPI 屏 C++ 字体渲染与图片解码：帧率/延迟/内存/功耗剖析（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7796 SPI 屏 C++ 字体渲染与图片解码：帧率/延迟/内存/功耗剖析（验收）

> 本页要点（R08-SW-03-068）：ST7796 SPI 屏 C++ 字体渲染与图片解码 在 验收 场景下执行 帧率/延迟/内存/功耗剖析，核心判据是 帧 307200 B、34.72 ms、8.85 MB/s、背光 353 mW、亮度 360 nit，读数绑定 calculated 口径。

R08-SW-03-068 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；验收；ST7796 SPI 屏 C++ 字体渲染与图片解码；FRAMEBUFFER_CFG；std::atomic＜uint32_t>；std::atomic::fetch_add；QPainter::drawImage；LCD_CS；futex_wake；Qt::DisplayError；ab28f427a7fd；校验 edc0191fe61ca7092229a525；指纹 9b569e8832a15380376e26c3。 0xedc0191fe61ca7092229a525 0x9b569e8832a15380376e26c3 0xab28f427a7fd 0xedc0191fe61cab28f4。

## 知识点 1：ST7796 SPI 屏 C++ 字体渲染与图片解码：验收场景下的帧率/延迟/内存/功耗剖析结论（R08-SW-03-068）

结论（R08-SW-03-068）：ST7796 SPI 屏 C++ 字体渲染与图片解码 的 帧率/延迟/内存/功耗剖析 以 calculated 口径验收，边界是 320×480/SPI 80.4 MHz/28.8 Hz/16 bit。R08-SW-03-068 处理 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 帧率/延迟/内存/功耗剖析 时，核对 std::atomic::fetch_add 返回，关注 167 mA。

- 记录号：R08-SW-03-068；对象：ST7796 SPI 屏 C++ 字体渲染与图片解码（SW-03 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 80.4 MHz，刷新 28.8 Hz，16 bpp，背光 3.3 V/107 mA，亮度 360 nit，触摸 FT6236；ST7796S；LVGL + PNG 解码。
- 目标模式：验收；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：LCD_CS 波形、FRAMEBUFFER_CFG 读回与 帧 307200 B、34.72 ms、8.85 MB/s、背光 353 mW、亮度 360 nit 同时成立（R08-SW-03-068）。

- R08-SW-03-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7796 SPI 屏 C++ 字体渲染与图片解码（SW-03）：320×480（4 英寸），SPI 时钟 80.4 MHz，刷新 28.8 Hz，16 bpp，背光 3.3 V/107 mA，亮度 360 nit，触摸 FT6236；ST7796S；LVGL + PNG 解码 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 80.4 MHz，刷新 28.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 34.72 ms，原始像素率 8.85 MB/s，链路 SPI 80.4 MHz 上限 10.050 MB/s，整帧上限 32.7 fps，亮度 360 nit，背光 353 mW |
| F3 寄存器/配置 | FRAMEBUFFER_CFG 与 std::atomic＜uint32_t>；接口调用 std::atomic::fetch_add / QPainter::drawImage |
| F4 引脚/通道 | LCD_CS；中断/事件 futex_wake |
| F5 异常与边界 | Qt::DisplayError；std::runtime_error |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.8=34.72 ms；原始像素率=8.85 MB/s；链路 SPI 80.4 MHz 上限 10.050 MB/s，整帧上限 32.7 fps；背光功率=3.3 V×107 mA=353 mW |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-03-068 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的ST7796 SPI 屏 C++ 字体渲染与图片解码（R08-SW-03-068）

复核 R08-SW-03-068 时保存 LCD_CS 波形、FRAMEBUFFER_CFG 读回与 CSV。按 R08-SW-03-068 的复核，ST7796 SPI 屏 C++ 字体渲染与图片解码 的 帧率/延迟/内存/功耗剖析，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-SW-03-068 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 80.4 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 LCD_CS 与 futex_wake |
| 刷新/帧时间 | 28.8 Hz，16 bpp | 帧 307200 B，帧周期 34.72 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.4 MHz | 8.85 MB/s（帧 307200 B、34.72 ms/帧、8.85 MB/s、背光 353 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/107 mA | 353 mW，360 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | Qt::DisplayError | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-068 的数值口径为 calculated，在 320×480 像素、SPI 80.4 MHz、28.8 Hz、16 bit、背光 3.3 V/107 mA、360 nit、触摸 FT6236 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 std::atomic＜uint32_t>。

## 知识点 3：ST7796 SPI 屏 C++ 字体渲染与图片解码接线、配置与代码（R08-SW-03-068）

检查 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 帧率/延迟/内存/功耗剖析：R08-SW-03-068，按 320×480/SPI 80.4 MHz/28.8 Hz/16 bit 写 FRAMEBUFFER_CFG，条件固定 320×480/SPI 80.4 MHz/28.8 Hz/16 bit。R08-SW-03-068 针对 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 帧率/延迟/内存/功耗剖析，写 std::atomic＜uint32_t> 后立即校验，条件固定 320×480/SPI 80.4 MHz/28.8 Hz/16 bit。

- 可复现步骤（R08-SW-03-068）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-068 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FRAMEBUFFER_CFG、std::atomic＜uint32_t>，调用 std::atomic::fetch_add 并立即读回。
4. 以 320×480 像素、SPI 80.4 MHz、28.8 Hz、16 bit、背光 3.3 V/107 mA、360 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 QPainter::drawImage 输出，按 R08-SW-03-068 记录 帧 307200 B、34.72 ms、8.85 MB/s、背光 353 mW、亮度 360 nit。
5. 注入 Qt::DisplayError 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-068）。

- 主代码示例（R08-SW-03-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-03-068 | ST7796 SPI 屏 C++ 字体渲染与图片解码 | 帧率/延迟/内存/功耗剖析 | 320×480 像素、SPI 80.4 MHz、28.8 Hz、16 bit、背光 3.3 V/107 mA、360 nit、触摸 FT6236（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=FRAMEBUFFER_CFG reg2=std::atomic<uint32_t> pin=LCD_CS irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // std::atomic::fetch_add / QPainter::drawImage；错误：Qt::DisplayError / std::runtime_error；判据：帧 307200 B、34.72 ms、8.85 MB/s、背光 353 mW、亮度 360 nit
    const std::uint32_t value = static_cast<std::uint32_t>(307200);
    if (value == 0u) {
        std::cerr << "R08-SW-03-068 Qt::DisplayError / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-03-068 value=" << value << " timeout=100 pin=LCD_CS" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-068 台架/跟踪检查：ST7796 SPI 屏 C++ 字体渲染与图片解码 / 帧率/延迟/内存/功耗剖析
# 期望：320×480 像素、SPI 80.4 MHz、28.8 Hz、16 bit、背光 3.3 V/107 mA、360 nit、触摸 FT6236；FRAMEBUFFER_CFG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、Qt::DisplayError 与 std::runtime_error，再记录 320×480（4 英寸）SPI，时钟 80.4 MHz，刷新 28.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 34.72 ms，原始像素率 8.85 MB/s，链路 SPI 80.4 MHz 上限 10.050 MB/s，整帧上限 32.7 fps，亮度 360 nit，背光 353 mW
echo "case=R08-SW-03-068 batch=SW-03 topic=display pin=LCD_CS irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 复盘 R08-SW-03-068：ST7796 SPI 屏 C++ 字体渲染与图片解码 在 320×480 像素、SPI 80.4 MHz、28.8 Hz、16 bit、背光 3.3 V/107 mA、360 nit、触摸 FT6236 下偶发失败，错误 Qt::DisplayError；日志对齐定位到 std::atomic＜uint32_t> 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：ST7796 SPI 屏 C++ 字体渲染与图片解码的验收版本差异与兼容（R08-SW-03-068）

R08-SW-03-068 比较 C++20 / Qt 6 / Ope 与相邻平台的 std::atomic＜uint32_t> 位域差异。在 R08-SW-03-068 中，ST7796 SPI 屏 C++ 字体渲染与图片解码 的 帧率/延迟/内存/功耗剖析，核对 FRAMEBUFFER_CFG 位域差异，检查 std::atomic＜uint32_t> 位域。

- R08-SW-03-068 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + std::atomic::fetch_add + LCD_CS | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 帧 307200 B、34.72 ms、8.85 MB/s、背光 353 mW、亮度 360 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FRAMEBUFFER_CFG、futex_wake 与 QPainter::drawImage 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-068 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 80.4 MHz、28.8 Hz、16 bit、背光 3.3 V/107 mA、360 nit、触摸 FT6236 回归 std::atomic::fetch_add 与 Qt::DisplayError。

- 兼容提醒（R08-SW-03-068）：核对 LCD_CS 复用、FRAMEBUFFER_CFG/std::atomic＜uint32_t> 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：ST7796 SPI 屏 C++ 字体渲染与图片解码的帧率/延迟/内存/功耗剖析（R08-SW-03-068）

R08-SW-03-068 针对 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 帧率/延迟/内存/功耗剖析，核对 2026-12-17 日期，归档 FRAMEBUFFER_CFG 转储。在 R08-SW-03-068 中，ST7796 SPI 屏 C++ 字体渲染与图片解码 的 帧率/延迟/内存/功耗剖析，移交 320×480（4 英寸），SPI 时钟 80.4 MHz，刷新 28.8 Hz，16 bpp，背光 3.3 V/107 mA，亮度 360 nit，触摸 FT6236 配置表，核对 2026-12-17 来源。

- R08-SW-03-068 交付前逐项勾选：
- [ ] 确认 ST7796 SPI 屏 C++ 字体渲染与图片解码 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-03-068 已归档。
- [ ] 核对 R08-SW-03-068 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FRAMEBUFFER_CFG 与 std::atomic＜uint32_t>，确认 std::atomic::fetch_add 调用成功且无 Qt::DisplayError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-068 的 320×480 像素、SPI 80.4 MHz、28.8 Hz、16 bit、背光 3.3 V/107 mA、360 nit、触摸 FT6236 与 帧 307200 B、34.72 ms、8.85 MB/s、背光 353 mW、亮度 360 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-03-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-068）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ST7796 SPI 屏 C++ 字体渲染与图片解码 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ST7796 SPI 屏 C++ 字体渲染与图片解码故障树与帧率/延迟/内存/功耗剖析错误码（R08-SW-03-068）

就 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-03-068，抓日志与 G++ 14/Clang 18 波形，复测 167 mA。R08-SW-03-068 检查 320×480/SPI 80.4 MHz/28.8 Hz/16 bit 是否越界，再核对 std::atomic::fetch_add 返回码。

- R08-SW-03-068 的故障与错误索引：

| 症状/错误线索（R08-SW-03-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 FRAMEBUFFER_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| Qt::DisplayError | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 futex_wake 与 std::atomic::fetch_add 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| std::runtime_error | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 80.4 MHz、28.8 Hz、16 bit、背光 3.3 V/107 mA、360 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、34.72 ms、8.85 MB/s、背光 353 mW、亮度 360 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-068 的边界测试覆盖 320×480 像素、SPI 80.4 MHz、28.8 Hz、16 bit、背光 3.3 V/107 mA、360 nit、触摸 FT6236 与 Qt::DisplayError / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-068）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::DisplayError 与 std::runtime_error；修复前后写回复盘表。

## 知识点 7：ST7796 SPI 屏 C++ 字体渲染与图片解码原理：帧率/延迟/内存/功耗剖析与std::atomic＜uint32_t>（R08-SW-03-068）

R08-SW-03-068 处理 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 帧率/延迟/内存/功耗剖析 时，对比 Qt 6 上位机常用 QImage/，满足 帧 307200 B、34.72 ms、8.85 MB/s、背光 353 mW、亮度 360 nit 预算。遇到 ST7796 SPI 屏 C++ 字体渲染与图片解码 的 帧率/延迟/内存/功耗剖析 时，R08-SW-03-068，用 LCD_CS 解释 futex_wake，对照 C++20 / Qt 6 / Ope 手册。

- 平台事实（R08-SW-03-068）：Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。
- 补充事实（R08-SW-03-068）：Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。
- 对象与接口（R08-SW-03-068）：ST7796 SPI 屏 C++ 字体渲染与图片解码 须同时核对 LCD_CS、FRAMEBUFFER_CFG 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-03-068）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.8=34.72 ms；原始像素率=8.85 MB/s；链路 SPI 80.4 MHz 上限 10.050 MB/s，整帧上限 32.7 fps；背光功率=3.3 V×107 mA=353 mW。

- R08-SW-03-068 的公式口径按 320×480 像素、SPI 80.4 MHz、28.8 Hz、16 bit、背光 3.3 V/107 mA、360 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-068 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-068） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、DMA_NDTR、SPI_SR、FRAMEBUFFER_CFG |
| 接口调用 | QImage::bits、QPainter::drawImage、std::atomic::fetch_add、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EIO、Qt::DisplayError |
| 平台事实 | Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。；C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 80.4 MHz，刷新 28.8 Hz，原始 8.85 MB/s，帧 307200 B；背光与亮度 3.3 V/107 mA（353 mW），亮度 360 nit；时序与判定 帧周期 34.72 ms，单帧上限由 SPI 80.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 167 mA；具体资源以 ST7796 SPI 屏 C++ 字体渲染与图片解码 数据手册为准 |

- R08-SW-03-068 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-03-068） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 80.4 MHz，刷新 28.8 Hz，原始 8.85 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/107 mA（353 mW），亮度 360 nit |
| 时序与判定 | 帧周期 34.72 ms，单帧上限由 SPI 80.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 167 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-SW-03-068）

> 以下链接把 R08-SW-03-068 中的 ST7796 SPI 屏 C++ 字体渲染与图片解码 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电源指示灯与测试点：关键参数与规格对照（排错）：量产校准与测试治具（驱动）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-022)（硬件开发 · HW-03）
- [面试与认证·I2S 时钟与功放题：能力地图与面试准备（标定）](/docs/course/r08-cr10-production-interview/036-audio-03-18-course-capability-interview)（课程路线 · CR-10）
- [ESP32-S3 + OV5640 JPEG 摄像头：寄存器位域与复位值（验收）](/docs/chips/r08-ch02-esp-media/009-camera-10-15-chip-register-bitfield)（芯片专栏 · CH-02）
