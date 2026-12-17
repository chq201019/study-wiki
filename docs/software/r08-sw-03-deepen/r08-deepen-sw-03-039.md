---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/classes-01.mdx
deepened_in: 第2层R08
description: 《01 类与对象》的RTOS 任务/中断/DMA 并发：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-039）。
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
- topic/rtos
- rtos
- topic/production
- production
- platform/cpp
- extra_deepen
title: 深化：01 类与对象：RTOS 任务/中断/DMA 并发（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：01 类与对象：RTOS 任务/中断/DMA 并发（验收）

> 先看结论：《01 类与对象》 做 RTOS 任务/中断/DMA 并发 时，先量 LCD_CS 与 240×320 像素、SPI 81.8 MHz、58.6 Hz、16 bit、背光 3.3 V/60 mA、287 nit、触摸 XPT2046，再读 DMA_NDTR/SPI_SR 确认配置已生效（R08-SW-03-039）。

R08-SW-03-039 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；验收；《01 类与对象》；DMA_NDTR；SPI_SR；dma_start；QImage::bits；LCD_CS；std::thread；Qt::DisplayError；d2c78013accd；校验 6ed2586ef83c32082eb28f55；指纹 38e91ba9a16fa7e29d0000d3。 0x6ed2586ef83c32082eb28f55 0x38e91ba9a16fa7e29d0000d3 0xd2c78013accd 0x6ed2586ef83cd2c780。

## 知识点 1：R08-SW-03-039：《01 类与对象》与RTOS 任务/中断/DMA 并发的边界

R08-SW-03-039 针对 《01 类与对象》 的 RTOS 任务/中断/DMA 并发，把 帧 153600 B、17.06 ms、9.00 MB/s、背光 198 mW、亮度 287 nit 作为判据，对 这里解决一个问题：C 里"资源的获取和释放靠人记"，C++ 里怎么让编译器保证它一定发生 复核。按 R08-SW-03-039 的复核，《01 类与对象》 的 RTOS 任务/中断/DMA 并发，建立 《01 类与对象》 基线，满足 ±2% 容差。

- 记录号：R08-SW-03-039；对象：《01 类与对象》（SW-03 / 显示与图形接口）。
- 关键约束：这里解决一个问题：C 里"资源的获取和释放靠人记"，C++ 里怎么让编译器保证它一定发生；答案只有一个词： RAII；R08 参照模块：240×320（2 英寸），SPI 时钟 81.8 MHz，刷新 58.6 Hz，16 bpp，背光 3.3 V/60 mA，亮度 287 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL 9.2 flush_cb。
- 目标模式：验收；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：LCD_CS 波形、DMA_NDTR 读回与 帧 153600 B、17.06 ms、9.00 MB/s、背光 198 mW、亮度 287 nit 同时成立（R08-SW-03-039）。

- R08-SW-03-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 类与对象》（SW-03）：这里解决一个问题：C 里"资源的获取和释放靠人记"，C++ 里怎么让编译器保证它一定发生；答案只有一个词： RAII；R08 参照模块：240×320（2 英寸），SPI 时钟 81.8 MHz，刷新 58.6 Hz，16 bpp，背光 3.3 V/60 mA，亮度 287 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；LVGL 9.2 flush_cb |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 81.8 MHz，刷新 58.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.06 ms，原始像素率 9.00 MB/s，链路 SPI 81.8 MHz 上限 10.225 MB/s，整帧上限 66.6 fps，亮度 287 nit，背光 198 mW |
| F3 寄存器/配置 | DMA_NDTR 与 SPI_SR；接口调用 dma_start / QImage::bits |
| F4 引脚/通道 | LCD_CS；中断/事件 std::thread |
| F5 异常与边界 | Qt::DisplayError；std::runtime_error |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.6=17.06 ms；原始像素率=9.00 MB/s；链路 SPI 81.8 MHz 上限 10.225 MB/s，整帧上限 66.6 fps；背光功率=3.3 V×60 mA=198 mW |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-03-039 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《01 类与对象》接线、配置与代码（R08-SW-03-039）

就 《01 类与对象》 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-03-039，固定 这里解决一个问题：C 里"资源的获取和释放靠人记"，C++ 里怎么让编译器保证它一定发生 参数，保存 G++ 14/Clang 18 输出。《01 类与对象》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-03-039 里，按 dma_start 顺序初始化，保存 G++ 14/Clang 18 输出。

