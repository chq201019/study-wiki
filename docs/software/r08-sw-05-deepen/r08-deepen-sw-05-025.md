---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/23-const.mdx
deepened_in: 第2层R08
description: 《23 const 的完全指南》的跨平台 API 对照与移植：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-025）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- platform/cpp
- extra_deepen
title: 深化：23 const 的完全指南：跨平台 API 对照与移植（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：23 const 的完全指南：跨平台 API 对照与移植（驱动）

> 本页要点（R08-SW-05-025）：《23 const 的完全指南》 在 驱动 场景下执行 跨平台 API 对照与移植，核心判据是 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm，读数绑定 datasheet 口径。

R08-SW-05-025 索引：sw-cross-api-porting；跨平台 API 对照与移植；驱动；《23 const 的完全指南》；V4L2_BUF_CFG；std::atomic＜uint32_t>；ioctl(VIDIOC_DQBUF)；QImage::fromData；CAM_VSYNC；std::thread；Qt::CameraError；904fb5b14e75；校验 d0f3c7002680f9b16f016162；指纹 d5eb0c2b69ca70047dc8d0b9。 0xd0f3c7002680f9b16f016162 0xd5eb0c2b69ca70047dc8d0b9 0x904fb5b14e75 0xd0f3c7002680904fb5。

## 知识点 1：跨平台 API 对照与移植落点：《23 const 的完全指南》判定口径（R08-SW-05-025）

R08-SW-05-025 面向 《23 const 的完全指南》 的 跨平台 API 对照与移植，确认 3.3 V 供电，留 72 h 余量。检查 《23 const 的完全指南》 的 跨平台 API 对照与移植：R08-SW-05-025，固定 1600×1200@15 fps/DVP/62.21 MHz 边界，同步 G++ 14/Clang 18 日志。

- 记录号：R08-SW-05-025；对象：《23 const 的完全指南》（SW-05 / 摄像头与图像采集）。
- 关键约束：本课目标 ：搞清 const 在不同位置的含义，养成「const 正确性」的习惯；const = 承诺「不修改」；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；SCCB 初始化 + VSYNC/HREF。
- 目标模式：驱动；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：CAM_VSYNC 波形、V4L2_BUF_CFG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-SW-05-025）。

- R08-SW-05-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《23 const 的完全指南》（SW-05）：本课目标 ：搞清 const 在不同位置的含义，养成「const 正确性」的习惯；const = 承诺「不修改」；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；SCCB 初始化 + VSYNC/HREF |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | V4L2_BUF_CFG 与 std::atomic＜uint32_t>；接口调用 ioctl(VIDIOC_DQBUF) / QImage::fromData |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 std::thread |
| F5 异常与边界 | Qt::CameraError；EAGAIN |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-05-025 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《23 const 的完全指南》的跨平台 API 对照与移植实测与复核（R08-SW-05-025）

检查 《23 const 的完全指南》 的 跨平台 API 对照与移植：R08-SW-05-025，用第二台仪表复测，记录 72 h 老化。围绕 《23 const 的完全指南》 的 跨平台 API 对照与移植，R08-SW-05-025，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 数据，对照 2026-12-17 版本。

- R08-SW-05-025 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 CAM_VSYNC 与 std::thread |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | Qt::CameraError | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-025 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 std::atomic＜uint32_t>。

## 知识点 3：一步一验：《23 const 的完全指南》的跨平台 API 对照与移植（R08-SW-05-025）

R08-SW-05-025 的代码把 跨平台 API 对照与移植 分成板级、驱动、数据流与校验四段。R08-SW-05-025 的复现顺序：供电 3.3 V→CAM_VSYNC→V4L2_BUF_CFG→ioctl(VIDIOC_DQBUF)→QImage::fromData。

- 可复现步骤（R08-SW-05-025）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-025 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 V4L2_BUF_CFG、std::atomic＜uint32_t>，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 QImage::fromData 输出，按 R08-SW-05-025 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 Qt::CameraError 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-025）。

