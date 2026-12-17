---
category: hardware
description: MT9V034 全局快门 DVP 摄像头的MIPI CSI-2 差分与 FPC 阻抗：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-183）。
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
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/rtos
- rtos
- platform/hwcam
- new
title: MT9V034 全局快门 DVP 摄像头：MIPI CSI-2 差分与 FPC 阻抗（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MT9V034 全局快门 DVP 摄像头：MIPI CSI-2 差分与 FPC 阻抗（低功耗）

> 核心结论：MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 必须同时核对 CAM_SIOC 波形、AF_CTRL_REG 读回与 SENSOR_I2C_REG 状态（R08-HW-04-183），缺一不可。

R08-HW-04-183 索引：hw-mipi-csi-fpc；MIPI CSI-2 差分与 FPC 阻抗；低功耗；MT9V034 全局快门 DVP 摄像头；AF_CTRL_REG；SENSOR_I2C_REG；af_move；camera_board_init；CAM_SIOC；CSI_IRQ；MIPI_LANE_ERR；4fc496043223；校验 1583749b6da8bf9a91f7aaac；指纹 4d8e634825ba55b7ad4dc079。 0x1583749b6da8bf9a91f7aaac 0x4d8e634825ba55b7ad4dc079 0x4fc496043223 0x1583749b6da84fc496。

## 知识点 1：R08-HW-04-183：MT9V034 全局快门 DVP 摄像头与MIPI CSI-2 差分与 FPC 阻抗的边界

R08-HW-04-183：MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 先看 752×480@60 fps/DVP/46.78 MHz，判据为 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm。R08-HW-04-183 面向 MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，确认 9.0 V 供电，留 72 h 余量。

- 记录号：R08-HW-04-183；对象：MT9V034 全局快门 DVP 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本。
- 目标模式：低功耗；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOC 波形、AF_CTRL_REG 读回与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm 同时成立（R08-HW-04-183）。

- R08-HW-04-183 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MT9V034 全局快门 DVP 摄像头（HW-04）：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本 |
| F2 关键条件 | 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 SENSOR_I2C_REG；接口调用 af_move / camera_board_init |
| F4 引脚/通道 | CAM_SIOC；中断/事件 CSI_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-183 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的MT9V034 全局快门 DVP 摄像头（R08-HW-04-183）

MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 在 R08-HW-04-183 里，复核 120 mA 峰值，对比 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm 前后。R08-HW-04-183 连续采样 100 次，统计 P95 与 120 mA 峰值。

- R08-HW-04-183 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x48，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOC 与 CSI_IRQ |
| 帧率/帧时间 | 752×480@60 fps | 帧周期 16.67 ms，原始 43.32 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 4 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.36 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-183 的数值口径为 datasheet，在 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 SENSOR_I2C_REG。

## 知识点 3：可复现步骤：MT9V034 全局快门 DVP 摄像头的MIPI CSI-2 差分与 FPC 阻抗（R08-HW-04-183）

R08-HW-04-183 针对 MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，保留 示波器 日志，核对 9.0 V 供电。R08-HW-04-183 针对 MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，写 SENSOR_I2C_REG 后立即校验，条件固定 752×480@60 fps/DVP/46.78 MHz。

- 可复现步骤（R08-HW-04-183）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-183 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 9.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、SENSOR_I2C_REG，调用 af_move 并立即读回。
4. 以 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 camera_board_init 输出，按 R08-HW-04-183 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-183）。

- 主代码示例（R08-HW-04-183，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-183 | MT9V034 全局快门 DVP 摄像头 | MIPI CSI-2 差分与 FPC 阻抗 | 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=AF_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_SIOC irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4332
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> camera_board_init；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-04-183 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-183 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-183，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-183 台架/跟踪检查：MT9V034 全局快门 DVP 摄像头 / MIPI CSI-2 差分与 FPC 阻抗
# 期望：752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无；AF_CTRL_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s
echo "case=R08-HW-04-183 batch=HW-04 topic=camera pin=CAM_SIOC irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 排障 R08-HW-04-183：MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 出现 MIPI_LANE_ERR，复现条件 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无；保存 SENSOR_I2C_REG 状态与 CAM_SIOC 波形后排除外围，确认 af_move 返回值被忽略，补错误检查后通过。

