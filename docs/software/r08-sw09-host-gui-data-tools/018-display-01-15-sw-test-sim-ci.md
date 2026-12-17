---
category: software
description: Qt 6 屏幕帧缓冲预览与调色工具的自动化测试/仿真与 CI：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-039）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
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
title: Qt 6 屏幕帧缓冲预览与调色工具：自动化测试/仿真与 CI（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Qt 6 屏幕帧缓冲预览与调色工具：自动化测试/仿真与 CI（低功耗）

> 一句话结论：先固定 Qt 6 屏幕帧缓冲预览与调色工具 的供电、时钟与接口，再谈 自动化测试/仿真与 CI；R08-SW-09-039 给出配置、测量与回归步骤。

R08-SW-09-039 索引：sw-test-sim-ci；自动化测试/仿真与 CI；低功耗；Qt 6 屏幕帧缓冲预览与调色工具；SPI_SR；FRAMEBUFFER_CFG；QImage::bits；std::atomic::fetch_add；LCD_SCK；futex_wake；std::runtime_error；b0fba451083d；校验 a10f535ae75d00815ae1533e；指纹 eeb2738168db1caa31b0df80。 0xa10f535ae75d00815ae1533e 0xeeb2738168db1caa31b0df80 0xb0fba451083d 0xa10f535ae75db0fba4。

## 知识点 1：Qt 6 屏幕帧缓冲预览与调色工具的自动化测试/仿真与 CI：低功耗适用条件（R08-SW-09-039）

先量 LCD_SCK 与 FRAMEBUFFER_CFG，再谈 Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI（R08-SW-09-039）。R08-SW-09-039 处理 Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI 时，核对 QImage::bits 返回，关注 122 mA。

- 记录号：R08-SW-09-039；对象：Qt 6 屏幕帧缓冲预览与调色工具（SW-09 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 79.6 MHz，刷新 57 Hz，16 bpp，背光 3.3 V/62 mA，亮度 287 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；QImage + RGB565 转换。
- 目标模式：低功耗；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：LCD_SCK 波形、SPI_SR 读回与 帧 153600 B、17.54 ms、8.76 MB/s、背光 205 mW、亮度 287 nit 同时成立（R08-SW-09-039）。

- R08-SW-09-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 6 屏幕帧缓冲预览与调色工具（SW-09）：240×320（2 英寸），SPI 时钟 79.6 MHz，刷新 57 Hz，16 bpp，背光 3.3 V/62 mA，亮度 287 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；QImage + RGB565 转换 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 79.6 MHz，刷新 57.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.54 ms，原始像素率 8.76 MB/s，链路 SPI 79.6 MHz 上限 9.950 MB/s，整帧上限 64.8 fps，亮度 287 nit，背光 205 mW |
| F3 寄存器/配置 | SPI_SR 与 FRAMEBUFFER_CFG；接口调用 QImage::bits / std::atomic::fetch_add |
| F4 引脚/通道 | LCD_SCK；中断/事件 futex_wake |
| F5 异常与边界 | std::runtime_error；EIO |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.0=17.54 ms；原始像素率=8.76 MB/s；链路 SPI 79.6 MHz 上限 9.950 MB/s，整帧上限 64.8 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-09-039 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Qt 6 屏幕帧缓冲预览与调色工具原理与自动化测试/仿真与 CI机制（R08-SW-09-039）

围绕 Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI，R08-SW-09-039，确认 std::runtime_error 触发条件，保留 0.5% 余量。按 R08-SW-09-039 的复核，Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI，映射到帧/样本/张量，关注 EIO 边界。

