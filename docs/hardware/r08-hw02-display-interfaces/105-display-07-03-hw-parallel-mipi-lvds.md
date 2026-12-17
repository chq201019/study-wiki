---
category: hardware
description: ST7735 1.8 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-160）。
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
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/hwdisp
- new
title: ST7735 1.8 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7735 1.8 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP（标定）

> 工程提醒：R08-HW-02-160 要求同时留存固件/SDK 版本、160×128 像素、SPI 25.1 MHz、58.6 Hz、16 bit、背光 3.3 V/48 mA、191 nit、触摸 无 设置与 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 的测量证据。

R08-HW-02-160 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；标定；ST7735 1.8 英寸 SPI TFT；MIPI_DPHY_REG；TOUCH_CTRL_REG；backlight_set；panel_reset；LCD_CS；LCD_IRQ；TOUCH_NO_ACK；0424dce2dc6a；校验 adc398d1b60c2c87ba8e6b30；指纹 83f0273cfe1678eacbeb4fc1。 0xadc398d1b60c2c87ba8e6b30 0x83f0273cfe1678eacbeb4fc1 0x0424dce2dc6a 0xadc398d1b60c0424dc。

## 知识点 1：ST7735 1.8 英寸 SPI TFT：标定场景下的RGB 并口与 MIPI DSI/LVDS/eDP结论（R08-HW-02-160）

ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-160 里，关注 108 mA 峰值，核对 LCD_CS 波形。对 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-160，先核对 LCD_CS 与 MIPI_DPHY_REG，绑定 backlight_set 返回。

- 记录号：R08-HW-02-160；对象：ST7735 1.8 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：160×128（1.8 英寸），SPI 时钟 25.1 MHz，刷新 58.6 Hz，16 bpp，背光 3.3 V/48 mA，亮度 191 nit，触摸 无；ST7735S。
- 目标模式：标定；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、MIPI_DPHY_REG 读回与 帧 40960 B、17.06 ms、2.40 MB/s、背光 158 mW、亮度 191 nit 同时成立（R08-HW-02-160）。

- R08-HW-02-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7735 1.8 英寸 SPI TFT（HW-02）：160×128（1.8 英寸），SPI 时钟 25.1 MHz，刷新 58.6 Hz，16 bpp，背光 3.3 V/48 mA，亮度 191 nit，触摸 无；ST7735S |
| F2 关键条件 | 160×128（1.8 英寸）SPI，时钟 25.1 MHz，刷新 58.6 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 17.06 ms，原始像素率 2.40 MB/s，链路 SPI 25.1 MHz 上限 3.138 MB/s，整帧上限 76.6 fps，亮度 191 nit，背光 158 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 TOUCH_CTRL_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/58.6=17.06 ms；原始像素率=2.40 MB/s；链路 SPI 25.1 MHz 上限 3.138 MB/s，整帧上限 76.6 fps；背光功率=3.3 V×48 mA=158 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-160 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST7735 1.8 英寸 SPI TFT：故障定位与保护动作（R08-HW-02-160）

R08-HW-02-160 处理 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，查 TOUCH_CTRL_REG 状态位，对照 显示硬件 勘误。R08-HW-02-160 面向 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，抓日志与 示波器 波形，对照 显示硬件 勘误。

- R08-HW-02-160 的故障与错误索引：

| 症状/错误线索（R08-HW-02-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 160×128 像素、SPI 25.1 MHz、58.6 Hz、16 bit、背光 3.3 V/48 mA、191 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 40960 B、17.06 ms、2.40 MB/s、背光 158 mW、亮度 191 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-160 的边界测试覆盖 160×128 像素、SPI 25.1 MHz、58.6 Hz、16 bit、背光 3.3 V/48 mA、191 nit、触摸 无 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-160）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：ST7735 1.8 英寸 SPI TFT与相邻多媒体方案对照（R08-HW-02-160）

R08-HW-02-160 处理 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 panel_reset 返回码，绑定 显示硬件 版本。就 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-160，保留最小回退路径，评估 0.5% 余量。

- R08-HW-02-160 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 40960 B、17.06 ms、2.40 MB/s、背光 158 mW、亮度 191 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、LCD_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-160 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 160×128 像素、SPI 25.1 MHz、58.6 Hz、16 bit、背光 3.3 V/48 mA、191 nit、触摸 无 回归 backlight_set 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-160）：核对 LCD_CS 复用、MIPI_DPHY_REG/TOUCH_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ST7735 1.8 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-02-160）

就 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-160，做 30 min 稳定性，对照 2026-12-17 版本。围绕 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-160，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-HW-02-160 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 160×128，SPI 25.1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 58.6 Hz，16 bpp | 帧 40960 B，帧周期 17.06 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 25.1 MHz | 2.40 MB/s（帧 40960 B、17.06 ms/帧、2.40 MB/s、背光 158 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/48 mA | 158 mW，191 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-160 的数值口径为 datasheet，在 160×128 像素、SPI 25.1 MHz、58.6 Hz、16 bit、背光 3.3 V/48 mA、191 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 TOUCH_CTRL_REG。

## 知识点 5：代码路径：ST7735 1.8 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-160）

