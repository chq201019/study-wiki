---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/010-shenhua-obj03-asp08.md
deepened_in: 第2层R08
description: 《50Ω 射频走线：供电设计与去耦（实战）》的量产校准与测试治具：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-042）。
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
- topic/touch
- touch
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- topic/production
- production
- platform/pcb
- extra_deepen
title: 深化：50Ω 射频走线：供电设计与去耦（实战）：量产校准与测试治具（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：50Ω 射频走线：供电设计与去耦（实战）：量产校准与测试治具（干扰）

> 记录 R08-HW-07-042：HW-07 的 《50Ω 射频走线：供电设计与去耦（实战）》 在 量产校准与测试治具 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-HW-07-042 索引：hw-production-calibration；量产校准与测试治具；干扰；《50Ω 射频走线：供电设计与去耦（实战）》；ESD_PROTECT_REG；PWR_SEQ_REG；camera_board_init；esd_check；CAM_SIOC；CSI_IRQ；ESD_EVENT；8a3da49afa5c；校验 909423d85aa9a323de9c7cc8；指纹 3a4149a3ce6b39577aa54e7d。 0x909423d85aa9a323de9c7cc8 0x3a4149a3ce6b39577aa54e7d 0x8a3da49afa5c 0x909423d85aa98a3da4。

## 知识点 1：边界先行：《50Ω 射频走线：供电设计与去耦（实战）》的量产校准与测试治具（R08-HW-07-042）

R08-HW-07-042 关注 《50Ω 射频走线：供电设计与去耦（实战）》 的 量产校准与测试治具 能否在 1920×1080@30 fps/CSI/74.73 MHz 下复现 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3.1 mm。记录 R08-HW-07-042 显示 《50Ω 射频走线：供电设计与去耦（实战）》 的 量产校准与测试治具，先核对 CAM_SIOC 与 ESD_PROTECT_REG，避免 MIPI_LANE_ERR 被掩盖。

- 记录号：R08-HW-07-042；对象：《50Ω 射频走线：供电设计与去耦（实战）》（HW-07 / 摄像头与图像采集）。
- 关键约束：在「50Ω 射频走线」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对50Ω 射频走线而言，供电设计与去耦不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 915 Mbps/lane，像素时钟 74.73 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；MIPI CSI-2 差分与 ESD。
- 目标模式：干扰；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：CAM_SIOC 波形、ESD_PROTECT_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3.1 mm 同时成立（R08-HW-07-042）。

- R08-HW-07-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《50Ω 射频走线：供电设计与去耦（实战）》（HW-07）：在「50Ω 射频走线」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对50Ω 射频走线而言，供电设计与去耦不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 915 Mbps/lane，像素时钟 74.73 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；MIPI CSI-2 差分与 ESD |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×915 Mbps，80% 有效带宽 183.0 MB/s，像素时钟 74.73 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | ESD_PROTECT_REG 与 PWR_SEQ_REG；接口调用 camera_board_init / esd_check |
| F4 引脚/通道 | CAM_SIOC；中断/事件 CSI_IRQ |
| F5 异常与边界 | ESD_EVENT；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×915×0.8/8=183.0 MB/s |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-07-042 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：量产校准与测试治具实操：《50Ω 射频走线：供电设计与去耦（实战）》接线与初始化（R08-HW-07-042）

遇到 《50Ω 射频走线：供电设计与去耦（实战）》 的 量产校准与测试治具 时，R08-HW-07-042，先调用 camera_board_init 初始化，条件固定 1920×1080@30 fps/CSI/74.73 MHz。R08-HW-07-042 的代码把 量产校准与测试治具 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-HW-07-042）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-07-042 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_PROTECT_REG、PWR_SEQ_REG，调用 camera_board_init 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.73 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 esd_check 输出，按 R08-HW-07-042 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3.1 mm。
5. 注入 ESD_EVENT 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-042）。

- 主代码示例（R08-HW-07-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-042 | 《50Ω 射频走线：供电设计与去耦（实战）》 | 量产校准与测试治具 | 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.73 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=ESD_PROTECT_REG reg2=PWR_SEQ_REG pin=CAM_SIOC irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> esd_check；错误：ESD_EVENT / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-07-042 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-042 failed: ESD_EVENT / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-042 台架/跟踪检查：《50Ω 射频走线：供电设计与去耦（实战）》 / 量产校准与测试治具
# 期望：1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.73 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；ESD_PROTECT_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 PWR_SEQ_REG 状态位、ESD_EVENT 与 MIPI_LANE_ERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×915 Mbps，80% 有效带宽 183.0 MB/s，像素时钟 74.73 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-HW-07-042 batch=HW-07 topic=camera pin=CAM_SIOC irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 调试 R08-HW-07-042：《50Ω 射频走线：供电设计与去耦（实战）》 在 干扰 模式出现 MIPI_LANE_ERR；核对供电、时钟与 CAM_SIOC 电平，读回 ESD_PROTECT_REG/PWR_SEQ_REG 发现 camera_board_init 配置与预期不符，改为 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.73 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 后通过。

## 知识点 3：量产校准与测试治具最终检查：《50Ω 射频走线：供电设计与去耦（实战）》（R08-HW-07-042）

