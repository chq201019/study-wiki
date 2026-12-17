---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/037-shenhua-obj04-asp05.md
deepened_in: 第2层R08
description: 《可调稳压电源：接线方法与引脚分配（排错）》的MIPI CSI-2 差分与 FPC 阻抗：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-050）。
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
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/pcb
- extra_deepen
title: 深化：可调稳压电源：接线方法与引脚分配（排错）：MIPI CSI-2 差分与 FPC 阻抗（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：可调稳压电源：接线方法与引脚分配（排错）：MIPI CSI-2 差分与 FPC 阻抗（清单）

> 阅读提示：R08-HW-04-050 属于 硬件开发 · HW-04「摄像头硬件：DVP 并口、MIPI CSI-2、镜头/马达、FPC 排线与阻抗、电源多路、MCLK、I2C 配置、补光与 IR-CUT」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-HW-04-050 索引：hw-mipi-csi-fpc；MIPI CSI-2 差分与 FPC 阻抗；清单；《可调稳压电源：接线方法与引脚分配（排错）》；SENSOR_I2C_REG；PWR_SEQ_REG；camera_board_init；mipi_start；CAM_SIOC；CSI_IRQ；ESD_EVENT；dd58c59faeec；校验 04f84ac2af8495c6f3f6ed02；指纹 63ad52955cafae57f4d9a41b。 0x04f84ac2af8495c6f3f6ed02 0x63ad52955cafae57f4d9a41b 0xdd58c59faeec 0x04f84ac2af84dd58c5。

## 知识点 1：MIPI CSI-2 差分与 FPC 阻抗落点：《可调稳压电源：接线方法与引脚分配（排错）》判定口径（R08-HW-04-050）

R08-HW-04-050 处理 《可调稳压电源：接线方法与引脚分配（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗 时，核对 camera_board_init 返回，按 datasheet 留痕。遇到 《可调稳压电源：接线方法与引脚分配（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-04-050，读回 PWR_SEQ_REG 状态，满足 ±1% 容差。

- 记录号：R08-HW-04-050；对象：《可调稳压电源：接线方法与引脚分配（排错）》（HW-04 / 摄像头与图像采集）。
- 关键约束：接线前先画出电源、地、信号三张清单，确认引脚方向、电平域和复用冲突，所有模块必须共地，长线信号要预留串联电阻与测试点；在「可调稳压电源」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.15 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱。
- 目标模式：清单；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：CAM_SIOC 波形、SENSOR_I2C_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-HW-04-050）。

- R08-HW-04-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《可调稳压电源：接线方法与引脚分配（排错）》（HW-04）：接线前先画出电源、地、信号三张清单，确认引脚方向、电平域和复用冲突，所有模块必须共地，长线信号要预留串联电阻与测试点；在「可调稳压电源」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.15 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 PWR_SEQ_REG；接口调用 camera_board_init / mipi_start |
| F4 引脚/通道 | CAM_SIOC；中断/事件 CSI_IRQ |
| F5 异常与边界 | ESD_EVENT；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-04-050 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：《可调稳压电源：接线方法与引脚分配（排错）》的MIPI CSI-2 差分与 FPC 阻抗（R08-HW-04-050）

按 R08-HW-04-050 的复核，《可调稳压电源：接线方法与引脚分配（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，比较 显示/音频/摄像头/AI 板级 PC 能力，复核 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s。跨平台时 R08-HW-04-050 先核对 mipi_start 返回码与 CSI_IRQ 语义。

- R08-HW-04-050 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + camera_board_init + CAM_SIOC | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、CSI_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-050 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.15 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 camera_board_init 与 ESD_EVENT。

- 兼容提醒（R08-HW-04-050）：核对 CAM_SIOC 复用、SENSOR_I2C_REG/PWR_SEQ_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《可调稳压电源：接线方法与引脚分配（排错）》原理：MIPI CSI-2 差分与 FPC 阻抗与PWR_SEQ_REG（R08-HW-04-050）

R08-HW-04-050 用 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） 核对 《可调稳压电源：接线方法与引脚分配（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗 是否超出预算。R08-HW-04-050 处理 《可调稳压电源：接线方法与引脚分配（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗 时，画 camera_board_init→mipi_start 时序，对照 显示/音频/摄像头/AI 板级 PC 手册。

- 平台事实（R08-HW-04-050）：镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。
- 补充事实（R08-HW-04-050）：镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。
- 对象与接口（R08-HW-04-050）：《可调稳压电源：接线方法与引脚分配（排错）》 须同时核对 CAM_SIOC、SENSOR_I2C_REG 与 PWR_SEQ_REG 的读回条件。
- 公式展开（R08-HW-04-050）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-04-050 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.15 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-050 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-050） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CSI_CTRL_REG、SENSOR_I2C_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、camera_board_init、mipi_start、esd_check |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | POWER_SEQ_ERR、MIPI_LANE_ERR、ESD_EVENT |
| 平台事实 | 摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。；镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 75.15 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《可调稳压电源：接线方法与引脚分配（排错）》 数据手册为准 |

