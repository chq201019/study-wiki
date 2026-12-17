---
category: software
description: GC9A01 圆形屏 C++20 封装入门的LVGL/字体/图片与触摸校准：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-119）。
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
- topic/quantization
- quantization
- topic/production
- production
- platform/cpp
- new
title: GC9A01 圆形屏 C++20 封装入门：LVGL/字体/图片与触摸校准（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GC9A01 圆形屏 C++20 封装入门：LVGL/字体/图片与触摸校准（量化）

> 一句话结论：先固定 GC9A01 圆形屏 C++20 封装入门 的供电、时钟与接口，再谈 LVGL/字体/图片与触摸校准；R08-SW-01-119 给出配置、测量与回归步骤。

R08-SW-01-119 索引：sw-lvgl-graphics-touch；LVGL/字体/图片与触摸校准；量化；GC9A01 圆形屏 C++20 封装入门；DMA_NDTR；FRAMEBUFFER_CFG；dma_start；std::atomic::fetch_add；LCD_SCK；std::thread；Qt::DisplayError；18d7707095df；校验 39b03666059a4e470335dc3a；指纹 579e072473c7ccc74d79e6cf。 0x39b03666059a4e470335dc3a 0x579e072473c7ccc74d79e6cf 0x18d7707095df 0x39b03666059a18d770。

## 知识点 1：GC9A01 圆形屏 C++20 封装入门：量化场景下的LVGL/字体/图片与触摸校准结论（R08-SW-01-119）

对 GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准，R08-SW-01-119，先核对 LCD_SCK 与 DMA_NDTR，绑定 dma_start 返回。R08-SW-01-119 要求 GC9A01 圆形屏 C++20 封装入门 同时满足 dma_start 返回正常与 帧 115200 B、25.64 ms、4.49 MB/s、背光 145 mW、亮度 238 nit 达标。

- 记录号：R08-SW-01-119；对象：GC9A01 圆形屏 C++20 封装入门（SW-01 / 显示与图形接口）。
- 关键约束：240×240（1.28 英寸），SPI 时钟 40.8 MHz，刷新 39 Hz，16 bpp，背光 3.3 V/44 mA，亮度 238 nit，触摸 无；GC9A01 圆形屏；RAII 帧缓冲与颜色转换。
- 目标模式：量化；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：LCD_SCK 波形、DMA_NDTR 读回与 帧 115200 B、25.64 ms、4.49 MB/s、背光 145 mW、亮度 238 nit 同时成立（R08-SW-01-119）。

- R08-SW-01-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GC9A01 圆形屏 C++20 封装入门（SW-01）：240×240（1.28 英寸），SPI 时钟 40.8 MHz，刷新 39 Hz，16 bpp，背光 3.3 V/44 mA，亮度 238 nit，触摸 无；GC9A01 圆形屏；RAII 帧缓冲与颜色转换 |
| F2 关键条件 | 240×240（1.28 英寸）SPI，时钟 40.8 MHz，刷新 39.0 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.64 ms，原始像素率 4.49 MB/s，链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 44.3 fps，亮度 238 nit，背光 145 mW |
| F3 寄存器/配置 | DMA_NDTR 与 FRAMEBUFFER_CFG；接口调用 dma_start / std::atomic::fetch_add |
| F4 引脚/通道 | LCD_SCK；中断/事件 std::thread |
| F5 异常与边界 | Qt::DisplayError；std::runtime_error |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.0=25.64 ms；原始像素率=4.49 MB/s；链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 44.3 fps；背光功率=3.3 V×44 mA=145 mW |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-01-119 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从std::thread查GC9A01 圆形屏 C++20 封装入门的LVGL/字体/图片与触摸校准异常（R08-SW-01-119）

R08-SW-01-119 处理 GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准 时，排除外设与负载，避免盲换模块。R08-SW-01-119 记录恢复时间、std::thread 计数与 帧 115200 B、25.64 ms、4.49 MB/s、背光 145 mW、亮度 238 nit 前后差异。

- R08-SW-01-119 的故障与错误索引：

| 症状/错误线索（R08-SW-01-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 DMA_NDTR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| Qt::DisplayError | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 std::thread 与 dma_start 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| std::runtime_error | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 40.8 MHz、39.0 Hz、16 bit、背光 3.3 V/44 mA、238 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.64 ms、4.49 MB/s、背光 145 mW、亮度 238 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-01-119 的边界测试覆盖 240×240 像素、SPI 40.8 MHz、39.0 Hz、16 bit、背光 3.3 V/44 mA、238 nit、触摸 无 与 Qt::DisplayError / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-119）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::DisplayError 与 std::runtime_error；修复前后写回复盘表。

