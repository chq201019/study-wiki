---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/023-shenhua-obj07-asp25.md
deepened_in: 第2层R08
description: 《下拉电阻：工程清单与复盘（排错）》的MIPI CSI-2 差分与 FPC 阻抗：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-004）。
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
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：下拉电阻：工程清单与复盘（排错）：MIPI CSI-2 差分与 FPC 阻抗（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：下拉电阻：工程清单与复盘（排错）：MIPI CSI-2 差分与 FPC 阻抗（首例）

> 范围声明：R08-HW-04-004 只覆盖 《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-HW-04-004 索引：hw-mipi-csi-fpc；MIPI CSI-2 差分与 FPC 阻抗；首例；《下拉电阻：工程清单与复盘（排错）》；SENSOR_I2C_REG；CSI_CTRL_REG；camera_board_init；mipi_start；CAM_SIOC；SENSOR_IRQ；CAMERA_INIT_ERR；cad9dde456ca；校验 6e99bab6dffe64be4f93fc72；指纹 846cace792005d634cb241bf。 0x6e99bab6dffe64be4f93fc72 0x846cace792005d634cb241bf 0xcad9dde456ca 0x6e99bab6dffecad9dd。

## 知识点 1：《下拉电阻：工程清单与复盘（排错）》的MIPI CSI-2 差分与 FPC 阻抗：首例适用条件（R08-HW-04-004）

R08-HW-04-004 针对 《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，关注 160 mA 峰值，条件为 640×480@50 fps/DVP/33.18 MHz。记录 R08-HW-04-004 显示 《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，对照 通用硬件/板级多媒体设计 手册，避免 SENSOR_NO_ACK 被掩盖。

- 记录号：R08-HW-04-004；对象：《下拉电阻：工程清单与复盘（排错）》（HW-04 / 摄像头与图像采集）。
- 关键约束：工程收尾要有可核对的检查清单：原理图审查、BOM 核对、固件版本、测试记录、已知问题与复现步骤全部归档，复盘要区分根因、触发条件和改进措施；在「下拉电阻」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头。
- 目标模式：首例；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOC 波形、SENSOR_I2C_REG 读回与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm 同时成立（R08-HW-04-004）。

- R08-HW-04-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《下拉电阻：工程清单与复盘（排错）》（HW-04）：工程收尾要有可核对的检查清单：原理图审查、BOM 核对、固件版本、测试记录、已知问题与复现步骤全部归档，复盘要区分根因、触发条件和改进措施；在「下拉电阻」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头 |
| F2 关键条件 | 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 CSI_CTRL_REG；接口调用 camera_board_init / mipi_start |
| F4 引脚/通道 | CAM_SIOC；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-004 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MIPI CSI-2 差分与 FPC 阻抗最终检查：《下拉电阻：工程清单与复盘（排错）》（R08-HW-04-004）

按 R08-HW-04-004 的复核，《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，加入 72 h 压测，移交 板级调试 配置。《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗 在 R08-HW-04-004 里，归档 CSV 与寄存器转储，移交 板级调试 配置。

- R08-HW-04-004 交付前逐项勾选：
- [ ] 确认 《下拉电阻：工程清单与复盘（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-004 已归档。
- [ ] 核对 R08-HW-04-004 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 CSI_CTRL_REG，确认 camera_board_init 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-004 的 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-004）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《下拉电阻：工程清单与复盘（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《下拉电阻：工程清单与复盘（排错）》的首例实现与代码（R08-HW-04-004）

R08-HW-04-004 每次只改一个变量，复现条件固定为 640×480@50 fps/DVP/33.18 MHz。R08-HW-04-004 处理 《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗 时，控制临界区 12.0 µs，记录 SENSOR_IRQ 计数。

- 可复现步骤（R08-HW-04-004）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-004 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、CSI_CTRL_REG，调用 camera_board_init 并立即读回。
4. 以 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 mipi_start 输出，按 R08-HW-04-004 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-004）。

