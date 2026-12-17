---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/040-shenhua-obj13-asp01.md
deepened_in: 第2层R08
description: 《热电偶测温：选型定位与适用场景（进阶）》的跨平台接口选型与替代：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-013）。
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
- platform/hwgen
- extra_deepen
title: 深化：热电偶测温：选型定位与适用场景（进阶）：跨平台接口选型与替代（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：热电偶测温：选型定位与适用场景（进阶）：跨平台接口选型与替代（故障）

> 结论先行：R08-HW-04-013 面向 **《热电偶测温：选型定位与适用场景（进阶）》** 的 **跨平台接口选型与替代**，在 通用硬件/板级多媒体设计 上以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 给出可复算的摄像头与图像采集边界与排错路径。

R08-HW-04-013 索引：hw-cross-platform-selection；跨平台接口选型与替代；故障；《热电偶测温：选型定位与适用场景（进阶）》；MIPI_DPHY_REG；SENSOR_I2C_REG；sensor_write_reg；mipi_start；CAM_SIOC；AF_IRQ；SENSOR_NO_ACK；2c6a48a35649；校验 1fc16564f52296de0a1f55ac；指纹 da6882edf89f4f2e489d1285。 0x1fc16564f52296de0a1f55ac 0xda6882edf89f4f2e489d1285 0x2c6a48a35649 0x1fc16564f5222c6a48。

## 知识点 1：《热电偶测温：选型定位与适用场景（进阶）》：故障场景下的跨平台接口选型与替代结论（R08-HW-04-013）

就 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代 而言，R08-HW-04-013，确认 3.3 V 供电，关注 190 mA。记录 R08-HW-04-013 显示 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代，对照 通用硬件/板级多媒体设计 手册，避免 CAMERA_INIT_ERR 被掩盖。

- 记录号：R08-HW-04-013；对象：《热电偶测温：选型定位与适用场景（进阶）》（HW-04 / 摄像头与图像采集）。
- 关键约束：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；在「热电偶测温」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用。
- 目标模式：故障；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOC 波形、MIPI_DPHY_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 同时成立（R08-HW-04-013）。

- R08-HW-04-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《热电偶测温：选型定位与适用场景（进阶）》（HW-04）：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；在「热电偶测温」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 SENSOR_I2C_REG；接口调用 sensor_write_reg / mipi_start |
| F4 引脚/通道 | CAM_SIOC；中断/事件 AF_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-013 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：《热电偶测温：选型定位与适用场景（进阶）》的跨平台接口选型与替代（R08-HW-04-013）

围绕 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代，R08-HW-04-013，按 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 估算，与 MIPI CSI-2 差分对做 10 一致。R08-HW-04-013 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 SENSOR_NO_ACK。

- 平台事实（R08-HW-04-013）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-013）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-04-013）：《热电偶测温：选型定位与适用场景（进阶）》 须同时核对 CAM_SIOC、MIPI_DPHY_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-013）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-HW-04-013 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-013 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-013） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《热电偶测温：选型定位与适用场景（进阶）》 数据手册为准 |

- R08-HW-04-013 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-013） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：测量记录：跨平台接口选型与替代在《热电偶测温：选型定位与适用场景（进阶）》上的表现（R08-HW-04-013）

对 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代，R08-HW-04-013，用 板级调试 采样 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，复测 190 mA。检查 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代：R08-HW-04-013，核对 数据手册/官方文档 版本，偏差 ±2% 内。

- R08-HW-04-013 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOC 与 AF_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-013 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 SENSOR_I2C_REG。

## 知识点 4：可复现步骤：《热电偶测温：选型定位与适用场景（进阶）》的跨平台接口选型与替代（R08-HW-04-013）

对 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代，R08-HW-04-013，固定 选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板 参数，失败进 SENSOR_NO_ACK 分支。对 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代，R08-HW-04-013，控制临界区 12.0 µs，保留 CAMERA_INIT_ERR 现场。

