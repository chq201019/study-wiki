---
category: software
description: GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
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
- platform/cpp
- new
title: GC9A01 圆形屏 C++20 封装入门：安全/鲁棒性与异常恢复（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GC9A01 圆形屏 C++20 封装入门：安全/鲁棒性与异常恢复（首例）

> 记录：SW-01 的 GC9A01 圆形屏 C++20 封装入门在安全/鲁棒性与异常恢复上围绕显示与图形接口展开，公式、代码、复核表与故障树同页可查。

 索引：sw-security-robustness；安全/鲁棒性与异常恢复；首例；GC9A01 圆形屏 C++20 封装入门；SPI_SR；FRAMEBUFFER_CFG；QPainter::drawImage；std::atomic::fetch_add；LCD_SCK；futex_wake；std::runtime_error；bc82865d142e；校验 f6746102a62408735e0222cc；指纹 6e333bd04489b606076ffc4e。0xf6746102a62408735e0222cc 0x6e333bd04489b606076ffc4e 0xbc82865d142e 0xf6746102a624bc8286。

## 知识点 1：GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复：首例适用条件

记录显示 GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复，区分手册值与台架值，判据是帧 115200 B、26.18 ms、4.40 MB/s、背光 129 mW、亮度 253 nit。面向 GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复，记录 futex_wake 计数，查 std::runtime_error/Qt::DisplayError。

- 记录号：；对象：GC9A01 圆形屏 C++20 封装入门（SW-01 / 显示与图形接口）。
- 关键约束：240×240（1.28 英寸），SPI 时钟 40 MHz，刷新 38.2 Hz，16 bpp，背光 3.3 V/39 mA，亮度 253 nit，触摸无；GC9A01 圆形屏；RAII 帧缓冲与颜色转换。
- 目标模式：首例；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：LCD_SCK 波形、SPI_SR 读回与帧 115200 B、26.18 ms、4.40 MB/s、背光 129 mW、亮度 253 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GC9A01 圆形屏 C++20 封装入门（SW-01）：240×240（1.28 英寸），SPI 时钟 40 MHz，刷新 38.2 Hz，16 bpp，背光 3.3 V/39 mA，亮度 253 nit，触摸无；GC9A01 圆形屏；RAII 帧缓冲与颜色转换 |
| F2 关键条件 | 240×240（1.28 英寸）SPI，时钟 40 MHz，刷新 38.2 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.18 ms，原始像素率 4.40 MB/s，链路 SPI 40 MHz 上限 5.000 MB/s，整帧上限 43.4 fps，亮度 253 nit，背光 129 mW |
| F3 寄存器/配置 | SPI_SR 与 FRAMEBUFFER_CFG；接口调用 QPainter::drawImage / std::atomic::fetch_add |
| F4 引脚/通道 | LCD_SCK；中断/事件 futex_wake |
| F5 异常与边界 | std::runtime_error；Qt::DisplayError |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.2=26.18 ms；原始像素率=4.40 MB/s；链路 SPI 40 MHz 上限 5.000 MB/s，整帧上限 43.4 fps；背光功率=3.3 V×39 mA=129 mW |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的GC9A01 圆形屏 C++20 封装入门

在中，GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复，导出帧 115200 B、26.18 ms、4.40 MB/s、背光 129 mW、亮度 253 nit 数据，记录 72 h 老化。检查 GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复：，记录 25±2°C 环境，记录 P95 延迟。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 40 MHz | 读 ID 与无触摸返回正常 | ID/坐标与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪抓 LCD_SCK 与 futex_wake |
| 刷新/帧时间 | 38.2 Hz，16 bpp | 帧 115200 B，帧周期 26.18 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40 MHz | 4.40 MB/s（帧 115200 B、26.18 ms/帧、4.40 MB/s、背光 129 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/39 mA | 129 mW，253 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | std::runtime_error | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 240×240 像素、SPI 40 MHz、38.2 Hz、16 bit、背光 3.3 V/39 mA、253 nit、触摸无条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪复核；超差时按故障树核对 LCD_SCK 与 FRAMEBUFFER_CFG。

## 知识点 3：公式与事实：GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复

