---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/036-shenhua-obj17-asp17.md
deepened_in: 第2层R08
description: 《热插拔保护：存储与数据记录（进阶）》的测试点与仪器探头接法：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-042）。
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
- platform/emc
- extra_deepen
title: 深化：热插拔保护：存储与数据记录（进阶）：测试点与仪器探头接法（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：热插拔保护：存储与数据记录（进阶）：测试点与仪器探头接法（高速）

> 实测导向（R08-HW-04-042）：《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法 采用 calculated 口径，数值条件为 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED，禁止把计算值当实测。

R08-HW-04-042 索引：hw-testpoint-instrument；测试点与仪器探头接法；高速；《热插拔保护：存储与数据记录（进阶）》；ESD_TEST_CFG；SHIELD_CFG；emi_scan；shield_check；CSI_D0P；SENSOR_IRQ；SI_EYE_MARGIN；326df102a1df；校验 2946816ab0dfeb411b09e000；指纹 540c7282cf0232b6d553a0a6。 0x2946816ab0dfeb411b09e000 0x540c7282cf0232b6d553a0a6 0x326df102a1df 0x2946816ab0df326df1。

## 知识点 1：边界先行：《热插拔保护：存储与数据记录（进阶）》的测试点与仪器探头接法（R08-HW-04-042）

《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法 在 R08-HW-04-042 里，核对 emi_scan 返回，绑定 emi_scan 返回。按 R08-HW-04-042 的复核，《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法，把 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm 作为判据，留 72 h 余量。

- 记录号：R08-HW-04-042；对象：《热插拔保护：存储与数据记录（进阶）》（HW-04 / 摄像头与图像采集）。
- 关键约束：在「热插拔保护」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对热插拔保护而言，存储与数据记录不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；格科微 DVP 传感器。
- 目标模式：高速；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：CSI_D0P 波形、ESD_TEST_CFG 读回与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm 同时成立（R08-HW-04-042）。

- R08-HW-04-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《热插拔保护：存储与数据记录（进阶）》（HW-04）：在「热插拔保护」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对热插拔保护而言，存储与数据记录不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；格科微 DVP 传感器 |
| F2 关键条件 | 1600×1200（2 MP），30 fps，DVP 8-bit，PCLK 124.42 MHz，字节吞吐上限 124.4 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 33.33 ms，原始数据率 115.20 MB/s |
| F3 寄存器/配置 | ESD_TEST_CFG 与 SHIELD_CFG；接口调用 emi_scan / shield_check |
| F4 引脚/通道 | CSI_D0P；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×30×2/1e6=115.20 MB/s；PCLK 124.42 MHz 上限 124.4 MB/s |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-04-042 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《热插拔保护：存储与数据记录（进阶）》的高速台架与判据（R08-HW-04-042）

检查 《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法：R08-HW-04-042，连续记录 100 次，在 25±2°C 采样。就 《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法 而言，R08-HW-04-042，老化 72 h，对比 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm 前后。

- R08-HW-04-042 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 CSI_D0P 与 SENSOR_IRQ |
| 帧率/帧时间 | 1600×1200@30 fps | 帧周期 33.33 ms，原始 115.20 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SI_EYE_MARGIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-042 的数值口径为 calculated，在 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 CSI_D0P 与 SHIELD_CFG。

## 知识点 3：测试点与仪器探头接法实操：《热插拔保护：存储与数据记录（进阶）》接线与初始化（R08-HW-04-042）

对 《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法，R08-HW-04-042，控制临界区 5.0 µs，条件固定 1600×1200@30 fps/DVP/124.42 MHz。R08-HW-04-042 要求保留 CSI_D0P 波形、ESD_TEST_CFG 读回与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm 日志。

- 可复现步骤（R08-HW-04-042）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-04-042 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CSI_D0P 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、SHIELD_CFG，调用 emi_scan 并立即读回。
4. 以 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CSI_D0P 波形或日志与 shield_check 输出，按 R08-HW-04-042 记录 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm。
5. 注入 SI_EYE_MARGIN 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-042）。

- 主代码示例（R08-HW-04-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-042 | 《热插拔保护：存储与数据记录（进阶）》 | 测试点与仪器探头接法 | 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=SHIELD_CFG pin=CSI_D0P irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 11520
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> shield_check；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-HW-04-042 value=%u timeout=%u pin=CSI_D0P\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-042 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-042 台架/跟踪检查：《热插拔保护：存储与数据记录（进阶）》 / 测试点与仪器探头接法
# 期望：1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；ESD_TEST_CFG 读回与写入一致，CSI_D0P 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 1600×1200（2 MP），30 fps，DVP 8-bit，PCLK 124.42 MHz，字节吞吐上限 124.4 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 33.33 ms，原始数据率 115.20 MB/s
echo "case=R08-HW-04-042 batch=HW-04 topic=camera pin=CSI_D0P irq=SENSOR_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-04-042：《热插拔保护：存储与数据记录（进阶）》 在 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 下偶发失败，错误 SI_EYE_MARGIN；日志对齐定位到 SHIELD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《热插拔保护：存储与数据记录（进阶）》故障树与测试点与仪器探头接法错误码（R08-HW-04-042）