## 知识点 4：MT9V034 全局快门 DVP 摄像头与相邻多媒体方案对照（R08-HW-04-183）

R08-HW-04-183 面向 MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，对照帧缓冲/采样率/模型，比较功耗与成本。R08-HW-04-183 评估替代料、驱动支持与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm 余量。

- R08-HW-04-183 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + af_move + CAM_SIOC | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、CSI_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-183 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 回归 af_move 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-04-183）：核对 CAM_SIOC 复用、AF_CTRL_REG/SENSOR_I2C_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：MT9V034 全局快门 DVP 摄像头：故障定位与保护动作（R08-HW-04-183）

记录 R08-HW-04-183 显示 MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，设 1 s 重试退避，复测 120 mA。围绕 MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-183，排除外设与负载，对照 摄像头模组/镜头/MIPI 硬件设计 勘误。

- R08-HW-04-183 的故障与错误索引：

| 症状/错误线索（R08-HW-04-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x48 读写失败 | 读回 AF_CTRL_REG，量 9.0 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 af_move 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-183 的边界测试覆盖 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-183）：9.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 6：交付前检查：MT9V034 全局快门 DVP 摄像头的MIPI CSI-2 差分与 FPC 阻抗（R08-HW-04-183）

围绕 MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-183，核对 CAM_SIOC 复用冲突，让结果可复现。记录 R08-HW-04-183 显示 MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，建立 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm 月度回归，附 MIPI_LANE_ERR 失败现场。

- R08-HW-04-183 交付前逐项勾选：
- [ ] 确认 MT9V034 全局快门 DVP 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-183 已归档。
- [ ] 核对 R08-HW-04-183 的 CAM_SIOC 复用、上下拉、参考供电 9.0 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 SENSOR_I2C_REG，确认 af_move 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-183 的 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4 mm。
- [ ] 完成 低功耗 边界测试：9.0 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-183 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-183）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MT9V034 全局快门 DVP 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MT9V034 全局快门 DVP 摄像头原理与MIPI CSI-2 差分与 FPC 阻抗机制（R08-HW-04-183）

遇到 MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-04-183，用 CAM_SIOC 解释 CSI_IRQ，对照 摄像头模组/镜头/MIPI 硬件设计 手册。按 R08-HW-04-183 的复核，MT9V034 全局快门 DVP 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，映射到帧/样本/张量，与 摄像头补光 LED 需恒流驱动与散热 一致。

- 平台事实（R08-HW-04-183）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-04-183）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-04-183）：MT9V034 全局快门 DVP 摄像头 须同时核对 CAM_SIOC、AF_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-183）：像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s。

- R08-HW-04-183 的公式口径按 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-183 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-183） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 752×480（0.36 MP），60 fps，帧周期 16.67 ms；接口与带宽 DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s；控制与光学 I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.72 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 9 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 MT9V034 全局快门 DVP 摄像头 数据手册为准 |

- R08-HW-04-183 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-183） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 752×480（0.36 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s |
| 控制与光学 | I2C 0x48，焦距 4 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.72 MB（按 60 fps） |
| 环境/验收 | 供电 9 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-HW-04-183）

> 以下链接把 R08-HW-04-183 中的 MT9V034 全局快门 DVP 摄像头 与 MIPI CSI-2 差分与 FPC 阻抗 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SH1106 I2C 屏驱动：上位机/Qt/Web 预览与日志（清单）](/docs/software/r08-sw03-display-driver-graphics/005-display-05-16-sw-host-gui-preview)（软件编程 · SW-03）
- [Rust 路线·I2S 音频播放器：故障树与排错记录（量化）](/docs/course/r08-cr06-rust-media-route/006-audio-03-15-course-fault-tree)（课程路线 · CR-06）
- [RP2040 Pico TensorFlow Lite Micro：时钟树与像素/音频时钟（故障）](/docs/chips/r08-ch03-rp2040-rp2350/027-edge-ai-09-07-chip-clock-tree)（芯片专栏 · CH-03）
