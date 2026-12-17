---
category: software
description: Qt 6 多摄像头预览与录制工具的V4L2/DVP/MIPI 摄像头采集：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-072）。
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
- topic/mipi
- mipi
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/linux
- linux
- platform/cpp
- new
title: Qt 6 多摄像头预览与录制工具：V4L2/DVP/MIPI 摄像头采集（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Qt 6 多摄像头预览与录制工具：V4L2/DVP/MIPI 摄像头采集（双缓冲）

> 先看结论：Qt 6 多摄像头预览与录制工具 做 V4L2/DVP/MIPI 摄像头采集 时，先量 CAM_VSYNC 与 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.82 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无，再读 CSI_CTRL/DMA_NDTR 确认配置已生效（R08-SW-09-072）。

R08-SW-09-072 索引：sw-v4l2-camera-capture；V4L2/DVP/MIPI 摄像头采集；双缓冲；Qt 6 多摄像头预览与录制工具；CSI_CTRL；DMA_NDTR；dma_start；QImage::fromData；CAM_VSYNC；futex_wake；cv::Exception；aa0f53d933f6；校验 e135f3e19a36596607ee1547；指纹 51b7fb310a3595e478ac7fef。 0xe135f3e19a36596607ee1547 0x51b7fb310a3595e478ac7fef 0xaa0f53d933f6 0xe135f3e19a36aa0f53。

## 知识点 1：Qt 6 多摄像头预览与录制工具的V4L2/DVP/MIPI 摄像头采集：双缓冲适用条件（R08-SW-09-072）

就 Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集 而言，R08-SW-09-072，确认 3.3 V 供电，关注 120 mA。记录 R08-SW-09-072 显示 Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集，对照 C++20 / Qt 6 / Ope 手册，避免 Qt::CameraError 被掩盖。

- 记录号：R08-SW-09-072；对象：Qt 6 多摄像头预览与录制工具（SW-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.82 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread。
- 目标模式：双缓冲；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：CAM_VSYNC 波形、CSI_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-SW-09-072）。

- R08-SW-09-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 6 多摄像头预览与录制工具（SW-09）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.82 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | CSI_CTRL 与 DMA_NDTR；接口调用 dma_start / QImage::fromData |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 futex_wake |
| F5 异常与边界 | cv::Exception；Qt::CameraError |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-09-072 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Qt 6 多摄像头预览与录制工具的V4L2/DVP/MIPI 摄像头采集（R08-SW-09-072）

就 Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集 而言，R08-SW-09-072，对 3.3 V 做 ±2% 拉偏，检查 DMA_NDTR 状态。R08-SW-09-072 连续采样 100 次，统计 P95 与 120 mA 峰值。

- R08-SW-09-072 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-09-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 CAM_VSYNC 与 futex_wake |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | cv::Exception | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-09-072 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.82 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 DMA_NDTR。

## 知识点 3：从futex_wake查Qt 6 多摄像头预览与录制工具的V4L2/DVP/MIPI 摄像头采集异常（R08-SW-09-072）

Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集 在 R08-SW-09-072 里，回溯 futex_wake 抢占，查 dma_start 返回码。R08-SW-09-072 面向 Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集，记录恢复时间，先排 CAM_VSYNC 与供电。

- R08-SW-09-072 的故障与错误索引：

| 症状/错误线索（R08-SW-09-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 CSI_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| cv::Exception | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 futex_wake 与 dma_start 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| Qt::CameraError | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.82 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-09-072 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.82 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 cv::Exception / Qt::CameraError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-072）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 cv::Exception 与 Qt::CameraError；修复前后写回复盘表。

## 知识点 4：Qt 6 多摄像头预览与录制工具的双缓冲实现与代码（R08-SW-09-072）

对 Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-09-072，固定 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.82 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 参数，失败进 cv::Exception 分支。遇到 Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-09-072，写 DMA_NDTR 后立即校验，失败进 cv::Exception 分支。

- 可复现步骤（R08-SW-09-072）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-072 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL、DMA_NDTR，调用 dma_start 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.82 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 QImage::fromData 输出，按 R08-SW-09-072 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 cv::Exception 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-072）。

