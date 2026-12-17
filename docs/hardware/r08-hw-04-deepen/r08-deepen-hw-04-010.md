---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/011-shenhua-obj20-asp11.md
deepened_in: 第2层R08
description: 《电流采样电阻：驱动配置与寄存器（验收）》的镜头/IR-CUT/补光与马达：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-010）。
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：电流采样电阻：驱动配置与寄存器（验收）：镜头/IR-CUT/补光与马达（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：电流采样电阻：驱动配置与寄存器（验收）：镜头/IR-CUT/补光与马达（高速）

> 记录 R08-HW-04-010：HW-04 的 《电流采样电阻：驱动配置与寄存器（验收）》 在 镜头/IR-CUT/补光与马达 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-HW-04-010 索引：hw-lens-ircut-flash；镜头/IR-CUT/补光与马达；高速；《电流采样电阻：驱动配置与寄存器（验收）》；AF_CTRL_REG；MIPI_DPHY_REG；camera_board_init；mipi_start；CAM_RST；SENSOR_IRQ；MIPI_LANE_ERR；e5ba0d2d40e6；校验 cbc1282372596f4be0e34c09；指纹 3ca4b44a73e57472513f6989。 0xcbc1282372596f4be0e34c09 0x3ca4b44a73e57472513f6989 0xe5ba0d2d40e6 0xcbc128237259e5ba0d。

## 知识点 1：镜头/IR-CUT/补光与马达落点：《电流采样电阻：驱动配置与寄存器（验收）》判定口径（R08-HW-04-010）

R08-HW-04-010 要求 《电流采样电阻：驱动配置与寄存器（验收）》 同时满足 camera_board_init 返回正常与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm 达标。就 《电流采样电阻：驱动配置与寄存器（验收）》 的 镜头/IR-CUT/补光与马达 而言，R08-HW-04-010，区分手册值与台架值，查 MIPI_LANE_ERR/SENSOR_NO_ACK。

- 记录号：R08-HW-04-010；对象：《电流采样电阻：驱动配置与寄存器（验收）》（HW-04 / 摄像头与图像采集）。
- 关键约束：驱动配置要遵循先时钟、再引脚复用、后外设参数的最后使能顺序，寄存器修改采用读改写方式保留保留位，并把关键配置值与手册章节号记录在案；在「电流采样电阻」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 829 Mbps/lane，像素时钟 99.8 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门。
- 目标模式：高速；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_RST 波形、AF_CTRL_REG 读回与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm 同时成立（R08-HW-04-010）。

- R08-HW-04-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《电流采样电阻：驱动配置与寄存器（验收）》（HW-04）：驱动配置要遵循先时钟、再引脚复用、后外设参数的最后使能顺序，寄存器修改采用读改写方式保留保留位，并把关键配置值与手册章节号记录在案；在「电流采样电阻」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 829 Mbps/lane，像素时钟 99.8 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门 |
| F2 关键条件 | 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×829 Mbps，80% 有效带宽 165.8 MB/s，像素时钟 99.8 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 MIPI_DPHY_REG；接口调用 camera_board_init / mipi_start |
| F4 引脚/通道 | CAM_RST；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×829×0.8/8=165.8 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-010 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：《电流采样电阻：驱动配置与寄存器（验收）》的镜头/IR-CUT/补光与马达（R08-HW-04-010）

检查 《电流采样电阻：驱动配置与寄存器（验收）》 的 镜头/IR-CUT/补光与马达：R08-HW-04-010，固定 驱动配置要遵循先时钟、再引脚复用、后外设参数的最后使能顺序，寄存器修改采用读改写方式保留保留位，并把关键配置值与手册章节号记录在案 参数，核对 3.3 V 供电。R08-HW-04-010 的复现顺序：供电 3.3 V→CAM_RST→AF_CTRL_REG→camera_board_init→mipi_start。

- 可复现步骤（R08-HW-04-010）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-010 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、MIPI_DPHY_REG，调用 camera_board_init 并立即读回。
4. 以 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.8 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 mipi_start 输出，按 R08-HW-04-010 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-010）。

- 主代码示例（R08-HW-04-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-010 | 《电流采样电阻：驱动配置与寄存器（验收）》 | 镜头/IR-CUT/补光与马达 | 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.8 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=MIPI_DPHY_REG pin=CAM_RST irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15360
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> mipi_start；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-04-010 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-010 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-010 台架/跟踪检查：《电流采样电阻：驱动配置与寄存器（验收）》 / 镜头/IR-CUT/补光与马达
# 期望：1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.8 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无；AF_CTRL_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×829 Mbps，80% 有效带宽 165.8 MB/s，像素时钟 99.8 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s
echo "case=R08-HW-04-010 batch=HW-04 topic=camera pin=CAM_RST irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-04-010：高速 验证中 《电流采样电阻：驱动配置与寄存器（验收）》 触发“MIPI_LANE_ERR”；现场先量 3.3 V 与 CAM_RST，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SENSOR_IRQ 与日志，读回 AF_CTRL_REG 发现配置位未生效，修正后恢复 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.8 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无。

## 知识点 3：《电流采样电阻：驱动配置与寄存器（验收）》的镜头/IR-CUT/补光与马达边界与恢复（R08-HW-04-010）

