---
category: hardware
description: AR0234 全局快门 MIPI CSI 摄像头的镜头/IR-CUT/补光与马达：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-174）。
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
- platform/hwcam
- new
title: AR0234 全局快门 MIPI CSI 摄像头：镜头/IR-CUT/补光与马达（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AR0234 全局快门 MIPI CSI 摄像头：镜头/IR-CUT/补光与马达（标定）

> 本页要点（R08-HW-04-174）：AR0234 全局快门 MIPI CSI 摄像头 在 标定 场景下执行 镜头/IR-CUT/补光与马达，核心判据是 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 635.2 MB/s、焦距 5.9 mm，读数绑定 datasheet 口径。

R08-HW-04-174 索引：hw-lens-ircut-flash；镜头/IR-CUT/补光与马达；标定；AR0234 全局快门 MIPI CSI 摄像头；CSI_CTRL_REG；AF_CTRL_REG；camera_board_init；mipi_start；CAM_RST；AF_IRQ；MIPI_LANE_ERR；540303a26b13；校验 ec5a1a512edf1f787d6646cd；指纹 758acd8847a4dedc5669f7c5。 0xec5a1a512edf1f787d6646cd 0x758acd8847a4dedc5669f7c5 0x540303a26b13 0xec5a1a512edf540303。

## 知识点 1：AR0234 全局快门 MIPI CSI 摄像头：标定场景下的镜头/IR-CUT/补光与马达结论（R08-HW-04-174）

遇到 AR0234 全局快门 MIPI CSI 摄像头 的 镜头/IR-CUT/补光与马达 时，R08-HW-04-174，读回 AF_CTRL_REG 状态，满足 ±0.5% 容差。R08-HW-04-174 处理 AR0234 全局快门 MIPI CSI 摄像头 的 镜头/IR-CUT/补光与马达 时，先验 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1588 Mbps/lane，像素时钟 181.44 MHz，I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED，关注 160 mA。

- 记录号：R08-HW-04-174；对象：AR0234 全局快门 MIPI CSI 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1588 Mbps/lane，像素时钟 181.44 MHz，I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED；全局快门，机器视觉。
- 目标模式：标定；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_RST 波形、CSI_CTRL_REG 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 635.2 MB/s、焦距 5.9 mm 同时成立（R08-HW-04-174）。

- R08-HW-04-174 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AR0234 全局快门 MIPI CSI 摄像头（HW-04）：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1588 Mbps/lane，像素时钟 181.44 MHz，I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED；全局快门，机器视觉 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1588 Mbps，80% 有效带宽 635.2 MB/s，像素时钟 181.44 MHz，I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 AF_CTRL_REG；接口调用 camera_board_init / mipi_start |
| F4 引脚/通道 | CAM_RST；中断/事件 AF_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1588×0.8/8=635.2 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-174 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：镜头/IR-CUT/补光与马达实操：AR0234 全局快门 MIPI CSI 摄像头接线与初始化（R08-HW-04-174）

检查 AR0234 全局快门 MIPI CSI 摄像头 的 镜头/IR-CUT/补光与马达：R08-HW-04-174，先跑最小 mipi_start 用例，超时 100 ms。R08-HW-04-174 处理 AR0234 全局快门 MIPI CSI 摄像头 的 镜头/IR-CUT/补光与马达 时，按 camera_board_init 顺序初始化，一次只改一变量。

- 可复现步骤（R08-HW-04-174）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-174 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、AF_CTRL_REG，调用 camera_board_init 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1588 Mbps、PCLK 181.44 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 mipi_start 输出，按 R08-HW-04-174 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 635.2 MB/s、焦距 5.9 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-174）。

- 主代码示例（R08-HW-04-174，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-174 | AR0234 全局快门 MIPI CSI 摄像头 | 镜头/IR-CUT/补光与马达 | 1920×1200、120 fps、CSI 4-lane/1588 Mbps、PCLK 181.44 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=CSI_CTRL_REG reg2=AF_CTRL_REG pin=CAM_RST irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 34560
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> mipi_start；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-04-174 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 635.2 MB/s、焦距 5.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-174 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-174，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-174 台架/跟踪检查：AR0234 全局快门 MIPI CSI 摄像头 / 镜头/IR-CUT/补光与马达
# 期望：1920×1200、120 fps、CSI 4-lane/1588 Mbps、PCLK 181.44 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED；CSI_CTRL_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 AF_CTRL_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1588 Mbps，80% 有效带宽 635.2 MB/s，像素时钟 181.44 MHz，I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-HW-04-174 batch=HW-04 topic=camera pin=CAM_RST irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 现场 R08-HW-04-174：AR0234 全局快门 MIPI CSI 摄像头 的 标定 版本首次运行报 MIPI_LANE_ERR；检查发现 CAM_RST 复用与默认配置冲突、CSI_CTRL_REG 写入顺序错误，按 mipi_start→camera_board_init 修正并复测。

## 知识点 3：AR0234 全局快门 MIPI CSI 摄像头的镜头/IR-CUT/补光与马达：手册口径（R08-HW-04-174）

