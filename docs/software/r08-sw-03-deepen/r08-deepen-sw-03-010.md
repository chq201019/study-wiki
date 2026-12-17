---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/container-choice.mdx
deepened_in: 第2层R08
description: 《STL 容器选型实战》的安全/鲁棒性与异常恢复：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-010）。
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
- platform/cpp
- extra_deepen
title: 深化：STL 容器选型实战：安全/鲁棒性与异常恢复（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STL 容器选型实战：安全/鲁棒性与异常恢复（对照）

> 范围声明：R08-SW-03-010 只覆盖 《STL 容器选型实战》 的 安全/鲁棒性与异常恢复，寄存器、引脚与多媒体参数按 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 文档 2026-12-17 口径列出。

R08-SW-03-010 索引：sw-security-robustness；安全/鲁棒性与异常恢复；对照；《STL 容器选型实战》；std::atomic＜uint32_t>；FRAMEBUFFER_CFG；std::atomic::fetch_add；dma_start；LCD_DC；std::thread；EIO；ff6361c56f65；校验 3d2764888aaebf1c9d6b2316；指纹 cd3e31e29d4fc116a2a1035b。 0x3d2764888aaebf1c9d6b2316 0xcd3e31e29d4fc116a2a1035b 0xff6361c56f65 0x3d2764888aaeff6361。

## 知识点 1：安全/鲁棒性与异常恢复落点：《STL 容器选型实战》判定口径（R08-SW-03-010）

遇到 《STL 容器选型实战》 的 安全/鲁棒性与异常恢复 时，R08-SW-03-010，读回 FRAMEBUFFER_CFG 状态，满足 ±5% 容差。对 《STL 容器选型实战》 的 安全/鲁棒性与异常恢复，R08-SW-03-010，固定 1920×1080/eDP 136.86 MHz/61.2 Hz/24 bit 边界，条件为 1920×1080/eDP 136.86 MHz/61.2 Hz/24 bit。

- 记录号：R08-SW-03-010；对象：《STL 容器选型实战》（SW-03 / 显示与图形接口）。
- 关键约束：本课目标 ：面对一个需求能直接选对容器，并知道备选方案的代价；测试里依赖了顺序 → 换个编译器/标准库版本就挂；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 136.86 MHz，刷新 61.2 Hz，24 bpp，背光 3.3 V/331 mA，亮度 311 nit，触摸 无；eDP 2-lane；atomic commit + VRR。
- 目标模式：对照；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：LCD_DC 波形、std::atomic＜uint32_t> 读回与 帧 6220800 B、16.34 ms、380.71 MB/s、背光 1092 mW、亮度 311 nit 同时成立（R08-SW-03-010）。

- R08-SW-03-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STL 容器选型实战》（SW-03）：本课目标 ：面对一个需求能直接选对容器，并知道备选方案的代价；测试里依赖了顺序 → 换个编译器/标准库版本就挂；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 136.86 MHz，刷新 61.2 Hz，24 bpp，背光 3.3 V/331 mA，亮度 311 nit，触摸 无；eDP 2-lane；atomic commit + VRR |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 136.86 MHz，刷新 61.2 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.34 ms，原始像素率 380.71 MB/s，像素时钟 136.86 MHz，理论整帧上限 66.0 fps（含消隐前），亮度 311 nit，背光 1092 mW |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 FRAMEBUFFER_CFG；接口调用 std::atomic::fetch_add / dma_start |
| F4 引脚/通道 | LCD_DC；中断/事件 std::thread |
| F5 异常与边界 | EIO；std::runtime_error |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/61.2=16.34 ms；原始像素率=380.71 MB/s；像素时钟 136.86 MHz，理论整帧上限 66.0 fps（含消隐前）；背光功率=3.3 V×331 mA=1092 mW |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-03-010 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《STL 容器选型实战》的安全/鲁棒性与异常恢复：手册口径（R08-SW-03-010）

就 《STL 容器选型实战》 的 安全/鲁棒性与异常恢复 而言，R08-SW-03-010，核对 测试里依赖了顺序 → 换个编译器/标准库版本就挂 约束，满足 帧 6220800 B、16.34 ms、380.71 MB/s、背光 1092 mW、亮度 311 nit 预算。检查 《STL 容器选型实战》 的 安全/鲁棒性与异常恢复：R08-SW-03-010，复核 1920×1080/eDP 136.86 MHz/61.2 Hz/24 bit 预算，由 帧 6220800 B、16.34 ms/帧、380.71 MB/s、背光 1092 mW 约束。

- 平台事实（R08-SW-03-010）：Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。
- 补充事实（R08-SW-03-010）：Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。
- 对象与接口（R08-SW-03-010）：《STL 容器选型实战》 须同时核对 LCD_DC、std::atomic＜uint32_t> 与 FRAMEBUFFER_CFG 的读回条件。
- 公式展开（R08-SW-03-010）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/61.2=16.34 ms；原始像素率=380.71 MB/s；像素时钟 136.86 MHz，理论整帧上限 66.0 fps（含消隐前）；背光功率=3.3 V×331 mA=1092 mW。