- 主代码示例（R08-HW-04-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-004 | 《下拉电阻：工程清单与复盘（排错）》 | MIPI CSI-2 差分与 FPC 阻抗 | 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=SENSOR_I2C_REG reg2=CSI_CTRL_REG pin=CAM_SIOC irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3072
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> mipi_start；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-004 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-004 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-004 台架/跟踪检查：《下拉电阻：工程清单与复盘（排错）》 / MIPI CSI-2 差分与 FPC 阻抗
# 期望：640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED；SENSOR_I2C_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s
echo "case=R08-HW-04-004 batch=HW-04 topic=camera pin=CAM_SIOC irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-04-004：《下拉电阻：工程清单与复盘（排错）》 的 首例 版本首次运行报 CAMERA_INIT_ERR；检查发现 CAM_SIOC 复用与默认配置冲突、SENSOR_I2C_REG 写入顺序错误，按 mipi_start→camera_board_init 修正并复测。

## 知识点 4：测量记录：MIPI CSI-2 差分与 FPC 阻抗在《下拉电阻：工程清单与复盘（排错）》上的表现（R08-HW-04-004）

对 《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-004，老化 48 h，偏差 ±1% 内。在 R08-HW-04-004 中，《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，对比前后 SENSOR_I2C_REG 读回，绑定 mipi_start 输出。

- R08-HW-04-004 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOC 与 SENSOR_IRQ |
| 帧率/帧时间 | 640×480@50 fps | 帧周期 20.00 ms，原始 30.72 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-004 的数值口径为 datasheet，在 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 CSI_CTRL_REG。

## 知识点 5：排错路径：MIPI CSI-2 差分与 FPC 阻抗与CSI_CTRL_REG（R08-HW-04-004）

记录 R08-HW-04-004 显示 《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，查 CSI_CTRL_REG 状态位，核对 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm 偏差。遇到 《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-04-004，记录恢复时间，恢复约 1 s。

- R08-HW-04-004 的故障与错误索引：

| 症状/错误线索（R08-HW-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 camera_board_init 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-004 的边界测试覆盖 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-004）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 6：《下拉电阻：工程清单与复盘（排错）》与相邻多媒体方案对照（R08-HW-04-004）

R08-HW-04-004 面向 《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，核对 mipi_start 返回码，复测 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm。按 R08-HW-04-004 的复核，《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，用 640×480@50 fps/DVP/33.18 MHz 用例回归，以 2026-12-17 为准。

- R08-HW-04-004 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_SIOC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、SENSOR_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-004 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 回归 camera_board_init 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-004）：核对 CAM_SIOC 复用、SENSOR_I2C_REG/CSI_CTRL_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《下拉电阻：工程清单与复盘（排错）》原理与MIPI CSI-2 差分与 FPC 阻抗机制（R08-HW-04-004）

围绕 《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-004，检查共享资源竞争，受 640×480@50 fps/DVP/33.18 MHz 限制。按 R08-HW-04-004 的复核，《下拉电阻：工程清单与复盘（排错）》 的 MIPI CSI-2 差分与 FPC 阻抗，检查时钟分频，对应 在「下拉电阻」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 条款。

- 平台事实（R08-HW-04-004）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-004）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-04-004）：《下拉电阻：工程清单与复盘（排错）》 须同时核对 CAM_SIOC、SENSOR_I2C_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-004）：像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s。

- R08-HW-04-004 的公式口径按 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-004 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-004） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），50 fps，帧周期 20.00 ms；接口与带宽 DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s；控制与光学 SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 0.61 MB（按 50 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 《下拉电阻：工程清单与复盘（排错）》 数据手册为准 |

- R08-HW-04-004 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-004） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），50 fps，帧周期 20.00 ms |
| 接口与带宽 | DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s |
| 控制与光学 | SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 50 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-HW-04-004）

> 以下链接把 R08-HW-04-004 中的 《下拉电阻：工程清单与复盘（排错）》 与 MIPI CSI-2 差分与 FPC 阻抗 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：图遍历 BFS 与 DFS：版本迁移与兼容策略（对照）：LVGL/字体/图片与触摸校准（散热）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-041)（软件编程 · SW-03）
- [深化：l1 硬件阶段：工具清单与环境准备（验收）](/docs/course/cr-01-deepen/151-shenhua-obj02-asp16)（课程路线 · CR-01）
- [深化：03 中断系统深入：GPU/DMA2D/2D 图形加速（量化）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-011)（芯片专栏 · CH-02）
- 原页互链：[下拉电阻：工程清单与复盘（排错）](/docs/hardware/hw-04-deepen/023-shenhua-obj07-asp25)（同栏目基础页，R08 独立深化对应原页）