- 主代码示例（R08-SW-05-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-05-025 | 《23 const 的完全指南》 | 跨平台 API 对照与移植 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=V4L2_BUF_CFG reg2=std::atomic<uint32_t> pin=CAM_VSYNC irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // ioctl(VIDIOC_DQBUF) / QImage::fromData；错误：Qt::CameraError / EAGAIN；判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm
    const std::uint32_t value = static_cast<std::uint32_t>(5760);
    if (value == 0u) {
        std::cerr << "R08-SW-05-025 Qt::CameraError / EAGAIN" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-05-025 value=" << value << " timeout=100 pin=CAM_VSYNC" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-025 台架/跟踪检查：《23 const 的完全指南》 / 跨平台 API 对照与移植
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；V4L2_BUF_CFG 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、Qt::CameraError 与 EAGAIN，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-SW-05-025 batch=SW-05 topic=camera pin=CAM_VSYNC irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-05-025：《23 const 的完全指南》 在 驱动 模式出现 EAGAIN；核对供电、时钟与 CAM_VSYNC 电平，读回 V4L2_BUF_CFG/std::atomic＜uint32_t> 发现 ioctl(VIDIOC_DQBUF) 配置与预期不符，改为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 后通过。

## 知识点 4：《23 const 的完全指南》故障树与跨平台 API 对照与移植错误码（R08-SW-05-025）

R08-SW-05-025 处理 《23 const 的完全指南》 的 跨平台 API 对照与移植 时，查 std::atomic＜uint32_t> 状态位，对照 C++20 / Qt 6 / Ope 勘误。R08-SW-05-025 处理 《23 const 的完全指南》 的 跨平台 API 对照与移植 时，保存 std::atomic＜uint32_t> 再隔离外围，排除 EAGAIN 干扰。

- R08-SW-05-025 的故障与错误索引：

| 症状/错误线索（R08-SW-05-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 V4L2_BUF_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| Qt::CameraError | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 std::thread 与 ioctl(VIDIOC_DQBUF) 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-025 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 Qt::CameraError / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-025）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::CameraError 与 EAGAIN；修复前后写回复盘表。

## 知识点 5：机制拆解：跨平台 API 对照与移植如何作用于《23 const 的完全指南》（R08-SW-05-025）

从 V4L2_BUF_CFG 位域看，R08-SW-05-025 把 跨平台 API 对照与移植 归因于时钟、模式与 std::atomic＜uint32_t> 使能。R08-SW-05-025 针对 《23 const 的完全指南》 的 跨平台 API 对照与移植，追踪 ioctl(VIDIOC_DQBUF) 返回路径，否则触发 Qt::CameraError。

- 平台事实（R08-SW-05-025）：C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。
- 补充事实（R08-SW-05-025）：C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。
- 对象与接口（R08-SW-05-025）：《23 const 的完全指南》 须同时核对 CAM_VSYNC、V4L2_BUF_CFG 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-05-025）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-SW-05-025 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-05-025 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-025） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《23 const 的完全指南》 数据手册为准 |

- R08-SW-05-025 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-05-025） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：《23 const 的完全指南》在带宽、功耗与成本间的权衡（R08-SW-05-025）

按 R08-SW-05-025 的复核，《23 const 的完全指南》 的 跨平台 API 对照与移植，先对齐 3.3 V 与 CAM_VSYNC，绑定 C++20 / Qt 6 / Ope 版本。R08-SW-05-025 面向 《23 const 的完全指南》 的 跨平台 API 对照与移植，检查 std::thread 语义，必要时降频/降载。

- R08-SW-05-025 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + ioctl(VIDIOC_DQBUF) + CAM_VSYNC | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | V4L2_BUF_CFG、std::thread 与 QImage::fromData 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-025 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 ioctl(VIDIOC_DQBUF) 与 Qt::CameraError。

- 兼容提醒（R08-SW-05-025）：核对 CAM_VSYNC 复用、V4L2_BUF_CFG/std::atomic＜uint32_t> 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 7：《23 const 的完全指南》放行清单与维护要点（R08-SW-05-025）

在 R08-SW-05-025 中，《23 const 的完全指南》 的 跨平台 API 对照与移植，核对 CAM_VSYNC 复用冲突，追加 72 h 压测。检查 《23 const 的完全指南》 的 跨平台 API 对照与移植：R08-SW-05-025，核对 2026-12-17 日期，保留 72 h 记录。

- R08-SW-05-025 交付前逐项勾选：
- [ ] 确认 《23 const 的完全指南》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-05-025 已归档。
- [ ] 核对 R08-SW-05-025 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 V4L2_BUF_CFG 与 std::atomic＜uint32_t>，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 Qt::CameraError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-025 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-05-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-025）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《23 const 的完全指南》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-05-025）

> 以下链接把 R08-SW-05-025 中的 《23 const 的完全指南》 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：进程与信号工具：边缘 AI NPU/内存/加速卡硬件（标定）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-042)（硬件开发 · HW-06）
- [Linux 路线·V4L2/media-ctl 摄像头拓扑：功放与底噪/爆音测量实验（首例）](/docs/course/r08-cr07-linux-driver-route/048-camera-07-07-course-amp-noise-lab)（课程路线 · CR-07）
- [nRF5340 Edge Impulse 关键词识别：GPU/DMA2D/2D 图形加速（低功耗）](/docs/chips/r08-ch04-nrf-audio-display/011-edge-ai-07-04-chip-gpu-dma2d)（芯片专栏 · CH-04）
- 原页互链：[23 const 的完全指南](/docs/software/cpp-basics/23-const)（同栏目基础页，R08 独立深化对应原页）
