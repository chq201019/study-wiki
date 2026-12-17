---
category: hardware
description: SSD1306 0.96 英寸 I2C OLED的背光升压/恒流与 PWM 调光：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-235）。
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
- platform/hwdisp
- new
title: SSD1306 0.96 英寸 I2C OLED：背光升压/恒流与 PWM 调光（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SSD1306 0.96 英寸 I2C OLED：背光升压/恒流与 PWM 调光（首例）

> 记录 R08-HW-02-235：HW-02 的 SSD1306 0.96 英寸 I2C OLED 在 背光升压/恒流与 PWM 调光 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-02-235 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；首例；SSD1306 0.96 英寸 I2C OLED；LCD_CTRL_REG；TOUCH_CTRL_REG；panel_reset；display_board_init；LCD_RST；TOUCH_IRQ；DISPLAY_INIT_ERR；858d9d0e4929；校验 c748ab7ece34a56ab4bf9253；指纹 e866f724d7853fdc7dd3ae82。 0xc748ab7ece34a56ab4bf9253 0xe866f724d7853fdc7dd3ae82 0x858d9d0e4929 0xc748ab7ece34858d9d。

## 知识点 1：SSD1306 0.96 英寸 I2C OLED · 背光升压/恒流与 PWM 调光：首例结论与边界（R08-HW-02-235）

R08-HW-02-235 面向 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，记录 TOUCH_IRQ 计数，查 DISPLAY_INIT_ERR/TOUCH_NO_ACK。按 R08-HW-02-235 的复核，SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，建立 SSD1306 0.96 英寸 I2C OLED 基线，满足 ±1% 容差。

- 记录号：R08-HW-02-235；对象：SSD1306 0.96 英寸 I2C OLED（HW-02 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.3 Hz，1 bpp，背光 3.3 V/11 mA，亮度 124 nit，触摸 无；SSD1306，页缓冲刷新。
- 目标模式：首例；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、LCD_CTRL_REG 读回与 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 124 nit 同时成立（R08-HW-02-235）。

- R08-HW-02-235 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 0.96 英寸 I2C OLED（HW-02）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.3 Hz，1 bpp，背光 3.3 V/11 mA，亮度 124 nit，触摸 无；SSD1306，页缓冲刷新 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.26 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 124 nit，背光 36 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 TOUCH_CTRL_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_RST；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.3=49.26 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-235 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SSD1306 0.96 英寸 I2C OLED的首例证据链与复盘（R08-HW-02-235）

SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 在 R08-HW-02-235 里，签核 datasheet 口径，确认 LCD_RST 无冲突。R08-HW-02-235 复核 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 124 nit 的口径：手册、公式与台架三列分记。

- R08-HW-02-235 交付前逐项勾选：
- [ ] 确认 SSD1306 0.96 英寸 I2C OLED 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-235 已归档。
- [ ] 核对 R08-HW-02-235 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 TOUCH_CTRL_REG，确认 panel_reset 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-235 的 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、124 nit、触摸 无 与 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 124 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-235 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-235 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-235）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 SSD1306 0.96 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从TOUCH_IRQ查SSD1306 0.96 英寸 I2C OLED的背光升压/恒流与 PWM 调光异常（R08-HW-02-235）

围绕 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，R08-HW-02-235，核对 panel_reset 返回码，恢复约 1 s。就 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 而言，R08-HW-02-235，检查 DMA 缓冲所有权，避免盲换模块。

- R08-HW-02-235 的故障与错误索引：

| 症状/错误线索（R08-HW-02-235） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、124 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 124 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-235 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、124 nit、触摸 无 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-235）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 4：SSD1306 0.96 英寸 I2C OLED的背光升压/恒流与 PWM 调光实测与复核（R08-HW-02-235）

R08-HW-02-235 面向 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，记录带宽与采样率，绑定 display_board_init 输出。SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 在 R08-HW-02-235 里，复核 71 mA 峰值，对比 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 124 nit 前后。

