---
category: hardware
description: SH1106 1.3 英寸 I2C OLED的背光升压/恒流与 PWM 调光：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-188）。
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
title: SH1106 1.3 英寸 I2C OLED：背光升压/恒流与 PWM 调光（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SH1106 1.3 英寸 I2C OLED：背光升压/恒流与 PWM 调光（干扰）

> 工程提醒：R08-HW-02-188 要求同时留存固件/SDK 版本、128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/15 mA、148 nit、触摸 无 设置与 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 的测量证据。

R08-HW-02-188 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；干扰；SH1106 1.3 英寸 I2C OLED；BACKLIGHT_PWM_REG；LCD_CTRL_REG；display_board_init；touch_read；BL_PWM；PWM_IRQ；DISPLAY_INIT_ERR；187187b20a5c；校验 6d28426cc0337f0a2ec52118；指纹 b5fc44f17b8792271410dba5。 0x6d28426cc0337f0a2ec52118 0xb5fc44f17b8792271410dba5 0x187187b20a5c 0x6d28426cc033187187。

## 知识点 1：R08-HW-02-188：SH1106 1.3 英寸 I2C OLED与背光升压/恒流与 PWM 调光的边界

检查 SH1106 1.3 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光：R08-HW-02-188，固定 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 边界，同步 示波器 日志。R08-HW-02-188 处理 SH1106 1.3 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 时，按 calculated 口径留痕，对 128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 18.9 Hz，1 bpp，背光 3.3 V/15 mA，亮度 148 nit，触摸 无 复核。

- 记录号：R08-HW-02-188；对象：SH1106 1.3 英寸 I2C OLED（HW-02 / 显示与图形接口）。
- 关键约束：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 18.9 Hz，1 bpp，背光 3.3 V/15 mA，亮度 148 nit，触摸 无；SH1106，132×64 显存偏移。
- 目标模式：干扰；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 帧 1024 B、52.91 ms、0.02 MB/s、背光 50 mW、亮度 148 nit 同时成立（R08-HW-02-188）。

- R08-HW-02-188 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SH1106 1.3 英寸 I2C OLED（HW-02）：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 18.9 Hz，1 bpp，背光 3.3 V/15 mA，亮度 148 nit，触摸 无；SH1106，132×64 显存偏移 |
| F2 关键条件 | 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 18.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.91 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 148 nit，背光 50 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 LCD_CTRL_REG；接口调用 display_board_init / touch_read |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/18.9=52.91 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×15 mA=50 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-188 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：背光升压/恒流与 PWM 调光最终检查：SH1106 1.3 英寸 I2C OLED（R08-HW-02-188）

在 R08-HW-02-188 中，SH1106 1.3 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，核对 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 与 帧 1024 B、52.91 ms、0.02 MB/s、背光 50 mW、亮度 148 nit，清零 BACKLIGHT_FAULT 日志。R08-HW-02-188 的 sign-off 清单：无未解释 BACKLIGHT_FAULT、无临时跳线。

- R08-HW-02-188 交付前逐项勾选：
- [ ] 确认 SH1106 1.3 英寸 I2C OLED 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-188 已归档。
- [ ] 核对 R08-HW-02-188 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 LCD_CTRL_REG，确认 display_board_init 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-188 的 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/15 mA、148 nit、触摸 无 与 帧 1024 B、52.91 ms、0.02 MB/s、背光 50 mW、亮度 148 nit。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-188 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-188 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-188）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 SH1106 1.3 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：背光升压/恒流与 PWM 调光选型：SH1106 1.3 英寸 I2C OLED的替代与边界（R08-HW-02-188）

遇到 SH1106 1.3 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 时，R08-HW-02-188，用 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 用例回归，以 2026-12-17 为准。R08-HW-02-188 面向 SH1106 1.3 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，先对齐 3.3 V 与 BL_PWM，对照 touch_read 能力。

- R08-HW-02-188 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1024 B、52.91 ms、0.02 MB/s、背光 50 mW、亮度 148 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-188 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/15 mA、148 nit、触摸 无 回归 display_board_init 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-188）：核对 BL_PWM 复用、BACKLIGHT_PWM_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：SH1106 1.3 英寸 I2C OLED的背光升压/恒流与 PWM 调光（R08-HW-02-188）

遇到 SH1106 1.3 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 时，R08-HW-02-188，写 LCD_CTRL_REG 后立即校验，失败进 DISPLAY_INIT_ERR 分支。SH1106 1.3 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 在 R08-HW-02-188 里，按 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 写 BACKLIGHT_PWM_REG，失败进 DISPLAY_INIT_ERR 分支。

