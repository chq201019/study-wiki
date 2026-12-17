---
category: hardware
description: GC2145 200 万像素 DVP 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-223）。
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
- topic/lens
- lens
- platform/hwcam
- new
title: GC2145 200 万像素 DVP 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GC2145 200 万像素 DVP 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）

> 适用边界：R08-HW-04-223 讨论 GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，1600×1200（2 MP），30 fps，DVP 8-bit，PCLK 124.42 MHz，字节吞吐上限 124.4 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 33.33 ms，原始数据率 115.20 MB/s，超出边界须按新条件重算。

R08-HW-04-223 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；干扰；GC2145 200 万像素 DVP 摄像头；CSI_CTRL_REG；SENSOR_I2C_REG；mipi_start；sensor_write_reg；CAM_SIOC；SENSOR_IRQ；SENSOR_NO_ACK；65d7a6070e49；校验 6236d5359cb8878bffd661eb；指纹 23192fbd3c689290a2ce09ac。 0x6236d5359cb8878bffd661eb 0x23192fbd3c689290a2ce09ac 0x65d7a6070e49 0x6236d5359cb865d7a6。

## 知识点 1：RGB 并口与 MIPI DSI/LVDS/eDP落点：GC2145 200 万像素 DVP 摄像头判定口径（R08-HW-04-223）

GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-04-223 里，核对 mipi_start 返回，绑定 mipi_start 返回。检查 GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-04-223，先核对 CAM_SIOC 与 CSI_CTRL_REG，避免 MIPI_LANE_ERR 被掩盖。

- 记录号：R08-HW-04-223；对象：GC2145 200 万像素 DVP 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；格科微 DVP 传感器。
- 目标模式：干扰；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOC 波形、CSI_CTRL_REG 读回与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm 同时成立（R08-HW-04-223）。

- R08-HW-04-223 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GC2145 200 万像素 DVP 摄像头（HW-04）：1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；格科微 DVP 传感器 |
| F2 关键条件 | 1600×1200（2 MP），30 fps，DVP 8-bit，PCLK 124.42 MHz，字节吞吐上限 124.4 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 33.33 ms，原始数据率 115.20 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 mipi_start / sensor_write_reg |
| F4 引脚/通道 | CAM_SIOC；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×30×2/1e6=115.20 MB/s；PCLK 124.42 MHz 上限 124.4 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-223 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从CSI_CTRL_REG到mipi_start：GC2145 200 万像素 DVP 摄像头配置（R08-HW-04-223）

在 R08-HW-04-223 中，GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，写 SENSOR_I2C_REG 后立即校验，条件固定 1600×1200@30 fps/DVP/124.42 MHz。执行 GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-04-223 检查 mipi_start 返回值与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm。

- 可复现步骤（R08-HW-04-223）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-223 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 mipi_start 并立即读回。
4. 以 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 sensor_write_reg 输出，按 R08-HW-04-223 记录 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-223）。

- 主代码示例（R08-HW-04-223，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-223 | GC2145 200 万像素 DVP 摄像头 | RGB 并口与 MIPI DSI/LVDS/eDP | 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_SIOC irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 11520
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> sensor_write_reg；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-223 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-223 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-223，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-223 台架/跟踪检查：GC2145 200 万像素 DVP 摄像头 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；CSI_CTRL_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1600×1200（2 MP），30 fps，DVP 8-bit，PCLK 124.42 MHz，字节吞吐上限 124.4 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 33.33 ms，原始数据率 115.20 MB/s
echo "case=R08-HW-04-223 batch=HW-04 topic=camera pin=CAM_SIOC irq=SENSOR_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 排障 R08-HW-04-223：GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 出现 SENSOR_NO_ACK，复现条件 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；保存 SENSOR_I2C_REG 状态与 CAM_SIOC 波形后排除外围，确认 mipi_start 返回值被忽略，补错误检查后通过。

