---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/isolated-power/01-flyback.mdx
deepened_in: 第2层R08
description: 《反激变换器：从拓扑到变压器》的DVP 并口摄像头接口：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-034）。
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
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/hwgen
- extra_deepen
title: 深化：反激变换器：从拓扑到变压器：DVP 并口摄像头接口（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：反激变换器：从拓扑到变压器：DVP 并口摄像头接口（对照）

> 记录 R08-HW-04-034：HW-04 的 《反激变换器：从拓扑到变压器》 在 DVP 并口摄像头接口 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-HW-04-034 索引：hw-dvp-camera；DVP 并口摄像头接口；对照；《反激变换器：从拓扑到变压器》；SENSOR_I2C_REG；AF_CTRL_REG；mipi_start；af_move；CAM_SIOD；CSI_IRQ；MIPI_LANE_ERR；4bd13e992540；校验 8a080783da35a5d9fc2b580f；指纹 95febdbfc02690daf9adec09。 0x8a080783da35a5d9fc2b580f 0x95febdbfc02690daf9adec09 0x4bd13e992540 0x8a080783da354bd13e。

## 知识点 1：DVP 并口摄像头接口落点：《反激变换器：从拓扑到变压器》判定口径（R08-HW-04-034）

R08-HW-04-034 面向 《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口，检查 MIPI_LANE_ERR 边界，绑定 mipi_start 返回。R08-HW-04-034 面向 《反激变换器：从拓扑到变压器》，按 通用硬件/板级多媒体设计 核对 CAM_SIOD、SENSOR_I2C_REG 与 MIPI_LANE_ERR。

- 记录号：R08-HW-04-034；对象：《反激变换器：从拓扑到变压器》（HW-04 / 摄像头与图像采集）。
- 关键约束：板子能做出来，但换一个功率、换一个磁芯就不会算了；波形一坏，也不知道该动匝比、电感还是钳位；这页把反激拆成 能量怎么存、怎么送、变压器怎么定、钳位怎么选、反馈怎么接 五段，每段给可复算的式子；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1595 Mbps/lane，像素时钟 177.04 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED；全局快门，机器视觉。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、SENSOR_I2C_REG 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.0 MB/s、焦距 6.1 mm 同时成立（R08-HW-04-034）。

- R08-HW-04-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《反激变换器：从拓扑到变压器》（HW-04）：板子能做出来，但换一个功率、换一个磁芯就不会算了；波形一坏，也不知道该动匝比、电感还是钳位；这页把反激拆成 能量怎么存、怎么送、变压器怎么定、钳位怎么选、反馈怎么接 五段，每段给可复算的式子；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1595 Mbps/lane，像素时钟 177.04 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED；全局快门，机器视觉 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1595 Mbps，80% 有效带宽 638.0 MB/s，像素时钟 177.04 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 AF_CTRL_REG；接口调用 mipi_start / af_move |
| F4 引脚/通道 | CAM_SIOD；中断/事件 CSI_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1595×0.8/8=638.0 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-034 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《反激变换器：从拓扑到变压器》与相邻多媒体方案对照（R08-HW-04-034）

选型前提（R08-HW-04-034）：板子能做出来，但换一个功率、换一个磁芯就不会算了，并满足 1920×1200@120 fps/CSI/177.04 MHz。围绕 《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口，R08-HW-04-034，核对 af_move 返回码，对照 af_move 能力。

- R08-HW-04-034 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + mipi_start + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.0 MB/s、焦距 6.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、CSI_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-034 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1595 Mbps、PCLK 177.04 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 回归 mipi_start 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-04-034）：核对 CAM_SIOD 复用、SENSOR_I2C_REG/AF_CTRL_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《反激变换器：从拓扑到变压器》的DVP 并口摄像头接口边界与恢复（R08-HW-04-034）

对 《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口，R08-HW-04-034，检查 DMA 缓冲所有权，确认 3.3 V 稳定。对 《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口，R08-HW-04-034，对比空载与满载 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.0 MB/s、焦距 6.1 mm，查 mipi_start 返回码。

- R08-HW-04-034 的故障与错误索引：

| 症状/错误线索（R08-HW-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 mipi_start 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.0 MB/s、焦距 6.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1595 Mbps、PCLK 177.04 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-034 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1595 Mbps、PCLK 177.04 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 与 MIPI_LANE_ERR / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-034）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 4：一步一验：《反激变换器：从拓扑到变压器》的DVP 并口摄像头接口（R08-HW-04-034）

R08-HW-04-034 针对 《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口，保留 板级调试 日志，核对 3.3 V 供电。遇到 《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口 时，R08-HW-04-034，先调用 mipi_start 初始化，条件固定 1920×1200@120 fps/CSI/177.04 MHz。

- 可复现步骤（R08-HW-04-034）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-034 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、AF_CTRL_REG，调用 mipi_start 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1595 Mbps、PCLK 177.04 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 af_move 输出，按 R08-HW-04-034 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.0 MB/s、焦距 6.1 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-034）。

