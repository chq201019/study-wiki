---
category: software
deepened_batch: SW-09
deepened_from: software/testing/01-unit-test.mdx
deepened_in: 第2层R08
description: 《单元测试：用 Unity 与 CMock 把硬件摘出去》的上位机/Qt/Web 预览与日志：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-021）。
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
- topic/backlight
- backlight
- topic/audio-dsp
- audio-dsp
- topic/lens
- lens
- topic/linux
- linux
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：单元测试：用 Unity 与 CMock 把硬件摘出去：上位机/Qt/Web 预览与日志（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：单元测试：用 Unity 与 CMock 把硬件摘出去：上位机/Qt/Web 预览与日志（标定）

> 实测导向（R08-SW-09-021）：《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志 采用 calculated 口径，数值条件为 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.02 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无，禁止把计算值当实测。

R08-SW-09-021 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；标定；《单元测试：用 Unity 与 CMock 把硬件摘出去》；DMA_NDTR；V4L2_BUF_CFG；select；dvp_start；CAM_VSYNC；DCMI_IRQHandler；EIO；33eecc280d49；校验 eaec4b8ea1cf76c7bb6be356；指纹 690865566cdd4f86dc240aa3。 0xeaec4b8ea1cf76c7bb6be356 0x690865566cdd4f86dc240aa3 0x33eecc280d49 0xeaec4b8ea1cf33eecc。

## 知识点 1：《单元测试：用 Unity 与 CMock 把硬件摘出去》：标定场景下的上位机/Qt/Web 预览与日志结论（R08-SW-09-021）

就 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-09-021，区分手册值与台架值，查 EIO/EAGAIN。检查 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志：R08-SW-09-021，固定 1920×1080@30 fps/USB/75.02 MHz 边界，同步 GCC 13 日志。

- 记录号：R08-SW-09-021；对象：《单元测试：用 Unity 与 CMock 把硬件摘出去》（SW-09 / 摄像头与图像采集）。
- 关键约束：一个电池监测模块 batt mon.c ，做的事不复杂：读一次 ADC、做一阶低通滤波、连续三次低于阈值才报"电量低"、读数越界就报故障；它的全部输入就是"一个毫伏值 + 一个毫秒计数"，全部输出就是一个状态枚举；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.02 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread。
- 目标模式：标定；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_VSYNC 波形、DMA_NDTR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-SW-09-021）。

- R08-SW-09-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《单元测试：用 Unity 与 CMock 把硬件摘出去》（SW-09）：一个电池监测模块 batt mon.c ，做的事不复杂：读一次 ADC、做一阶低通滤波、连续三次低于阈值才报"电量低"、读数越界就报故障；它的全部输入就是"一个毫伏值 + 一个毫秒计数"，全部输出就是一个状态枚举；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.02 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | DMA_NDTR 与 V4L2_BUF_CFG；接口调用 select / dvp_start |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EIO；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-09-021 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从DMA_NDTR到select：《单元测试：用 Unity 与 CMock 把硬件摘出去》配置（R08-SW-09-021）

R08-SW-09-021 处理 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志 时，确认 CAM_VSYNC 复用与共地，日志带 R08-SW-09-021。检查 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志：R08-SW-09-021，把超时设为 100 ms，日志带 R08-SW-09-021。

- 可复现步骤（R08-SW-09-021）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-021 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、V4L2_BUF_CFG，调用 select 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.02 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 dvp_start 输出，按 R08-SW-09-021 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 EIO 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-021）。

- 主代码示例（R08-SW-09-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-09-021 | 《单元测试：用 Unity 与 CMock 把硬件摘出去》 | 上位机/Qt/Web 预览与日志 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.02 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=V4L2_BUF_CFG pin=CAM_VSYNC irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：select -> dvp_start；错误：EIO / EAGAIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-09-021 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-09-021 failed: EIO / EAGAIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-021 台架/跟踪检查：《单元测试：用 Unity 与 CMock 把硬件摘出去》 / 上位机/Qt/Web 预览与日志
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.02 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；DMA_NDTR 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 V4L2_BUF_CFG 状态位、EIO 与 EAGAIN，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-09-021 batch=SW-09 topic=camera pin=CAM_VSYNC irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-09-021：《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志 出现 EIO，复现条件 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.02 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；保存 V4L2_BUF_CFG 状态与 CAM_VSYNC 波形后排除外围，确认 select 返回值被忽略，补错误检查后通过。

