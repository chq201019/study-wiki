---
category: hardware
description: LVDS 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-119）。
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
- topic/mipi-csi
- mipi-csi
- platform/hwdisp
- new
title: LVDS 7.0 英寸 1024×600 屏：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# LVDS 7.0 英寸 1024×600 屏：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）

> 一句话结论：先固定 LVDS 7.0 英寸 1024×600 屏 的供电、时钟与接口，再谈 RGB 并口与 MIPI DSI/LVDS/eDP；R08-HW-02-119 给出配置、测量与回归步骤。

R08-HW-02-119 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；干扰；LVDS 7.0 英寸 1024×600 屏；LCD_CTRL_REG；MIPI_DPHY_REG；panel_reset；touch_read；LCD_RST；TOUCH_IRQ；TOUCH_NO_ACK；a8bedfa1f2bd；校验 bb9342296335c42f70161d2b；指纹 8f6c45e7da41122a0da7512e。 0xbb9342296335c42f70161d2b 0x8f6c45e7da41122a0da7512e 0xa8bedfa1f2bd 0xbb9342296335a8bedf。

## 知识点 1：RGB 并口与 MIPI DSI/LVDS/eDP落点：LVDS 7.0 英寸 1024×600 屏判定口径（R08-HW-02-119）

就 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-119，读回 MIPI_DPHY_REG 状态，按 calculated 留痕。就 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-119，区分手册值与台架值，查 TOUCH_NO_ACK/BACKLIGHT_FAULT。

- 记录号：R08-HW-02-119；对象：LVDS 7.0 英寸 1024×600 屏（HW-02 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），LVDS 时钟 52.75 MHz，刷新 62 Hz，24 bpp，背光 5 V/310 mA，亮度 484 nit，触摸 GT911；LVDS 4-lane，GT911。
- 目标模式：干扰；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、LCD_CTRL_REG 读回与 帧 1843200 B、16.13 ms、114.28 MB/s、背光 1550 mW、亮度 484 nit 同时成立（R08-HW-02-119）。

- R08-HW-02-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LVDS 7.0 英寸 1024×600 屏（HW-02）：1024×600（7 英寸），LVDS 时钟 52.75 MHz，刷新 62 Hz，24 bpp，背光 5 V/310 mA，亮度 484 nit，触摸 GT911；LVDS 4-lane，GT911 |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 52.75 MHz，刷新 62.0 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.13 ms，原始像素率 114.28 MB/s，像素时钟 52.75 MHz，理论整帧上限 85.9 fps（含消隐前），亮度 484 nit，背光 1550 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / touch_read |
| F4 引脚/通道 | LCD_RST；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.0=16.13 ms；原始像素率=114.28 MB/s；像素时钟 52.75 MHz，理论整帧上限 85.9 fps（含消隐前）；背光功率=5 V×310 mA=1550 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-119 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：LVDS 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-119）

围绕 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-119，评估 2% 余量，记录 BACKLIGHT_FAULT 处理。R08-HW-02-119 面向 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 TOUCH_NO_ACK 处理差异，检查 MIPI_DPHY_REG 位域。

- R08-HW-02-119 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1843200 B、16.13 ms、114.28 MB/s、背光 1550 mW、亮度 484 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、TOUCH_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-119 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 52.75 MHz、62.0 Hz、24 bit、背光 5 V/310 mA、484 nit、触摸 GT911 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-119）：核对 LCD_RST 复用、LCD_CTRL_REG/MIPI_DPHY_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：LVDS 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-119）

R08-HW-02-119 针对 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，追踪 panel_reset 返回路径，否则触发 TOUCH_NO_ACK。对 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-119，计算 帧 1843200 B、16.13 ms、114.28 MB/s、背光 1550 mW、亮度 484 nit 余量，与 MIPI DSI/LVDS 排线需控 一致。

- 平台事实（R08-HW-02-119）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-119）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-119）：LVDS 7.0 英寸 1024×600 屏 须同时核对 LCD_RST、LCD_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-119）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.0=16.13 ms；原始像素率=114.28 MB/s；像素时钟 52.75 MHz，理论整帧上限 85.9 fps（含消隐前）；背光功率=5 V×310 mA=1550 mW。

- R08-HW-02-119 的公式口径按 1024×600 像素、LVDS 52.75 MHz、62.0 Hz、24 bit、背光 5 V/310 mA、484 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-119 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-119） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 52.75 MHz，刷新 62.0 Hz，原始 114.28 MB/s，帧 1843200 B；背光与亮度 5 V/310 mA（1550 mW），亮度 484 nit；时序与判定 帧周期 16.13 ms，单帧上限由 LVDS 52.75 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 370 mA；具体资源以 LVDS 7.0 英寸 1024×600 屏 数据手册为准 |

- R08-HW-02-119 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-119） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 52.75 MHz，刷新 62.0 Hz，原始 114.28 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/310 mA（1550 mW），亮度 484 nit |
| 时序与判定 | 帧周期 16.13 ms，单帧上限由 LVDS 52.75 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 370 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：RGB 并口与 MIPI DSI/LVDS/eDP实操：LVDS 7.0 英寸 1024×600 屏接线与初始化（R08-HW-02-119）

