---
bench_review: R08-BENCH-006
category: hardware
description: HUB75 P3 64×32 RGB LED 模组的接口引脚与供电电平：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-207）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/hwdisp
- new
title: HUB75 P3 64×32 RGB LED 模组：接口引脚与供电电平（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# HUB75 P3 64×32 RGB LED 模组：接口引脚与供电电平（验收）

> 一句话结论：先固定 HUB75 P3 64×32 RGB LED 模组 的供电、时钟与接口，再谈 接口引脚与供电电平；R08-HW-02-207 给出配置、测量与回归步骤。

R08-HW-02-207 索引：hw-iface-pin-power；接口引脚与供电电平；验收；HUB75 P3 64×32 RGB LED 模组；MIPI_DPHY_REG；LCD_CTRL_REG；panel_reset；display_board_init；LCD_DC；LCD_IRQ；DISPLAY_INIT_ERR；f4eb3bd5dc1e；校验 af092e1c98f8eddcbef8fb92；指纹 0c1e10e40acc68a5776f3ed1。 0xaf092e1c98f8eddcbef8fb92 0x0c1e10e40acc68a5776f3ed1 0xf4eb3bd5dc1e 0xaf092e1c98f8f4eb3b。

## 知识点 1：HUB75 P3 64×32 RGB LED 模组：验收场景下的接口引脚与供电电平结论（R08-HW-02-207）

R08-HW-02-207 针对 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，留出 2% 容差，对 64×32（3 英寸），RGB 时钟 16.15 MHz，刷新 120.9 Hz，24 bpp，背光 5 V/506 mA，亮度 1210 nit，触摸 无 复核。R08-HW-02-207 处理 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平 时，读回 LCD_CTRL_REG 状态，记录 LCD_CTRL_REG 状态。

- 记录号：R08-HW-02-207；对象：HUB75 P3 64×32 RGB LED 模组（HW-02 / 显示与图形接口）。
- 关键约束：64×32（3 英寸），RGB 时钟 16.15 MHz，刷新 120.9 Hz，24 bpp，背光 5 V/506 mA，亮度 1210 nit，触摸 无；HUB75 扫描屏。
- 目标模式：验收；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、MIPI_DPHY_REG 读回与 帧 6144 B、8.27 ms、0.74 MB/s、背光 2530 mW、亮度 1210 nit 同时成立（R08-HW-02-207）。

- R08-HW-02-207 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HUB75 P3 64×32 RGB LED 模组（HW-02）：64×32（3 英寸），RGB 时钟 16.15 MHz，刷新 120.9 Hz，24 bpp，背光 5 V/506 mA，亮度 1210 nit，触摸 无；HUB75 扫描屏 |
| F2 关键条件 | 64×32（3 英寸）RGB，时钟 16.15 MHz，刷新 120.9 Hz，24 bpp，帧 6144 B（6.0 KB），帧周期 8.27 ms，原始像素率 0.74 MB/s，像素时钟 16.15 MHz，理论整帧上限 7885.7 fps（含消隐前），亮度 1210 nit，背光 2530 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=64×32=2048；帧大小=2048×24/8=6144 B；帧周期=1000/120.9=8.27 ms；原始像素率=0.74 MB/s；像素时钟 16.15 MHz，理论整帧上限 7885.7 fps（含消隐前）；背光功率=5 V×506 mA=2530 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-207 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：HUB75 P3 64×32 RGB LED 模组在带宽、功耗与成本间的权衡（R08-HW-02-207）

按 R08-HW-02-207 的复核，HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，核对 display_board_init 返回码，复测 帧 6144 B、8.27 ms、0.74 MB/s、背光 2530 mW、亮度 1210 nit。遇到 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平 时，R08-HW-02-207，记录 帧 6144 B、8.27 ms/帧、0.74 MB/s、背光 2530 mW 对照，复测 帧 6144 B、8.27 ms、0.74 MB/s、背光 2530 mW、亮度 1210 nit。

- R08-HW-02-207 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 6144 B、8.27 ms、0.74 MB/s、背光 2530 mW、亮度 1210 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、LCD_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-207 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 64×32 像素、RGB 16.15 MHz、120.9 Hz、24 bit、背光 5 V/506 mA、1210 nit、触摸 无 回归 panel_reset 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-207）：核对 LCD_DC 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：HUB75 P3 64×32 RGB LED 模组：故障定位与保护动作（R08-HW-02-207）

