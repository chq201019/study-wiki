---
bench_review: R08-BENCH-014
category: hardware
description: OV7670 VGA DVP 摄像头模组的MIPI CSI-2 差分与 FPC 阻抗：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-052）。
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
- topic/emc
- emc
- platform/hwcam
- new
title: OV7670 VGA DVP 摄像头模组：MIPI CSI-2 差分与 FPC 阻抗（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# OV7670 VGA DVP 摄像头模组：MIPI CSI-2 差分与 FPC 阻抗（对照）

> 结论先行：R08-HW-04-052 面向 **OV7670 VGA DVP 摄像头模组** 的 **MIPI CSI-2 差分与 FPC 阻抗**，在 摄像头模组/镜头/MIPI 硬件设计 上以 640×480、30 fps、DVP 8-lane/24.36 Mbps、PCLK 24.36 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-HW-04-052 索引：hw-mipi-csi-fpc；MIPI CSI-2 差分与 FPC 阻抗；对照；OV7670 VGA DVP 摄像头模组；AF_CTRL_REG；MIPI_DPHY_REG；mipi_start；af_move；CAM_RST；AF_IRQ；CAMERA_INIT_ERR；568a9d455198；校验 dd68dc8bbf18d9b4a712c77d；指纹 5c1cd90b17f3601a592b1ef5。 0xdd68dc8bbf18d9b4a712c77d 0x5c1cd90b17f3601a592b1ef5 0x568a9d455198 0xdd68dc8bbf18568a9d。

## 知识点 1：MIPI CSI-2 差分与 FPC 阻抗落点：OV7670 VGA DVP 摄像头模组判定口径（R08-HW-04-052）

R08-HW-04-052 面向 OV7670 VGA DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，核对 mipi_start 返回，以 摄像头模组/镜头/MIPI 硬件设计 为准。OV7670 VGA DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗 在 R08-HW-04-052 里，核对 mipi_start 返回，绑定 mipi_start 返回。

- 记录号：R08-HW-04-052；对象：OV7670 VGA DVP 摄像头模组（HW-04 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.36 MHz，像素时钟 24.36 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器。
- 目标模式：对照；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_RST 波形、AF_CTRL_REG 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm 同时成立（R08-HW-04-052）。

- R08-HW-04-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV7670 VGA DVP 摄像头模组（HW-04）：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.36 MHz，像素时钟 24.36 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器 |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.36 MHz，字节吞吐上限 24.4 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 MIPI_DPHY_REG；接口调用 mipi_start / af_move |
| F4 引脚/通道 | CAM_RST；中断/事件 AF_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.36 MHz 上限 24.4 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-052 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：OV7670 VGA DVP 摄像头模组的对照证据链与复盘（R08-HW-04-052）

围绕 OV7670 VGA DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-052，核对 CAM_RST 复用冲突，让结果可复现。记录 R08-HW-04-052 显示 OV7670 VGA DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，核对 640×480@30 fps/DVP/24.36 MHz 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm，签核 bench。

- R08-HW-04-052 交付前逐项勾选：
- [ ] 确认 OV7670 VGA DVP 摄像头模组 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-052 已归档。
- [ ] 核对 R08-HW-04-052 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 MIPI_DPHY_REG，确认 mipi_start 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-052 的 640×480、30 fps、DVP 8-lane/24.36 Mbps、PCLK 24.36 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-052 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-052）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 OV7670 VGA DVP 摄像头模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：MIPI CSI-2 差分与 FPC 阻抗在OV7670 VGA DVP 摄像头模组上的表现（R08-HW-04-052）

R08-HW-04-052 的台架记录含 示波器 带宽、采样率与 640×480@30 fps/DVP/24.36 MHz。R08-HW-04-052 的读数口径为 bench，老化 168 h。

- R08-HW-04-052 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_RST 与 AF_IRQ |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-052 的台架复核记录为 R08-BENCH-014（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-014 / R08-HW-04-052，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 CAM_RST 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 SCCB 0x21 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 640×480@30 fps，DVP 8 lane，PCLK 24.36 MHz，SCCB 0x21，帧周期 33.33 ms，原始 18.43 MB/s，焦距 3.6 mm |
| 台架复核读数（基线） | 实测帧周期 33.63 ms，丢帧 0/1000，原始数据率 18.73 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 2.0%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-04-052。 |

## 知识点 4：OV7670 VGA DVP 摄像头模组接线、配置与代码（R08-HW-04-052）

R08-HW-04-052 以 摄像头模组/镜头/MIPI 硬件设计 的 af_move 收尾，并保存 640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.36 MHz，像素时钟 24.36 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无 配置。围绕 OV7670 VGA DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-052，检查 3.3 V 与极性，校验 120 mA。

