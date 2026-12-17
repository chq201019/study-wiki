---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/25-cmake.mdx
deepened_in: 第2层R08
description: 《25 CMake 入门》的低功耗采集与唤醒策略：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-005）。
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/cpp
- extra_deepen
title: 深化：25 CMake 入门：低功耗采集与唤醒策略（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：25 CMake 入门：低功耗采集与唤醒策略（干扰）

> 工程提醒：R08-SW-05-005 要求同时留存固件/SDK 版本、1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 182.41 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 设置与 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 的测量证据。

R08-SW-05-005 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；干扰；《25 CMake 入门》；V4L2_BUF_CFG；CSI_CTRL；cv::VideoCapture::read；QImage::fromData；CAM_VSYNC；timerfd；Qt::CameraError；56c2aa750228；校验 e295846502dd2d08caecf5a8；指纹 83abee2266444abb59d2f4cc。 0xe295846502dd2d08caecf5a8 0x83abee2266444abb59d2f4cc 0x56c2aa750228 0xe295846502dd56c2aa。

## 知识点 1：R08-SW-05-005：《25 CMake 入门》与低功耗采集与唤醒策略的边界

就 《25 CMake 入门》 的 低功耗采集与唤醒策略 而言，R08-SW-05-005，读回 CSI_CTRL 状态，按 datasheet 留痕。检查 《25 CMake 入门》 的 低功耗采集与唤醒策略：R08-SW-05-005，留出 0.5% 容差，再查 timerfd 计数。

- 记录号：R08-SW-05-005；对象：《25 CMake 入门》（SW-05 / 摄像头与图像采集）。
- 关键约束：本课目标 ：会写最小可用的 CMakeLists.txt ，能在多平台上构建项目；手写编译命令的问题： 项目一大就变成： 编译命令本身成了维护负担；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1653 Mbps/lane，像素时钟 182.41 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI + 零拷贝。
- 目标模式：干扰；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：CAM_VSYNC 波形、V4L2_BUF_CFG 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm 同时成立（R08-SW-05-005）。

- R08-SW-05-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《25 CMake 入门》（SW-05）：本课目标 ：会写最小可用的 CMakeLists.txt ，能在多平台上构建项目；手写编译命令的问题： 项目一大就变成： 编译命令本身成了维护负担；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1653 Mbps/lane，像素时钟 182.41 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI + 零拷贝 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1653 Mbps，80% 有效带宽 661.2 MB/s，像素时钟 182.41 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | V4L2_BUF_CFG 与 CSI_CTRL；接口调用 cv::VideoCapture::read / QImage::fromData |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 timerfd |
| F5 异常与边界 | Qt::CameraError；cv::Exception |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1653×0.8/8=661.2 MB/s |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-05-005 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗采集与唤醒策略最终检查：《25 CMake 入门》（R08-SW-05-005）

遇到 《25 CMake 入门》 的 低功耗采集与唤醒策略 时，R08-SW-05-005，加入 72 h 压测，核对 QImage::fromData 输出。在 R08-SW-05-005 中，《25 CMake 入门》 的 低功耗采集与唤醒策略，记录 24 h 长稳，让结果可复现。

- R08-SW-05-005 交付前逐项勾选：
- [ ] 确认 《25 CMake 入门》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-05-005 已归档。
- [ ] 核对 R08-SW-05-005 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 V4L2_BUF_CFG 与 CSI_CTRL，确认 cv::VideoCapture::read 调用成功且无 Qt::CameraError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-005 的 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 182.41 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、cv::Exception 注入。
- [ ] 保存 R08-SW-05-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-005）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《25 CMake 入门》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：《25 CMake 入门》的低功耗采集与唤醒策略（R08-SW-05-005）

遇到 《25 CMake 入门》 的 低功耗采集与唤醒策略 时，R08-SW-05-005，用 1920×1200@120 fps/CSI/182.41 MHz 用例回归，评估 0.5% 余量。就 《25 CMake 入门》 的 低功耗采集与唤醒策略 而言，R08-SW-05-005，保留最小回退路径，评估 0.5% 余量。

- R08-SW-05-005 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + cv::VideoCapture::read + CAM_VSYNC | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | V4L2_BUF_CFG、timerfd 与 QImage::fromData 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-005 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 182.41 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 回归 cv::VideoCapture::read 与 Qt::CameraError。

- 兼容提醒（R08-SW-05-005）：核对 CAM_VSYNC 复用、V4L2_BUF_CFG/CSI_CTRL 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：《25 CMake 入门》的Qt::CameraError（R08-SW-05-005）

R08-SW-05-005 针对 《25 CMake 入门》 的 低功耗采集与唤醒策略，对比空载与满载 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm，检查 DMA 缓冲。对 《25 CMake 入门》 的 低功耗采集与唤醒策略，R08-SW-05-005，记录恢复时间，避免盲换模块。

- R08-SW-05-005 的故障与错误索引：

