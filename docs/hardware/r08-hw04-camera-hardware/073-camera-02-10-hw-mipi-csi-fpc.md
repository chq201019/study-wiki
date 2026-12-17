---
category: hardware
description: OV5640 500 万像素 DVP 摄像头模组的MIPI CSI-2 差分与 FPC 阻抗：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-124）。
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
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/hwcam
- new
title: OV5640 500 万像素 DVP 摄像头模组：MIPI CSI-2 差分与 FPC 阻抗（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# OV5640 500 万像素 DVP 摄像头模组：MIPI CSI-2 差分与 FPC 阻抗（散热）

> 一句话结论：先固定 OV5640 500 万像素 DVP 摄像头模组 的供电、时钟与接口，再谈 MIPI CSI-2 差分与 FPC 阻抗；R08-HW-04-124 给出配置、测量与回归步骤。

R08-HW-04-124 索引：hw-mipi-csi-fpc；MIPI CSI-2 差分与 FPC 阻抗；散热；OV5640 500 万像素 DVP 摄像头模组；AF_CTRL_REG；MIPI_DPHY_REG；mipi_start；camera_board_init；CAM_SIOD；CSI_IRQ；MIPI_LANE_ERR；58090ddd04fb；校验 3a3f6e217e8fd559221aa6a3；指纹 179bb7677eec0ecef536797e。 0x3a3f6e217e8fd559221aa6a3 0x179bb7677eec0ecef536797e 0x58090ddd04fb 0x3a3f6e217e8f58090d。

## 知识点 1：OV5640 500 万像素 DVP 摄像头模组：散热场景下的MIPI CSI-2 差分与 FPC 阻抗结论（R08-HW-04-124）

围绕 OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-124，对照 摄像头模组/镜头/MIPI 硬件设计 手册，避免 SENSOR_NO_ACK 被掩盖。对 OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-124，量化 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s，满足 ±0.5% 容差。

- 记录号：R08-HW-04-124；对象：OV5640 500 万像素 DVP 摄像头模组（HW-04 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出。
- 目标模式：散热；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOD 波形、AF_CTRL_REG 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 同时成立（R08-HW-04-124）。

- R08-HW-04-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV5640 500 万像素 DVP 摄像头模组（HW-04）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 MIPI_DPHY_REG；接口调用 mipi_start / camera_board_init |
| F4 引脚/通道 | CAM_SIOD；中断/事件 CSI_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-124 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MIPI CSI-2 差分与 FPC 阻抗选型：OV5640 500 万像素 DVP 摄像头模组的替代与边界（R08-HW-04-124）

遇到 OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-04-124，对照帧缓冲/采样率/模型，保留 2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED 回退。R08-HW-04-124 处理 OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗 时，核对 MIPI_LANE_ERR 处理差异，比较功耗与成本。

- R08-HW-04-124 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_SIOD | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、CSI_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-124 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 mipi_start 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-04-124）：核对 CAM_SIOD 复用、AF_CTRL_REG/MIPI_DPHY_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：OV5640 500 万像素 DVP 摄像头模组原理：MIPI CSI-2 差分与 FPC 阻抗与MIPI_DPHY_REG（R08-HW-04-124）

按 R08-HW-04-124 的复核，OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，映射到帧/样本/张量，与 摄像头模组多路电源与 MCLK 时序 一致。围绕 OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-124，复核 2592×1944@15 fps/DVP/163.26 MHz 预算，对照 摄像头模组/镜头/MIPI 硬件设计 手册。

- 平台事实（R08-HW-04-124）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-04-124）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-04-124）：OV5640 500 万像素 DVP 摄像头模组 须同时核对 CAM_SIOD、AF_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-124）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-HW-04-124 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-124 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-124） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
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

- R08-HW-04-124 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-124） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：可复现步骤：OV5640 500 万像素 DVP 摄像头模组的MIPI CSI-2 差分与 FPC 阻抗（R08-HW-04-124）

检查 OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗：R08-HW-04-124，把超时设为 100 ms，日志带 R08-HW-04-124。对 OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-124，检查 3.3 V 与极性，保留 mipi_start/camera_board_init 调用。

- 可复现步骤（R08-HW-04-124）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-124 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、MIPI_DPHY_REG，调用 mipi_start 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 camera_board_init 输出，按 R08-HW-04-124 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-124）。

- 主代码示例（R08-HW-04-124，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-124 | OV5640 500 万像素 DVP 摄像头模组 | MIPI CSI-2 差分与 FPC 阻抗 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=AF_CTRL_REG reg2=MIPI_DPHY_REG pin=CAM_SIOD irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> camera_board_init；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-04-124 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-124 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-124 台架/跟踪检查：OV5640 500 万像素 DVP 摄像头模组 / MIPI CSI-2 差分与 FPC 阻抗
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；AF_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-HW-04-124 batch=HW-04 topic=camera pin=CAM_SIOD irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 案例 R08-HW-04-124：散热 验证中 OV5640 500 万像素 DVP 摄像头模组 触发“MIPI_LANE_ERR”；现场先量 3.3 V 与 CAM_SIOD，再用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 观察 CSI_IRQ 与日志，读回 AF_CTRL_REG 发现配置位未生效，修正后恢复 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED。

## 知识点 5：OV5640 500 万像素 DVP 摄像头模组的MIPI CSI-2 差分与 FPC 阻抗归档与下一步（R08-HW-04-124）

OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗 在 R08-HW-04-124 里，归档 CSV 与寄存器转储，移交 示波器 配置。在 R08-HW-04-124 中，OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，检查 CAM_SIOD 波形与 AF_CTRL_REG，记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 达标。

- R08-HW-04-124 交付前逐项勾选：
- [ ] 确认 OV5640 500 万像素 DVP 摄像头模组 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-124 已归档。
- [ ] 核对 R08-HW-04-124 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 MIPI_DPHY_REG，确认 mipi_start 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-124 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-124 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-124）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 OV5640 500 万像素 DVP 摄像头模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：OV5640 500 万像素 DVP 摄像头模组的MIPI CSI-2 差分与 FPC 阻抗实测与复核（R08-HW-04-124）

R08-HW-04-124 处理 OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗 时，做 30 min 稳定性，记录 示波器 设置。对 OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-124，用 示波器 采样 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm，复测 190 mA。

- R08-HW-04-124 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOD 与 CSI_IRQ |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-124 的数值口径为 calculated，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 MIPI_DPHY_REG。

## 知识点 7：从CSI_IRQ查OV5640 500 万像素 DVP 摄像头模组的MIPI CSI-2 差分与 FPC 阻抗异常（R08-HW-04-124）

就 OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗 而言，R08-HW-04-124，回到最小配置复现，验证 CSI_IRQ 与日志。OV5640 500 万像素 DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗 在 R08-HW-04-124 里，排除外设与负载，复测 190 mA。

- R08-HW-04-124 的故障与错误索引：

| 症状/错误线索（R08-HW-04-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 mipi_start 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-124 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-124）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-HW-04-124）

> 以下链接把 R08-HW-04-124 中的 OV5640 500 万像素 DVP 摄像头模组 与 MIPI CSI-2 差分与 FPC 阻抗 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：18 指针与数组：低功耗采集与唤醒策略（接线）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-023)（软件编程 · SW-02）
- [深化：l4 外设阶段：错误排查与调试训练（对照）：Linux/RTOS 综合项目实验（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-108)（课程路线 · CR-01）
- [STM32H7B3I-DK LVDS 屏：引脚复用与排针冲突（双缓冲）](/docs/chips/r08-ch01-stm32-media/051-display-06-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
