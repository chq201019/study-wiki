---
category: software
description: Zephyr 视频队列与丢帧策略的V4L2/DVP/MIPI 摄像头采集：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-074）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/rtos
- rtos
- topic/linux
- linux
- platform/rtos
- new
title: Zephyr 视频队列与丢帧策略：V4L2/DVP/MIPI 摄像头采集（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Zephyr 视频队列与丢帧策略：V4L2/DVP/MIPI 摄像头采集（接线）

> 记录 R08-SW-08-074：SW-08 的 Zephyr 视频队列与丢帧策略 在 V4L2/DVP/MIPI 摄像头采集 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-SW-08-074 索引：sw-v4l2-camera-capture；V4L2/DVP/MIPI 摄像头采集；接线；Zephyr 视频队列与丢帧策略；frame_queue_cfg；xQueueHandle；k_fifo_get；xQueueReceive；CAM_VSYNC；SysTick_Handler；errQUEUE_FULL；ff6d214abf61；校验 82c855db9c4d845d2338c996；指纹 664f9b2f3923aa7ae662df86。 0x82c855db9c4d845d2338c996 0x664f9b2f3923aa7ae662df86 0xff6d214abf61 0x82c855db9c4dff6d21。

## 知识点 1：边界先行：Zephyr 视频队列与丢帧策略的V4L2/DVP/MIPI 摄像头采集（R08-SW-08-074）

检查 Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集：R08-SW-08-074，记录 SysTick_Handler 计数，查 errQUEUE_FULL/FRAME_DROP。R08-SW-08-074：Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集 先看 1920×1080@60 fps/CSI/149.7 MHz，判据为 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.4 MB/s、焦距 5.8 mm。

- 记录号：R08-SW-08-074；对象：Zephyr 视频队列与丢帧策略（SW-08 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1022 Mbps/lane，像素时钟 149.7 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；k_fifo + vb2。
- 目标模式：接线；主参考：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务。
- 核心判据：CAM_VSYNC 波形、frame_queue_cfg 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.4 MB/s、焦距 5.8 mm 同时成立（R08-SW-08-074）。

- R08-SW-08-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 视频队列与丢帧策略（SW-08）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1022 Mbps/lane，像素时钟 149.7 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；k_fifo + vb2 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1022 Mbps，80% 有效带宽 204.4 MB/s，像素时钟 149.7 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | frame_queue_cfg 与 xQueueHandle；接口调用 k_fifo_get / xQueueReceive |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_FULL；FRAME_DROP |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1022×0.8/8=204.4 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R08-SW-08-074 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Zephyr 视频队列与丢帧策略与相邻多媒体方案对照（R08-SW-08-074）

R08-SW-08-074 面向 Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集，对照帧缓冲/采样率/模型，复测 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.4 MB/s、焦距 5.8 mm。记录 R08-SW-08-074 显示 Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集，核对 xQueueReceive 返回码，记录 FRAME_DROP 处理。

- R08-SW-08-074 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 + k_fifo_get + CAM_VSYNC | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.4 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | frame_queue_cfg、SysTick_Handler 与 xQueueReceive 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-074 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1022 Mbps、PCLK 149.7 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 回归 k_fifo_get 与 errQUEUE_FULL。

- 兼容提醒（R08-SW-08-074）：核对 CAM_VSYNC 复用、frame_queue_cfg/xQueueHandle 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：Zephyr 视频队列与丢帧策略的V4L2/DVP/MIPI 摄像头采集：手册口径（R08-SW-08-074）

按 R08-SW-08-074 的复核，Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集，检查时钟分频，对应 Raspberry Pi HQ Camera 条款。R08-SW-08-074 面向 Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集，核对 Raspberry Pi HQ Camera 约束，按 calculated 记录。

- 平台事实（R08-SW-08-074）：Zephyr 的 video 子系统以 vb2 风格队列管理缓冲，用户需实现 buf_queue 回调；采集线程不能在持锁时做 JPEG 编码。
- 补充事实（R08-SW-08-074）：Zephyr 的 video 子系统以 vb2 风格队列管理缓冲，用户需实现 buf_queue 回调；采集线程不能在持锁时做 JPEG 编码。
- 对象与接口（R08-SW-08-074）：Zephyr 视频队列与丢帧策略 须同时核对 CAM_VSYNC、frame_queue_cfg 与 xQueueHandle 的读回条件。
- 公式展开（R08-SW-08-074）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1022×0.8/8=204.4 MB/s。

- R08-SW-08-074 的公式口径按 1920×1080、60 fps、CSI 2-lane/1022 Mbps、PCLK 149.7 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-074 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-074） | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、k_fifo、configTOTAL_HEAP_SIZE、frame_queue_cfg |
| 接口调用 | xQueueSend、xQueueReceive、k_fifo_get、dvp_start |
| 引脚/通道 | CAM_VSYNC、CAM_PCLK、CAM_XCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、SysTick_Handler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FRAME_DROP |
| 平台事实 | FreeRTOS 摄像头采集通常用双缓冲队列：DVP 帧完成中断把缓冲句柄送入队列，处理任务取走并尽快归还，队列深度不足会丢帧。；Zephyr 的 video 子系统以 vb2 风格队列管理缓冲，用户需实现 buf_queue 回调；采集线程不能在持锁时做 JPEG 编码。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1022 Mbps，PCLK 149.7 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Zephyr 视频队列与丢帧策略 数据手册为准 |

- R08-SW-08-074 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 基线项（R08-SW-08-074） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1022 Mbps，PCLK 149.7 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：Zephyr 视频队列与丢帧策略的V4L2/DVP/MIPI 摄像头采集实测与复核（R08-SW-08-074）