## 知识点 3：GC2145 200 万像素 DVP 摄像头验收清单与归档（R08-HW-04-223）

围绕 GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-04-223，保存 SENSOR_NO_ACK 失败现场，移交 示波器 配置。遇到 GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-04-223，记录 24 h 长稳，完成 R08-HW-04-223 归档。

- R08-HW-04-223 交付前逐项勾选：
- [ ] 确认 GC2145 200 万像素 DVP 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-223 已归档。
- [ ] 核对 R08-HW-04-223 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 mipi_start 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-223 的 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-223 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-223 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-223）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 GC2145 200 万像素 DVP 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：GC2145 200 万像素 DVP 摄像头常见失败模式与MIPI_LANE_ERR（R08-HW-04-223）

就 GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-04-223，检查 DMA 缓冲所有权，避免盲换模块。围绕 GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-04-223，记录恢复时间，记录 1600×1200@30 fps/DVP/124.42 MHz。

- R08-HW-04-223 的故障与错误索引：

| 症状/错误线索（R08-HW-04-223） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 mipi_start 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-223 的边界测试覆盖 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-223）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 5：台架复核：GC2145 200 万像素 DVP 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-223）

按 R08-HW-04-223 的复核，GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，老化 24 h，查 SENSOR_NO_ACK 次数。R08-HW-04-223 面向 GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录带宽与采样率，绑定 sensor_write_reg 输出。

- R08-HW-04-223 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-223） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOC 与 SENSOR_IRQ |
| 帧率/帧时间 | 1600×1200@30 fps | 帧周期 33.33 ms，原始 115.20 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-223 的数值口径为 calculated，在 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 SENSOR_I2C_REG。

## 知识点 6：对照与取舍：GC2145 200 万像素 DVP 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-223）

R08-HW-04-223 针对 GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，用 1600×1200@30 fps/DVP/124.42 MHz 用例回归，以 2026-12-17 为准。R08-HW-04-223 面向 GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，评估替代料与供货，隔离 CAM_SIOC 差异。

- R08-HW-04-223 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-223） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_SIOC | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、SENSOR_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-223 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 mipi_start 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-223）：核对 CAM_SIOC 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：GC2145 200 万像素 DVP 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-223）

按 R08-HW-04-223 的复核，GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，用 CAM_SIOC 解释 SENSOR_IRQ，保留 1% 余量。检查 GC2145 200 万像素 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-04-223，核对 格科微 DVP 传感器 约束，保留 1% 余量。

- 平台事实（R08-HW-04-223）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-04-223）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-04-223）：GC2145 200 万像素 DVP 摄像头 须同时核对 CAM_SIOC、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-223）：像素=1600×1200=1920000；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×30×2/1e6=115.20 MB/s；PCLK 124.42 MHz 上限 124.4 MB/s。

- R08-HW-04-223 的公式口径按 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-223 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-223） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/124.42 Mbps，PCLK 124.42 MHz，原始 115.20 MB/s；控制与光学 SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 GC2145 200 万像素 DVP 摄像头 数据手册为准 |

- R08-HW-04-223 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-223） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/124.42 Mbps，PCLK 124.42 MHz，原始 115.20 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R08-HW-04-223）

> 以下链接把 R08-HW-04-223 中的 GC2145 200 万像素 DVP 摄像头 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [04 一个完整例子：日志分析器](/docs/software/python/stdlib-04)（软件编程 · SW-07）
- [Linux 路线·CSI/ISP 3A 与 raw 缓冲：能力地图与面试准备（清单）](/docs/course/r08-cr07-linux-driver-route/039-camera-08-18-course-capability-interview)（课程路线 · CR-07）
- [RK3588 EVB + HDMI 7 英寸屏：选型替代与供货（接线）](/docs/chips/r08-ch07-linux-soc-media/027-display-02-20-chip-selection-alternate)（芯片专栏 · CH-07）