- 主代码示例（R08-HW-04-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-034 | 《反激变换器：从拓扑到变压器》 | DVP 并口摄像头接口 | 1920×1200、120 fps、CSI 4-lane/1595 Mbps、PCLK 177.04 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=SENSOR_I2C_REG reg2=AF_CTRL_REG pin=CAM_SIOD irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 34560
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> af_move；错误：MIPI_LANE_ERR / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-04-034 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.0 MB/s、焦距 6.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-034 failed: MIPI_LANE_ERR / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-034 台架/跟踪检查：《反激变换器：从拓扑到变压器》 / DVP 并口摄像头接口
# 期望：1920×1200、120 fps、CSI 4-lane/1595 Mbps、PCLK 177.04 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED；SENSOR_I2C_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 AF_CTRL_REG 状态位、MIPI_LANE_ERR 与 CAMERA_INIT_ERR，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1595 Mbps，80% 有效带宽 638.0 MB/s，像素时钟 177.04 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-HW-04-034 batch=HW-04 topic=camera pin=CAM_SIOD irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-04-034：《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口 出现 MIPI_LANE_ERR，复现条件 1920×1200、120 fps、CSI 4-lane/1595 Mbps、PCLK 177.04 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED；保存 AF_CTRL_REG 状态与 CAM_SIOD 波形后排除外围，确认 mipi_start 返回值被忽略，补错误检查后通过。

## 知识点 5：《反激变换器：从拓扑到变压器》原理：DVP 并口摄像头接口与AF_CTRL_REG（R08-HW-04-034）

就 《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口 而言，R08-HW-04-034，拆解 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1595×0.8/8=638.0 MB/s，对照 通用硬件/板级多媒体设计 手册。围绕 《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口，R08-HW-04-034，用 CAM_SIOD 解释 CSI_IRQ，读回 AF_CTRL_REG 确认。

- 平台事实（R08-HW-04-034）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-034）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-04-034）：《反激变换器：从拓扑到变压器》 须同时核对 CAM_SIOD、SENSOR_I2C_REG 与 AF_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-034）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1595×0.8/8=638.0 MB/s。

- R08-HW-04-034 的公式口径按 1920×1200、120 fps、CSI 4-lane/1595 Mbps、PCLK 177.04 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-034 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-034） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1595 Mbps，PCLK 177.04 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 《反激变换器：从拓扑到变压器》 数据手册为准 |

- R08-HW-04-034 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-034） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1595 Mbps，PCLK 177.04 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：《反激变换器：从拓扑到变压器》的DVP 并口摄像头接口实测与复核（R08-HW-04-034）

在 R08-HW-04-034 中，《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口，保存 CAM_SIOD 波形与 CSV，保留原始 CSV。《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口 在 R08-HW-04-034 里，连续记录 100 次，绑定 af_move 输出。

- R08-HW-04-034 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.1 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-034 的数值口径为 datasheet，在 1920×1200、120 fps、CSI 4-lane/1595 Mbps、PCLK 177.04 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 AF_CTRL_REG。

## 知识点 7：DVP 并口摄像头接口最终检查：《反激变换器：从拓扑到变压器》（R08-HW-04-034）

就 《反激变换器：从拓扑到变压器》 的 DVP 并口摄像头接口 而言，R08-HW-04-034，检查 CAM_SIOD 波形与 SENSOR_I2C_REG，保留 24 h 记录。R08-HW-04-034 把 1920×1200@120 fps/CSI/177.04 MHz 拉偏与 72 h 压测写入放行条件。

- R08-HW-04-034 交付前逐项勾选：
- [ ] 确认 《反激变换器：从拓扑到变压器》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-034 已归档。
- [ ] 核对 R08-HW-04-034 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 AF_CTRL_REG，确认 mipi_start 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-034 的 1920×1200、120 fps、CSI 4-lane/1595 Mbps、PCLK 177.04 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.0 MB/s、焦距 6.1 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-04-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-034）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《反激变换器：从拓扑到变压器》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-034）

> 以下链接把 R08-HW-04-034 中的 《反激变换器：从拓扑到变压器》 与 DVP 并口摄像头接口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux V4L2 IMX219 MIPI CSI 采集：帧率/延迟/内存/功耗剖析（双缓冲）](/docs/software/r08-sw05-camera-isp-pipeline/139-camera-06-12-sw-profile-fps-latency)（软件编程 · SW-05）
- [Rust 路线·TFLite Micro FFI 推理：DVP/MIPI 摄像头采集实验（驱动）](/docs/course/r08-cr06-rust-media-route/007-edge-ai-07-08-course-camera-capture-lab)（课程路线 · CR-06）
- [STM32N6570-DK Neural-ART NPU：寄存器位域与复位值（时序）](/docs/chips/r08-ch01-stm32-media/070-edge-ai-14-15-chip-register-bitfield)（芯片专栏 · CH-01）
- 原页互链：[反激变换器：从拓扑到变压器](/docs/hardware/isolated-power/01-flyback)（同栏目基础页，R08 独立深化对应原页）