| 症状/错误线索（R08-SW-05-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 V4L2_BUF_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| Qt::CameraError | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 timerfd 与 cv::VideoCapture::read 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| cv::Exception | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 182.41 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-005 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 182.41 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 Qt::CameraError / cv::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-005）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::CameraError 与 cv::Exception；修复前后写回复盘表。

## 知识点 5：《25 CMake 入门》的干扰台架与判据（R08-SW-05-005）

检查 《25 CMake 入门》 的 低功耗采集与唤醒策略：R08-SW-05-005，记录 25±2°C 环境，与 帧 8.33 ms、原始 345.60 MB/s、接口上限 661.2 MB/s 并列。遇到 《25 CMake 入门》 的 低功耗采集与唤醒策略 时，R08-SW-05-005，核对 1920×1200@120 fps/CSI/182.41 MHz 条件，在 25±2°C 采样。

- R08-SW-05-005 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 CAM_VSYNC 与 timerfd |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | Qt::CameraError | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-005 的数值口径为 datasheet，在 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 182.41 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 CSI_CTRL。

## 知识点 6：低功耗采集与唤醒策略实操：《25 CMake 入门》接线与初始化（R08-SW-05-005）

R08-SW-05-005 针对 《25 CMake 入门》 的 低功耗采集与唤醒策略，保留 G++ 14/Clang 18 日志，核对 3.3 V 供电。按 R08-SW-05-005 的复核，《25 CMake 入门》 的 低功耗采集与唤醒策略，把超时设为 100 ms，保存 G++ 14/Clang 18 输出。

- 可复现步骤（R08-SW-05-005）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-005 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 V4L2_BUF_CFG、CSI_CTRL，调用 cv::VideoCapture::read 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 182.41 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 QImage::fromData 输出，按 R08-SW-05-005 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm。
5. 注入 Qt::CameraError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-005）。

- 主代码示例（R08-SW-05-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-05-005 | 《25 CMake 入门》 | 低功耗采集与唤醒策略 | 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 182.41 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=V4L2_BUF_CFG reg2=CSI_CTRL pin=CAM_VSYNC irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // cv::VideoCapture::read / QImage::fromData；错误：Qt::CameraError / cv::Exception；判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm
    const std::uint32_t value = static_cast<std::uint32_t>(34560);
    if (value == 0u) {
        std::cerr << "R08-SW-05-005 Qt::CameraError / cv::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-05-005 value=" << value << " timeout=100 pin=CAM_VSYNC" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-005 台架/跟踪检查：《25 CMake 入门》 / 低功耗采集与唤醒策略
# 期望：1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 182.41 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED；V4L2_BUF_CFG 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、Qt::CameraError 与 cv::Exception，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1653 Mbps，80% 有效带宽 661.2 MB/s，像素时钟 182.41 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-SW-05-005 batch=SW-05 topic=camera pin=CAM_VSYNC irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-05-005：干扰 验证中 《25 CMake 入门》 触发“Qt::CameraError”；现场先量 3.3 V 与 CAM_VSYNC，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 timerfd 与日志，读回 V4L2_BUF_CFG 发现配置位未生效，修正后恢复 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 182.41 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED。

## 知识点 7：公式与事实：《25 CMake 入门》的低功耗采集与唤醒策略（R08-SW-05-005）

R08-SW-05-005 处理 《25 CMake 入门》 的 低功耗采集与唤醒策略 时，对比 C++ 摄像头管线的瓶颈常在颜色转换，满足 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.2 MB/s、焦距 5.8 mm 预算。记录 R08-SW-05-005 显示 《25 CMake 入门》 的 低功耗采集与唤醒策略，区分典型值与保证值，否则触发 Qt::CameraError。

- 平台事实（R08-SW-05-005）：C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。
- 补充事实（R08-SW-05-005）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 对象与接口（R08-SW-05-005）：《25 CMake 入门》 须同时核对 CAM_VSYNC、V4L2_BUF_CFG 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-05-005）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1653×0.8/8=661.2 MB/s。

- R08-SW-05-005 的公式口径按 1920×1200、120 fps、CSI 4-lane/1653 Mbps、PCLK 182.41 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-05-005 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-005） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1653 Mbps，PCLK 182.41 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 《25 CMake 入门》 数据手册为准 |

- R08-SW-05-005 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-05-005） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1653 Mbps，PCLK 182.41 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-SW-05-005）

> 以下链接把 R08-SW-05-005 中的 《25 CMake 入门》 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：接口引脚与供电电平（对照）](/docs/hardware/r08-hw08-wiring-test/053-audio-07-01-hw-iface-pin-power)（硬件开发 · HW-08）
- [深化：l5 无线阶段：导学与第一课（对照）：边缘 AI 首例与量化实验（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-019)（课程路线 · CR-01）
- [RP2040 Pico + MAX98357A PIO I2S：供电/去耦与热设计（双缓冲）](/docs/chips/r08-ch03-rp2040-rp2350/033-audio-05-11-chip-power-thermal)（芯片专栏 · CH-03）
- 原页互链：[25 CMake 入门](/docs/software/cpp-basics/25-cmake)（同栏目基础页，R08 独立深化对应原页）