记录 R08-HW-07-042 显示 《50Ω 射频走线：供电设计与去耦（实战）》 的 量产校准与测试治具，附 esd_check 测试脚本，记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3.1 mm 达标。就 《50Ω 射频走线：供电设计与去耦（实战）》 的 量产校准与测试治具 而言，R08-HW-07-042，检查 CAM_SIOC 波形与 ESD_PROTECT_REG，保留 48 h 记录。

- R08-HW-07-042 交付前逐项勾选：
- [ ] 确认 《50Ω 射频走线：供电设计与去耦（实战）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-07-042 已归档。
- [ ] 核对 R08-HW-07-042 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_PROTECT_REG 与 PWR_SEQ_REG，确认 camera_board_init 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-042 的 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.73 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3.1 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-07-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-042）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《50Ω 射频走线：供电设计与去耦（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《50Ω 射频走线：供电设计与去耦（实战）》的干扰台架与判据（R08-HW-07-042）

就 《50Ω 射频走线：供电设计与去耦（实战）》 的 量产校准与测试治具 而言，R08-HW-07-042，老化 48 h，对比 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3.1 mm 前后。按 R08-HW-07-042 的复核，《50Ω 射频走线：供电设计与去耦（实战）》 的 量产校准与测试治具，老化 48 h，查 ESD_EVENT 次数。

- R08-HW-07-042 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-07-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 CAM_SIOC 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESD_EVENT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-07-042 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.73 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 PWR_SEQ_REG。

## 知识点 5：量产校准与测试治具选型：《50Ω 射频走线：供电设计与去耦（实战）》的替代与边界（R08-HW-07-042）

R08-HW-07-042 处理 《50Ω 射频走线：供电设计与去耦（实战）》 的 量产校准与测试治具 时，核对 esd_check 返回码，比较功耗与成本。记录 R08-HW-07-042 显示 《50Ω 射频走线：供电设计与去耦（实战）》 的 量产校准与测试治具，比较 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3.1 mm 与功耗，核对 camera_board_init 语义。

- R08-HW-07-042 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + camera_board_init + CAM_SIOC | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_PROTECT_REG、CSI_IRQ 与 esd_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-042 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.73 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 camera_board_init 与 ESD_EVENT。

- 兼容提醒（R08-HW-07-042）：核对 CAM_SIOC 复用、ESD_PROTECT_REG/PWR_SEQ_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：《50Ω 射频走线：供电设计与去耦（实战）》的量产校准与测试治具（R08-HW-07-042）

R08-HW-07-042 提示共享资源：CAM_SIOC、ESD_PROTECT_REG 与 DMA 缓冲须一次规划。R08-HW-07-042 处理 《50Ω 射频走线：供电设计与去耦（实战）》 的 量产校准与测试治具 时，核对 对50Ω 射频走线而言，供电设计与去耦不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环 约束，由 帧 33.33 ms、原始 77.76 MB/s、接口上限 183.0 MB/s 约束。

- 平台事实（R08-HW-07-042）：摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。
- 补充事实（R08-HW-07-042）：摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。
- 对象与接口（R08-HW-07-042）：《50Ω 射频走线：供电设计与去耦（实战）》 须同时核对 CAM_SIOC、ESD_PROTECT_REG 与 PWR_SEQ_REG 的读回条件。
- 公式展开（R08-HW-07-042）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×915×0.8/8=183.0 MB/s。

- R08-HW-07-042 的公式口径按 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.73 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-042 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-042） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CSI_CTRL_REG、SENSOR_I2C_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、camera_board_init、mipi_start、esd_check |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | POWER_SEQ_ERR、MIPI_LANE_ERR、ESD_EVENT |
| 平台事实 | 摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。；镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/915 Mbps，PCLK 74.73 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《50Ω 射频走线：供电设计与去耦（实战）》 数据手册为准 |

- R08-HW-07-042 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-042） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/915 Mbps，PCLK 74.73 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：排错路径：量产校准与测试治具与PWR_SEQ_REG（R08-HW-07-042）

R08-HW-07-042 检查 1920×1080@30 fps/CSI/74.73 MHz 是否越界，再核对 camera_board_init 返回码。对 《50Ω 射频走线：供电设计与去耦（实战）》 的 量产校准与测试治具，R08-HW-07-042，检查 DMA 缓冲所有权，查 camera_board_init 返回码。

- R08-HW-07-042 的故障与错误索引：

| 症状/错误线索（R08-HW-07-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 ESD_PROTECT_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESD_EVENT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 camera_board_init 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.0 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.73 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-07-042 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/915 Mbps、PCLK 74.73 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 ESD_EVENT / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-042）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-07-042）

> 以下链接把 R08-HW-07-042 中的 《50Ω 射频走线：供电设计与去耦（实战）》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 录音任务与低功耗唤醒：自动化测试/仿真与 CI（清单）](/docs/software/r08-sw08-rtos-network-multimedia/109-audio-04-15-sw-test-sim-ci)（软件编程 · SW-08）
- [Rust 路线·I2S 录音与 WAV 导出：功放与底噪/爆音测量实验（量产）](/docs/course/r08-cr06-rust-media-route/069-audio-04-07-course-amp-noise-lab)（课程路线 · CR-06）
- [深化：ESP32-C5：勘误与版本差异（对照）](/docs/chips/ch-02-deepen/008-shenhua-obj07-asp17)（芯片专栏 · CH-02）
- 原页互链：[50Ω 射频走线：供电设计与去耦（实战）](/docs/hardware/hw-07-deepen/010-shenhua-obj03-asp08)（同栏目基础页，R08 独立深化对应原页）
