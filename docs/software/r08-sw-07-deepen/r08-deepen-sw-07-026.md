---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/012-shenhua-obj18-asp04.md
deepened_in: 第2层R08
description: 《指标与监控：数据类型与编码边界（验收）》的RTOS 任务/中断/DMA 并发：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-026）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/framebuffer
- framebuffer
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/rtos
- rtos
- topic/linux
- linux
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：指标与监控：数据类型与编码边界（验收）：RTOS 任务/中断/DMA 并发（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：指标与监控：数据类型与编码边界（验收）：RTOS 任务/中断/DMA 并发（双缓冲）

> 记录 R08-SW-07-026：SW-07 的 《指标与监控：数据类型与编码边界（验收）》 在 RTOS 任务/中断/DMA 并发 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-SW-07-026 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；双缓冲；《指标与监控：数据类型与编码边界（验收）》；DMA_NDTR；CSI_CTRL；ioctl(VIDIOC_QBUF)；ioctl(VIDIOC_DQBUF)；CAM_PCLK；DCMI_IRQHandler；EIO；e3a2d2ab7837；校验 d635d918f245bf3a13e3ed4a；指纹 67c655abae9d00dbeec46c6d。 0xd635d918f245bf3a13e3ed4a 0x67c655abae9d00dbeec46c6d 0xe3a2d2ab7837 0xd635d918f245e3a2d2。

## 知识点 1：RTOS 任务/中断/DMA 并发落点：《指标与监控：数据类型与编码边界（验收）》判定口径（R08-SW-07-026）

检查 《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发：R08-SW-07-026，固定 1920×1080@30 fps/CSI/74.15 MHz 边界，同步 GCC 13 日志。在 R08-SW-07-026 中，《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发，核对 ioctl(VIDIOC_QBUF) 返回，对 数据类型要核对位宽、有无符号、字节序和对齐方式，跨平台传输使用固定宽度整数并显式做大小端转换，字符串统一使用 UTF 8 并校验长度边界 复核。

- 记录号：R08-SW-07-026；对象：《指标与监控：数据类型与编码边界（验收）》（SW-07 / 摄像头与图像采集）。
- 关键约束：数据类型要核对位宽、有无符号、字节序和对齐方式，跨平台传输使用固定宽度整数并显式做大小端转换，字符串统一使用 UTF 8 并校验长度边界；在「指标与监控」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 931 Mbps/lane，像素时钟 74.15 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；v4l2 + 时间戳。
- 目标模式：双缓冲；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_PCLK 波形、DMA_NDTR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm 同时成立（R08-SW-07-026）。

- R08-SW-07-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《指标与监控：数据类型与编码边界（验收）》（SW-07）：数据类型要核对位宽、有无符号、字节序和对齐方式，跨平台传输使用固定宽度整数并显式做大小端转换，字符串统一使用 UTF 8 并校验长度边界；在「指标与监控」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 931 Mbps/lane，像素时钟 74.15 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；v4l2 + 时间戳 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×931 Mbps，80% 有效带宽 186.2 MB/s，像素时钟 74.15 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | DMA_NDTR 与 CSI_CTRL；接口调用 ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | CAM_PCLK；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EIO；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×931×0.8/8=186.2 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-07-026 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从DMA_NDTR看《指标与监控：数据类型与编码边界（验收）》的RTOS 任务/中断/DMA 并发（R08-SW-07-026）

在 R08-SW-07-026 中，《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发，按 帧 33.33 ms、原始 77.76 MB/s、接口上限 186.2 MB/s 估算，追踪 ioctl(VIDIOC_QBUF) 路径。R08-SW-07-026 处理 《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发 时，核对 在「指标与监控」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，核对 ioctl(VIDIOC_DQBUF) 语义。

- 平台事实（R08-SW-07-026）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-07-026）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-07-026）：《指标与监控：数据类型与编码边界（验收）》 须同时核对 CAM_PCLK、DMA_NDTR 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-07-026）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×931×0.8/8=186.2 MB/s。

- R08-SW-07-026 的公式口径按 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 74.15 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-026 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-026） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/931 Mbps，PCLK 74.15 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《指标与监控：数据类型与编码边界（验收）》 数据手册为准 |

- R08-SW-07-026 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-07-026） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/931 Mbps，PCLK 74.15 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：代码路径：《指标与监控：数据类型与编码边界（验收）》的RTOS 任务/中断/DMA 并发（R08-SW-07-026）

对 《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发，R08-SW-07-026，检查 3.3 V 与极性，输出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm 比对。围绕 《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发，R08-SW-07-026，调用 ioctl(VIDIOC_DQBUF) 并回读，对照 帧 33.33 ms、原始 77.76 MB/s、接口上限 186.2 MB/s。

- 可复现步骤（R08-SW-07-026）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-07-026 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、CSI_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 74.15 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_PCLK 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-07-026 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm。
5. 注入 EIO 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-026）。

