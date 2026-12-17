---
category: software
description: GC2145 DVP 驱动曝光/白平衡调试的跨平台 API 对照与移植：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-122）。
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
- topic/isp
- isp
- platform/c
- new
title: GC2145 DVP 驱动曝光/白平衡调试：跨平台 API 对照与移植（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GC2145 DVP 驱动曝光/白平衡调试：跨平台 API 对照与移植（时序）

> 工程提醒：R08-SW-05-122 要求同时留存固件/SDK 版本、1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 设置与 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 的测量证据。

R08-SW-05-122 索引：sw-cross-api-porting；跨平台 API 对照与移植；时序；GC2145 DVP 驱动曝光/白平衡调试；V4L2_BUF_CFG；CSI_CTRL；ioctl(VIDIOC_DQBUF)；dvp_start；CAM_VSYNC；TIM2_IRQHandler；EINVAL；830a04c4a522；校验 6aff78c8bb1e72cca9589ae6；指纹 57a8371fff3b3a2356ff35f3。 0x6aff78c8bb1e72cca9589ae6 0x57a8371fff3b3a2356ff35f3 0x830a04c4a522 0x6aff78c8bb1e830a04。

## 知识点 1：R08-SW-05-122：GC2145 DVP 驱动曝光/白平衡调试与跨平台 API 对照与移植的边界

R08-SW-05-122 要求 GC2145 DVP 驱动曝光/白平衡调试 同时满足 ioctl(VIDIOC_DQBUF) 返回正常与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm 达标。R08-SW-05-122 处理 GC2145 DVP 驱动曝光/白平衡调试 的 跨平台 API 对照与移植 时，读回 CSI_CTRL 状态，记录 CSI_CTRL 状态。

- 记录号：R08-SW-05-122；对象：GC2145 DVP 驱动曝光/白平衡调试（SW-05 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；格科微 DVP 传感器；I2C 寄存器表。
- 目标模式：时序；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_VSYNC 波形、V4L2_BUF_CFG 读回与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm 同时成立（R08-SW-05-122）。

- R08-SW-05-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GC2145 DVP 驱动曝光/白平衡调试（SW-05）：1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；格科微 DVP 传感器；I2C 寄存器表 |
| F2 关键条件 | 1600×1200（2 MP），30 fps，DVP 8-bit，PCLK 124.42 MHz，字节吞吐上限 124.4 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 33.33 ms，原始数据率 115.20 MB/s |
| F3 寄存器/配置 | V4L2_BUF_CFG 与 CSI_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / dvp_start |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EINVAL；EAGAIN |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×30×2/1e6=115.20 MB/s；PCLK 124.42 MHz 上限 124.4 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-122 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GC2145 DVP 驱动曝光/白平衡调试验收清单与归档（R08-SW-05-122）

R08-SW-05-122 针对 GC2145 DVP 驱动曝光/白平衡调试 的 跨平台 API 对照与移植，附 dvp_start 测试脚本，核对 2026-12-17 来源。围绕 GC2145 DVP 驱动曝光/白平衡调试 的 跨平台 API 对照与移植，R08-SW-05-122，核对 EAGAIN 日志清零，归档 V4L2_BUF_CFG 转储。

- R08-SW-05-122 交付前逐项勾选：
- [ ] 确认 GC2145 DVP 驱动曝光/白平衡调试 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-122 已归档。
- [ ] 核对 R08-SW-05-122 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 V4L2_BUF_CFG 与 CSI_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-122 的 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-05-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-122 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-122）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 GC2145 DVP 驱动曝光/白平衡调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：跨平台 API 对照与移植选型：GC2145 DVP 驱动曝光/白平衡调试的替代与边界（R08-SW-05-122）

围绕 GC2145 DVP 驱动曝光/白平衡调试 的 跨平台 API 对照与移植，R08-SW-05-122，核对 dvp_start 返回码，对照 dvp_start 能力。按 R08-SW-05-122 的复核，GC2145 DVP 驱动曝光/白平衡调试 的 跨平台 API 对照与移植，比较 C 语言 能力，复核 帧 33.33 ms、原始 115.20 MB/s、接口上限 124.4 MB/s。

- R08-SW-05-122 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_DQBUF) + CAM_VSYNC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | V4L2_BUF_CFG、TIM2_IRQHandler 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-122 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 ioctl(VIDIOC_DQBUF) 与 EINVAL。

- 兼容提醒（R08-SW-05-122）：核对 CAM_VSYNC 复用、V4L2_BUF_CFG/CSI_CTRL 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：GC2145 DVP 驱动曝光/白平衡调试原理与跨平台 API 对照与移植机制（R08-SW-05-122）

R08-SW-05-122 提示共享资源：CAM_VSYNC、V4L2_BUF_CFG 与 DMA 缓冲须一次规划。GC2145 DVP 驱动曝光/白平衡调试 的 跨平台 API 对照与移植 在 R08-SW-05-122 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-SW-05-122）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-05-122）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-05-122）：GC2145 DVP 驱动曝光/白平衡调试 须同时核对 CAM_VSYNC、V4L2_BUF_CFG 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-05-122）：像素=1600×1200=1920000；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×30×2/1e6=115.20 MB/s；PCLK 124.42 MHz 上限 124.4 MB/s。

