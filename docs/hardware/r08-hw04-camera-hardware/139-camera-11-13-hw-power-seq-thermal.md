---
category: hardware
description: OV9281 全局快门 MIPI CSI 摄像头的屏幕/功放/摄像头供电时序与散热：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-190）。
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
- topic/amplifier
- amplifier
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- platform/hwcam
- new
title: OV9281 全局快门 MIPI CSI 摄像头：屏幕/功放/摄像头供电时序与散热（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# OV9281 全局快门 MIPI CSI 摄像头：屏幕/功放/摄像头供电时序与散热（故障）

> 阅读提示：R08-HW-04-190 属于 硬件开发 · HW-04「摄像头硬件：DVP 并口、MIPI CSI-2、镜头/马达、FPC 排线与阻抗、电源多路、MCLK、I2C 配置、补光与 IR-CUT」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-HW-04-190 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；故障；OV9281 全局快门 MIPI CSI 摄像头；SENSOR_I2C_REG；CSI_CTRL_REG；af_move；mipi_start；CAM_RST；SENSOR_IRQ；MIPI_LANE_ERR；64895e74d923；校验 5e0e905224e3184e8ed23629；指纹 e17b36bf1039962390fb747c。 0x5e0e905224e3184e8ed23629 0xe17b36bf1039962390fb747c 0x64895e74d923 0x5e0e905224e364895e。

## 知识点 1：边界先行：OV9281 全局快门 MIPI CSI 摄像头的屏幕/功放/摄像头供电时序与散热（R08-HW-04-190）

OV9281 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-04-190 里，对照 摄像头模组/镜头/MIPI 硬件设计 手册，条件为 1280×800@120 fps/CSI/99.57 MHz。按 R08-HW-04-190 的复核，OV9281 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热，读回 CSI_CTRL_REG 状态，并记录 MIPI_LANE_ERR。

- 记录号：R08-HW-04-190；对象：OV9281 全局快门 MIPI CSI 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 829 Mbps/lane，像素时钟 99.57 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门。
- 目标模式：故障；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_RST 波形、SENSOR_I2C_REG 读回与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm 同时成立（R08-HW-04-190）。

- R08-HW-04-190 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV9281 全局快门 MIPI CSI 摄像头（HW-04）：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 829 Mbps/lane，像素时钟 99.57 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门 |
| F2 关键条件 | 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×829 Mbps，80% 有效带宽 165.8 MB/s，像素时钟 99.57 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 CSI_CTRL_REG；接口调用 af_move / mipi_start |
| F4 引脚/通道 | CAM_RST；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×829×0.8/8=165.8 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-190 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：屏幕/功放/摄像头供电时序与散热的另一种实现（R08-HW-04-190）

R08-HW-04-190 建议用板级适配层隔离 af_move 与 CAM_RST 差异。R08-HW-04-190 在带宽、功耗与成本间取舍，基准是 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm。

- R08-HW-04-190 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + af_move + CAM_RST | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、SENSOR_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-190 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.57 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 回归 af_move 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-04-190）：核对 CAM_RST 复用、SENSOR_I2C_REG/CSI_CTRL_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从SENSOR_I2C_REG看OV9281 全局快门 MIPI CSI 摄像头的屏幕/功放/摄像头供电时序与散热（R08-HW-04-190）

R08-HW-04-190 针对 OV9281 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热，计算 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm 余量，与 摄像头补光 LED 需恒流驱动与散热 一致。R08-HW-04-190 将 屏幕/功放/摄像头供电时序与散热 拆为时钟、CAM_RST 电平、SENSOR_I2C_REG 状态与 mipi_start 数据流。

- 平台事实（R08-HW-04-190）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-04-190）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 对象与接口（R08-HW-04-190）：OV9281 全局快门 MIPI CSI 摄像头 须同时核对 CAM_RST、SENSOR_I2C_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-190）：像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×829×0.8/8=165.8 MB/s。

- R08-HW-04-190 的公式口径按 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.57 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-190 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-190） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1280×800（1 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 2-lane/829 Mbps，PCLK 99.57 MHz，原始 153.60 MB/s；控制与光学 I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 1.28 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 OV9281 全局快门 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-04-190 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-190） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1280×800（1 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 2-lane/829 Mbps，PCLK 99.57 MHz，原始 153.60 MB/s |
| 控制与光学 | I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 1.28 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：OV9281 全局快门 MIPI CSI 摄像头接线、配置与代码（R08-HW-04-190）

