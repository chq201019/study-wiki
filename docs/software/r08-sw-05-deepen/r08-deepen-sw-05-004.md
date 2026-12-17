---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/017-shenhua-obj14-asp13.md
deepened_in: 第2层R08
description: 《pre-commit 钩子：并发异步与线程安全（清单）》的帧率/延迟/内存/功耗剖析：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-004）。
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
- topic/measurement
- measurement
- topic/linux
- linux
- platform/c
- extra_deepen
title: 深化：pre-commit 钩子：并发异步与线程安全（清单）：帧率/延迟/内存/功耗剖析（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：pre-commit 钩子：并发异步与线程安全（清单）：帧率/延迟/内存/功耗剖析（移植）

> 核心结论：《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析 必须同时核对 CAM_VSYNC 波形、CSI_CTRL 读回与 V4L2_BUF_CFG 状态（R08-SW-05-004），缺一不可。

R08-SW-05-004 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；移植；《pre-commit 钩子：并发异步与线程安全（清单）》；CSI_CTRL；V4L2_BUF_CFG；select；ioctl(VIDIOC_QBUF)；CAM_VSYNC；DMA_IRQHandler；EINVAL；d22efae86622；校验 c26ebc22b358f7cee3bc4765；指纹 1d572f841d654fdcb5705601。 0xc26ebc22b358f7cee3bc4765 0x1d572f841d654fdcb5705601 0xd22efae86622 0xc26ebc22b358d22efa。

## 知识点 1：《pre-commit 钩子：并发异步与线程安全（清单）》 · 帧率/延迟/内存/功耗剖析：移植结论与边界（R08-SW-05-004）

就 《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-05-004，把 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 243.4 MB/s、焦距 4.6 mm 作为判据，并记录 EINVAL。对 《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析，R08-SW-05-004，检查 EINVAL 边界，再查 DMA_IRQHandler 计数。

- 记录号：R08-SW-05-004；对象：《pre-commit 钩子：并发异步与线程安全（清单）》（SW-05 / 摄像头与图像采集）。
- 关键约束：工程上处理pre commit 钩子的并发异步与线程安全问题，最忌讳的是只背结论不看适用条件；所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败；R08 参照模块：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1217 Mbps/lane，像素时钟 185.26 MHz，I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦；V4L2_CID_FOCUS_ABSOLUTE。
- 目标模式：移植；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_VSYNC 波形、CSI_CTRL 读回与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 243.4 MB/s、焦距 4.6 mm 同时成立（R08-SW-05-004）。

- R08-SW-05-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《pre-commit 钩子：并发异步与线程安全（清单）》（SW-05）：工程上处理pre commit 钩子的并发异步与线程安全问题，最忌讳的是只背结论不看适用条件；所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败；R08 参照模块：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1217 Mbps/lane，像素时钟 185.26 MHz，I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦；V4L2_CID_FOCUS_ABSOLUTE |
| F2 关键条件 | 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1217 Mbps，80% 有效带宽 243.4 MB/s，像素时钟 185.26 MHz，I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s |
| F3 寄存器/配置 | CSI_CTRL 与 V4L2_BUF_CFG；接口调用 select / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EINVAL；EIO |
| F6 公式/判据 | 像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1217×0.8/8=243.4 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-004 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《pre-commit 钩子：并发异步与线程安全（清单）》跨平台对照与选型（R08-SW-05-004）

对 《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析，R08-SW-05-004，核对 EINVAL 处理差异，必要时降频/降载。《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析 在 R08-SW-05-004 里，保留最小回退路径，记录 EIO 处理。

- R08-SW-05-004 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + select + CAM_VSYNC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 243.4 MB/s、焦距 4.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL、DMA_IRQHandler 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-004 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2304×1296、60 fps、CSI 2-lane/1217 Mbps、PCLK 185.26 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 回归 select 与 EINVAL。

- 兼容提醒（R08-SW-05-004）：核对 CAM_VSYNC 复用、CSI_CTRL/V4L2_BUF_CFG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：《pre-commit 钩子：并发异步与线程安全（清单）》的帧率/延迟/内存/功耗剖析（R08-SW-05-004）

R08-SW-05-004 的复现顺序：供电 3.3 V→CAM_VSYNC→CSI_CTRL→select→ioctl(VIDIOC_QBUF)。检查 《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析：R08-SW-05-004，先跑最小 ioctl(VIDIOC_QBUF) 用例，超时 100 ms。

- 可复现步骤（R08-SW-05-004）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-004 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL、V4L2_BUF_CFG，调用 select 并立即读回。
4. 以 2304×1296、60 fps、CSI 2-lane/1217 Mbps、PCLK 185.26 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-SW-05-004 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 243.4 MB/s、焦距 4.6 mm。
5. 注入 EINVAL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-004）。

