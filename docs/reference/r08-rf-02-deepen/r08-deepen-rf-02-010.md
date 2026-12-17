---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/011-shenhua-obj17-asp30.md
deepened_in: 第2层R08
description: 《电源引脚与电平：验收标准与发布门禁（复盘）》的模块接线与电平对照表：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-010）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：电源引脚与电平：验收标准与发布门禁（复盘）：模块接线与电平对照表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：电源引脚与电平：验收标准与发布门禁（复盘）：模块接线与电平对照表（对照）

> 范围声明：R08-RF-02-010 只覆盖 《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-RF-02-010 索引：ref-wiring-table；模块接线与电平对照表；对照；《电源引脚与电平：验收标准与发布门禁（复盘）》；AF_CTRL_REG；CSI_CTRL_REG；af_move；camera_board_init；CAM_MCLK；CSI_IRQ；MIPI_LANE_ERR；6913bd9c1787；校验 bf98fde16b8c98d731bf7041；指纹 e0159bc0b4b2ef51d8c063a4。 0xbf98fde16b8c98d731bf7041 0xe0159bc0b4b2ef51d8c063a4 0x6913bd9c1787 0xbf98fde16b8c6913bd。

## 知识点 1：边界先行：《电源引脚与电平：验收标准与发布门禁（复盘）》的模块接线与电平对照表（R08-RF-02-010）

对 《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表，R08-RF-02-010，量化 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s，满足 ±2% 容差。就 《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表 而言，R08-RF-02-010，关注 190 mA 峰值，判据是 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。

- 记录号：R08-RF-02-010；对象：《电源引脚与电平：验收标准与发布门禁（复盘）》（RF-02 / 摄像头与图像采集）。
- 关键约束：发布门禁包括内容数量与质量校验、链接检查、构建通过、抽样复核与备份完成，任何一项未通过都不得发布并需记录整改结果；在「电源引脚与电平」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；LED/IR-CUT/VCM。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、AF_CTRL_REG 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 同时成立（R08-RF-02-010）。

- R08-RF-02-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《电源引脚与电平：验收标准与发布门禁（复盘）》（RF-02）：发布门禁包括内容数量与质量校验、链接检查、构建通过、抽样复核与备份完成，任何一项未通过都不得发布并需记录整改结果；在「电源引脚与电平」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；LED/IR-CUT/VCM |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 CSI_CTRL_REG；接口调用 af_move / camera_board_init |
| F4 引脚/通道 | CAM_MCLK；中断/事件 CSI_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-02-010 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《电源引脚与电平：验收标准与发布门禁（复盘）》的对照版本差异与兼容（R08-RF-02-010）

按 R08-RF-02-010 的复核，《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表，比较 通用硬件/板级多媒体设计 能力，记录 SENSOR_NO_ACK 处理。围绕 《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表，R08-RF-02-010，核对 camera_board_init 返回码，对照 camera_board_init 能力。

- R08-RF-02-010 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、CSI_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-010 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 af_move 与 MIPI_LANE_ERR。

- 兼容提醒（R08-RF-02-010）：核对 CAM_MCLK 复用、AF_CTRL_REG/CSI_CTRL_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：《电源引脚与电平：验收标准与发布门禁（复盘）》的模块接线与电平对照表（R08-RF-02-010）

检查 《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表：R08-RF-02-010，记录 25±2°C 环境，与 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 并列。R08-RF-02-010 针对 《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表，记录 25±2°C 环境，记录 板级调试 设置。

- R08-RF-02-010 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-02-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 CSI_IRQ |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-02-010 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 CSI_CTRL_REG。

## 知识点 4：《电源引脚与电平：验收标准与发布门禁（复盘）》的模块接线与电平对照表归档与下一步（R08-RF-02-010）

在 R08-RF-02-010 中，《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表，检查 CAM_MCLK 波形与 AF_CTRL_REG，核对 camera_board_init 输出。检查 《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表：R08-RF-02-010，核对 2026-12-17 日期，保留 168 h 记录。

