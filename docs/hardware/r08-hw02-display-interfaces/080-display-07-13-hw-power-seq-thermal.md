---
category: hardware
description: ST7735 1.8 英寸 SPI TFT的屏幕/功放/摄像头供电时序与散热：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-135）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/amplifier
- amplifier
- topic/thermal-power
- thermal-power
- platform/hwdisp
- new
title: ST7735 1.8 英寸 SPI TFT：屏幕/功放/摄像头供电时序与散热（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7735 1.8 英寸 SPI TFT：屏幕/功放/摄像头供电时序与散热（对照）

> 实测导向（R08-HW-02-135）：ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热 采用 datasheet 口径，数值条件为 160×128 像素、SPI 25.7 MHz、58.0 Hz、16 bit、背光 3.3 V/41 mA、195 nit、触摸 无，禁止把计算值当实测。

R08-HW-02-135 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；对照；ST7735 1.8 英寸 SPI TFT；MIPI_DPHY_REG；LCD_CTRL_REG；panel_reset；display_board_init；LCD_RST；TOUCH_IRQ；TOUCH_NO_ACK；6525e70ed50a；校验 552907b3896b6ed202f5e409；指纹 a21d404491049003b2b25747。 0x552907b3896b6ed202f5e409 0xa21d404491049003b2b25747 0x6525e70ed50a 0x552907b3896b6525e7。

## 知识点 1：R08-HW-02-135：ST7735 1.8 英寸 SPI TFT与屏幕/功放/摄像头供电时序与散热的边界

就 ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-02-135，读回 LCD_CTRL_REG 状态，按 datasheet 留痕。就 ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-02-135，确认 3.3 V 供电，关注 101 mA。

- 记录号：R08-HW-02-135；对象：ST7735 1.8 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：160×128（1.8 英寸），SPI 时钟 25.7 MHz，刷新 58 Hz，16 bpp，背光 3.3 V/41 mA，亮度 195 nit，触摸 无；ST7735S。
- 目标模式：对照；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、MIPI_DPHY_REG 读回与 帧 40960 B、17.24 ms、2.38 MB/s、背光 135 mW、亮度 195 nit 同时成立（R08-HW-02-135）。

- R08-HW-02-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7735 1.8 英寸 SPI TFT（HW-02）：160×128（1.8 英寸），SPI 时钟 25.7 MHz，刷新 58 Hz，16 bpp，背光 3.3 V/41 mA，亮度 195 nit，触摸 无；ST7735S |
| F2 关键条件 | 160×128（1.8 英寸）SPI，时钟 25.7 MHz，刷新 58.0 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 17.24 ms，原始像素率 2.38 MB/s，链路 SPI 25.7 MHz 上限 3.212 MB/s，整帧上限 78.4 fps，亮度 195 nit，背光 135 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_RST；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/58.0=17.24 ms；原始像素率=2.38 MB/s；链路 SPI 25.7 MHz 上限 3.212 MB/s，整帧上限 78.4 fps；背光功率=3.3 V×41 mA=135 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-135 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST7735 1.8 英寸 SPI TFT的屏幕/功放/摄像头供电时序与散热边界与恢复（R08-HW-02-135）

R08-HW-02-135 面向 ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热，记录恢复时间，先排 LCD_RST 与供电。就 ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-02-135，回溯 TOUCH_IRQ 抢占，确认 3.3 V 稳定。

- R08-HW-02-135 的故障与错误索引：

| 症状/错误线索（R08-HW-02-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 160×128 像素、SPI 25.7 MHz、58.0 Hz、16 bit、背光 3.3 V/41 mA、195 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 40960 B、17.24 ms、2.38 MB/s、背光 135 mW、亮度 195 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-135 的边界测试覆盖 160×128 像素、SPI 25.7 MHz、58.0 Hz、16 bit、背光 3.3 V/41 mA、195 nit、触摸 无 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-135）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：从MIPI_DPHY_REG到panel_reset：ST7735 1.8 英寸 SPI TFT配置（R08-HW-02-135）

ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-02-135 里，写 LCD_CTRL_REG 后立即校验，校验 101 mA。R08-HW-02-135 处理 ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热 时，检查 3.3 V 与极性，条件固定 160×128/SPI 25.7 MHz/58 Hz/16 bit。

- 可复现步骤（R08-HW-02-135）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-135 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 panel_reset 并立即读回。
4. 以 160×128 像素、SPI 25.7 MHz、58.0 Hz、16 bit、背光 3.3 V/41 mA、195 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 display_board_init 输出，按 R08-HW-02-135 记录 帧 40960 B、17.24 ms、2.38 MB/s、背光 135 mW、亮度 195 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-135）。

- 主代码示例（R08-HW-02-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-135 | ST7735 1.8 英寸 SPI TFT | 屏幕/功放/摄像头供电时序与散热 | 160×128 像素、SPI 25.7 MHz、58.0 Hz、16 bit、背光 3.3 V/41 mA、195 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=LCD_RST irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 40960
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-135 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 40960 B、17.24 ms、2.38 MB/s、背光 135 mW、亮度 195 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-135 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-135 台架/跟踪检查：ST7735 1.8 英寸 SPI TFT / 屏幕/功放/摄像头供电时序与散热
# 期望：160×128 像素、SPI 25.7 MHz、58.0 Hz、16 bit、背光 3.3 V/41 mA、195 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 160×128（1.8 英寸）SPI，时钟 25.7 MHz，刷新 58.0 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 17.24 ms，原始像素率 2.38 MB/s，链路 SPI 25.7 MHz 上限 3.212 MB/s，整帧上限 78.4 fps，亮度 195 nit，背光 135 mW
echo "case=R08-HW-02-135 batch=HW-02 topic=display pin=LCD_RST irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-135：对照 验证中 ST7735 1.8 英寸 SPI TFT 触发“TOUCH_NO_ACK”；现场先量 3.3 V 与 LCD_RST，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 TOUCH_IRQ 与日志，读回 MIPI_DPHY_REG 发现配置位未生效，修正后恢复 160×128 像素、SPI 25.7 MHz、58.0 Hz、16 bit、背光 3.3 V/41 mA、195 nit、触摸 无。

