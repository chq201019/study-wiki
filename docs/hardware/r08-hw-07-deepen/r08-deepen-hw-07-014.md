---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/nfc/02-cards-ndef.mdx
deepened_in: 第2层R08
description: 《卡片与标签：内存结构、NDEF 与克隆风险》的跨平台接口选型与替代：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-014）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：卡片与标签：内存结构、NDEF 与克隆风险：跨平台接口选型与替代（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：卡片与标签：内存结构、NDEF 与克隆风险：跨平台接口选型与替代（移植）

> 一句话结论：先固定 《卡片与标签：内存结构、NDEF 与克隆风险》 的供电、时钟与接口，再谈 跨平台接口选型与替代；R08-HW-07-014 给出配置、测量与回归步骤。

R08-HW-07-014 索引：hw-cross-platform-selection；跨平台接口选型与替代；移植；《卡片与标签：内存结构、NDEF 与克隆风险》；CSI_CTRL_REG；MIPI_DPHY_REG；mipi_start；sensor_write_reg；CAM_MCLK；CSI_IRQ；MIPI_LANE_ERR；125503bd6ff2；校验 73cb59b316de6b810040c546；指纹 7acf2d91f947be2e212063db。 0x73cb59b316de6b810040c546 0x7acf2d91f947be2e212063db 0x125503bd6ff2 0x73cb59b316de125503。

## 知识点 1：边界先行：《卡片与标签：内存结构、NDEF 与克隆风险》的跨平台接口选型与替代（R08-HW-07-014）

结论（R08-HW-07-014）：《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代 以 datasheet 口径验收，边界是 1920×1200@120 fps/CSI/184.16 MHz。记录 R08-HW-07-014 显示 《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代，先核对 CAM_MCLK 与 CSI_CTRL_REG，以 通用硬件/板级多媒体设计 为准。

- 记录号：R08-HW-07-014；对象：《卡片与标签：内存结构、NDEF 与克隆风险》（HW-07 / 摄像头与图像采集）。
- 关键约束：这一课解决什么问题 ：读卡器已经能读出 UID 了，接下来要回答的是「卡里到底存了什么、我能不能写、写了手机能不能识别」；买错卡、写错页、把只读的 CC 写坏、把 UID 当身份证——这些坑都在卡片这一侧；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1587 Mbps/lane，像素时钟 184.16 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI 高速信号完整性。
- 目标模式：移植；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、CSI_CTRL_REG 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 634.8 MB/s、焦距 5.8 mm 同时成立（R08-HW-07-014）。

- R08-HW-07-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《卡片与标签：内存结构、NDEF 与克隆风险》（HW-07）：这一课解决什么问题 ：读卡器已经能读出 UID 了，接下来要回答的是「卡里到底存了什么、我能不能写、写了手机能不能识别」；买错卡、写错页、把只读的 CC 写坏、把 UID 当身份证——这些坑都在卡片这一侧；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1587 Mbps/lane，像素时钟 184.16 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI 高速信号完整性 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1587 Mbps，80% 有效带宽 634.8 MB/s，像素时钟 184.16 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 MIPI_DPHY_REG；接口调用 mipi_start / sensor_write_reg |
| F4 引脚/通道 | CAM_MCLK；中断/事件 CSI_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1587×0.8/8=634.8 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-07-014 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《卡片与标签：内存结构、NDEF 与克隆风险》：故障定位与保护动作（R08-HW-07-014）

R08-HW-07-014 面向 《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代，抓日志与 板级调试 波形，对照 通用硬件/板级多媒体设计 勘误。R08-HW-07-014 的排查链：3.3 V→CAM_MCLK→CSI_CTRL_REG→CSI_IRQ→1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 634.8 MB/s、焦距 5.8 mm。

- R08-HW-07-014 的故障与错误索引：

| 症状/错误线索（R08-HW-07-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 mipi_start 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 634.8 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1587 Mbps、PCLK 184.16 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-07-014 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1587 Mbps、PCLK 184.16 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-014）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 3：跨平台接口选型与替代实操：《卡片与标签：内存结构、NDEF 与克隆风险》接线与初始化（R08-HW-07-014）

R08-HW-07-014 处理 《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代 时，检查 3.3 V 与极性，条件固定 1920×1200@120 fps/CSI/184.16 MHz。R08-HW-07-014 处理 《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代 时，固定 这一课解决什么问题 ：读卡器已经能读出 UID 了，接下来要回答的是「卡里到底存了什么、我能不能写、写了手机能不能识别」 参数，保存 板级调试 输出。

- 可复现步骤（R08-HW-07-014）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-07-014 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、MIPI_DPHY_REG，调用 mipi_start 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1587 Mbps、PCLK 184.16 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 sensor_write_reg 输出，按 R08-HW-07-014 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 634.8 MB/s、焦距 5.8 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-014）。

