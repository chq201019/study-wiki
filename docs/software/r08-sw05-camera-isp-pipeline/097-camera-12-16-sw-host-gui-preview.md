---
category: software
description: C++ 全局快门相机管线与 GPU 预处理的上位机/Qt/Web 预览与日志：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-140）。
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
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- platform/cpp
- new
title: C++ 全局快门相机管线与 GPU 预处理：上位机/Qt/Web 预览与日志（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# C++ 全局快门相机管线与 GPU 预处理：上位机/Qt/Web 预览与日志（干扰）

> 适用边界：R08-SW-05-140 讨论 C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志，1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×815 Mbps，80% 有效带宽 163.0 MB/s，像素时钟 101.2 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s，超出边界须按新条件重算。

R08-SW-05-140 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；干扰；C++ 全局快门相机管线与 GPU 预处理；V4L2_BUF_CFG；std::atomic＜uint32_t>；dma_start；cv::VideoCapture::read；CAM_VSYNC；std::thread；EAGAIN；4f46f9e4b369；校验 cd8cc60d61d6f8f2b863e116；指纹 d45489e4cdab95e977e08896。 0xcd8cc60d61d6f8f2b863e116 0xd45489e4cdab95e977e08896 0x4f46f9e4b369 0xcd8cc60d61d64f46f9。

## 知识点 1：R08-SW-05-140：C++ 全局快门相机管线与 GPU 预处理与上位机/Qt/Web 预览与日志的边界

R08-SW-05-140 提醒：C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志 区分手册值、公式值与台架基线。C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志 在 R08-SW-05-140 中量化成 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 163.0 MB/s、焦距 2.8 mm，并绑定 1280×800@120 fps/CSI/101.2 MHz。

- 记录号：R08-SW-05-140；对象：C++ 全局快门相机管线与 GPU 预处理（SW-05 / 摄像头与图像采集）。
- 关键约束：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 815 Mbps/lane，像素时钟 101.2 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门；CUDA/OpenCL 去马赛克。
- 目标模式：干扰；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：CAM_VSYNC 波形、V4L2_BUF_CFG 读回与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 163.0 MB/s、焦距 2.8 mm 同时成立（R08-SW-05-140）。

- R08-SW-05-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | C++ 全局快门相机管线与 GPU 预处理（SW-05）：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 815 Mbps/lane，像素时钟 101.2 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门；CUDA/OpenCL 去马赛克 |
| F2 关键条件 | 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×815 Mbps，80% 有效带宽 163.0 MB/s，像素时钟 101.2 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s |
| F3 寄存器/配置 | V4L2_BUF_CFG 与 std::atomic＜uint32_t>；接口调用 dma_start / cv::VideoCapture::read |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 std::thread |
| F5 异常与边界 | EAGAIN；Qt::CameraError |
| F6 公式/判据 | 像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×815×0.8/8=163.0 MB/s |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-05-140 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：C++ 全局快门相机管线与 GPU 预处理的干扰台架与判据（R08-SW-05-140）

就 C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志 而言，R08-SW-05-140，对 3.3 V 做 ±5% 拉偏，检查 std::atomic＜uint32_t> 状态。检查 C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志：R08-SW-05-140，记录 25±2°C 环境，记录 P95 延迟。

- R08-SW-05-140 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x60，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 CAM_VSYNC 与 std::thread |
| 帧率/帧时间 | 1280×800@120 fps | 帧周期 8.33 ms，原始 153.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 1 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-140 的数值口径为 calculated，在 1280×800、120 fps、CSI 2-lane/815 Mbps、PCLK 101.2 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 std::atomic＜uint32_t>。

## 知识点 3：对照与取舍：C++ 全局快门相机管线与 GPU 预处理的上位机/Qt/Web 预览与日志（R08-SW-05-140）

R08-SW-05-140 版本对照以 2026-12-17 资料为准，并核对 V4L2_BUF_CFG 勘误。遇到 C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志 时，R08-SW-05-140，核对 cv::VideoCapture::read 返回码，隔离 CAM_VSYNC 差异。

- R08-SW-05-140 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + CAM_VSYNC | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 163.0 MB/s、焦距 2.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | V4L2_BUF_CFG、std::thread 与 cv::VideoCapture::read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-140 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1280×800、120 fps、CSI 2-lane/815 Mbps、PCLK 101.2 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 回归 dma_start 与 EAGAIN。

- 兼容提醒（R08-SW-05-140）：核对 CAM_VSYNC 复用、V4L2_BUF_CFG/std::atomic＜uint32_t> 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 4：从V4L2_BUF_CFG到dma_start：C++ 全局快门相机管线与 GPU 预处理配置（R08-SW-05-140）

按 R08-SW-05-140 的复核，C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志，保存 CAM_VSYNC 波形，保留 Qt::CameraError 现场。R08-SW-05-140 面向 C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志，写 std::atomic＜uint32_t> 后立即校验，条件固定 1280×800@120 fps/CSI/101.2 MHz。

- 可复现步骤（R08-SW-05-140）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-140 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 V4L2_BUF_CFG、std::atomic＜uint32_t>，调用 dma_start 并立即读回。
4. 以 1280×800、120 fps、CSI 2-lane/815 Mbps、PCLK 101.2 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 cv::VideoCapture::read 输出，按 R08-SW-05-140 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 163.0 MB/s、焦距 2.8 mm。
5. 注入 EAGAIN 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-140）。