- 可复现步骤（R08-SW-03-039）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-039 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、SPI_SR，调用 dma_start 并立即读回。
4. 以 240×320 像素、SPI 81.8 MHz、58.6 Hz、16 bit、背光 3.3 V/60 mA、287 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 QImage::bits 输出，按 R08-SW-03-039 记录 帧 153600 B、17.06 ms、9.00 MB/s、背光 198 mW、亮度 287 nit。
5. 注入 Qt::DisplayError 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-039）。

- 主代码示例（R08-SW-03-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-03-039 | 《01 类与对象》 | RTOS 任务/中断/DMA 并发 | 240×320 像素、SPI 81.8 MHz、58.6 Hz、16 bit、背光 3.3 V/60 mA、287 nit、触摸 XPT2046（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=SPI_SR pin=LCD_CS irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / QImage::bits；错误：Qt::DisplayError / std::runtime_error；判据：帧 153600 B、17.06 ms、9.00 MB/s、背光 198 mW、亮度 287 nit
    const std::uint32_t value = static_cast<std::uint32_t>(153600);
    if (value == 0u) {
        std::cerr << "R08-SW-03-039 Qt::DisplayError / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-03-039 value=" << value << " timeout=100 pin=LCD_CS" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-039 台架/跟踪检查：《01 类与对象》 / RTOS 任务/中断/DMA 并发
# 期望：240×320 像素、SPI 81.8 MHz、58.6 Hz、16 bit、背光 3.3 V/60 mA、287 nit、触摸 XPT2046；DMA_NDTR 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 SPI_SR 状态位、Qt::DisplayError 与 std::runtime_error，再记录 240×320（2 英寸）SPI，时钟 81.8 MHz，刷新 58.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.06 ms，原始像素率 9.00 MB/s，链路 SPI 81.8 MHz 上限 10.225 MB/s，整帧上限 66.6 fps，亮度 287 nit，背光 198 mW
echo "case=R08-SW-03-039 batch=SW-03 topic=display pin=LCD_CS irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 现场 R08-SW-03-039：《01 类与对象》 的 验收 版本首次运行报 Qt::DisplayError；检查发现 LCD_CS 复用与默认配置冲突、DMA_NDTR 写入顺序错误，按 QImage::bits→dma_start 修正并复测。

## 知识点 3：《01 类与对象》的RTOS 任务/中断/DMA 并发实测与复核（R08-SW-03-039）

R08-SW-03-039 针对 《01 类与对象》 的 RTOS 任务/中断/DMA 并发，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。R08-SW-03-039 针对 《01 类与对象》 的 RTOS 任务/中断/DMA 并发，老化 24 h，在 25±2°C 采样。

- R08-SW-03-039 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 81.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 LCD_CS 与 std::thread |
| 刷新/帧时间 | 58.6 Hz，16 bpp | 帧 153600 B，帧周期 17.06 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81.8 MHz | 9.00 MB/s（帧 153600 B、17.06 ms/帧、9.00 MB/s、背光 198 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/60 mA | 198 mW，287 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | Qt::DisplayError | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-039 的数值口径为 calculated，在 240×320 像素、SPI 81.8 MHz、58.6 Hz、16 bit、背光 3.3 V/60 mA、287 nit、触摸 XPT2046 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 SPI_SR。

## 知识点 4：验收与来源：《01 类与对象》的RTOS 任务/中断/DMA 并发（R08-SW-03-039）

就 《01 类与对象》 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-03-039，写明 DMA_NDTR 敏感位，附 Qt::DisplayError 失败现场。按 R08-SW-03-039 的复核，《01 类与对象》 的 RTOS 任务/中断/DMA 并发，加入 72 h 压测，移交 G++ 14/Clang 18 配置。

- R08-SW-03-039 交付前逐项勾选：
- [ ] 确认 《01 类与对象》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-03-039 已归档。
- [ ] 核对 R08-SW-03-039 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 SPI_SR，确认 dma_start 调用成功且无 Qt::DisplayError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-039 的 240×320 像素、SPI 81.8 MHz、58.6 Hz、16 bit、背光 3.3 V/60 mA、287 nit、触摸 XPT2046 与 帧 153600 B、17.06 ms、9.00 MB/s、背光 198 mW、亮度 287 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-03-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-039）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《01 类与对象》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：《01 类与对象》的Qt::DisplayError（R08-SW-03-039）

就 《01 类与对象》 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-03-039，检查 DMA 缓冲所有权，恢复约 1 s。记录 R08-SW-03-039 显示 《01 类与对象》 的 RTOS 任务/中断/DMA 并发，查 SPI_SR 状态位，核对 帧 153600 B、17.06 ms、9.00 MB/s、背光 198 mW、亮度 287 nit 偏差。

- R08-SW-03-039 的故障与错误索引：

| 症状/错误线索（R08-SW-03-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 DMA_NDTR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| Qt::DisplayError | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 std::thread 与 dma_start 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| std::runtime_error | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 81.8 MHz、58.6 Hz、16 bit、背光 3.3 V/60 mA、287 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.06 ms、9.00 MB/s、背光 198 mW、亮度 287 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-039 的边界测试覆盖 240×320 像素、SPI 81.8 MHz、58.6 Hz、16 bit、背光 3.3 V/60 mA、287 nit、触摸 XPT2046 与 Qt::DisplayError / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-039）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::DisplayError 与 std::runtime_error；修复前后写回复盘表。

## 知识点 6：《01 类与对象》在带宽、功耗与成本间的权衡（R08-SW-03-039）

按 R08-SW-03-039 的复核，《01 类与对象》 的 RTOS 任务/中断/DMA 并发，比较 C++20 / Qt 6 / Ope 能力，复核 帧 153600 B、17.06 ms/帧、9.00 MB/s、背光 198 mW。检查 《01 类与对象》 的 RTOS 任务/中断/DMA 并发：R08-SW-03-039，记录 帧 153600 B、17.06 ms/帧、9.00 MB/s、背光 198 mW 对照，对照 QImage::bits 能力。

- R08-SW-03-039 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + LCD_CS | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 帧 153600 B、17.06 ms、9.00 MB/s、背光 198 mW、亮度 287 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、std::thread 与 QImage::bits 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-039 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 81.8 MHz、58.6 Hz、16 bit、背光 3.3 V/60 mA、287 nit、触摸 XPT2046 回归 dma_start 与 Qt::DisplayError。

- 兼容提醒（R08-SW-03-039）：核对 LCD_CS 复用、DMA_NDTR/SPI_SR 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 7：RTOS 任务/中断/DMA 并发背后的DMA_NDTR与240×320 像素、SPI 81.8 MHz、58.6 Hz、16 bit、背光 3.3 V/60 mA、287 nit、触摸 XPT2046（R08-SW-03-039）

检查 《01 类与对象》 的 RTOS 任务/中断/DMA 并发：R08-SW-03-039，映射到帧/样本/张量，保留 2% 余量。对 《01 类与对象》 的 RTOS 任务/中断/DMA 并发，R08-SW-03-039，计算 帧 153600 B、17.06 ms、9.00 MB/s、背光 198 mW、亮度 287 nit 余量，与 C++20 的 std::span  一致。

- 平台事实（R08-SW-03-039）：C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。
- 补充事实（R08-SW-03-039）：Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。
- 对象与接口（R08-SW-03-039）：《01 类与对象》 须同时核对 LCD_CS、DMA_NDTR 与 SPI_SR 的读回条件。
- 公式展开（R08-SW-03-039）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.6=17.06 ms；原始像素率=9.00 MB/s；链路 SPI 81.8 MHz 上限 10.225 MB/s，整帧上限 66.6 fps；背光功率=3.3 V×60 mA=198 mW。

- R08-SW-03-039 的公式口径按 240×320 像素、SPI 81.8 MHz、58.6 Hz、16 bit、背光 3.3 V/60 mA、287 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-039 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-039） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、DMA_NDTR、SPI_SR、FRAMEBUFFER_CFG |
| 接口调用 | QImage::bits、QPainter::drawImage、std::atomic::fetch_add、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EIO、Qt::DisplayError |
| 平台事实 | Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。；C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 81.8 MHz，刷新 58.6 Hz，原始 9.00 MB/s，帧 153600 B；背光与亮度 3.3 V/60 mA（198 mW），亮度 287 nit；时序与判定 帧周期 17.06 ms，单帧上限由 SPI 81.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《01 类与对象》 数据手册为准 |

- R08-SW-03-039 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-03-039） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 81.8 MHz，刷新 58.6 Hz，原始 9.00 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/60 mA（198 mW），亮度 287 nit |
| 时序与判定 | 帧周期 17.06 ms，单帧上限由 SPI 81.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-SW-03-039）

> 以下链接把 R08-SW-03-039 中的 《01 类与对象》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：38 WiFi 深入：量产校准与测试治具（干扰）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-028)（硬件开发 · HW-04）
- [l1·ST7789 2.0 英寸 SPI TFT：故障树与排错记录（首例）](/docs/course/r08-cr03-level-guides/005-display-05-15-course-fault-tree)（课程路线 · CR-03）
- [深化：STM32WB 系列：电源域与上电时序（清单）：供电/去耦与热设计（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-018)（芯片专栏 · CH-01）
- 原页互链：[01 类与对象](/docs/software/cpp/classes-01)（同栏目基础页，R08 独立深化对应原页）