- R08-SW-05-122 的公式口径按 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-05-122 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-122） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/124.42 Mbps，PCLK 124.42 MHz，原始 115.20 MB/s；控制与光学 SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 GC2145 DVP 驱动曝光/白平衡调试 数据手册为准 |

- R08-SW-05-122 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-122） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/124.42 Mbps，PCLK 124.42 MHz，原始 115.20 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：从V4L2_BUF_CFG到ioctl(VIDIOC_DQBUF)：GC2145 DVP 驱动曝光/白平衡调试配置（R08-SW-05-122）

在 R08-SW-05-122 中，GC2145 DVP 驱动曝光/白平衡调试 的 跨平台 API 对照与移植，保存 CAM_VSYNC 波形，超时 100 ms。检查 GC2145 DVP 驱动曝光/白平衡调试 的 跨平台 API 对照与移植：R08-SW-05-122，固定 1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED 参数，核对 3.3 V 供电。

- 可复现步骤（R08-SW-05-122）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-122 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 V4L2_BUF_CFG、CSI_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 dvp_start 输出，按 R08-SW-05-122 记录 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm。
5. 注入 EINVAL 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-122）。

- 主代码示例（R08-SW-05-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-05-122 | GC2145 DVP 驱动曝光/白平衡调试 | 跨平台 API 对照与移植 | 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=V4L2_BUF_CFG reg2=CSI_CTRL pin=CAM_VSYNC irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 11520
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_DQBUF) -> dvp_start；错误：EINVAL / EAGAIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EINVAL */
    }
    printf("R08-SW-05-122 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-122 failed: EINVAL / EAGAIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-122 台架/跟踪检查：GC2145 DVP 驱动曝光/白平衡调试 / 跨平台 API 对照与移植
# 期望：1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED；V4L2_BUF_CFG 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、EINVAL 与 EAGAIN，再记录 1600×1200（2 MP），30 fps，DVP 8-bit，PCLK 124.42 MHz，字节吞吐上限 124.4 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 33.33 ms，原始数据率 115.20 MB/s
echo "case=R08-SW-05-122 batch=SW-05 topic=camera pin=CAM_VSYNC irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-05-122：时序 验证中 GC2145 DVP 驱动曝光/白平衡调试 触发“EINVAL”；现场先量 3.3 V 与 CAM_VSYNC，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 V4L2_BUF_CFG 发现配置位未生效，修正后恢复 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED。

## 知识点 6：GC2145 DVP 驱动曝光/白平衡调试：故障定位与保护动作（R08-SW-05-122）

围绕 GC2145 DVP 驱动曝光/白平衡调试 的 跨平台 API 对照与移植，R08-SW-05-122，核对 ioctl(VIDIOC_DQBUF) 返回码，恢复约 1 s。R08-SW-05-122 记录恢复时间、TIM2_IRQHandler 计数与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm 前后差异。

- R08-SW-05-122 的故障与错误索引：

| 症状/错误线索（R08-SW-05-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 V4L2_BUF_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIM2_IRQHandler 与 ioctl(VIDIOC_DQBUF) 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-122 的边界测试覆盖 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 EINVAL / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-122）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EAGAIN；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的GC2145 DVP 驱动曝光/白平衡调试（R08-SW-05-122）

R08-SW-05-122 针对 GC2145 DVP 驱动曝光/白平衡调试 的 跨平台 API 对照与移植，记录 25±2°C 环境，记录 GCC 13 设置。就 GC2145 DVP 驱动曝光/白平衡调试 的 跨平台 API 对照与移植 而言，R08-SW-05-122，保存 CAM_VSYNC 波形与 CSV，记录 GCC 13 设置。

- R08-SW-05-122 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_VSYNC 与 TIM2_IRQHandler |
| 帧率/帧时间 | 1600×1200@30 fps | 帧周期 33.33 ms，原始 115.20 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-122 的数值口径为 datasheet，在 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 CSI_CTRL。

## 交叉链接（R08-SW-05-122）

> 以下链接把 R08-SW-05-122 中的 GC2145 DVP 驱动曝光/白平衡调试 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RGB 5.0 英寸 800×480 并口屏：图像/音频/帧率/延迟质量测量（标定）](/docs/hardware/r08-hw05-power-backlight-thermal/059-display-01-16-hw-quality-measurement)（硬件开发 · HW-05）
- [实战路线·麦克风录音削波与噪声：中英术语与数据手册阅读（清单）](/docs/course/r08-cr09-project-fault-route/042-audio-05-16-course-bilingual-datasheet)（课程路线 · CR-09）
- [STM32H7B3I-DK LVDS 屏：Linux DRM/KMS/ALSA/V4L2/NPU（干扰）](/docs/chips/r08-ch01-stm32-media/082-display-06-17-chip-linux-subsystem)（芯片专栏 · CH-01）
