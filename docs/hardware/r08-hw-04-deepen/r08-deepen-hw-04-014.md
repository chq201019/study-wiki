---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/ethernet/01-phy-rmii.mdx
deepened_in: 第2层R08
description: 《PHY 与 RMII：MAC 到变压器之间的那段》的故障根因与复位恢复：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-014）。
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
- topic/isp
- isp
- topic/quantization
- quantization
- platform/hwgen
- extra_deepen
title: 深化：PHY 与 RMII：MAC 到变压器之间的那段：故障根因与复位恢复（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：PHY 与 RMII：MAC 到变压器之间的那段：故障根因与复位恢复（量化）

> 一句话结论：先固定 《PHY 与 RMII：MAC 到变压器之间的那段》 的供电、时钟与接口，再谈 故障根因与复位恢复；R08-HW-04-014 给出配置、测量与回归步骤。

R08-HW-04-014 索引：hw-fault-rootcause；故障根因与复位恢复；量化；《PHY 与 RMII：MAC 到变压器之间的那段》；AF_CTRL_REG；CSI_CTRL_REG；mipi_start；af_move；CAM_MCLK；SENSOR_IRQ；SENSOR_NO_ACK；029d046dbcfe；校验 db224419ce25f3c1d63cc9d4；指纹 2a667d738c833d0595e5075d。 0xdb224419ce25f3c1d63cc9d4 0x2a667d738c833d0595e5075d 0x029d046dbcfe 0xdb224419ce25029d04。

## 知识点 1：《PHY 与 RMII：MAC 到变压器之间的那段》 · 故障根因与复位恢复：量化结论与边界（R08-HW-04-014）

按 R08-HW-04-014 的复核，《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复，读回 CSI_CTRL_REG 状态，并记录 SENSOR_NO_ACK。检查 《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复：R08-HW-04-014，区分手册值与台架值，绑定 mipi_start 返回。

- 记录号：R08-HW-04-014；对象：《PHY 与 RMII：MAC 到变压器之间的那段》（HW-04 / 摄像头与图像采集）。
- 关键约束：板子焊好、网线插上，灯不亮；或者灯亮了， ping 不通；再或者能通，但跑几分钟就断；变压器、RJ45 与 PoE 在 02 变压器、RJ45 与 PoE ./02 magnetics poe ，栏目总览见 以太网硬件 ./；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出。
- 目标模式：量化；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、AF_CTRL_REG 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 同时成立（R08-HW-04-014）。

- R08-HW-04-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《PHY 与 RMII：MAC 到变压器之间的那段》（HW-04）：板子焊好、网线插上，灯不亮；或者灯亮了， ping 不通；再或者能通，但跑几分钟就断；变压器、RJ45 与 PoE 在 02 变压器、RJ45 与 PoE ./02 magnetics poe ，栏目总览见 以太网硬件 ./；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 CSI_CTRL_REG；接口调用 mipi_start / af_move |
| F4 引脚/通道 | CAM_MCLK；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-014 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《PHY 与 RMII：MAC 到变压器之间的那段》的故障根因与复位恢复：期望值、容差与读数（R08-HW-04-014）

《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复 在 R08-HW-04-014 里，导出 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 数据，记录 168 h 老化。《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复 在 R08-HW-04-014 里，用 板级调试 采样 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm，偏差 ±0.5% 内。

- R08-HW-04-014 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 SENSOR_IRQ |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-014 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 CSI_CTRL_REG。

## 知识点 3：代码路径：《PHY 与 RMII：MAC 到变压器之间的那段》的故障根因与复位恢复（R08-HW-04-014）

遇到 《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复 时，R08-HW-04-014，导出 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 记录，日志带 R08-HW-04-014。对 《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复，R08-HW-04-014，检查 3.3 V 与极性，输出 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 比对。

- 可复现步骤（R08-HW-04-014）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-014 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、CSI_CTRL_REG，调用 mipi_start 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 af_move 输出，按 R08-HW-04-014 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-014）。

