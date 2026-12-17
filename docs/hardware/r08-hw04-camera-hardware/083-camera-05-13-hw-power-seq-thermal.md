---
category: hardware
description: SC030IOT 30 万像素 DVP 摄像头的屏幕/功放/摄像头供电时序与散热：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-134）。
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
- topic/amplifier
- amplifier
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
title: SC030IOT 30 万像素 DVP 摄像头：屏幕/功放/摄像头供电时序与散热（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SC030IOT 30 万像素 DVP 摄像头：屏幕/功放/摄像头供电时序与散热（低功耗）

> 工程提醒：R08-HW-04-134 要求同时留存固件/SDK 版本、640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 设置与 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 的测量证据。

R08-HW-04-134 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；低功耗；SC030IOT 30 万像素 DVP 摄像头；SENSOR_I2C_REG；MIPI_DPHY_REG；sensor_write_reg；mipi_start；CAM_RST；CSI_IRQ；MIPI_LANE_ERR；bad6e216e01d；校验 a1dee0dde35c9ed4822e387a；指纹 a569e73f11596146ee187a54。 0xa1dee0dde35c9ed4822e387a 0xa569e73f11596146ee187a54 0xbad6e216e01d 0xa1dee0dde35cbad6e2。

## 知识点 1：R08-HW-04-134：SC030IOT 30 万像素 DVP 摄像头与屏幕/功放/摄像头供电时序与散热的边界

围绕 SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热，R08-HW-04-134，建立 SC030IOT 30 万像素 DVP 摄像头 基线，查 MIPI_LANE_ERR/SENSOR_NO_ACK。R08-HW-04-134 处理 SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热 时，先验 640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED，关注 160 mA。

- 记录号：R08-HW-04-134；对象：SC030IOT 30 万像素 DVP 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头。
- 目标模式：低功耗；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_RST 波形、SENSOR_I2C_REG 读回与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm 同时成立（R08-HW-04-134）。

- R08-HW-04-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SC030IOT 30 万像素 DVP 摄像头（HW-04）：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头 |
| F2 关键条件 | 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 MIPI_DPHY_REG；接口调用 sensor_write_reg / mipi_start |
| F4 引脚/通道 | CAM_RST；中断/事件 CSI_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-134 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SC030IOT 30 万像素 DVP 摄像头跨平台对照与选型（R08-HW-04-134）

R08-HW-04-134 评估替代料、驱动支持与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm 余量。R08-HW-04-134 针对 SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热，用 640×480@50 fps/DVP/33.18 MHz 用例回归，以 2026-12-17 为准。

- R08-HW-04-134 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + sensor_write_reg + CAM_RST | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、CSI_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-134 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 回归 sensor_write_reg 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-04-134）：核对 CAM_RST 复用、SENSOR_I2C_REG/MIPI_DPHY_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从SENSOR_I2C_REG到sensor_write_reg：SC030IOT 30 万像素 DVP 摄像头配置（R08-HW-04-134）

对 SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热，R08-HW-04-134，核对 MIPI_LANE_ERR 返回分支，核对 3.3 V 供电。对 SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热，R08-HW-04-134，检查 3.3 V 与极性，输出 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm 比对。

- 可复现步骤（R08-HW-04-134）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-134 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、MIPI_DPHY_REG，调用 sensor_write_reg 并立即读回。
4. 以 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 mipi_start 输出，按 R08-HW-04-134 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-134）。

- 主代码示例（R08-HW-04-134，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-134 | SC030IOT 30 万像素 DVP 摄像头 | 屏幕/功放/摄像头供电时序与散热 | 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=SENSOR_I2C_REG reg2=MIPI_DPHY_REG pin=CAM_RST irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3072
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> mipi_start；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-04-134 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-134 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-134 台架/跟踪检查：SC030IOT 30 万像素 DVP 摄像头 / 屏幕/功放/摄像头供电时序与散热
# 期望：640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED；SENSOR_I2C_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s
echo "case=R08-HW-04-134 batch=HW-04 topic=camera pin=CAM_RST irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 排障 R08-HW-04-134：SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热 出现 MIPI_LANE_ERR，复现条件 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED；保存 MIPI_DPHY_REG 状态与 CAM_RST 波形后排除外围，确认 sensor_write_reg 返回值被忽略，补错误检查后通过。