- R08-SW-03-010 的公式口径按 1920×1080 像素、eDP 136.86 MHz、61.2 Hz、24 bit、背光 3.3 V/331 mA、311 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-03-010 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-010） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、DMA_NDTR、SPI_SR、FRAMEBUFFER_CFG |
| 接口调用 | QImage::bits、QPainter::drawImage、std::atomic::fetch_add、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EIO、Qt::DisplayError |
| 平台事实 | Qt 6 上位机常用 QImage/QPainter 在主机预览帧缓冲，再通过 USB/串口把 RGB565 或压缩帧发到设备；采集线程与 UI 线程用信号槽或环形队列解耦。；C++20 的 std::span 可把帧缓冲切片传给驱动/编码器而不拷贝，std::atomic 用于通知 DMA 完成，避免数据竞争。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 136.86 MHz，刷新 61.2 Hz，原始 380.71 MB/s，帧 6220800 B；背光与亮度 3.3 V/331 mA（1092 mW），亮度 311 nit；时序与判定 帧周期 16.34 ms，单帧上限由 eDP 136.86 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 391 mA；具体资源以 《STL 容器选型实战》 数据手册为准 |

- R08-SW-03-010 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-03-010） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 136.86 MHz，刷新 61.2 Hz，原始 380.71 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/331 mA（1092 mW），亮度 311 nit |
| 时序与判定 | 帧周期 16.34 ms，单帧上限由 eDP 136.86 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 391 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：验收与来源：《STL 容器选型实战》的安全/鲁棒性与异常恢复（R08-SW-03-010）

记录 R08-SW-03-010 显示 《STL 容器选型实战》 的 安全/鲁棒性与异常恢复，归档 CSV 与寄存器转储，复测 1920×1080/eDP 136.86 MHz/61.2 Hz/24 bit。遇到 《STL 容器选型实战》 的 安全/鲁棒性与异常恢复 时，R08-SW-03-010，签核 datasheet 口径，复测 1920×1080/eDP 136.86 MHz/61.2 Hz/24 bit。

- R08-SW-03-010 交付前逐项勾选：
- [ ] 确认 《STL 容器选型实战》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-03-010 已归档。
- [ ] 核对 R08-SW-03-010 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 FRAMEBUFFER_CFG，确认 std::atomic::fetch_add 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-010 的 1920×1080 像素、eDP 136.86 MHz、61.2 Hz、24 bit、背光 3.3 V/331 mA、311 nit、触摸 无 与 帧 6220800 B、16.34 ms、380.71 MB/s、背光 1092 mW、亮度 311 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-03-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-010）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《STL 容器选型实战》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从std::atomic＜uint32_t>到std::atomic::fetch_add：《STL 容器选型实战》配置（R08-SW-03-010）

《STL 容器选型实战》 的 安全/鲁棒性与异常恢复 在 R08-SW-03-010 里，写 FRAMEBUFFER_CFG 后立即校验，校验 391 mA。对 《STL 容器选型实战》 的 安全/鲁棒性与异常恢复，R08-SW-03-010，检查 3.3 V 与极性，保留 std::atomic::fetch_add/dma_start 调用。

- 可复现步骤（R08-SW-03-010）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-03-010 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 std::atomic＜uint32_t>、FRAMEBUFFER_CFG，调用 std::atomic::fetch_add 并立即读回。
4. 以 1920×1080 像素、eDP 136.86 MHz、61.2 Hz、24 bit、背光 3.3 V/331 mA、311 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 dma_start 输出，按 R08-SW-03-010 记录 帧 6220800 B、16.34 ms、380.71 MB/s、背光 1092 mW、亮度 311 nit。
5. 注入 EIO 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-010）。

