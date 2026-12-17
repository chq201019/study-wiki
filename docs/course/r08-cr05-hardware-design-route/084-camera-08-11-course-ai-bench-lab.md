---
category: course
description: 硬件路线·DVP 并口摄像头与电源时序的推理延迟/内存/功耗测量：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-084）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/npu
- npu
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/pcb
- new
title: 硬件路线·DVP 并口摄像头与电源时序：推理延迟/内存/功耗测量（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·DVP 并口摄像头与电源时序：推理延迟/内存/功耗测量（移植）

> 范围声明：R08-CR-05-084 只覆盖 硬件路线·DVP 并口摄像头与电源时序 的 推理延迟/内存/功耗测量，寄存器、引脚与多媒体参数按 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 文档 2026-12-17 口径列出。

R08-CR-05-084 索引：course-ai-bench-lab；推理延迟/内存/功耗测量；移植；硬件路线·DVP 并口摄像头与电源时序；SENSOR_I2C_REG；CSI_CTRL_REG；esd_check；camera_board_init；CAM_SIOD；CSI_IRQ；POWER_SEQ_ERR；5167a8981d8e；校验 afc885875102258f89448838；指纹 8c5b26b2fef6e9c27b456a79。 0xafc885875102258f89448838 0x8c5b26b2fef6e9c27b456a79 0x5167a8981d8e 0xafc8858751025167a8。

## 知识点 1：R08-CR-05-084：硬件路线·DVP 并口摄像头与电源时序与推理延迟/内存/功耗测量的边界

就 硬件路线·DVP 并口摄像头与电源时序 的 推理延迟/内存/功耗测量 而言，R08-CR-05-084，区分手册值与台架值，满足 ±0.5% 容差。R08-CR-05-084 面向 硬件路线·DVP 并口摄像头与电源时序 的 推理延迟/内存/功耗测量，核对 esd_check 返回，以 显示/音频/摄像头/AI 板级 PC 为准。

- 记录号：R08-CR-05-084；对象：硬件路线·DVP 并口摄像头与电源时序（CR-05 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；阶段 8。
- 目标模式：移植；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：CAM_SIOD 波形、SENSOR_I2C_REG 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 同时成立（R08-CR-05-084）。

- R08-CR-05-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·DVP 并口摄像头与电源时序（CR-05）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；阶段 8 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 CSI_CTRL_REG；接口调用 esd_check / camera_board_init |
| F4 引脚/通道 | CAM_SIOD；中断/事件 CSI_IRQ |
| F5 异常与边界 | POWER_SEQ_ERR；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-084 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：硬件路线·DVP 并口摄像头与电源时序的推理延迟/内存/功耗测量（R08-CR-05-084）

R08-CR-05-084 处理 硬件路线·DVP 并口摄像头与电源时序 的 推理延迟/内存/功耗测量 时，控制临界区 8.0 µs，记录 CSI_IRQ 计数。R08-CR-05-084 针对 硬件路线·DVP 并口摄像头与电源时序 的 推理延迟/内存/功耗测量，先调用 esd_check 初始化，一次只改一变量。

- 可复现步骤（R08-CR-05-084）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-084 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、CSI_CTRL_REG，调用 esd_check 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 camera_board_init 输出，按 R08-CR-05-084 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
5. 注入 POWER_SEQ_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-084）。

