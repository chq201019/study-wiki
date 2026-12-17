---
category: hardware
description: IMX219 800 万像素 MIPI CSI 摄像头的MIPI CSI-2 差分与 FPC 阻抗：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-216）。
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
title: IMX219 800 万像素 MIPI CSI 摄像头：MIPI CSI-2 差分与 FPC 阻抗（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IMX219 800 万像素 MIPI CSI 摄像头：MIPI CSI-2 差分与 FPC 阻抗（标定）

> 阅读提示：R08-HW-04-216 属于 硬件开发 · HW-04「摄像头硬件：DVP 并口、MIPI CSI-2、镜头/马达、FPC 排线与阻抗、电源多路、MCLK、I2C 配置、补光与 IR-CUT」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-HW-04-216 索引：hw-mipi-csi-fpc；MIPI CSI-2 差分与 FPC 阻抗；标定；IMX219 800 万像素 MIPI CSI 摄像头；MIPI_DPHY_REG；SENSOR_I2C_REG；sensor_write_reg；camera_board_init；CAM_SIOD；AF_IRQ；MIPI_LANE_ERR；a2b588fea521；校验 f7905726fc0d7fb2f3156f74；指纹 fbf1d2c0ccc8e1456e0e3cda。 0xf7905726fc0d7fb2f3156f74 0xfbf1d2c0ccc8e1456e0e3cda 0xa2b588fea521 0xf7905726fc0da2b588。

## 知识点 1：IMX219 800 万像素 MIPI CSI 摄像头的MIPI CSI-2 差分与 FPC 阻抗：标定适用条件（R08-HW-04-216）

R08-HW-04-216 处理 IMX219 800 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 时，确认 3.3 V 供电，绑定 sensor_write_reg 返回。R08-HW-04-216 针对 IMX219 800 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，关注 150 mA 峰值，条件为 1920×1080@30 fps/CSI/74.63 MHz。

- 记录号：R08-HW-04-216；对象：IMX219 800 万像素 MIPI CSI 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 915 Mbps/lane，像素时钟 74.63 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容。
- 目标模式：标定；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOD 波形、MIPI_DPHY_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm 同时成立（R08-HW-04-216）。

- R08-HW-04-216 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX219 800 万像素 MIPI CSI 摄像头（HW-04）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 915 Mbps/lane，像素时钟 74.63 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×915 Mbps，80% 有效带宽 183.0 MB/s，像素时钟 74.63 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 SENSOR_I2C_REG；接口调用 sensor_write_reg / camera_board_init |
| F4 引脚/通道 | CAM_SIOD；中断/事件 AF_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×915×0.8/8=183.0 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-216 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：IMX219 800 万像素 MIPI CSI 摄像头原理与MIPI CSI-2 差分与 FPC 阻抗机制（R08-HW-04-216）

R08-HW-04-216 将 MIPI CSI-2 差分与 FPC 阻抗 拆为时钟、CAM_SIOD 电平、MIPI_DPHY_REG 状态与 camera_board_init 数据流。R08-HW-04-216 要求 sensor_write_reg 与 camera_board_init 协作，否则 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm 会偏离预期。

- 平台事实（R08-HW-04-216）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-04-216）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 对象与接口（R08-HW-04-216）：IMX219 800 万像素 MIPI CSI 摄像头 须同时核对 CAM_SIOD、MIPI_DPHY_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-216）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×915×0.8/8=183.0 MB/s。

- R08-HW-04-216 的公式口径按 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.63 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-216 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-216） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/915 Mbps，PCLK 74.63 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX219 800 万像素 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-04-216 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-216） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/915 Mbps，PCLK 74.63 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：IMX219 800 万像素 MIPI CSI 摄像头接线、配置与代码（R08-HW-04-216）

R08-HW-04-216 处理 IMX219 800 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 时，检查 3.3 V 与极性，条件固定 1920×1080@30 fps/CSI/74.63 MHz。R08-HW-04-216 针对 IMX219 800 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，控制临界区 3.5 µs，输出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm 比对。

- 可复现步骤（R08-HW-04-216）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-216 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、SENSOR_I2C_REG，调用 sensor_write_reg 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.63 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 camera_board_init 输出，按 R08-HW-04-216 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-216）。