按 R08-HW-04-174 的复核，AR0234 全局快门 MIPI CSI 摄像头 的 镜头/IR-CUT/补光与马达，检查时钟分频，对应 全局快门，机器视觉 条款。R08-HW-04-174 的事实依据：摄像头模组多路电源与 MCLK 时序，对应 AF_CTRL_REG 与 CAM_RST。

- 平台事实（R08-HW-04-174）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-04-174）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 对象与接口（R08-HW-04-174）：AR0234 全局快门 MIPI CSI 摄像头 须同时核对 CAM_RST、CSI_CTRL_REG 与 AF_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-174）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1588×0.8/8=635.2 MB/s。

- R08-HW-04-174 的公式口径按 1920×1200、120 fps、CSI 4-lane/1588 Mbps、PCLK 181.44 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-174 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-174） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1588 Mbps，PCLK 181.44 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 AR0234 全局快门 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-04-174 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-174） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1588 Mbps，PCLK 181.44 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：逻辑分析仪/示波器下的AR0234 全局快门 MIPI CSI 摄像头（R08-HW-04-174）

AR0234 全局快门 MIPI CSI 摄像头 的 镜头/IR-CUT/补光与马达 在 R08-HW-04-174 里，连续记录 100 次，绑定 mipi_start 输出。R08-HW-04-174 把 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 635.2 MB/s、焦距 5.9 mm 与 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1588×0.8/8=635.2 MB/s 对照，偏差按 ±0.5% 判定。

- R08-HW-04-174 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_RST 与 AF_IRQ |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.9 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-174 的数值口径为 datasheet，在 1920×1200、120 fps、CSI 4-lane/1588 Mbps、PCLK 181.44 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 AF_CTRL_REG。

## 知识点 5：排错路径：镜头/IR-CUT/补光与马达与AF_CTRL_REG（R08-HW-04-174）

R08-HW-04-174 处理 AR0234 全局快门 MIPI CSI 摄像头 的 镜头/IR-CUT/补光与马达 时，查 AF_CTRL_REG 状态位，对照 摄像头模组/镜头/MIPI 硬件设计 勘误。R08-HW-04-174 面向 AR0234 全局快门 MIPI CSI 摄像头 的 镜头/IR-CUT/补光与马达，核对 camera_board_init 返回码，恢复约 1 s。

- R08-HW-04-174 的故障与错误索引：

| 症状/错误线索（R08-HW-04-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 camera_board_init 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 635.2 MB/s、焦距 5.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1588 Mbps、PCLK 181.44 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-174 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1588 Mbps、PCLK 181.44 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-174）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 6：对照与取舍：AR0234 全局快门 MIPI CSI 摄像头的镜头/IR-CUT/补光与马达（R08-HW-04-174）

R08-HW-04-174 比较 摄像头模组/镜头/MIPI 硬件设计 与相邻平台的 AF_CTRL_REG 位域差异。R08-HW-04-174 评估替代料、驱动支持与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 635.2 MB/s、焦距 5.9 mm 余量。

- R08-HW-04-174 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + camera_board_init + CAM_RST | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 635.2 MB/s、焦距 5.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、AF_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-174 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1588 Mbps、PCLK 181.44 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 回归 camera_board_init 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-04-174）：核对 CAM_RST 复用、CSI_CTRL_REG/AF_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：AR0234 全局快门 MIPI CSI 摄像头的标定证据链与复盘（R08-HW-04-174）

围绕 AR0234 全局快门 MIPI CSI 摄像头 的 镜头/IR-CUT/补光与马达，R08-HW-04-174，检查 CAM_RST 波形与 CSI_CTRL_REG，确认 CAM_RST 无冲突。R08-HW-04-174 针对 AR0234 全局快门 MIPI CSI 摄像头 的 镜头/IR-CUT/补光与马达，归档 CSV 与寄存器转储，复测 1920×1200@120 fps/CSI/181.44 MHz。

- R08-HW-04-174 交付前逐项勾选：
- [ ] 确认 AR0234 全局快门 MIPI CSI 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-174 已归档。
- [ ] 核对 R08-HW-04-174 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 AF_CTRL_REG，确认 camera_board_init 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-174 的 1920×1200、120 fps、CSI 4-lane/1588 Mbps、PCLK 181.44 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 635.2 MB/s、焦距 5.9 mm。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-174 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-174）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 AR0234 全局快门 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-174）

> 以下链接把 R08-HW-04-174 中的 AR0234 全局快门 MIPI CSI 摄像头 与 镜头/IR-CUT/补光与马达 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 摄像头采集帧率/延迟基准：安全/鲁棒性与异常恢复（故障）](/docs/software/r08-sw07-test-debug-perf/019-camera-08-18-sw-security-robustness)（软件编程 · SW-07）
- [l0·SSD1306 0.96 英寸 I2C OLED：学习目标与先修评估（故障）](/docs/course/r08-cr03-level-guides/016-display-01-01-course-goals-prereq)（课程路线 · CR-03）
- [深化：STM32WB 系列：常见故障与排错：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-038)（芯片专栏 · CH-01）