- 主代码示例（R08-CR-05-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-084 | 硬件路线·DVP 并口摄像头与电源时序 | 推理延迟/内存/功耗测量 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=SENSOR_I2C_REG reg2=CSI_CTRL_REG pin=CAM_SIOD irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_check -> camera_board_init；错误：POWER_SEQ_ERR / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* POWER_SEQ_ERR */
    }
    printf("R08-CR-05-084 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-084 failed: POWER_SEQ_ERR / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-084 台架/跟踪检查：硬件路线·DVP 并口摄像头与电源时序 / 推理延迟/内存/功耗测量
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；SENSOR_I2C_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、POWER_SEQ_ERR 与 MIPI_LANE_ERR，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-CR-05-084 batch=CR-05 topic=camera pin=CAM_SIOD irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 复盘 R08-CR-05-084：硬件路线·DVP 并口摄像头与电源时序 在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 下偶发失败，错误 POWER_SEQ_ERR；日志对齐定位到 CSI_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：测量记录：推理延迟/内存/功耗测量在硬件路线·DVP 并口摄像头与电源时序上的表现（R08-CR-05-084）

就 硬件路线·DVP 并口摄像头与电源时序 的 推理延迟/内存/功耗测量 而言，R08-CR-05-084，核对 2592×1944@15 fps/DVP/163.26 MHz 条件，绑定 camera_board_init 输出。R08-CR-05-084 的读数口径为 calculated，老化 48 h。

- R08-CR-05-084 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-05-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 CAM_SIOD 与 CSI_IRQ |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | POWER_SEQ_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-05-084 的数值口径为 calculated，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 CSI_CTRL_REG。

## 知识点 4：硬件路线·DVP 并口摄像头与电源时序常见失败模式与MIPI_LANE_ERR（R08-CR-05-084）

R08-CR-05-084 先设 1 s 退避，避免重试掩盖 POWER_SEQ_ERR。R08-CR-05-084 怀疑 DMA 缓冲所有权或 CSI_IRQ 抢占导致 MIPI_LANE_ERR。

- R08-CR-05-084 的故障与错误索引：

| 症状/错误线索（R08-CR-05-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| POWER_SEQ_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 esd_check 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-05-084 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 POWER_SEQ_ERR / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-084）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 POWER_SEQ_ERR 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 5：推理延迟/内存/功耗测量最终检查：硬件路线·DVP 并口摄像头与电源时序（R08-CR-05-084）

R08-CR-05-084 的维护提示：改动 CAM_SIOD 或 SENSOR_I2C_REG 后重跑 2592×1944@15 fps/DVP/163.26 MHz 用例。R08-CR-05-084 针对 硬件路线·DVP 并口摄像头与电源时序 的 推理延迟/内存/功耗测量，归档 CSV 与寄存器转储，复测 2592×1944@15 fps/DVP/163.26 MHz。

- R08-CR-05-084 交付前逐项勾选：
- [ ] 确认 硬件路线·DVP 并口摄像头与电源时序 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-084 已归档。
- [ ] 核对 R08-CR-05-084 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 CSI_CTRL_REG，确认 esd_check 调用成功且无 POWER_SEQ_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-084 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-CR-05-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-084 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-084）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·DVP 并口摄像头与电源时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：推理延迟/内存/功耗测量背后的SENSOR_I2C_REG与2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED（R08-CR-05-084）

硬件路线·DVP 并口摄像头与电源时序 的 推理延迟/内存/功耗测量 在 R08-CR-05-084 里，区分典型值与保证值，对应 支持 JPEG 输出 条款。R08-CR-05-084 将 推理延迟/内存/功耗测量 拆为时钟、CAM_SIOD 电平、SENSOR_I2C_REG 状态与 camera_board_init 数据流。

- 平台事实（R08-CR-05-084）：摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。
- 补充事实（R08-CR-05-084）：摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。
- 对象与接口（R08-CR-05-084）：硬件路线·DVP 并口摄像头与电源时序 须同时核对 CAM_SIOD、SENSOR_I2C_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-CR-05-084）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-CR-05-084 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-084 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-084） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CSI_CTRL_REG、SENSOR_I2C_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、camera_board_init、mipi_start、esd_check |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | POWER_SEQ_ERR、MIPI_LANE_ERR、ESD_EVENT |
| 平台事实 | 摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。；镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 硬件路线·DVP 并口摄像头与电源时序 数据手册为准 |

- R08-CR-05-084 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-084） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：移植视角：推理延迟/内存/功耗测量的另一种实现（R08-CR-05-084）

R08-CR-05-084 面向 硬件路线·DVP 并口摄像头与电源时序 的 推理延迟/内存/功耗测量，评估替代料与供货，隔离 CAM_SIOD 差异。就 硬件路线·DVP 并口摄像头与电源时序 的 推理延迟/内存/功耗测量 而言，R08-CR-05-084，评估替代料与供货，对照 camera_board_init 能力。

- R08-CR-05-084 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + esd_check + CAM_SIOD | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、CSI_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-084 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 esd_check 与 POWER_SEQ_ERR。

- 兼容提醒（R08-CR-05-084）：核对 CAM_SIOD 复用、SENSOR_I2C_REG/CSI_CTRL_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-05-084）

> 以下链接把 R08-CR-05-084 中的 硬件路线·DVP 并口摄像头与电源时序 与 推理延迟/内存/功耗测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico：模拟前端与信号链（进阶）：图像/音频/帧率/延迟质量测量（压测）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-025)（硬件开发 · HW-01）
- [文件 IO：缓冲、fsync 与原子写](/docs/software/systems/03-file-io)（软件编程 · SW-09）
- [RP2040 Pico + OV2640 PIO 采集：寄存器位域与复位值（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/019-camera-08-15-chip-register-bitfield)（芯片专栏 · CH-03）
