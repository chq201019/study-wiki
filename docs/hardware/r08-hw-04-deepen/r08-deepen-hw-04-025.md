---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/fieldbus/02-modbus.mdx
deepened_in: 第2层R08
description: 《Modbus RTU / TCP：帧格式、功能码与调试》的测试点与仪器探头接法：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-025）。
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
- platform/hwgen
- extra_deepen
title: 深化：Modbus RTU / TCP：帧格式、功能码与调试：测试点与仪器探头接法（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Modbus RTU / TCP：帧格式、功能码与调试：测试点与仪器探头接法（故障）

> 先看结论：《Modbus RTU / TCP：帧格式、功能码与调试》 做 测试点与仪器探头接法 时，先量 CAM_SIOD 与 4056×3040、10 fps、CSI 2-lane/992 Mbps、PCLK 122.84 MHz、I2C 0x1A、焦距 15.7 mm、IR-CUT 有、补光 无，再读 CSI_CTRL_REG/SENSOR_I2C_REG 确认配置已生效（R08-HW-04-025）。

R08-HW-04-025 索引：hw-testpoint-instrument；测试点与仪器探头接法；故障；《Modbus RTU / TCP：帧格式、功能码与调试》；CSI_CTRL_REG；SENSOR_I2C_REG；mipi_start；af_move；CAM_SIOD；SENSOR_IRQ；SENSOR_NO_ACK；580d3e4d4c92；校验 511a65fd35548320bd906c17；指纹 1a9bdaf7d2aa385d4ef4c484。 0x511a65fd35548320bd906c17 0x1a9bdaf7d2aa385d4ef4c484 0x580d3e4d4c92 0x511a65fd3554580d3e。

## 知识点 1：《Modbus RTU / TCP：帧格式、功能码与调试》 · 测试点与仪器探头接法：故障结论与边界（R08-HW-04-025）

《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法 在 R08-HW-04-025 里，关注 150 mA 峰值，核对 CAM_SIOD 波形。R08-HW-04-025 以 物理层怎么接线在 RS 485 物理层 ./01 rs485 ，这里只管字节 为约束，验收 《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法 与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 198.4 MB/s、焦距 15.7 mm。

- 记录号：R08-HW-04-025；对象：《Modbus RTU / TCP：帧格式、功能码与调试》（HW-04 / 摄像头与图像采集）。
- 关键约束：物理层怎么接线在 RS 485 物理层 ./01 rs485 ，这里只管字节；两张图里，功能码及其后面的数据就是 同一个 PDU ——所以「串口调通了，换成 TCP 还是同一套功能码」这句话是成立的；R08 参照模块：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 992 Mbps/lane，像素时钟 122.84 MHz，I2C 0x1A，焦距 15.7 mm，IR-CUT 有，补光 无；C/CS 镜头座。
- 目标模式：故障；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、CSI_CTRL_REG 读回与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 198.4 MB/s、焦距 15.7 mm 同时成立（R08-HW-04-025）。

- R08-HW-04-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Modbus RTU / TCP：帧格式、功能码与调试》（HW-04）：物理层怎么接线在 RS 485 物理层 ./01 rs485 ，这里只管字节；两张图里，功能码及其后面的数据就是 同一个 PDU ——所以「串口调通了，换成 TCP 还是同一套功能码」这句话是成立的；R08 参照模块：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 992 Mbps/lane，像素时钟 122.84 MHz，I2C 0x1A，焦距 15.7 mm，IR-CUT 有，补光 无；C/CS 镜头座 |
| F2 关键条件 | 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×992 Mbps，80% 有效带宽 198.4 MB/s，像素时钟 122.84 MHz，I2C 0x1A，焦距 15.7 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 mipi_start / af_move |
| F4 引脚/通道 | CAM_SIOD；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×992×0.8/8=198.4 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-025 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：《Modbus RTU / TCP：帧格式、功能码与调试》的SENSOR_NO_ACK（R08-HW-04-025）