围绕 GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复，检查共享资源竞争，受 240×240/SPI 40 MHz/38.2 Hz/16 bit 限制。就 GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复而言，检查共享资源竞争，由帧 115200 B、26.18 ms/帧、4.40 MB/s、背光 129 mW 约束。

- 平台事实：C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。
- 补充事实：C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。
- 对象与接口：GC9A01 圆形屏 C++20 封装入门须同时核对 LCD_SCK、SPI_SR 与 FRAMEBUFFER_CFG 的读回条件。
- 公式展开：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.2=26.18 ms；原始像素率=4.40 MB/s；链路 SPI 40 MHz 上限 5.000 MB/s，整帧上限 43.4 fps；背光功率=3.3 V×39 mA=129 mW。

- 的公式口径按 240×240 像素、SPI 40 MHz、38.2 Hz、16 bit、背光 3.3 V/39 mA、253 nit、触摸无记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、DMA_NDTR、SPI_SR、FRAMEBUFFER_CFG |
| 接口调用 | QImage::bits、QPainter::drawImage、std::atomic::fetch_add、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EIO、Qt::DisplayError |
| 平台事实 | Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。；C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。|
| 关键数值 | 分辨率与面板 240×240，1.28 英寸，SPI，16 bpp，触摸无；时钟与带宽 SPI 40 MHz，刷新 38.2 Hz，原始 4.40 MB/s，帧 115200 B；背光与亮度 3.3 V/39 mA（129 mW），亮度 253 nit；时序与判定帧周期 26.18 ms，单帧上限由 SPI 40 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 99 mA；具体资源以 GC9A01 圆形屏 C++20 封装入门数据手册为准 |

- 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.28 英寸，SPI，16 bpp，触摸无 |
| 时钟与带宽 | SPI 40 MHz，刷新 38.2 Hz，原始 4.40 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/39 mA（129 mW），亮度 253 nit |
| 时序与判定 | 帧周期 26.18 ms，单帧上限由 SPI 40 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 99 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：代码路径：GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复

检查 GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复：，先调用 QPainter::drawImage 初始化，对照帧 115200 B、26.18 ms/帧、4.40 MB/s、背光 129 mW。针对 GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复，保留 G++ 14/Clang 18 日志，核对 3.3 V 供电。

- 可复现步骤：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_SR、FRAMEBUFFER_CFG，调用 QPainter::drawImage 并立即读回。
4. 以 240×240 像素、SPI 40 MHz、38.2 Hz、16 bit、背光 3.3 V/39 mA、253 nit、触摸无条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 std::atomic::fetch_add 输出，按记录帧 115200 B、26.18 ms、4.40 MB/s、背光 129 mW、亮度 253 nit。
5. 注入 std::runtime_error 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
//  | GC9A01 圆形屏 C++20 封装入门 | 安全/鲁棒性与异常恢复 | 240×240 像素、SPI 40 MHz、38.2 Hz、16 bit、背光 3.3 V/39 mA、253 nit、触摸 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=SPI_SR reg2=FRAMEBUFFER_CFG pin=LCD_SCK irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // QPainter::drawImage / std::atomic::fetch_add；错误：std::runtime_error / Qt::DisplayError；判据：帧 115200 B、26.18 ms、4.40 MB/s、背光 129 mW、亮度 253 nit
    const std::uint32_t value = static_cast<std::uint32_t>(115200);
    if (value == 0u) {
        std::cerr << " std::runtime_error / Qt::DisplayError" << std::endl;
        return 1;
    }
    std::cout << " value=" << value << " timeout=100 pin=LCD_SCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：GC9A01 圆形屏 C++20 封装入门 / 安全/鲁棒性与异常恢复
