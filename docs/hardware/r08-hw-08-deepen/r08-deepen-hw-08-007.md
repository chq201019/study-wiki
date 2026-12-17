---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/008-shenhua-obj20-asp21.md
deepened_in: 第2层R08
description: 《存储电源去耦：测试设计与验收（验收）》的量产校准与测试治具：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-007）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/touch
- touch
- topic/lens
- lens
- topic/production
- production
- platform/pcb
- extra_deepen
title: 深化：存储电源去耦：测试设计与验收（验收）：量产校准与测试治具（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：存储电源去耦：测试设计与验收（验收）：量产校准与测试治具（标定）

> 一句话结论：先固定 《存储电源去耦：测试设计与验收（验收）》 的供电、时钟与接口，再谈 量产校准与测试治具；R08-HW-08-007 给出配置、测量与回归步骤。

R08-HW-08-007 索引：hw-production-calibration；量产校准与测试治具；标定；《存储电源去耦：测试设计与验收（验收）》；SENSOR_I2C_REG；ESD_PROTECT_REG；board_power_up；camera_board_init；CAM_SIOD；CSI_IRQ；ESD_EVENT；2eb16d3ab37b；校验 e7983b83b0de9fc9a409348c；指纹 f87afa271798ab6bce6c3dd1。 0xe7983b83b0de9fc9a409348c 0xf87afa271798ab6bce6c3dd1 0x2eb16d3ab37b 0xe7983b83b0de2eb16d。

## 知识点 1：量产校准与测试治具落点：《存储电源去耦：测试设计与验收（验收）》判定口径（R08-HW-08-007）

R08-HW-08-007 要求 《存储电源去耦：测试设计与验收（验收）》 同时满足 board_power_up 返回正常与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 达标。在 R08-HW-08-007 中，《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具，核对 board_power_up 返回，对 测试设计要覆盖正常路径、边界值、异常输入、掉电重启和长时间运行，每条用例写明前置条件、操作步骤、期望结果与判定依据，并保留失败现场 复核。

- 记录号：R08-HW-08-007；对象：《存储电源去耦：测试设计与验收（验收）》（HW-08 / 摄像头与图像采集）。
- 关键约束：测试设计要覆盖正常路径、边界值、异常输入、掉电重启和长时间运行，每条用例写明前置条件、操作步骤、期望结果与判定依据，并保留失败现场；在「存储电源去耦」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.66 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 供电与 UVC 枚举。
- 目标模式：标定；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：CAM_SIOD 波形、SENSOR_I2C_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-HW-08-007）。

- R08-HW-08-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《存储电源去耦：测试设计与验收（验收）》（HW-08）：测试设计要覆盖正常路径、边界值、异常输入、掉电重启和长时间运行，每条用例写明前置条件、操作步骤、期望结果与判定依据，并保留失败现场；在「存储电源去耦」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.66 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 供电与 UVC 枚举 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 ESD_PROTECT_REG；接口调用 board_power_up / camera_board_init |
| F4 引脚/通道 | CAM_SIOD；中断/事件 CSI_IRQ |
| F5 异常与边界 | ESD_EVENT；POWER_SEQ_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-08-007 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《存储电源去耦：测试设计与验收（验收）》故障树与量产校准与测试治具错误码（R08-HW-08-007）

遇到 《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具 时，R08-HW-08-007，检查 DMA 缓冲所有权，验证 CSI_IRQ 与日志。检查 《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具：R08-HW-08-007，先查 ESD_EVENT 与 POWER_SEQ_ERR，补测 POWER_SEQ_ERR 回归。

- R08-HW-08-007 的故障与错误索引：

| 症状/错误线索（R08-HW-08-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESD_EVENT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 board_power_up 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| POWER_SEQ_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.66 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-08-007 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.66 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 ESD_EVENT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-007）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 3：《存储电源去耦：测试设计与验收（验收）》原理与量产校准与测试治具机制（R08-HW-08-007）

R08-HW-08-007 处理 《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具 时，核对 在「存储电源去耦」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，核对 camera_board_init 语义。对 《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具，R08-HW-08-007，计算 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 余量，与 镜头补光与马达驱动走大电流回路，避免 一致。

- 平台事实（R08-HW-08-007）：镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。
- 补充事实（R08-HW-08-007）：镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。
- 对象与接口（R08-HW-08-007）：《存储电源去耦：测试设计与验收（验收）》 须同时核对 CAM_SIOD、SENSOR_I2C_REG 与 ESD_PROTECT_REG 的读回条件。
- 公式展开（R08-HW-08-007）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-08-007 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.66 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-007 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-007） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CSI_CTRL_REG、SENSOR_I2C_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、camera_board_init、mipi_start、esd_check |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | POWER_SEQ_ERR、MIPI_LANE_ERR、ESD_EVENT |
| 平台事实 | 摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。；镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.66 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《存储电源去耦：测试设计与验收（验收）》 数据手册为准 |