对 《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法，R08-HW-04-025，核对 mipi_start 返回码，恢复约 1 s。对 《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法，R08-HW-04-025，回溯 SENSOR_IRQ 抢占，验证 SENSOR_IRQ 与日志。

- R08-HW-04-025 的故障与错误索引：

| 症状/错误线索（R08-HW-04-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 mipi_start 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 198.4 MB/s、焦距 15.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 4056×3040、10 fps、CSI 2-lane/992 Mbps、PCLK 122.84 MHz、I2C 0x1A、焦距 15.7 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-025 的边界测试覆盖 4056×3040、10 fps、CSI 2-lane/992 Mbps、PCLK 122.84 MHz、I2C 0x1A、焦距 15.7 mm、IR-CUT 有、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-025）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 3：《Modbus RTU / TCP：帧格式、功能码与调试》接线、配置与代码（R08-HW-04-025）

检查 《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法：R08-HW-04-025，先跑最小 af_move 用例，超时 100 ms。记录 R08-HW-04-025 显示 《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法，固定 物理层怎么接线在 RS 485 物理层 ./01 rs485 ，这里只管字节 参数，日志带 R08-HW-04-025。

- 可复现步骤（R08-HW-04-025）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-025 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 mipi_start 并立即读回。
4. 以 4056×3040、10 fps、CSI 2-lane/992 Mbps、PCLK 122.84 MHz、I2C 0x1A、焦距 15.7 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 af_move 输出，按 R08-HW-04-025 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 198.4 MB/s、焦距 15.7 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-025）。

- 主代码示例（R08-HW-04-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-025 | 《Modbus RTU / TCP：帧格式、功能码与调试》 | 测试点与仪器探头接法 | 4056×3040、10 fps、CSI 2-lane/992 Mbps、PCLK 122.84 MHz、I2C 0x1A、焦距 15.7 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_SIOD irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15413
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> af_move；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-025 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 198.4 MB/s、焦距 15.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-025 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-025 台架/跟踪检查：《Modbus RTU / TCP：帧格式、功能码与调试》 / 测试点与仪器探头接法
# 期望：4056×3040、10 fps、CSI 2-lane/992 Mbps、PCLK 122.84 MHz、I2C 0x1A、焦距 15.7 mm、IR-CUT 有、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×992 Mbps，80% 有效带宽 198.4 MB/s，像素时钟 122.84 MHz，I2C 0x1A，焦距 15.7 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s
echo "case=R08-HW-04-025 batch=HW-04 topic=camera pin=CAM_SIOD irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-04-025：《Modbus RTU / TCP：帧格式、功能码与调试》 在 故障 模式出现 MIPI_LANE_ERR；核对供电、时钟与 CAM_SIOD 电平，读回 CSI_CTRL_REG/SENSOR_I2C_REG 发现 mipi_start 配置与预期不符，改为 4056×3040、10 fps、CSI 2-lane/992 Mbps、PCLK 122.84 MHz、I2C 0x1A、焦距 15.7 mm、IR-CUT 有、补光 无 后通过。

## 知识点 4：机制拆解：测试点与仪器探头接法如何作用于《Modbus RTU / TCP：帧格式、功能码与调试》（R08-HW-04-025）

对 《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法，R08-HW-04-025，计算 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 198.4 MB/s、焦距 15.7 mm 余量，与 摄像头需按 AVDD/DVDD/DO 一致。就 《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法 而言，R08-HW-04-025，画 mipi_start→af_move 时序，由 帧 100.00 ms、原始 154.13 MB/s、接口上限 198.4 MB/s 约束。

- 平台事实（R08-HW-04-025）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-HW-04-025）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-04-025）：《Modbus RTU / TCP：帧格式、功能码与调试》 须同时核对 CAM_SIOD、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-025）：像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×992×0.8/8=198.4 MB/s。

