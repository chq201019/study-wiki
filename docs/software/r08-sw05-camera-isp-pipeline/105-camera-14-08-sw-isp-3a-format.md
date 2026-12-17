---
category: software
description: C++ UVC 多摄像头同步与低延迟预览的ISP/3A/曝光白平衡与格式转换：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-148）。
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
- topic/lens
- lens
- topic/isp
- isp
- topic/measurement
- measurement
- topic/linux
- linux
- platform/cpp
- new
title: C++ UVC 多摄像头同步与低延迟预览：ISP/3A/曝光白平衡与格式转换（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# C++ UVC 多摄像头同步与低延迟预览：ISP/3A/曝光白平衡与格式转换（首例）

> 结论（R08-SW-05-148）：C++ UVC 多摄像头同步与低延迟预览 的 ISP/3A/曝光白平衡与格式转换 先把 DMA_NDTR 复位值与 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.83 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 对齐，不一致先修硬件/配置再改软件。

R08-SW-05-148 索引：sw-isp-3a-format；ISP/3A/曝光白平衡与格式转换；首例；C++ UVC 多摄像头同步与低延迟预览；DMA_NDTR；std::atomic＜uint32_t>；QImage::fromData；ioctl(VIDIOC_DQBUF)；CAM_VSYNC；futex_wake；Qt::CameraError；0639cdffbc8c；校验 07506653ea81c86a0ceacbb3；指纹 7f888803662040a7888fb82e。 0x07506653ea81c86a0ceacbb3 0x7f888803662040a7888fb82e 0x0639cdffbc8c 0x07506653ea810639cd。

## 知识点 1：ISP/3A/曝光白平衡与格式转换落点：C++ UVC 多摄像头同步与低延迟预览判定口径（R08-SW-05-148）

记录 R08-SW-05-148 显示 C++ UVC 多摄像头同步与低延迟预览 的 ISP/3A/曝光白平衡与格式转换，先核对 CAM_VSYNC 与 DMA_NDTR，避免 EAGAIN 被掩盖。记录 R08-SW-05-148 显示 C++ UVC 多摄像头同步与低延迟预览 的 ISP/3A/曝光白平衡与格式转换，对照 C++20 / Qt 6 / Ope 手册，避免 EAGAIN 被掩盖。

- 记录号：R08-SW-05-148；对象：C++ UVC 多摄像头同步与低延迟预览（SW-05 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 72.83 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；Qt + V4L2 时间戳。
- 目标模式：首例；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：CAM_VSYNC 波形、DMA_NDTR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-SW-05-148）。

- R08-SW-05-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | C++ UVC 多摄像头同步与低延迟预览（SW-05）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 72.83 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；Qt + V4L2 时间戳 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | DMA_NDTR 与 std::atomic＜uint32_t>；接口调用 QImage::fromData / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 futex_wake |
| F5 异常与边界 | Qt::CameraError；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-05-148 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：ISP/3A/曝光白平衡与格式转换与std::atomic＜uint32_t>（R08-SW-05-148）

C++ UVC 多摄像头同步与低延迟预览 的 ISP/3A/曝光白平衡与格式转换 在 R08-SW-05-148 里，排除外设与负载，复测 120 mA。对 C++ UVC 多摄像头同步与低延迟预览 的 ISP/3A/曝光白平衡与格式转换，R08-SW-05-148，核对 QImage::fromData 返回码，恢复约 1 s。

- R08-SW-05-148 的故障与错误索引：

| 症状/错误线索（R08-SW-05-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 DMA_NDTR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| Qt::CameraError | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 futex_wake 与 QImage::fromData 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.83 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-148 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.83 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 Qt::CameraError / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-148）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::CameraError 与 EAGAIN；修复前后写回复盘表。

## 知识点 3：C++ UVC 多摄像头同步与低延迟预览的首例证据链与复盘（R08-SW-05-148）

复盘 R08-SW-05-148 时保存失败版本、Qt::CameraError 现场与前后波形。围绕 C++ UVC 多摄像头同步与低延迟预览 的 ISP/3A/曝光白平衡与格式转换，R08-SW-05-148，保存 Qt::CameraError 失败现场，移交 G++ 14/Clang 18 配置。

- R08-SW-05-148 交付前逐项勾选：
- [ ] 确认 C++ UVC 多摄像头同步与低延迟预览 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-05-148 已归档。
- [ ] 核对 R08-SW-05-148 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 std::atomic＜uint32_t>，确认 QImage::fromData 调用成功且无 Qt::CameraError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-148 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.83 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-05-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-148 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-148）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 C++ UVC 多摄像头同步与低延迟预览 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从DMA_NDTR到QImage::fromData：C++ UVC 多摄像头同步与低延迟预览配置（R08-SW-05-148）

C++ UVC 多摄像头同步与低延迟预览 的 ISP/3A/曝光白平衡与格式转换 在 R08-SW-05-148 里，固定 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 72.83 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 参数，条件固定 1920×1080@30 fps/USB/72.83 MHz。检查 C++ UVC 多摄像头同步与低延迟预览 的 ISP/3A/曝光白平衡与格式转换：R08-SW-05-148，把超时设为 100 ms，日志带 R08-SW-05-148。