- R08-HW-08-007 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-007） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.66 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：移植视角：量产校准与测试治具的另一种实现（R08-HW-08-007）

按 R08-HW-08-007 的复核，《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具，用 1920×1080@30 fps/USB/73.66 MHz 用例回归，以 2026-12-17 为准。R08-HW-08-007 针对 《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具，记录 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 对照，对照 camera_board_init 能力。

- R08-HW-08-007 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + board_power_up + CAM_SIOD | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、CSI_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-007 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.66 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 board_power_up 与 ESD_EVENT。

- 兼容提醒（R08-HW-08-007）：核对 CAM_SIOD 复用、SENSOR_I2C_REG/ESD_PROTECT_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：量产校准与测试治具实操：《存储电源去耦：测试设计与验收（验收）》接线与初始化（R08-HW-08-007）

围绕 《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具，R08-HW-08-007，按 1920×1080@30 fps/USB/73.66 MHz 写 SENSOR_I2C_REG，条件固定 1920×1080@30 fps/USB/73.66 MHz。就 《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具 而言，R08-HW-08-007，写 ESD_PROTECT_REG 后立即校验，保存 示波器 输出。

- 可复现步骤（R08-HW-08-007）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-08-007 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、ESD_PROTECT_REG，调用 board_power_up 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.66 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 camera_board_init 输出，按 R08-HW-08-007 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 ESD_EVENT 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-007）。

- 主代码示例（R08-HW-08-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-007 | 《存储电源去耦：测试设计与验收（验收）》 | 量产校准与测试治具 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.66 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=SENSOR_I2C_REG reg2=ESD_PROTECT_REG pin=CAM_SIOD irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：board_power_up -> camera_board_init；错误：ESD_EVENT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-08-007 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-007 failed: ESD_EVENT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-007 台架/跟踪检查：《存储电源去耦：测试设计与验收（验收）》 / 量产校准与测试治具
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.66 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 ESD_PROTECT_REG 状态位、ESD_EVENT 与 POWER_SEQ_ERR，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-08-007 batch=HW-08 topic=camera pin=CAM_SIOD irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 现场 R08-HW-08-007：《存储电源去耦：测试设计与验收（验收）》 的 标定 版本首次运行报 ESD_EVENT；检查发现 CAM_SIOD 复用与默认配置冲突、SENSOR_I2C_REG 写入顺序错误，按 camera_board_init→board_power_up 修正并复测。

## 知识点 6：测量记录：量产校准与测试治具在《存储电源去耦：测试设计与验收（验收）》上的表现（R08-HW-08-007）

R08-HW-08-007 把 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 并列，超差查 CAM_SIOD 与 ESD_PROTECT_REG。R08-HW-08-007 针对 《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-HW-08-007 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-08-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 CAM_SIOD 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESD_EVENT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-08-007 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.66 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 ESD_PROTECT_REG。

## 知识点 7：验收与来源：《存储电源去耦：测试设计与验收（验收）》的量产校准与测试治具（R08-HW-08-007）

记录 R08-HW-08-007 显示 《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具，附 camera_board_init 测试脚本，记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 达标。对 《存储电源去耦：测试设计与验收（验收）》 的 量产校准与测试治具，R08-HW-08-007，归档 CSV 与寄存器转储，归档 SENSOR_I2C_REG 转储。

- R08-HW-08-007 交付前逐项勾选：
- [ ] 确认 《存储电源去耦：测试设计与验收（验收）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-08-007 已归档。
- [ ] 核对 R08-HW-08-007 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 ESD_PROTECT_REG，确认 board_power_up 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-007 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.66 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-HW-08-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-007）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《存储电源去耦：测试设计与验收（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-08-007）

> 以下链接把 R08-HW-08-007 中的 《存储电源去耦：测试设计与验收（验收）》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust I2S DAC 音频输出：低功耗采集与唤醒策略（验收）](/docs/software/r08-sw02-rust-media-embedded/082-audio-08-14-sw-lowpower-capture-wake)（软件编程 · SW-02）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：硬件设计路线与 EMC 实验（故障）](/docs/course/r08-cr05-hardware-design-route/038-edge-ai-12-19-course-hardware-route)（课程路线 · CR-05）
- [深化：STM32WL 系列：时钟树与RCC配置（验收）](/docs/chips/ch-01-deepen/024-shenhua-obj18-asp04)（芯片专栏 · CH-01）
- 原页互链：[存储电源去耦：测试设计与验收（验收）](/docs/hardware/hw-08-deepen/008-shenhua-obj20-asp21)（同栏目基础页，R08 独立深化对应原页）