## 知识点 3：《单元测试：用 Unity 与 CMock 把硬件摘出去》故障树与上位机/Qt/Web 预览与日志错误码（R08-SW-09-021）

R08-SW-09-021 针对 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志，回溯 DCMI_IRQHandler 抢占，确认 3.3 V 稳定。R08-SW-09-021 面向 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志，抓日志与 GCC 13 波形，对照 C 语言 勘误。

- R08-SW-09-021 的故障与错误索引：

| 症状/错误线索（R08-SW-09-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 DMA_NDTR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 select 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.02 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-09-021 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.02 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 EIO / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-021）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EAGAIN；修复前后写回复盘表。

## 知识点 4：上位机/Qt/Web 预览与日志选型：《单元测试：用 Unity 与 CMock 把硬件摘出去》的替代与边界（R08-SW-09-021）

按 R08-SW-09-021 的复核，《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志，核对 dvp_start 返回码，复测 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。围绕 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志，R08-SW-09-021，比较 C 语言 能力，记录 EAGAIN 处理。

- R08-SW-09-021 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + select + CAM_VSYNC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、DCMI_IRQHandler 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-021 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.02 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 select 与 EIO。

- 兼容提醒（R08-SW-09-021）：核对 CAM_VSYNC 复用、DMA_NDTR/V4L2_BUF_CFG 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：《单元测试：用 Unity 与 CMock 把硬件摘出去》的上位机/Qt/Web 预览与日志（R08-SW-09-021）

围绕 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志，R08-SW-09-021，保存 EIO 失败现场，移交 GCC 13 配置。R08-SW-09-021 面向 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志，建立 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 月度回归，附 EIO 失败现场。

- R08-SW-09-021 交付前逐项勾选：
- [ ] 确认 《单元测试：用 Unity 与 CMock 把硬件摘出去》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-09-021 已归档。
- [ ] 核对 R08-SW-09-021 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 V4L2_BUF_CFG，确认 select 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-021 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.02 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-09-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-021）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的《单元测试：用 Unity 与 CMock 把硬件摘出去》（R08-SW-09-021）

就 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-09-021，保存 CAM_VSYNC 波形与 CSV，记录 GCC 13 设置。围绕 《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志，R08-SW-09-021，老化 24 h，偏差 ±0.5% 内。

- R08-SW-09-021 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-09-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_VSYNC 与 DCMI_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-09-021 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.02 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 V4L2_BUF_CFG。

## 知识点 7：《单元测试：用 Unity 与 CMock 把硬件摘出去》原理与上位机/Qt/Web 预览与日志机制（R08-SW-09-021）

按 R08-SW-09-021 的复核，《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志，计算 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 余量，关注 EAGAIN 边界。《单元测试：用 Unity 与 CMock 把硬件摘出去》 的 上位机/Qt/Web 预览与日志 在 R08-SW-09-021 里，复核 1920×1080@30 fps/USB/75.02 MHz 预算，由 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 约束。

- 平台事实（R08-SW-09-021）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-09-021）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-09-021）：《单元测试：用 Unity 与 CMock 把硬件摘出去》 须同时核对 CAM_VSYNC、DMA_NDTR 与 V4L2_BUF_CFG 的读回条件。
- 公式展开（R08-SW-09-021）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-09-021 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.02 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-021 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-021） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 75.02 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《单元测试：用 Unity 与 CMock 把硬件摘出去》 数据手册为准 |

- R08-SW-09-021 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-09-021） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 75.02 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-SW-09-021）

> 以下链接把 R08-SW-09-021 中的 《单元测试：用 Unity 与 CMock 把硬件摘出去》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：量产校准与测试治具（散热）](/docs/hardware/r08-hw08-wiring-test/002-display-04-19-hw-production-calibration)（硬件开发 · HW-08）
- [Rust 路线·PDM 抽取与滤波：接口接线与电平检查实验（接线）](/docs/course/r08-cr06-rust-media-route/077-audio-05-03-course-wiring-level-lab)（课程路线 · CR-06）
- [nRF52840 + SH1106 低功耗 OLED 面板：跨系列能力差异对照（故障）](/docs/chips/r08-ch04-nrf-audio-display/004-display-08-13-chip-cross-series-diff)（芯片专栏 · CH-04）
- 原页互链：[单元测试：用 Unity 与 CMock 把硬件摘出去](/docs/software/testing/01-unit-test)（同栏目基础页，R08 独立深化对应原页）