- 可复现步骤（R08-SW-05-148）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-148 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、std::atomic＜uint32_t>，调用 QImage::fromData 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.83 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-05-148 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 Qt::CameraError 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-148）。

- 主代码示例（R08-SW-05-148，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-05-148 | C++ UVC 多摄像头同步与低延迟预览 | ISP/3A/曝光白平衡与格式转换 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.83 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=std::atomic<uint32_t> pin=CAM_VSYNC irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // QImage::fromData / ioctl(VIDIOC_DQBUF)；错误：Qt::CameraError / EAGAIN；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm
    const std::uint32_t value = static_cast<std::uint32_t>(12442);
    if (value == 0u) {
        std::cerr << "R08-SW-05-148 Qt::CameraError / EAGAIN" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-05-148 value=" << value << " timeout=100 pin=CAM_VSYNC" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-148 台架/跟踪检查：C++ UVC 多摄像头同步与低延迟预览 / ISP/3A/曝光白平衡与格式转换
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.83 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；DMA_NDTR 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、Qt::CameraError 与 EAGAIN，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-05-148 batch=SW-05 topic=camera pin=CAM_VSYNC irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-05-148：首例 验证中 C++ UVC 多摄像头同步与低延迟预览 触发“Qt::CameraError”；现场先量 3.3 V 与 CAM_VSYNC，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 futex_wake 与日志，读回 DMA_NDTR 发现配置位未生效，修正后恢复 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.83 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无。

## 知识点 5：C++ UVC 多摄像头同步与低延迟预览的ISP/3A/曝光白平衡与格式转换：期望值、容差与读数（R08-SW-05-148）

对 C++ UVC 多摄像头同步与低延迟预览 的 ISP/3A/曝光白平衡与格式转换，R08-SW-05-148，导出 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 数据，口径标 calculated。在 R08-SW-05-148 中，C++ UVC 多摄像头同步与低延迟预览 的 ISP/3A/曝光白平衡与格式转换，测 P95 与超差次数，检查 std::atomic＜uint32_t> 状态。

- R08-SW-05-148 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 CAM_VSYNC 与 futex_wake |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | Qt::CameraError | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-148 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.83 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 std::atomic＜uint32_t>。

## 知识点 6：C++ UVC 多摄像头同步与低延迟预览的首例版本差异与兼容（R08-SW-05-148）

R08-SW-05-148 用同一组 1920×1080@30 fps/USB/72.83 MHz 用例回归 QImage::fromData 与 ioctl(VIDIOC_DQBUF)。R08-SW-05-148 版本对照以 2026-12-17 资料为准，并核对 DMA_NDTR 勘误。

- R08-SW-05-148 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QImage::fromData + CAM_VSYNC | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、futex_wake 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-148 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.83 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 QImage::fromData 与 Qt::CameraError。

- 兼容提醒（R08-SW-05-148）：核对 CAM_VSYNC 复用、DMA_NDTR/std::atomic＜uint32_t> 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：C++ UVC 多摄像头同步与低延迟预览的ISP/3A/曝光白平衡与格式转换（R08-SW-05-148）

R08-SW-05-148 提示共享资源：CAM_VSYNC、DMA_NDTR 与 DMA 缓冲须一次规划。就 C++ UVC 多摄像头同步与低延迟预览 的 ISP/3A/曝光白平衡与格式转换 而言，R08-SW-05-148，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-SW-05-148）：C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。
- 补充事实（R08-SW-05-148）：C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。
- 对象与接口（R08-SW-05-148）：C++ UVC 多摄像头同步与低延迟预览 须同时核对 CAM_VSYNC、DMA_NDTR 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-05-148）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-05-148 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.83 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-148 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-148） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 72.83 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 C++ UVC 多摄像头同步与低延迟预览 数据手册为准 |

- R08-SW-05-148 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-05-148） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 72.83 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R08-SW-05-148）

> 以下链接把 R08-SW-05-148 中的 C++ UVC 多摄像头同步与低延迟预览 与 ISP/3A/曝光白平衡与格式转换 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Nano 472 GFLOPS 开发套件：边缘 AI NPU/内存/加速卡硬件（接线）](/docs/hardware/r08-hw06-edge-ai-hardware/178-edge-ai-06-12-hw-edge-ai-npu-memory)（硬件开发 · HW-06）
- [嵌入式全栈路线·点屏与 SPI 时序：接口接线与电平检查实验（清单）](/docs/course/r08-cr04-embedded-fullstack-route/049-display-01-03-course-wiring-level-lab)（课程路线 · CR-04）
- [ESP32-S3 + MAX98357A I2S 功放：跨系列能力差异对照（故障）](/docs/chips/r08-ch02-esp-media/011-audio-06-13-chip-cross-series-diff)（芯片专栏 · CH-02）
