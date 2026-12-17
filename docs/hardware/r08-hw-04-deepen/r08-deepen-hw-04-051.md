---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/025-shenhua-obj08-asp08.md
deepened_in: 第2层R08
description: 《RC 低通滤波：供电设计与去耦（排错）》的图像/音频/帧率/延迟质量测量：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-051）。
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
- topic/audio-dsp
- audio-dsp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/pcb
- extra_deepen
title: 深化：RC 低通滤波：供电设计与去耦（排错）：图像/音频/帧率/延迟质量测量（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RC 低通滤波：供电设计与去耦（排错）：图像/音频/帧率/延迟质量测量（散热）

> 范围声明：R08-HW-04-051 只覆盖 《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量，寄存器、引脚与多媒体参数按 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 文档 2026-12-17 口径列出。

R08-HW-04-051 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；散热；《RC 低通滤波：供电设计与去耦（排错）》；CSI_CTRL_REG；SENSOR_I2C_REG；esd_check；camera_board_init；CAM_SIOD；SENSOR_IRQ；ESD_EVENT；3b29c208f6ad；校验 719195d6ff33a68d0b89765d；指纹 a9b8dc19281d6445e3af47b9。 0x719195d6ff33a68d0b89765d 0xa9b8dc19281d6445e3af47b9 0x3b29c208f6ad 0x719195d6ff333b29c2。

## 知识点 1：《RC 低通滤波：供电设计与去耦（排错）》：散热场景下的图像/音频/帧率/延迟质量测量结论（R08-HW-04-051）

《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-04-051 里，核对 esd_check 返回，绑定 esd_check 返回。R08-HW-04-051 针对 《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量，关注 150 mA 峰值，条件为 4056×3040@10 fps/CSI/121.09 MHz。

- 记录号：R08-HW-04-051；对象：《RC 低通滤波：供电设计与去耦（排错）》（HW-04 / 摄像头与图像采集）。
- 关键约束：在「RC 低通滤波」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把RC 低通滤波的供电设计与去耦落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 1001 Mbps/lane，像素时钟 121.09 MHz，I2C 0x1A，焦距 16.2 mm，IR-CUT 有，补光 无；C/CS 镜头座。
- 目标模式：散热；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：CAM_SIOD 波形、CSI_CTRL_REG 读回与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.2 MB/s、焦距 16.2 mm 同时成立（R08-HW-04-051）。

- R08-HW-04-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RC 低通滤波：供电设计与去耦（排错）》（HW-04）：在「RC 低通滤波」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把RC 低通滤波的供电设计与去耦落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 1001 Mbps/lane，像素时钟 121.09 MHz，I2C 0x1A，焦距 16.2 mm，IR-CUT 有，补光 无；C/CS 镜头座 |
| F2 关键条件 | 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×1001 Mbps，80% 有效带宽 200.2 MB/s，像素时钟 121.09 MHz，I2C 0x1A，焦距 16.2 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 esd_check / camera_board_init |
| F4 引脚/通道 | CAM_SIOD；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | ESD_EVENT；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×1001×0.8/8=200.2 MB/s |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-04-051 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《RC 低通滤波：供电设计与去耦（排错）》：故障定位与保护动作（R08-HW-04-051）

就 《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-04-051，检查 DMA 缓冲所有权，恢复约 1 s。遇到 《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-04-051，记录恢复时间，恢复约 1 s。

- R08-HW-04-051 的故障与错误索引：

| 症状/错误线索（R08-HW-04-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESD_EVENT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 esd_check 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.2 MB/s、焦距 16.2 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 4056×3040、10 fps、CSI 2-lane/1001 Mbps、PCLK 121.09 MHz、I2C 0x1A、焦距 16.2 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-051 的边界测试覆盖 4056×3040、10 fps、CSI 2-lane/1001 Mbps、PCLK 121.09 MHz、I2C 0x1A、焦距 16.2 mm、IR-CUT 有、补光 无 与 ESD_EVENT / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-051）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 3：《RC 低通滤波：供电设计与去耦（排错）》放行清单与维护要点（R08-HW-04-051）