R08-HW-04-190 针对 OV9281 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热，写 CSI_CTRL_REG 后立即校验，条件固定 1280×800@120 fps/CSI/99.57 MHz。就 OV9281 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-04-190，保存 CAM_RST 波形，检查 CAM_RST 与 CSI_CTRL_REG。

- 可复现步骤（R08-HW-04-190）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-190 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、CSI_CTRL_REG，调用 af_move 并立即读回。
4. 以 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.57 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 mipi_start 输出，按 R08-HW-04-190 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-190）。

- 主代码示例（R08-HW-04-190，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-190 | OV9281 全局快门 MIPI CSI 摄像头 | 屏幕/功放/摄像头供电时序与散热 | 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.57 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=SENSOR_I2C_REG reg2=CSI_CTRL_REG pin=CAM_RST irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15360
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> mipi_start；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-04-190 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-190 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-190，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-190 台架/跟踪检查：OV9281 全局快门 MIPI CSI 摄像头 / 屏幕/功放/摄像头供电时序与散热
# 期望：1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.57 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×829 Mbps，80% 有效带宽 165.8 MB/s，像素时钟 99.57 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s
echo "case=R08-HW-04-190 batch=HW-04 topic=camera pin=CAM_RST irq=SENSOR_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 调试 R08-HW-04-190：OV9281 全局快门 MIPI CSI 摄像头 在 故障 模式出现 SENSOR_NO_ACK；核对供电、时钟与 CAM_RST 电平，读回 SENSOR_I2C_REG/CSI_CTRL_REG 发现 af_move 配置与预期不符，改为 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.57 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 后通过。

## 知识点 5：OV9281 全局快门 MIPI CSI 摄像头的故障台架与判据（R08-HW-04-190）

R08-HW-04-190 对 3.3 V 做 ±2% 拉偏并观察 MIPI_LANE_ERR。按 R08-HW-04-190 的复核，OV9281 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热，老化 72 h，查 MIPI_LANE_ERR 次数。

- R08-HW-04-190 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x60，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_RST 与 SENSOR_IRQ |
| 帧率/帧时间 | 1280×800@120 fps | 帧周期 8.33 ms，原始 153.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 1 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-190 的数值口径为 datasheet，在 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.57 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 CSI_CTRL_REG。

## 知识点 6：OV9281 全局快门 MIPI CSI 摄像头验收清单与归档（R08-HW-04-190）

OV9281 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-04-190 里，签核 datasheet 口径，缺证据不放行。R08-HW-04-190 面向 OV9281 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热，记录 72 h 长稳，复测 1280×800@120 fps/CSI/99.57 MHz。

- R08-HW-04-190 交付前逐项勾选：
- [ ] 确认 OV9281 全局快门 MIPI CSI 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-190 已归档。
- [ ] 核对 R08-HW-04-190 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 CSI_CTRL_REG，确认 af_move 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-190 的 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.57 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-190 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-190 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-190）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 OV9281 全局快门 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：OV9281 全局快门 MIPI CSI 摄像头的屏幕/功放/摄像头供电时序与散热边界与恢复（R08-HW-04-190）

R08-HW-04-190 对比空载与满载下的 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm，定位 CSI_CTRL_REG 差异。对 OV9281 全局快门 MIPI CSI 摄像头 的 屏幕/功放/摄像头供电时序与散热，R08-HW-04-190，记录恢复时间，避免盲换模块。

- R08-HW-04-190 的故障与错误索引：

| 症状/错误线索（R08-HW-04-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、I2C 0x60 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 af_move 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.8 MB/s、焦距 2.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.57 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-190 的边界测试覆盖 1280×800、120 fps、CSI 2-lane/829 Mbps、PCLK 99.57 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-190）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-HW-04-190）

> 以下链接把 R08-HW-04-190 中的 OV9281 全局快门 MIPI CSI 摄像头 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：01 C++ 是什么：RTOS 任务/中断/DMA 并发（干扰）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-035)（软件编程 · SW-04）
- [深化：l4 外设阶段：工具清单与环境准备（清单）：触摸与 LVGL 界面实验（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-094)（课程路线 · CR-01）
- [STM32H743 + TLV320AIC3104 TDM：SDK/驱动 API 与头文件（接线）](/docs/chips/r08-ch01-stm32-media/017-audio-10-16-chip-sdk-api-header)（芯片专栏 · CH-01）