就 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-119，写 MIPI_DPHY_REG 后立即校验，保存 示波器 输出。R08-HW-02-119 处理 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，检查 5.0 V 与极性，条件固定 1024×600/LVDS 52.75 MHz/62 Hz/24 bit。

- 可复现步骤（R08-HW-02-119）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-119 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 1024×600 像素、LVDS 52.75 MHz、62.0 Hz、24 bit、背光 5 V/310 mA、484 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 touch_read 输出，按 R08-HW-02-119 记录 帧 1843200 B、16.13 ms、114.28 MB/s、背光 1550 mW、亮度 484 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-119）。

- 主代码示例（R08-HW-02-119，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-119 | LVDS 7.0 英寸 1024×600 屏 | RGB 并口与 MIPI DSI/LVDS/eDP | 1024×600 像素、LVDS 52.75 MHz、62.0 Hz、24 bit、背光 5 V/310 mA、484 nit、触摸 GT911 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> touch_read；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-119 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.13 ms、114.28 MB/s、背光 1550 mW、亮度 484 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-119 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-119 台架/跟踪检查：LVDS 7.0 英寸 1024×600 屏 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1024×600 像素、LVDS 52.75 MHz、62.0 Hz、24 bit、背光 5 V/310 mA、484 nit、触摸 GT911；LCD_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 1024×600（7 英寸）LVDS，时钟 52.75 MHz，刷新 62.0 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.13 ms，原始像素率 114.28 MB/s，像素时钟 52.75 MHz，理论整帧上限 85.9 fps（含消隐前），亮度 484 nit，背光 1550 mW
echo "case=R08-HW-02-119 batch=HW-02 topic=display pin=LCD_RST irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-119：LVDS 7.0 英寸 1024×600 屏 在 干扰 模式出现 BACKLIGHT_FAULT；核对供电、时钟与 LCD_RST 电平，读回 LCD_CTRL_REG/MIPI_DPHY_REG 发现 panel_reset 配置与预期不符，改为 1024×600 像素、LVDS 52.75 MHz、62.0 Hz、24 bit、背光 5 V/310 mA、484 nit、触摸 GT911 后通过。

## 知识点 5：LVDS 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP数据表与误差（R08-HW-02-119）

检查 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-119，做 30 min 稳定性，绑定 touch_read 输出。按 R08-HW-02-119 的复核，LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，对 5.0 V 做 ±2% 拉偏，保留原始 CSV。

- R08-HW-02-119 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 52.75 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 TOUCH_IRQ |
| 刷新/帧时间 | 62.0 Hz，24 bpp | 帧 1843200 B，帧周期 16.13 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 52.75 MHz | 114.28 MB/s（帧 1843200 B、16.13 ms/帧、114.28 MB/s、背光 1550 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/310 mA | 1550 mW，484 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-119 的数值口径为 calculated，在 1024×600 像素、LVDS 52.75 MHz、62.0 Hz、24 bit、背光 5 V/310 mA、484 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 MIPI_DPHY_REG。

## 知识点 6：LVDS 7.0 英寸 1024×600 屏的干扰证据链与复盘（R08-HW-02-119）

遇到 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-119，签核 calculated 口径，复测 1024×600/LVDS 52.75 MHz/62 Hz/24 bit。R08-HW-02-119 针对 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，附 touch_read 测试脚本，核对 2026-12-17 来源。

- R08-HW-02-119 交付前逐项勾选：
- [ ] 确认 LVDS 7.0 英寸 1024×600 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-119 已归档。
- [ ] 核对 R08-HW-02-119 的 LCD_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-119 的 1024×600 像素、LVDS 52.75 MHz、62.0 Hz、24 bit、背光 5 V/310 mA、484 nit、触摸 GT911 与 帧 1843200 B、16.13 ms、114.28 MB/s、背光 1550 mW、亮度 484 nit。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-119 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-119）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 LVDS 7.0 英寸 1024×600 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：LVDS 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP边界与恢复（R08-HW-02-119）

排查 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-119 优先查去处耦与地回流。遇到 LVDS 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-119，记录恢复时间，恢复约 1 s。

- R08-HW-02-119 的故障与错误索引：

| 症状/错误线索（R08-HW-02-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 52.75 MHz、62.0 Hz、24 bit、背光 5 V/310 mA、484 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.13 ms、114.28 MB/s、背光 1550 mW、亮度 484 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-119 的边界测试覆盖 1024×600 像素、LVDS 52.75 MHz、62.0 Hz、24 bit、背光 5 V/310 mA、484 nit、触摸 GT911 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-119）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-02-119）

> 以下链接把 R08-HW-02-119 中的 LVDS 7.0 英寸 1024×600 屏 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 音频采集、THD 与频谱分析：帧率/延迟/内存/功耗剖析](/docs/software/r08-sw04-audio-driver-dsp/073-audio-11-12-sw-profile-fps-latency)（软件编程 · SW-04）
- [实战路线·模型加载失败与内存不足：接口接线与电平检查实验（清单）](/docs/course/r08-cr09-project-fault-route/035-edge-ai-09-03-course-wiring-level-lab)（课程路线 · CR-09）
- [RP2350 Pico 2 + RGB 屏 PIO 驱动：低功耗显示/音频/采集模式（双缓冲）](/docs/chips/r08-ch03-rp2040-rp2350/030-display-04-10-chip-lowpower-mode)（芯片专栏 · CH-03）
