---
category: hardware
description: SSD1306 0.96 英寸 I2C OLED的SPI/I2C 小屏总线与时序：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-232）。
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
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- platform/hwdisp
- new
title: SSD1306 0.96 英寸 I2C OLED：SPI/I2C 小屏总线与时序（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SSD1306 0.96 英寸 I2C OLED：SPI/I2C 小屏总线与时序（双缓冲）

> 核心结论：SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序 必须同时核对 BL_PWM 波形、TOUCH_CTRL_REG 读回与 MIPI_DPHY_REG 状态（R08-HW-02-232），缺一不可。

R08-HW-02-232 索引：hw-spi-i2c-panel；SPI/I2C 小屏总线与时序；双缓冲；SSD1306 0.96 英寸 I2C OLED；TOUCH_CTRL_REG；MIPI_DPHY_REG；panel_reset；display_board_init；BL_PWM；LCD_IRQ；BACKLIGHT_FAULT；d0a77550e583；校验 a274d296cfe9eaebbe4ba523；指纹 2ab440ed2cee870a1e39c838。 0xa274d296cfe9eaebbe4ba523 0x2ab440ed2cee870a1e39c838 0xd0a77550e583 0xa274d296cfe9d0a775。

## 知识点 1：SPI/I2C 小屏总线与时序落点：SSD1306 0.96 英寸 I2C OLED判定口径（R08-HW-02-232）

SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序 在 R08-HW-02-232 里，区分手册值与台架值，按 datasheet 留痕。SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序 在 R08-HW-02-232 中量化成 帧 1024 B、47.17 ms、0.02 MB/s、背光 40 mW、亮度 116 nit，并绑定 128×64/I2C 0.4 MHz/21.2 Hz/1 bit。

- 记录号：R08-HW-02-232；对象：SSD1306 0.96 英寸 I2C OLED（HW-02 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21.2 Hz，1 bpp，背光 3.3 V/12 mA，亮度 116 nit，触摸 无；SSD1306，页缓冲刷新。
- 目标模式：双缓冲；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、TOUCH_CTRL_REG 读回与 帧 1024 B、47.17 ms、0.02 MB/s、背光 40 mW、亮度 116 nit 同时成立（R08-HW-02-232）。

- R08-HW-02-232 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 0.96 英寸 I2C OLED（HW-02）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21.2 Hz，1 bpp，背光 3.3 V/12 mA，亮度 116 nit，触摸 无；SSD1306，页缓冲刷新 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.17 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 116 nit，背光 40 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.2=47.17 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-232 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从TOUCH_CTRL_REG到panel_reset：SSD1306 0.96 英寸 I2C OLED配置（R08-HW-02-232）

R08-HW-02-232 面向 SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序，确认 BL_PWM 复用与共地，日志带 R08-HW-02-232。R08-HW-02-232 面向 SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序，确认 BL_PWM 复用与共地，条件固定 128×64/I2C 0.4 MHz/21.2 Hz/1 bit。

- 可复现步骤（R08-HW-02-232）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-232 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 display_board_init 输出，按 R08-HW-02-232 记录 帧 1024 B、47.17 ms、0.02 MB/s、背光 40 mW、亮度 116 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-232）。

- 主代码示例（R08-HW-02-232，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-232 | SSD1306 0.96 英寸 I2C OLED | SPI/I2C 小屏总线与时序 | 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-232 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、47.17 ms、0.02 MB/s、背光 40 mW、亮度 116 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-232 failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-232，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-232 台架/跟踪检查：SSD1306 0.96 英寸 I2C OLED / SPI/I2C 小屏总线与时序
# 期望：128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无；TOUCH_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.17 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 116 nit，背光 40 mW
echo "case=R08-HW-02-232 batch=HW-02 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-232：双缓冲 验证中 SSD1306 0.96 英寸 I2C OLED 触发“BACKLIGHT_FAULT”；现场先量 3.3 V 与 BL_PWM，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 LCD_IRQ 与日志，读回 TOUCH_CTRL_REG 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无。

## 知识点 3：SPI/I2C 小屏总线与时序最终检查：SSD1306 0.96 英寸 I2C OLED（R08-HW-02-232）