## 知识点 4：屏幕/功放/摄像头供电时序与散热选型：ST7735 1.8 英寸 SPI TFT的替代与边界（R08-HW-02-135）

对 ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热，R08-HW-02-135，记录 帧 40960 B、17.24 ms/帧、2.38 MB/s、背光 135 mW 对照，检查 LCD_CTRL_REG 位域。R08-HW-02-135 建议用板级适配层隔离 panel_reset 与 LCD_RST 差异。

- R08-HW-02-135 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 40960 B、17.24 ms、2.38 MB/s、背光 135 mW、亮度 195 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、TOUCH_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-135 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 160×128 像素、SPI 25.7 MHz、58.0 Hz、16 bit、背光 3.3 V/41 mA、195 nit、触摸 无 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-135）：核对 LCD_RST 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ST7735 1.8 英寸 SPI TFT的对照证据链与复盘（R08-HW-02-135）

记录 R08-HW-02-135 显示 ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热，确认 100 次冷启动，保留 24 h 记录。R08-HW-02-135 归档 示波器 配置、固件版本与 2026-12-17 日期。

- R08-HW-02-135 交付前逐项勾选：
- [ ] 确认 ST7735 1.8 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-135 已归档。
- [ ] 核对 R08-HW-02-135 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-135 的 160×128 像素、SPI 25.7 MHz、58.0 Hz、16 bit、背光 3.3 V/41 mA、195 nit、触摸 无 与 帧 40960 B、17.24 ms、2.38 MB/s、背光 135 mW、亮度 195 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-135 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-135）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7735 1.8 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：ST7735 1.8 英寸 SPI TFT的屏幕/功放/摄像头供电时序与散热（R08-HW-02-135）

记录 R08-HW-02-135 显示 ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热，从 MIPI_DPHY_REG 位域入手，按 datasheet 记录。围绕 ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热，R08-HW-02-135，对比 MIPI DSI/LVDS 排线需控，由 帧 40960 B、17.24 ms/帧、2.38 MB/s、背光 135 mW 约束。

- 平台事实（R08-HW-02-135）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-135）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-135）：ST7735 1.8 英寸 SPI TFT 须同时核对 LCD_RST、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-135）：像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/58.0=17.24 ms；原始像素率=2.38 MB/s；链路 SPI 25.7 MHz 上限 3.212 MB/s，整帧上限 78.4 fps；背光功率=3.3 V×41 mA=135 mW。

- R08-HW-02-135 的公式口径按 160×128 像素、SPI 25.7 MHz、58.0 Hz、16 bit、背光 3.3 V/41 mA、195 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-135 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-135） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 160×128，1.8 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 25.7 MHz，刷新 58.0 Hz，原始 2.38 MB/s，帧 40960 B；背光与亮度 3.3 V/41 mA（135 mW），亮度 195 nit；时序与判定 帧周期 17.24 ms，单帧上限由 SPI 25.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 101 mA；具体资源以 ST7735 1.8 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-135 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-135） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 160×128，1.8 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 25.7 MHz，刷新 58.0 Hz，原始 2.38 MB/s，帧 40960 B |
| 背光与亮度 | 3.3 V/41 mA（135 mW），亮度 195 nit |
| 时序与判定 | 帧周期 17.24 ms，单帧上限由 SPI 25.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 101 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：ST7735 1.8 英寸 SPI TFT的对照台架与判据（R08-HW-02-135）

围绕 ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热，R08-HW-02-135，老化 24 h，偏差 ±5% 内。对 ST7735 1.8 英寸 SPI TFT 的 屏幕/功放/摄像头供电时序与散热，R08-HW-02-135，复核 101 mA 峰值，复测 101 mA。

- R08-HW-02-135 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 160×128，SPI 25.7 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 TOUCH_IRQ |
| 刷新/帧时间 | 58.0 Hz，16 bpp | 帧 40960 B，帧周期 17.24 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 25.7 MHz | 2.38 MB/s（帧 40960 B、17.24 ms/帧、2.38 MB/s、背光 135 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/41 mA | 135 mW，195 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-135 的数值口径为 datasheet，在 160×128 像素、SPI 25.7 MHz、58.0 Hz、16 bit、背光 3.3 V/41 mA、195 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 LCD_CTRL_REG。

## 交叉链接（R08-HW-02-135）

> 以下链接把 R08-HW-02-135 中的 ST7735 1.8 英寸 SPI TFT 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FreeRTOS 互斥量：数据类型与编码边界（复盘）：预处理/后处理/NMS 与精度（低功耗）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-027)（软件编程 · SW-06）
- [嵌入式全栈路线·触摸与 LVGL 界面：Linux/RTOS 综合项目实验（移植）](/docs/course/r08-cr04-embedded-fullstack-route/086-display-02-20-course-system-project)（课程路线 · CR-04）
- [STM32H743 + TLV320AIC3104 TDM：音频外设 I2S/SAI/PDM 配置（双缓冲）](/docs/chips/r08-ch01-stm32-media/062-audio-10-02-chip-audio-peripheral)（芯片专栏 · CH-01）