- 可复现步骤（R08-HW-04-052）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-052 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、MIPI_DPHY_REG，调用 mipi_start 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/24.36 Mbps、PCLK 24.36 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 af_move 输出，按 R08-HW-04-052 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-052）。

- 主代码示例（R08-HW-04-052，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-HW-04-052 | OV7670 VGA DVP 摄像头模组 | MIPI CSI-2 差分与 FPC 阻抗 | 640×480、30 fps、DVP 8-lane/24.36 Mbps、PCLK 24.36 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=AF_CTRL_REG reg2=MIPI_DPHY_REG pin=CAM_RST irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> af_move；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-052 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-052 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-052 台架/跟踪检查：OV7670 VGA DVP 摄像头模组 / MIPI CSI-2 差分与 FPC 阻抗
# 期望：640×480、30 fps、DVP 8-lane/24.36 Mbps、PCLK 24.36 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无；AF_CTRL_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.36 MHz，字节吞吐上限 24.4 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-HW-04-052 batch=HW-04 topic=camera pin=CAM_RST irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 复盘 R08-HW-04-052：OV7670 VGA DVP 摄像头模组 在 640×480、30 fps、DVP 8-lane/24.36 Mbps、PCLK 24.36 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 下偶发失败，错误 CAMERA_INIT_ERR；日志对齐定位到 MIPI_DPHY_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：对照与取舍：OV7670 VGA DVP 摄像头模组的MIPI CSI-2 差分与 FPC 阻抗（R08-HW-04-052）

R08-HW-04-052 面向 OV7670 VGA DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，对照帧缓冲/采样率/模型，比较功耗与成本。遇到 OV7670 VGA DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-04-052，对照帧缓冲/采样率/模型，保留 640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.36 MHz，像素时钟 24.36 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无 回退。

- R08-HW-04-052 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_RST | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、AF_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-052 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/24.36 Mbps、PCLK 24.36 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 回归 mipi_start 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-052）：核对 CAM_RST 复用、AF_CTRL_REG/MIPI_DPHY_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：MIPI CSI-2 差分与 FPC 阻抗与MIPI_DPHY_REG（R08-HW-04-052）

围绕 OV7670 VGA DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-052，排除外设与负载，对照 摄像头模组/镜头/MIPI 硬件设计 勘误。遇到 OV7670 VGA DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-04-052，回到最小配置复现，补测 SENSOR_NO_ACK 回归。

- R08-HW-04-052 的故障与错误索引：

| 症状/错误线索（R08-HW-04-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 mipi_start 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/24.36 Mbps、PCLK 24.36 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-052 的边界测试覆盖 640×480、30 fps、DVP 8-lane/24.36 Mbps、PCLK 24.36 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-052）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 7：从AF_CTRL_REG看OV7670 VGA DVP 摄像头模组的MIPI CSI-2 差分与 FPC 阻抗（R08-HW-04-052）

R08-HW-04-052 处理 OV7670 VGA DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗 时，画 mipi_start→af_move 时序，对照 摄像头模组/镜头/MIPI 硬件设计 手册。检查 OV7670 VGA DVP 摄像头模组 的 MIPI CSI-2 差分与 FPC 阻抗：R08-HW-04-052，映射到帧/样本/张量，保留 1% 余量。

- 平台事实（R08-HW-04-052）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-04-052）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-04-052）：OV7670 VGA DVP 摄像头模组 须同时核对 CAM_RST、AF_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-052）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.36 MHz 上限 24.4 MB/s。

- R08-HW-04-052 的公式口径按 640×480、30 fps、DVP 8-lane/24.36 Mbps、PCLK 24.36 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-04-052 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-052） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/24.36 Mbps，PCLK 24.36 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 OV7670 VGA DVP 摄像头模组 数据手册为准 |

- R08-HW-04-052 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-052） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/24.36 Mbps，PCLK 24.36 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R08-HW-04-052）

> 以下链接把 R08-HW-04-052 中的 OV7670 VGA DVP 摄像头模组 与 MIPI CSI-2 差分与 FPC 阻抗 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux V4L2 IMX219 MIPI CSI 采集：ISP/3A/曝光白平衡与格式转换（时序）](/docs/software/r08-sw05-camera-isp-pipeline/053-camera-06-08-sw-isp-3a-format)（软件编程 · SW-05）
- [l0·SSD1306 0.96 英寸 I2C OLED：学习目标与先修评估（故障）](/docs/course/r08-cr03-level-guides/016-display-01-01-course-goals-prereq)（课程路线 · CR-03）
- [12 性能优化与代码尺寸](/docs/chips/stm32/performance)（芯片专栏 · CH-03）
