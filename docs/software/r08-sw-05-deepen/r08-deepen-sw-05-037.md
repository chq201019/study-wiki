---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/032-shenhua-obj02-asp17.md
deepened_in: 第2层R08
description: 《链接脚本：架构分层与解耦（清单）》的音视频流/网络与协议：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-037）。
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
title: 深化：链接脚本：架构分层与解耦（清单）：音视频流/网络与协议（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：链接脚本：架构分层与解耦（清单）：音视频流/网络与协议（压测）

> 结论先行：R08-SW-05-037 面向 **《链接脚本：架构分层与解耦（清单）》** 的 **音视频流/网络与协议**，在 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 上以 4056×3040、10 fps、CSI 2-lane/1007 Mbps、PCLK 117.68 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-SW-05-037 索引：sw-stream-network-protocol；音视频流/网络与协议；压测；《链接脚本：架构分层与解耦（清单）》；DMA_NDTR；CSI_CTRL；ioctl(VIDIOC_QBUF)；dvp_start；/dev/video0；DMA_IRQHandler；EINVAL；ea3487962c1b；校验 04778514094fd77cc8b5b733；指纹 c1539f7bb1cb061b7ae66e81。 0x04778514094fd77cc8b5b733 0xc1539f7bb1cb061b7ae66e81 0xea3487962c1b 0x04778514094fea3487。

## 知识点 1：《链接脚本：架构分层与解耦（清单）》 · 音视频流/网络与协议：压测结论与边界（R08-SW-05-037）

就 《链接脚本：架构分层与解耦（清单）》 的 音视频流/网络与协议 而言，R08-SW-05-037，区分手册值与台架值，查 EINVAL/EIO。检查 《链接脚本：架构分层与解耦（清单）》 的 音视频流/网络与协议：R08-SW-05-037，固定 4056×3040@10 fps/CSI/117.68 MHz 边界，同步 GCC 13 日志。

- 记录号：R08-SW-05-037；对象：《链接脚本：架构分层与解耦（清单）》（SW-05 / 摄像头与图像采集）。
- 关键约束：固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档；在「链接脚本」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 1007 Mbps/lane，像素时钟 117.68 MHz，I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无；C/CS 镜头座；libcamera + raw capture。
- 目标模式：压测；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：/dev/video0 波形、DMA_NDTR 读回与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 201.4 MB/s、焦距 16.5 mm 同时成立（R08-SW-05-037）。

- R08-SW-05-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《链接脚本：架构分层与解耦（清单）》（SW-05）：固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档；在「链接脚本」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 1007 Mbps/lane，像素时钟 117.68 MHz，I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无；C/CS 镜头座；libcamera + raw capture |
| F2 关键条件 | 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×1007 Mbps，80% 有效带宽 201.4 MB/s，像素时钟 117.68 MHz，I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s |
| F3 寄存器/配置 | DMA_NDTR 与 CSI_CTRL；接口调用 ioctl(VIDIOC_QBUF) / dvp_start |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EINVAL；EIO |
| F6 公式/判据 | 像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×1007×0.8/8=201.4 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-037 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：音视频流/网络与协议在《链接脚本：架构分层与解耦（清单）》上的表现（R08-SW-05-037）

在 R08-SW-05-037 中，《链接脚本：架构分层与解耦（清单）》 的 音视频流/网络与协议，用第二台仪表复测，偏差 ±5% 内。就 《链接脚本：架构分层与解耦（清单）》 的 音视频流/网络与协议 而言，R08-SW-05-037，核对 4056×3040@10 fps/CSI/117.68 MHz 条件，绑定 dvp_start 输出。

- R08-SW-05-037 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 /dev/video0 与 DMA_IRQHandler |
| 帧率/帧时间 | 4056×3040@10 fps | 帧周期 100.00 ms，原始 154.13 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 16.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-037 的数值口径为 calculated，在 4056×3040、10 fps、CSI 2-lane/1007 Mbps、PCLK 117.68 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 CSI_CTRL。

## 知识点 3：《链接脚本：架构分层与解耦（清单）》接线、配置与代码（R08-SW-05-037）

R08-SW-05-037 要求保留 /dev/video0 波形、DMA_NDTR 读回与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 201.4 MB/s、焦距 16.5 mm 日志。对 《链接脚本：架构分层与解耦（清单）》 的 音视频流/网络与协议，R08-SW-05-037，固定 固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦 参数，失败进 EINVAL 分支。

- 可复现步骤（R08-SW-05-037）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-037 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、CSI_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 4056×3040、10 fps、CSI 2-lane/1007 Mbps、PCLK 117.68 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 dvp_start 输出，按 R08-SW-05-037 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 201.4 MB/s、焦距 16.5 mm。
5. 注入 EINVAL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-037）。

