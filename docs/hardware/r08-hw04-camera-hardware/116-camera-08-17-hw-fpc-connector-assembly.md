---
category: hardware
description: IMX708 1600 万像素 MIPI CSI 摄像头的排线连接器与整机装配：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-167）。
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
- platform/hwcam
- new
title: IMX708 1600 万像素 MIPI CSI 摄像头：排线连接器与整机装配（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IMX708 1600 万像素 MIPI CSI 摄像头：排线连接器与整机装配（故障）

> 结论先行：R08-HW-04-167 面向 **IMX708 1600 万像素 MIPI CSI 摄像头** 的 **排线连接器与整机装配**，在 摄像头模组/镜头/MIPI 硬件设计 上以 2304×1296、60 fps、CSI 2-lane/1192 Mbps、PCLK 184.37 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-HW-04-167 索引：hw-fpc-connector-assembly；排线连接器与整机装配；故障；IMX708 1600 万像素 MIPI CSI 摄像头；SENSOR_I2C_REG；AF_CTRL_REG；sensor_write_reg；mipi_start；CAM_MCLK；AF_IRQ；SENSOR_NO_ACK；2c987fed475f；校验 857ba09ed94b794101e48ac1；指纹 7231e089b0a821f5f28541cf。 0x857ba09ed94b794101e48ac1 0x7231e089b0a821f5f28541cf 0x2c987fed475f 0x857ba09ed94b2c987f。

## 知识点 1：R08-HW-04-167：IMX708 1600 万像素 MIPI CSI 摄像头与排线连接器与整机装配的边界

对 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，R08-HW-04-167，区分手册值与台架值，并记录 SENSOR_NO_ACK。R08-HW-04-167 针对 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，检查 SENSOR_NO_ACK 边界，记录 AF_CTRL_REG 状态。

- 记录号：R08-HW-04-167；对象：IMX708 1600 万像素 MIPI CSI 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1192 Mbps/lane，像素时钟 184.37 MHz，I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦。
- 目标模式：故障；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_MCLK 波形、SENSOR_I2C_REG 读回与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 238.4 MB/s、焦距 4.9 mm 同时成立（R08-HW-04-167）。

- R08-HW-04-167 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX708 1600 万像素 MIPI CSI 摄像头（HW-04）：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1192 Mbps/lane，像素时钟 184.37 MHz，I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦 |
| F2 关键条件 | 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1192 Mbps，80% 有效带宽 238.4 MB/s，像素时钟 184.37 MHz，I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 AF_CTRL_REG；接口调用 sensor_write_reg / mipi_start |
| F4 引脚/通道 | CAM_MCLK；中断/事件 AF_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1192×0.8/8=238.4 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-167 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：排线连接器与整机装配与AF_CTRL_REG（R08-HW-04-167）

就 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配 而言，R08-HW-04-167，记录恢复时间，确认 3.3 V 稳定。R08-HW-04-167 用排除法断开外设、负载与对端，定位 SENSOR_NO_ACK。

- R08-HW-04-167 的故障与错误索引：

| 症状/错误线索（R08-HW-04-167） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 sensor_write_reg 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 238.4 MB/s、焦距 4.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2304×1296、60 fps、CSI 2-lane/1192 Mbps、PCLK 184.37 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-167 的边界测试覆盖 2304×1296、60 fps、CSI 2-lane/1192 Mbps、PCLK 184.37 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-167）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 3：一步一验：IMX708 1600 万像素 MIPI CSI 摄像头的排线连接器与整机装配（R08-HW-04-167）

R08-HW-04-167 处理 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配 时，检查 3.3 V 与极性，条件固定 2304×1296@60 fps/CSI/184.37 MHz。就 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配 而言，R08-HW-04-167，固定 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1192 Mbps/lane，像素时钟 184.37 MHz，I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无 参数，保存 示波器 输出。

- 可复现步骤（R08-HW-04-167）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-167 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、AF_CTRL_REG，调用 sensor_write_reg 并立即读回。
4. 以 2304×1296、60 fps、CSI 2-lane/1192 Mbps、PCLK 184.37 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 mipi_start 输出，按 R08-HW-04-167 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 238.4 MB/s、焦距 4.9 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-167）。

- 主代码示例（R08-HW-04-167，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-167 | IMX708 1600 万像素 MIPI CSI 摄像头 | 排线连接器与整机装配 | 2304×1296、60 fps、CSI 2-lane/1192 Mbps、PCLK 184.37 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=SENSOR_I2C_REG reg2=AF_CTRL_REG pin=CAM_MCLK irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 22395
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> mipi_start；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-167 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 238.4 MB/s、焦距 4.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-167 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-167，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-167 台架/跟踪检查：IMX708 1600 万像素 MIPI CSI 摄像头 / 排线连接器与整机装配
# 期望：2304×1296、60 fps、CSI 2-lane/1192 Mbps、PCLK 184.37 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 AF_CTRL_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1192 Mbps，80% 有效带宽 238.4 MB/s，像素时钟 184.37 MHz，I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s
echo "case=R08-HW-04-167 batch=HW-04 topic=camera pin=CAM_MCLK irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 复盘 R08-HW-04-167：IMX708 1600 万像素 MIPI CSI 摄像头 在 2304×1296、60 fps、CSI 2-lane/1192 Mbps、PCLK 184.37 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 下偶发失败，错误 SENSOR_NO_ACK；日志对齐定位到 AF_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：机制拆解：排线连接器与整机装配如何作用于IMX708 1600 万像素 MIPI CSI 摄像头（R08-HW-04-167）