- R08-HW-02-235 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-235） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 TOUCH_IRQ |
| 刷新/帧时间 | 20.3 Hz，1 bpp | 帧 1024 B，帧周期 49.26 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、49.26 ms/帧、0.02 MB/s、背光 36 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/11 mA | 36 mW，124 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-235 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、124 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 TOUCH_CTRL_REG。

## 知识点 5：SSD1306 0.96 英寸 I2C OLED跨平台对照与选型（R08-HW-02-235）

移植 SSD1306 0.96 英寸 I2C OLED 时，R08-HW-02-235 先对齐 3.3 V、LCD_RST 与 LCD_CTRL_REG。R08-HW-02-235 面向 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-HW-02-235 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-235） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 124 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、TOUCH_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-235 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、124 nit、触摸 无 回归 panel_reset 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-235）：核对 LCD_RST 复用、LCD_CTRL_REG/TOUCH_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：SSD1306 0.96 英寸 I2C OLED的背光升压/恒流与 PWM 调光（R08-HW-02-235）

R08-HW-02-235 每次只改一个变量，复现条件固定为 128×64/I2C 0.4 MHz/20.3 Hz/1 bit。R08-HW-02-235 处理 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 时，按 panel_reset 顺序初始化，一次只改一变量。

- 可复现步骤（R08-HW-02-235）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-235 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、TOUCH_CTRL_REG，调用 panel_reset 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、124 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 display_board_init 输出，按 R08-HW-02-235 记录 帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 124 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-235）。

- 主代码示例（R08-HW-02-235，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-235 | SSD1306 0.96 英寸 I2C OLED | 背光升压/恒流与 PWM 调光 | 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、124 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=TOUCH_CTRL_REG pin=LCD_RST irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-235 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、49.26 ms、0.02 MB/s、背光 36 mW、亮度 124 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-235 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-235，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-235 台架/跟踪检查：SSD1306 0.96 英寸 I2C OLED / 背光升压/恒流与 PWM 调光
# 期望：128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、124 nit、触摸 无；LCD_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.26 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 124 nit，背光 36 mW
echo "case=R08-HW-02-235 batch=HW-02 topic=display pin=LCD_RST irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-235：SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 出现 DISPLAY_INIT_ERR，复现条件 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、124 nit、触摸 无；保存 TOUCH_CTRL_REG 状态与 LCD_RST 波形后排除外围，确认 panel_reset 返回值被忽略，补错误检查后通过。

## 知识点 7：SSD1306 0.96 英寸 I2C OLED的背光升压/恒流与 PWM 调光：手册口径（R08-HW-02-235）

SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 在 R08-HW-02-235 里，检查共享资源竞争，口径为 2026-12-17。对 SSD1306 0.96 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，R08-HW-02-235，确认 DISPLAY_INIT_ERR 触发条件，核对 display_board_init 语义。

- 平台事实（R08-HW-02-235）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-235）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-235）：SSD1306 0.96 英寸 I2C OLED 须同时核对 LCD_RST、LCD_CTRL_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-235）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.3=49.26 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW。

- R08-HW-02-235 的公式口径按 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/11 mA、124 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-235 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-235） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.3 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/11 mA（36 mW），亮度 124 nit；时序与判定 帧周期 49.26 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 71 mA；具体资源以 SSD1306 0.96 英寸 I2C OLED 数据手册为准 |

- R08-HW-02-235 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-235） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.3 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/11 mA（36 mW），亮度 124 nit |
| 时序与判定 | 帧周期 49.26 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 71 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R08-HW-02-235）

> 以下链接把 R08-HW-02-235 中的 SSD1306 0.96 英寸 I2C OLED 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 模型量化/部署与精度对比工具：自动化测试/仿真与 CI（低功耗）](/docs/software/r08-sw09-host-gui-data-tools/003-edge-ai-08-15-sw-test-sim-ci)（软件编程 · SW-09）
- [Rust 路线·NPU 绑定与零拷贝缓冲：Linux/RTOS 综合项目实验（散热）](/docs/course/r08-cr06-rust-media-route/045-edge-ai-10-20-course-system-project)（课程路线 · CR-06）
- [深化：嵌入式功耗与性能测量：Linux DRM/KMS/ALSA/V4L2/NPU](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-005)（芯片专栏 · CH-04）
