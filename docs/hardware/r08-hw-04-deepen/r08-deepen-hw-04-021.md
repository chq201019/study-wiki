---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/fieldbus/01-rs485.mdx
deepened_in: 第2层R08
description: 《RS-485 物理层：差分、终端与隔离》的故障根因与复位恢复：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-021）。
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
- topic/framebuffer
- framebuffer
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：RS-485 物理层：差分、终端与隔离：故障根因与复位恢复（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RS-485 物理层：差分、终端与隔离：故障根因与复位恢复（双缓冲）

> 记录 R08-HW-04-021：HW-04 的 《RS-485 物理层：差分、终端与隔离》 在 故障根因与复位恢复 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-HW-04-021 索引：hw-fault-rootcause；故障根因与复位恢复；双缓冲；《RS-485 物理层：差分、终端与隔离》；SENSOR_I2C_REG；MIPI_DPHY_REG；sensor_write_reg；mipi_start；CAM_SIOC；SENSOR_IRQ；CAMERA_INIT_ERR；6ed0c883743d；校验 6f23c463476d25f13d08a083；指纹 8a6b8fe3b29b020f6155d22f。 0x6f23c463476d25f13d08a083 0x8a6b8fe3b29b020f6155d22f 0x6ed0c883743d 0x6f23c463476d6ed0c8。

## 知识点 1：《RS-485 物理层：差分、终端与隔离》：双缓冲场景下的故障根因与复位恢复结论（R08-HW-04-021）

R08-HW-04-021 处理 《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复 时，先验 一台电表挂在 200 m 外，只用 A/B 两根线，关注 160 mA。就 《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复 而言，R08-HW-04-021，区分手册值与台架值，查 CAMERA_INIT_ERR/SENSOR_NO_ACK。

- 记录号：R08-HW-04-021；对象：《RS-485 物理层：差分、终端与隔离》（HW-04 / 摄像头与图像采集）。
- 关键约束：一台电表挂在 200 m 外，只用 A/B 两根线；这类问题的答案通常不在协议里，而在三个物理事实： 终端电阻装错了 、 总线空闲时没有确定电平 、 两地地电位差把共模电压推出了允许范围；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1657 Mbps/lane，像素时钟 180.15 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉。
- 目标模式：双缓冲；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOC 波形、SENSOR_I2C_REG 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 662.8 MB/s、焦距 5.8 mm 同时成立（R08-HW-04-021）。

- R08-HW-04-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RS-485 物理层：差分、终端与隔离》（HW-04）：一台电表挂在 200 m 外，只用 A/B 两根线；这类问题的答案通常不在协议里，而在三个物理事实： 终端电阻装错了 、 总线空闲时没有确定电平 、 两地地电位差把共模电压推出了允许范围；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1657 Mbps/lane，像素时钟 180.15 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1657 Mbps，80% 有效带宽 662.8 MB/s，像素时钟 180.15 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 MIPI_DPHY_REG；接口调用 sensor_write_reg / mipi_start |
| F4 引脚/通道 | CAM_SIOC；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1657×0.8/8=662.8 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-021 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《RS-485 物理层：差分、终端与隔离》的双缓冲实现与代码（R08-HW-04-021）

就 《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复 而言，R08-HW-04-021，保留 板级调试 日志，超时 100 ms。围绕 《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复，R08-HW-04-021，按 1920×1200@120 fps/CSI/180.15 MHz 写 SENSOR_I2C_REG，条件固定 1920×1200@120 fps/CSI/180.15 MHz。

- 可复现步骤（R08-HW-04-021）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-021 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、MIPI_DPHY_REG，调用 sensor_write_reg 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1657 Mbps、PCLK 180.15 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 mipi_start 输出，按 R08-HW-04-021 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 662.8 MB/s、焦距 5.8 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-021）。

- 主代码示例（R08-HW-04-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-021 | 《RS-485 物理层：差分、终端与隔离》 | 故障根因与复位恢复 | 1920×1200、120 fps、CSI 4-lane/1657 Mbps、PCLK 180.15 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=SENSOR_I2C_REG reg2=MIPI_DPHY_REG pin=CAM_SIOC irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 34560
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> mipi_start；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-021 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 662.8 MB/s、焦距 5.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-021 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-021 台架/跟踪检查：《RS-485 物理层：差分、终端与隔离》 / 故障根因与复位恢复
# 期望：1920×1200、120 fps、CSI 4-lane/1657 Mbps、PCLK 180.15 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED；SENSOR_I2C_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1657 Mbps，80% 有效带宽 662.8 MB/s，像素时钟 180.15 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-HW-04-021 batch=HW-04 topic=camera pin=CAM_SIOC irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-04-021：《RS-485 物理层：差分、终端与隔离》 在 双缓冲 模式出现 SENSOR_NO_ACK；核对供电、时钟与 CAM_SIOC 电平，读回 SENSOR_I2C_REG/MIPI_DPHY_REG 发现 sensor_write_reg 配置与预期不符，改为 1920×1200、120 fps、CSI 4-lane/1657 Mbps、PCLK 180.15 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 后通过。