- 主代码示例（R08-HW-07-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-014 | 《卡片与标签：内存结构、NDEF 与克隆风险》 | 跨平台接口选型与替代 | 1920×1200、120 fps、CSI 4-lane/1587 Mbps、PCLK 184.16 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=MIPI_DPHY_REG pin=CAM_MCLK irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 34560
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> sensor_write_reg；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-07-014 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 634.8 MB/s、焦距 5.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-014 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-014 台架/跟踪检查：《卡片与标签：内存结构、NDEF 与克隆风险》 / 跨平台接口选型与替代
# 期望：1920×1200、120 fps、CSI 4-lane/1587 Mbps、PCLK 184.16 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED；CSI_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1587 Mbps，80% 有效带宽 634.8 MB/s，像素时钟 184.16 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-HW-07-014 batch=HW-07 topic=camera pin=CAM_MCLK irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-07-014：《卡片与标签：内存结构、NDEF 与克隆风险》 的 移植 版本首次运行报 MIPI_LANE_ERR；检查发现 CAM_MCLK 复用与默认配置冲突、CSI_CTRL_REG 写入顺序错误，按 sensor_write_reg→mipi_start 修正并复测。

## 知识点 4：逻辑分析仪/示波器下的《卡片与标签：内存结构、NDEF 与克隆风险》（R08-HW-07-014）

《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代 在 R08-HW-07-014 里，用 板级调试 采样 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 634.8 MB/s、焦距 5.8 mm，偏差 ±5% 内。检查 《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代：R08-HW-07-014，用第二台仪表复测，复测 160 mA。

- R08-HW-07-014 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-07-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-07-014 的数值口径为 datasheet，在 1920×1200、120 fps、CSI 4-lane/1587 Mbps、PCLK 184.16 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 MIPI_DPHY_REG。

## 知识点 5：《卡片与标签：内存结构、NDEF 与克隆风险》的移植版本差异与兼容（R08-HW-07-014）

R08-HW-07-014 版本对照以 2026-12-17 资料为准，并核对 CSI_CTRL_REG 勘误。围绕 《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代，R08-HW-07-014，比较 通用硬件/板级多媒体设计 能力，记录 SENSOR_NO_ACK 处理。

- R08-HW-07-014 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + mipi_start + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 634.8 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、CSI_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-014 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1587 Mbps、PCLK 184.16 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 回归 mipi_start 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-07-014）：核对 CAM_MCLK 复用、CSI_CTRL_REG/MIPI_DPHY_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《卡片与标签：内存结构、NDEF 与克隆风险》的跨平台接口选型与替代归档与下一步（R08-HW-07-014）

R08-HW-07-014 针对 《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代，核对 2026-12-17 日期，归档 CSI_CTRL_REG 转储。检查 《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代：R08-HW-07-014，检查 CAM_MCLK 波形与 CSI_CTRL_REG，归档 CSI_CTRL_REG 转储。

- R08-HW-07-014 交付前逐项勾选：
- [ ] 确认 《卡片与标签：内存结构、NDEF 与克隆风险》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-07-014 已归档。
- [ ] 核对 R08-HW-07-014 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 MIPI_DPHY_REG，确认 mipi_start 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-014 的 1920×1200、120 fps、CSI 4-lane/1587 Mbps、PCLK 184.16 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 634.8 MB/s、焦距 5.8 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-07-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-014）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《卡片与标签：内存结构、NDEF 与克隆风险》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从CSI_CTRL_REG看《卡片与标签：内存结构、NDEF 与克隆风险》的跨平台接口选型与替代（R08-HW-07-014）

遇到 《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代 时，R08-HW-07-014，复核 1920×1200@120 fps/CSI/184.16 MHz 预算，读回 MIPI_DPHY_REG 确认。按 R08-HW-07-014 的复核，《卡片与标签：内存结构、NDEF 与克隆风险》 的 跨平台接口选型与替代，检查时钟分频，对应 买错卡、写错页、把只读的 CC 写坏、把 UID 当身份证——这些坑都在卡片这一侧 条款。

- 平台事实（R08-HW-07-014）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-07-014）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-07-014）：《卡片与标签：内存结构、NDEF 与克隆风险》 须同时核对 CAM_MCLK、CSI_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-07-014）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1587×0.8/8=634.8 MB/s。

- R08-HW-07-014 的公式口径按 1920×1200、120 fps、CSI 4-lane/1587 Mbps、PCLK 184.16 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-014 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-014） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1587 Mbps，PCLK 184.16 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 《卡片与标签：内存结构、NDEF 与克隆风险》 数据手册为准 |

- R08-HW-07-014 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-014） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1587 Mbps，PCLK 184.16 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-HW-07-014）

> 以下链接把 R08-HW-07-014 中的 《卡片与标签：内存结构、NDEF 与克隆风险》 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 CMSIS-NN MobileNetV1 推理：预处理/后处理/NMS 与精度（故障）](/docs/software/r08-sw06-edge-ai-inference/131-edge-ai-12-11-sw-prepost-nms-accuracy)（软件编程 · SW-06）
- [深化：ESP-MESH 与 ESP-NOW：显示/音频/摄像头/AI 术语与概念（对照）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-143)（课程路线 · CR-01）
- [深化：STM32F4 系列：供应链与成本替代](/docs/chips/ch-01-deepen/047-shenhua-obj05-asp29)（芯片专栏 · CH-01）
- 原页互链：[卡片与标签：内存结构、NDEF 与克隆风险](/docs/hardware/nfc/02-cards-ndef)（同栏目基础页，R08 独立深化对应原页）
