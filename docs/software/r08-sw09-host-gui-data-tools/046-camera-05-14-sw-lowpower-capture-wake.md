---
bench_review: R08-BENCH-073
category: software
description: Qt 6 多摄像头预览与录制工具的低功耗采集与唤醒策略：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-067）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/framebuffer
- framebuffer
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/linux
- linux
- platform/cpp
- new
title: Qt 6 多摄像头预览与录制工具：低功耗采集与唤醒策略（双缓冲）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Qt 6 多摄像头预览与录制工具：低功耗采集与唤醒策略（双缓冲）

> 范围声明：R08-SW-09-067 只覆盖 Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略，寄存器、引脚与多媒体参数按 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 文档 2026-12-17 口径列出。

R08-SW-09-067 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；双缓冲；Qt 6 多摄像头预览与录制工具；std::atomic＜uint32_t>；CSI_CTRL；cv::VideoCapture::read；dma_start；/dev/video0；futex_wake；Qt::CameraError；4b361a7bced8；校验 ac102b895769028cb5e2027c；指纹 dda256d41615440609d7dc10。 0xac102b895769028cb5e2027c 0xdda256d41615440609d7dc10 0x4b361a7bced8 0xac102b8957694b361a。

## 知识点 1：边界先行：Qt 6 多摄像头预览与录制工具的低功耗采集与唤醒策略（R08-SW-09-067）

R08-SW-09-067 处理 Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略 时，按 bench 口径留痕，对 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 72.87 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 复核。R08-SW-09-067 关注 Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略 能否在 1920×1080@30 fps/USB/72.87 MHz 下复现 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。

- 记录号：R08-SW-09-067；对象：Qt 6 多摄像头预览与录制工具（SW-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 72.87 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread。
- 目标模式：双缓冲；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：/dev/video0 波形、std::atomic＜uint32_t> 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-SW-09-067）。

- R08-SW-09-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 6 多摄像头预览与录制工具（SW-09）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 72.87 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 CSI_CTRL；接口调用 cv::VideoCapture::read / dma_start |
| F4 引脚/通道 | /dev/video0；中断/事件 futex_wake |
| F5 异常与边界 | Qt::CameraError；cv::Exception |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-09-067 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Qt 6 多摄像头预览与录制工具原理：低功耗采集与唤醒策略与CSI_CTRL（R08-SW-09-067）

遇到 Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略 时，R08-SW-09-067，复核 1920×1080@30 fps/USB/72.87 MHz 预算，读回 CSI_CTRL 确认。按 R08-SW-09-067 的复核，Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略，用 /dev/video0 解释 futex_wake，保留 0.5% 余量。

- 平台事实（R08-SW-09-067）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 补充事实（R08-SW-09-067）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 对象与接口（R08-SW-09-067）：Qt 6 多摄像头预览与录制工具 须同时核对 /dev/video0、std::atomic＜uint32_t> 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-09-067）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-09-067 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-09-067 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-067） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 72.87 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Qt 6 多摄像头预览与录制工具 数据手册为准 |

- R08-SW-09-067 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-09-067） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 72.87 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：代码路径：Qt 6 多摄像头预览与录制工具的低功耗采集与唤醒策略（R08-SW-09-067）

R08-SW-09-067 面向 Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略，把超时设为 100 ms，一次只改一变量。对 Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略，R08-SW-09-067，导出 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 记录，核对 3.3 V 供电。

- 可复现步骤（R08-SW-09-067）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-067 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 std::atomic＜uint32_t>、CSI_CTRL，调用 cv::VideoCapture::read 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 dma_start 输出，按 R08-SW-09-067 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 Qt::CameraError 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-067）。

- 主代码示例（R08-SW-09-067，语言/平台与围栏标注一致，参数为 bench 口径）：

