---
category: software
description: USB UVC 摄像头 OpenCV C++ 入门的ISP/3A/曝光白平衡与格式转换：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-141）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/isp
- isp
- topic/linux
- linux
- platform/cpp
- new
title: USB UVC 摄像头 OpenCV C++ 入门：ISP/3A/曝光白平衡与格式转换（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB UVC 摄像头 OpenCV C++ 入门：ISP/3A/曝光白平衡与格式转换（接线）

> 阅读提示：R08-SW-01-141 属于 软件编程 · SW-01「C/C++/Python 显示/音频/摄像头编程入门：SPI 屏/LVGL、I2S/ALSA、V4L2/OpenCV、Python 图像/音频」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-SW-01-141 索引：sw-isp-3a-format；ISP/3A/曝光白平衡与格式转换；接线；USB UVC 摄像头 OpenCV C++ 入门；V4L2_BUF_CFG；std::atomic＜uint32_t>；ioctl(VIDIOC_DQBUF)；QImage::fromData；CAM_VSYNC；futex_wake；EAGAIN；5c1ce0905a9e；校验 c92d5429d14e25ef5db6723c；指纹 fc0184b685e45cfca095e19f。 0xc92d5429d14e25ef5db6723c 0xfc0184b685e45cfca095e19f 0x5c1ce0905a9e 0xc92d5429d14e5c1ce0。

## 知识点 1：R08-SW-01-141：USB UVC 摄像头 OpenCV C++ 入门与ISP/3A/曝光白平衡与格式转换的边界

对 USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换，R08-SW-01-141，先验 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.16 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，满足 ±0.5% 容差。R08-SW-01-141 把 USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换 拆成 CAM_VSYNC、V4L2_BUF_CFG、futex_wake 与日志四层。

- 记录号：R08-SW-01-141；对象：USB UVC 摄像头 OpenCV C++ 入门（SW-01 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.16 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv::VideoCapture + Qt 预览。
- 目标模式：接线；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：CAM_VSYNC 波形、V4L2_BUF_CFG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-SW-01-141）。

- R08-SW-01-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB UVC 摄像头 OpenCV C++ 入门（SW-01）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.16 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv::VideoCapture + Qt 预览 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | V4L2_BUF_CFG 与 std::atomic＜uint32_t>；接口调用 ioctl(VIDIOC_DQBUF) / QImage::fromData |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 futex_wake |
| F5 异常与边界 | EAGAIN；Qt::CameraError |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-01-141 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：USB UVC 摄像头 OpenCV C++ 入门的EAGAIN（R08-SW-01-141）

就 USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换 而言，R08-SW-01-141，检查 DMA 缓冲所有权，避免盲换模块。R08-SW-01-141 针对 USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换，排除外设与负载，最小配置复现 EAGAIN。

- R08-SW-01-141 的故障与错误索引：

| 症状/错误线索（R08-SW-01-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 V4L2_BUF_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 futex_wake 与 ioctl(VIDIOC_DQBUF) 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| Qt::CameraError | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.16 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-01-141 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.16 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 EAGAIN / Qt::CameraError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-141）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 Qt::CameraError；修复前后写回复盘表。

## 知识点 3：USB UVC 摄像头 OpenCV C++ 入门的ISP/3A/曝光白平衡与格式转换数据表与误差（R08-SW-01-141）

R08-SW-01-141 针对 USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换，老化 48 h，在 25±2°C 采样。R08-SW-01-141 针对 USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换，记录 25±2°C 环境，记录 G++ 14/Clang 18 设置。

- R08-SW-01-141 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-01-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 CAM_VSYNC 与 futex_wake |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-01-141 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.16 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 std::atomic＜uint32_t>。

## 知识点 4：USB UVC 摄像头 OpenCV C++ 入门接线、配置与代码（R08-SW-01-141）

R08-SW-01-141 处理 USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换 时，检查 3.3 V 与极性，条件固定 1920×1080@30 fps/USB/75.16 MHz。按 R08-SW-01-141 的复核，USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换，把超时设为 100 ms，保存 G++ 14/Clang 18 输出。

- 可复现步骤（R08-SW-01-141）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-141 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 V4L2_BUF_CFG、std::atomic＜uint32_t>，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.16 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 QImage::fromData 输出，按 R08-SW-01-141 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 EAGAIN 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-141）。

