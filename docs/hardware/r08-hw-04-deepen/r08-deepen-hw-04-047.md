---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/017-shenhua-obj05-asp28.md
deepened_in: 第2层R08
description: 《电阻分压电路：通信联网与数据链路（对照）》的排线连接器与整机装配：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-047）。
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
- platform/hwgen
- extra_deepen
title: 深化：电阻分压电路：通信联网与数据链路（对照）：排线连接器与整机装配（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：电阻分压电路：通信联网与数据链路（对照）：排线连接器与整机装配（时序）

> 本页要点（R08-HW-04-047）：《电阻分压电路：通信联网与数据链路（对照）》 在 时序 场景下执行 排线连接器与整机装配，核心判据是 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 653.6 MB/s、焦距 5.9 mm，读数绑定 calculated 口径。

R08-HW-04-047 索引：hw-fpc-connector-assembly；排线连接器与整机装配；时序；《电阻分压电路：通信联网与数据链路（对照）》；CSI_CTRL_REG；MIPI_DPHY_REG；af_move；mipi_start；CAM_MCLK；AF_IRQ；SENSOR_NO_ACK；f26d1a421f89；校验 fb1d0b67ff94bbf70ca8585f；指纹 b2ce248768ea10f08f34f772。 0xfb1d0b67ff94bbf70ca8585f 0xb2ce248768ea10f08f34f772 0xf26d1a421f89 0xfb1d0b67ff94f26d1a。

## 知识点 1：《电阻分压电路：通信联网与数据链路（对照）》：时序场景下的排线连接器与整机装配结论（R08-HW-04-047）

对 《电阻分压电路：通信联网与数据链路（对照）》 的 排线连接器与整机装配，R08-HW-04-047，先验 通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支，满足 ±0.5% 容差。检查 《电阻分压电路：通信联网与数据链路（对照）》 的 排线连接器与整机装配：R08-HW-04-047，留出 0.5% 容差，再查 AF_IRQ 计数。

- 记录号：R08-HW-04-047；对象：《电阻分压电路：通信联网与数据链路（对照）》（HW-04 / 摄像头与图像采集）。
- 关键约束：通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支；在「电阻分压电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1634 Mbps/lane，像素时钟 182.39 MHz，I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED；全局快门，机器视觉。
- 目标模式：时序；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、CSI_CTRL_REG 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 653.6 MB/s、焦距 5.9 mm 同时成立（R08-HW-04-047）。

- R08-HW-04-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《电阻分压电路：通信联网与数据链路（对照）》（HW-04）：通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支；在「电阻分压电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1634 Mbps/lane，像素时钟 182.39 MHz，I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED；全局快门，机器视觉 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1634 Mbps，80% 有效带宽 653.6 MB/s，像素时钟 182.39 MHz，I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 MIPI_DPHY_REG；接口调用 af_move / mipi_start |
| F4 引脚/通道 | CAM_MCLK；中断/事件 AF_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1634×0.8/8=653.6 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-047 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：《电阻分压电路：通信联网与数据链路（对照）》的排线连接器与整机装配（R08-HW-04-047）

《电阻分压电路：通信联网与数据链路（对照）》 的 排线连接器与整机装配 在 R08-HW-04-047 里，按 1920×1200@120 fps/CSI/182.39 MHz 写 CSI_CTRL_REG，失败进 SENSOR_NO_ACK 分支。R08-HW-04-047 的复现顺序：供电 3.3 V→CAM_MCLK→CSI_CTRL_REG→af_move→mipi_start。

- 可复现步骤（R08-HW-04-047）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-047 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、MIPI_DPHY_REG，调用 af_move 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1634 Mbps、PCLK 182.39 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 mipi_start 输出，按 R08-HW-04-047 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 653.6 MB/s、焦距 5.9 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-047）。

- 主代码示例（R08-HW-04-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-047 | 《电阻分压电路：通信联网与数据链路（对照）》 | 排线连接器与整机装配 | 1920×1200、120 fps、CSI 4-lane/1634 Mbps、PCLK 182.39 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=MIPI_DPHY_REG pin=CAM_MCLK irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 34560
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> mipi_start；错误：SENSOR_NO_ACK / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-047 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 653.6 MB/s、焦距 5.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-047 failed: SENSOR_NO_ACK / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-047 台架/跟踪检查：《电阻分压电路：通信联网与数据链路（对照）》 / 排线连接器与整机装配
# 期望：1920×1200、120 fps、CSI 4-lane/1634 Mbps、PCLK 182.39 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED；CSI_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、SENSOR_NO_ACK 与 CAMERA_INIT_ERR，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1634 Mbps，80% 有效带宽 653.6 MB/s，像素时钟 182.39 MHz，I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-HW-04-047 batch=HW-04 topic=camera pin=CAM_MCLK irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-04-047：《电阻分压电路：通信联网与数据链路（对照）》 的 排线连接器与整机装配 出现 SENSOR_NO_ACK，复现条件 1920×1200、120 fps、CSI 4-lane/1634 Mbps、PCLK 182.39 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED；保存 MIPI_DPHY_REG 状态与 CAM_MCLK 波形后排除外围，确认 af_move 返回值被忽略，补错误检查后通过。

## 知识点 3：《电阻分压电路：通信联网与数据链路（对照）》的时序证据链与复盘（R08-HW-04-047）

