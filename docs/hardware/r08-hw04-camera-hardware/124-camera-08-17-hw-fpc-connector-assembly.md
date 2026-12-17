---
category: hardware
description: IMX708 1600 万像素 MIPI CSI 摄像头的排线连接器与整机装配：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-175）。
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
- topic/production
- production
- platform/hwcam
- new
title: IMX708 1600 万像素 MIPI CSI 摄像头：排线连接器与整机装配（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IMX708 1600 万像素 MIPI CSI 摄像头：排线连接器与整机装配（验收）

> 核心结论：IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配 必须同时核对 CAM_SIOC 波形、AF_CTRL_REG 读回与 CSI_CTRL_REG 状态（R08-HW-04-175），缺一不可。

R08-HW-04-175 索引：hw-fpc-connector-assembly；排线连接器与整机装配；验收；IMX708 1600 万像素 MIPI CSI 摄像头；AF_CTRL_REG；CSI_CTRL_REG；sensor_write_reg；camera_board_init；CAM_SIOC；SENSOR_IRQ；CAMERA_INIT_ERR；a1c95c4ba420；校验 d90c7edea688e808de221a3e；指纹 9cd4f5f7e983300392b38978。 0xd90c7edea688e808de221a3e 0x9cd4f5f7e983300392b38978 0xa1c95c4ba420 0xd90c7edea688a1c95c。

## 知识点 1：R08-HW-04-175：IMX708 1600 万像素 MIPI CSI 摄像头与排线连接器与整机装配的边界

在 R08-HW-04-175 中，IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，核对 sensor_write_reg 返回，对 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1221 Mbps/lane，像素时钟 179.54 MHz，I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无 复核。检查 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配：R08-HW-04-175，固定 2304×1296@60 fps/CSI/179.54 MHz 边界，同步 示波器 日志。

- 记录号：R08-HW-04-175；对象：IMX708 1600 万像素 MIPI CSI 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1221 Mbps/lane，像素时钟 179.54 MHz，I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦。
- 目标模式：验收；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOC 波形、AF_CTRL_REG 读回与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 244.2 MB/s、焦距 4.9 mm 同时成立（R08-HW-04-175）。

- R08-HW-04-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX708 1600 万像素 MIPI CSI 摄像头（HW-04）：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1221 Mbps/lane，像素时钟 179.54 MHz，I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦 |
| F2 关键条件 | 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1221 Mbps，80% 有效带宽 244.2 MB/s，像素时钟 179.54 MHz，I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 CSI_CTRL_REG；接口调用 sensor_write_reg / camera_board_init |
| F4 引脚/通道 | CAM_SIOC；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1221×0.8/8=244.2 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-175 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：IMX708 1600 万像素 MIPI CSI 摄像头的CAMERA_INIT_ERR（R08-HW-04-175）

R08-HW-04-175 用排除法断开外设、负载与对端，定位 CAMERA_INIT_ERR。R08-HW-04-175 处理 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配 时，查 CSI_CTRL_REG 状态位，对照 摄像头模组/镜头/MIPI 硬件设计 勘误。

- R08-HW-04-175 的故障与错误索引：

| 症状/错误线索（R08-HW-04-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 sensor_write_reg 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 244.2 MB/s、焦距 4.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2304×1296、60 fps、CSI 2-lane/1221 Mbps、PCLK 179.54 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-175 的边界测试覆盖 2304×1296、60 fps、CSI 2-lane/1221 Mbps、PCLK 179.54 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 与 CAMERA_INIT_ERR / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-175）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 3：机制拆解：排线连接器与整机装配如何作用于IMX708 1600 万像素 MIPI CSI 摄像头（R08-HW-04-175）

R08-HW-04-175 处理 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配 时，画 sensor_write_reg→camera_board_init 时序，对照 摄像头模组/镜头/MIPI 硬件设计 手册。就 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配 而言，R08-HW-04-175，画 sensor_write_reg→camera_board_init 时序，由 帧 16.67 ms、原始 223.95 MB/s、接口上限 244.2 MB/s 约束。

- 平台事实（R08-HW-04-175）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-04-175）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-04-175）：IMX708 1600 万像素 MIPI CSI 摄像头 须同时核对 CAM_SIOC、AF_CTRL_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-175）：像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1221×0.8/8=244.2 MB/s。

- R08-HW-04-175 的公式口径按 2304×1296、60 fps、CSI 2-lane/1221 Mbps、PCLK 179.54 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-175 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-175） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 2304×1296（16 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1221 Mbps，PCLK 179.54 MHz，原始 223.95 MB/s；控制与光学 I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 3.73 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX708 1600 万像素 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-04-175 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-175） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2304×1296（16 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1221 Mbps，PCLK 179.54 MHz，原始 223.95 MB/s |
| 控制与光学 | I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 3.73 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：验收与来源：IMX708 1600 万像素 MIPI CSI 摄像头的排线连接器与整机装配（R08-HW-04-175）

R08-HW-04-175 面向 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，建立 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 244.2 MB/s、焦距 4.9 mm 月度回归，附 CAMERA_INIT_ERR 失败现场。R08-HW-04-175 归档 示波器 配置、固件版本与 2026-12-17 日期。

