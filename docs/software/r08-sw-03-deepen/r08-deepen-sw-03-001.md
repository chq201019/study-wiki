---
category: software
description: 《02 std::forward 与完美转发》的音视频流/网络与协议：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- software
- sw-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- platform/cpp
- extra_deepen
title: 深化：02 std::forward 与完美转发：音视频流/网络与协议（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 02 std::forward 与完美转发：音视频流/网络与协议（首例）

> 适用边界：讨论 《02 std::forward 与完美转发》 的音视频流/网络与协议，128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 21.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.62 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 142 nit，背光 53 mW，超出边界须按新条件重算。

 索引：sw-stream-network-protocol；音视频流/网络与协议；首例；《02 std::forward 与完美转发》；SPI_SR；FRAMEBUFFER_CFG；QImage::bits；dma_start；LCD_CS；timerfd；std::runtime_error；ce7dafa1512d；校验 c16457a154f93108dce84688；指纹 ec0e45c781de369f520a0733。0xc16457a154f93108dce84688 0xec0e45c781de369f520a0733 0xce7dafa1512d 0xc16457a154f9ce7daf。

## 知识点 1：音视频流/网络与协议落点：《02 std::forward 与完美转发》判定口径

 面向 《02 std::forward 与完美转发》 的音视频流/网络与协议，检查 std::runtime_error 边界，绑定 QImage::bits 返回。处理 《02 std::forward 与完美转发》 的音视频流/网络与协议时，按 calculated 口径留痕，对原因：arg 有名字 → 是 lvalue → 重载决议选左值版本复核。

- 记录号：；对象：《02 std::forward 与完美转发》（SW-03 / 显示与图形接口）。
- 关键约束：原因：arg 有名字 → 是 lvalue → 重载决议选左值版本；右值性在传递过程中丢失了；参照模块：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21 Hz，1 bpp，背光 3.3 V/16 mA，亮度 142 nit，触摸无；SH1106，132×64 显存偏移；Pico SDK I2C。
- 目标模式：首例；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：LCD_CS 波形、SPI_SR 读回与帧 1024 B、47.62 ms、0.02 MB/s、背光 53 mW、亮度 142 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《02 std::forward 与完美转发》（SW-03）：原因：arg 有名字 → 是 lvalue → 重载决议选左值版本；右值性在传递过程中丢失了；参照模块：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21 Hz，1 bpp，背光 3.3 V/16 mA，亮度 142 nit，触摸无；SH1106，132×64 显存偏移；Pico SDK I2C |
| F2 关键条件 | 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 21.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.62 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 142 nit，背光 53 mW |
| F3 寄存器/配置 | SPI_SR 与 FRAMEBUFFER_CFG；接口调用 QImage::bits / dma_start |
| F4 引脚/通道 | LCD_CS；中断/事件 timerfd |
| F5 异常与边界 | std::runtime_error；EIO |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.0=47.62 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×16 mA=53 mW |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：《02 std::forward 与完美转发》的std::runtime_error

按的复核，《02 std::forward 与完美转发》 的音视频流/网络与协议，对比空载与满载帧 1024 B、47.62 ms、0.02 MB/s、背光 53 mW、亮度 142 nit，检查 DMA 缓冲。在中，《02 std::forward 与完美转发》 的音视频流/网络与协议，验证 std::runtime_error 修复效果，恢复约 1 s。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 SPI_SR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| std::runtime_error | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 timerfd 与 QImage::bits 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/16 mA、142 nit、触摸无与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 1024 B、47.62 ms、0.02 MB/s、背光 53 mW、亮度 142 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/16 mA、142 nit、触摸无与 std::runtime_error / EIO，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 EIO；修复前后写回复盘表。

## 知识点 3：音视频流/网络与协议背后的SPI_SR与128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/16 mA、142 nit、触摸无

 将音视频流/网络与协议拆为时钟、LCD_CS 电平、SPI_SR 状态与 dma_start 数据流。围绕 《02 std::forward 与完美转发》 的音视频流/网络与协议，检查共享资源竞争，受 128×64/I2C 0.4 MHz/21 Hz/1 bit 限制。

- 平台事实：C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。
- 补充事实：C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。
- 对象与接口：《02 std::forward 与完美转发》 须同时核对 LCD_CS、SPI_SR 与 FRAMEBUFFER_CFG 的读回条件。
- 公式展开：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.0=47.62 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×16 mA=53 mW。

- 的公式口径按 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/16 mA、142 nit、触摸无记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、DMA_NDTR、SPI_SR、FRAMEBUFFER_CFG |
| 接口调用 | QImage::bits、QPainter::drawImage、std::atomic::fetch_add、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EIO、Qt::DisplayError |
| 平台事实 | Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。；C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。|
| 关键数值 | 分辨率与面板 128×64，1.3 英寸，I2C，1 bpp，触摸无；时钟与带宽 I2C 0.4 MHz，刷新 21.0 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/16 mA（53 mW），亮度 142 nit；时序与判定帧周期 47.62 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 76 mA；具体资源以 《02 std::forward 与完美转发》 数据手册为准 |