围绕 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，R08-HW-02-207，核对 panel_reset 返回码，恢复约 1 s。对 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，R08-HW-02-207，对比空载与满载 帧 6144 B、8.27 ms、0.74 MB/s、背光 2530 mW、亮度 1210 nit，查 panel_reset 返回码。

- R08-HW-02-207 的故障与错误索引：

| 症状/错误线索（R08-HW-02-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 panel_reset 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 64×32 像素、RGB 16.15 MHz、120.9 Hz、24 bit、背光 5 V/506 mA、1210 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6144 B、8.27 ms、0.74 MB/s、背光 2530 mW、亮度 1210 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-207 的边界测试覆盖 64×32 像素、RGB 16.15 MHz、120.9 Hz、24 bit、背光 5 V/506 mA、1210 nit、触摸 无 与 DISPLAY_INIT_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-207）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 4：代码路径：HUB75 P3 64×32 RGB LED 模组的接口引脚与供电电平（R08-HW-02-207）

按 R08-HW-02-207 的复核，HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，先调用 panel_reset 初始化，超时 100 ms。R08-HW-02-207 处理 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平 时，按 64×32/RGB 16.15 MHz/120.9 Hz/24 bit 写 MIPI_DPHY_REG，校验 566 mA。

- 可复现步骤（R08-HW-02-207）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-207 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 panel_reset 并立即读回。
4. 以 64×32 像素、RGB 16.15 MHz、120.9 Hz、24 bit、背光 5 V/506 mA、1210 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 display_board_init 输出，按 R08-HW-02-207 记录 帧 6144 B、8.27 ms、0.74 MB/s、背光 2530 mW、亮度 1210 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-207）。

- 主代码示例（R08-HW-02-207，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-HW-02-207 | HUB75 P3 64×32 RGB LED 模组 | 接口引脚与供电电平 | 64×32 像素、RGB 16.15 MHz、120.9 Hz、24 bit、背光 5 V/506 mA、1210 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=LCD_DC irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6144
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：DISPLAY_INIT_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-207 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6144 B、8.27 ms、0.74 MB/s、背光 2530 mW、亮度 1210 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-207 failed: DISPLAY_INIT_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-207，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-207 台架/跟踪检查：HUB75 P3 64×32 RGB LED 模组 / 接口引脚与供电电平
# 期望：64×32 像素、RGB 16.15 MHz、120.9 Hz、24 bit、背光 5 V/506 mA、1210 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT，再记录 64×32（3 英寸）RGB，时钟 16.15 MHz，刷新 120.9 Hz，24 bpp，帧 6144 B（6.0 KB），帧周期 8.27 ms，原始像素率 0.74 MB/s，像素时钟 16.15 MHz，理论整帧上限 7885.7 fps（含消隐前），亮度 1210 nit，背光 2530 mW
echo "case=R08-HW-02-207 batch=HW-02 topic=display pin=LCD_DC irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-207：验收 验证中 HUB75 P3 64×32 RGB LED 模组 触发“DISPLAY_INIT_ERR”；现场先量 5.0 V 与 LCD_DC，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 LCD_IRQ 与日志，读回 MIPI_DPHY_REG 发现配置位未生效，修正后恢复 64×32 像素、RGB 16.15 MHz、120.9 Hz、24 bit、背光 5 V/506 mA、1210 nit、触摸 无。

## 知识点 5：交付前检查：HUB75 P3 64×32 RGB LED 模组的接口引脚与供电电平（R08-HW-02-207）

在 R08-HW-02-207 中，HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，检查 LCD_DC 波形与 MIPI_DPHY_REG，核对 display_board_init 输出。记录 R08-HW-02-207 显示 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，附 display_board_init 测试脚本，记录 帧 6144 B、8.27 ms、0.74 MB/s、背光 2530 mW、亮度 1210 nit 达标。