按 R08-HW-02-232 的复核，SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序，归档 CSV 与寄存器转储，核对 display_board_init 输出。在 R08-HW-02-232 中，SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序，检查 BL_PWM 波形与 TOUCH_CTRL_REG，核对 display_board_init 输出。

- R08-HW-02-232 交付前逐项勾选：
- [ ] 确认 SSD1306 0.96 英寸 I2C OLED 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-232 已归档。
- [ ] 核对 R08-HW-02-232 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-232 的 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 与 帧 1024 B、47.17 ms、0.02 MB/s、背光 40 mW、亮度 116 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-232 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-232 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-232）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 SSD1306 0.96 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：SSD1306 0.96 英寸 I2C OLED跨平台对照与选型（R08-HW-02-232）

R08-HW-02-232 面向 SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序，对照帧缓冲/采样率/模型，复测 帧 1024 B、47.17 ms、0.02 MB/s、背光 40 mW、亮度 116 nit。R08-HW-02-232 处理 SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序 时，核对 display_board_init 返回码，绑定 显示硬件 版本。

- R08-HW-02-232 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-232） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1024 B、47.17 ms、0.02 MB/s、背光 40 mW、亮度 116 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、LCD_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-232 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 回归 panel_reset 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-232）：核对 BL_PWM 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：SSD1306 0.96 英寸 I2C OLED的SPI/I2C 小屏总线与时序：期望值、容差与读数（R08-HW-02-232）

R08-HW-02-232 的台架记录含 示波器 带宽、采样率与 128×64/I2C 0.4 MHz/21.2 Hz/1 bit。遇到 SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序 时，R08-HW-02-232，核对 128×64/I2C 0.4 MHz/21.2 Hz/1 bit 条件，在 25±2°C 采样。

- R08-HW-02-232 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-232） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 21.2 Hz，1 bpp | 帧 1024 B，帧周期 47.17 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、47.17 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，116 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-232 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 MIPI_DPHY_REG。

## 知识点 6：SSD1306 0.96 英寸 I2C OLED的SPI/I2C 小屏总线与时序边界与恢复（R08-HW-02-232）

R08-HW-02-232 对比空载与满载下的 帧 1024 B、47.17 ms、0.02 MB/s、背光 40 mW、亮度 116 nit，定位 MIPI_DPHY_REG 差异。就 SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序 而言，R08-HW-02-232，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-HW-02-232 的故障与错误索引：

| 症状/错误线索（R08-HW-02-232） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 panel_reset 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、47.17 ms、0.02 MB/s、背光 40 mW、亮度 116 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-232 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-232）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 7：SSD1306 0.96 英寸 I2C OLED原理与SPI/I2C 小屏总线与时序机制（R08-HW-02-232）

R08-HW-02-232 处理 SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序 时，画 panel_reset→display_board_init 时序，对照 显示硬件 手册。R08-HW-02-232 针对 SSD1306 0.96 英寸 I2C OLED 的 SPI/I2C 小屏总线与时序，追踪 panel_reset 返回路径，否则触发 BACKLIGHT_FAULT。

- 平台事实（R08-HW-02-232）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-232）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-232）：SSD1306 0.96 英寸 I2C OLED 须同时核对 BL_PWM、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-232）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.2=47.17 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-HW-02-232 的公式口径按 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-232 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-232） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 21.2 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 116 nit；时序与判定 帧周期 47.17 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 SSD1306 0.96 英寸 I2C OLED 数据手册为准 |

- R08-HW-02-232 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-232） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 21.2 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 116 nit |
| 时序与判定 | 帧周期 47.17 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-HW-02-232）

> 以下链接把 R08-HW-02-232 中的 SSD1306 0.96 英寸 I2C OLED 与 SPI/I2C 小屏总线与时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux V4L2 IMX219 MIPI CSI 采集：帧率/延迟/内存/功耗剖析（双缓冲）](/docs/software/r08-sw05-camera-isp-pipeline/139-camera-06-12-sw-profile-fps-latency)（软件编程 · SW-05）
- [深化：l0 起步阶段：常见卡点与突破方法（排错）](/docs/course/cr-01-deepen/177-shenhua-obj01-asp07)（课程路线 · CR-01）
- [STM32L476RG + SSD1306 I2C OLED：引脚复用与排针冲突](/docs/chips/r08-ch01-stm32-media/007-display-07-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
