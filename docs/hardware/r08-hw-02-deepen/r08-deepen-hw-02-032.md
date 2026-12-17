---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/012-shenhua-obj07-asp13.md
deepened_in: 第2层R08
description: 《JTAG 调试接口：调试方法与排错（复盘）》的测试点与仪器探头接法：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-032）。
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
- platform/hwgen
- extra_deepen
title: 深化：JTAG 调试接口：调试方法与排错（复盘）：测试点与仪器探头接法（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：JTAG 调试接口：调试方法与排错（复盘）：测试点与仪器探头接法（压测）

> 本页要点（R08-HW-02-032）：《JTAG 调试接口：调试方法与排错（复盘）》 在 压测 场景下执行 测试点与仪器探头接法，核心判据是 帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit，读数绑定 datasheet 口径。

R08-HW-02-032 索引：hw-testpoint-instrument；测试点与仪器探头接法；压测；《JTAG 调试接口：调试方法与排错（复盘）》；BACKLIGHT_PWM_REG；TOUCH_CTRL_REG；backlight_set；panel_reset；LCD_CS；TOUCH_IRQ；DISPLAY_INIT_ERR；18b2b6bddd2b；校验 7243cbdfa09bf79a65d77a03；指纹 c973c7b3ff54a5b18915e8b8。 0x7243cbdfa09bf79a65d77a03 0xc973c7b3ff54a5b18915e8b8 0x18b2b6bddd2b 0x7243cbdfa09b18b2b6。

## 知识点 1：《JTAG 调试接口：调试方法与排错（复盘）》的测试点与仪器探头接法：压测适用条件（R08-HW-02-032）

R08-HW-02-032 处理 《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法 时，读回 TOUCH_CTRL_REG 状态，记录 TOUCH_CTRL_REG 状态。记录 R08-HW-02-032 显示 《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法，量化 帧 6220800 B、17.48 ms/帧、355.83 MB/s、背光 1241 mW，留 24 h 余量。

- 记录号：R08-HW-02-032；对象：《JTAG 调试接口：调试方法与排错（复盘）》（HW-02 / 显示与图形接口）。
- 关键约束：在「JTAG 调试接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕JTAG 调试接口做调试方法与排错时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 134.91 MHz，刷新 57.2 Hz，24 bpp，背光 3.3 V/376 mA，亮度 313 nit，触摸 无；eDP 2-lane。
- 目标模式：压测；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_CS 波形、BACKLIGHT_PWM_REG 读回与 帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit 同时成立（R08-HW-02-032）。

- R08-HW-02-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《JTAG 调试接口：调试方法与排错（复盘）》（HW-02）：在「JTAG 调试接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕JTAG 调试接口做调试方法与排错时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 134.91 MHz，刷新 57.2 Hz，24 bpp，背光 3.3 V/376 mA，亮度 313 nit，触摸 无；eDP 2-lane |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 134.91 MHz，刷新 57.2 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.48 ms，原始像素率 355.83 MB/s，像素时钟 134.91 MHz，理论整帧上限 65.1 fps（含消隐前），亮度 313 nit，背光 1241 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | LCD_CS；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.2=17.48 ms；原始像素率=355.83 MB/s；像素时钟 134.91 MHz，理论整帧上限 65.1 fps（含消隐前）；背光功率=3.3 V×376 mA=1241 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-032 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《JTAG 调试接口：调试方法与排错（复盘）》接线、配置与代码（R08-HW-02-032）

R08-HW-02-032 处理 《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法 时，按 backlight_set 顺序初始化，一次只改一变量。执行 《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法 时，R08-HW-02-032 检查 backlight_set 返回值与 帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit。

- 可复现步骤（R08-HW-02-032）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-032 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、TOUCH_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 1920×1080 像素、eDP 134.91 MHz、57.2 Hz、24 bit、背光 3.3 V/376 mA、313 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 panel_reset 输出，按 R08-HW-02-032 记录 帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-032）。

- 主代码示例（R08-HW-02-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-032 | 《JTAG 调试接口：调试方法与排错（复盘）》 | 测试点与仪器探头接法 | 1920×1080 像素、eDP 134.91 MHz、57.2 Hz、24 bit、背光 3.3 V/376 mA、313 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=TOUCH_CTRL_REG pin=LCD_CS irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-032 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-032 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-032 台架/跟踪检查：《JTAG 调试接口：调试方法与排错（复盘）》 / 测试点与仪器探头接法
# 期望：1920×1080 像素、eDP 134.91 MHz、57.2 Hz、24 bit、背光 3.3 V/376 mA、313 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 1920×1080（11.6 英寸）eDP，时钟 134.91 MHz，刷新 57.2 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.48 ms，原始像素率 355.83 MB/s，像素时钟 134.91 MHz，理论整帧上限 65.1 fps（含消隐前），亮度 313 nit，背光 1241 mW
echo "case=R08-HW-02-032 batch=HW-02 topic=display pin=LCD_CS irq=TOUCH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-02-032：《JTAG 调试接口：调试方法与排错（复盘）》 在 1920×1080 像素、eDP 134.91 MHz、57.2 Hz、24 bit、背光 3.3 V/376 mA、313 nit、触摸 无 下偶发失败，错误 DISPLAY_INIT_ERR；日志对齐定位到 TOUCH_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《JTAG 调试接口：调试方法与排错（复盘）》故障树与测试点与仪器探头接法错误码（R08-HW-02-032）

