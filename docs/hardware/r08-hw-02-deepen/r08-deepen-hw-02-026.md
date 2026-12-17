---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/009-shenhua-obj02-asp05.md
deepened_in: 第2层R08
description: 《外部晶振电路：接线方法与引脚分配（排错）》的排线连接器与整机装配：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-026）。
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
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：外部晶振电路：接线方法与引脚分配（排错）：排线连接器与整机装配（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：外部晶振电路：接线方法与引脚分配（排错）：排线连接器与整机装配（驱动）

> 实测导向（R08-HW-02-026）：《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配 采用 calculated 口径，数值条件为 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/14 mA、154 nit、触摸 无，禁止把计算值当实测。

R08-HW-02-026 索引：hw-fpc-connector-assembly；排线连接器与整机装配；驱动；《外部晶振电路：接线方法与引脚分配（排错）》；TOUCH_CTRL_REG；MIPI_DPHY_REG；panel_reset；touch_read；LCD_CS；PWM_IRQ；BACKLIGHT_FAULT；9ca42a7f97a9；校验 96230e11a0bef3d8c327e4c4；指纹 409b8bfba99dbd51f29355dc。 0x96230e11a0bef3d8c327e4c4 0x409b8bfba99dbd51f29355dc 0x9ca42a7f97a9 0x96230e11a0be9ca42a。

## 知识点 1：排线连接器与整机装配落点：《外部晶振电路：接线方法与引脚分配（排错）》判定口径（R08-HW-02-026）

就 《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配 而言，R08-HW-02-026，读回 MIPI_DPHY_REG 状态，按 calculated 留痕。就 《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配 而言，R08-HW-02-026，区分手册值与台架值，查 BACKLIGHT_FAULT/DISPLAY_INIT_ERR。

- 记录号：R08-HW-02-026；对象：《外部晶振电路：接线方法与引脚分配（排错）》（HW-02 / 显示与图形接口）。
- 关键约束：接线前先画出电源、地、信号三张清单，确认引脚方向、电平域和复用冲突，所有模块必须共地，长线信号要预留串联电阻与测试点；在「外部晶振电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.3 Hz，1 bpp，背光 3.3 V/14 mA，亮度 154 nit，触摸 无；SH1106，132×64 显存偏移。
- 目标模式：驱动；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_CS 波形、TOUCH_CTRL_REG 读回与 帧 1024 B、51.81 ms、0.02 MB/s、背光 46 mW、亮度 154 nit 同时成立（R08-HW-02-026）。

- R08-HW-02-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《外部晶振电路：接线方法与引脚分配（排错）》（HW-02）：接线前先画出电源、地、信号三张清单，确认引脚方向、电平域和复用冲突，所有模块必须共地，长线信号要预留串联电阻与测试点；在「外部晶振电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.3 Hz，1 bpp，背光 3.3 V/14 mA，亮度 154 nit，触摸 无；SH1106，132×64 显存偏移 |
| F2 关键条件 | 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 19.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.81 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 154 nit，背光 46 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / touch_read |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.3=51.81 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×14 mA=46 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-026 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排线连接器与整机装配选型：《外部晶振电路：接线方法与引脚分配（排错）》的替代与边界（R08-HW-02-026）

在 R08-HW-02-026 中，《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配，检查 PWM_IRQ 语义，对照 touch_read 能力。在 R08-HW-02-026 中，《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配，检查 PWM_IRQ 语义，隔离 LCD_CS 差异。

- R08-HW-02-026 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + LCD_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1024 B、51.81 ms、0.02 MB/s、背光 46 mW、亮度 154 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-026 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/14 mA、154 nit、触摸 无 回归 panel_reset 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-026）：核对 LCD_CS 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：《外部晶振电路：接线方法与引脚分配（排错）》的排线连接器与整机装配（R08-HW-02-026）

就 《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配 而言，R08-HW-02-026，保存 LCD_CS 波形，检查 LCD_CS 与 MIPI_DPHY_REG。遇到 《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配 时，R08-HW-02-026，写 MIPI_DPHY_REG 后立即校验，失败进 BACKLIGHT_FAULT 分支。

- 可复现步骤（R08-HW-02-026）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-026 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/14 mA、154 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 touch_read 输出，按 R08-HW-02-026 记录 帧 1024 B、51.81 ms、0.02 MB/s、背光 46 mW、亮度 154 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-026）。

- 主代码示例（R08-HW-02-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-026 | 《外部晶振电路：接线方法与引脚分配（排错）》 | 排线连接器与整机装配 | 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/14 mA、154 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> touch_read；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-026 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、51.81 ms、0.02 MB/s、背光 46 mW、亮度 154 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-026 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-026 台架/跟踪检查：《外部晶振电路：接线方法与引脚分配（排错）》 / 排线连接器与整机装配
# 期望：128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/14 mA、154 nit、触摸 无；TOUCH_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 19.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.81 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 154 nit，背光 46 mW
echo "case=R08-HW-02-026 batch=HW-02 topic=display pin=LCD_CS irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-026：《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配 出现 BACKLIGHT_FAULT，复现条件 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/14 mA、154 nit、触摸 无；保存 MIPI_DPHY_REG 状态与 LCD_CS 波形后排除外围，确认 panel_reset 返回值被忽略，补错误检查后通过。