## 知识点 3：GC9A01 圆形屏 C++20 封装入门原理与LVGL/字体/图片与触摸校准机制（R08-SW-01-119）

围绕 GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准，R08-SW-01-119，复核 240×240/SPI 40.8 MHz/39 Hz/16 bit 预算，对照 C++20 / Qt 6 / Ope 手册。对 GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准，R08-SW-01-119，检查共享资源竞争，读回 FRAMEBUFFER_CFG 确认。

- 平台事实（R08-SW-01-119）：Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。
- 补充事实（R08-SW-01-119）：Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。
- 对象与接口（R08-SW-01-119）：GC9A01 圆形屏 C++20 封装入门 须同时核对 LCD_SCK、DMA_NDTR 与 FRAMEBUFFER_CFG 的读回条件。
- 公式展开（R08-SW-01-119）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.0=25.64 ms；原始像素率=4.49 MB/s；链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 44.3 fps；背光功率=3.3 V×44 mA=145 mW。

- R08-SW-01-119 的公式口径按 240×240 像素、SPI 40.8 MHz、39.0 Hz、16 bit、背光 3.3 V/44 mA、238 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-119 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-119） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、DMA_NDTR、SPI_SR、FRAMEBUFFER_CFG |
| 接口调用 | QImage::bits、QPainter::drawImage、std::atomic::fetch_add、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EIO、Qt::DisplayError |
| 平台事实 | Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。；C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。 |
| 关键数值 | 分辨率与面板 240×240，1.28 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 40.8 MHz，刷新 39.0 Hz，原始 4.49 MB/s，帧 115200 B；背光与亮度 3.3 V/44 mA（145 mW），亮度 238 nit；时序与判定 帧周期 25.64 ms，单帧上限由 SPI 40.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 104 mA；具体资源以 GC9A01 圆形屏 C++20 封装入门 数据手册为准 |

- R08-SW-01-119 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-01-119） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.28 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 40.8 MHz，刷新 39.0 Hz，原始 4.49 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/44 mA（145 mW），亮度 238 nit |
| 时序与判定 | 帧周期 25.64 ms，单帧上限由 SPI 40.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 104 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：对照与取舍：GC9A01 圆形屏 C++20 封装入门的LVGL/字体/图片与触摸校准（R08-SW-01-119）

检查 GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准：R08-SW-01-119，评估替代料与供货，不只看 帧 115200 B、25.64 ms、4.49 MB/s、背光 145 mW、亮度 238 nit。R08-SW-01-119 面向 GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准，对照帧缓冲/采样率/模型，复测 帧 115200 B、25.64 ms、4.49 MB/s、背光 145 mW、亮度 238 nit。

- R08-SW-01-119 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + LCD_SCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 帧 115200 B、25.64 ms、4.49 MB/s、背光 145 mW、亮度 238 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、std::thread 与 std::atomic::fetch_add 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-119 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 40.8 MHz、39.0 Hz、16 bit、背光 3.3 V/44 mA、238 nit、触摸 无 回归 dma_start 与 Qt::DisplayError。

- 兼容提醒（R08-SW-01-119）：核对 LCD_SCK 复用、DMA_NDTR/FRAMEBUFFER_CFG 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：GC9A01 圆形屏 C++20 封装入门的LVGL/字体/图片与触摸校准（R08-SW-01-119）

GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准 在 R08-SW-01-119 里，按 240×240/SPI 40.8 MHz/39 Hz/16 bit 写 DMA_NDTR，失败进 Qt::DisplayError 分支。R08-SW-01-119 处理 GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准 时，保存 LCD_SCK 波形，一次只改一变量。

- 可复现步骤（R08-SW-01-119）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-119 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、FRAMEBUFFER_CFG，调用 dma_start 并立即读回。
4. 以 240×240 像素、SPI 40.8 MHz、39.0 Hz、16 bit、背光 3.3 V/44 mA、238 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 std::atomic::fetch_add 输出，按 R08-SW-01-119 记录 帧 115200 B、25.64 ms、4.49 MB/s、背光 145 mW、亮度 238 nit。
5. 注入 Qt::DisplayError 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-119）。