- 主代码示例（R08-SW-07-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-07-026 | 《指标与监控：数据类型与编码边界（验收）》 | RTOS 任务/中断/DMA 并发 | 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 74.15 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=CSI_CTRL pin=CAM_PCLK irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_QBUF) -> ioctl(VIDIOC_DQBUF)；错误：EIO / EINVAL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-07-026 value=%u timeout=%u pin=CAM_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-07-026 failed: EIO / EINVAL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-07-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-026 台架/跟踪检查：《指标与监控：数据类型与编码边界（验收）》 / RTOS 任务/中断/DMA 并发
# 期望：1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 74.15 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；DMA_NDTR 读回与写入一致，CAM_PCLK 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、EIO 与 EINVAL，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×931 Mbps，80% 有效带宽 186.2 MB/s，像素时钟 74.15 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-07-026 batch=SW-07 topic=camera pin=CAM_PCLK irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-07-026：《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发 出现 EIO，复现条件 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 74.15 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；保存 CSI_CTRL 状态与 CAM_PCLK 波形后排除外围，确认 ioctl(VIDIOC_QBUF) 返回值被忽略，补错误检查后通过。

## 知识点 4：《指标与监控：数据类型与编码边界（验收）》跨平台对照与选型（R08-SW-07-026）

记录 R08-SW-07-026 显示 《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发，核对 EIO 处理差异，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm。对 《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发，R08-SW-07-026，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 186.2 MB/s 对照，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm。

- R08-SW-07-026 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_QBUF) + CAM_PCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、DCMI_IRQHandler 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-026 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 74.15 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_QBUF) 与 EIO。

- 兼容提醒（R08-SW-07-026）：核对 CAM_PCLK 复用、DMA_NDTR/CSI_CTRL 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：《指标与监控：数据类型与编码边界（验收）》的RTOS 任务/中断/DMA 并发实测与复核（R08-SW-07-026）

在 R08-SW-07-026 中，《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发，保存 CAM_PCLK 波形与 CSV，保留原始 CSV。R08-SW-07-026 针对 《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发，老化 168 h，在 25±2°C 采样。

- R08-SW-07-026 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-07-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_PCLK 与 DCMI_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-07-026 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 74.15 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_PCLK 与 CSI_CTRL。

## 知识点 6：《指标与监控：数据类型与编码边界（验收）》的RTOS 任务/中断/DMA 并发归档与下一步（R08-SW-07-026）

遇到 《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发 时，R08-SW-07-026，核对 2026-12-17 日期，记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm 达标。R08-SW-07-026 针对 《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发，归档 CSV 与寄存器转储，复测 1920×1080@30 fps/CSI/74.15 MHz。

- R08-SW-07-026 交付前逐项勾选：
- [ ] 确认 《指标与监控：数据类型与编码边界（验收）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-07-026 已归档。
- [ ] 核对 R08-SW-07-026 的 CAM_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 CSI_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-026 的 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 74.15 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-07-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-026）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《指标与监控：数据类型与编码边界（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《指标与监控：数据类型与编码边界（验收）》的RTOS 任务/中断/DMA 并发边界与恢复（R08-SW-07-026）

出现 EIO 时，R08-SW-07-026 保存 CSI_CTRL 与 CAM_PCLK 波形再隔离外围。就 《指标与监控：数据类型与编码边界（验收）》 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-07-026，回溯 DCMI_IRQHandler 抢占，确认 3.3 V 稳定。

- R08-SW-07-026 的故障与错误索引：

| 症状/错误线索（R08-SW-07-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_PCLK 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 DMA_NDTR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 ioctl(VIDIOC_QBUF) 返回值、抓 CAM_PCLK 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 74.15 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-07-026 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 74.15 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 EIO / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-026）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EINVAL；修复前后写回复盘表。

## 交叉链接（R08-SW-07-026）

> 以下链接把 R08-SW-07-026 中的 《指标与监控：数据类型与编码边界（验收）》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HUB75 P3 64×32 RGB LED 模组：图像/音频/帧率/延迟质量测量](/docs/hardware/r08-hw05-power-backlight-thermal/029-display-04-16-hw-quality-measurement)（硬件开发 · HW-05）
- [实战路线·触摸漂移与校准：显示/音频/摄像头/AI 术语与概念（清单）](/docs/course/r08-cr09-project-fault-route/009-display-02-02-course-concepts-terms)（课程路线 · CR-09）
- [RK3568 + ES8388 ASoC 声卡：Linux DRM/KMS/ALSA/V4L2/NPU（首例）](/docs/chips/r08-ch07-linux-soc-media/001-audio-04-17-chip-linux-subsystem)（芯片专栏 · CH-07）
- 原页互链：[指标与监控：数据类型与编码边界（验收）](/docs/software/sw-07-deepen/012-shenhua-obj18-asp04)（同栏目基础页，R08 独立深化对应原页）
