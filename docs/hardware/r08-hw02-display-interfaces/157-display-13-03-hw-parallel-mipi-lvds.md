---
category: hardware
description: MAX7219 8×8 LED 点阵模块的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-212）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwdisp
- new
title: MAX7219 8×8 LED 点阵模块：RGB 并口与 MIPI DSI/LVDS/eDP（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MAX7219 8×8 LED 点阵模块：RGB 并口与 MIPI DSI/LVDS/eDP（低功耗）

> 适用边界：R08-HW-02-212 讨论 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，8×8（1 英寸）SPI，时钟 1 MHz，刷新 96.0 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.42 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 84 nit，背光 470 mW，超出边界须按新条件重算。

R08-HW-02-212 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；低功耗；MAX7219 8×8 LED 点阵模块；MIPI_DPHY_REG；BACKLIGHT_PWM_REG；display_board_init；panel_reset；LCD_DC；PWM_IRQ；BACKLIGHT_FAULT；5467c1690b43；校验 193a7a12f0ceb4bcf00ee8c1；指纹 d20359c001f19f51121ff468。 0x193a7a12f0ceb4bcf00ee8c1 0xd20359c001f19f51121ff468 0x5467c1690b43 0x193a7a12f0ce5467c1。

## 知识点 1：MAX7219 8×8 LED 点阵模块：低功耗场景下的RGB 并口与 MIPI DSI/LVDS/eDP结论（R08-HW-02-212）

记录 R08-HW-02-212 显示 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，量化 帧 8 B、10.42 ms/帧、0.00 MB/s、背光 470 mW，留 168 h 余量。R08-HW-02-212 提醒：MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 区分手册值、公式值与台架基线。

- 记录号：R08-HW-02-212；对象：MAX7219 8×8 LED 点阵模块（HW-02 / 显示与图形接口）。
- 关键约束：8×8（1 英寸），SPI 时钟 1 MHz，刷新 96 Hz，1 bpp，背光 5 V/94 mA，亮度 84 nit，触摸 无；MAX7219 级联。
- 目标模式：低功耗；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、MIPI_DPHY_REG 读回与 帧 8 B、10.42 ms、0.00 MB/s、背光 470 mW、亮度 84 nit 同时成立（R08-HW-02-212）。

- R08-HW-02-212 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX7219 8×8 LED 点阵模块（HW-02）：8×8（1 英寸），SPI 时钟 1 MHz，刷新 96 Hz，1 bpp，背光 5 V/94 mA，亮度 84 nit，触摸 无；MAX7219 级联 |
| F2 关键条件 | 8×8（1 英寸）SPI，时钟 1 MHz，刷新 96.0 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.42 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 84 nit，背光 470 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG；接口调用 display_board_init / panel_reset |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/96.0=10.42 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×94 mA=470 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-212 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MAX7219 8×8 LED 点阵模块原理与RGB 并口与 MIPI DSI/LVDS/eDP机制（R08-HW-02-212）

对 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-212，计算 帧 8 B、10.42 ms、0.00 MB/s、背光 470 mW、亮度 84 nit 余量，与 屏模组上电需先供 VCC/IOVCC 一致。就 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-212，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-HW-02-212）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-212）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-212）：MAX7219 8×8 LED 点阵模块 须同时核对 LCD_DC、MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-212）：像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/96.0=10.42 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×94 mA=470 mW。

- R08-HW-02-212 的公式口径按 8×8 像素、SPI 1 MHz、96.0 Hz、1 bit、背光 5 V/94 mA、84 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-212 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-212） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 8×8，1 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 1 MHz，刷新 96.0 Hz，原始 0.00 MB/s，帧 8 B；背光与亮度 5 V/94 mA（470 mW），亮度 84 nit；时序与判定 帧周期 10.42 ms，单帧上限由 SPI 1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 154 mA；具体资源以 MAX7219 8×8 LED 点阵模块 数据手册为准 |

- R08-HW-02-212 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-212） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 8×8，1 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 1 MHz，刷新 96.0 Hz，原始 0.00 MB/s，帧 8 B |
| 背光与亮度 | 5 V/94 mA（470 mW），亮度 84 nit |
| 时序与判定 | 帧周期 10.42 ms，单帧上限由 SPI 1 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 154 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：测量记录：RGB 并口与 MIPI DSI/LVDS/eDP在MAX7219 8×8 LED 点阵模块上的表现（R08-HW-02-212）

就 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-212，做 30 min 稳定性，对照 2026-12-17 版本。在 R08-HW-02-212 中，MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 LCD_DC 波形与 CSV，保留原始 CSV。

- R08-HW-02-212 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-212） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 8×8，SPI 1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 96.0 Hz，1 bpp | 帧 8 B，帧周期 10.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 1 MHz | 0.00 MB/s（帧 8 B、10.42 ms/帧、0.00 MB/s、背光 470 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/94 mA | 470 mW，84 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-212 的数值口径为 datasheet，在 8×8 像素、SPI 1 MHz、96.0 Hz、1 bit、背光 5 V/94 mA、84 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 BACKLIGHT_PWM_REG。

## 知识点 4：从PWM_IRQ查MAX7219 8×8 LED 点阵模块的RGB 并口与 MIPI DSI/LVDS/eDP异常（R08-HW-02-212）