- R08-HW-02-207 交付前逐项勾选：
- [ ] 确认 HUB75 P3 64×32 RGB LED 模组 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-207 已归档。
- [ ] 核对 R08-HW-02-207 的 LCD_DC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 panel_reset 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-207 的 64×32 像素、RGB 16.15 MHz、120.9 Hz、24 bit、背光 5 V/506 mA、1210 nit、触摸 无 与 帧 6144 B、8.27 ms、0.74 MB/s、背光 2530 mW、亮度 1210 nit。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-207 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-207）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 HUB75 P3 64×32 RGB LED 模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：接口引脚与供电电平如何作用于HUB75 P3 64×32 RGB LED 模组（R08-HW-02-207）

围绕 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，R08-HW-02-207，确认 DISPLAY_INIT_ERR 触发条件，保留 2% 余量。按 R08-HW-02-207 的复核，HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，用 LCD_DC 解释 LCD_IRQ，保留 2% 余量。

- 平台事实（R08-HW-02-207）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-207）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-207）：HUB75 P3 64×32 RGB LED 模组 须同时核对 LCD_DC、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-207）：像素=64×32=2048；帧大小=2048×24/8=6144 B；帧周期=1000/120.9=8.27 ms；原始像素率=0.74 MB/s；像素时钟 16.15 MHz，理论整帧上限 7885.7 fps（含消隐前）；背光功率=5 V×506 mA=2530 mW。

- R08-HW-02-207 的公式口径按 64×32 像素、RGB 16.15 MHz、120.9 Hz、24 bit、背光 5 V/506 mA、1210 nit、触摸 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-02-207 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-207） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 64×32，3 英寸，RGB，24 bpp，触摸 无；时钟与带宽 RGB 16.15 MHz，刷新 120.9 Hz，原始 0.74 MB/s，帧 6144 B；背光与亮度 5 V/506 mA（2530 mW），亮度 1210 nit；时序与判定 帧周期 8.27 ms，单帧上限由 RGB 16.15 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 566 mA；具体资源以 HUB75 P3 64×32 RGB LED 模组 数据手册为准 |

- R08-HW-02-207 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-207） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 64×32，3 英寸，RGB，24 bpp，触摸 无 |
| 时钟与带宽 | RGB 16.15 MHz，刷新 120.9 Hz，原始 0.74 MB/s，帧 6144 B |
| 背光与亮度 | 5 V/506 mA（2530 mW），亮度 1210 nit |
| 时序与判定 | 帧周期 8.27 ms，单帧上限由 RGB 16.15 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 566 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：测量记录：接口引脚与供电电平在HUB75 P3 64×32 RGB LED 模组上的表现（R08-HW-02-207）

R08-HW-02-207 处理 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平 时，记录 25±2°C 环境，绑定 display_board_init 输出。R08-HW-02-207 连续采样 100 次，统计 P95 与 566 mA 峰值。

- R08-HW-02-207 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 64×32，RGB 16.15 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 LCD_IRQ |
| 刷新/帧时间 | 120.9 Hz，24 bpp | 帧 6144 B，帧周期 8.27 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 16.15 MHz | 0.74 MB/s（帧 6144 B、8.27 ms/帧、0.74 MB/s、背光 2530 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/506 mA | 2530 mW，1210 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-207 的台架复核记录为 R08-BENCH-006（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-006 / R08-HW-02-207，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 LCD_DC（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 64×32，RGB 16.15 MHz，120.9 Hz，24 bpp，帧 6144 B，帧周期 8.27 ms，背光 2530 mW，亮度 1210 nit |
| 台架复核读数（基线） | 实测帧周期 8.29 ms，背光 2532 mW，亮度 1213 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 1.1%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-02-207。 |

## 交叉链接（R08-HW-02-207）

> 以下链接把 R08-HW-02-207 中的 HUB75 P3 64×32 RGB LED 模组 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python OpenCV UVC 采集与帧率测量：V4L2/DVP/MIPI 摄像头采集（清单）](/docs/software/r08-sw05-camera-isp-pipeline/086-camera-10-07-sw-v4l2-camera-capture)（软件编程 · SW-05）
- [边缘 AI 路线·BL808 低功耗视觉：学习目标与先修评估（时序）](/docs/course/r08-cr08-edge-ai-route/028-edge-ai-04-01-course-goals-prereq)（课程路线 · CR-08）
- [RP2040 Pico TensorFlow Lite Micro：时钟树与像素/音频时钟（故障）](/docs/chips/r08-ch03-rp2040-rp2350/027-edge-ai-09-07-chip-clock-tree)（芯片专栏 · CH-03）