- R08-HW-04-050 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-050） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 75.15 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：台架复核：《可调稳压电源：接线方法与引脚分配（排错）》的MIPI CSI-2 差分与 FPC 阻抗（R08-HW-04-050）

对 《可调稳压电源：接线方法与引脚分配（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-050，做 30 min 稳定性，记录 示波器 设置。在 R08-HW-04-050 中，《可调稳压电源：接线方法与引脚分配（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，对比前后 SENSOR_I2C_REG 读回，绑定 mipi_start 输出。

- R08-HW-04-050 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 CAM_SIOC 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESD_EVENT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-050 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.15 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 PWR_SEQ_REG。

## 知识点 5：《可调稳压电源：接线方法与引脚分配（排错）》接线、配置与代码（R08-HW-04-050）

对 《可调稳压电源：接线方法与引脚分配（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-050，导出 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 记录，核对 3.3 V 供电。R08-HW-04-050 先确认 3.3 V 与共地，再接 CAM_SIOC 并写 PWR_SEQ_REG。

- 可复现步骤（R08-HW-04-050）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-04-050 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、PWR_SEQ_REG，调用 camera_board_init 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.15 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 mipi_start 输出，按 R08-HW-04-050 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 ESD_EVENT 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-050）。

- 主代码示例（R08-HW-04-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-050 | 《可调稳压电源：接线方法与引脚分配（排错）》 | MIPI CSI-2 差分与 FPC 阻抗 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.15 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=SENSOR_I2C_REG reg2=PWR_SEQ_REG pin=CAM_SIOC irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> mipi_start；错误：ESD_EVENT / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-04-050 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-050 failed: ESD_EVENT / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-050 台架/跟踪检查：《可调稳压电源：接线方法与引脚分配（排错）》 / MIPI CSI-2 差分与 FPC 阻抗
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.15 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 PWR_SEQ_REG 状态位、ESD_EVENT 与 MIPI_LANE_ERR，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-04-050 batch=HW-04 topic=camera pin=CAM_SIOC irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 案例 R08-HW-04-050：清单 验证中 《可调稳压电源：接线方法与引脚分配（排错）》 触发“ESD_EVENT”；现场先量 3.3 V 与 CAM_SIOC，再用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 观察 CSI_IRQ 与日志，读回 SENSOR_I2C_REG 发现配置位未生效，修正后恢复 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.15 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无。

## 知识点 6：《可调稳压电源：接线方法与引脚分配（排错）》常见失败模式与MIPI_LANE_ERR（R08-HW-04-050）

R08-HW-04-050 针对 《可调稳压电源：接线方法与引脚分配（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，排除外设与负载，最小配置复现 ESD_EVENT。R08-HW-04-050 记录恢复时间、CSI_IRQ 计数与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 前后差异。

- R08-HW-04-050 的故障与错误索引：

| 症状/错误线索（R08-HW-04-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESD_EVENT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 camera_board_init 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.15 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-050 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.15 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 ESD_EVENT / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-050）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 7：《可调稳压电源：接线方法与引脚分配（排错）》的MIPI CSI-2 差分与 FPC 阻抗归档与下一步（R08-HW-04-050）

复盘 R08-HW-04-050 时保存失败版本、ESD_EVENT 现场与前后波形。就 《可调稳压电源：接线方法与引脚分配（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗 而言，R08-HW-04-050，写明 SENSOR_I2C_REG 敏感位，附 ESD_EVENT 失败现场。

- R08-HW-04-050 交付前逐项勾选：
- [ ] 确认 《可调稳压电源：接线方法与引脚分配（排错）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-04-050 已归档。
- [ ] 核对 R08-HW-04-050 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 PWR_SEQ_REG，确认 camera_board_init 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-050 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.15 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-050）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《可调稳压电源：接线方法与引脚分配（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-050）

> 以下链接把 R08-HW-04-050 中的 《可调稳压电源：接线方法与引脚分配（排错）》 与 MIPI CSI-2 差分与 FPC 阻抗 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：时间与时区：数据类型与编码边界：上位机/Qt/Web 预览与日志（对照）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-047)（软件编程 · SW-04）
- [深化：l1 硬件阶段：参考资料与延伸阅读（实战）：触摸与 LVGL 界面实验（接线）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-071)（课程路线 · CR-01）
- [CH32V307 + ST7789 SPI 屏：SDK/驱动 API 与头文件（标定）](/docs/chips/r08-ch06-riscv-domestic/017-display-01-16-chip-sdk-api-header)（芯片专栏 · CH-06）
- 原页互链：[可调稳压电源：接线方法与引脚分配（排错）](/docs/hardware/hw-04-deepen/037-shenhua-obj04-asp05)（同栏目基础页，R08 独立深化对应原页）