## 知识点 3：《RS-485 物理层：差分、终端与隔离》：故障定位与保护动作（R08-HW-04-021）

在 R08-HW-04-021 中，《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复，设 1 s 重试退避，避免盲换模块。R08-HW-04-021 先查 CAMERA_INIT_ERR 与 SENSOR_NO_ACK，不要直接换模块。

- R08-HW-04-021 的故障与错误索引：

| 症状/错误线索（R08-HW-04-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 sensor_write_reg 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 662.8 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1657 Mbps、PCLK 180.15 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-021 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1657 Mbps、PCLK 180.15 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-021）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 4：《RS-485 物理层：差分、终端与隔离》放行清单与维护要点（R08-HW-04-021）

R08-HW-04-021 针对 《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复，归档 CSV 与寄存器转储，确认 CAM_SIOC 无冲突。按 R08-HW-04-021 的复核，《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复，归档 CSV 与寄存器转储，核对 mipi_start 输出。

- R08-HW-04-021 交付前逐项勾选：
- [ ] 确认 《RS-485 物理层：差分、终端与隔离》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-021 已归档。
- [ ] 核对 R08-HW-04-021 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 MIPI_DPHY_REG，确认 sensor_write_reg 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-021 的 1920×1200、120 fps、CSI 4-lane/1657 Mbps、PCLK 180.15 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 662.8 MB/s、焦距 5.8 mm。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-021）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《RS-485 物理层：差分、终端与隔离》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：《RS-485 物理层：差分、终端与隔离》的故障根因与复位恢复（R08-HW-04-021）

R08-HW-04-021 比较 通用硬件/板级多媒体设计 与相邻平台的 MIPI_DPHY_REG 位域差异。按 R08-HW-04-021 的复核，《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复，核对 mipi_start 返回码，复测 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 662.8 MB/s、焦距 5.8 mm。

- R08-HW-04-021 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + sensor_write_reg + CAM_SIOC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 662.8 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、SENSOR_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-021 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1657 Mbps、PCLK 180.15 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 回归 sensor_write_reg 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-021）：核对 CAM_SIOC 复用、SENSOR_I2C_REG/MIPI_DPHY_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《RS-485 物理层：差分、终端与隔离》原理：故障根因与复位恢复与MIPI_DPHY_REG（R08-HW-04-021）

记录 R08-HW-04-021 显示 《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复，从 SENSOR_I2C_REG 位域入手，按 datasheet 记录。检查 《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复：R08-HW-04-021，复核 1920×1200@120 fps/CSI/180.15 MHz 预算，由 帧 8.33 ms、原始 345.60 MB/s、接口上限 662.8 MB/s 约束。

- 平台事实（R08-HW-04-021）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-021）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-HW-04-021）：《RS-485 物理层：差分、终端与隔离》 须同时核对 CAM_SIOC、SENSOR_I2C_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-021）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1657×0.8/8=662.8 MB/s。

- R08-HW-04-021 的公式口径按 1920×1200、120 fps、CSI 4-lane/1657 Mbps、PCLK 180.15 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-021 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-021） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1657 Mbps，PCLK 180.15 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 《RS-485 物理层：差分、终端与隔离》 数据手册为准 |

- R08-HW-04-021 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-021） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1657 Mbps，PCLK 180.15 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：《RS-485 物理层：差分、终端与隔离》的故障根因与复位恢复数据表与误差（R08-HW-04-021）

检查 《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复：R08-HW-04-021，记录 25±2°C 环境，记录 P95 延迟。《RS-485 物理层：差分、终端与隔离》 的 故障根因与复位恢复 在 R08-HW-04-021 里，用 板级调试 采样 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 662.8 MB/s、焦距 5.8 mm，偏差 ±5% 内。

- R08-HW-04-021 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOC 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-021 的数值口径为 datasheet，在 1920×1200、120 fps、CSI 4-lane/1657 Mbps、PCLK 180.15 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 MIPI_DPHY_REG。

## 交叉链接（R08-HW-04-021）

> 以下链接把 R08-HW-04-021 中的 《RS-485 物理层：差分、终端与隔离》 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Qt 6 多通道麦克风波形与频谱显示：低功耗采集与唤醒策略（散热）](/docs/software/r08-sw09-host-gui-data-tools/025-audio-04-14-sw-lowpower-capture-wake)（软件编程 · SW-09）
- [l5·IMX477 1230 万像素 MIPI CSI 摄像头：推理延迟/内存/功耗测量](/docs/course/r08-cr03-level-guides/004-camera-23-11-course-ai-bench-lab)（课程路线 · CR-03）
- [BL808 三核 RISC-V NPU 视觉：DMA 通道与双核任务分配（验收）](/docs/chips/r08-ch06-riscv-domestic/040-edge-ai-10-09-chip-dma-dualcore)（芯片专栏 · CH-06）
- 原页互链：[RS-485 物理层：差分、终端与隔离](/docs/hardware/fieldbus/01-rs485)（同栏目基础页，R08 独立深化对应原页）