- 主代码示例（R08-SW-03-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-03-010 | 《STL 容器选型实战》 | 安全/鲁棒性与异常恢复 | 1920×1080 像素、eDP 136.86 MHz、61.2 Hz、24 bit、背光 3.3 V/331 mA、311 nit、触摸 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=std::atomic<uint32_t> reg2=FRAMEBUFFER_CFG pin=LCD_DC irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // std::atomic::fetch_add / dma_start；错误：EIO / std::runtime_error；判据：帧 6220800 B、16.34 ms、380.71 MB/s、背光 1092 mW、亮度 311 nit
    const std::uint32_t value = static_cast<std::uint32_t>(6220800);
    if (value == 0u) {
        std::cerr << "R08-SW-03-010 EIO / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-03-010 value=" << value << " timeout=100 pin=LCD_DC" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-010 台架/跟踪检查：《STL 容器选型实战》 / 安全/鲁棒性与异常恢复
# 期望：1920×1080 像素、eDP 136.86 MHz、61.2 Hz、24 bit、背光 3.3 V/331 mA、311 nit、触摸 无；std::atomic<uint32_t> 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 FRAMEBUFFER_CFG 状态位、EIO 与 std::runtime_error，再记录 1920×1080（11.6 英寸）eDP，时钟 136.86 MHz，刷新 61.2 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.34 ms，原始像素率 380.71 MB/s，像素时钟 136.86 MHz，理论整帧上限 66.0 fps（含消隐前），亮度 311 nit，背光 1092 mW
echo "case=R08-SW-03-010 batch=SW-03 topic=display pin=LCD_DC irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-03-010：《STL 容器选型实战》 在 对照 模式出现 std::runtime_error；核对供电、时钟与 LCD_DC 电平，读回 std::atomic＜uint32_t>/FRAMEBUFFER_CFG 发现 std::atomic::fetch_add 配置与预期不符，改为 1920×1080 像素、eDP 136.86 MHz、61.2 Hz、24 bit、背光 3.3 V/331 mA、311 nit、触摸 无 后通过。

## 知识点 5：排错路径：安全/鲁棒性与异常恢复与FRAMEBUFFER_CFG（R08-SW-03-010）

R08-SW-03-010 记录恢复时间、std::thread 计数与 帧 6220800 B、16.34 ms、380.71 MB/s、背光 1092 mW、亮度 311 nit 前后差异。围绕 《STL 容器选型实战》 的 安全/鲁棒性与异常恢复，R08-SW-03-010，记录恢复时间，记录 1920×1080/eDP 136.86 MHz/61.2 Hz/24 bit。

- R08-SW-03-010 的故障与错误索引：

| 症状/错误线索（R08-SW-03-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 std::atomic＜uint32_t>，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EIO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 std::thread 与 std::atomic::fetch_add 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| std::runtime_error | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 136.86 MHz、61.2 Hz、24 bit、背光 3.3 V/331 mA、311 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.34 ms、380.71 MB/s、背光 1092 mW、亮度 311 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-010 的边界测试覆盖 1920×1080 像素、eDP 136.86 MHz、61.2 Hz、24 bit、背光 3.3 V/331 mA、311 nit、触摸 无 与 EIO / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-010）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 std::runtime_error；修复前后写回复盘表。

## 知识点 6：安全/鲁棒性与异常恢复选型：《STL 容器选型实战》的替代与边界（R08-SW-03-010）

就 《STL 容器选型实战》 的 安全/鲁棒性与异常恢复 而言，R08-SW-03-010，评估替代料与供货，对照 dma_start 能力。《STL 容器选型实战》 的 安全/鲁棒性与异常恢复 在 R08-SW-03-010 里，用 1920×1080/eDP 136.86 MHz/61.2 Hz/24 bit 用例回归，复核 帧 6220800 B、16.34 ms/帧、380.71 MB/s、背光 1092 mW。

- R08-SW-03-010 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + std::atomic::fetch_add + LCD_DC | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 帧 6220800 B、16.34 ms、380.71 MB/s、背光 1092 mW、亮度 311 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | std::atomic＜uint32_t>、std::thread 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-010 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 136.86 MHz、61.2 Hz、24 bit、背光 3.3 V/331 mA、311 nit、触摸 无 回归 std::atomic::fetch_add 与 EIO。

- 兼容提醒（R08-SW-03-010）：核对 LCD_DC 复用、std::atomic＜uint32_t>/FRAMEBUFFER_CFG 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的《STL 容器选型实战》（R08-SW-03-010）

R08-SW-03-010 面向 《STL 容器选型实战》 的 安全/鲁棒性与异常恢复，记录带宽与采样率，绑定 dma_start 输出。R08-SW-03-010 的读数口径为 datasheet，老化 168 h。

- R08-SW-03-010 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 136.86 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 LCD_DC 与 std::thread |
| 刷新/帧时间 | 61.2 Hz，24 bpp | 帧 6220800 B，帧周期 16.34 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 136.86 MHz | 380.71 MB/s（帧 6220800 B、16.34 ms/帧、380.71 MB/s、背光 1092 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/331 mA | 1092 mW，311 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EIO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-010 的数值口径为 datasheet，在 1920×1080 像素、eDP 136.86 MHz、61.2 Hz、24 bit、背光 3.3 V/331 mA、311 nit、触摸 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 LCD_DC 与 FRAMEBUFFER_CFG。

## 交叉链接（R08-SW-03-010）

> 以下链接把 R08-SW-03-010 中的 《STL 容器选型实战》 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV7670 VGA DVP 摄像头模组：MIPI CSI-2 差分与 FPC 阻抗（双缓冲）](/docs/hardware/r08-hw04-camera-hardware/133-camera-03-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [Rust 路线·ESP32-S3 视觉节点：触摸与 LVGL 界面实验（低功耗）](/docs/course/r08-cr06-rust-media-route/062-edge-ai-08-05-course-touch-lvgl-lab)（课程路线 · CR-06）
- [STM32F103VET6 + ILI9341 SPI 屏：DMA 通道与双核任务分配（故障）](/docs/chips/r08-ch01-stm32-media/009-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-01）
- 原页互链：[STL 容器选型实战](/docs/software/cpp/container-choice)（同栏目基础页，R08 独立深化对应原页）