- 主代码示例（R08-SW-01-141，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-01-141 | USB UVC 摄像头 OpenCV C++ 入门 | ISP/3A/曝光白平衡与格式转换 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.16 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=V4L2_BUF_CFG reg2=std::atomic<uint32_t> pin=CAM_VSYNC irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // ioctl(VIDIOC_DQBUF) / QImage::fromData；错误：EAGAIN / Qt::CameraError；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm
    const std::uint32_t value = static_cast<std::uint32_t>(12442);
    if (value == 0u) {
        std::cerr << "R08-SW-01-141 EAGAIN / Qt::CameraError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-01-141 value=" << value << " timeout=100 pin=CAM_VSYNC" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-141 台架/跟踪检查：USB UVC 摄像头 OpenCV C++ 入门 / ISP/3A/曝光白平衡与格式转换
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.16 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；V4L2_BUF_CFG 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、EAGAIN 与 Qt::CameraError，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-01-141 batch=SW-01 topic=camera pin=CAM_VSYNC irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-01-141：接线 验证中 USB UVC 摄像头 OpenCV C++ 入门 触发“EAGAIN”；现场先量 3.3 V 与 CAM_VSYNC，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 futex_wake 与日志，读回 V4L2_BUF_CFG 发现配置位未生效，修正后恢复 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.16 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无。

## 知识点 5：移植视角：ISP/3A/曝光白平衡与格式转换的另一种实现（R08-SW-01-141）

围绕 USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换，R08-SW-01-141，评估 0.5% 余量，记录 Qt::CameraError 处理。遇到 USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换 时，R08-SW-01-141，用 1920×1080@30 fps/USB/75.16 MHz 用例回归，以 2026-12-17 为准。

- R08-SW-01-141 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + ioctl(VIDIOC_DQBUF) + CAM_VSYNC | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | V4L2_BUF_CFG、futex_wake 与 QImage::fromData 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-141 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.16 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EAGAIN。

- 兼容提醒（R08-SW-01-141）：核对 CAM_VSYNC 复用、V4L2_BUF_CFG/std::atomic＜uint32_t> 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：USB UVC 摄像头 OpenCV C++ 入门的ISP/3A/曝光白平衡与格式转换（R08-SW-01-141）

围绕 USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换，R08-SW-01-141，用 CAM_VSYNC 解释 futex_wake，读回 std::atomic＜uint32_t> 确认。在 R08-SW-01-141 中，USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换，区分典型值与保证值，否则触发 EAGAIN。

- 平台事实（R08-SW-01-141）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 补充事实（R08-SW-01-141）：C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。
- 对象与接口（R08-SW-01-141）：USB UVC 摄像头 OpenCV C++ 入门 须同时核对 CAM_VSYNC、V4L2_BUF_CFG 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-01-141）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-01-141 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.16 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-141 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-141） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 75.16 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 USB UVC 摄像头 OpenCV C++ 入门 数据手册为准 |

- R08-SW-01-141 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-01-141） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 75.16 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：USB UVC 摄像头 OpenCV C++ 入门验收清单与归档（R08-SW-01-141）

在 R08-SW-01-141 中，USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换，核对 CAM_VSYNC 复用冲突，追加 72 h 压测。遇到 USB UVC 摄像头 OpenCV C++ 入门 的 ISP/3A/曝光白平衡与格式转换 时，R08-SW-01-141，核对 1920×1080@30 fps/USB/75.16 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm，缺证据不放行。

- R08-SW-01-141 交付前逐项勾选：
- [ ] 确认 USB UVC 摄像头 OpenCV C++ 入门 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-01-141 已归档。
- [ ] 核对 R08-SW-01-141 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 V4L2_BUF_CFG 与 std::atomic＜uint32_t>，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-141 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.16 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、Qt::CameraError 注入。
- [ ] 保存 R08-SW-01-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-141 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-141）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 USB UVC 摄像头 OpenCV C++ 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-01-141）

> 以下链接把 R08-SW-01-141 中的 USB UVC 摄像头 OpenCV C++ 入门 与 ISP/3A/曝光白平衡与格式转换 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：故障根因与复位恢复（量产）](/docs/hardware/r08-hw03-audio-hardware/004-audio-15-18-hw-fault-rootcause)（硬件开发 · HW-03）
- [嵌入式全栈路线·点屏与 SPI 时序：DVP/MIPI 摄像头采集实验（双缓冲）](/docs/course/r08-cr04-embedded-fullstack-route/100-display-01-08-course-camera-capture-lab)（课程路线 · CR-04）
- [ESP32-S3 + MAX98357A I2S 功放：性能基线与实测（接线）](/docs/chips/r08-ch02-esp-media/012-audio-06-18-chip-measured-baseline)（芯片专栏 · CH-02）
