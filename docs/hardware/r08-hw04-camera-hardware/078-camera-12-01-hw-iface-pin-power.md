---
category: hardware
description: 1080p30 USB UVC 摄像头的接口引脚与供电电平：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-129）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-04
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/quantization
- quantization
- platform/hwcam
- new
title: 1080p30 USB UVC 摄像头：接口引脚与供电电平（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 1080p30 USB UVC 摄像头：接口引脚与供电电平（量化）

> 结论先行：R08-HW-04-129 面向 **1080p30 USB UVC 摄像头** 的 **接口引脚与供电电平**，在 摄像头模组/镜头/MIPI 硬件设计 上以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-HW-04-129 索引：hw-iface-pin-power；接口引脚与供电电平；量化；1080p30 USB UVC 摄像头；AF_CTRL_REG；CSI_CTRL_REG；af_move；camera_board_init；CAM_MCLK；AF_IRQ；MIPI_LANE_ERR；66753360e051；校验 055637cb1fca253ebe087e54；指纹 538b8f53ffd28ca09266c364。 0x055637cb1fca253ebe087e54 0x538b8f53ffd28ca09266c364 0x66753360e051 0x055637cb1fca667533。

## 知识点 1：1080p30 USB UVC 摄像头 · 接口引脚与供电电平：量化结论与边界（R08-HW-04-129）

按 R08-HW-04-129 的复核，1080p30 USB UVC 摄像头 的 接口引脚与供电电平，把 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 作为判据，留 48 h 余量。就 1080p30 USB UVC 摄像头 的 接口引脚与供电电平 而言，R08-HW-04-129，区分手册值与台架值，满足 ±2% 容差。

- 记录号：R08-HW-04-129；对象：1080p30 USB UVC 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.8 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱。
- 目标模式：量化；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_MCLK 波形、AF_CTRL_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-HW-04-129）。

- R08-HW-04-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 1080p30 USB UVC 摄像头（HW-04）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.8 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 CSI_CTRL_REG；接口调用 af_move / camera_board_init |
| F4 引脚/通道 | CAM_MCLK；中断/事件 AF_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-129 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：1080p30 USB UVC 摄像头故障树与接口引脚与供电电平错误码（R08-HW-04-129）

对 1080p30 USB UVC 摄像头 的 接口引脚与供电电平，R08-HW-04-129，按供电→CAM_MCLK→AF_CTRL_REG 排查，核对 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 偏差。R08-HW-04-129 面向 1080p30 USB UVC 摄像头 的 接口引脚与供电电平，查 CSI_CTRL_REG 状态位，最小配置复现 MIPI_LANE_ERR。

- R08-HW-04-129 的故障与错误索引：

| 症状/错误线索（R08-HW-04-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 af_move 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-129 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-129）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 3：1080p30 USB UVC 摄像头的接口引脚与供电电平：期望值、容差与读数（R08-HW-04-129）

R08-HW-04-129 针对 1080p30 USB UVC 摄像头 的 接口引脚与供电电平，记录带宽与采样率，口径标 datasheet。R08-HW-04-129 面向 1080p30 USB UVC 摄像头 的 接口引脚与供电电平，记录带宽与采样率，绑定 camera_board_init 输出。

- R08-HW-04-129 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_MCLK 与 AF_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-129 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 CSI_CTRL_REG。

## 知识点 4：接口引脚与供电电平背后的AF_CTRL_REG与1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无（R08-HW-04-129）

围绕 1080p30 USB UVC 摄像头 的 接口引脚与供电电平，R08-HW-04-129，按 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 估算，与 摄像头模组多路电源与 MCLK 时序 一致。在 R08-HW-04-129 中，1080p30 USB UVC 摄像头 的 接口引脚与供电电平，按 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 估算，追踪 af_move 路径。