- 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，1.3 英寸，I2C，1 bpp，触摸无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 21.0 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/16 mA（53 mW），亮度 142 nit |
| 时序与判定 | 帧周期 47.62 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 76 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：音视频流/网络与协议实操：《02 std::forward 与完美转发》接线与初始化

 的代码把音视频流/网络与协议分成板级、驱动、数据流与校验四段。针对 《02 std::forward 与完美转发》 的音视频流/网络与协议，写 FRAMEBUFFER_CFG 后立即校验，条件固定 128×64/I2C 0.4 MHz/21 Hz/1 bit。

- 可复现步骤：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_SR、FRAMEBUFFER_CFG，调用 QImage::bits 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/16 mA、142 nit、触摸无条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 dma_start 输出，按记录帧 1024 B、47.62 ms、0.02 MB/s、背光 53 mW、亮度 142 nit。
5. 注入 std::runtime_error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
//  | 《02 std::forward 与完美转发》 | 音视频流/网络与协议 | 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/16 mA、142 nit、触摸 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=SPI_SR reg2=FRAMEBUFFER_CFG pin=LCD_CS irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // QImage::bits / dma_start；错误：std::runtime_error / EIO；判据：帧 1024 B、47.62 ms、0.02 MB/s、背光 53 mW、亮度 142 nit
    const std::uint32_t value = static_cast<std::uint32_t>(1024);
    if (value == 0u) {
        std::cerr << " std::runtime_error / EIO" << std::endl;
        return 1;
    }
    std::cout << " value=" << value << " timeout=100 pin=LCD_CS" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《02 std::forward 与完美转发》 / 音视频流/网络与协议
# 期望：128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/16 mA、142 nit、触摸 无；SPI_SR 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 FRAMEBUFFER_CFG 状态位、std::runtime_error 与 EIO，再记录 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 21.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.62 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 142 nit，背光 53 mW
echo "case= batch=SW-03 topic=display pin=LCD_CS irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试：《02 std::forward 与完美转发》 在首例模式出现 EIO；核对供电、时钟与 LCD_CS 电平，读回 SPI_SR/FRAMEBUFFER_CFG 发现 QImage::bits 配置与预期不符，改为 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/16 mA、142 nit、触摸无后通过。

## 知识点 5：音视频流/网络与协议最终检查：《02 std::forward 与完美转发》

围绕 《02 std::forward 与完美转发》 的音视频流/网络与协议，签核 calculated 口径，确认 LCD_CS 无冲突。针对 《02 std::forward 与完美转发》 的音视频流/网络与协议，归档 CSV 与寄存器转储，核对 dma_start 输出。

- 交付前逐项勾选：
- [ ] 确认 《02 std::forward 与完美转发》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 FRAMEBUFFER_CFG，确认 QImage::bits 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/16 mA、142 nit、触摸无与帧 1024 B、47.62 ms、0.02 MB/s、背光 53 mW、亮度 142 nit。
- [ ] 完成首例边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《02 std::forward 与完美转发》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《02 std::forward 与完美转发》在带宽、功耗与成本间的权衡

对 《02 std::forward 与完美转发》 的音视频流/网络与协议，记录帧 1024 B、47.62 ms/帧、0.02 MB/s、背光 53 mW 对照，检查 FRAMEBUFFER_CFG 位域。按的复核，《02 std::forward 与完美转发》 的音视频流/网络与协议，先对齐 3.3 V 与 LCD_CS，绑定 C++20 / Qt 6 / Ope 版本。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QImage::bits + LCD_CS | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪验证帧 1024 B、47.62 ms、0.02 MB/s、背光 53 mW、亮度 142 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_SR、timerfd 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/16 mA、142 nit、触摸无回归 QImage::bits 与 std::runtime_error。

- 兼容提醒：核对 LCD_CS 复用、SPI_SR/FRAMEBUFFER_CFG 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：《02 std::forward 与完美转发》的音视频流/网络与协议数据表与误差

检查 《02 std::forward 与完美转发》 的音视频流/网络与协议：，用第二台仪表复测，复测 76 mA。连续采样 100 次，统计 P95 与 76 mA 峰值。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与无触摸返回正常 | ID/坐标与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪抓 LCD_CS 与 timerfd |
| 刷新/帧时间 | 21.0 Hz，1 bpp | 帧 1024 B，帧周期 47.62 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、47.62 ms/帧、0.02 MB/s、背光 53 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/16 mA | 53 mW，142 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | std::runtime_error | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/16 mA、142 nit、触摸无条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪复核；超差时按故障树核对 LCD_CS 与 FRAMEBUFFER_CFG。

## 交叉链接

> 以下链接把中的 《02 std::forward 与完美转发》 与音视频流/网络与协议放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：排线连接器与整机装配（低功耗）](/docs/hardware/r08-hw02-display-interfaces/047-display-11-17-hw-fpc-connector-assembly)（硬件开发 · HW-02）
- [l0 起步阶段：导学与第一课（验收）](/docs/course/cr-01-deepen/010-shenhua-obj01-asp31)（课程路线 · CR-01）
- [Kendryte K210 KPU 摄像头开发板：内存带宽/LPDDR/PSRAM 预算（标定）](/docs/chips/r08-ch06-riscv-domestic/049-edge-ai-09-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
- 原页互链：[02 std::forward 与完美转发](/docs/software/cpp/move-semantics-02)（同栏目基础页，独立深化对应原页）

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[r08-deepen-sw-03-002](./r08-deepen-sw-03-002.md)
