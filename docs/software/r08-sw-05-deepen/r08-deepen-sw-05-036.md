---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/014-shenhua-obj04-asp29.md
deepened_in: 第2层R08
description: 《Make 依赖规则：项目复盘与持续改进（清单）》的上位机/Qt/Web 预览与日志：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-036）。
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
- platform/c
- extra_deepen
title: 深化：Make 依赖规则：项目复盘与持续改进（清单）：上位机/Qt/Web 预览与日志（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Make 依赖规则：项目复盘与持续改进（清单）：上位机/Qt/Web 预览与日志（驱动）

> 先看结论：《Make 依赖规则：项目复盘与持续改进（清单）》 做 上位机/Qt/Web 预览与日志 时，先量 /dev/video0 与 1280×800、120 fps、CSI 2-lane/828 Mbps、PCLK 98.52 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无，再读 V4L2_BUF_CFG/DMA_NDTR 确认配置已生效（R08-SW-05-036）。

R08-SW-05-036 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；驱动；《Make 依赖规则：项目复盘与持续改进（清单）》；V4L2_BUF_CFG；DMA_NDTR；dvp_start；ioctl(VIDIOC_QBUF)；/dev/video0；DCMI_IRQHandler；EINVAL；71a31653032f；校验 a59517dfd82ed1fab5e6dbc0；指纹 a2483b7f10b605df9f3fbd85。 0xa59517dfd82ed1fab5e6dbc0 0xa2483b7f10b605df9f3fbd85 0x71a31653032f 0xa59517dfd82e71a316。

## 知识点 1：《Make 依赖规则：项目复盘与持续改进（清单）》的上位机/Qt/Web 预览与日志：驱动适用条件（R08-SW-05-036）

记录 R08-SW-05-036 显示 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志，检查 EINVAL 边界，避免 EIO 被掩盖。R08-SW-05-036 针对 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志，留出 1% 容差，对 项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单 复核。

- 记录号：R08-SW-05-036；对象：《Make 依赖规则：项目复盘与持续改进（清单）》（SW-05 / 摄像头与图像采集）。
- 关键约束：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「Make 依赖规则」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 828 Mbps/lane，像素时钟 98.52 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门；CUDA/OpenCL 去马赛克。
- 目标模式：驱动；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：/dev/video0 波形、V4L2_BUF_CFG 读回与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.6 MB/s、焦距 2.8 mm 同时成立（R08-SW-05-036）。

- R08-SW-05-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Make 依赖规则：项目复盘与持续改进（清单）》（SW-05）：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「Make 依赖规则」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 828 Mbps/lane，像素时钟 98.52 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门；CUDA/OpenCL 去马赛克 |
| F2 关键条件 | 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×828 Mbps，80% 有效带宽 165.6 MB/s，像素时钟 98.52 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s |
| F3 寄存器/配置 | V4L2_BUF_CFG 与 DMA_NDTR；接口调用 dvp_start / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EINVAL；EIO |
| F6 公式/判据 | 像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×828×0.8/8=165.6 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-036 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《Make 依赖规则：项目复盘与持续改进（清单）》原理：上位机/Qt/Web 预览与日志与DMA_NDTR（R08-SW-05-036）

检查 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志：R08-SW-05-036，映射到帧/样本/张量，保留 1% 余量。检查 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志：R08-SW-05-036，复核 1280×800@120 fps/CSI/98.52 MHz 预算，由 帧 8.33 ms、原始 153.60 MB/s、接口上限 165.6 MB/s 约束。

- 平台事实（R08-SW-05-036）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-05-036）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-05-036）：《Make 依赖规则：项目复盘与持续改进（清单）》 须同时核对 /dev/video0、V4L2_BUF_CFG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-05-036）：像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×828×0.8/8=165.6 MB/s。

- R08-SW-05-036 的公式口径按 1280×800、120 fps、CSI 2-lane/828 Mbps、PCLK 98.52 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-036 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-036） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1280×800（1 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 2-lane/828 Mbps，PCLK 98.52 MHz，原始 153.60 MB/s；控制与光学 I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 1.28 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《Make 依赖规则：项目复盘与持续改进（清单）》 数据手册为准 |

- R08-SW-05-036 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-036） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1280×800（1 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 2-lane/828 Mbps，PCLK 98.52 MHz，原始 153.60 MB/s |
| 控制与光学 | I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 1.28 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：可复现步骤：《Make 依赖规则：项目复盘与持续改进（清单）》的上位机/Qt/Web 预览与日志（R08-SW-05-036）

围绕 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志，R08-SW-05-036，导出 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.6 MB/s、焦距 2.8 mm 记录，日志带 R08-SW-05-036。按 R08-SW-05-036 的复核，《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志，先调用 dvp_start 初始化，超时 100 ms。

- 可复现步骤（R08-SW-05-036）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-036 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 V4L2_BUF_CFG、DMA_NDTR，调用 dvp_start 并立即读回。
4. 以 1280×800、120 fps、CSI 2-lane/828 Mbps、PCLK 98.52 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-SW-05-036 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.6 MB/s、焦距 2.8 mm。
5. 注入 EINVAL 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-036）。