- 主代码示例（R08-SW-05-140，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-05-140 | C++ 全局快门相机管线与 GPU 预处理 | 上位机/Qt/Web 预览与日志 | 1280×800、120 fps、CSI 2-lane/815 Mbps、PCLK 101.2 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=V4L2_BUF_CFG reg2=std::atomic<uint32_t> pin=CAM_VSYNC irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / cv::VideoCapture::read；错误：EAGAIN / Qt::CameraError；判据：1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 163.0 MB/s、焦距 2.8 mm
    const std::uint32_t value = static_cast<std::uint32_t>(15360);
    if (value == 0u) {
        std::cerr << "R08-SW-05-140 EAGAIN / Qt::CameraError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-05-140 value=" << value << " timeout=100 pin=CAM_VSYNC" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-140 台架/跟踪检查：C++ 全局快门相机管线与 GPU 预处理 / 上位机/Qt/Web 预览与日志
# 期望：1280×800、120 fps、CSI 2-lane/815 Mbps、PCLK 101.2 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无；V4L2_BUF_CFG 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、EAGAIN 与 Qt::CameraError，再记录 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×815 Mbps，80% 有效带宽 163.0 MB/s，像素时钟 101.2 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s
echo "case=R08-SW-05-140 batch=SW-05 topic=camera pin=CAM_VSYNC irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 复盘 R08-SW-05-140：C++ 全局快门相机管线与 GPU 预处理 在 1280×800、120 fps、CSI 2-lane/815 Mbps、PCLK 101.2 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 下偶发失败，错误 EAGAIN；日志对齐定位到 std::atomic＜uint32_t> 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：C++ 全局快门相机管线与 GPU 预处理的上位机/Qt/Web 预览与日志：手册口径（R08-SW-05-140）

就 C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志 而言，R08-SW-05-140，检查共享资源竞争，由 帧 8.33 ms、原始 153.60 MB/s、接口上限 163.0 MB/s 约束。围绕 C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志，R08-SW-05-140，区分典型值与保证值，对照 C++20 / Qt 6 / Ope 手册。

- 平台事实（R08-SW-05-140）：C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。
- 补充事实（R08-SW-05-140）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 对象与接口（R08-SW-05-140）：C++ 全局快门相机管线与 GPU 预处理 须同时核对 CAM_VSYNC、V4L2_BUF_CFG 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-05-140）：像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×815×0.8/8=163.0 MB/s。

- R08-SW-05-140 的公式口径按 1280×800、120 fps、CSI 2-lane/815 Mbps、PCLK 101.2 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-140 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-140） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1280×800（1 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 2-lane/815 Mbps，PCLK 101.2 MHz，原始 153.60 MB/s；控制与光学 I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 1.28 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 C++ 全局快门相机管线与 GPU 预处理 数据手册为准 |

- R08-SW-05-140 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-05-140） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1280×800（1 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 2-lane/815 Mbps，PCLK 101.2 MHz，原始 153.60 MB/s |
| 控制与光学 | I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 1.28 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：C++ 全局快门相机管线与 GPU 预处理：故障定位与保护动作（R08-SW-05-140）

R08-SW-05-140 面向 C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志，抓日志与 G++ 14/Clang 18 波形，补测 Qt::CameraError 回归。就 C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志 而言，R08-SW-05-140，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-SW-05-140 的故障与错误索引：

| 症状/错误线索（R08-SW-05-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、I2C 0x60 读写失败 | 读回 V4L2_BUF_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 std::thread 与 dma_start 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| Qt::CameraError | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 163.0 MB/s、焦距 2.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1280×800、120 fps、CSI 2-lane/815 Mbps、PCLK 101.2 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-140 的边界测试覆盖 1280×800、120 fps、CSI 2-lane/815 Mbps、PCLK 101.2 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 EAGAIN / Qt::CameraError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-140）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 Qt::CameraError；修复前后写回复盘表。

## 知识点 7：C++ 全局快门相机管线与 GPU 预处理的上位机/Qt/Web 预览与日志归档与下一步（R08-SW-05-140）

C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志 在 R08-SW-05-140 里，核对 1280×800@120 fps/CSI/101.2 MHz 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 163.0 MB/s、焦距 2.8 mm，核对 2026-12-17 来源。C++ 全局快门相机管线与 GPU 预处理 的 上位机/Qt/Web 预览与日志 在 R08-SW-05-140 里，签核 calculated 口径，确认 CAM_VSYNC 无冲突。

- R08-SW-05-140 交付前逐项勾选：
- [ ] 确认 C++ 全局快门相机管线与 GPU 预处理 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-05-140 已归档。
- [ ] 核对 R08-SW-05-140 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 V4L2_BUF_CFG 与 std::atomic＜uint32_t>，确认 dma_start 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-140 的 1280×800、120 fps、CSI 2-lane/815 Mbps、PCLK 101.2 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 163.0 MB/s、焦距 2.8 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、Qt::CameraError 注入。
- [ ] 保存 R08-SW-05-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-140 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-140）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 C++ 全局快门相机管线与 GPU 预处理 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-05-140）

> 以下链接把 R08-SW-05-140 中的 C++ 全局快门相机管线与 GPU 预处理 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 200 万像素 DVP 摄像头模组：测试点与仪器探头接法（量产）](/docs/hardware/r08-hw04-camera-hardware/107-camera-01-15-hw-testpoint-instrument)（硬件开发 · HW-04）
- [实战路线·DSI 黑屏与上电时序：显示/音频/摄像头/AI 术语与概念（清单）](/docs/course/r08-cr09-project-fault-route/088-display-03-02-course-concepts-terms)（课程路线 · CR-09）
- [RP2040 Pico + ST7789 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（接线）](/docs/chips/r08-ch03-rp2040-rp2350/034-display-01-01-chip-display-controller)（芯片专栏 · CH-03）