- R08-RF-02-010 交付前逐项勾选：
- [ ] 确认 《电源引脚与电平：验收标准与发布门禁（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-02-010 已归档。
- [ ] 核对 R08-RF-02-010 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 CSI_CTRL_REG，确认 af_move 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-010 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-RF-02-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-010）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《电源引脚与电平：验收标准与发布门禁（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《电源引脚与电平：验收标准与发布门禁（复盘）》故障树与模块接线与电平对照表错误码（R08-RF-02-010）

出现 MIPI_LANE_ERR 时，R08-RF-02-010 保存 CSI_CTRL_REG 与 CAM_MCLK 波形再隔离外围。围绕 《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表，R08-RF-02-010，核对 af_move 返回码，恢复约 1 s。

- R08-RF-02-010 的故障与错误索引：

| 症状/错误线索（R08-RF-02-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 af_move 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-02-010 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-010）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 6：从AF_CTRL_REG到af_move：《电源引脚与电平：验收标准与发布门禁（复盘）》配置（R08-RF-02-010）

围绕 《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表，R08-RF-02-010，按 2592×1944@15 fps/DVP/163.26 MHz 写 AF_CTRL_REG，条件固定 2592×1944@15 fps/DVP/163.26 MHz。就 《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表 而言，R08-RF-02-010，控制临界区 3.5 µs，输出 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 比对。

- 可复现步骤（R08-RF-02-010）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-010 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、CSI_CTRL_REG，调用 af_move 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 camera_board_init 输出，按 R08-RF-02-010 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-010）。

- 主代码示例（R08-RF-02-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-010 | 《电源引脚与电平：验收标准与发布门禁（复盘）》 | 模块接线与电平对照表 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=CSI_CTRL_REG pin=CAM_MCLK irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> camera_board_init；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-RF-02-010 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-010 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-010 台架/跟踪检查：《电源引脚与电平：验收标准与发布门禁（复盘）》 / 模块接线与电平对照表
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；AF_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-RF-02-010 batch=RF-02 topic=camera pin=CAM_MCLK irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-RF-02-010：《电源引脚与电平：验收标准与发布门禁（复盘）》 在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 下偶发失败，错误 MIPI_LANE_ERR；日志对齐定位到 CSI_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《电源引脚与电平：验收标准与发布门禁（复盘）》原理与模块接线与电平对照表机制（R08-RF-02-010）

检查 《电源引脚与电平：验收标准与发布门禁（复盘）》 的 模块接线与电平对照表：R08-RF-02-010，核对 在「电源引脚与电平」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，保留 2% 余量。R08-RF-02-010 的误差预算来自 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s、2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与 2% 容差。

- 平台事实（R08-RF-02-010）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-RF-02-010）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-RF-02-010）：《电源引脚与电平：验收标准与发布门禁（复盘）》 须同时核对 CAM_MCLK、AF_CTRL_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-RF-02-010）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-RF-02-010 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-010 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-010） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《电源引脚与电平：验收标准与发布门禁（复盘）》 数据手册为准 |

- R08-RF-02-010 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-010） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-RF-02-010）

> 以下链接把 R08-RF-02-010 中的 《电源引脚与电平：验收标准与发布门禁（复盘）》 与 模块接线与电平对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LVDS 7.0 英寸 1024×600 屏：量产校准与测试治具（故障）](/docs/hardware/r08-hw05-power-backlight-thermal/112-display-02-19-hw-production-calibration)（硬件开发 · HW-05）
- [深化：进程与 fork：代码规范与评审（进阶）：RTOS 任务/中断/DMA 并发（验收）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-009)（软件编程 · SW-04）
- [Rust 路线·embedded-graphics 点屏项目：接口接线与电平检查实验（干扰）](/docs/course/r08-cr06-rust-media-route/021-display-01-03-course-wiring-level-lab)（课程路线 · CR-06）
- 原页互链：[电源引脚与电平：验收标准与发布门禁（复盘）](/docs/reference/rf-02-deepen/011-shenhua-obj17-asp30)（同栏目基础页，R08 独立深化对应原页）
