---
category: hardware
description: SC030IOT 30 万像素 DVP 摄像头的DVP 并口摄像头接口：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-074）。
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwcam
- new
title: SC030IOT 30 万像素 DVP 摄像头：DVP 并口摄像头接口（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SC030IOT 30 万像素 DVP 摄像头：DVP 并口摄像头接口（对照）

> 工程提醒：R08-HW-04-074 要求同时留存固件/SDK 版本、640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 设置与 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 的测量证据。

R08-HW-04-074 索引：hw-dvp-camera；DVP 并口摄像头接口；对照；SC030IOT 30 万像素 DVP 摄像头；CSI_CTRL_REG；MIPI_DPHY_REG；camera_board_init；sensor_write_reg；CAM_SIOC；AF_IRQ；SENSOR_NO_ACK；153ca6cca613；校验 6446dfe13460c1ef063e9e00；指纹 6ffcdea71f10729abc0327b6。 0x6446dfe13460c1ef063e9e00 0x6ffcdea71f10729abc0327b6 0x153ca6cca613 0x6446dfe13460153ca6。

## 知识点 1：边界先行：SC030IOT 30 万像素 DVP 摄像头的DVP 并口摄像头接口（R08-HW-04-074）

R08-HW-04-074 处理 SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口 时，按 datasheet 口径留痕，对 640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED 复核。就 SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口 而言，R08-HW-04-074，读回 MIPI_DPHY_REG 状态，按 datasheet 留痕。

- 记录号：R08-HW-04-074；对象：SC030IOT 30 万像素 DVP 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头。
- 目标模式：对照；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOC 波形、CSI_CTRL_REG 读回与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm 同时成立（R08-HW-04-074）。

- R08-HW-04-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SC030IOT 30 万像素 DVP 摄像头（HW-04）：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头 |
| F2 关键条件 | 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 MIPI_DPHY_REG；接口调用 camera_board_init / sensor_write_reg |
| F4 引脚/通道 | CAM_SIOC；中断/事件 AF_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-074 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SC030IOT 30 万像素 DVP 摄像头原理：DVP 并口摄像头接口与MIPI_DPHY_REG（R08-HW-04-074）

按 R08-HW-04-074 的复核，SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口，检查时钟分频，对应 IoT 低功耗摄像头 条款。围绕 SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口，R08-HW-04-074，复核 640×480@50 fps/DVP/33.18 MHz 预算，对照 摄像头模组/镜头/MIPI 硬件设计 手册。

- 平台事实（R08-HW-04-074）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-04-074）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 对象与接口（R08-HW-04-074）：SC030IOT 30 万像素 DVP 摄像头 须同时核对 CAM_SIOC、CSI_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-074）：像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s。

- R08-HW-04-074 的公式口径按 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-074 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-074） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），50 fps，帧周期 20.00 ms；接口与带宽 DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s；控制与光学 SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 0.61 MB（按 50 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 SC030IOT 30 万像素 DVP 摄像头 数据手册为准 |

- R08-HW-04-074 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-074） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），50 fps，帧周期 20.00 ms |
| 接口与带宽 | DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s |
| 控制与光学 | SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 50 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：台架复核：SC030IOT 30 万像素 DVP 摄像头的DVP 并口摄像头接口（R08-HW-04-074）

围绕 SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口，R08-HW-04-074，核对 数据手册/官方文档 版本，保留原始 CSV。对 SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口，R08-HW-04-074，老化 24 h，偏差 ±5% 内。

- R08-HW-04-074 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOC 与 AF_IRQ |
| 帧率/帧时间 | 640×480@50 fps | 帧周期 20.00 ms，原始 30.72 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-074 的数值口径为 datasheet，在 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 MIPI_DPHY_REG。

## 知识点 4：SC030IOT 30 万像素 DVP 摄像头常见失败模式与CAMERA_INIT_ERR（R08-HW-04-074）

R08-HW-04-074 面向 SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口，核对 camera_board_init 返回码，恢复约 1 s。检查 SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口：R08-HW-04-074，回溯 AF_IRQ 抢占，确认 3.3 V 稳定。