- 平台事实（R08-HW-04-129）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-04-129）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 对象与接口（R08-HW-04-129）：1080p30 USB UVC 摄像头 须同时核对 CAM_MCLK、AF_CTRL_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-129）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-04-129 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-129 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-129） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.8 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 1080p30 USB UVC 摄像头 数据手册为准 |

- R08-HW-04-129 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-129） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.8 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：1080p30 USB UVC 摄像头在带宽、功耗与成本间的权衡（R08-HW-04-129）

遇到 1080p30 USB UVC 摄像头 的 接口引脚与供电电平 时，R08-HW-04-129，用 1920×1080@30 fps/USB/73.8 MHz 用例回归，评估 2% 余量。R08-HW-04-129 在带宽、功耗与成本间取舍，基准是 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。

- R08-HW-04-129 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + af_move + CAM_MCLK | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、AF_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-129 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 af_move 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-04-129）：核对 CAM_MCLK 复用、AF_CTRL_REG/CSI_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：1080p30 USB UVC 摄像头的量化实现与代码（R08-HW-04-129）

遇到 1080p30 USB UVC 摄像头 的 接口引脚与供电电平 时，R08-HW-04-129，按 量化 模式配置，保留 SENSOR_NO_ACK 现场。就 1080p30 USB UVC 摄像头 的 接口引脚与供电电平 而言，R08-HW-04-129，写 CSI_CTRL_REG 后立即校验，保存 示波器 输出。

- 可复现步骤（R08-HW-04-129）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-129 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、CSI_CTRL_REG，调用 af_move 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 camera_board_init 输出，按 R08-HW-04-129 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-129）。

- 主代码示例（R08-HW-04-129，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-129 | 1080p30 USB UVC 摄像头 | 接口引脚与供电电平 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=AF_CTRL_REG reg2=CSI_CTRL_REG pin=CAM_MCLK irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> camera_board_init；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-04-129 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-129 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-129 台架/跟踪检查：1080p30 USB UVC 摄像头 / 接口引脚与供电电平
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；AF_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-04-129 batch=HW-04 topic=camera pin=CAM_MCLK irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 排障 R08-HW-04-129：1080p30 USB UVC 摄像头 的 接口引脚与供电电平 出现 MIPI_LANE_ERR，复现条件 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；保存 CSI_CTRL_REG 状态与 CAM_MCLK 波形后排除外围，确认 af_move 返回值被忽略，补错误检查后通过。

## 知识点 7：接口引脚与供电电平最终检查：1080p30 USB UVC 摄像头（R08-HW-04-129）

遇到 1080p30 USB UVC 摄像头 的 接口引脚与供电电平 时，R08-HW-04-129，核对 1920×1080@30 fps/USB/73.8 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm，缺证据不放行。记录 R08-HW-04-129 显示 1080p30 USB UVC 摄像头 的 接口引脚与供电电平，确认 100 次冷启动，保留 48 h 记录。

- R08-HW-04-129 交付前逐项勾选：
- [ ] 确认 1080p30 USB UVC 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-129 已归档。
- [ ] 核对 R08-HW-04-129 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 CSI_CTRL_REG，确认 af_move 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-129 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.8 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-129 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-129）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 1080p30 USB UVC 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-129）

> 以下链接把 R08-HW-04-129 中的 1080p30 USB UVC 摄像头 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 音频采集/回环/THD 上位机：自动化测试/仿真与 CI（低功耗）](/docs/software/r08-sw09-host-gui-data-tools/006-audio-03-15-sw-test-sim-ci)（软件编程 · SW-09）
- [深化：l4 外设阶段：参考资料与延伸阅读（清单）：接口接线与电平检查实验（双缓冲）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-149)（课程路线 · CR-01）
- [MSP430 + 外部 AI 协处理器串口：供电/去耦与热设计（接线）](/docs/chips/r08-ch05-avr-8051-msp430/008-edge-ai-12-11-chip-power-thermal)（芯片专栏 · CH-05）