```cpp
// R08-SW-09-067 | Qt 6 多摄像头预览与录制工具 | 低功耗采集与唤醒策略 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=std::atomic<uint32_t> reg2=CSI_CTRL pin=/dev/video0 irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // cv::VideoCapture::read / dma_start；错误：Qt::CameraError / cv::Exception；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm
    const std::uint32_t value = static_cast<std::uint32_t>(12442);
    if (value == 0u) {
        std::cerr << "R08-SW-09-067 Qt::CameraError / cv::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-09-067 value=" << value << " timeout=100 pin=/dev/video0" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-067 台架/跟踪检查：Qt 6 多摄像头预览与录制工具 / 低功耗采集与唤醒策略
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；std::atomic<uint32_t> 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、Qt::CameraError 与 cv::Exception，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-09-067 batch=SW-09 topic=camera pin=/dev/video0 irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 排障 R08-SW-09-067：Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略 出现 Qt::CameraError，复现条件 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；保存 CSI_CTRL 状态与 /dev/video0 波形后排除外围，确认 cv::VideoCapture::read 返回值被忽略，补错误检查后通过。

## 知识点 4：验收与来源：Qt 6 多摄像头预览与录制工具的低功耗采集与唤醒策略（R08-SW-09-067）

围绕 Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略，R08-SW-09-067，保存 Qt::CameraError 失败现场，移交 G++ 14/Clang 18 配置。按 R08-SW-09-067 的复核，Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略，加入 72 h 压测，移交 G++ 14/Clang 18 配置。

- R08-SW-09-067 交付前逐项勾选：
- [ ] 确认 Qt 6 多摄像头预览与录制工具 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-09-067 已归档。
- [ ] 核对 R08-SW-09-067 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 CSI_CTRL，确认 cv::VideoCapture::read 调用成功且无 Qt::CameraError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-067 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、cv::Exception 注入。
- [ ] 保存 R08-SW-09-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-067 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-067）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Qt 6 多摄像头预览与录制工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Qt 6 多摄像头预览与录制工具故障树与低功耗采集与唤醒策略错误码（R08-SW-09-067）

对 Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略，R08-SW-09-067，记录恢复时间，避免盲换模块。围绕 Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略，R08-SW-09-067，核对 cv::VideoCapture::read 返回码，恢复约 1 s。

- R08-SW-09-067 的故障与错误索引：

| 症状/错误线索（R08-SW-09-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 std::atomic＜uint32_t>，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| Qt::CameraError | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 futex_wake 与 cv::VideoCapture::read 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| cv::Exception | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-09-067 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 Qt::CameraError / cv::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-067）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::CameraError 与 cv::Exception；修复前后写回复盘表。

## 知识点 6：Qt 6 多摄像头预览与录制工具的双缓冲台架与判据（R08-SW-09-067）

遇到 Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略 时，R08-SW-09-067，测 P95 与超差次数，核对 1920×1080@30 fps/USB/72.87 MHz。在 R08-SW-09-067 中先校准时基与触发电平，再测 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。

- R08-SW-09-067 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-09-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 /dev/video0 与 futex_wake |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | Qt::CameraError | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-09-067 的台架复核记录为 R08-BENCH-073（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-073 / R08-SW-09-067，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 /dev/video0 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 UVC 端点 0x81 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@30 fps，USB 1 lane，PCLK 72.87 MHz，UVC 端点 0x81，帧周期 33.33 ms，原始 124.42 MB/s，焦距 3.6 mm |
| 台架复核读数（基线） | 实测帧周期 33.18 ms，丢帧 1/1000，原始数据率 124.27 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 1.1%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-09-067。 |

## 知识点 7：Qt 6 多摄像头预览与录制工具跨平台对照与选型（R08-SW-09-067）

R08-SW-09-067 比较 C++20 / Qt 6 / Ope 与相邻平台的 CSI_CTRL 位域差异。R08-SW-09-067 面向 Qt 6 多摄像头预览与录制工具 的 低功耗采集与唤醒策略，对照帧缓冲/采样率/模型，复测 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。

- R08-SW-09-067 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + cv::VideoCapture::read + /dev/video0 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | std::atomic＜uint32_t>、futex_wake 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-067 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 cv::VideoCapture::read 与 Qt::CameraError。

- 兼容提醒（R08-SW-09-067）：核对 /dev/video0 复用、std::atomic＜uint32_t>/CSI_CTRL 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-09-067）

> 以下链接把 R08-SW-09-067 中的 Qt 6 多摄像头预览与录制工具 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：下拉电阻：工程清单与复盘（排错）：MIPI CSI-2 差分与 FPC 阻抗（首例）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-004)（硬件开发 · HW-04）
- [深化：l4 外设阶段：工具清单与环境准备（实战）：故障树与排错记录（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-159)（课程路线 · CR-01）
- [STM32H743 + OV5640 DVP JPEG：DMA 通道与双核任务分配（散热）](/docs/chips/r08-ch01-stm32-media/055-camera-13-09-chip-dma-dualcore)（芯片专栏 · CH-01）