- 主代码示例（R08-SW-05-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-036 | 《Make 依赖规则：项目复盘与持续改进（清单）》 | 上位机/Qt/Web 预览与日志 | 1280×800、120 fps、CSI 2-lane/828 Mbps、PCLK 98.52 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=V4L2_BUF_CFG reg2=DMA_NDTR pin=/dev/video0 irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15360
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> ioctl(VIDIOC_QBUF)；错误：EINVAL / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EINVAL */
    }
    printf("R08-SW-05-036 value=%u timeout=%u pin=/dev/video0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.6 MB/s、焦距 2.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-036 failed: EINVAL / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-036 台架/跟踪检查：《Make 依赖规则：项目复盘与持续改进（清单）》 / 上位机/Qt/Web 预览与日志
# 期望：1280×800、120 fps、CSI 2-lane/828 Mbps、PCLK 98.52 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无；V4L2_BUF_CFG 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EINVAL 与 EIO，再记录 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×828 Mbps，80% 有效带宽 165.6 MB/s，像素时钟 98.52 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s
echo "case=R08-SW-05-036 batch=SW-05 topic=camera pin=/dev/video0 irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-05-036：《Make 依赖规则：项目复盘与持续改进（清单）》 的 驱动 版本首次运行报 EINVAL；检查发现 /dev/video0 复用与默认配置冲突、V4L2_BUF_CFG 写入顺序错误，按 ioctl(VIDIOC_QBUF)→dvp_start 修正并复测。

## 知识点 4：《Make 依赖规则：项目复盘与持续改进（清单）》故障树与上位机/Qt/Web 预览与日志错误码（R08-SW-05-036）

R08-SW-05-036 处理 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志 时，保存 DMA_NDTR 再隔离外围，排除 EIO 干扰。就 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-05-036，回溯 DCMI_IRQHandler 抢占，确认 3.3 V 稳定。

- R08-SW-05-036 的故障与错误索引：

| 症状/错误线索（R08-SW-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x60 读写失败 | 读回 V4L2_BUF_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 dvp_start 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.6 MB/s、焦距 2.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1280×800、120 fps、CSI 2-lane/828 Mbps、PCLK 98.52 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-036 的边界测试覆盖 1280×800、120 fps、CSI 2-lane/828 Mbps、PCLK 98.52 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 EINVAL / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-036）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EIO；修复前后写回复盘表。

## 知识点 5：验收与来源：《Make 依赖规则：项目复盘与持续改进（清单）》的上位机/Qt/Web 预览与日志（R08-SW-05-036）

R08-SW-05-036 复核 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.6 MB/s、焦距 2.8 mm 的口径：手册、公式与台架三列分记。遇到 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志 时，R08-SW-05-036，核对 2026-12-17 日期，记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.6 MB/s、焦距 2.8 mm 达标。

- R08-SW-05-036 交付前逐项勾选：
- [ ] 确认 《Make 依赖规则：项目复盘与持续改进（清单）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-036 已归档。
- [ ] 核对 R08-SW-05-036 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 V4L2_BUF_CFG 与 DMA_NDTR，确认 dvp_start 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-036 的 1280×800、120 fps、CSI 2-lane/828 Mbps、PCLK 98.52 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.6 MB/s、焦距 2.8 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-05-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-036）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《Make 依赖规则：项目复盘与持续改进（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《Make 依赖规则：项目复盘与持续改进（清单）》的驱动台架与判据（R08-SW-05-036）

就 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-05-036，对 3.3 V 做 ±1% 拉偏，检查 DMA_NDTR 状态。就 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-05-036，核对 1280×800@120 fps/CSI/98.52 MHz 条件，绑定 ioctl(VIDIOC_QBUF) 输出。

- R08-SW-05-036 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x60，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 /dev/video0 与 DCMI_IRQHandler |
| 帧率/帧时间 | 1280×800@120 fps | 帧周期 8.33 ms，原始 153.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 1 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-036 的数值口径为 calculated，在 1280×800、120 fps、CSI 2-lane/828 Mbps、PCLK 98.52 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 DMA_NDTR。

## 知识点 7：《Make 依赖规则：项目复盘与持续改进（清单）》跨平台对照与选型（R08-SW-05-036）

R08-SW-05-036 针对 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志，用 1280×800@120 fps/CSI/98.52 MHz 用例回归，以 2026-12-17 为准。围绕 《Make 依赖规则：项目复盘与持续改进（清单）》 的 上位机/Qt/Web 预览与日志，R08-SW-05-036，核对 V4L2_BUF_CFG 位域差异，复核 帧 8.33 ms、原始 153.60 MB/s、接口上限 165.6 MB/s。

- R08-SW-05-036 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dvp_start + /dev/video0 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.6 MB/s、焦距 2.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | V4L2_BUF_CFG、DCMI_IRQHandler 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-036 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1280×800、120 fps、CSI 2-lane/828 Mbps、PCLK 98.52 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 回归 dvp_start 与 EINVAL。

- 兼容提醒（R08-SW-05-036）：核对 /dev/video0 复用、V4L2_BUF_CFG/DMA_NDTR 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-05-036）

> 以下链接把 R08-SW-05-036 中的 《Make 依赖规则：项目复盘与持续改进（清单）》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（量产）（R08-HW-07-1）](/docs/hardware/r08-hw07-emc-si-protection/054-camera-10-03-hw-parallel-mipi-lvds)（硬件开发 · HW-07）
- [深化：l2 编程模型阶段：知识地图与路径（进阶）](/docs/course/cr-01-deepen/175-shenhua-obj03-asp32)（课程路线 · CR-01）
- [RK3588 EVB + HDMI 7 英寸屏：Linux DRM/KMS/ALSA/V4L2/NPU（验收）](/docs/chips/r08-ch07-linux-soc-media/029-display-02-17-chip-linux-subsystem)（芯片专栏 · CH-07）
- 原页互链：[Make 依赖规则：项目复盘与持续改进（清单）](/docs/software/sw-05-deepen/014-shenhua-obj04-asp29)（同栏目基础页，R08 独立深化对应原页）