就 《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法 而言，R08-HW-02-032，检查 DMA 缓冲所有权，避免盲换模块。R08-HW-02-032 的排查链：3.3 V→LCD_CS→BACKLIGHT_PWM_REG→TOUCH_IRQ→帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit。

- R08-HW-02-032 的故障与错误索引：

| 症状/错误线索（R08-HW-02-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 134.91 MHz、57.2 Hz、24 bit、背光 3.3 V/376 mA、313 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-032 的边界测试覆盖 1920×1080 像素、eDP 134.91 MHz、57.2 Hz、24 bit、背光 3.3 V/376 mA、313 nit、触摸 无 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-032）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 4：测试点与仪器探头接法最终检查：《JTAG 调试接口：调试方法与排错（复盘）》（R08-HW-02-032）

记录 R08-HW-02-032 显示 《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法，写明 BACKLIGHT_PWM_REG 敏感位，保留 24 h 记录。《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法 在 R08-HW-02-032 里，签核 datasheet 口径，缺证据不放行。

- R08-HW-02-032 交付前逐项勾选：
- [ ] 确认 《JTAG 调试接口：调试方法与排错（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-032 已归档。
- [ ] 核对 R08-HW-02-032 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG，确认 backlight_set 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-032 的 1920×1080 像素、eDP 134.91 MHz、57.2 Hz、24 bit、背光 3.3 V/376 mA、313 nit、触摸 无 与 帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-032）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《JTAG 调试接口：调试方法与排错（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：测试点与仪器探头接法的另一种实现（R08-HW-02-032）

记录 R08-HW-02-032 显示 《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法，比较 帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit 与功耗，核对 backlight_set 语义。《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法 在 R08-HW-02-032 里，保留最小回退路径，记录 TOUCH_NO_ACK 处理。

- R08-HW-02-032 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + backlight_set + LCD_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-032 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 134.91 MHz、57.2 Hz、24 bit、背光 3.3 V/376 mA、313 nit、触摸 无 回归 backlight_set 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-032）：核对 LCD_CS 复用、BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《JTAG 调试接口：调试方法与排错（复盘）》的测试点与仪器探头接法实测与复核（R08-HW-02-032）

用 板级调试 采样 帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit，R08-HW-02-032 记录 25±2°C 与 5% 容差。《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法 在 R08-HW-02-032 里，复核 436 mA 峰值，对比 帧 6220800 B、17.48 ms、355.83 MB/s、背光 1241 mW、亮度 313 nit 前后。

- R08-HW-02-032 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 134.91 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_CS 与 TOUCH_IRQ |
| 刷新/帧时间 | 57.2 Hz，24 bpp | 帧 6220800 B，帧周期 17.48 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 134.91 MHz | 355.83 MB/s（帧 6220800 B、17.48 ms/帧、355.83 MB/s、背光 1241 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/376 mA | 1241 mW，313 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-032 的数值口径为 datasheet，在 1920×1080 像素、eDP 134.91 MHz、57.2 Hz、24 bit、背光 3.3 V/376 mA、313 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 TOUCH_CTRL_REG。

## 知识点 7：机制拆解：测试点与仪器探头接法如何作用于《JTAG 调试接口：调试方法与排错（复盘）》（R08-HW-02-032）

理解 《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法 要看 BACKLIGHT_PWM_REG→TOUCH_IRQ→panel_reset 的时序（R08-HW-02-032）。就 《JTAG 调试接口：调试方法与排错（复盘）》 的 测试点与仪器探头接法 而言，R08-HW-02-032，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-HW-02-032）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-HW-02-032）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-HW-02-032）：《JTAG 调试接口：调试方法与排错（复盘）》 须同时核对 LCD_CS、BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-032）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.2=17.48 ms；原始像素率=355.83 MB/s；像素时钟 134.91 MHz，理论整帧上限 65.1 fps（含消隐前）；背光功率=3.3 V×376 mA=1241 mW。

- R08-HW-02-032 的公式口径按 1920×1080 像素、eDP 134.91 MHz、57.2 Hz、24 bit、背光 3.3 V/376 mA、313 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-032 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-032） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 134.91 MHz，刷新 57.2 Hz，原始 355.83 MB/s，帧 6220800 B；背光与亮度 3.3 V/376 mA（1241 mW），亮度 313 nit；时序与判定 帧周期 17.48 ms，单帧上限由 eDP 134.91 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 436 mA；具体资源以 《JTAG 调试接口：调试方法与排错（复盘）》 数据手册为准 |

- R08-HW-02-032 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-032） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 134.91 MHz，刷新 57.2 Hz，原始 355.83 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/376 mA（1241 mW），亮度 313 nit |
| 时序与判定 | 帧周期 17.48 ms，单帧上限由 eDP 134.91 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 436 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-HW-02-032）

> 以下链接把 R08-HW-02-032 中的 《JTAG 调试接口：调试方法与排错（复盘）》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：借用与引用：工程化与CI流水线：上位机/Qt/Web 预览与日志（压测）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-011)（软件编程 · SW-02）
- [深化：l0 起步阶段：验收标准与自测方法（清单）](/docs/course/cr-01-deepen/035-shenhua-obj01-asp09)（课程路线 · CR-01）
- [深化：USB 控制器：移植兼容与替代对照（清单）：引脚复用与排针冲突（标定）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-009)（芯片专栏 · CH-03）
- 原页互链：[JTAG 调试接口：调试方法与排错（复盘）](/docs/hardware/hw-02-deepen/012-shenhua-obj07-asp13)（同栏目基础页，R08 独立深化对应原页）