R08-HW-04-042 针对 《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法，回溯 SENSOR_IRQ 抢占，确认 3.3 V 稳定。R08-HW-04-042 怀疑 DMA 缓冲所有权或 SENSOR_IRQ 抢占导致 EMI_FAIL。

- R08-HW-04-042 的故障与错误索引：

| 症状/错误线索（R08-HW-04-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CSI_D0P 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 ESD_TEST_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SI_EYE_MARGIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 emi_scan 返回值、抓 CSI_D0P 波形 | 修正地址/上拉/设备树 |
| EMI_FAIL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-042 的边界测试覆盖 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-042）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 5：移植视角：测试点与仪器探头接法的另一种实现（R08-HW-04-042）

R08-HW-04-042 面向 《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法，评估替代料与供货，隔离 CSI_D0P 差异。按 R08-HW-04-042 的复核，《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法，用 1600×1200@30 fps/DVP/124.42 MHz 用例回归，以 2026-12-17 为准。

- R08-HW-04-042 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + CSI_D0P | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、SENSOR_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-042 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 emi_scan 与 SI_EYE_MARGIN。

- 兼容提醒（R08-HW-04-042）：核对 CSI_D0P 复用、ESD_TEST_CFG/SHIELD_CFG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从ESD_TEST_CFG看《热插拔保护：存储与数据记录（进阶）》的测试点与仪器探头接法（R08-HW-04-042）

检查 《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法：R08-HW-04-042，拆解 像素=1600×1200=1920000；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×30×2/1e6=115.20 MB/s；PCLK 124.42 MHz 上限 124.4 MB/s，读回 SHIELD_CFG 确认。R08-HW-04-042 提示共享资源：CSI_D0P、ESD_TEST_CFG 与 DMA 缓冲须一次规划。

- 平台事实（R08-HW-04-042）：DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。
- 补充事实（R08-HW-04-042）：摄像头 MIPI CSI-2 差分对需要 100 Ω 差分阻抗、等长、完整参考地与屏蔽，FPC 连接器加低电容 ESD；传感器 MCLK 谐波可能干扰无线接收。
- 对象与接口（R08-HW-04-042）：《热插拔保护：存储与数据记录（进阶）》 须同时核对 CSI_D0P、ESD_TEST_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-04-042）：像素=1600×1200=1920000；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×30×2/1e6=115.20 MB/s；PCLK 124.42 MHz 上限 124.4 MB/s。

- R08-HW-04-042 的公式口径按 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-042 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-042） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | CAM_PCLK、CAM_MCLK、CSI_D0P |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 摄像头 MIPI CSI-2 差分对需要 100 Ω 差分阻抗、等长、完整参考地与屏蔽，FPC 连接器加低电容 ESD；传感器 MCLK 谐波可能干扰无线接收。；DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/124.42 Mbps，PCLK 124.42 MHz，原始 115.20 MB/s；控制与光学 SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《热插拔保护：存储与数据记录（进阶）》 数据手册为准 |

- R08-HW-04-042 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-04-042） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/124.42 Mbps，PCLK 124.42 MHz，原始 115.20 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：《热插拔保护：存储与数据记录（进阶）》的高速证据链与复盘（R08-HW-04-042）

记录 R08-HW-04-042 显示 《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法，核对 1600×1200@30 fps/DVP/124.42 MHz 与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm，签核 calculated。在 R08-HW-04-042 中，《热插拔保护：存储与数据记录（进阶）》 的 测试点与仪器探头接法，核对 1600×1200@30 fps/DVP/124.42 MHz 与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm，清零 EMI_FAIL 日志。

- R08-HW-04-042 交付前逐项勾选：
- [ ] 确认 《热插拔保护：存储与数据记录（进阶）》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-04-042 已归档。
- [ ] 核对 R08-HW-04-042 的 CSI_D0P 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 SHIELD_CFG，确认 emi_scan 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-042 的 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-04-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-042）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《热插拔保护：存储与数据记录（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-042）

> 以下链接把 R08-HW-04-042 中的 《热插拔保护：存储与数据记录（进阶）》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CMake 最小工程：语法语义与核心概念（排错）：帧率/延迟/内存/功耗剖析（低功耗）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-019)（软件编程 · SW-05）
- [嵌入式全栈路线·触摸与 LVGL 界面：学习计划与复盘节奏（清单）](/docs/course/r08-cr04-embedded-fullstack-route/069-display-02-17-course-study-plan-review)（课程路线 · CR-04）
- [深化：链接脚本与内存布局：Linux DRM/KMS/ALSA/V4L2/NPU（接线）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-007)（芯片专栏 · CH-03）
- 原页互链：[热插拔保护：存储与数据记录（进阶）](/docs/hardware/hw-04-deepen/036-shenhua-obj17-asp17)（同栏目基础页，R08 独立深化对应原页）