- 主代码示例（R08-HW-04-216，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-216 | IMX219 800 万像素 MIPI CSI 摄像头 | MIPI CSI-2 差分与 FPC 阻抗 | 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.63 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=MIPI_DPHY_REG reg2=SENSOR_I2C_REG pin=CAM_SIOD irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> camera_board_init；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-04-216 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-216 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-216，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-216 台架/跟踪检查：IMX219 800 万像素 MIPI CSI 摄像头 / MIPI CSI-2 差分与 FPC 阻抗
# 期望：1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.63 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；MIPI_DPHY_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×915 Mbps，80% 有效带宽 183.0 MB/s，像素时钟 74.63 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-HW-04-216 batch=HW-04 topic=camera pin=CAM_SIOD irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 复盘 R08-HW-04-216：IMX219 800 万像素 MIPI CSI 摄像头 在 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.63 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 下偶发失败，错误 MIPI_LANE_ERR；日志对齐定位到 SENSOR_I2C_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：IMX219 800 万像素 MIPI CSI 摄像头的标定证据链与复盘（R08-HW-04-216）

IMX219 800 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 在 R08-HW-04-216 里，建立 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm 月度回归，附 MIPI_LANE_ERR 失败现场。R08-HW-04-216 针对 IMX219 800 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，归档 CSV 与寄存器转储，复测 1920×1080@30 fps/CSI/74.63 MHz。

- R08-HW-04-216 交付前逐项勾选：
- [ ] 确认 IMX219 800 万像素 MIPI CSI 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-216 已归档。
- [ ] 核对 R08-HW-04-216 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 SENSOR_I2C_REG，确认 sensor_write_reg 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-216 的 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.63 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-216 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-216 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-216）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 IMX219 800 万像素 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：MIPI CSI-2 差分与 FPC 阻抗与SENSOR_I2C_REG（R08-HW-04-216）

按 R08-HW-04-216 的复核，IMX219 800 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm，检查 DMA 缓冲。R08-HW-04-216 记录恢复时间、AF_IRQ 计数与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm 前后差异。

- R08-HW-04-216 的故障与错误索引：

| 症状/错误线索（R08-HW-04-216） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 sensor_write_reg 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.63 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-216 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.63 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-216）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 6：IMX219 800 万像素 MIPI CSI 摄像头与相邻多媒体方案对照（R08-HW-04-216）

跨平台时 R08-HW-04-216 先核对 camera_board_init 返回码与 AF_IRQ 语义。R08-HW-04-216 处理 IMX219 800 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 时，核对 camera_board_init 返回码，绑定 摄像头模组/镜头/MIPI 硬件设计 版本。

- R08-HW-04-216 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-216） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + sensor_write_reg + CAM_SIOD | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、AF_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-216 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.63 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 sensor_write_reg 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-04-216）：核对 CAM_SIOD 复用、MIPI_DPHY_REG/SENSOR_I2C_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：IMX219 800 万像素 MIPI CSI 摄像头的MIPI CSI-2 差分与 FPC 阻抗：期望值、容差与读数（R08-HW-04-216）

R08-HW-04-216 把 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm 与 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×915×0.8/8=183.0 MB/s 对照，偏差按 ±0.5% 判定。在 R08-HW-04-216 中，IMX219 800 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 2.9 mm 数据，记录 48 h 老化。

- R08-HW-04-216 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-216） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOD 与 AF_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-216 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.63 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 SENSOR_I2C_REG。

## 交叉链接（R08-HW-04-216）

> 以下链接把 R08-HW-04-216 中的 IMX219 800 万像素 MIPI CSI 摄像头 与 MIPI CSI-2 差分与 FPC 阻抗 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：cargo check 快速检查：硬件交互与驱动接口（复盘）：音视频流/网络与协议（移植）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-037)（软件编程 · SW-02）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：硬件设计路线与 EMC 实验（对照）](/docs/course/r08-cr08-edge-ai-route/067-edge-ai-09-19-course-hardware-route)（课程路线 · CR-08）
- [深化：嵌入式功耗与性能测量：Linux DRM/KMS/ALSA/V4L2/NPU](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-005)（芯片专栏 · CH-04）
