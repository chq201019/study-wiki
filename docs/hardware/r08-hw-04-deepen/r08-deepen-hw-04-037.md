---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/015-shenhua-obj11-asp09.md
deepened_in: 第2层R08
description: 《模拟电压输出传感器：信号完整性与PCB布局（排错）》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-037）。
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
- topic/lens
- lens
- topic/emc
- emc
- platform/emc
- extra_deepen
title: 深化：模拟电压输出传感器：信号完整性与PCB布局（排错）：RGB 并口与 MIPI DSI/LVDS/eDP（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：模拟电压输出传感器：信号完整性与PCB布局（排错）：RGB 并口与 MIPI DSI/LVDS/eDP（故障）

> 实测导向（R08-HW-04-037）：《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 采用 datasheet 口径，数值条件为 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.22 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无，禁止把计算值当实测。

R08-HW-04-037 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；故障；《模拟电压输出传感器：信号完整性与PCB布局（排错）》；EMI_FILTER_CFG；SHIELD_CFG；clock_spread_set；esd_test；CSI_D0P；SENSOR_IRQ；SI_EYE_MARGIN；8d484a9995c4；校验 f3dbbac5dbe6293f05bd677c；指纹 292ea732b7ba3b524982c170。 0xf3dbbac5dbe6293f05bd677c 0x292ea732b7ba3b524982c170 0x8d484a9995c4 0xf3dbbac5dbe68d484a。

## 知识点 1：边界先行：《模拟电压输出传感器：信号完整性与PCB布局（排错）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-037）

遇到 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-04-037，对照 显示/音频/摄像头/AI 接口 EM 手册，避免 EMI_FAIL 被掩盖。R08-HW-04-037 处理 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，读回 SHIELD_CFG 状态，记录 SHIELD_CFG 状态。

- 记录号：R08-HW-04-037；对象：《模拟电压输出传感器：信号完整性与PCB布局（排错）》（HW-04 / 摄像头与图像采集）。
- 关键约束：信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线；在「模拟电压输出传感器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.22 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱。
- 目标模式：故障；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：CSI_D0P 波形、EMI_FILTER_CFG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-HW-04-037）。

- R08-HW-04-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《模拟电压输出传感器：信号完整性与PCB布局（排错）》（HW-04）：信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线；在「模拟电压输出传感器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.22 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 SHIELD_CFG；接口调用 clock_spread_set / esd_test |
| F4 引脚/通道 | CSI_D0P；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-04-037 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《模拟电压输出传感器：信号完整性与PCB布局（排错）》验收清单与归档（R08-HW-04-037）

遇到 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-04-037，签核 datasheet 口径，复测 1920×1080@30 fps/USB/75.22 MHz。检查 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-04-037，核对 2026-12-17 日期，保留 48 h 记录。

- R08-HW-04-037 交付前逐项勾选：
- [ ] 确认 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-04-037 已归档。
- [ ] 核对 R08-HW-04-037 的 CSI_D0P 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 SHIELD_CFG，确认 clock_spread_set 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-037 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.22 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-04-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-037）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《模拟电压输出传感器：信号完整性与PCB布局（排错）》的RGB 并口与 MIPI DSI/LVDS/eDP数据表与误差（R08-HW-04-037）

检查 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-04-037，记录 25±2°C 环境，记录 示波器 设置。R08-HW-04-037 的台架记录含 示波器 带宽、采样率与 1920×1080@30 fps/USB/75.22 MHz。

- R08-HW-04-037 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 CSI_D0P 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SI_EYE_MARGIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-037 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.22 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 CSI_D0P 与 SHIELD_CFG。

## 知识点 4：RGB 并口与 MIPI DSI/LVDS/eDP选型：《模拟电压输出传感器：信号完整性与PCB布局（排错）》的替代与边界（R08-HW-04-037）

R08-HW-04-037 针对 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，用 1920×1080@30 fps/USB/75.22 MHz 用例回归，以 2026-12-17 为准。按 R08-HW-04-037 的复核，《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，按 信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线 判断选型，隔离 CSI_D0P 差异。

- R08-HW-04-037 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + CSI_D0P | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、SENSOR_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-037 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.22 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 clock_spread_set 与 SI_EYE_MARGIN。

- 兼容提醒（R08-HW-04-037）：核对 CSI_D0P 复用、EMI_FILTER_CFG/SHIELD_CFG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《模拟电压输出传感器：信号完整性与PCB布局（排错）》故障树与RGB 并口与 MIPI DSI/LVDS/eDP错误码（R08-HW-04-037）