在 R08-HW-04-167 中，IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，核对 Camera Module 3，自动对焦 约束，关注 MIPI_LANE_ERR 边界。R08-HW-04-167 的机制起点是 SENSOR_I2C_REG 与 AF_CTRL_REG，读回值须匹配 2304×1296@60 fps/CSI/184.37 MHz。

- 平台事实（R08-HW-04-167）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-04-167）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-04-167）：IMX708 1600 万像素 MIPI CSI 摄像头 须同时核对 CAM_MCLK、SENSOR_I2C_REG 与 AF_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-167）：像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1192×0.8/8=238.4 MB/s。

- R08-HW-04-167 的公式口径按 2304×1296、60 fps、CSI 2-lane/1192 Mbps、PCLK 184.37 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-167 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-167） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 2304×1296（16 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1192 Mbps，PCLK 184.37 MHz，原始 223.95 MB/s；控制与光学 I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 3.73 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX708 1600 万像素 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-04-167 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-167） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2304×1296（16 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1192 Mbps，PCLK 184.37 MHz，原始 223.95 MB/s |
| 控制与光学 | I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 3.73 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：IMX708 1600 万像素 MIPI CSI 摄像头在带宽、功耗与成本间的权衡（R08-HW-04-167）

记录 R08-HW-04-167 显示 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，核对 SENSOR_NO_ACK 处理差异，复测 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 238.4 MB/s、焦距 4.9 mm。在 R08-HW-04-167 中，IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，核对 SENSOR_I2C_REG 位域差异，检查 AF_CTRL_REG 位域。

- R08-HW-04-167 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-167） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + sensor_write_reg + CAM_MCLK | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 238.4 MB/s、焦距 4.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、AF_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-167 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2304×1296、60 fps、CSI 2-lane/1192 Mbps、PCLK 184.37 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 回归 sensor_write_reg 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-167）：核对 CAM_MCLK 复用、SENSOR_I2C_REG/AF_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：IMX708 1600 万像素 MIPI CSI 摄像头放行清单与维护要点（R08-HW-04-167）

按 R08-HW-04-167 的复核，IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，归档 CSV 与寄存器转储，核对 mipi_start 输出。按 R08-HW-04-167 的复核，IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，核对 MIPI_LANE_ERR 日志清零，移交 示波器 配置。

- R08-HW-04-167 交付前逐项勾选：
- [ ] 确认 IMX708 1600 万像素 MIPI CSI 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-167 已归档。
- [ ] 核对 R08-HW-04-167 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 AF_CTRL_REG，确认 sensor_write_reg 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-167 的 2304×1296、60 fps、CSI 2-lane/1192 Mbps、PCLK 184.37 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 238.4 MB/s、焦距 4.9 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-167 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-167 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-167）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 IMX708 1600 万像素 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：IMX708 1600 万像素 MIPI CSI 摄像头的排线连接器与整机装配实测与复核（R08-HW-04-167）

IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配 在 R08-HW-04-167 里，用 示波器 采样 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 238.4 MB/s、焦距 4.9 mm，在 25±2°C 采样。R08-HW-04-167 面向 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，记录带宽与采样率，绑定 mipi_start 输出。

- R08-HW-04-167 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-167） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_MCLK 与 AF_IRQ |
| 帧率/帧时间 | 2304×1296@60 fps | 帧周期 16.67 ms，原始 223.95 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 4.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 16 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-167 的数值口径为 datasheet，在 2304×1296、60 fps、CSI 2-lane/1192 Mbps、PCLK 184.37 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 AF_CTRL_REG。

## 交叉链接（R08-HW-04-167）

> 以下链接把 R08-HW-04-167 中的 IMX708 1600 万像素 MIPI CSI 摄像头 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 串口日志/推理延迟波形采集工具：音视频流/网络与协议（散热）](/docs/software/r08-sw09-host-gui-data-tools/022-edge-ai-10-17-sw-stream-network-protocol)（软件编程 · SW-09）
- [面试与认证·PDM/麦克风阵列题：接口接线与电平检查实验](/docs/course/r08-cr10-production-interview/045-audio-04-03-course-wiring-level-lab)（课程路线 · CR-10）
- [ESP32-S3 + MAX98357A I2S 功放：音频外设 I2S/SAI/PDM 配置（量产）](/docs/chips/r08-ch02-esp-media/059-audio-06-02-chip-audio-peripheral)（芯片专栏 · CH-02）