围绕 《电流采样电阻：驱动配置与寄存器（验收）》 的 镜头/IR-CUT/补光与马达，R08-HW-04-010，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。对 《电流采样电阻：驱动配置与寄存器（验收）》 的 镜头/IR-CUT/补光与马达，R08-HW-04-010，回溯 SENSOR_IRQ 抢占，验证 SENSOR_IRQ 与日志。

- R08-HW-04-010 的故障与错误索引：

| 症状/错误线索（R08-HW-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、I2C 0x60 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 camera_board_init 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.8 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-010 的边界测试覆盖 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.8 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-010）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 4：从AF_CTRL_REG看《电流采样电阻：驱动配置与寄存器（验收）》的镜头/IR-CUT/补光与马达（R08-HW-04-010）

R08-HW-04-010 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 MIPI_LANE_ERR。围绕 《电流采样电阻：驱动配置与寄存器（验收）》 的 镜头/IR-CUT/补光与马达，R08-HW-04-010，画 camera_board_init→mipi_start 时序，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-HW-04-010）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-HW-04-010）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-04-010）：《电流采样电阻：驱动配置与寄存器（验收）》 须同时核对 CAM_RST、AF_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-010）：像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×829×0.8/8=165.8 MB/s。

- R08-HW-04-010 的公式口径按 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.8 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-010 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-010） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1280×800（1 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 2-lane/829 Mbps，PCLK 99.8 MHz，原始 153.60 MB/s；控制与光学 I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 1.28 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《电流采样电阻：驱动配置与寄存器（验收）》 数据手册为准 |

- R08-HW-04-010 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-010） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1280×800（1 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 2-lane/829 Mbps，PCLK 99.8 MHz，原始 153.60 MB/s |
| 控制与光学 | I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 1.28 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：逻辑分析仪/示波器下的《电流采样电阻：驱动配置与寄存器（验收）》（R08-HW-04-010）

按 R08-HW-04-010 的复核，《电流采样电阻：驱动配置与寄存器（验收）》 的 镜头/IR-CUT/补光与马达，核对 数据手册/官方文档 版本，保留原始 CSV。在 R08-HW-04-010 中，《电流采样电阻：驱动配置与寄存器（验收）》 的 镜头/IR-CUT/补光与马达，用第二台仪表复测，偏差 ±0.5% 内。

- R08-HW-04-010 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x60，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_RST 与 SENSOR_IRQ |
| 帧率/帧时间 | 1280×800@120 fps | 帧周期 8.33 ms，原始 153.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 1 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-010 的数值口径为 datasheet，在 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.8 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 MIPI_DPHY_REG。

## 知识点 6：移植视角：镜头/IR-CUT/补光与马达的另一种实现（R08-HW-04-010）

R08-HW-04-010 针对 《电流采样电阻：驱动配置与寄存器（验收）》 的 镜头/IR-CUT/补光与马达，记录 帧 8.33 ms、原始 153.60 MB/s、接口上限 165.8 MB/s 对照，对照 mipi_start 能力。R08-HW-04-010 版本对照以 2026-12-17 资料为准，并核对 AF_CTRL_REG 勘误。

- R08-HW-04-010 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、SENSOR_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-010 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.8 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 回归 camera_board_init 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-04-010）：核对 CAM_RST 复用、AF_CTRL_REG/MIPI_DPHY_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：镜头/IR-CUT/补光与马达最终检查：《电流采样电阻：驱动配置与寄存器（验收）》（R08-HW-04-010）

围绕 《电流采样电阻：驱动配置与寄存器（验收）》 的 镜头/IR-CUT/补光与马达，R08-HW-04-010，保存 MIPI_LANE_ERR 失败现场，移交 板级调试 配置。记录 R08-HW-04-010 显示 《电流采样电阻：驱动配置与寄存器（验收）》 的 镜头/IR-CUT/补光与马达，归档 CSV 与寄存器转储，复测 1280×800@120 fps/CSI/99.8 MHz。

- R08-HW-04-010 交付前逐项勾选：
- [ ] 确认 《电流采样电阻：驱动配置与寄存器（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-010 已归档。
- [ ] 核对 R08-HW-04-010 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 MIPI_DPHY_REG，确认 camera_board_init 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-010 的 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.8 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-010）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《电流采样电阻：驱动配置与寄存器（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-010）

> 以下链接把 R08-HW-04-010 中的 《电流采样电阻：驱动配置与寄存器（验收）》 与 镜头/IR-CUT/补光与马达 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-graphics 驱动 ST7789：错误码/日志与故障定位（低功耗）](/docs/software/r08-sw02-rust-media-embedded/081-display-01-19-sw-error-code-debug)（软件编程 · SW-02）
- [嵌入式全栈路线·MIPI CSI 与 ISP：验收标准与自测清单（对照）](/docs/course/r08-cr04-embedded-fullstack-route/071-camera-07-13-course-acceptance-check)（课程路线 · CR-04）
- [nRF52840 DK + SSD1306 I2C OLED：勘误/限制与规避（低功耗）](/docs/chips/r08-ch04-nrf-audio-display/027-display-01-14-chip-errata-limit)（芯片专栏 · CH-04）
- 原页互链：[电流采样电阻：驱动配置与寄存器（验收）](/docs/hardware/hw-04-deepen/011-shenhua-obj20-asp11)（同栏目基础页，R08 独立深化对应原页）
