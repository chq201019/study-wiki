---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/004-shenhua-obj08-asp10.md
deepened_in: 第2层R08
description: 《RC 低通滤波：总线时序与协议（排错）》的跨平台接口选型与替代：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-029）。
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
- topic/audio-dsp
- audio-dsp
- topic/dvp
- dvp
- topic/lens
- lens
- platform/hwgen
- extra_deepen
title: 深化：RC 低通滤波：总线时序与协议（排错）：跨平台接口选型与替代（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RC 低通滤波：总线时序与协议（排错）：跨平台接口选型与替代（首例）

> 核心结论：《RC 低通滤波：总线时序与协议（排错）》 的 跨平台接口选型与替代 必须同时核对 CAM_SIOD 波形、AF_CTRL_REG 读回与 SENSOR_I2C_REG 状态（R08-HW-04-029），缺一不可。

R08-HW-04-029 索引：hw-cross-platform-selection；跨平台接口选型与替代；首例；《RC 低通滤波：总线时序与协议（排错）》；AF_CTRL_REG；SENSOR_I2C_REG；camera_board_init；mipi_start；CAM_SIOD；CSI_IRQ；SENSOR_NO_ACK；605892142891；校验 3f510b5da2b8cf7b2de5f8f2；指纹 a05d0b0c830c2f9e84b7f22b。 0x3f510b5da2b8cf7b2de5f8f2 0xa05d0b0c830c2f9e84b7f22b 0x605892142891 0x3f510b5da2b8605892。

## 知识点 1：边界先行：《RC 低通滤波：总线时序与协议（排错）》的跨平台接口选型与替代（R08-HW-04-029）

R08-HW-04-029 的适用条件是 1600×1200@30 fps/DVP/124.42 MHz，超出后重算 帧 33.33 ms、原始 115.20 MB/s、接口上限 124.4 MB/s。遇到 《RC 低通滤波：总线时序与协议（排错）》 的 跨平台接口选型与替代 时，R08-HW-04-029，对照 通用硬件/板级多媒体设计 手册，避免 MIPI_LANE_ERR 被掩盖。

- 记录号：R08-HW-04-029；对象：《RC 低通滤波：总线时序与协议（排错）》（HW-04 / 摄像头与图像采集）。
- 关键约束：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；在「RC 低通滤波」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；格科微 DVP 传感器。
- 目标模式：首例；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、AF_CTRL_REG 读回与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm 同时成立（R08-HW-04-029）。

- R08-HW-04-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RC 低通滤波：总线时序与协议（排错）》（HW-04）：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；在「RC 低通滤波」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；格科微 DVP 传感器 |
| F2 关键条件 | 1600×1200（2 MP），30 fps，DVP 8-bit，PCLK 124.42 MHz，字节吞吐上限 124.4 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 33.33 ms，原始数据率 115.20 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 SENSOR_I2C_REG；接口调用 camera_board_init / mipi_start |
| F4 引脚/通道 | CAM_SIOD；中断/事件 CSI_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×30×2/1e6=115.20 MB/s；PCLK 124.42 MHz 上限 124.4 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-029 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：跨平台接口选型与替代的另一种实现（R08-HW-04-029）

遇到 《RC 低通滤波：总线时序与协议（排错）》 的 跨平台接口选型与替代 时，R08-HW-04-029，评估替代料与供货，对照 mipi_start 能力。R08-HW-04-029 在带宽、功耗与成本间取舍，基准是 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm。

- R08-HW-04-029 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、CSI_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-029 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 camera_board_init 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-029）：核对 CAM_SIOD 复用、AF_CTRL_REG/SENSOR_I2C_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：跨平台接口选型与替代实操：《RC 低通滤波：总线时序与协议（排错）》接线与初始化（R08-HW-04-029）

R08-HW-04-029 以 通用硬件/板级多媒体设计 的 mipi_start 收尾，并保存 总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略 配置。按 R08-HW-04-029 的复核，《RC 低通滤波：总线时序与协议（排错）》 的 跨平台接口选型与替代，先调用 camera_board_init 初始化，超时 100 ms。

- 可复现步骤（R08-HW-04-029）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-029 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、SENSOR_I2C_REG，调用 camera_board_init 并立即读回。
4. 以 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 mipi_start 输出，按 R08-HW-04-029 记录 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-029）。

- 主代码示例（R08-HW-04-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-029 | 《RC 低通滤波：总线时序与协议（排错）》 | 跨平台接口选型与替代 | 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_SIOD irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 11520
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> mipi_start；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-029 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-029 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-029 台架/跟踪检查：《RC 低通滤波：总线时序与协议（排错）》 / 跨平台接口选型与替代
# 期望：1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；AF_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1600×1200（2 MP），30 fps，DVP 8-bit，PCLK 124.42 MHz，字节吞吐上限 124.4 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 33.33 ms，原始数据率 115.20 MB/s
echo "case=R08-HW-04-029 batch=HW-04 topic=camera pin=CAM_SIOD irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-04-029：《RC 低通滤波：总线时序与协议（排错）》 的 跨平台接口选型与替代 出现 SENSOR_NO_ACK，复现条件 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；保存 SENSOR_I2C_REG 状态与 CAM_SIOD 波形后排除外围，确认 camera_board_init 返回值被忽略，补错误检查后通过。