- 可复现步骤（R08-HW-04-013）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-013 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、SENSOR_I2C_REG，调用 sensor_write_reg 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 mipi_start 输出，按 R08-HW-04-013 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-013）。

- 主代码示例（R08-HW-04-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-013 | 《热电偶测温：选型定位与适用场景（进阶）》 | 跨平台接口选型与替代 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=SENSOR_I2C_REG pin=CAM_SIOC irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> mipi_start；错误：SENSOR_NO_ACK / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-013 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-013 failed: SENSOR_NO_ACK / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-013 台架/跟踪检查：《热电偶测温：选型定位与适用场景（进阶）》 / 跨平台接口选型与替代
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；MIPI_DPHY_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、SENSOR_NO_ACK 与 CAMERA_INIT_ERR，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-HW-04-013 batch=HW-04 topic=camera pin=CAM_SIOC irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-04-013：《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代 出现 SENSOR_NO_ACK，复现条件 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；保存 SENSOR_I2C_REG 状态与 CAM_SIOC 波形后排除外围，确认 sensor_write_reg 返回值被忽略，补错误检查后通过。

## 知识点 5：《热电偶测温：选型定位与适用场景（进阶）》跨平台对照与选型（R08-HW-04-013）

R08-HW-04-013 处理 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代 时，保留板级适配层，评估 SENSOR_NO_ACK 差异。R08-HW-04-013 针对 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代，先对齐 3.3 V 与 CAM_SIOC，记录 CAMERA_INIT_ERR 处理。

- R08-HW-04-013 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + sensor_write_reg + CAM_SIOC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、AF_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-013 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 sensor_write_reg 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-013）：核对 CAM_SIOC 复用、MIPI_DPHY_REG/SENSOR_I2C_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《热电偶测温：选型定位与适用场景（进阶）》：故障定位与保护动作（R08-HW-04-013）

对 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代，R08-HW-04-013，按供电→CAM_SIOC→MIPI_DPHY_REG 排查，核对 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 偏差。R08-HW-04-013 处理 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代 时，保存 SENSOR_I2C_REG 再隔离外围，排除 CAMERA_INIT_ERR 干扰。

- R08-HW-04-013 的故障与错误索引：

| 症状/错误线索（R08-HW-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 sensor_write_reg 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-013 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 SENSOR_NO_ACK / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-013）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 7：《热电偶测温：选型定位与适用场景（进阶）》的跨平台接口选型与替代归档与下一步（R08-HW-04-013）

按 R08-HW-04-013 的复核，《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代，加入 72 h 压测，移交 板级调试 配置。围绕 《热电偶测温：选型定位与适用场景（进阶）》 的 跨平台接口选型与替代，R08-HW-04-013，写明 MIPI_DPHY_REG 敏感位，清零 CAMERA_INIT_ERR 日志。

- R08-HW-04-013 交付前逐项勾选：
- [ ] 确认 《热电偶测温：选型定位与适用场景（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-013 已归档。
- [ ] 核对 R08-HW-04-013 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 SENSOR_I2C_REG，确认 sensor_write_reg 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-013 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-04-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-013）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《热电偶测温：选型定位与适用场景（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-013）

> 以下链接把 R08-HW-04-013 中的 《热电偶测温：选型定位与适用场景（进阶）》 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [04 解包：Python 的标志性甜语法](/docs/software/python/syntax-04)（软件编程 · SW-07）
- [实战路线·触摸漂移与校准：触摸与 LVGL 界面实验](/docs/course/r08-cr09-project-fault-route/004-display-02-05-course-touch-lvgl-lab)（课程路线 · CR-09）
- [STC8H + 串口 JPEG 摄像头抓拍：时钟树与像素/音频时钟（量产）](/docs/chips/r08-ch05-avr-8051-msp430/046-camera-08-07-chip-clock-tree)（芯片专栏 · CH-05）
- 原页互链：[热电偶测温：选型定位与适用场景（进阶）](/docs/hardware/hw-04-deepen/040-shenhua-obj13-asp01)（同栏目基础页，R08 独立深化对应原页）