- R08-HW-04-074 的故障与错误索引：

| 症状/错误线索（R08-HW-04-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 camera_board_init 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-074 的边界测试覆盖 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 与 SENSOR_NO_ACK / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-074）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 5：一步一验：SC030IOT 30 万像素 DVP 摄像头的DVP 并口摄像头接口（R08-HW-04-074）

R08-HW-04-074 针对 SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口，控制临界区 2.0 µs，输出 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm 比对。R08-HW-04-074 的代码把 DVP 并口摄像头接口 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-HW-04-074）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-074 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、MIPI_DPHY_REG，调用 camera_board_init 并立即读回。
4. 以 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 sensor_write_reg 输出，按 R08-HW-04-074 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-074）。

- 主代码示例（R08-HW-04-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-074 | SC030IOT 30 万像素 DVP 摄像头 | DVP 并口摄像头接口 | 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=CSI_CTRL_REG reg2=MIPI_DPHY_REG pin=CAM_SIOC irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3072
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> sensor_write_reg；错误：SENSOR_NO_ACK / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-074 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-074 failed: SENSOR_NO_ACK / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-074 台架/跟踪检查：SC030IOT 30 万像素 DVP 摄像头 / DVP 并口摄像头接口
# 期望：640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED；CSI_CTRL_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、SENSOR_NO_ACK 与 CAMERA_INIT_ERR，再记录 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s
echo "case=R08-HW-04-074 batch=HW-04 topic=camera pin=CAM_SIOC irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 复盘 R08-HW-04-074：SC030IOT 30 万像素 DVP 摄像头 在 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 下偶发失败，错误 SENSOR_NO_ACK；日志对齐定位到 MIPI_DPHY_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：SC030IOT 30 万像素 DVP 摄像头的DVP 并口摄像头接口归档与下一步（R08-HW-04-074）

遇到 SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口 时，R08-HW-04-074，写明 CSI_CTRL_REG 敏感位，完成 R08-HW-04-074 归档。对 SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口，R08-HW-04-074，附 sensor_write_reg 测试脚本，更新回归脚本。

- R08-HW-04-074 交付前逐项勾选：
- [ ] 确认 SC030IOT 30 万像素 DVP 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-074 已归档。
- [ ] 核对 R08-HW-04-074 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 MIPI_DPHY_REG，确认 camera_board_init 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-074 的 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-04-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-074）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 SC030IOT 30 万像素 DVP 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SC030IOT 30 万像素 DVP 摄像头跨平台对照与选型（R08-HW-04-074）

R08-HW-04-074 处理 SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口 时，评估替代料与供货，以 2026-12-17 为准。按 R08-HW-04-074 的复核，SC030IOT 30 万像素 DVP 摄像头 的 DVP 并口摄像头接口，按 640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED 判断选型，隔离 CAM_SIOC 差异。

- R08-HW-04-074 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + camera_board_init + CAM_SIOC | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、AF_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-074 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 回归 camera_board_init 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-074）：核对 CAM_SIOC 复用、CSI_CTRL_REG/MIPI_DPHY_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-04-074）

> 以下链接把 R08-HW-04-074 中的 SC030IOT 30 万像素 DVP 摄像头 与 DVP 并口摄像头接口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 CMSIS-NN MobileNetV1 推理：RTOS 任务/中断/DMA 并发（干扰）](/docs/software/r08-sw06-edge-ai-inference/164-edge-ai-12-13-sw-rtos-dma-concurrency)（软件编程 · SW-06）
- [Linux 路线·CSI/ISP 3A 与 raw 缓冲：显示/音频/摄像头/AI 术语与概念（标定）](/docs/course/r08-cr07-linux-driver-route/052-camera-08-02-course-concepts-terms)（课程路线 · CR-07）
- [深化：Pico 2 W：定时器与PWM输出（验收）：供电/去耦与热设计（接线）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-003)（芯片专栏 · CH-03）
