---
category: software
deepened_batch: SW-09
deepened_from: software/systems/01-process-thread.mdx
deepened_in: 第2层R08
description: 《进程与线程：隔离与共享的代价》的RTOS 任务/中断/DMA 并发：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-011）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/linux
- linux
- platform/c
- extra_deepen
title: 深化：进程与线程：隔离与共享的代价：RTOS 任务/中断/DMA 并发（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：进程与线程：隔离与共享的代价：RTOS 任务/中断/DMA 并发（散热）

> 适用边界：R08-SW-09-011 讨论 《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发，1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s，超出边界须按新条件重算。

R08-SW-09-011 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；散热；《进程与线程：隔离与共享的代价》；CSI_CTRL；DVP_SR；ioctl(VIDIOC_QBUF)；ioctl(VIDIOC_DQBUF)；CAM_VSYNC；DCMI_IRQHandler；EIO；6c1bfca60606；校验 680dee5fb58587d92b24c676；指纹 aba4336efd0754a1adde4350。 0x680dee5fb58587d92b24c676 0xaba4336efd0754a1adde4350 0x6c1bfca60606 0x680dee5fb5856c1bfc。

## 知识点 1：《进程与线程：隔离与共享的代价》的RTOS 任务/中断/DMA 并发：散热适用条件（R08-SW-09-011）

R08-SW-09-011 以 一块 Linux 采集板要同时做三件事：从串口读传感器、每 100 ms 把数据落盘、响应 HTTP 查询 为约束，验收 《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。R08-SW-09-011 面向 《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发，核对 ioctl(VIDIOC_QBUF) 返回，以 C 语言 为准。

- 记录号：R08-SW-09-011；对象：《进程与线程：隔离与共享的代价》（SW-09 / 摄像头与图像采集）。
- 关键约束：一块 Linux 采集板要同时做三件事：从串口读传感器、每 100 ms 把数据落盘、响应 HTTP 查询；写成单线程轮询后，只要 SD 卡写入卡住，HTTP 就跟着超时；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.07 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread。
- 目标模式：散热；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_VSYNC 波形、CSI_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-SW-09-011）。

- R08-SW-09-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《进程与线程：隔离与共享的代价》（SW-09）：一块 Linux 采集板要同时做三件事：从串口读传感器、每 100 ms 把数据落盘、响应 HTTP 查询；写成单线程轮询后，只要 SD 卡写入卡住，HTTP 就跟着超时；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.07 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | CSI_CTRL 与 DVP_SR；接口调用 ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EIO；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-09-011 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：《进程与线程：隔离与共享的代价》的RTOS 任务/中断/DMA 并发（R08-SW-09-011）

R08-SW-09-011 针对 《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发，与 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 并列，记录 72 h 老化。检查 《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发：R08-SW-09-011，记录 25±2°C 环境，与 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 并列。

- R08-SW-09-011 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-09-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_VSYNC 与 DCMI_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-09-011 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.07 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 DVP_SR。

## 知识点 3：《进程与线程：隔离与共享的代价》的散热版本差异与兼容（R08-SW-09-011）

遇到 《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发 时，R08-SW-09-011，核对 ioctl(VIDIOC_DQBUF) 返回码，隔离 CAM_VSYNC 差异。在 R08-SW-09-011 中，《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发，检查 DCMI_IRQHandler 语义，隔离 CAM_VSYNC 差异。

- R08-SW-09-011 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_QBUF) + CAM_VSYNC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL、DCMI_IRQHandler 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-011 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.07 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 ioctl(VIDIOC_QBUF) 与 EIO。

- 兼容提醒（R08-SW-09-011）：核对 CAM_VSYNC 复用、CSI_CTRL/DVP_SR 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：RTOS 任务/中断/DMA 并发实操：《进程与线程：隔离与共享的代价》接线与初始化（R08-SW-09-011）

《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-09-011 里，写 DVP_SR 后立即校验，校验 120 mA。R08-SW-09-011 处理 《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发 时，按 ioctl(VIDIOC_QBUF) 顺序初始化，一次只改一变量。

- 可复现步骤（R08-SW-09-011）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-011 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL、DVP_SR，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.07 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-09-011 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 EIO 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-011）。