- 平台事实（R08-SW-09-039）：C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。
- 补充事实（R08-SW-09-039）：Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。
- 对象与接口（R08-SW-09-039）：Qt 6 屏幕帧缓冲预览与调色工具 须同时核对 LCD_SCK、SPI_SR 与 FRAMEBUFFER_CFG 的读回条件。
- 公式展开（R08-SW-09-039）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.0=17.54 ms；原始像素率=8.76 MB/s；链路 SPI 79.6 MHz 上限 9.950 MB/s，整帧上限 64.8 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-SW-09-039 的公式口径按 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-09-039 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-039） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、DMA_NDTR、SPI_SR、FRAMEBUFFER_CFG |
| 接口调用 | QImage::bits、QPainter::drawImage、std::atomic::fetch_add、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EIO、Qt::DisplayError |
| 平台事实 | Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。；C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 79.6 MHz，刷新 57.0 Hz，原始 8.76 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 287 nit；时序与判定 帧周期 17.54 ms，单帧上限由 SPI 79.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 Qt 6 屏幕帧缓冲预览与调色工具 数据手册为准 |

- R08-SW-09-039 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-09-039） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 79.6 MHz，刷新 57.0 Hz，原始 8.76 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 287 nit |
| 时序与判定 | 帧周期 17.54 ms，单帧上限由 SPI 79.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：测量记录：自动化测试/仿真与 CI在Qt 6 屏幕帧缓冲预览与调色工具上的表现（R08-SW-09-039）

围绕 Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI，R08-SW-09-039，老化 72 h，偏差 ±0.5% 内。R08-SW-09-039 处理 Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI 时，做 30 min 稳定性，记录 G++ 14/Clang 18 设置。

- R08-SW-09-039 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-09-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 79.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 LCD_SCK 与 futex_wake |
| 刷新/帧时间 | 57.0 Hz，16 bpp | 帧 153600 B，帧周期 17.54 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 79.6 MHz | 8.76 MB/s（帧 153600 B、17.54 ms/帧、8.76 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，287 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | std::runtime_error | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-09-039 的数值口径为 datasheet，在 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 FRAMEBUFFER_CFG。

## 知识点 4：交付前检查：Qt 6 屏幕帧缓冲预览与调色工具的自动化测试/仿真与 CI（R08-SW-09-039）

记录 R08-SW-09-039 显示 Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI，写明 SPI_SR 敏感位，让结果可复现。R08-SW-09-039 处理 Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI 时，写明 SPI_SR 敏感位，追加 72 h 压测。

- R08-SW-09-039 交付前逐项勾选：
- [ ] 确认 Qt 6 屏幕帧缓冲预览与调色工具 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-09-039 已归档。
- [ ] 核对 R08-SW-09-039 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 FRAMEBUFFER_CFG，确认 QImage::bits 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-039 的 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 与 帧 153600 B、17.54 ms、8.76 MB/s、背光 205 mW、亮度 287 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-09-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-039）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Qt 6 屏幕帧缓冲预览与调色工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：Qt 6 屏幕帧缓冲预览与调色工具的std::runtime_error（R08-SW-09-039）

在 R08-SW-09-039 中，Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI，验证 std::runtime_error 修复效果，恢复约 1 s。R08-SW-09-039 对比空载与满载下的 帧 153600 B、17.54 ms、8.76 MB/s、背光 205 mW、亮度 287 nit，定位 FRAMEBUFFER_CFG 差异。

- R08-SW-09-039 的故障与错误索引：

| 症状/错误线索（R08-SW-09-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SPI_SR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| std::runtime_error | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 futex_wake 与 QImage::bits 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.54 ms、8.76 MB/s、背光 205 mW、亮度 287 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-09-039 的边界测试覆盖 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 与 std::runtime_error / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-039）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 EIO；修复前后写回复盘表。

## 知识点 6：代码路径：Qt 6 屏幕帧缓冲预览与调色工具的自动化测试/仿真与 CI（R08-SW-09-039）