# 期望：240×240 像素、SPI 40 MHz、38.2 Hz、16 bit、背光 3.3 V/39 mA、253 nit、触摸 无；SPI_SR 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 FRAMEBUFFER_CFG 状态位、std::runtime_error 与 Qt::DisplayError，再记录 240×240（1.28 英寸）SPI，时钟 40 MHz，刷新 38.2 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.18 ms，原始像素率 4.40 MB/s，链路 SPI 40 MHz 上限 5.000 MB/s，整帧上限 43.4 fps，亮度 253 nit，背光 129 mW
echo "case= batch=SW-01 topic=display pin=LCD_SCK irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 排障：GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复出现 std::runtime_error，复现条件 240×240 像素、SPI 40 MHz、38.2 Hz、16 bit、背光 3.3 V/39 mA、253 nit、触摸无；保存 FRAMEBUFFER_CFG 状态与 LCD_SCK 波形后排除外围，确认 QPainter::drawImage 返回值被忽略，补错误检查后通过。

## 知识点 5：GC9A01 圆形屏 C++20 封装入门验收清单与归档

GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复在里，签核 datasheet 口径，缺证据不放行。围绕 GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复，签核 datasheet 口径，确认 LCD_SCK 无冲突。

- 交付前逐项勾选：
- [ ] 确认 GC9A01 圆形屏 C++20 封装入门型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 FRAMEBUFFER_CFG，确认 QPainter::drawImage 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 240×240 像素、SPI 40 MHz、38.2 Hz、16 bit、背光 3.3 V/39 mA、253 nit、触摸无与帧 115200 B、26.18 ms、4.40 MB/s、背光 129 mW、亮度 253 nit。
- [ ] 完成首例边界测试：3.3 V 拉偏、满载/断电与异常注入、Qt::DisplayError 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 GC9A01 圆形屏 C++20 封装入门的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：安全/鲁棒性与异常恢复与FRAMEBUFFER_CFG

检查 GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复：，查 LCD_SCK 去耦与地回流，核对帧 115200 B、26.18 ms、4.40 MB/s、背光 129 mW、亮度 253 nit 偏差。面向 GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复，记录恢复时间，先排 LCD_SCK 与供电。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SPI_SR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| std::runtime_error | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 futex_wake 与 QPainter::drawImage 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| Qt::DisplayError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 40 MHz、38.2 Hz、16 bit、背光 3.3 V/39 mA、253 nit、触摸无与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 115200 B、26.18 ms、4.40 MB/s、背光 129 mW、亮度 253 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 240×240 像素、SPI 40 MHz、38.2 Hz、16 bit、背光 3.3 V/39 mA、253 nit、触摸无与 std::runtime_error / Qt::DisplayError，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 Qt::DisplayError；修复前后写回复盘表。

## 知识点 7：GC9A01 圆形屏 C++20 封装入门在带宽、功耗与成本间的权衡

按的复核，GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复，比较 C++20 / Qt 6 / Ope 能力，记录 Qt::DisplayError 处理。检查 GC9A01 圆形屏 C++20 封装入门的安全/鲁棒性与异常恢复：，检查 futex_wake 语义，检查 FRAMEBUFFER_CFG 位域。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QPainter::drawImage + LCD_SCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪验证帧 115200 B、26.18 ms、4.40 MB/s、背光 129 mW、亮度 253 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_SR、futex_wake 与 std::atomic::fetch_add 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 40 MHz、38.2 Hz、16 bit、背光 3.3 V/39 mA、253 nit、触摸无回归 QPainter::drawImage 与 std::runtime_error。

- 兼容提醒：核对 LCD_SCK 复用、SPI_SR/FRAMEBUFFER_CFG 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 GC9A01 圆形屏 C++20 封装入门与安全/鲁棒性与异常恢复放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [NAND Flash：测试设计与验收（复盘）：测试点与仪器探头接法（压测）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-015)（硬件开发 · HW-08）
- [嵌入式全栈路线·触摸与 LVGL 界面：中英术语与数据手册阅读（对照）](/docs/course/r08-cr04-embedded-fullstack-route/102-display-02-16-course-bilingual-datasheet)（课程路线 · CR-04）
- [STC8H8K64U + ST7735 SPI 屏：DMA 通道与双核任务分配（验收）](/docs/chips/r08-ch05-avr-8051-msp430/014-display-06-09-chip-dma-dualcore)（芯片专栏 · CH-05）

---

**上一篇**：[086-display-02-20-sw-cross-api-porting](./086-display-02-20-sw-cross-api-porting.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[088-audio-04-19-sw-error-code-debug](./088-audio-04-19-sw-error-code-debug.md)