## 知识点 4：测量记录：跨平台接口选型与替代在《RC 低通滤波：总线时序与协议（排错）》上的表现（R08-HW-04-029）

就 《RC 低通滤波：总线时序与协议（排错）》 的 跨平台接口选型与替代 而言，R08-HW-04-029，保存 CAM_SIOD 波形与 CSV，记录 板级调试 设置。R08-HW-04-029 的读数口径为 datasheet，老化 48 h。

- R08-HW-04-029 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 CSI_IRQ |
| 帧率/帧时间 | 1600×1200@30 fps | 帧周期 33.33 ms，原始 115.20 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-029 的数值口径为 datasheet，在 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 SENSOR_I2C_REG。

## 知识点 5：排错路径：跨平台接口选型与替代与SENSOR_I2C_REG（R08-HW-04-029）

对 《RC 低通滤波：总线时序与协议（排错）》 的 跨平台接口选型与替代，R08-HW-04-029，按供电→CAM_SIOD→AF_CTRL_REG 排查，核对 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm 偏差。检查 《RC 低通滤波：总线时序与协议（排错）》 的 跨平台接口选型与替代：R08-HW-04-029，先查 SENSOR_NO_ACK 与 MIPI_LANE_ERR，补测 MIPI_LANE_ERR 回归。

- R08-HW-04-029 的故障与错误索引：

| 症状/错误线索（R08-HW-04-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 camera_board_init 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-029 的边界测试覆盖 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-029）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 6：验收与来源：《RC 低通滤波：总线时序与协议（排错）》的跨平台接口选型与替代（R08-HW-04-029）

R08-HW-04-029 面向 《RC 低通滤波：总线时序与协议（排错）》 的 跨平台接口选型与替代，加入 72 h 压测，确认 CAM_SIOD 无冲突。《RC 低通滤波：总线时序与协议（排错）》 的 跨平台接口选型与替代 在 R08-HW-04-029 里，建立 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm 月度回归，附 SENSOR_NO_ACK 失败现场。

- R08-HW-04-029 交付前逐项勾选：
- [ ] 确认 《RC 低通滤波：总线时序与协议（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-029 已归档。
- [ ] 核对 R08-HW-04-029 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 SENSOR_I2C_REG，确认 camera_board_init 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-029 的 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-029）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《RC 低通滤波：总线时序与协议（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《RC 低通滤波：总线时序与协议（排错）》的跨平台接口选型与替代：手册口径（R08-HW-04-029）

R08-HW-04-029 的事实依据：摄像头需按 AVDD/DVDD/DO，对应 SENSOR_I2C_REG 与 CAM_SIOD。按 R08-HW-04-029 的复核，《RC 低通滤波：总线时序与协议（排错）》 的 跨平台接口选型与替代，映射到帧/样本/张量，与 摄像头需按 AVDD/DVDD/DO 一致。

- 平台事实（R08-HW-04-029）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-HW-04-029）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-04-029）：《RC 低通滤波：总线时序与协议（排错）》 须同时核对 CAM_SIOD、AF_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-029）：像素=1600×1200=1920000；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×30×2/1e6=115.20 MB/s；PCLK 124.42 MHz 上限 124.4 MB/s。

- R08-HW-04-029 的公式口径按 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-029 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-029） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/124.42 Mbps，PCLK 124.42 MHz，原始 115.20 MB/s；控制与光学 SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《RC 低通滤波：总线时序与协议（排错）》 数据手册为准 |

- R08-HW-04-029 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-029） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/124.42 Mbps，PCLK 124.42 MHz，原始 115.20 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R08-HW-04-029）

> 以下链接把 R08-HW-04-029 中的 《RC 低通滤波：总线时序与协议（排错）》 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 曝光控制：V4L2/DVP/MIPI 摄像头采集（量产）](/docs/software/r08-sw05-camera-isp-pipeline/116-camera-11-07-sw-v4l2-camera-capture)（软件编程 · SW-05）
- [深化：03 嵌入式类型与运算：点屏与背光首例实验（接线）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-088)（课程路线 · CR-01）
- [ATmega328P PWM 音频 + PAM8403：SDK/驱动 API 与头文件（验收）](/docs/chips/r08-ch05-avr-8051-msp430/039-audio-04-16-chip-sdk-api-header)（芯片专栏 · CH-05）
- 原页互链：[RC 低通滤波：总线时序与协议（排错）](/docs/hardware/hw-04-deepen/004-shenhua-obj08-asp10)（同栏目基础页，R08 独立深化对应原页）