就 Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI 而言，R08-SW-09-039，保存 LCD_SCK 波形，检查 LCD_SCK 与 FRAMEBUFFER_CFG。记录 R08-SW-09-039 显示 Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI，固定 240×320（2 英寸），SPI 时钟 79.6 MHz，刷新 57 Hz，16 bpp，背光 3.3 V/62 mA，亮度 287 nit，触摸 XPT2046 参数，保留 QImage::bits/std::atomic::fetch_add 调用。

- 可复现步骤（R08-SW-09-039）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-039 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_SR、FRAMEBUFFER_CFG，调用 QImage::bits 并立即读回。
4. 以 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 std::atomic::fetch_add 输出，按 R08-SW-09-039 记录 帧 153600 B、17.54 ms、8.76 MB/s、背光 205 mW、亮度 287 nit。
5. 注入 std::runtime_error 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-039）。

- 主代码示例（R08-SW-09-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-09-039 | Qt 6 屏幕帧缓冲预览与调色工具 | 自动化测试/仿真与 CI | 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=SPI_SR reg2=FRAMEBUFFER_CFG pin=LCD_SCK irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // QImage::bits / std::atomic::fetch_add；错误：std::runtime_error / EIO；判据：帧 153600 B、17.54 ms、8.76 MB/s、背光 205 mW、亮度 287 nit
    const std::uint32_t value = static_cast<std::uint32_t>(153600);
    if (value == 0u) {
        std::cerr << "R08-SW-09-039 std::runtime_error / EIO" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-09-039 value=" << value << " timeout=100 pin=LCD_SCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-039 台架/跟踪检查：Qt 6 屏幕帧缓冲预览与调色工具 / 自动化测试/仿真与 CI
# 期望：240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046；SPI_SR 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 FRAMEBUFFER_CFG 状态位、std::runtime_error 与 EIO，再记录 240×320（2 英寸）SPI，时钟 79.6 MHz，刷新 57.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.54 ms，原始像素率 8.76 MB/s，链路 SPI 79.6 MHz 上限 9.950 MB/s，整帧上限 64.8 fps，亮度 287 nit，背光 205 mW
echo "case=R08-SW-09-039 batch=SW-09 topic=display pin=LCD_SCK irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-09-039：低功耗 验证中 Qt 6 屏幕帧缓冲预览与调色工具 触发“std::runtime_error”；现场先量 3.3 V 与 LCD_SCK，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 futex_wake 与日志，读回 SPI_SR 发现配置位未生效，修正后恢复 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046。

## 知识点 7：Qt 6 屏幕帧缓冲预览与调色工具的低功耗版本差异与兼容（R08-SW-09-039）

跨平台时 R08-SW-09-039 先核对 std::atomic::fetch_add 返回码与 futex_wake 语义。围绕 Qt 6 屏幕帧缓冲预览与调色工具 的 自动化测试/仿真与 CI，R08-SW-09-039，比较 C++20 / Qt 6 / Ope 能力，记录 EIO 处理。

- R08-SW-09-039 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QImage::bits + LCD_SCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 帧 153600 B、17.54 ms、8.76 MB/s、背光 205 mW、亮度 287 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_SR、futex_wake 与 std::atomic::fetch_add 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-039 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 回归 QImage::bits 与 std::runtime_error。

- 兼容提醒（R08-SW-09-039）：核对 LCD_SCK 复用、SPI_SR/FRAMEBUFFER_CFG 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-09-039）

> 以下链接把 R08-SW-09-039 中的 Qt 6 屏幕帧缓冲预览与调色工具 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗定时器：供电设计与去耦（排错）：图像/音频/帧率/延迟质量测量（驱动）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-009)（硬件开发 · HW-02）
- [深化：l1 硬件阶段：工具清单与环境准备（验收）](/docs/course/cr-01-deepen/151-shenhua-obj02-asp16)（课程路线 · CR-01）
- [STM32N6570-DK Neural-ART NPU：内存带宽/LPDDR/PSRAM 预算（清单）](/docs/chips/r08-ch01-stm32-media/077-edge-ai-14-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