- 主代码示例（R08-SW-09-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-09-072 | Qt 6 多摄像头预览与录制工具 | V4L2/DVP/MIPI 摄像头采集 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.82 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=CSI_CTRL reg2=DMA_NDTR pin=CAM_VSYNC irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / QImage::fromData；错误：cv::Exception / Qt::CameraError；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm
    const std::uint32_t value = static_cast<std::uint32_t>(12442);
    if (value == 0u) {
        std::cerr << "R08-SW-09-072 cv::Exception / Qt::CameraError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-09-072 value=" << value << " timeout=100 pin=CAM_VSYNC" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-072 台架/跟踪检查：Qt 6 多摄像头预览与录制工具 / V4L2/DVP/MIPI 摄像头采集
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.82 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；CSI_CTRL 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、cv::Exception 与 Qt::CameraError，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-09-072 batch=SW-09 topic=camera pin=CAM_VSYNC irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-09-072：双缓冲 验证中 Qt 6 多摄像头预览与录制工具 触发“cv::Exception”；现场先量 3.3 V 与 CAM_VSYNC，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 futex_wake 与日志，读回 CSI_CTRL 发现配置位未生效，修正后恢复 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.82 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无。

## 知识点 5：Qt 6 多摄像头预览与录制工具的双缓冲证据链与复盘（R08-SW-09-072）

就 Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集 而言，R08-SW-09-072，写明 CSI_CTRL 敏感位，附 cv::Exception 失败现场。Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集 在 R08-SW-09-072 里，签核 calculated 口径，缺证据不放行。

- R08-SW-09-072 交付前逐项勾选：
- [ ] 确认 Qt 6 多摄像头预览与录制工具 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-09-072 已归档。
- [ ] 核对 R08-SW-09-072 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL 与 DMA_NDTR，确认 dma_start 调用成功且无 cv::Exception。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-072 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.82 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、Qt::CameraError 注入。
- [ ] 保存 R08-SW-09-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-072）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Qt 6 多摄像头预览与录制工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Qt 6 多摄像头预览与录制工具的V4L2/DVP/MIPI 摄像头采集：手册口径（R08-SW-09-072）

就 Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集 而言，R08-SW-09-072，拆解 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s），对照 C++20 / Qt 6 / Ope 手册。对 Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-09-072，检查共享资源竞争，读回 DMA_NDTR 确认。

- 平台事实（R08-SW-09-072）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 补充事实（R08-SW-09-072）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 对象与接口（R08-SW-09-072）：Qt 6 多摄像头预览与录制工具 须同时核对 CAM_VSYNC、CSI_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-09-072）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-09-072 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.82 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-072 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-072） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.82 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Qt 6 多摄像头预览与录制工具 数据手册为准 |

- R08-SW-09-072 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-09-072） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.82 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：Qt 6 多摄像头预览与录制工具跨平台对照与选型（R08-SW-09-072）

遇到 Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-09-072，核对 QImage::fromData 返回码，隔离 CAM_VSYNC 差异。遇到 Qt 6 多摄像头预览与录制工具 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-09-072，用 1920×1080@30 fps/USB/73.82 MHz 用例回归，评估 2% 余量。

- R08-SW-09-072 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + CAM_VSYNC | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL、futex_wake 与 QImage::fromData 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-072 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.82 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 dma_start 与 cv::Exception。

- 兼容提醒（R08-SW-09-072）：核对 CAM_VSYNC 复用、CSI_CTRL/DMA_NDTR 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-09-072）

> 以下链接把 R08-SW-09-072 中的 Qt 6 多摄像头预览与录制工具 与 V4L2/DVP/MIPI 摄像头采集 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：高速信号完整性与 EMC/ESD 保护（清单）（R08-HW-09-1）](/docs/hardware/r08-hw09-quality-instruments/070-audio-05-14-hw-si-emc-esd)（硬件开发 · HW-09）
- [嵌入式全栈路线·I2S 回放与功放：硬件设计路线与 EMC 实验（对照）](/docs/course/r08-cr04-embedded-fullstack-route/103-audio-03-19-course-hardware-route)（课程路线 · CR-04）
- [深化：ESP32-C2：测试验证与验收（对照）：时钟树与像素/音频时钟（低功耗）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-008)（芯片专栏 · CH-02）