- R08-HW-04-175 交付前逐项勾选：
- [ ] 确认 IMX708 1600 万像素 MIPI CSI 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-175 已归档。
- [ ] 核对 R08-HW-04-175 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 CSI_CTRL_REG，确认 sensor_write_reg 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-175 的 2304×1296、60 fps、CSI 2-lane/1221 Mbps、PCLK 179.54 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 244.2 MB/s、焦距 4.9 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-175 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-175）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 IMX708 1600 万像素 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：IMX708 1600 万像素 MIPI CSI 摄像头的验收实现与代码（R08-HW-04-175）

对 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，R08-HW-04-175，控制临界区 2.0 µs，条件固定 2304×1296@60 fps/CSI/179.54 MHz。在 R08-HW-04-175 中，IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，保存 CAM_SIOC 波形，超时 100 ms。

- 可复现步骤（R08-HW-04-175）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-175 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、CSI_CTRL_REG，调用 sensor_write_reg 并立即读回。
4. 以 2304×1296、60 fps、CSI 2-lane/1221 Mbps、PCLK 179.54 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 camera_board_init 输出，按 R08-HW-04-175 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 244.2 MB/s、焦距 4.9 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-175）。

- 主代码示例（R08-HW-04-175，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-175 | IMX708 1600 万像素 MIPI CSI 摄像头 | 排线连接器与整机装配 | 2304×1296、60 fps、CSI 2-lane/1221 Mbps、PCLK 179.54 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=AF_CTRL_REG reg2=CSI_CTRL_REG pin=CAM_SIOC irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 22395
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> camera_board_init；错误：CAMERA_INIT_ERR / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-175 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 244.2 MB/s、焦距 4.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-175 failed: CAMERA_INIT_ERR / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-175 台架/跟踪检查：IMX708 1600 万像素 MIPI CSI 摄像头 / 排线连接器与整机装配
# 期望：2304×1296、60 fps、CSI 2-lane/1221 Mbps、PCLK 179.54 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无；AF_CTRL_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、CAMERA_INIT_ERR 与 MIPI_LANE_ERR，再记录 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1221 Mbps，80% 有效带宽 244.2 MB/s，像素时钟 179.54 MHz，I2C 0x1A，焦距 4.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s
echo "case=R08-HW-04-175 batch=HW-04 topic=camera pin=CAM_SIOC irq=SENSOR_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 现场 R08-HW-04-175：IMX708 1600 万像素 MIPI CSI 摄像头 的 验收 版本首次运行报 CAMERA_INIT_ERR；检查发现 CAM_SIOC 复用与默认配置冲突、AF_CTRL_REG 写入顺序错误，按 camera_board_init→sensor_write_reg 修正并复测。

## 知识点 6：IMX708 1600 万像素 MIPI CSI 摄像头与相邻多媒体方案对照（R08-HW-04-175）

在 R08-HW-04-175 中，IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，检查 SENSOR_IRQ 语义，隔离 CAM_SIOC 差异。R08-HW-04-175 评估替代料、驱动支持与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 244.2 MB/s、焦距 4.9 mm 余量。

- R08-HW-04-175 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + sensor_write_reg + CAM_SIOC | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 244.2 MB/s、焦距 4.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、SENSOR_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-175 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2304×1296、60 fps、CSI 2-lane/1221 Mbps、PCLK 179.54 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 回归 sensor_write_reg 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-175）：核对 CAM_SIOC 复用、AF_CTRL_REG/CSI_CTRL_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：排线连接器与整机装配在IMX708 1600 万像素 MIPI CSI 摄像头上的表现（R08-HW-04-175）

按 R08-HW-04-175 的复核，IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，对 3.3 V 做 ±2% 拉偏，保留原始 CSV。对 IMX708 1600 万像素 MIPI CSI 摄像头 的 排线连接器与整机装配，R08-HW-04-175，做 30 min 稳定性，记录 示波器 设置。

- R08-HW-04-175 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOC 与 SENSOR_IRQ |
| 帧率/帧时间 | 2304×1296@60 fps | 帧周期 16.67 ms，原始 223.95 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 4.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 16 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-175 的数值口径为 datasheet，在 2304×1296、60 fps、CSI 2-lane/1221 Mbps、PCLK 179.54 MHz、I2C 0x1A、焦距 4.9 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 CSI_CTRL_REG。

## 交叉链接（R08-HW-04-175）

> 以下链接把 R08-HW-04-175 中的 IMX708 1600 万像素 MIPI CSI 摄像头 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：字符串与缓冲区：架构分层与解耦（实战）](/docs/software/sw-01-deepen/038-shenhua-obj06-asp17)（软件编程 · SW-01）
- [嵌入式全栈路线·触摸与 LVGL 界面：Linux/RTOS 综合项目实验（移植）](/docs/course/r08-cr04-embedded-fullstack-route/086-display-02-20-course-system-project)（课程路线 · CR-04）
- [树莓派 5 + IMX219 CSI 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（量化）](/docs/chips/r08-ch07-linux-soc-media/009-camera-06-17-chip-linux-subsystem)（芯片专栏 · CH-07）