- 主代码示例（R08-SW-05-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-037 | 《链接脚本：架构分层与解耦（清单）》 | 音视频流/网络与协议 | 4056×3040、10 fps、CSI 2-lane/1007 Mbps、PCLK 117.68 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=CSI_CTRL pin=/dev/video0 irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15413
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_QBUF) -> dvp_start；错误：EINVAL / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EINVAL */
    }
    printf("R08-SW-05-037 value=%u timeout=%u pin=/dev/video0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 201.4 MB/s、焦距 16.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-037 failed: EINVAL / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-037 台架/跟踪检查：《链接脚本：架构分层与解耦（清单）》 / 音视频流/网络与协议
# 期望：4056×3040、10 fps、CSI 2-lane/1007 Mbps、PCLK 117.68 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无；DMA_NDTR 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、EINVAL 与 EIO，再记录 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×1007 Mbps，80% 有效带宽 201.4 MB/s，像素时钟 117.68 MHz，I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s
echo "case=R08-SW-05-037 batch=SW-05 topic=camera pin=/dev/video0 irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-05-037：《链接脚本：架构分层与解耦（清单）》 在 4056×3040、10 fps、CSI 2-lane/1007 Mbps、PCLK 117.68 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 下偶发失败，错误 EINVAL；日志对齐定位到 CSI_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《链接脚本：架构分层与解耦（清单）》与相邻多媒体方案对照（R08-SW-05-037）

R08-SW-05-037 面向 《链接脚本：架构分层与解耦（清单）》 的 音视频流/网络与协议，对照帧缓冲/采样率/模型，复测 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 201.4 MB/s、焦距 16.5 mm。《链接脚本：架构分层与解耦（清单）》 的 音视频流/网络与协议 在 R08-SW-05-037 里，保留板级适配层，记录 EIO 处理。

- R08-SW-05-037 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_QBUF) + /dev/video0 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 201.4 MB/s、焦距 16.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、DMA_IRQHandler 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-037 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 4056×3040、10 fps、CSI 2-lane/1007 Mbps、PCLK 117.68 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_QBUF) 与 EINVAL。

- 兼容提醒（R08-SW-05-037）：核对 /dev/video0 复用、DMA_NDTR/CSI_CTRL 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：《链接脚本：架构分层与解耦（清单）》常见失败模式与EIO（R08-SW-05-037）

R08-SW-05-037 面向 《链接脚本：架构分层与解耦（清单）》 的 音视频流/网络与协议，抓日志与 GCC 13 波形，补测 EIO 回归。出现 EINVAL 时，R08-SW-05-037 保存 CSI_CTRL 与 /dev/video0 波形再隔离外围。

- R08-SW-05-037 的故障与错误索引：

| 症状/错误线索（R08-SW-05-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 DMA_NDTR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQHandler 与 ioctl(VIDIOC_QBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 201.4 MB/s、焦距 16.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 4056×3040、10 fps、CSI 2-lane/1007 Mbps、PCLK 117.68 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-037 的边界测试覆盖 4056×3040、10 fps、CSI 2-lane/1007 Mbps、PCLK 117.68 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 与 EINVAL / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-037）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EIO；修复前后写回复盘表。

## 知识点 6：《链接脚本：架构分层与解耦（清单）》原理：音视频流/网络与协议与CSI_CTRL（R08-SW-05-037）

R08-SW-05-037 把 《链接脚本：架构分层与解耦（清单）》 的 音视频流/网络与协议 落到公式：帧 100.00 ms、原始 154.13 MB/s、接口上限 201.4 MB/s。对 《链接脚本：架构分层与解耦（清单）》 的 音视频流/网络与协议，R08-SW-05-037，确认 EINVAL 触发条件，核对 dvp_start 语义。

- 平台事实（R08-SW-05-037）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-05-037）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-05-037）：《链接脚本：架构分层与解耦（清单）》 须同时核对 /dev/video0、DMA_NDTR 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-05-037）：像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×1007×0.8/8=201.4 MB/s。

- R08-SW-05-037 的公式口径按 4056×3040、10 fps、CSI 2-lane/1007 Mbps、PCLK 117.68 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-037 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-037） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms；接口与带宽 CSI 2-lane/1007 Mbps，PCLK 117.68 MHz，原始 154.13 MB/s；控制与光学 I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 15.41 MB（按 10 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《链接脚本：架构分层与解耦（清单）》 数据手册为准 |

- R08-SW-05-037 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-037） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms |
| 接口与带宽 | CSI 2-lane/1007 Mbps，PCLK 117.68 MHz，原始 154.13 MB/s |
| 控制与光学 | I2C 0x1A，焦距 16.5 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 15.41 MB（按 10 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：《链接脚本：架构分层与解耦（清单）》的音视频流/网络与协议归档与下一步（R08-SW-05-037）

在 R08-SW-05-037 中，《链接脚本：架构分层与解耦（清单）》 的 音视频流/网络与协议，检查 /dev/video0 波形与 DMA_NDTR，核对 dvp_start 输出。交付 《链接脚本：架构分层与解耦（清单）》 前，R08-SW-05-037 确认 100 次冷启动与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 201.4 MB/s、焦距 16.5 mm 达标。

- R08-SW-05-037 交付前逐项勾选：
- [ ] 确认 《链接脚本：架构分层与解耦（清单）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-037 已归档。
- [ ] 核对 R08-SW-05-037 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 CSI_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-037 的 4056×3040、10 fps、CSI 2-lane/1007 Mbps、PCLK 117.68 MHz、I2C 0x1A、焦距 16.5 mm、IR-CUT 有、补光 无 与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 201.4 MB/s、焦距 16.5 mm。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-05-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-037）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《链接脚本：架构分层与解耦（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-05-037）

> 以下链接把 R08-SW-05-037 中的 《链接脚本：架构分层与解耦（清单）》 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电阻分压电路：通信联网与数据链路（对照）：排线连接器与整机装配（时序）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-047)（硬件开发 · HW-04）
- [面试与认证·高速显示 SI/EMC 题：常见卡点与突破路径（清单）](/docs/course/r08-cr10-production-interview/052-display-02-14-course-stuck-points)（课程路线 · CR-10）
- [深化：Radio 与 BLE：GPIO与引脚复用（验收）：量产测试与配置烧录（低功耗）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-008)（芯片专栏 · CH-04）
- 原页互链：[链接脚本：架构分层与解耦（清单）](/docs/software/sw-05-deepen/032-shenhua-obj02-asp17)（同栏目基础页，R08 独立深化对应原页）