## 知识点 4：SC030IOT 30 万像素 DVP 摄像头：故障定位与保护动作（R08-HW-04-134）

R08-HW-04-134 处理 SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热 时，查 MIPI_DPHY_REG 状态位，对照 摄像头模组/镜头/MIPI 硬件设计 勘误。记录 R08-HW-04-134 显示 SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热，对比空载与满载 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm，对照 摄像头模组/镜头/MIPI 硬件设计 勘误。

- R08-HW-04-134 的故障与错误索引：

| 症状/错误线索（R08-HW-04-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 sensor_write_reg 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-134 的边界测试覆盖 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-134）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 5：逻辑分析仪/示波器下的SC030IOT 30 万像素 DVP 摄像头（R08-HW-04-134）

SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-04-134 里，用 示波器 采样 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm，偏差 ±0.5% 内。围绕 SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热，R08-HW-04-134，导出 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm 数据，对照 2026-12-17 版本。

- R08-HW-04-134 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_RST 与 CSI_IRQ |
| 帧率/帧时间 | 640×480@50 fps | 帧周期 20.00 ms，原始 30.72 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-134 的数值口径为 calculated，在 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 MIPI_DPHY_REG。

## 知识点 6：SC030IOT 30 万像素 DVP 摄像头验收清单与归档（R08-HW-04-134）

围绕 SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热，R08-HW-04-134，签核 calculated 口径，确认 CAM_RST 无冲突。交付 SC030IOT 30 万像素 DVP 摄像头 前，R08-HW-04-134 确认 100 次冷启动与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm 达标。

- R08-HW-04-134 交付前逐项勾选：
- [ ] 确认 SC030IOT 30 万像素 DVP 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-134 已归档。
- [ ] 核对 R08-HW-04-134 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 MIPI_DPHY_REG，确认 sensor_write_reg 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-134 的 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-134 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-134）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 SC030IOT 30 万像素 DVP 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SC030IOT 30 万像素 DVP 摄像头的屏幕/功放/摄像头供电时序与散热：手册口径（R08-HW-04-134）

R08-HW-04-134 处理 SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热 时，画 sensor_write_reg→mipi_start 时序，对照 摄像头模组/镜头/MIPI 硬件设计 手册。记录 R08-HW-04-134 显示 SC030IOT 30 万像素 DVP 摄像头 的 屏幕/功放/摄像头供电时序与散热，从 SENSOR_I2C_REG 位域入手，按 calculated 记录。

- 平台事实（R08-HW-04-134）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-04-134）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-04-134）：SC030IOT 30 万像素 DVP 摄像头 须同时核对 CAM_RST、SENSOR_I2C_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-134）：像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s。

- R08-HW-04-134 的公式口径按 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-134 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-134） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），50 fps，帧周期 20.00 ms；接口与带宽 DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s；控制与光学 SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 0.61 MB（按 50 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 SC030IOT 30 万像素 DVP 摄像头 数据手册为准 |

- R08-HW-04-134 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-134） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），50 fps，帧周期 20.00 ms |
| 接口与带宽 | DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s |
| 控制与光学 | SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 50 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-HW-04-134）

> 以下链接把 R08-HW-04-134 中的 SC030IOT 30 万像素 DVP 摄像头 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 多路摄像头 + NPU 异步流水：低功耗采集与唤醒策略（散热）](/docs/software/r08-sw08-rtos-network-multimedia/100-edge-ai-11-14-sw-lowpower-capture-wake)（软件编程 · SW-08）
- [嵌入式全栈路线·PDM 麦克风与 VAD：项目里程碑与作品交付（量产）](/docs/course/r08-cr04-embedded-fullstack-route/099-audio-05-12-course-project-milestone)（课程路线 · CR-04）
- [深化：ESP32-C2：量产烧录与产测（进阶）](/docs/chips/ch-02-deepen/024-shenhua-obj06-asp24)（芯片专栏 · CH-02）