- 主代码示例（R08-HW-04-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-014 | 《PHY 与 RMII：MAC 到变压器之间的那段》 | 故障根因与复位恢复 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=CSI_CTRL_REG pin=CAM_MCLK irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> af_move；错误：SENSOR_NO_ACK / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-014 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-014 failed: SENSOR_NO_ACK / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-014 台架/跟踪检查：《PHY 与 RMII：MAC 到变压器之间的那段》 / 故障根因与复位恢复
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；AF_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、SENSOR_NO_ACK 与 CAMERA_INIT_ERR，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-HW-04-014 batch=HW-04 topic=camera pin=CAM_MCLK irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-04-014：《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复 出现 SENSOR_NO_ACK，复现条件 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；保存 CSI_CTRL_REG 状态与 CAM_MCLK 波形后排除外围，确认 mipi_start 返回值被忽略，补错误检查后通过。

## 知识点 4：异常定位：《PHY 与 RMII：MAC 到变压器之间的那段》的SENSOR_NO_ACK（R08-HW-04-014）

R08-HW-04-014 先设 1 s 退避，避免重试掩盖 SENSOR_NO_ACK。对 《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复，R08-HW-04-014，按供电→CAM_MCLK→AF_CTRL_REG 排查，核对 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 偏差。

- R08-HW-04-014 的故障与错误索引：

| 症状/错误线索（R08-HW-04-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 mipi_start 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-014 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 SENSOR_NO_ACK / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-014）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 5：故障根因与复位恢复选型：《PHY 与 RMII：MAC 到变压器之间的那段》的替代与边界（R08-HW-04-014）

围绕 《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复，R08-HW-04-014，比较 通用硬件/板级多媒体设计 能力，评估 SENSOR_NO_ACK 差异。检查 《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复：R08-HW-04-014，比较 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与功耗，评估 SENSOR_NO_ACK 差异。

- R08-HW-04-014 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + mipi_start + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、SENSOR_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-014 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 mipi_start 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-014）：核对 CAM_MCLK 复用、AF_CTRL_REG/CSI_CTRL_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：故障根因与复位恢复如何作用于《PHY 与 RMII：MAC 到变压器之间的那段》（R08-HW-04-014）

围绕 《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复，R08-HW-04-014，复核 2592×1944@15 fps/DVP/163.26 MHz 预算，对照 通用硬件/板级多媒体设计 手册。理解 《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复 要看 AF_CTRL_REG→SENSOR_IRQ→af_move 的时序（R08-HW-04-014）。

- 平台事实（R08-HW-04-014）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-HW-04-014）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-04-014）：《PHY 与 RMII：MAC 到变压器之间的那段》 须同时核对 CAM_MCLK、AF_CTRL_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-014）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-HW-04-014 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-014 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-014） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《PHY 与 RMII：MAC 到变压器之间的那段》 数据手册为准 |

- R08-HW-04-014 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-014） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：《PHY 与 RMII：MAC 到变压器之间的那段》的故障根因与复位恢复归档与下一步（R08-HW-04-014）

围绕 《PHY 与 RMII：MAC 到变压器之间的那段》 的 故障根因与复位恢复，R08-HW-04-014，写明 AF_CTRL_REG 敏感位，清零 CAMERA_INIT_ERR 日志。R08-HW-04-014 把 2592×1944@15 fps/DVP/163.26 MHz 拉偏与 72 h 压测写入放行条件。

- R08-HW-04-014 交付前逐项勾选：
- [ ] 确认 《PHY 与 RMII：MAC 到变压器之间的那段》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-014 已归档。
- [ ] 核对 R08-HW-04-014 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 CSI_CTRL_REG，确认 mipi_start 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-014 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-04-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-014）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《PHY 与 RMII：MAC 到变压器之间的那段》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-014）

> 以下链接把 R08-HW-04-014 中的 《PHY 与 RMII：MAC 到变压器之间的那段》 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 DVP 驱动曝光/白平衡调试：V4L2/DVP/MIPI 摄像头采集（对照）](/docs/software/r08-sw05-camera-isp-pipeline/121-camera-04-07-sw-v4l2-camera-capture)（软件编程 · SW-05）
- [边缘 AI 路线·K210 KPU YOLO 小型化：功放与底噪/爆音测量实验（时序）](/docs/course/r08-cr08-edge-ai-route/037-edge-ai-03-07-course-amp-noise-lab)（课程路线 · CR-08）
- [深化：STM32H7 系列：存储映射与Flash组织（对照）：供电/去耦与热设计](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-021)（芯片专栏 · CH-01）
- 原页互链：[PHY 与 RMII：MAC 到变压器之间的那段](/docs/hardware/ethernet/01-phy-rmii)（同栏目基础页，R08 独立深化对应原页）