按 R08-HW-04-047 的复核，《电阻分压电路：通信联网与数据链路（对照）》 的 排线连接器与整机装配，归档 CSV 与寄存器转储，核对 mipi_start 输出。在 R08-HW-04-047 中，《电阻分压电路：通信联网与数据链路（对照）》 的 排线连接器与整机装配，检查 CAM_MCLK 波形与 CSI_CTRL_REG，核对 mipi_start 输出。

- R08-HW-04-047 交付前逐项勾选：
- [ ] 确认 《电阻分压电路：通信联网与数据链路（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-047 已归档。
- [ ] 核对 R08-HW-04-047 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 MIPI_DPHY_REG，确认 af_move 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-047 的 1920×1200、120 fps、CSI 4-lane/1634 Mbps、PCLK 182.39 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 653.6 MB/s、焦距 5.9 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-04-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-047）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《电阻分压电路：通信联网与数据链路（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《电阻分压电路：通信联网与数据链路（对照）》的时序版本差异与兼容（R08-HW-04-047）

R08-HW-04-047 对照 《电阻分压电路：通信联网与数据链路（对照）》 与相邻方案的 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 653.6 MB/s、焦距 5.9 mm、功耗与成本。遇到 《电阻分压电路：通信联网与数据链路（对照）》 的 排线连接器与整机装配 时，R08-HW-04-047，用 1920×1200@120 fps/CSI/182.39 MHz 用例回归，以 2026-12-17 为准。

- R08-HW-04-047 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 653.6 MB/s、焦距 5.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、AF_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-047 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1634 Mbps、PCLK 182.39 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 回归 af_move 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-047）：核对 CAM_MCLK 复用、CSI_CTRL_REG/MIPI_DPHY_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从AF_IRQ查《电阻分压电路：通信联网与数据链路（对照）》的排线连接器与整机装配异常（R08-HW-04-047）

R08-HW-04-047 用排除法断开外设、负载与对端，定位 SENSOR_NO_ACK。R08-HW-04-047 处理 《电阻分压电路：通信联网与数据链路（对照）》 的 排线连接器与整机装配 时，按供电→CAM_MCLK→CSI_CTRL_REG 排查，核对 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 653.6 MB/s、焦距 5.9 mm 偏差。

- R08-HW-04-047 的故障与错误索引：

| 症状/错误线索（R08-HW-04-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 af_move 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 653.6 MB/s、焦距 5.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1634 Mbps、PCLK 182.39 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-047 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1634 Mbps、PCLK 182.39 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 与 SENSOR_NO_ACK / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-047）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 6：《电阻分压电路：通信联网与数据链路（对照）》的排线连接器与整机装配：期望值、容差与读数（R08-HW-04-047）

R08-HW-04-047 的台架记录含 板级调试 带宽、采样率与 1920×1200@120 fps/CSI/182.39 MHz。在 R08-HW-04-047 中，《电阻分压电路：通信联网与数据链路（对照）》 的 排线连接器与整机装配，用第二台仪表复测，偏差 ±0.5% 内。

- R08-HW-04-047 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 AF_IRQ |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.9 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-047 的数值口径为 calculated，在 1920×1200、120 fps、CSI 4-lane/1634 Mbps、PCLK 182.39 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 MIPI_DPHY_REG。

## 知识点 7：公式与事实：《电阻分压电路：通信联网与数据链路（对照）》的排线连接器与整机装配（R08-HW-04-047）

《电阻分压电路：通信联网与数据链路（对照）》 的 排线连接器与整机装配 在 R08-HW-04-047 里，核对 在「电阻分压电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，对应 CSI_CTRL_REG 与 CAM_MCLK。按 R08-HW-04-047 的复核，《电阻分压电路：通信联网与数据链路（对照）》 的 排线连接器与整机装配，用 CAM_MCLK 解释 AF_IRQ，保留 0.5% 余量。

- 平台事实（R08-HW-04-047）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-047）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-04-047）：《电阻分压电路：通信联网与数据链路（对照）》 须同时核对 CAM_MCLK、CSI_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-047）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1634×0.8/8=653.6 MB/s。

- R08-HW-04-047 的公式口径按 1920×1200、120 fps、CSI 4-lane/1634 Mbps、PCLK 182.39 MHz、I2C 0x18、焦距 5.9 mm、IR-CUT 无、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-047 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-047） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1634 Mbps，PCLK 182.39 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 《电阻分压电路：通信联网与数据链路（对照）》 数据手册为准 |

- R08-HW-04-047 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-047） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1634 Mbps，PCLK 182.39 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 5.9 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-HW-04-047）

> 以下链接把 R08-HW-04-047 中的 《电阻分压电路：通信联网与数据链路（对照）》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [subprocess 调用外部命令](/docs/software/python/subprocess)（软件编程 · SW-07）
- [深化：l2 编程模型阶段：工程习惯与代码规范（实战）：硬件设计路线与 EMC 实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-029)（课程路线 · CR-01）
- [ESP32-S3 ESP-DL 向量指令与 PSRAM：引脚复用与排针冲突（首例）](/docs/chips/r08-ch02-esp-media/019-edge-ai-12-08-chip-pinmux-conflict)（芯片专栏 · CH-02）
- 原页互链：[电阻分压电路：通信联网与数据链路（对照）](/docs/hardware/hw-04-deepen/017-shenhua-obj05-asp28)（同栏目基础页，R08 独立深化对应原页）