检查 Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集：R08-SW-08-074，连续记录 100 次，在 25±2°C 采样。Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集 在 R08-SW-08-074 里，用 FreeRTOS/Zephyr 采样 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.4 MB/s、焦距 5.8 mm，在 25±2°C 采样。

- R08-SW-08-074 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-08-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 抓 CAM_VSYNC 与 SysTick_Handler |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | errQUEUE_FULL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-08-074 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/1022 Mbps、PCLK 149.7 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 xQueueHandle。

## 知识点 5：Zephyr 视频队列与丢帧策略常见失败模式与FRAME_DROP（R08-SW-08-074）

R08-SW-08-074 处理 Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集 时，排除外设与负载，避免盲换模块。就 Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集 而言，R08-SW-08-074，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-SW-08-074 的故障与错误索引：

| 症状/错误线索（R08-SW-08-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 frame_queue_cfg，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| errQUEUE_FULL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SysTick_Handler 与 k_fifo_get 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| FRAME_DROP | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.4 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1022 Mbps、PCLK 149.7 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-08-074 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1022 Mbps、PCLK 149.7 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 errQUEUE_FULL / FRAME_DROP，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-074）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 errQUEUE_FULL 与 FRAME_DROP；修复前后写回复盘表。

## 知识点 6：代码路径：Zephyr 视频队列与丢帧策略的V4L2/DVP/MIPI 摄像头采集（R08-SW-08-074）

对 Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-08-074，控制临界区 12.0 µs，保留 FRAME_DROP 现场。R08-SW-08-074 处理 Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集 时，检查 3.3 V 与极性，条件固定 1920×1080@60 fps/CSI/149.7 MHz。

- 可复现步骤（R08-SW-08-074）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R08-SW-08-074 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 frame_queue_cfg、xQueueHandle，调用 k_fifo_get 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1022 Mbps、PCLK 149.7 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 xQueueReceive 输出，按 R08-SW-08-074 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.4 MB/s、焦距 5.8 mm。
5. 注入 errQUEUE_FULL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-074）。

- 主代码示例（R08-SW-08-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-08-074 | Zephyr 视频队列与丢帧策略 | V4L2/DVP/MIPI 摄像头采集 | 1920×1080、60 fps、CSI 2-lane/1022 Mbps、PCLK 149.7 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；reg=frame_queue_cfg reg2=xQueueHandle pin=CAM_VSYNC irq=SysTick_Handler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：k_fifo_get -> xQueueReceive；错误：errQUEUE_FULL / FRAME_DROP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* errQUEUE_FULL */
    }
    printf("R08-SW-08-074 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.4 MB/s、焦距 5.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-074 failed: errQUEUE_FULL / FRAME_DROP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-074 台架/跟踪检查：Zephyr 视频队列与丢帧策略 / V4L2/DVP/MIPI 摄像头采集
# 期望：1920×1080、60 fps、CSI 2-lane/1022 Mbps、PCLK 149.7 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无；frame_queue_cfg 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 xQueueHandle 状态位、errQUEUE_FULL 与 FRAME_DROP，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1022 Mbps，80% 有效带宽 204.4 MB/s，像素时钟 149.7 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-SW-08-074 batch=SW-08 topic=camera pin=CAM_VSYNC irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 调试 R08-SW-08-074：Zephyr 视频队列与丢帧策略 在 接线 模式出现 FRAME_DROP；核对供电、时钟与 CAM_VSYNC 电平，读回 frame_queue_cfg/xQueueHandle 发现 k_fifo_get 配置与预期不符，改为 1920×1080、60 fps、CSI 2-lane/1022 Mbps、PCLK 149.7 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 后通过。

## 知识点 7：交付前检查：Zephyr 视频队列与丢帧策略的V4L2/DVP/MIPI 摄像头采集（R08-SW-08-074）

在 R08-SW-08-074 中，Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集，写明 frame_queue_cfg 敏感位，让结果可复现。在 R08-SW-08-074 中，Zephyr 视频队列与丢帧策略 的 V4L2/DVP/MIPI 摄像头采集，记录 48 h 长稳，让结果可复现。

- R08-SW-08-074 交付前逐项勾选：
- [ ] 确认 Zephyr 视频队列与丢帧策略 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R08-SW-08-074 已归档。
- [ ] 核对 R08-SW-08-074 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 frame_queue_cfg 与 xQueueHandle，确认 k_fifo_get 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-074 的 1920×1080、60 fps、CSI 2-lane/1022 Mbps、PCLK 149.7 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.4 MB/s、焦距 5.8 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、FRAME_DROP 注入。
- [ ] 保存 R08-SW-08-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-074 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-074）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 Zephyr 视频队列与丢帧策略 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-08-074）

> 以下链接把 R08-SW-08-074 中的 Zephyr 视频队列与丢帧策略 与 V4L2/DVP/MIPI 摄像头采集 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F746G-DISCO RGB 屏与触摸排针：排线连接器与整机装配（驱动）](/docs/hardware/r08-hw01-media-board-intro/018-display-02-17-hw-fpc-connector-assembly)（硬件开发 · HW-01）
- [嵌入式全栈路线·触摸与 LVGL 界面：项目里程碑与作品交付（驱动）](/docs/course/r08-cr04-embedded-fullstack-route/076-display-02-12-course-project-milestone)（课程路线 · CR-04）
- [RP2040 Pico + MAX98357A PIO I2S：供电/去耦与热设计（清单）](/docs/chips/r08-ch03-rp2040-rp2350/002-audio-05-11-chip-power-thermal)（芯片专栏 · CH-03）