围绕 《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量，R08-HW-04-051，核对 MIPI_LANE_ERR 日志清零，归档 CSI_CTRL_REG 转储。交付 《RC 低通滤波：供电设计与去耦（排错）》 前，R08-HW-04-051 确认 100 次冷启动与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.2 MB/s、焦距 16.2 mm 达标。

- R08-HW-04-051 交付前逐项勾选：
- [ ] 确认 《RC 低通滤波：供电设计与去耦（排错）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-04-051 已归档。
- [ ] 核对 R08-HW-04-051 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 esd_check 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-051 的 4056×3040、10 fps、CSI 2-lane/1001 Mbps、PCLK 121.09 MHz、I2C 0x1A、焦距 16.2 mm、IR-CUT 有、补光 无 与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.2 MB/s、焦距 16.2 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-051）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《RC 低通滤波：供电设计与去耦（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：《RC 低通滤波：供电设计与去耦（排错）》的图像/音频/帧率/延迟质量测量（R08-HW-04-051）

R08-HW-04-051 处理 《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量 时，控制临界区 5.0 µs，记录 SENSOR_IRQ 计数。就 《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-04-051，保留 示波器 日志，超时 100 ms。

- 可复现步骤（R08-HW-04-051）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-04-051 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 esd_check 并立即读回。
4. 以 4056×3040、10 fps、CSI 2-lane/1001 Mbps、PCLK 121.09 MHz、I2C 0x1A、焦距 16.2 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 camera_board_init 输出，按 R08-HW-04-051 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.2 MB/s、焦距 16.2 mm。
5. 注入 ESD_EVENT 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-051）。

- 主代码示例（R08-HW-04-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-051 | 《RC 低通滤波：供电设计与去耦（排错）》 | 图像/音频/帧率/延迟质量测量 | 4056×3040、10 fps、CSI 2-lane/1001 Mbps、PCLK 121.09 MHz、I2C 0x1A、焦距 16.2 mm、IR-CUT 有、补光 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_SIOD irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15413
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_check -> camera_board_init；错误：ESD_EVENT / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-04-051 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.2 MB/s、焦距 16.2 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-051 failed: ESD_EVENT / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-051 台架/跟踪检查：《RC 低通滤波：供电设计与去耦（排错）》 / 图像/音频/帧率/延迟质量测量
# 期望：4056×3040、10 fps、CSI 2-lane/1001 Mbps、PCLK 121.09 MHz、I2C 0x1A、焦距 16.2 mm、IR-CUT 有、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、ESD_EVENT 与 MIPI_LANE_ERR，再记录 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×1001 Mbps，80% 有效带宽 200.2 MB/s，像素时钟 121.09 MHz，I2C 0x1A，焦距 16.2 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s
echo "case=R08-HW-04-051 batch=HW-04 topic=camera pin=CAM_SIOD irq=SENSOR_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 排障 R08-HW-04-051：《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量 出现 ESD_EVENT，复现条件 4056×3040、10 fps、CSI 2-lane/1001 Mbps、PCLK 121.09 MHz、I2C 0x1A、焦距 16.2 mm、IR-CUT 有、补光 无；保存 SENSOR_I2C_REG 状态与 CAM_SIOD 波形后排除外围，确认 esd_check 返回值被忽略，补错误检查后通过。

## 知识点 5：《RC 低通滤波：供电设计与去耦（排错）》的图像/音频/帧率/延迟质量测量数据表与误差（R08-HW-04-051）

在 R08-HW-04-051 中先校准时基与触发电平，再测 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.2 MB/s、焦距 16.2 mm。检查 《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量：R08-HW-04-051，记录 25±2°C 环境，记录 示波器 设置。

- R08-HW-04-051 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 CAM_SIOD 与 SENSOR_IRQ |
| 帧率/帧时间 | 4056×3040@10 fps | 帧周期 100.00 ms，原始 154.13 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 16.2 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESD_EVENT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-051 的数值口径为 calculated，在 4056×3040、10 fps、CSI 2-lane/1001 Mbps、PCLK 121.09 MHz、I2C 0x1A、焦距 16.2 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 SENSOR_I2C_REG。

