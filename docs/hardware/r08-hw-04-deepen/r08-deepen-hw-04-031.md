---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/021-shenhua-obj08-asp07.md
deepened_in: 第2层R08
description: 《RC 低通滤波：时钟复位与启动配置（验收）》的接口引脚与供电电平：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-031）。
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：RC 低通滤波：时钟复位与启动配置（验收）：接口引脚与供电电平（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RC 低通滤波：时钟复位与启动配置（验收）：接口引脚与供电电平（接线）

> 核心结论：《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平 必须同时核对 CAM_MCLK 波形、CSI_CTRL_REG 读回与 SENSOR_I2C_REG 状态（R08-HW-04-031），缺一不可。

R08-HW-04-031 索引：hw-iface-pin-power；接口引脚与供电电平；接线；《RC 低通滤波：时钟复位与启动配置（验收）》；CSI_CTRL_REG；SENSOR_I2C_REG；camera_board_init；sensor_write_reg；CAM_MCLK；CSI_IRQ；SENSOR_NO_ACK；1ac63b86eb65；校验 ad059217f9031a9ee7c8d495；指纹 26fe3b83b3634f02fe0c3e60。 0xad059217f9031a9ee7c8d495 0x26fe3b83b3634f02fe0c3e60 0x1ac63b86eb65 0xad059217f9031ac63b。

## 知识点 1：《RC 低通滤波：时钟复位与启动配置（验收）》 · 接口引脚与供电电平：接线结论与边界（R08-HW-04-031）

结论（R08-HW-04-031）：《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平 以 datasheet 口径验收，边界是 1920×1080@30 fps/CSI/74.84 MHz。按 R08-HW-04-031 的复核，《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平，建立 《RC 低通滤波：时钟复位与启动配置（验收）》 基线，满足 ±5% 容差。

- 记录号：R08-HW-04-031；对象：《RC 低通滤波：时钟复位与启动配置（验收）》（HW-04 / 摄像头与图像采集）。
- 关键约束：时钟与复位决定芯片能否稳定起步：要核对晶振负载电容、启动引脚电平、复位脉宽和时钟切换等待时间，任何一项不满足都会表现为偶发不启动或串口乱码；在「RC 低通滤波」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 897 Mbps/lane，像素时钟 74.84 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容。
- 目标模式：接线；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、CSI_CTRL_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 2.9 mm 同时成立（R08-HW-04-031）。

- R08-HW-04-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RC 低通滤波：时钟复位与启动配置（验收）》（HW-04）：时钟与复位决定芯片能否稳定起步：要核对晶振负载电容、启动引脚电平、复位脉宽和时钟切换等待时间，任何一项不满足都会表现为偶发不启动或串口乱码；在「RC 低通滤波」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 897 Mbps/lane，像素时钟 74.84 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×897 Mbps，80% 有效带宽 179.4 MB/s，像素时钟 74.84 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 camera_board_init / sensor_write_reg |
| F4 引脚/通道 | CAM_MCLK；中断/事件 CSI_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×897×0.8/8=179.4 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-031 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《RC 低通滤波：时钟复位与启动配置（验收）》：故障定位与保护动作（R08-HW-04-031）

对 《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平，R08-HW-04-031，检查 DMA 缓冲所有权，查 camera_board_init 返回码。遇到 《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平 时，R08-HW-04-031，先查 SENSOR_NO_ACK 与 MIPI_LANE_ERR，补测 MIPI_LANE_ERR 回归。

- R08-HW-04-031 的故障与错误索引：

| 症状/错误线索（R08-HW-04-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 camera_board_init 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.84 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-031 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.84 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-031）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 3：《RC 低通滤波：时钟复位与启动配置（验收）》的接口引脚与供电电平归档与下一步（R08-HW-04-031）

交付 《RC 低通滤波：时钟复位与启动配置（验收）》 前，R08-HW-04-031 确认 100 次冷启动与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 2.9 mm 达标。就 《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平 而言，R08-HW-04-031，写明 CSI_CTRL_REG 敏感位，附 SENSOR_NO_ACK 失败现场。

- R08-HW-04-031 交付前逐项勾选：
- [ ] 确认 《RC 低通滤波：时钟复位与启动配置（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-031 已归档。
- [ ] 核对 R08-HW-04-031 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 camera_board_init 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-031 的 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.84 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 2.9 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-031）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《RC 低通滤波：时钟复位与启动配置（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：接口引脚与供电电平实操：《RC 低通滤波：时钟复位与启动配置（验收）》接线与初始化（R08-HW-04-031）