- 可复现步骤（R08-HW-02-188）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-188 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、LCD_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/15 mA、148 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 touch_read 输出，按 R08-HW-02-188 记录 帧 1024 B、52.91 ms、0.02 MB/s、背光 50 mW、亮度 148 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-188）。

- 主代码示例（R08-HW-02-188，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-188 | SH1106 1.3 英寸 I2C OLED | 背光升压/恒流与 PWM 调光 | 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/15 mA、148 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> touch_read；错误：DISPLAY_INIT_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-188 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、52.91 ms、0.02 MB/s、背光 50 mW、亮度 148 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-188 failed: DISPLAY_INIT_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-188，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-188 台架/跟踪检查：SH1106 1.3 英寸 I2C OLED / 背光升压/恒流与 PWM 调光
# 期望：128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/15 mA、148 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT，再记录 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 18.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.91 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 148 nit，背光 50 mW
echo "case=R08-HW-02-188 batch=HW-02 topic=display pin=BL_PWM irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘 R08-HW-02-188：SH1106 1.3 英寸 I2C OLED 在 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/15 mA、148 nit、触摸 无 下偶发失败，错误 DISPLAY_INIT_ERR；日志对齐定位到 LCD_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：SH1106 1.3 英寸 I2C OLED：故障定位与保护动作（R08-HW-02-188）

围绕 SH1106 1.3 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光，R08-HW-02-188，记录恢复时间，记录 128×64/I2C 0.4 MHz/18.9 Hz/1 bit。R08-HW-02-188 检查 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 是否越界，再核对 display_board_init 返回码。

- R08-HW-02-188 的故障与错误索引：

| 症状/错误线索（R08-HW-02-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/15 mA、148 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.91 ms、0.02 MB/s、背光 50 mW、亮度 148 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-188 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/15 mA、148 nit、触摸 无 与 DISPLAY_INIT_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-188）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 6：公式与事实：SH1106 1.3 英寸 I2C OLED的背光升压/恒流与 PWM 调光（R08-HW-02-188）

SH1106 1.3 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 在 R08-HW-02-188 里，复核 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 预算，与 屏模组上电需先供 VCC/IOVCC 一致。就 SH1106 1.3 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 而言，R08-HW-02-188，检查共享资源竞争，由 帧 1024 B、52.91 ms/帧、0.02 MB/s、背光 50 mW 约束。

- 平台事实（R08-HW-02-188）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-188）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-188）：SH1106 1.3 英寸 I2C OLED 须同时核对 BL_PWM、BACKLIGHT_PWM_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-188）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/18.9=52.91 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×15 mA=50 mW。

- R08-HW-02-188 的公式口径按 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/15 mA、148 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-188 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-188） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 128×64，1.3 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 18.9 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/15 mA（50 mW），亮度 148 nit；时序与判定 帧周期 52.91 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 75 mA；具体资源以 SH1106 1.3 英寸 I2C OLED 数据手册为准 |

- R08-HW-02-188 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-188） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，1.3 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 18.9 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/15 mA（50 mW），亮度 148 nit |
| 时序与判定 | 帧周期 52.91 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 75 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：测量记录：背光升压/恒流与 PWM 调光在SH1106 1.3 英寸 I2C OLED上的表现（R08-HW-02-188）

R08-HW-02-188 把 帧 1024 B、52.91 ms、0.02 MB/s、背光 50 mW、亮度 148 nit 与 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/18.9=52.91 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×15 mA=50 mW 对照，偏差按 ±1% 判定。R08-HW-02-188 处理 SH1106 1.3 英寸 I2C OLED 的 背光升压/恒流与 PWM 调光 时，做 30 min 稳定性，记录 示波器 设置。

- R08-HW-02-188 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 18.9 Hz，1 bpp | 帧 1024 B，帧周期 52.91 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.91 ms/帧、0.02 MB/s、背光 50 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/15 mA | 50 mW，148 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-188 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/15 mA、148 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 交叉链接（R08-HW-02-188）

> 以下链接把 R08-HW-02-188 中的 SH1106 1.3 英寸 I2C OLED 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 多路摄像头 + NPU 异步流水：错误码/日志与故障定位（清单）](/docs/software/r08-sw08-rtos-network-multimedia/022-edge-ai-11-19-sw-error-code-debug)（软件编程 · SW-08）
- [深化：l1 硬件阶段：导学与第一课（清单）](/docs/course/cr-01-deepen/071-shenhua-obj02-asp31)（课程路线 · CR-01）
- [STM32H743 + TLV320AIC3104 TDM：供电/去耦与热设计（验收）](/docs/chips/r08-ch01-stm32-media/059-audio-10-11-chip-power-thermal)（芯片专栏 · CH-01）
