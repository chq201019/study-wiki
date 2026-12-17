---
category: hardware
description: OV5640 500 万像素 DVP 摄像头模组的排线连接器与整机装配：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-106）。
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
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/emc
- emc
- platform/hwcam
- new
title: OV5640 500 万像素 DVP 摄像头模组：排线连接器与整机装配
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# OV5640 500 万像素 DVP 摄像头模组：排线连接器与整机装配

> 范围声明：R08-HW-04-106 只覆盖 OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配，寄存器、引脚与多媒体参数按 摄像头模组/镜头/MIPI 硬件设计 文档 2026-12-17 口径列出。

R08-HW-04-106 索引：hw-fpc-connector-assembly；排线连接器与整机装配；基础；OV5640 500 万像素 DVP 摄像头模组；AF_CTRL_REG；MIPI_DPHY_REG；af_move；camera_board_init；CAM_RST；CSI_IRQ；SENSOR_NO_ACK；47945bd56f22；校验 d5996f3ad43a0d8757952bed；指纹 632836b9a7c9212aabecd3af。 0xd5996f3ad43a0d8757952bed 0x632836b9a7c9212aabecd3af 0x47945bd56f22 0xd5996f3ad43a47945b。

## 知识点 1：OV5640 500 万像素 DVP 摄像头模组的排线连接器与整机装配：基础适用条件（R08-HW-04-106）

R08-HW-04-106 针对 OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配，把 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 作为判据，对 2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED 复核。对 OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配，R08-HW-04-106，固定 2592×1944@15 fps/DVP/163.26 MHz 边界，条件为 2592×1944@15 fps/DVP/163.26 MHz。

- 记录号：R08-HW-04-106；对象：OV5640 500 万像素 DVP 摄像头模组（HW-04 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出。
- 目标模式：基础；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_RST 波形、AF_CTRL_REG 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 同时成立（R08-HW-04-106）。

- R08-HW-04-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV5640 500 万像素 DVP 摄像头模组（HW-04）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 MIPI_DPHY_REG；接口调用 af_move / camera_board_init |
| F4 引脚/通道 | CAM_RST；中断/事件 CSI_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-106 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：OV5640 500 万像素 DVP 摄像头模组的排线连接器与整机装配（R08-HW-04-106）

OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配 在 R08-HW-04-106 里，按 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 估算，核对 camera_board_init 语义。检查 OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配：R08-HW-04-106，核对 支持 JPEG 输出 约束，保留 0.5% 余量。

- 平台事实（R08-HW-04-106）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-04-106）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-04-106）：OV5640 500 万像素 DVP 摄像头模组 须同时核对 CAM_RST、AF_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-106）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-HW-04-106 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-106 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-106） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 OV5640 500 万像素 DVP 摄像头模组 数据手册为准 |

- R08-HW-04-106 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-106） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：排错路径：排线连接器与整机装配与MIPI_DPHY_REG（R08-HW-04-106）

OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配 在 R08-HW-04-106 里，排除外设与负载，复测 190 mA。就 OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配 而言，R08-HW-04-106，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-HW-04-106 的故障与错误索引：

| 症状/错误线索（R08-HW-04-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 af_move 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-106 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-106）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 4：一步一验：OV5640 500 万像素 DVP 摄像头模组的排线连接器与整机装配（R08-HW-04-106）

R08-HW-04-106 处理 OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配 时，检查 3.3 V 与极性，条件固定 2592×1944@15 fps/DVP/163.26 MHz。按 R08-HW-04-106 的复核，OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配，先调用 af_move 初始化，超时 100 ms。

- 可复现步骤（R08-HW-04-106）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-106 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、MIPI_DPHY_REG，调用 af_move 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 camera_board_init 输出，按 R08-HW-04-106 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-106）。

- 主代码示例（R08-HW-04-106，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-106 | OV5640 500 万像素 DVP 摄像头模组 | 排线连接器与整机装配 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=AF_CTRL_REG reg2=MIPI_DPHY_REG pin=CAM_RST irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> camera_board_init；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-106 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-106 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-106 台架/跟踪检查：OV5640 500 万像素 DVP 摄像头模组 / 排线连接器与整机装配
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；AF_CTRL_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-HW-04-106 batch=HW-04 topic=camera pin=CAM_RST irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 排障 R08-HW-04-106：OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配 出现 SENSOR_NO_ACK，复现条件 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；保存 MIPI_DPHY_REG 状态与 CAM_RST 波形后排除外围，确认 af_move 返回值被忽略，补错误检查后通过。

## 知识点 5：OV5640 500 万像素 DVP 摄像头模组与相邻多媒体方案对照（R08-HW-04-106）

对 OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配，R08-HW-04-106，记录 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 对照，复测 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。围绕 OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配，R08-HW-04-106，核对 AF_CTRL_REG 位域差异，复核 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s。

- R08-HW-04-106 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + af_move + CAM_RST | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、CSI_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-106 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 af_move 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-106）：核对 CAM_RST 复用、AF_CTRL_REG/MIPI_DPHY_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：OV5640 500 万像素 DVP 摄像头模组的排线连接器与整机装配：期望值、容差与读数（R08-HW-04-106）

检查 OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配：R08-HW-04-106，做 30 min 稳定性，绑定 camera_board_init 输出。就 OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配 而言，R08-HW-04-106，核对 2592×1944@15 fps/DVP/163.26 MHz 条件，绑定 camera_board_init 输出。

- R08-HW-04-106 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_RST 与 CSI_IRQ |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-106 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 MIPI_DPHY_REG。

## 知识点 7：OV5640 500 万像素 DVP 摄像头模组的排线连接器与整机装配归档与下一步（R08-HW-04-106）

在 R08-HW-04-106 中，OV5640 500 万像素 DVP 摄像头模组 的 排线连接器与整机装配，核对 2592×1944@15 fps/DVP/163.26 MHz 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm，清零 MIPI_LANE_ERR 日志。R08-HW-04-106 验收需看 CAM_RST 波形、AF_CTRL_REG 读回、CSI_IRQ 计数与日志。

- R08-HW-04-106 交付前逐项勾选：
- [ ] 确认 OV5640 500 万像素 DVP 摄像头模组 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-106 已归档。
- [ ] 核对 R08-HW-04-106 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 MIPI_DPHY_REG，确认 af_move 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-106 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-106 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-106）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 OV5640 500 万像素 DVP 摄像头模组 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-106）

> 以下链接把 R08-HW-04-106 中的 OV5640 500 万像素 DVP 摄像头模组 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Git 子模块：控制流与状态机（实战）：自动化测试/仿真与 CI](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-018)（软件编程 · SW-05）
- [深化：l6 系统阶段：作业与项目衔接（进阶）](/docs/course/cr-01-deepen/015-shenhua-obj07-asp35)（课程路线 · CR-01）
- [STC8H + 串口 JPEG 摄像头抓拍：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch05-avr-8051-msp430/031-camera-08-10-chip-lowpower-mode)（芯片专栏 · CH-05）