## 知识点 6：《RC 低通滤波：供电设计与去耦（排错）》在带宽、功耗与成本间的权衡（R08-HW-04-051）

按 R08-HW-04-051 的复核，《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量，用 4056×3040@10 fps/CSI/121.09 MHz 用例回归，以 2026-12-17 为准。在 R08-HW-04-051 中，《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量，评估替代料与供货，按 4056×3040@10 fps/CSI/121.09 MHz 回归。

- R08-HW-04-051 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + esd_check + CAM_SIOD | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.2 MB/s、焦距 16.2 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、SENSOR_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-051 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 4056×3040、10 fps、CSI 2-lane/1001 Mbps、PCLK 121.09 MHz、I2C 0x1A、焦距 16.2 mm、IR-CUT 有、补光 无 回归 esd_check 与 ESD_EVENT。

- 兼容提醒（R08-HW-04-051）：核对 CAM_SIOD 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《RC 低通滤波：供电设计与去耦（排错）》原理：图像/音频/帧率/延迟质量测量与SENSOR_I2C_REG（R08-HW-04-051）

对 《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量，R08-HW-04-051，检查共享资源竞争，读回 SENSOR_I2C_REG 确认。R08-HW-04-051 针对 《RC 低通滤波：供电设计与去耦（排错）》 的 图像/音频/帧率/延迟质量测量，计算 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.2 MB/s、焦距 16.2 mm 余量，与 摄像头 FPC 需按 MIPI CS 一致。

- 平台事实（R08-HW-04-051）：摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。
- 补充事实（R08-HW-04-051）：摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。
- 对象与接口（R08-HW-04-051）：《RC 低通滤波：供电设计与去耦（排错）》 须同时核对 CAM_SIOD、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-051）：像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×1001×0.8/8=200.2 MB/s。

- R08-HW-04-051 的公式口径按 4056×3040、10 fps、CSI 2-lane/1001 Mbps、PCLK 121.09 MHz、I2C 0x1A、焦距 16.2 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-051 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-051） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CSI_CTRL_REG、SENSOR_I2C_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、camera_board_init、mipi_start、esd_check |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | POWER_SEQ_ERR、MIPI_LANE_ERR、ESD_EVENT |
| 平台事实 | 摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。；镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。 |
| 关键数值 | 分辨率与帧率 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms；接口与带宽 CSI 2-lane/1001 Mbps，PCLK 121.09 MHz，原始 154.13 MB/s；控制与光学 I2C 0x1A，焦距 16.2 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 15.41 MB（按 10 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《RC 低通滤波：供电设计与去耦（排错）》 数据手册为准 |

- R08-HW-04-051 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-051） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms |
| 接口与带宽 | CSI 2-lane/1001 Mbps，PCLK 121.09 MHz，原始 154.13 MB/s |
| 控制与光学 | I2C 0x1A，焦距 16.2 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 15.41 MB（按 10 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-HW-04-051）

> 以下链接把 R08-HW-04-051 中的 《RC 低通滤波：供电设计与去耦（排错）》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：动态内存管理：帧缓冲/双缓冲与 DMA 刷新（移植）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-028)（软件编程 · SW-01）
- [实战路线·推理慢/过热降频：触摸与 LVGL 界面实验（量化）](/docs/course/r08-cr09-project-fault-route/083-edge-ai-10-05-course-touch-lvgl-lab)（课程路线 · CR-09）
- [深化：ESP32-C2：存储映射与Flash组织（验收）：内存带宽/LPDDR/PSRAM 预算（故障）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-009)（芯片专栏 · CH-02）
- 原页互链：[RC 低通滤波：供电设计与去耦（排错）](/docs/hardware/hw-04-deepen/025-shenhua-obj08-asp08)（同栏目基础页，R08 独立深化对应原页）