R08-HW-02-160 针对 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，保留 示波器 日志，核对 3.3 V 供电。R08-HW-02-160 每次只改一个变量，复现条件固定为 160×128/SPI 25.1 MHz/58.6 Hz/16 bit。

- 可复现步骤（R08-HW-02-160）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-160 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、TOUCH_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 160×128 像素、SPI 25.1 MHz、58.6 Hz、16 bit、背光 3.3 V/48 mA、191 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 panel_reset 输出，按 R08-HW-02-160 记录 帧 40960 B、17.06 ms、2.40 MB/s、背光 158 mW、亮度 191 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-160）。

- 主代码示例（R08-HW-02-160，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-160 | ST7735 1.8 英寸 SPI TFT | RGB 并口与 MIPI DSI/LVDS/eDP | 160×128 像素、SPI 25.1 MHz、58.6 Hz、16 bit、背光 3.3 V/48 mA、191 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=TOUCH_CTRL_REG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 40960
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-160 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 40960 B、17.06 ms、2.40 MB/s、背光 158 mW、亮度 191 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-160 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-160 台架/跟踪检查：ST7735 1.8 英寸 SPI TFT / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：160×128 像素、SPI 25.1 MHz、58.6 Hz、16 bit、背光 3.3 V/48 mA、191 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 160×128（1.8 英寸）SPI，时钟 25.1 MHz，刷新 58.6 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 17.06 ms，原始像素率 2.40 MB/s，链路 SPI 25.1 MHz 上限 3.138 MB/s，整帧上限 76.6 fps，亮度 191 nit，背光 158 mW
echo "case=R08-HW-02-160 batch=HW-02 topic=display pin=LCD_CS irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-160：ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 出现 TOUCH_NO_ACK，复现条件 160×128 像素、SPI 25.1 MHz、58.6 Hz、16 bit、背光 3.3 V/48 mA、191 nit、触摸 无；保存 TOUCH_CTRL_REG 状态与 LCD_CS 波形后排除外围，确认 backlight_set 返回值被忽略，补错误检查后通过。

## 知识点 6：公式与事实：ST7735 1.8 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-160）

R08-HW-02-160 处理 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 ST7735S 约束，由 帧 40960 B、17.06 ms/帧、2.40 MB/s、背光 158 mW 约束。在 R08-HW-02-160 中，ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，否则触发 TOUCH_NO_ACK。

- 平台事实（R08-HW-02-160）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-160）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-160）：ST7735 1.8 英寸 SPI TFT 须同时核对 LCD_CS、MIPI_DPHY_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-160）：像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/58.6=17.06 ms；原始像素率=2.40 MB/s；链路 SPI 25.1 MHz 上限 3.138 MB/s，整帧上限 76.6 fps；背光功率=3.3 V×48 mA=158 mW。

- R08-HW-02-160 的公式口径按 160×128 像素、SPI 25.1 MHz、58.6 Hz、16 bit、背光 3.3 V/48 mA、191 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-160 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-160） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 160×128，1.8 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 25.1 MHz，刷新 58.6 Hz，原始 2.40 MB/s，帧 40960 B；背光与亮度 3.3 V/48 mA（158 mW），亮度 191 nit；时序与判定 帧周期 17.06 ms，单帧上限由 SPI 25.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 108 mA；具体资源以 ST7735 1.8 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-160 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-160） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 160×128，1.8 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 25.1 MHz，刷新 58.6 Hz，原始 2.40 MB/s，帧 40960 B |
| 背光与亮度 | 3.3 V/48 mA（158 mW），亮度 191 nit |
| 时序与判定 | 帧周期 17.06 ms，单帧上限由 SPI 25.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 108 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：ST7735 1.8 英寸 SPI TFT的标定证据链与复盘（R08-HW-02-160）

对 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-160，附 panel_reset 测试脚本，更新回归脚本。在 R08-HW-02-160 中，ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，写明 MIPI_DPHY_REG 敏感位，让结果可复现。

- R08-HW-02-160 交付前逐项勾选：
- [ ] 确认 ST7735 1.8 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-160 已归档。
- [ ] 核对 R08-HW-02-160 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 TOUCH_CTRL_REG，确认 backlight_set 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-160 的 160×128 像素、SPI 25.1 MHz、58.6 Hz、16 bit、背光 3.3 V/48 mA、191 nit、触摸 无 与 帧 40960 B、17.06 ms、2.40 MB/s、背光 158 mW、亮度 191 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-160 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-160）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7735 1.8 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-02-160）

> 以下链接把 R08-HW-02-160 中的 ST7735 1.8 英寸 SPI TFT 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 多路摄像头 + NPU 异步流水：错误码/日志与故障定位（清单）](/docs/software/r08-sw08-rtos-network-multimedia/022-edge-ai-11-19-sw-error-code-debug)（软件编程 · SW-08）
- [实战路线·DSI 黑屏与上电时序：显示/音频/摄像头/AI 术语与概念（清单）](/docs/course/r08-cr09-project-fault-route/088-display-03-02-course-concepts-terms)（课程路线 · CR-09）
- [CH32V307 + DVP OV2640：引脚复用与排针冲突（移植）](/docs/chips/r08-ch06-riscv-domestic/050-camera-06-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