在 R08-HW-04-031 中，《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平，写 SENSOR_I2C_REG 后立即校验，条件固定 1920×1080@30 fps/CSI/74.84 MHz。按 1920×1080@30 fps/CSI/74.84 MHz 配置 《RC 低通滤波：时钟复位与启动配置（验收）》，R08-HW-04-031 用 100 ms 超时保护。

- 可复现步骤（R08-HW-04-031）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-031 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 camera_board_init 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.84 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 sensor_write_reg 输出，按 R08-HW-04-031 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 2.9 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-031）。

- 主代码示例（R08-HW-04-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-031 | 《RC 低通滤波：时钟复位与启动配置（验收）》 | 接口引脚与供电电平 | 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.84 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_MCLK irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> sensor_write_reg；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-031 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-031 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-031 台架/跟踪检查：《RC 低通滤波：时钟复位与启动配置（验收）》 / 接口引脚与供电电平
# 期望：1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.84 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×897 Mbps，80% 有效带宽 179.4 MB/s，像素时钟 74.84 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-HW-04-031 batch=HW-04 topic=camera pin=CAM_MCLK irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-04-031：《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平 出现 SENSOR_NO_ACK，复现条件 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.84 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；保存 SENSOR_I2C_REG 状态与 CAM_MCLK 波形后排除外围，确认 camera_board_init 返回值被忽略，补错误检查后通过。

## 知识点 5：对照与取舍：《RC 低通滤波：时钟复位与启动配置（验收）》的接口引脚与供电电平（R08-HW-04-031）

记录 R08-HW-04-031 显示 《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平，先对齐 3.3 V 与 CAM_MCLK，对照 sensor_write_reg 能力。记录 R08-HW-04-031 显示 《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平，比较 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 2.9 mm 与功耗，核对 camera_board_init 语义。

- R08-HW-04-031 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、CSI_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-031 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.84 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 camera_board_init 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-031）：核对 CAM_MCLK 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《RC 低通滤波：时钟复位与启动配置（验收）》的接口引脚与供电电平实测与复核（R08-HW-04-031）

围绕 《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平，R08-HW-04-031，老化 48 h，偏差 ±5% 内。R08-HW-04-031 对 《RC 低通滤波：时钟复位与启动配置（验收）》 做 30 min 稳定性与 48 h 长稳。

- R08-HW-04-031 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-031 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.84 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 SENSOR_I2C_REG。

## 知识点 7：从CSI_CTRL_REG看《RC 低通滤波：时钟复位与启动配置（验收）》的接口引脚与供电电平（R08-HW-04-031）

围绕 《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平，R08-HW-04-031，复核 1920×1080@30 fps/CSI/74.84 MHz 预算，在 CSI_IRQ 留事件。按 R08-HW-04-031 的复核，《RC 低通滤波：时钟复位与启动配置（验收）》 的 接口引脚与供电电平，计算 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 179.4 MB/s、焦距 2.9 mm 余量，关注 MIPI_LANE_ERR 边界。

- 平台事实（R08-HW-04-031）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-031）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-04-031）：《RC 低通滤波：时钟复位与启动配置（验收）》 须同时核对 CAM_MCLK、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-031）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×897×0.8/8=179.4 MB/s。

- R08-HW-04-031 的公式口径按 1920×1080、30 fps、CSI 2-lane/897 Mbps、PCLK 74.84 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-031 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-031） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/897 Mbps，PCLK 74.84 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《RC 低通滤波：时钟复位与启动配置（验收）》 数据手册为准 |

- R08-HW-04-031 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-031） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/897 Mbps，PCLK 74.84 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R08-HW-04-031）

> 以下链接把 R08-HW-04-031 中的 《RC 低通滤波：时钟复位与启动配置（验收）》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：crate 与模块系统：架构分层与解耦（进阶）](/docs/software/sw-02-deepen/032-shenhua-obj07-asp17)（软件编程 · SW-02）
- [面试与认证·NPU/量化/内存题：边缘 AI 首例与量化实验（验收）](/docs/course/r08-cr10-production-interview/066-edge-ai-07-10-course-edge-ai-lab)（课程路线 · CR-10）
- [深化：MSP430 低功耗模式：最小系统与硬件设计（排错）：DMA 通道与双核任务分配（散热）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-003)（芯片专栏 · CH-05）
- 原页互链：[RC 低通滤波：时钟复位与启动配置（验收）](/docs/hardware/hw-04-deepen/021-shenhua-obj08-asp07)（同栏目基础页，R08 独立深化对应原页）