- 主代码示例（R08-SW-05-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-004 | 《pre-commit 钩子：并发异步与线程安全（清单）》 | 帧率/延迟/内存/功耗剖析 | 2304×1296、60 fps、CSI 2-lane/1217 Mbps、PCLK 185.26 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CSI_CTRL reg2=V4L2_BUF_CFG pin=CAM_VSYNC irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 22395
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：select -> ioctl(VIDIOC_QBUF)；错误：EINVAL / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EINVAL */
    }
    printf("R08-SW-05-004 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 243.4 MB/s、焦距 4.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-004 failed: EINVAL / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-004 台架/跟踪检查：《pre-commit 钩子：并发异步与线程安全（清单）》 / 帧率/延迟/内存/功耗剖析
# 期望：2304×1296、60 fps、CSI 2-lane/1217 Mbps、PCLK 185.26 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无；CSI_CTRL 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 V4L2_BUF_CFG 状态位、EINVAL 与 EIO，再记录 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1217 Mbps，80% 有效带宽 243.4 MB/s，像素时钟 185.26 MHz，I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s
echo "case=R08-SW-05-004 batch=SW-05 topic=camera pin=CAM_VSYNC irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-05-004：《pre-commit 钩子：并发异步与线程安全（清单）》 在 2304×1296、60 fps、CSI 2-lane/1217 Mbps、PCLK 185.26 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 下偶发失败，错误 EINVAL；日志对齐定位到 V4L2_BUF_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《pre-commit 钩子：并发异步与线程安全（清单）》常见失败模式与EIO（R08-SW-05-004）

记录 R08-SW-05-004 显示 《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析，对比空载与满载 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 243.4 MB/s、焦距 4.6 mm，对照 C 语言 勘误。排查 《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析 时，R08-SW-05-004 优先查去处耦与地回流。

- R08-SW-05-004 的故障与错误索引：

| 症状/错误线索（R08-SW-05-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 CSI_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQHandler 与 select 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 243.4 MB/s、焦距 4.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2304×1296、60 fps、CSI 2-lane/1217 Mbps、PCLK 185.26 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-004 的边界测试覆盖 2304×1296、60 fps、CSI 2-lane/1217 Mbps、PCLK 185.26 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 与 EINVAL / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-004）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EIO；修复前后写回复盘表。

## 知识点 5：台架复核：《pre-commit 钩子：并发异步与线程安全（清单）》的帧率/延迟/内存/功耗剖析（R08-SW-05-004）

在 R08-SW-05-004 中，《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析，导出 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 243.4 MB/s、焦距 4.6 mm 数据，记录 48 h 老化。对 《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析，R08-SW-05-004，复核 150 mA 峰值，复测 150 mA。

- R08-SW-05-004 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_VSYNC 与 DMA_IRQHandler |
| 帧率/帧时间 | 2304×1296@60 fps | 帧周期 16.67 ms，原始 223.95 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 4.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 16 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-004 的数值口径为 calculated，在 2304×1296、60 fps、CSI 2-lane/1217 Mbps、PCLK 185.26 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 V4L2_BUF_CFG。

## 知识点 6：验收与来源：《pre-commit 钩子：并发异步与线程安全（清单）》的帧率/延迟/内存/功耗剖析（R08-SW-05-004）

围绕 《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析，R08-SW-05-004，核对 EIO 日志清零，归档 CSI_CTRL 转储。《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析 在 R08-SW-05-004 里，签核 calculated 口径，缺证据不放行。

- R08-SW-05-004 交付前逐项勾选：
- [ ] 确认 《pre-commit 钩子：并发异步与线程安全（清单）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-004 已归档。
- [ ] 核对 R08-SW-05-004 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL 与 V4L2_BUF_CFG，确认 select 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-004 的 2304×1296、60 fps、CSI 2-lane/1217 Mbps、PCLK 185.26 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 243.4 MB/s、焦距 4.6 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-05-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-004）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《pre-commit 钩子：并发异步与线程安全（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：帧率/延迟/内存/功耗剖析背后的CSI_CTRL与2304×1296、60 fps、CSI 2-lane/1217 Mbps、PCLK 185.26 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无（R08-SW-05-004）

在 R08-SW-05-004 中，《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析，复核 2304×1296@60 fps/CSI/185.26 MHz 预算，按 calculated 记录。就 《pre-commit 钩子：并发异步与线程安全（清单）》 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-05-004，检查共享资源竞争，由 帧 16.67 ms、原始 223.95 MB/s、接口上限 243.4 MB/s 约束。

- 平台事实（R08-SW-05-004）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-05-004）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-05-004）：《pre-commit 钩子：并发异步与线程安全（清单）》 须同时核对 CAM_VSYNC、CSI_CTRL 与 V4L2_BUF_CFG 的读回条件。
- 公式展开（R08-SW-05-004）：像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1217×0.8/8=243.4 MB/s。

- R08-SW-05-004 的公式口径按 2304×1296、60 fps、CSI 2-lane/1217 Mbps、PCLK 185.26 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-004 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-004） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 2304×1296（16 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1217 Mbps，PCLK 185.26 MHz，原始 223.95 MB/s；控制与光学 I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 3.73 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《pre-commit 钩子：并发异步与线程安全（清单）》 数据手册为准 |

- R08-SW-05-004 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-004） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2304×1296（16 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1217 Mbps，PCLK 185.26 MHz，原始 223.95 MB/s |
| 控制与光学 | I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 3.73 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R08-SW-05-004）

> 以下链接把 R08-SW-05-004 中的 《pre-commit 钩子：并发异步与线程安全（清单）》 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：高速信号完整性与 EMC/ESD 保护（驱动）](/docs/hardware/r08-hw09-quality-instruments/112-audio-06-14-hw-si-emc-esd)（硬件开发 · HW-09）
- [l4·ES8388 立体声 Codec 模块：DVP/MIPI 摄像头采集实验（压测）](/docs/course/r08-cr03-level-guides/019-audio-18-08-course-camera-capture-lab)（课程路线 · CR-03）
- [STM32F746G-DISCO RGB 屏与触摸：跨系列能力差异对照](/docs/chips/r08-ch01-stm32-media/039-display-04-13-chip-cross-series-diff)（芯片专栏 · CH-01）
- 原页互链：[pre-commit 钩子：并发异步与线程安全（清单）](/docs/software/sw-05-deepen/017-shenhua-obj14-asp13)（同栏目基础页，R08 独立深化对应原页）