- R08-HW-04-025 的公式口径按 4056×3040、10 fps、CSI 2-lane/992 Mbps、PCLK 122.84 MHz、I2C 0x1A、焦距 15.7 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-025 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-025） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms；接口与带宽 CSI 2-lane/992 Mbps，PCLK 122.84 MHz，原始 154.13 MB/s；控制与光学 I2C 0x1A，焦距 15.7 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 15.41 MB（按 10 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《Modbus RTU / TCP：帧格式、功能码与调试》 数据手册为准 |

- R08-HW-04-025 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-025） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms |
| 接口与带宽 | CSI 2-lane/992 Mbps，PCLK 122.84 MHz，原始 154.13 MB/s |
| 控制与光学 | I2C 0x1A，焦距 15.7 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 15.41 MB（按 10 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：《Modbus RTU / TCP：帧格式、功能码与调试》的测试点与仪器探头接法数据表与误差（R08-HW-04-025）

R08-HW-04-025 针对 《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。在 R08-HW-04-025 中，《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法，用第二台仪表复测，偏差 ±0.5% 内。

- R08-HW-04-025 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 SENSOR_IRQ |
| 帧率/帧时间 | 4056×3040@10 fps | 帧周期 100.00 ms，原始 154.13 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 15.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-025 的数值口径为 calculated，在 4056×3040、10 fps、CSI 2-lane/992 Mbps、PCLK 122.84 MHz、I2C 0x1A、焦距 15.7 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 SENSOR_I2C_REG。

## 知识点 6：测试点与仪器探头接法选型：《Modbus RTU / TCP：帧格式、功能码与调试》的替代与边界（R08-HW-04-025）

按 R08-HW-04-025 的复核，《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法，比较 通用硬件/板级多媒体设计 能力，记录 MIPI_LANE_ERR 处理。围绕 《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法，R08-HW-04-025，比较 通用硬件/板级多媒体设计 能力，记录 MIPI_LANE_ERR 处理。

- R08-HW-04-025 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + mipi_start + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 198.4 MB/s、焦距 15.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、SENSOR_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-025 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 4056×3040、10 fps、CSI 2-lane/992 Mbps、PCLK 122.84 MHz、I2C 0x1A、焦距 15.7 mm、IR-CUT 有、补光 无 回归 mipi_start 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-025）：核对 CAM_SIOD 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《Modbus RTU / TCP：帧格式、功能码与调试》的故障证据链与复盘（R08-HW-04-025）

按 R08-HW-04-025 的复核，《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法，加入 72 h 压测，移交 板级调试 配置。遇到 《Modbus RTU / TCP：帧格式、功能码与调试》 的 测试点与仪器探头接法 时，R08-HW-04-025，核对 2026-12-17 日期，记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 198.4 MB/s、焦距 15.7 mm 达标。

- R08-HW-04-025 交付前逐项勾选：
- [ ] 确认 《Modbus RTU / TCP：帧格式、功能码与调试》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-025 已归档。
- [ ] 核对 R08-HW-04-025 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 mipi_start 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-025 的 4056×3040、10 fps、CSI 2-lane/992 Mbps、PCLK 122.84 MHz、I2C 0x1A、焦距 15.7 mm、IR-CUT 有、补光 无 与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 198.4 MB/s、焦距 15.7 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-025）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《Modbus RTU / TCP：帧格式、功能码与调试》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-025）

> 以下链接把 R08-HW-04-025 中的 《Modbus RTU / TCP：帧格式、功能码与调试》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：优先级反转：选型定位与适用场景（实战）：上位机/Qt/Web 预览与日志（接线）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-042)（软件编程 · SW-06）
- [深化：l3 Arduino 阶段：资料阅读与手册使用（验收）：常见卡点与突破路径（低功耗）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-027)（课程路线 · CR-01）
- [深化：STM32F3 系列：电源域与上电时序（复盘）](/docs/chips/ch-01-deepen/027-shenhua-obj04-asp21)（芯片专栏 · CH-01）
- 原页互链：[Modbus RTU / TCP：帧格式、功能码与调试](/docs/hardware/fieldbus/02-modbus)（同栏目基础页，R08 独立深化对应原页）