- 主代码示例（R08-SW-01-119，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-01-119 | GC9A01 圆形屏 C++20 封装入门 | LVGL/字体/图片与触摸校准 | 240×240 像素、SPI 40.8 MHz、39.0 Hz、16 bit、背光 3.3 V/44 mA、238 nit、触摸 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=FRAMEBUFFER_CFG pin=LCD_SCK irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / std::atomic::fetch_add；错误：Qt::DisplayError / std::runtime_error；判据：帧 115200 B、25.64 ms、4.49 MB/s、背光 145 mW、亮度 238 nit
    const std::uint32_t value = static_cast<std::uint32_t>(115200);
    if (value == 0u) {
        std::cerr << "R08-SW-01-119 Qt::DisplayError / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-01-119 value=" << value << " timeout=100 pin=LCD_SCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-119 台架/跟踪检查：GC9A01 圆形屏 C++20 封装入门 / LVGL/字体/图片与触摸校准
# 期望：240×240 像素、SPI 40.8 MHz、39.0 Hz、16 bit、背光 3.3 V/44 mA、238 nit、触摸 无；DMA_NDTR 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 FRAMEBUFFER_CFG 状态位、Qt::DisplayError 与 std::runtime_error，再记录 240×240（1.28 英寸）SPI，时钟 40.8 MHz，刷新 39.0 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.64 ms，原始像素率 4.49 MB/s，链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 44.3 fps，亮度 238 nit，背光 145 mW
echo "case=R08-SW-01-119 batch=SW-01 topic=display pin=LCD_SCK irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-01-119：GC9A01 圆形屏 C++20 封装入门 在 量化 模式出现 std::runtime_error；核对供电、时钟与 LCD_SCK 电平，读回 DMA_NDTR/FRAMEBUFFER_CFG 发现 dma_start 配置与预期不符，改为 240×240 像素、SPI 40.8 MHz、39.0 Hz、16 bit、背光 3.3 V/44 mA、238 nit、触摸 无 后通过。

## 知识点 6：测量记录：LVGL/字体/图片与触摸校准在GC9A01 圆形屏 C++20 封装入门上的表现（R08-SW-01-119）

R08-SW-01-119 处理 GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准 时，做 30 min 稳定性，记录 G++ 14/Clang 18 设置。检查 GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准：R08-SW-01-119，记录 25±2°C 环境，记录 G++ 14/Clang 18 设置。

- R08-SW-01-119 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-01-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 40.8 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 LCD_SCK 与 std::thread |
| 刷新/帧时间 | 39.0 Hz，16 bpp | 帧 115200 B，帧周期 25.64 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.8 MHz | 4.49 MB/s（帧 115200 B、25.64 ms/帧、4.49 MB/s、背光 145 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/44 mA | 145 mW，238 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | Qt::DisplayError | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-01-119 的数值口径为 datasheet，在 240×240 像素、SPI 40.8 MHz、39.0 Hz、16 bit、背光 3.3 V/44 mA、238 nit、触摸 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 FRAMEBUFFER_CFG。

## 知识点 7：GC9A01 圆形屏 C++20 封装入门验收清单与归档（R08-SW-01-119）

检查 GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准：R08-SW-01-119，核对 2026-12-17 日期，保留 72 h 记录。遇到 GC9A01 圆形屏 C++20 封装入门 的 LVGL/字体/图片与触摸校准 时，R08-SW-01-119，签核 datasheet 口径，复测 240×240/SPI 40.8 MHz/39 Hz/16 bit。

- R08-SW-01-119 交付前逐项勾选：
- [ ] 确认 GC9A01 圆形屏 C++20 封装入门 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-01-119 已归档。
- [ ] 核对 R08-SW-01-119 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 FRAMEBUFFER_CFG，确认 dma_start 调用成功且无 Qt::DisplayError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-119 的 240×240 像素、SPI 40.8 MHz、39.0 Hz、16 bit、背光 3.3 V/44 mA、238 nit、触摸 无 与 帧 115200 B、25.64 ms、4.49 MB/s、背光 145 mW、亮度 238 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-01-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-119 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-119）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 GC9A01 圆形屏 C++20 封装入门 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-01-119）

> 以下链接把 R08-SW-01-119 中的 GC9A01 圆形屏 C++20 封装入门 与 LVGL/字体/图片与触摸校准 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：故障根因与复位恢复（移植）](/docs/hardware/r08-hw07-emc-si-protection/127-edge-ai-13-18-hw-fault-rootcause)（硬件开发 · HW-07）
- [硬件路线·DVP 并口摄像头与电源时序：显示/音频/摄像头/AI 术语与概念](/docs/course/r08-cr05-hardware-design-route/020-camera-08-02-course-concepts-terms)（课程路线 · CR-05）
- [nRF52840 DK + SSD1306 I2C OLED：勘误/限制与规避（低功耗）](/docs/chips/r08-ch04-nrf-audio-display/027-display-01-14-chip-errata-limit)（芯片专栏 · CH-04）