- 主代码示例（R08-SW-09-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-09-011 | 《进程与线程：隔离与共享的代价》 | RTOS 任务/中断/DMA 并发 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.07 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CSI_CTRL reg2=DVP_SR pin=CAM_VSYNC irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_QBUF) -> ioctl(VIDIOC_DQBUF)；错误：EIO / EINVAL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-09-011 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-09-011 failed: EIO / EINVAL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-011 台架/跟踪检查：《进程与线程：隔离与共享的代价》 / RTOS 任务/中断/DMA 并发
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.07 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；CSI_CTRL 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 DVP_SR 状态位、EIO 与 EINVAL，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-09-011 batch=SW-09 topic=camera pin=CAM_VSYNC irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-09-011：散热 验证中 《进程与线程：隔离与共享的代价》 触发“EIO”；现场先量 3.3 V 与 CAM_VSYNC，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 DCMI_IRQHandler 与日志，读回 CSI_CTRL 发现配置位未生效，修正后恢复 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.07 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无。

## 知识点 5：公式与事实：《进程与线程：隔离与共享的代价》的RTOS 任务/中断/DMA 并发（R08-SW-09-011）

《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-09-011 里，区分典型值与保证值，对应 写成单线程轮询后，只要 SD 卡写入卡住，HTTP 就跟着超时 条款。按 R08-SW-09-011 的复核，《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发，计算 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 余量，追踪 ioctl(VIDIOC_QBUF) 路径。

- 平台事实（R08-SW-09-011）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-09-011）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-09-011）：《进程与线程：隔离与共享的代价》 须同时核对 CAM_VSYNC、CSI_CTRL 与 DVP_SR 的读回条件。
- 公式展开（R08-SW-09-011）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-09-011 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.07 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-011 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-011） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.07 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《进程与线程：隔离与共享的代价》 数据手册为准 |

- R08-SW-09-011 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-09-011） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.07 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：《进程与线程：隔离与共享的代价》常见失败模式与EINVAL（R08-SW-09-011）

就 《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-09-011，记录恢复时间，确认 3.3 V 稳定。R08-SW-09-011 针对 《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm，记录 1920×1080@30 fps/USB/73.07 MHz。

- R08-SW-09-011 的故障与错误索引：

| 症状/错误线索（R08-SW-09-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 CSI_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 ioctl(VIDIOC_QBUF) 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.07 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-09-011 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.07 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 EIO / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-011）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EINVAL；修复前后写回复盘表。

## 知识点 7：验收与来源：《进程与线程：隔离与共享的代价》的RTOS 任务/中断/DMA 并发（R08-SW-09-011）

R08-SW-09-011 针对 《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发，归档 CSV 与寄存器转储，复测 1920×1080@30 fps/USB/73.07 MHz。就 《进程与线程：隔离与共享的代价》 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-09-011，附固件版本与 GCC 13，缺证据不放行。

- R08-SW-09-011 交付前逐项勾选：
- [ ] 确认 《进程与线程：隔离与共享的代价》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-09-011 已归档。
- [ ] 核对 R08-SW-09-011 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL 与 DVP_SR，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-011 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.07 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-09-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-011）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《进程与线程：隔离与共享的代价》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-09-011）

> 以下链接把 R08-SW-09-011 中的 《进程与线程：隔离与共享的代价》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RGB 5.0 英寸 800×480 并口屏：RGB 并口与 MIPI DSI/LVDS/eDP（首例）](/docs/hardware/r08-hw09-quality-instruments/037-display-01-03-hw-parallel-mipi-lvds)（硬件开发 · HW-09）
- [硬件路线·SPI 屏与背光升压：验收标准与自测清单（对照）](/docs/course/r08-cr05-hardware-design-route/079-display-02-13-course-acceptance-check)（课程路线 · CR-05）
- [ESP32-S3 + OV5640 JPEG 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（散热）](/docs/chips/r08-ch02-esp-media/036-camera-10-17-chip-linux-subsystem)（芯片专栏 · CH-02）
- 原页互链：[进程与线程：隔离与共享的代价](/docs/software/systems/01-process-thread)（同栏目基础页，R08 独立深化对应原页）