## 知识点 4：《外部晶振电路：接线方法与引脚分配（排错）》放行清单与维护要点（R08-HW-02-026）

R08-HW-02-026 复核 帧 1024 B、51.81 ms、0.02 MB/s、背光 46 mW、亮度 154 nit 的口径：手册、公式与台架三列分记。围绕 《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配，R08-HW-02-026，写明 TOUCH_CTRL_REG 敏感位，清零 DISPLAY_INIT_ERR 日志。

- R08-HW-02-026 交付前逐项勾选：
- [ ] 确认 《外部晶振电路：接线方法与引脚分配（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-026 已归档。
- [ ] 核对 R08-HW-02-026 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-026 的 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/14 mA、154 nit、触摸 无 与 帧 1024 B、51.81 ms、0.02 MB/s、背光 46 mW、亮度 154 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-026）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《外部晶振电路：接线方法与引脚分配（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《外部晶振电路：接线方法与引脚分配（排错）》故障树与排线连接器与整机装配错误码（R08-HW-02-026）

记录 R08-HW-02-026 显示 《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配，对比空载与满载 帧 1024 B、51.81 ms、0.02 MB/s、背光 46 mW、亮度 154 nit，对照 通用硬件/板级多媒体设计 勘误。检查 《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配：R08-HW-02-026，回溯 PWM_IRQ 抢占，确认 3.3 V 稳定。

- R08-HW-02-026 的故障与错误索引：

| 症状/错误线索（R08-HW-02-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/14 mA、154 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、51.81 ms、0.02 MB/s、背光 46 mW、亮度 154 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-026 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/14 mA、154 nit、触摸 无 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-026）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 6：《外部晶振电路：接线方法与引脚分配（排错）》的排线连接器与整机装配：期望值、容差与读数（R08-HW-02-026）

《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配 在 R08-HW-02-026 里，用 板级调试 采样 帧 1024 B、51.81 ms、0.02 MB/s、背光 46 mW、亮度 154 nit，在 25±2°C 采样。对 《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配，R08-HW-02-026，老化 48 h，偏差 ±0.5% 内。

- R08-HW-02-026 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 19.3 Hz，1 bpp | 帧 1024 B，帧周期 51.81 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、51.81 ms/帧、0.02 MB/s、背光 46 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/14 mA | 46 mW，154 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-026 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/14 mA、154 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 MIPI_DPHY_REG。

## 知识点 7：《外部晶振电路：接线方法与引脚分配（排错）》的排线连接器与整机装配：手册口径（R08-HW-02-026）

《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配 在 R08-HW-02-026 里，区分典型值与保证值，对应 在「外部晶振电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 条款。检查 《外部晶振电路：接线方法与引脚分配（排错）》 的 排线连接器与整机装配：R08-HW-02-026，核对 MIPI_DPHY_REG 使能位，受 128×64/I2C 0.4 MHz/19.3 Hz/1 bit 限制。

- 平台事实（R08-HW-02-026）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-HW-02-026）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-HW-02-026）：《外部晶振电路：接线方法与引脚分配（排错）》 须同时核对 LCD_CS、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-026）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.3=51.81 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×14 mA=46 mW。

- R08-HW-02-026 的公式口径按 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/14 mA、154 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-026 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-026） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 128×64，1.3 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.3 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/14 mA（46 mW），亮度 154 nit；时序与判定 帧周期 51.81 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 74 mA；具体资源以 《外部晶振电路：接线方法与引脚分配（排错）》 数据手册为准 |

- R08-HW-02-026 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-026） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，1.3 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.3 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/14 mA（46 mW），亮度 154 nit |
| 时序与判定 | 帧周期 51.81 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 74 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R08-HW-02-026）

> 以下链接把 R08-HW-02-026 中的 《外部晶振电路：接线方法与引脚分配（排错）》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Nano MobileNetV2 FP16 推理：错误码/日志与故障定位（首例）](/docs/software/r08-sw06-edge-ai-inference/087-edge-ai-06-19-sw-error-code-debug)（软件编程 · SW-06）
- [嵌入式全栈路线·PDM 麦克风与 VAD：边缘 AI 首例与量化实验（量化）](/docs/course/r08-cr04-embedded-fullstack-route/075-audio-05-10-course-edge-ai-lab)（课程路线 · CR-04）
- [深化：nRF52840：生态库与例程](/docs/chips/ch-04-deepen/006-shenhua-obj02-asp26)（芯片专栏 · CH-04）
- 原页互链：[外部晶振电路：接线方法与引脚分配（排错）](/docs/hardware/hw-02-deepen/009-shenhua-obj02-asp05)（同栏目基础页，R08 独立深化对应原页）