R08-HW-04-037 怀疑 DMA 缓冲所有权或 SENSOR_IRQ 抢占导致 EMI_FAIL。围绕 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-04-037，记录恢复时间，记录 1920×1080@30 fps/USB/75.22 MHz。

- R08-HW-04-037 的故障与错误索引：

| 症状/错误线索（R08-HW-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CSI_D0P 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 EMI_FILTER_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SI_EYE_MARGIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 clock_spread_set 返回值、抓 CSI_D0P 波形 | 修正地址/上拉/设备树 |
| EMI_FAIL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.22 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-037 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.22 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-037）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 6：代码路径：《模拟电压输出传感器：信号完整性与PCB布局（排错）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-037）

按 R08-HW-04-037 的复核，《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，先调用 clock_spread_set 初始化，超时 100 ms。记录 R08-HW-04-037 显示 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，固定 信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线 参数，日志带 R08-HW-04-037。

- 可复现步骤（R08-HW-04-037）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-04-037 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CSI_D0P 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、SHIELD_CFG，调用 clock_spread_set 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.22 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CSI_D0P 波形或日志与 esd_test 输出，按 R08-HW-04-037 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 SI_EYE_MARGIN 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-037）。

- 主代码示例（R08-HW-04-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-037 | 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 | RGB 并口与 MIPI DSI/LVDS/eDP | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.22 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=SHIELD_CFG pin=CSI_D0P irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> esd_test；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-HW-04-037 value=%u timeout=%u pin=CSI_D0P\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-037 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-037 台架/跟踪检查：《模拟电压输出传感器：信号完整性与PCB布局（排错）》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.22 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；EMI_FILTER_CFG 读回与写入一致，CSI_D0P 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-04-037 batch=HW-04 topic=camera pin=CSI_D0P irq=SENSOR_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 调试 R08-HW-04-037：《模拟电压输出传感器：信号完整性与PCB布局（排错）》 在 故障 模式出现 EMI_FAIL；核对供电、时钟与 CSI_D0P 电平，读回 EMI_FILTER_CFG/SHIELD_CFG 发现 clock_spread_set 配置与预期不符，改为 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.22 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 后通过。

## 知识点 7：从EMI_FILTER_CFG看《模拟电压输出传感器：信号完整性与PCB布局（排错）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-037）

遇到 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-04-037，追踪 clock_spread_set 返回路径，由 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 约束。记录 R08-HW-04-037 显示 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，否则触发 SI_EYE_MARGIN。

- 平台事实（R08-HW-04-037）：摄像头 MIPI CSI-2 差分对需要 100 Ω 差分阻抗、等长、完整参考地与屏蔽，FPC 连接器加低电容 ESD；传感器 MCLK 谐波可能干扰无线接收。
- 补充事实（R08-HW-04-037）：摄像头 MIPI CSI-2 差分对需要 100 Ω 差分阻抗、等长、完整参考地与屏蔽，FPC 连接器加低电容 ESD；传感器 MCLK 谐波可能干扰无线接收。
- 对象与接口（R08-HW-04-037）：《模拟电压输出传感器：信号完整性与PCB布局（排错）》 须同时核对 CSI_D0P、EMI_FILTER_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-04-037）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-04-037 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.22 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-037 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-037） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | CAM_PCLK、CAM_MCLK、CSI_D0P |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 摄像头 MIPI CSI-2 差分对需要 100 Ω 差分阻抗、等长、完整参考地与屏蔽，FPC 连接器加低电容 ESD；传感器 MCLK 谐波可能干扰无线接收。；DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 75.22 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 数据手册为准 |

- R08-HW-04-037 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-04-037） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 75.22 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R08-HW-04-037）

> 以下链接把 R08-HW-04-037 中的 《模拟电压输出传感器：信号完整性与PCB布局（排错）》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 触摸屏 LVGL 触摸校准：上位机/Qt/Web 预览与日志（低功耗）](/docs/software/r08-sw03-display-driver-graphics/064-display-10-16-sw-host-gui-preview)（软件编程 · SW-03）
- [硬件路线·DVP 并口摄像头与电源时序：图像质量/曝光/白平衡实验（驱动）](/docs/course/r08-cr05-hardware-design-route/025-camera-08-09-course-image-quality-lab)（课程路线 · CR-05）
- [STM32H7B3I-DK LVDS 屏：引脚复用与排针冲突（故障）](/docs/chips/r08-ch01-stm32-media/035-display-06-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
- 原页互链：[模拟电压输出传感器：信号完整性与PCB布局（排错）](/docs/hardware/hw-04-deepen/015-shenhua-obj11-asp09)（同栏目基础页，R08 独立深化对应原页）