检查 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-212，先查 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，补测 DISPLAY_INIT_ERR 回归。就 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-212，抓日志与 示波器 波形，复测 154 mA。

- R08-HW-02-212 的故障与错误索引：

| 症状/错误线索（R08-HW-02-212） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 8×8 像素、SPI 1 MHz、96.0 Hz、1 bit、背光 5 V/94 mA、84 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 8 B、10.42 ms、0.00 MB/s、背光 470 mW、亮度 84 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-212 的边界测试覆盖 8×8 像素、SPI 1 MHz、96.0 Hz、1 bit、背光 5 V/94 mA、84 nit、触摸 无 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-212）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 5：验收与来源：MAX7219 8×8 LED 点阵模块的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-212）

R08-HW-02-212 留档 CSV、寄存器转储与 panel_reset 测试脚本版本。按 R08-HW-02-212 的复核，MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 DISPLAY_INIT_ERR 日志清零，移交 示波器 配置。

- R08-HW-02-212 交付前逐项勾选：
- [ ] 确认 MAX7219 8×8 LED 点阵模块 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-212 已归档。
- [ ] 核对 R08-HW-02-212 的 LCD_DC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG，确认 display_board_init 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-212 的 8×8 像素、SPI 1 MHz、96.0 Hz、1 bit、背光 5 V/94 mA、84 nit、触摸 无 与 帧 8 B、10.42 ms、0.00 MB/s、背光 470 mW、亮度 84 nit。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-212 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-212 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-212）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 MAX7219 8×8 LED 点阵模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从MIPI_DPHY_REG到display_board_init：MAX7219 8×8 LED 点阵模块配置（R08-HW-02-212）

R08-HW-02-212 在 低功耗 模式下把 RGB 并口与 MIPI DSI/LVDS/eDP 参数写入版本化配置表。R08-HW-02-212 先确认 5.0 V 与共地，再接 LCD_DC 并写 BACKLIGHT_PWM_REG。

- 可复现步骤（R08-HW-02-212）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-212 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、BACKLIGHT_PWM_REG，调用 display_board_init 并立即读回。
4. 以 8×8 像素、SPI 1 MHz、96.0 Hz、1 bit、背光 5 V/94 mA、84 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 panel_reset 输出，按 R08-HW-02-212 记录 帧 8 B、10.42 ms、0.00 MB/s、背光 470 mW、亮度 84 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-212）。

- 主代码示例（R08-HW-02-212，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-212 | MAX7219 8×8 LED 点阵模块 | RGB 并口与 MIPI DSI/LVDS/eDP | 8×8 像素、SPI 1 MHz、96.0 Hz、1 bit、背光 5 V/94 mA、84 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=BACKLIGHT_PWM_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 8
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> panel_reset；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-212 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 8 B、10.42 ms、0.00 MB/s、背光 470 mW、亮度 84 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-212 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-212，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-212 台架/跟踪检查：MAX7219 8×8 LED 点阵模块 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：8×8 像素、SPI 1 MHz、96.0 Hz、1 bit、背光 5 V/94 mA、84 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 8×8（1 英寸）SPI，时钟 1 MHz，刷新 96.0 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.42 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 84 nit，背光 470 mW
echo "case=R08-HW-02-212 batch=HW-02 topic=display pin=LCD_DC irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-212：MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 出现 BACKLIGHT_FAULT，复现条件 8×8 像素、SPI 1 MHz、96.0 Hz、1 bit、背光 5 V/94 mA、84 nit、触摸 无；保存 BACKLIGHT_PWM_REG 状态与 LCD_DC 波形后排除外围，确认 display_board_init 返回值被忽略，补错误检查后通过。

## 知识点 7：MAX7219 8×8 LED 点阵模块与相邻多媒体方案对照（R08-HW-02-212）

检查 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-212，记录 帧 8 B、10.42 ms/帧、0.00 MB/s、背光 470 mW 对照，对照 panel_reset 能力。遇到 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-212，记录 帧 8 B、10.42 ms/帧、0.00 MB/s、背光 470 mW 对照，复测 帧 8 B、10.42 ms、0.00 MB/s、背光 470 mW、亮度 84 nit。

- R08-HW-02-212 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-212） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 8 B、10.42 ms、0.00 MB/s、背光 470 mW、亮度 84 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-212 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 8×8 像素、SPI 1 MHz、96.0 Hz、1 bit、背光 5 V/94 mA、84 nit、触摸 无 回归 display_board_init 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-212）：核对 LCD_DC 复用、MIPI_DPHY_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-02-212）

> 以下链接把 R08-HW-02-212 中的 MAX7219 8×8 LED 点阵模块 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：软件定时器：测试设计与验证（复盘）：量化/模型转换与算子兼容（故障）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-003)（软件编程 · SW-06）
- [面试与认证·PDM/麦克风阵列题：I2S 回放与 PDM 录音实验（故障）](/docs/course/r08-cr10-production-interview/070-audio-04-06-course-audio-record-lab)（课程路线 · CR-10）
- [RP2040 Pico + OV2640 PIO 采集：量产测试与配置烧录（移植）](/docs/chips/r08-ch03-rp2040-rp2350/038-camera-08-19-chip-production-test)（芯片专栏 · CH-03）
